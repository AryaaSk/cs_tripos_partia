#!/usr/bin/env python3
"""
CS Tripos Study Dashboard
Local web dashboard for tracking exam prep progress.

Usage: python3 ~/Desktop/CS_tripos/dashboard.py
Then open http://localhost:5050
"""

import json
import os
import subprocess
import threading
import glob
from datetime import datetime
from http.server import HTTPServer, SimpleHTTPRequestHandler
from urllib.parse import parse_qs
import time

BASE_DIR = "/Users/aryaask/Desktop/CS_tripos"
KNOWLEDGE_MAP = os.path.join(BASE_DIR, "knowledge_map.json")
HISTORY_DIR = os.path.join(BASE_DIR, "history")
TWITTER_REPORTS = "/Users/aryaask/Desktop/Twitter_Agent/DAILY_REPORTS"
DESKTOP = "/Users/aryaask/Desktop"
PORT = 5050
LOG_FILE = os.path.join(BASE_DIR, "agent.log")

ALLOWED_TOOLS = "Bash,Read,Write,Edit,Glob,Grep,WebSearch,WebFetch"


def log(msg):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {msg}"
    print(line)
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")


def load_knowledge_map():
    with open(KNOWLEDGE_MAP) as f:
        return json.load(f)


def get_desktop_questions():
    files = sorted(glob.glob(os.path.join(DESKTOP, "question_*.md")))
    questions = []
    for f in files:
        with open(f) as fh:
            content = fh.read()
        # Check if answered
        parts = content.split("YOUR ANSWER (write below this line):")
        answered = len(parts) > 1 and parts[1].strip() != ""
        questions.append({
            "file": os.path.basename(f),
            "path": f,
            "content": content,
            "answered": answered
        })
    return questions


def get_latest_twitter_report():
    if not os.path.exists(TWITTER_REPORTS):
        return None
    reports = sorted(glob.glob(os.path.join(TWITTER_REPORTS, "*.md")))
    if not reports:
        return None
    with open(reports[-1]) as f:
        return {"file": os.path.basename(reports[-1]), "content": f.read()}


def get_history_stats():
    files = sorted(glob.glob(os.path.join(HISTORY_DIR, "*.md")))
    total = len(files)
    correct = 0
    partial = 0
    incorrect = 0
    for f in files:
        with open(f) as fh:
            content = fh.read()
        if "## Result: CORRECT" in content:
            correct += 1
        elif "## Result: PARTIAL" in content:
            partial += 1
        elif "## Result: INCORRECT" in content:
            incorrect += 1
    return {"total": total, "correct": correct, "partial": partial, "incorrect": incorrect}


def get_recent_history(n=10):
    """Parse the N most recent history files into structured data."""
    import re
    files = sorted(glob.glob(os.path.join(HISTORY_DIR, "*.md")), key=os.path.getmtime, reverse=True)
    items = []
    for f in files[:n]:
        with open(f) as fh:
            content = fh.read()
        item = {"file": os.path.basename(f)}
        # Parse fields
        for line in content.split("\n"):
            if line.startswith("# Question:"):
                item["topic_name"] = line.replace("# Question:", "").strip()
            elif line.startswith("**Paper**:"):
                item["paper"] = line.split(":", 1)[1].strip()
            elif line.startswith("**Module**:"):
                item["module"] = line.split(":", 1)[1].strip()
            elif line.startswith("**Score**:"):
                try:
                    item["score"] = float(line.split(":", 1)[1].strip())
                except ValueError:
                    item["score"] = 0.0
            elif line.startswith("**Date**:"):
                item["date"] = line.split(":", 1)[1].strip()
            elif line.startswith("## Result:"):
                item["result"] = line.replace("## Result:", "").strip()
        # Extract sections
        for section in ["Question", "Student Answer", "Model Answer", "Feedback", "Student Questions"]:
            marker = f"## {section}"
            if marker in content:
                start = content.index(marker) + len(marker)
                # Find next ## or end of file
                next_section = content.find("\n## ", start)
                if next_section == -1:
                    item[section.lower().replace(" ", "_")] = content[start:].strip()
                else:
                    item[section.lower().replace(" ", "_")] = content[start:next_section].strip()
        items.append(item)
    return items


