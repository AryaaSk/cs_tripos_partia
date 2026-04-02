# Generate Questions

You are generating study questions for Cambridge CS Tripos Part IA exam preparation.

## Step 1: Load State

1. Read the knowledge map at /Users/aryaask/Desktop/CS_tripos/knowledge_map.json
2. Check the desktop for any existing question files (question_*.md) — note the highest number so you don't overwrite them
3. Read the last 10 files in /Users/aryaask/Desktop/CS_tripos/history/ to see what was recently tested

## Step 2: Select Topics and Question Mix

You are generating N questions (default 10 unless told otherwise). Split them into **new questions** and **active recall questions**:

- **80% new questions**: Fresh questions on topics selected by the priority system below.
- **20% active recall**: Questions that revisit topics from history where the student previously scored < 0.8. Ask a SIMILAR but NOT identical question — test the same concept from a different angle.

Round to the nearest whole number. For example:
- 10 questions → 8 new, 2 recall
- 5 questions → 4 new, 1 recall
- 3 questions → 3 new, 0 recall
- 1 question → 1 new, 0 recall

### Priority system for NEW questions:

1. **Never tested** (times_tested = 0) — highest priority. Cover new ground.
2. **Low confidence** (confidence < 0.3) — these need reinforcement.
3. **High frequency, low confidence** — topics that appear often in exams but you're weak on.
4. **Not tested recently** — if last_tested is more than 5 days ago, resurface it.
5. **Medium confidence** (0.3-0.7) — keep drilling until solid.
6. **High confidence** (> 0.7) — only revisit occasionally to prevent decay.

Spread questions across different papers and modules — don't cluster them all on one topic area.

### Selecting ACTIVE RECALL questions:

1. Look through history files for topics where the student scored < 0.8 (PARTIAL or INCORRECT)
2. Pick from these candidates with EQUAL weighting — do NOT prefer topics that have been recalled more often. Every topic with a past failure is equally likely to be picked. This prevents a feedback loop where the same topic keeps getting recalled.
3. If a topic has already been recalled (has RECALL: yes entries in history) AND the most recent recall score was >= 0.8, do NOT recall it again — the student has demonstrated they learned it.
4. Ask about the SAME concept but phrase the question differently — different angle, different example, or ask them to explain it in a different way
5. Mark these questions with `RECALL: yes` in the question file so the student knows it's a revisit

## Step 3: Generate Questions

For each selected spec point, write a concise conceptual question. The question should:

- Test UNDERSTANDING, not exam technique
- Be answerable in 2-5 minutes
- Have a clear, definitive correct answer
- Not require writing full proofs (but can ask "outline the key steps of a proof")
- Match the style and depth of what Cambridge actually tests

Question types to use:
- "Explain..." — test conceptual understanding
- "What is the time complexity of X and why?"
- "What happens when..."
- "Compare X and Y"
- "Give an example of..."
- "Why does X work / not work?"
- "Define X and state its key properties"
- "What are the steps of algorithm X?"

For active recall questions, explicitly vary the angle from the previous question on that topic. If they were asked to define something last time, ask them to apply it this time. If they were asked for steps, ask them why a step is necessary.

## Step 4: Write Question Files

Check the desktop for existing question_*.md files. Find the highest existing number N. Start numbering from N+1.

For each question, create a file on the desktop:

`/Users/aryaask/Desktop/question_<NUMBER>.md`

Format:
```
PAPER: <P1/P2/P3/NST_Maths_P1/NST_Maths_P2>
MODULE: <module name>
TOPIC: <topic_id from knowledge map>
TOPIC_NAME: <human readable name>
RECALL: <yes/no>

QUESTION:
<The question text>

---
YOUR ANSWER (write below this line):

```

Number them sequentially starting from the next available number.

## Step 5: Confirm

After creating all files, output a summary of what topics you selected, how many are new vs recall, and why.
