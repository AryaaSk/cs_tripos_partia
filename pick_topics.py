#!/usr/bin/env python3
"""
Pick topics for study questions using true randomness.
Usage: python3 pick_topics.py [N]
Outputs JSON with new_questions, nudge_questions, and recall_questions arrays.

Split per question slot (random number 0-1):
  0.0 - 0.3 → nudge question (from nudge_questions.md)
  0.3 - 0.7 → new question  (tier/recency priority system)
  0.7 - 1.0 → recall question (previously scored < 0.8)

Within new questions, each slot independently rolls another random number:
  0.0 - 0.25 → NST Maths topic
  0.25 - 1.0 → CS topic (P1/P2/P3)
This reflects NST Maths being 25% of the course load.
"""

import json
import os
import re
import random
import sys
from collections import defaultdict
from datetime import date, datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KNOWLEDGE_MAP = os.path.join(BASE_DIR, "knowledge_map.json")
HISTORY_DIR = os.path.join(BASE_DIR, "history")
NUDGE_TOPICS_FILE = os.path.join(BASE_DIR, "nudge_topics.json")

N = int(sys.argv[1]) if len(sys.argv) > 1 else 10
today = date.today()


# ── Helpers ──────────────────────────────────────────────────────────────────

def days_since(date_str):
    if not date_str:
        return 9999
    try:
        d = datetime.strptime(date_str[:10], "%Y-%m-%d").date()
        return (today - d).days
    except Exception:
        return 9999


def recency_group(days):
    """A = stale/never (7+ days), B = moderate (3-7 days), C = recent (0-3 days)."""
    if days >= 7:
        return "A"
    elif days >= 3:
        return "B"
    else:
        return "C"


def tier(topic):
    conf = topic.get("confidence", 0)
    tested = topic.get("times_tested", 0)
    freq_str = topic.get("frequency", "0/16")
    try:
        freq = int(freq_str.split("/")[0])
    except Exception:
        freq = 0
    if tested == 0:
        return 1
    elif conf < 0.3:
        return 2
    elif freq >= 10 and conf < 0.5:
        return 3
    elif conf <= 0.7:
        return 4
    else:
        return 5


# ── Load knowledge map ────────────────────────────────────────────────────────

with open(KNOWLEDGE_MAP) as f:
    km = json.load(f)

topic_index = {}  # topic_id -> full topic dict
all_topics = []
for paper_id, paper in km.get("papers", {}).items():
    for module_name, mod in paper.get("modules", {}).items():
        for topic_id, topic in mod.get("topics", {}).items():
            t = {
                "topic_id": topic_id,
                "paper": paper_id,
                "module": module_name,
                "topic_name": topic.get("name", topic_id),
                "confidence": topic.get("confidence", 0),
                "times_tested": topic.get("times_tested", 0),
                "last_tested": topic.get("last_tested", None),
                "frequency": topic.get("frequency", "0/16"),
                "description": topic.get("description", ""),
            }
            all_topics.append(t)
            topic_index[topic_id] = t


# ── Load nudge topics from pre-resolved nudge_topics.json ────────────────────
# Run convert_nudge.md via claude -p to regenerate this file whenever
# nudge_questions.md changes.

nudge_pool = []
if os.path.exists(NUDGE_TOPICS_FILE):
    with open(NUDGE_TOPICS_FILE) as f:
        nudge_data = json.load(f)
    for tid in nudge_data.get("topic_ids", []):
        if tid in topic_index:
            nudge_pool.append(topic_index[tid])
else:
    print("[nudge] nudge_topics.json not found — run 'Convert Nudge Topics' in the dashboard", file=sys.stderr)


# ── Load history for recall candidates ───────────────────────────────────────

history_files = sorted([f for f in os.listdir(HISTORY_DIR) if f.endswith(".md")])[-50:]
recall_candidates = {}

for fname in history_files:
    m = re.match(r"(\d{4}-\d{2}-\d{2})_\d{2}-\d{2}_(.+)\.md$", fname)
    if not m:
        continue
    topic_id = m.group(2)
    if topic_id not in topic_index:
        continue
    fpath = os.path.join(HISTORY_DIR, fname)
    try:
        with open(fpath) as f:
            content = f.read()
    except Exception:
        continue
    score_match = re.search(r"\*\*Score\*\*[:\s]+([0-9.]+)", content)
    if not score_match:
        score_match = re.search(r"Score[:\s]+([0-9.]+)", content)
    if not score_match:
        continue
    try:
        score = float(score_match.group(1))
    except Exception:
        continue
    meta = topic_index[topic_id]
    recall_candidates[topic_id] = {
        "topic_id": topic_id,
        "paper": meta["paper"],
        "module": meta["module"],
        "topic_name": meta["topic_name"],
        "last_score": score,
        "description": meta["description"],
    }