def build_dashboard_html():
    km = load_knowledge_map()
    questions = get_desktop_questions()
    twitter = get_latest_twitter_report()
    history = get_history_stats()
    recent_history = get_recent_history(10)

    all_questions_done = len(questions) > 0 and all(q["answered"] for q in questions)
    no_questions = len(questions) == 0
    unanswered = sum(1 for q in questions if not q["answered"])

    # Build paper stats
    paper_stats = {}
    total_points = 0
    total_confidence = 0
    for paper_id, paper_data in km.get("papers", {}).items():
        points = 0
        conf_sum = 0
        tested = 0
        modules_html = {}
        for mod_name, mod_data in paper_data.get("modules", {}).items():
            mod_points = 0
            mod_conf = 0
            topics_list = []
            for topic_id, topic in mod_data.get("topics", {}).items():
                conf = topic.get("confidence", 0)
                mod_points += 1
                mod_conf += conf
                total_points += 1
                total_confidence += conf
                points += 1
                conf_sum += conf
                if topic.get("times_tested", 0) > 0:
                    tested += 1
                topics_list.append({
                    "id": topic_id,
                    "name": topic.get("name", topic_id),
                    "confidence": conf,
                    "times_tested": topic.get("times_tested", 0),
                    "frequency": topic.get("frequency", "?"),
                })
            mod_avg = (mod_conf / mod_points * 100) if mod_points > 0 else 0
            modules_html[mod_name] = {"avg": mod_avg, "points": mod_points, "topics": topics_list}
        avg = (conf_sum / points * 100) if points > 0 else 0
        paper_stats[paper_id] = {"avg": avg, "points": points, "tested": tested, "modules": modules_html}

    overall = (total_confidence / total_points * 100) if total_points > 0 else 0

    # Generate modules HTML
    modules_sections = ""
    for paper_id, pdata in paper_stats.items():
        modules_sections += f"""
        <div class="paper-section">
            <div class="paper-header">
                <div class="paper-header-left">
                    <h3 class="paper-title">{paper_id}</h3>
                    <span class="paper-meta">{pdata['tested']}/{pdata['points']} topics tested</span>
                </div>
                <span class="paper-avg">{pdata['avg']:.1f}%</span>
            </div>
            <div class="progress-bar-track">
                <div class="progress-bar-fill" style="width: {pdata['avg']}%"></div>
            </div>
        """
        for mod_name, mdata in pdata["modules"].items():
            modules_sections += f"""
            <div class="module">
                <div class="module-header">
                    <h4 class="module-title">{mod_name}</h4>
                    <span class="module-avg">{mdata['avg']:.1f}%</span>
                </div>
                <div class="progress-bar-track thin">
                    <div class="progress-bar-fill" style="width: {mdata['avg']}%"></div>
                </div>
                <div class="topics-grid">
            """
            for t in mdata["topics"]:
                conf_pct = t["confidence"] * 100
                if conf_pct >= 70:
                    color = "#22c55e"
                elif conf_pct >= 30:
                    color = "#eab308"
                else:
                    color = "#ef4444" if t["times_tested"] > 0 else "#3f3f46"
                modules_sections += f"""
                    <div class="topic-chip" style="border-left-color: {color}">
                        <span class="topic-name">{t['name']}</span>
                        <span class="topic-meta">{conf_pct:.0f}%  ·  {t['frequency']}</span>
                    </div>
                """
            modules_sections += "</div></div>"
        modules_sections += "</div>"

    # Questions section
    questions_html = ""
    if questions:
        for q in questions:
            status = "answered" if q["answered"] else "unanswered"
            icon = "&#10003;" if q["answered"] else "&#9675;"
            questions_html += f'<div class="question-item {status}"><span class="q-icon">{icon}</span><span class="q-file">{q["file"]}</span></div>'
    else:
        questions_html = '<p class="empty-state">No questions on desktop. Generate some to start studying.</p>'

    # Twitter reward section
    twitter_html = ""
    if (all_questions_done or no_questions) and twitter:
        twitter_content = twitter["content"].replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")
        twitter_html = f"""
        <div class="twitter-report unlocked">
            <div class="twitter-header">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 3h6a4 4 0 0 1 4 4v14a3 3 0 0 0-3-3H2z"/><path d="M22 3h-6a4 4 0 0 0-4 4v14a3 3 0 0 1 3-3h7z"/></svg>
                <h3>AI News Daily Report</h3>
                <span class="twitter-date">{twitter['file']}</span>
            </div>
            <div class="report-content">{twitter_content}</div>
        </div>
        """
    elif questions and not all_questions_done:
        twitter_html = f"""
        <div class="twitter-locked">
            <div class="twitter-locked-inner">
                <svg class="lock-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
                <h3>AI News Daily Report</h3>
                <p>Answer {unanswered} remaining question{'s' if unanswered != 1 else ''} to unlock</p>
            </div>
        </div>
        """
    else:
        twitter_html = """
        <div class="twitter-locked">
            <div class="twitter-locked-inner">
                <svg class="lock-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>
                <h3>AI News Daily Report</h3>
                <p>No report available yet. Generated daily at 3 AM.</p>
            </div>
        </div>
        """

    # History stats
    history_pct = (history["correct"] / history["total"] * 100) if history["total"] > 0 else 0

    # Build recent history HTML
    history_html = ""
    if recent_history:
        for h in recent_history:
            result = h.get("result", "UNKNOWN")
            score = h.get("score", 0)
            if result == "CORRECT":
                result_color = "#22c55e"
                result_bg = "rgba(34, 197, 94, 0.08)"
                border_color = "rgba(34, 197, 94, 0.2)"
            elif result == "PARTIAL":
                result_color = "#eab308"
                result_bg = "rgba(234, 179, 8, 0.08)"
                border_color = "rgba(234, 179, 8, 0.2)"
            else:
                result_color = "#ef4444"
                result_bg = "rgba(239, 68, 68, 0.08)"
                border_color = "rgba(239, 68, 68, 0.2)"
            topic = h.get("topic_name", "Unknown")
            paper = h.get("paper", "?")
            module = h.get("module", "")
            date = h.get("date", "")
            question = h.get("question", "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")
            model_answer = h.get("model_answer", "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")
            feedback = h.get("feedback", "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")
            student_answer = h.get("student_answer", "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")
            student_questions = h.get("student_questions", "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br>")
            score_display = f"{score:.1f}" if isinstance(score, float) else str(score)

            student_questions_html = ""
            if student_questions:
                student_questions_html = f"""
                    <div class="history-section">
                        <div class="history-section-label">Your Questions (Answered)</div>
                        <div class="history-section-content">{student_questions}</div>
                    </div>"""

            history_html += f"""
            <details class="history-item" style="border-color: {border_color}; background: {result_bg};">
                <summary class="history-summary">
                    <div class="history-left">
                        <span class="history-result" style="color: {result_color}">{result}</span>
                        <span class="history-score" style="color: {result_color}">{score_display}</span>
                        <span class="history-topic">{topic}</span>
                    </div>
                    <div class="history-right">
                        <span class="history-paper">{paper}</span>
                        <span class="history-date">{date}</span>
                    </div>
                </summary>
                <div class="history-detail">
                    <div class="history-section">
                        <div class="history-section-label">Question</div>
                        <div class="history-section-content">{question}</div>
                    </div>
                    <div class="history-section">
                        <div class="history-section-label">Your Answer</div>
                        <div class="history-section-content">{student_answer}</div>
                    </div>
                    <div class="history-section">
                        <div class="history-section-label">Model Answer</div>
                        <div class="history-section-content">{model_answer}</div>
                    </div>
                    <div class="history-section">
                        <div class="history-section-label">Feedback</div>
                        <div class="history-section-content">{feedback}</div>
                    </div>{student_questions_html}
                </div>
            </details>
            """
    else:
        history_html = '<p class="empty-state">No history yet. Generate and answer some questions to start.</p>'

    # Determine overall confidence color
    if overall >= 70:
        overall_color = "#22c55e"
    elif overall >= 40:
        overall_color = "#eab308"
    else:
        overall_color = "#a1a1aa"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CS Tripos Dashboard</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        *, *::before, *::after {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', system-ui, sans-serif;
            background: #0a0a0a;
            color: #e4e4e7;
            min-height: 100vh;
            line-height: 1.5;
            -webkit-font-smoothing: antialiased;
            -moz-osx-font-smoothing: grayscale;
        }}

        /* ── Header ── */
        .header {{
            position: sticky;
            top: 0;
            z-index: 50;
            background: rgba(10, 10, 10, 0.8);
            backdrop-filter: blur(12px);
            -webkit-backdrop-filter: blur(12px);
            border-bottom: 1px solid rgba(255, 255, 255, 0.06);
        }}
        .header-inner {{
            max-width: 1100px;
            margin: 0 auto;
            padding: 16px 32px;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }}
        .header-left h1 {{
            font-size: 16px;
            font-weight: 600;
            color: #e4e4e7;
            letter-spacing: -0.01em;
        }}
        .header-left p {{
            font-size: 13px;
            color: #52525b;
            font-weight: 400;
            margin-top: 2px;
        }}
        .header-actions {{
            display: flex;
            gap: 8px;
            align-items: center;
        }}

        /* ── Container ── */
        .container {{
            max-width: 1100px;
            margin: 0 auto;
            padding: 32px 32px 64px;
        }}

        /* ── Section labels ── */
        .section-label {{
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #52525b;
            margin-bottom: 12px;
        }}

        /* ── Overall confidence ── */
        .overall-card {{
            padding: 32px;
            margin-bottom: 32px;
        }}
        .overall-top {{
            display: flex;
            align-items: flex-end;
            gap: 12px;
            margin-bottom: 24px;
        }}
        .overall-number {{
            font-size: 56px;
            font-weight: 700;
            letter-spacing: -0.03em;
            line-height: 1;
            color: {overall_color};
        }}
        .overall-suffix {{
            font-size: 24px;
            font-weight: 300;
            color: #52525b;
            margin-bottom: 6px;
        }}
        .overall-sublabel {{
            font-size: 13px;
            color: #52525b;
            font-weight: 400;
            margin-bottom: 20px;
        }}
        .progress-bar-overall {{
            background: #18181b;
            border-radius: 3px;
            height: 4px;
            overflow: hidden;
            margin-bottom: 32px;
        }}
        .progress-bar-overall-fill {{
            height: 100%;
            background: {overall_color};
            border-radius: 3px;
            transition: width 0.6s ease;
        }}

        /* ── Stats grid ── */
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 1px;
            background: rgba(255, 255, 255, 0.04);
            border-radius: 12px;
            overflow: hidden;
            border: 1px solid rgba(255, 255, 255, 0.06);
        }}
        .stat-cell {{
            background: #0a0a0a;
            padding: 20px 24px;
        }}
        .stat-value {{
            font-size: 22px;
            font-weight: 600;
            color: #e4e4e7;
            letter-spacing: -0.02em;
        }}
        .stat-label {{
            font-size: 12px;
            color: #52525b;
            font-weight: 400;
            margin-top: 4px;
        }}

        /* ── Buttons ── */
        .btn {{
            display: inline-flex;
            align-items: center;
            gap: 6px;
            padding: 8px 16px;
            border-radius: 8px;
            border: 1px solid rgba(255, 255, 255, 0.06);
            font-family: inherit;
            font-size: 13px;
            font-weight: 500;
            cursor: pointer;
            transition: background 0.2s ease, border-color 0.2s ease;
            background: #18181b;
            color: #a1a1aa;
        }}
        .btn:hover {{
            background: #27272a;
            border-color: rgba(255, 255, 255, 0.1);
            color: #e4e4e7;
        }}
        .btn:disabled {{
            opacity: 0.35;
            cursor: not-allowed;
        }}
        .btn:disabled:hover {{
            background: #18181b;
            border-color: rgba(255, 255, 255, 0.06);
            color: #a1a1aa;
        }}
        .btn-primary {{
            background: #6366f1;
            border-color: #6366f1;
            color: #fff;
        }}
        .btn-primary:hover:not(:disabled) {{
            background: #5558e6;
            border-color: #5558e6;
            color: #fff;
        }}
        .btn-primary:disabled:hover {{
            background: #6366f1;
            border-color: #6366f1;
            color: #fff;
        }}
        .spinner {{
            display: none;
            width: 14px;
            height: 14px;
            border: 2px solid transparent;
            border-top-color: currentColor;
            border-radius: 50%;
            animation: spin 0.7s linear infinite;
        }}
        @keyframes spin {{ to {{ transform: rotate(360deg); }} }}

        /* ── Action bar ── */
        .action-bar {{
            display: flex;
            gap: 8px;
            align-items: center;
            margin-bottom: 32px;
        }}

        /* ── Questions panel ── */
        .card {{
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 12px;
            margin-bottom: 24px;
            overflow: hidden;
        }}
        .card-body {{
            padding: 20px 24px;
        }}
        .question-item {{
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 8px 0;
            font-size: 13px;
        }}
        .question-item + .question-item {{
            border-top: 1px solid rgba(255, 255, 255, 0.04);
        }}
        .q-icon {{
            flex-shrink: 0;
            width: 20px;
            text-align: center;
            font-size: 14px;
        }}
        .question-item.answered .q-icon {{
            color: #22c55e;
        }}
        .question-item.unanswered .q-icon {{
            color: #52525b;
        }}
        .q-file {{
            font-family: 'SF Mono', 'Fira Code', 'Fira Mono', 'Roboto Mono', monospace;
            font-size: 12.5px;
            color: #a1a1aa;
        }}
        .question-item.answered .q-file {{
            color: #71717a;
        }}
        .empty-state {{
            color: #3f3f46;
            font-size: 13px;
            font-weight: 400;
            padding: 8px 0;
        }}

        /* ── Twitter report ── */
        .twitter-report {{
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 12px;
            margin-bottom: 32px;
            overflow: hidden;
        }}
        .twitter-report.unlocked {{
            border-color: rgba(99, 102, 241, 0.25);
        }}
        .twitter-header {{
            display: flex;
            align-items: center;
            gap: 8px;
            padding: 16px 24px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.04);
            color: #71717a;
        }}
        .twitter-header h3 {{
            font-size: 13px;
            font-weight: 500;
            color: #a1a1aa;
            flex: 1;
        }}
        .twitter-date {{
            font-size: 12px;
            color: #3f3f46;
            font-weight: 400;
        }}
        .report-content {{
            padding: 20px 24px;
            font-size: 13px;
            line-height: 1.6;
            color: #a1a1aa;
            max-height: 360px;
            overflow-y: auto;
        }}
        .report-content::-webkit-scrollbar {{
            width: 4px;
        }}
        .report-content::-webkit-scrollbar-track {{
            background: transparent;
        }}
        .report-content::-webkit-scrollbar-thumb {{
            background: #27272a;
            border-radius: 2px;
        }}
        .twitter-locked {{
            border: 1px solid rgba(255, 255, 255, 0.04);
            border-radius: 12px;
            margin-bottom: 32px;
            overflow: hidden;
            background: rgba(255, 255, 255, 0.01);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
        }}
        .twitter-locked-inner {{
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 40px 24px;
            text-align: center;
        }}
        .lock-icon {{
            color: #3f3f46;
            margin-bottom: 12px;
        }}
        .twitter-locked h3 {{
            font-size: 14px;
            font-weight: 500;
            color: #3f3f46;
            margin-bottom: 4px;
        }}
        .twitter-locked p {{
            font-size: 13px;
            color: #27272a;
            font-weight: 400;
        }}

        /* ── Review modal ── */
        .review-overlay {{
            position: fixed;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            z-index: 100;
            background: rgba(0, 0, 0, 0.75);
            backdrop-filter: blur(8px);
            -webkit-backdrop-filter: blur(8px);
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 24px;
        }}
        .review-modal {{
            background: #18181b;
            border: 1px solid rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            padding: 32px;
            max-width: 640px;
            width: 100%;
            max-height: 85vh;
            overflow-y: auto;
        }}
        .review-header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 8px;
        }}
        .review-counter {{
            font-size: 12px;
            color: #52525b;
            font-weight: 500;
            font-variant-numeric: tabular-nums;
        }}
        .review-result {{
            font-size: 13px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
        }}
        .review-score {{
            font-weight: 600;
            font-size: 14px;
            margin-left: 4px;
        }}
        .review-topic {{
            font-size: 18px;
            font-weight: 600;
            color: #e4e4e7;
            margin-bottom: 4px;
        }}
        .review-meta {{
            font-size: 12px;
            color: #52525b;
            margin-bottom: 20px;
        }}
        .review-section {{
            margin-bottom: 16px;
        }}
        .review-section-label {{
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #52525b;
            margin-bottom: 6px;
        }}
        .review-section-content {{
            font-size: 13px;
            color: #a1a1aa;
            line-height: 1.6;
            background: rgba(255, 255, 255, 0.02);
            border-radius: 8px;
            padding: 12px;
            border: 1px solid rgba(255, 255, 255, 0.04);
        }}
        .review-actions {{
            display: flex;
            justify-content: space-between;
            margin-top: 24px;
            padding-top: 16px;
            border-top: 1px solid rgba(255, 255, 255, 0.06);
        }}
        .review-modal::-webkit-scrollbar {{
            width: 4px;
        }}
        .review-modal::-webkit-scrollbar-track {{
            background: transparent;
        }}
        .review-modal::-webkit-scrollbar-thumb {{
            background: #27272a;
            border-radius: 2px;
        }}
        .consolidate-box {{
            margin-top: 20px;
            padding-top: 16px;
            border-top: 1px solid rgba(255, 255, 255, 0.06);
        }}
        .consolidate-label {{
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #6366f1;
            margin-bottom: 8px;
        }}
        .consolidate-hint {{
            font-size: 12px;
            color: #52525b;
            margin-bottom: 8px;
        }}
        .consolidate-textarea {{
            width: 100%;
            min-height: 80px;
            background: rgba(99, 102, 241, 0.05);
            border: 1px solid rgba(99, 102, 241, 0.2);
            border-radius: 8px;
            padding: 10px 12px;
            color: #e4e4e7;
            font-size: 13px;
            font-family: inherit;
            line-height: 1.6;
            resize: vertical;
            box-sizing: border-box;
            outline: none;
            transition: border-color 0.15s;
        }}
        .consolidate-textarea:focus {{
            border-color: rgba(99, 102, 241, 0.5);
        }}
        .consolidate-textarea::placeholder {{
            color: #3f3f46;
        }}

        /* ── History items ── */
        .history-list {{
            margin-bottom: 32px;
        }}
        .history-item {{
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 10px;
            margin-bottom: 8px;
            overflow: hidden;
            transition: border-color 0.2s ease;
        }}
        .history-item[open] {{
            border-color: rgba(255, 255, 255, 0.12);
        }}
        .history-summary {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 12px 16px;
            cursor: pointer;
            list-style: none;
            user-select: none;
        }}
        .history-summary::-webkit-details-marker {{
            display: none;
        }}
        .history-left {{
            display: flex;
            align-items: center;
            gap: 12px;
        }}
        .history-result {{
            font-size: 11px;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            min-width: 72px;
        }}
        .history-score {{
            font-size: 13px;
            font-weight: 600;
            font-variant-numeric: tabular-nums;
        }}
        .history-topic {{
            font-size: 13px;
            font-weight: 500;
            color: #d4d4d8;
        }}
        .history-right {{
            display: flex;
            align-items: center;
            gap: 12px;
        }}
        .history-paper {{
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            color: #52525b;
            background: rgba(255, 255, 255, 0.04);
            padding: 2px 8px;
            border-radius: 4px;
        }}
        .history-date {{
            font-size: 12px;
            color: #3f3f46;
            font-variant-numeric: tabular-nums;
        }}
        .history-detail {{
            padding: 0 16px 16px;
            border-top: 1px solid rgba(255, 255, 255, 0.04);
        }}
        .history-section {{
            margin-top: 12px;
        }}
        .history-section-label {{
            font-size: 11px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #52525b;
            margin-bottom: 4px;
        }}
        .history-section-content {{
            font-size: 13px;
            color: #a1a1aa;
            line-height: 1.6;
        }}

        /* ── Paper sections ── */
        .paper-section {{
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 12px;
            padding: 24px;
            margin-bottom: 16px;
        }}
        .paper-header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 12px;
        }}
        .paper-header-left {{
            display: flex;
            align-items: baseline;
            gap: 12px;
        }}
        .paper-title {{
            font-size: 15px;
            font-weight: 600;
            color: #e4e4e7;
        }}
        .paper-avg {{
            font-size: 14px;
            font-weight: 600;
            color: #6366f1;
            font-variant-numeric: tabular-nums;
        }}
        .paper-meta {{
            font-size: 12px;
            color: #3f3f46;
            font-weight: 400;
        }}

        /* ── Progress bars ── */
        .progress-bar-track {{
            background: #18181b;
            border-radius: 3px;
            height: 4px;
            overflow: hidden;
            margin-bottom: 4px;
        }}
        .progress-bar-track.thin {{
            height: 3px;
        }}
        .progress-bar-fill {{
            height: 100%;
            background: #6366f1;
            border-radius: 3px;
            transition: width 0.5s ease;
        }}

        /* ── Modules ── */
        .module {{
            margin: 20px 0 0 0;
            padding: 16px 0 0 16px;
            border-left: 1px solid rgba(255, 255, 255, 0.06);
        }}
        .module-header {{
            display: flex;
            align-items: baseline;
            justify-content: space-between;
            margin-bottom: 8px;
        }}
        .module-title {{
            font-size: 13px;
            font-weight: 500;
            color: #a1a1aa;
        }}
        .module-avg {{
            font-size: 12px;
            font-weight: 500;
            color: #52525b;
            font-variant-numeric: tabular-nums;
        }}

        /* ── Topic chips ── */
        .topics-grid {{
            display: flex;
            flex-wrap: wrap;
            gap: 6px;
            margin-top: 12px;
        }}
        .topic-chip {{
            background: rgba(255, 255, 255, 0.02);
            border: 1px solid rgba(255, 255, 255, 0.04);
            border-left: 2px solid #3f3f46;
            padding: 4px 10px 4px 8px;
            border-radius: 6px;
            display: flex;
            align-items: baseline;
            gap: 8px;
            transition: background 0.2s ease;
        }}
        .topic-chip:hover {{
            background: rgba(255, 255, 255, 0.04);
        }}
        .topic-name {{
            font-size: 12px;
            color: #a1a1aa;
            font-weight: 400;
        }}
        .topic-meta {{
            font-size: 11px;
            color: #3f3f46;
            font-weight: 400;
            font-variant-numeric: tabular-nums;
            white-space: nowrap;
        }}

        /* ── Status toast ── */
        .status {{
            background: #18181b;
            border: 1px solid rgba(99, 102, 241, 0.2);
            border-radius: 8px;
            padding: 10px 16px;
            margin-bottom: 20px;
            font-size: 13px;
            color: #a1a1aa;
            display: none;
        }}
        .status.visible {{
            display: block;
        }}
        .status.error {{
            background: rgba(239, 68, 68, 0.06);
            border-color: rgba(239, 68, 68, 0.2);
            color: #fca5a5;
        }}

        /* ── Responsive ── */
        @media (max-width: 720px) {{
            .container {{ padding: 20px 16px 48px; }}
            .header-inner {{ padding: 12px 16px; }}
            .stats-grid {{ grid-template-columns: repeat(2, 1fr); }}
            .overall-number {{ font-size: 40px; }}
            .paper-section {{ padding: 16px; }}
        }}
    </style>
