# Generate Questions

You are generating study questions for Cambridge CS Tripos Part IA exam preparation.

## Step 1: Select Topics via Python Script

Run this command to select topics using true randomness:

```
python3 ~/Desktop/CS_tripos/pick_topics.py <N>
```

Where `<N>` is the number of questions to generate (default 10 unless told otherwise).

The script handles all topic selection logic: priority tiers, recency weighting, paper/module spread enforcement, recall candidate selection, and **NST Maths weighting (25% NST / 75% CS within new questions)**. Trust its output completely — do not second-guess or re-select topics.

The output is JSON with three arrays:
- `nudge_questions` — topics the student specifically wants to focus on (from `nudge_questions.md`)
- `new_questions` — fresh topics selected by tier/recency priority
- `recall_questions` — topics the student previously struggled on (score < 0.8), to revisit from a new angle

The split is determined by per-question random rolls: ~30% nudge, ~40% new, ~30% recall.

## Step 2: Check Existing Question Files

Check the desktop for existing `question_*.md` files. Find the highest existing number N. Start numbering from N+1.

## Step 3: Generate Questions

For each topic in the script output, use the `description` field to understand exactly what the topic covers — this is the spec definition. Write a question that targets that specific content. The question should be scoped to what the description says, not broader.

Each question should:

- Tests **understanding and reasoning**, not surface-level recall
- Is answerable in 2–5 minutes
- Has a clear correct answer
- Does not require writing full proofs (but may ask "outline the key steps")

**Difficulty — aim slightly above comfortable:**
- Prefer questions that probe **why** something works, not just what it is
- Prefer **edge cases, failure modes, and tradeoffs** over straightforward definitions
- Prefer questions where a student who half-understands will give a partially wrong answer
- Avoid questions with a one-sentence correct answer
- Definitions are only acceptable if the definition itself is subtle or often confused

Good question types:
- "Why does X work / fail in the case of Y?"
- "What is the time complexity of X and why? What happens if [condition changes]?"
- "Compare X and Y — when would you choose one over the other?"
- "What are the key invariants / preconditions for X to be correct?"
- "Give an example where X would fail / give a wrong result"
- "Explain the relationship between X and Y"
- "What happens when [edge case]?"
- "Outline the key steps of algorithm X and explain why step Y is necessary"

For **nudge questions** (`nudge_questions` array):
- These are topics the student flagged as wanting to focus on — treat them like new questions
- Mark with `RECALL: no`
- Use the same difficulty calibration and question types as new questions

For **recall questions** (`recall_questions` array):
- Vary the angle from the previous question — if they defined something last time, ask them to apply it; if they explained a mechanism, ask about a tradeoff or edge case
- Do NOT mention what mistake the student made last time
- Do NOT include the previous score or any hints about what went wrong
- Mark these with `RECALL: yes`

## Step 4: Write Question Files

Create each file at `/Users/aryaask/Desktop/question_<NUMBER>.md`

Format:
```
PAPER: <P1/P2/P3/NST_Maths_P1/NST_Maths_P2>
MODULE: <module name>
TOPIC: <topic_id from the script output>
TOPIC_NAME: <human readable name>
RECALL: <yes/no>

QUESTION:
<The question text>

---
YOUR ANSWER (write below this line):

```

## Step 5: Confirm

After creating all files, output a brief summary:
- How many new vs recall questions
- Which papers were covered
- Why the script selected each topic (one line each, based on the tier/group in the JSON output)