recall_pool = [v for v in recall_candidates.values() if v["last_score"] < 0.8]
random.shuffle(recall_pool)
random.shuffle(nudge_pool)


# ── Determine slot types via per-question random rolls ────────────────────────

n_nudge = 0
n_new = 0
n_recall = 0

for _ in range(N):
    r = random.random()
    if r < 0.30:
        n_nudge += 1
    elif r < 0.70:
        n_new += 1
    else:
        n_recall += 1

# Cap to available pools, overflow goes to new
if n_recall > len(recall_pool):
    overflow = n_recall - len(recall_pool)
    n_recall = len(recall_pool)
    n_new += overflow
if n_nudge > len(nudge_pool):
    overflow = n_nudge - len(nudge_pool)
    n_nudge = len(nudge_pool)
    n_new += overflow


# ── Select recall questions ───────────────────────────────────────────────────

recall_selected = recall_pool[:n_recall]
selected_ids = {r["topic_id"] for r in recall_selected}


# ── Select nudge questions (random from nudge pool, skip already selected) ───

nudge_selected = []
for t in nudge_pool:
    if len(nudge_selected) >= n_nudge:
        break
    if t["topic_id"] in selected_ids:
        continue
    nudge_selected.append(t)
    selected_ids.add(t["topic_id"])

# If nudge pool exhausted before filling slots, convert remainder to new
n_new += n_nudge - len(nudge_selected)


# ── Select new questions (tier/recency/spread) ────────────────────────────────
#
# NST Maths weighting: NST Maths represents 25% of the course, so each new
# question slot independently rolls NST vs CS. r < 0.25 → NST Maths, else CS.
# This is applied AFTER the nudge/new/recall split.

NST_PAPERS = {"NST_Maths_P1", "NST_Maths_P2"}

def is_nst(topic):
    return topic["paper"] in NST_PAPERS

new_pool_full = [t for t in all_topics if t["topic_id"] not in selected_ids]
for t in new_pool_full:
    t["tier"] = tier(t)
    t["days_since"] = days_since(t["last_tested"])
    t["group"] = recency_group(t["days_since"])

# Decide per-slot whether each new question is NST or CS
slot_groups = []  # list of "nst" or "cs"
for _ in range(n_new):
    slot_groups.append("nst" if random.random() < 0.25 else "cs")

# Build separate buckets for NST and CS
def build_buckets(pool):
    b = defaultdict(list)
    for t in pool:
        b[(t["tier"], t["group"])].append(t)
    for key in b:
        random.shuffle(b[key])
    return b

nst_pool = [t for t in new_pool_full if is_nst(t)]
cs_pool = [t for t in new_pool_full if not is_nst(t)]
nst_buckets = build_buckets(nst_pool)
cs_buckets = build_buckets(cs_pool)

max_per_paper = 2
max_per_module = 1
paper_counts = defaultdict(int)
module_counts = defaultdict(int)
new_selected = []
selected_new_ids = set()

def try_select(buckets, pass_relaxed):
    """Pick one topic from buckets respecting spread limits. Returns topic or None."""
    bucket_keys = sorted(buckets.keys())
    for key in bucket_keys:
        for t in buckets[key]:
            if t["topic_id"] in selected_new_ids | selected_ids:
                continue
            mod_limit = 2 if pass_relaxed else max_per_module
            if paper_counts[t["paper"]] >= max_per_paper:
                continue
            if module_counts[t["module"]] >= mod_limit:
                continue
            return t
    return None

# Fill slots in order, respecting NST/CS assignment per slot
for pass_relaxed in [False, True]:
    if len(new_selected) >= n_new:
        break
    for slot_idx in range(n_new):
        if slot_idx < len(new_selected):
            continue
        group = slot_groups[slot_idx]
        primary = nst_buckets if group == "nst" else cs_buckets
        fallback = cs_buckets if group == "nst" else nst_buckets
        t = try_select(primary, pass_relaxed)
        if t is None:
            # Fallback to the other group if primary exhausted
            t = try_select(fallback, pass_relaxed)
        if t is not None:
            new_selected.append(t)
            selected_new_ids.add(t["topic_id"])
            paper_counts[t["paper"]] += 1
            module_counts[t["module"]] += 1

# Last resort: ignore spread if still short
if len(new_selected) < n_new:
    all_remaining = [t for t in new_pool_full if t["topic_id"] not in selected_new_ids | selected_ids]
    new_selected.extend(all_remaining[:n_new - len(new_selected)])


# ── Output ────────────────────────────────────────────────────────────────────

result = {
    "n_requested": N,
    "n_nudge": len(nudge_selected),
    "n_new": len(new_selected),
    "n_recall": len(recall_selected),
    "nudge_questions": nudge_selected,
    "new_questions": new_selected,
    "recall_questions": recall_selected,
}

print(json.dumps(result, indent=2))