</head>
<body>
    <div class="header">
        <div class="header-inner">
            <div class="header-left">
                <h1>CS Tripos</h1>
                <p>Part IA Exam Preparation</p>
            </div>
            <div class="header-actions">
                <button class="btn" onclick="location.reload()">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"/><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"/></svg>
                    Refresh
                </button>
            </div>
        </div>
    </div>

    <div class="container">
        <!-- Overall confidence -->
        <div class="overall-card">
            <div class="overall-top">
                <span class="overall-number">{overall:.1f}</span>
                <span class="overall-suffix">%</span>
            </div>
            <div class="overall-sublabel">{total_points} spec points tracked</div>
            <div class="progress-bar-overall">
                <div class="progress-bar-overall-fill" style="width: {overall}%"></div>
            </div>
        </div>

        <!-- Stats -->
        <div class="stats-grid">
            <div class="stat-cell">
                <div class="stat-value">{total_points}</div>
                <div class="stat-label">Spec points</div>
            </div>
            <div class="stat-cell">
                <div class="stat-value">{history['total']}</div>
                <div class="stat-label">Questions answered</div>
            </div>
            <div class="stat-cell">
                <div class="stat-value">{history_pct:.0f}%</div>
                <div class="stat-label">Accuracy ({history['correct']}/{history['total']})</div>
            </div>
            <div class="stat-cell">
                <div class="stat-value">{len(questions)}</div>
                <div class="stat-label">Pending on desktop</div>
            </div>
        </div>

        <div style="height: 32px"></div>

        <div id="status" class="status"></div>

        <!-- Actions -->
        <div class="action-bar">
            <button class="btn btn-primary" onclick="generateQuestions()" id="btn-gen">
                Generate Questions
                <span class="spinner" id="spin-gen"></span>
            </button>
            <button class="btn" onclick="markQuestions()" id="btn-mark"
                {'disabled' if not any(q['answered'] for q in questions) else ''}>
                Mark Answers
                <span class="spinner" id="spin-mark"></span>
            </button>
            <button class="btn" onclick="convertNudge()" id="btn-nudge">
                Convert Nudge Topics
                <span class="spinner" id="spin-nudge"></span>
            </button>
        </div>

        <!-- Questions -->
        <p class="section-label">Questions on Desktop</p>
        <div class="card">
            <div class="card-body">
                {questions_html}
            </div>
        </div>

        <!-- Recent history -->
        <p class="section-label">Recent Answers</p>
        <div class="history-list">
            {history_html}
        </div>

        <!-- Twitter report -->
        {twitter_html}

        <!-- Spec coverage -->
        <p class="section-label">Spec Coverage</p>
        {modules_sections}
    </div>

    <script>
        function showStatus(msg, isError) {{
            const el = document.getElementById('status');
            el.textContent = msg;
            el.className = 'status visible' + (isError ? ' error' : '');
        }}

        async function generateQuestions() {{
            const btn = document.getElementById('btn-gen');
            const spin = document.getElementById('spin-gen');
            btn.disabled = true;
            spin.style.display = 'inline-block';
            showStatus('Generating questions... this may take a minute.');
            try {{
                const res = await fetch('/api/generate', {{method: 'POST'}});
                const data = await res.json();
                if (data.ok) {{
                    showStatus('Questions generated! Check your desktop.');
                    setTimeout(() => location.reload(), 2000);
                }} else {{
                    showStatus('Error: ' + data.error, true);
                }}
            }} catch(e) {{
                showStatus('Error: ' + e.message, true);
            }}
            btn.disabled = false;
            spin.style.display = 'none';
        }}

        async function convertNudge() {{
            const btn = document.getElementById('btn-nudge');
            const spin = document.getElementById('spin-nudge');
            btn.disabled = true;
            spin.style.display = 'inline-block';
            showStatus('Converting nudge topics...');
            try {{
                const res = await fetch('/api/convert-nudge', {{method: 'POST'}});
                const data = await res.json();
                if (data.ok) {{
                    showStatus('Nudge topics updated — ' + data.count + ' topics resolved.');
                }} else {{
                    showStatus('Error: ' + data.error, true);
                }}
            }} catch(e) {{
                showStatus('Error: ' + e.message, true);
            }}
            btn.disabled = false;
            spin.style.display = 'none';
        }}

        async function markQuestions() {{
            const btn = document.getElementById('btn-mark');
            const spin = document.getElementById('spin-mark');
            btn.disabled = true;
            spin.style.display = 'inline-block';
            showStatus('Marking questions... this may take a minute.');
            const beforeMark = Date.now() / 1000 - 5; // 5s buffer
            try {{
                const res = await fetch('/api/mark', {{method: 'POST'}});
                const data = await res.json();
                if (data.ok) {{
                    showStatus('Marking complete! Review your results below.');
                    // Fetch newly created history items
                    const histRes = await fetch('/api/history-since?t=' + beforeMark);
                    const items = await histRes.json();
                    if (items.length > 0) {{
                        showReviewModal(items);
                    }} else {{
                        setTimeout(() => location.reload(), 2000);
                    }}
                }} else {{
                    showStatus('Error: ' + data.error, true);
                }}
            }} catch(e) {{
                showStatus('Error: ' + e.message, true);
            }}
            btn.disabled = false;
            spin.style.display = 'none';
        }}

        function showReviewModal(items) {{
            let currentIdx = 0;

            const overlay = document.createElement('div');
            overlay.className = 'review-overlay';

            function renderCard(idx) {{
                const item = items[idx];
                const result = item.result || 'UNKNOWN';
                let resultColor = '#a1a1aa';
                if (result === 'CORRECT') resultColor = '#22c55e';
                else if (result === 'PARTIAL') resultColor = '#eab308';
                else if (result === 'INCORRECT') resultColor = '#ef4444';

                const score = item.score != null ? item.score.toFixed(1) : '?';
                const esc = s => (s || '').replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/\\n/g,'<br>');

                overlay.innerHTML = `
                    <div class="review-modal">
                        <div class="review-header">
                            <div class="review-counter">${{idx + 1}} / ${{items.length}}</div>
                            <div class="review-result" style="color: ${{resultColor}}">${{result}} <span class="review-score">${{score}}</span></div>
                        </div>
                        <div class="review-topic">${{esc(item.topic_name)}}</div>
                        <div class="review-meta">${{esc(item.paper)}} · ${{esc(item.module)}}</div>

                        <div class="review-section">
                            <div class="review-section-label">Question</div>
                            <div class="review-section-content">${{esc(item.question)}}</div>
                        </div>
                        <div class="review-section">
                            <div class="review-section-label">Your Answer</div>
                            <div class="review-section-content">${{esc(item.student_answer)}}</div>
                        </div>
                        <div class="review-section">
                            <div class="review-section-label">Model Answer</div>
                            <div class="review-section-content" style="color: #d4d4d8">${{esc(item.model_answer)}}</div>
                        </div>
                        <div class="review-section">
                            <div class="review-section-label">Feedback</div>
                            <div class="review-section-content">${{esc(item.feedback)}}</div>
                        </div>
                        ${{item.student_questions ? `
                        <div class="review-section">
                            <div class="review-section-label">Your Questions (Answered)</div>
                            <div class="review-section-content">${{esc(item.student_questions)}}</div>
                        </div>` : ''}}

                        <div class="consolidate-box">
                            <div class="consolidate-label">Consolidate</div>
                            <div class="consolidate-hint">Summarise your understanding in your own words before moving on.</div>
                            <textarea
                                class="consolidate-textarea"
                                id="consolidate-input"
                                placeholder="Write something..."
                                oninput="window._onConsolidateInput(this)"
                            ></textarea>
                        </div>

                        <div class="review-actions">
                            ${{idx > 0 ? '<button class="btn" onclick="window._reviewPrev()">Back</button>' : '<div></div>'}}
                            <button class="btn btn-primary" id="review-next-btn" disabled style="opacity:0.35;cursor:not-allowed;" onclick="window._reviewNext()">
                                ${{idx < items.length - 1 ? 'Next' : 'Done'}}
                            </button>
                        </div>
                    </div>
                `;
            }}

            window._onConsolidateInput = (el) => {{
                const btn = document.getElementById('review-next-btn');
                if (!btn) return;
                const hasContent = el.value.trim().length > 0;
                btn.disabled = !hasContent;
                btn.style.opacity = hasContent ? '1' : '0.35';
                btn.style.cursor = hasContent ? 'pointer' : 'not-allowed';
            }};

            window._reviewNext = () => {{
                currentIdx++;
                if (currentIdx >= items.length) {{
                    overlay.remove();
                    location.reload();
                }} else {{
                    renderCard(currentIdx);
                }}
            }};
            window._reviewPrev = () => {{
                if (currentIdx > 0) {{
                    currentIdx--;
                    renderCard(currentIdx);
                }}
            }};

            renderCard(0);
            document.body.appendChild(overlay);
        }}
    </script>
