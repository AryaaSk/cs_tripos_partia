# CS Tripos Study System

Adaptive exam prep system for Cambridge Computer Science Part IA. An AI agent generates daily questions targeting your weakest topics, marks your answers, and tracks your progress across 297 spec points.

## What's in here

```
CS_tripos/
  dashboard.py              # Local web dashboard — start here
  knowledge_map.json        # 297 spec points with confidence scores (0-1)
  generate_questions.md     # Instructions Claude follows to generate questions
  mark_questions.md         # Instructions Claude follows to mark answers
  history/                  # Every question + answer permanently stored
  specs/                    # Detailed specifications from 8 years of past papers
    P1_spec.md              # CS Paper 1 spec
    P2_spec.md              # CS Paper 2 spec
    P3_spec.md              # CS Paper 3 spec
    NST_Maths_P1_spec.md    # NST Maths Paper 1 spec
    NST_Maths_P2_spec.md    # NST Maths Paper 2 spec
    CS_combined_spec.md     # Combined CS spec (P1+P2+P3)
    CS_combined_spec.pdf    # Shareable PDF version
    NST_Maths_combined_spec.md   # Combined Maths spec
    NST_Maths_combined_spec.pdf  # Shareable PDF version
  exam_questions/           # Raw past papers (2018-2025)
    P1/                     # CS Paper 1 PDFs
    P2/                     # CS Paper 2 PDFs
    P3/                     # CS Paper 3 PDFs
    NST_Maths_P1/           # NST Maths Paper 1 PDFs
    NST_Maths_P2/           # NST Maths Paper 2 PDFs
  exam_questions_old/       # Older past papers (2010-2017) for gap analysis
    P1/, P2/, P3/
    NST_Maths_P1/, NST_Maths_P2/
    *_old_spec.md           # Specs for old papers + gap analysis
```

## How to use it

### 1. Start the dashboard

```bash
python3 ~/Desktop/CS_tripos/dashboard.py
```

Open http://localhost:5050 in your browser. Keep this running — it serves the dashboard and handles the daily auto-generation cron.

### 2. Generate questions

Two ways:

**Manual:** Click **"Generate Questions"** on the dashboard.

**Automatic:** The dashboard has a built-in cron scheduler that generates 10 fresh questions at **4:00 AM daily**. If there are unanswered questions still on your desktop, it skips generation to avoid piling up.

Either way, question files appear on your desktop as `question_1.md`, `question_2.md`, etc.

### 3. Answer questions

Open each `.md` file on your desktop. Write your answer below the `YOUR ANSWER` line. Save the file.

Each question is designed to take 2-5 minutes. You either know it or you don't.

### 4. Mark questions

Click **"Mark Questions"** on the dashboard. Claude:
- Reads your answers
- Skips any unanswered questions (leaves them on desktop)
- Generates a model answer for each
- Scores: CORRECT / PARTIAL / INCORRECT
- Updates the knowledge map — confidence only goes UP on correct answers
- Saves everything to `history/`
- Deletes marked questions from desktop

### 5. See your reward

Once ALL questions on your desktop are answered and marked, the dashboard unlocks the latest AI news daily report from the Twitter agent (if running at `~/Desktop/Twitter_Agent/`).

### 6. Repeat daily

The knowledge map evolves with every session. Early sessions cover broad ground. Later sessions drill your weak spots. The system gets more targeted over time.

## How dashboard.py works

The dashboard is a single Python file with no dependencies (just stdlib). Here's what happens when you run it:

### Startup

```
python3 dashboard.py
        │
        ├── Starts HTTP server on localhost:5050
        │
        └── Spawns background thread: daily_question_scheduler()
                │
                └── Calculates seconds until next 4:00 AM
                    └── Sleeps until then
                    └── Checks: are there unanswered questions on desktop?
                        ├── Yes → skips generation, waits another 24h
                        └── No  → runs claude -p with generate_questions.md
                                  └── Waits another 24h, repeats
```

### When you open localhost:5050

```
Browser GET /
    │
    └── build_dashboard_html()
            │
            ├── load_knowledge_map()     → reads knowledge_map.json
            ├── get_desktop_questions()  → globs ~/Desktop/question_*.md
            │                              checks each for answer content
            ├── get_latest_twitter_report() → reads latest DAILY_REPORTS/*.md
            ├── get_history_stats()      → counts CORRECT/PARTIAL/INCORRECT in history/
            │
            └── Renders a single HTML page with:
                - Overall confidence % + progress bar
                - Stats boxes (spec points, questions answered, accuracy, pending)
                - Generate / Mark / Refresh buttons
                - List of question files on desktop (answered vs unanswered)
                - Twitter report (locked until all questions answered)
                - Per-paper, per-module, per-topic breakdown with progress bars
```