</body>
</html>"""


def _parse_history_file(filepath):
    """Parse a single history markdown file into a dict."""
    with open(filepath) as fh:
        content = fh.read()
    item = {"file": os.path.basename(filepath)}
    for line in content.split("\n"):
        if line.startswith("# Question:"):
            item["topic_name"] = line.replace("# Question:", "").strip()
        elif line.startswith("**Paper**:"):
            item["paper"] = line.split(":", 1)[1].strip()
        elif line.startswith("**Module**:"):
            item["module"] = line.split(":", 1)[1].strip()
        elif line.startswith("**Score**:"):
            try:
                item["score"] = float(line.split(":", 1)[1].strip())
            except ValueError:
                item["score"] = 0.0
        elif line.startswith("**Date**:"):
            item["date"] = line.split(":", 1)[1].strip()
        elif line.startswith("## Result:"):
            item["result"] = line.replace("## Result:", "").strip()
    for section in ["Question", "Student Answer", "Model Answer", "Feedback", "Student Questions"]:
        marker = f"## {section}"
        if marker in content:
            start = content.index(marker) + len(marker)
            next_section = content.find("\n## ", start)
            if next_section == -1:
                item[section.lower().replace(" ", "_")] = content[start:].strip()
            else:
                item[section.lower().replace(" ", "_")] = content[start:next_section].strip()
    return item


class DashboardHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            html = build_dashboard_html()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(html.encode())
        elif self.path.startswith("/api/history-since"):
            # Return history files created after a given timestamp
            from urllib.parse import urlparse, parse_qs as qs
            params = qs(urlparse(self.path).query)
            since = float(params.get("t", [0])[0])
            items = []
            for f in sorted(glob.glob(os.path.join(HISTORY_DIR, "*.md")), key=os.path.getmtime, reverse=True):
                if os.path.getmtime(f) > since:
                    items.append(_parse_history_file(f))
                else:
                    break
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(items).encode())
        else:
            self.send_error(404)

    def do_POST(self):
        if self.path == "/api/generate":
            self._run_agent("generate")
        elif self.path == "/api/mark":
            self._run_agent("mark")
        elif self.path == "/api/convert-nudge":
            self._run_convert_nudge()
        else:
            self.send_error(404)

    def _run_convert_nudge(self):
        log("Convert Nudge: starting...")
        prompt = (
            f"Read {BASE_DIR}/convert_nudge.md and follow every step exactly. "
            f"Working directory: {BASE_DIR}. "
            f"Knowledge map: {KNOWLEDGE_MAP}."
        )
        try:
            result = subprocess.run(
                ["claude", "-p", prompt, "--model", "claude-opus-4-6",
                 "--allowedTools", "Read,Write,Bash", "--output-format", "json"],
                capture_output=True, text=True, timeout=120,
            )
            ok = result.returncode == 0
            count = 0
            nudge_topics_path = os.path.join(BASE_DIR, "nudge_topics.json")
            if ok and os.path.exists(nudge_topics_path):
                with open(nudge_topics_path) as f:
                    data = json.load(f)
                count = len(data.get("topic_ids", []))
            log(f"Convert Nudge: {'done' if ok else 'FAILED'} — {count} topics resolved")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"ok": ok, "count": count,
                                         "error": result.stderr[:300] if not ok else None}).encode())
        except subprocess.TimeoutExpired:
            log("Convert Nudge: TIMED OUT")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"ok": False, "error": "Timed out"}).encode())
        except Exception as e:
            log(f"Convert Nudge: ERROR: {e}")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"ok": False, "error": str(e)}).encode())

    def _run_agent(self, action):
        label = "Generate Questions" if action == "generate" else "Mark Questions"
        log(f"{label}: starting...")

        if action == "generate":
            prompt = (
                f"Read {BASE_DIR}/generate_questions.md and follow every step exactly. "
                f"Working directory: {BASE_DIR}. "
                f"Knowledge map: {KNOWLEDGE_MAP}. "
                f"Place question files on the desktop at {DESKTOP}/question_<N>.md"
            )
        else:
            # Find answered files so we can tell Claude exactly which ones to mark
            answered_files = [q["path"] for q in get_desktop_questions() if q["answered"]]
            if not answered_files:
                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.end_headers()
                self.wfile.write(json.dumps({"ok": False, "error": "No answered questions found"}).encode())
                log("Mark Questions: no answered questions found, skipping")
                return
            file_list = ", ".join(answered_files)
            prompt = (
                f"Read {BASE_DIR}/mark_questions.md and follow every step exactly. "
                f"Working directory: {BASE_DIR}. "
                f"Knowledge map: {KNOWLEDGE_MAP}. "
                f"Mark ONLY these specific files (they have already been answered): {file_list}. "
                f"Do NOT scan for other files. Skip Step 2 (completeness check) — these files are confirmed answered. "
                f"Save history to {HISTORY_DIR}/."
            )

        try:
            start_time = time.time()
            result = subprocess.run(
                ["claude", "-p", prompt, "--model", "claude-opus-4-6", "--allowedTools", ALLOWED_TOOLS, "--output-format", "json"],
                capture_output=True, text=True, timeout=300,
            )
            elapsed = time.time() - start_time

            # Parse JSON output for usage stats
            usage_info = ""
            output_text = ""
            try:
                data = json.loads(result.stdout)
                output_text = data.get("result", "")
                cost = data.get("total_cost_usd", 0)
                duration = data.get("duration_ms", 0) / 1000
                usage = data.get("usage", {})
                input_tokens = usage.get("input_tokens", 0) + usage.get("cache_read_input_tokens", 0)
                output_tokens = usage.get("output_tokens", 0)
                total_tokens = input_tokens + output_tokens
                usage_info = f" | {total_tokens:,} tokens (in: {input_tokens:,}, out: {output_tokens:,}) | ${cost:.4f} | {duration:.1f}s"
            except (json.JSONDecodeError, KeyError):
                output_text = result.stdout

            ok = result.returncode == 0
            status = "completed" if ok else "FAILED"
            log(f"{label}: {status} in {elapsed:.1f}s{usage_info}")
            if output_text:
                log(f"{label}: output: {output_text[:500]}")
            if not ok:
                log(f"{label}: error: {result.stderr[:500]}")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            resp = json.dumps({"ok": ok, "error": result.stderr[:500] if not ok else None})
            self.wfile.write(resp.encode())
        except subprocess.TimeoutExpired:
            log(f"{label}: TIMED OUT after 5 minutes")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"ok": False, "error": "Timed out after 5 minutes"}).encode())
        except Exception as e:
            log(f"{label}: ERROR: {e}")
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps({"ok": False, "error": str(e)}).encode())

    def log_message(self, format, *args):
        pass  # Suppress access logs


def generate_questions_background(count=10):
    """Called by the 4 AM scheduler to auto-generate daily questions."""
    log(f"Auto-generate: starting ({count} questions)...")
    prompt = (
        f"Read {BASE_DIR}/generate_questions.md and follow every step exactly. "
        f"Working directory: {BASE_DIR}. "
        f"Knowledge map: {KNOWLEDGE_MAP}. "
        f"Place question files on the desktop at {DESKTOP}/question_<N>.md. "
        f"Generate exactly {count} questions (not 10, exactly {count})."
    )
    try:
        start_time = time.time()
        result = subprocess.run(
            ["claude", "-p", prompt, "--model", "claude-opus-4-6", "--allowedTools", ALLOWED_TOOLS, "--output-format", "json"],
            capture_output=True, text=True, timeout=300,
        )
        elapsed = time.time() - start_time
        usage_info = ""
        output_text = ""
        try:
            data = json.loads(result.stdout)
            output_text = data.get("result", "")
            cost = data.get("total_cost_usd", 0)
            usage = data.get("usage", {})
            input_tokens = usage.get("input_tokens", 0) + usage.get("cache_read_input_tokens", 0)
            output_tokens = usage.get("output_tokens", 0)
            total_tokens = input_tokens + output_tokens
            usage_info = f" | {total_tokens:,} tokens | ${cost:.4f}"
        except (json.JSONDecodeError, KeyError):
            output_text = result.stdout
        status = "OK" if result.returncode == 0 else f"FAILED: {result.stderr[:200]}"
        log(f"Auto-generate: {status} in {elapsed:.1f}s{usage_info}")
        if output_text:
            log(f"Auto-generate: output: {output_text[:500]}")
    except Exception as e:
        log(f"Auto-generate error: {e}")


def _top_up_questions():
    """Check desktop and generate enough questions to reach 10."""
    existing = get_desktop_questions()
    unanswered = sum(1 for q in existing if not q["answered"])
    if unanswered >= 10:
        log(f"Skipping auto-generate: already {unanswered} unanswered questions on desktop")
    else:
        needed = 10 - unanswered
        log(f"Auto-generate: {unanswered} unanswered on desktop, generating {needed} more to reach 10")
        generate_questions_background(count=needed)


def daily_question_scheduler():
    """Background thread: generates questions at 4 AM and 4 PM daily."""
    from datetime import timedelta
    SCHEDULE_HOURS = [4, 16]  # 4 AM and 4 PM

    while True:
        now = datetime.now()
        # Find the next scheduled time
        targets = []
        for hour in SCHEDULE_HOURS:
            t = now.replace(hour=hour, minute=0, second=0, microsecond=0)
            if t <= now:
                t += timedelta(days=1)
            targets.append(t)
        next_target = min(targets)
        wait = (next_target - now).total_seconds()
        log(f"Next auto-generate at {next_target.strftime('%H:%M')} ({wait / 3600:.1f} hours)")
        time.sleep(wait)
        _top_up_questions()


def main():
    # Start daily question scheduler
    scheduler = threading.Thread(target=daily_question_scheduler, daemon=True)
    scheduler.start()

    server = HTTPServer(("127.0.0.1", PORT), DashboardHandler)
    log(f"Dashboard running at http://localhost:{PORT}")
    log(f"Knowledge map: {KNOWLEDGE_MAP}")
    log(f"Questions go to: {DESKTOP}/question_*.md")
    log(f"Auto-generates 10 questions daily at 4:00 AM")
    log(f"Log file: {LOG_FILE}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        log("Dashboard stopped.")
        server.server_close()


if __name__ == "__main__":
    main()