### When you click "Generate Questions"

```
Browser POST /api/generate
    │
    └── subprocess.run(
            claude -p "Read generate_questions.md and follow every step..."
            --allowedTools "Bash,Read,Write,Edit,Glob,Grep,WebSearch,WebFetch"
        )
        │
        Claude in print mode:
        ├── Reads generate_questions.md (the instructions)
        ├── Reads knowledge_map.json (current state)
        ├── Checks desktop for existing question_*.md (to avoid overwriting)
        ├── Reads last 3 history files (to avoid recent duplicates)
        ├── Selects 10 topics using priority system:
        │   1. Never tested (times_tested = 0)
        │   2. Low confidence + high exam frequency
        │   3. Not tested in 5+ days
        │   4. Medium confidence needing reinforcement
        ├── Generates a question for each topic
        └── Writes question_N.md files to ~/Desktop/
```

### When you click "Mark Questions"

```
Browser POST /api/mark
    │
    └── subprocess.run(
            claude -p "Read mark_questions.md and follow every step..."
            --allowedTools "Bash,Read,Write,Edit,Glob,Grep,WebSearch,WebFetch"
        )
        │
        Claude in print mode:
        ├── Reads mark_questions.md (the instructions)
        ├── Reads knowledge_map.json
        ├── Finds all question_*.md on desktop
        ├── For each file:
        │   ├── Check if answer is written → skip if empty
        │   ├── Generate model answer
        │   ├── Evaluate: CORRECT / PARTIAL / INCORRECT
        │   ├── Save to history/ as YYYY-MM-DD_HH-MM_<topic>.md
        │   └── Delete the question file from desktop
        ├── Updates knowledge_map.json:
        │   ├── CORRECT → times_correct++ → confidence = correct/tested (goes up)
        │   ├── PARTIAL → confidence = correct/tested (goes down)
        │   └── INCORRECT → confidence = correct/tested (goes down)
        └── Returns summary to dashboard
```

### The 4 AM cron (built into dashboard.py)

```
daily_question_scheduler() [background thread]
    │
    └── Loop forever:
        ├── Calculate seconds until next 4:00 AM
        ├── time.sleep(seconds)
        ├── Check desktop for unanswered questions
        │   ├── If unanswered exist → skip, log, wait 24h
        │   └── If clear → run generate_questions_background()
        │       └── subprocess.run(claude -p "Read generate_questions.md...")
        └── Repeat
```

This means as long as dashboard.py is running, you'll have fresh questions every morning. If you didn't finish yesterday's questions, it won't generate new ones until you do.

## How the knowledge map works

Each of the 297 spec points has:
- **confidence** (0.0 - 1.0): `times_correct / times_tested`
- **times_tested**: how many times you've been asked about this
- **times_correct**: how many times you got it right
- **last_tested**: when this was last asked
- **frequency**: how often this appears in real exams (e.g. "8/8")

Confidence only increases when you answer correctly. Getting it wrong brings the ratio down naturally. The question generator prioritises:
1. Never-tested topics (times_tested = 0)
2. Low confidence + high exam frequency
3. Topics not tested in 5+ days
4. Medium confidence topics that need reinforcement

## Coverage

| Paper | Modules | Spec Points |
|---|---|---|
| P1 | FoCS, OOP, Probability, Algorithms | ~86 |
| P2 | Digital Electronics, OS, Software & Security Eng, Discrete Maths | ~61 |
| P3 | Databases, Graphics, Interaction Design, ML | ~49 |
| NST Maths P1 | Complex Numbers, Integration, ODEs, Taylor Series, Linear Algebra, Probability, etc. | ~54 |
| NST Maths P2 | Vector Calculus, Scalar Fields, ODEs, Linear Algebra, Fourier, PDEs, etc. | ~40 |
| **Total** | | **~297** |

## Specs

The specs were generated by analyzing all past papers from 2018-2025 (and cross-referenced against 2010-2017 for gap analysis). They include:
- Year-by-year breakdown of every question
- Frequency analysis (how often each topic appears)
- Must-know priority lists
- Trend analysis (topics increasing/decreasing over time)
- Cross-paper overlap analysis (in combined specs)
- Recommended study order based on dependencies

The PDF versions in `specs/` are formatted for sharing.

## Requirements

- Python 3 (for the dashboard server)
- Claude Code CLI (`claude` command available in PATH)
- That's it — no other dependencies
