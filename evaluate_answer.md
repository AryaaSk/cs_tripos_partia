# Evaluate Answer

This file defines how to evaluate a student's answer and update confidence. It is referenced by both `mark_questions.md` and `STUDY_MODE.md` — do not duplicate this logic elsewhere.

## Step 1: Generate the Model Answer

Write a concise, correct model answer (2-5 sentences). This should be the ideal answer a student would give if they fully understood the topic.

## Step 2: Score the Answer

Compare the student's answer against both the original question and the model answer. Assign a score from 0.0 to 1.0:

| Score | Meaning | Criteria |
|---|---|---|
| 1.0 | Perfect | Covers all key points, no errors, demonstrates deep understanding |
| 0.8 | Strong | Covers most key points, minor omissions or imprecisions, clearly understands the concept |
| 0.6 | Decent | Gets the core idea right but missing important details or has a minor misconception |
| 0.4 | Partial | Shows some understanding but significant gaps or errors |
| 0.2 | Weak | Vaguely related but fundamentally incomplete or confused |
| 0.0 | Wrong | Completely incorrect, blank, or demonstrates no understanding |

Use the full range. Don't default to 0.0, 0.5, or 1.0 — be precise. A student who gets 80% of the answer right but misses one key detail is a 0.7 or 0.8, not a 0.6.

## Step 3: Derive a Result Label

From the score:
- **CORRECT**: score >= 0.8
- **PARTIAL**: 0.3 <= score < 0.8
- **INCORRECT**: score < 0.3

This label is for display and history purposes. The actual confidence update uses the numerical score.

## Step 4: Update Confidence

Read the current confidence value and times_tested for this topic from knowledge_map.json.

Calculate the new confidence using an exponential moving average:

```
weight = 0.3
new_confidence = (1 - weight) * old_confidence + weight * score
```

This means:
- Each new answer contributes 30% to the new confidence, previous history contributes 70%
- A single wrong answer won't destroy a strong track record
- A single right answer won't inflate confidence on a weak topic
- Consistent performance in either direction moves the score steadily
- Recent performance matters more than old performance

Also update:
- `times_tested` += 1
- `times_correct` += 1 only if score >= 0.8 (CORRECT)
- `last_tested` = today's date (YYYY-MM-DD)

Then update `overall_confidence` as the mean of all individual confidence scores across the entire knowledge map.

Write the updated knowledge_map.json.

## Step 5: Extract Content from Image/File Links

Before saving to history, scan the student's answer for any references to local files or images. These may appear as:
- Absolute paths: `/Users/...`, `~/...`
- File URLs: `file:///...`
- Markdown image syntax: `![...](path)`
- Plain filenames with image extensions: `.png`, `.jpg`, `.jpeg`, `.gif`, `.webp`, `.pdf`

For each local file reference found:
1. Read/view the file using the Read tool (the tool can handle images and PDFs directly)
2. Extract all visible content — handwritten notes, diagrams, text, equations, etc.
3. In the history file's "Student Answer" section, replace the link/reference with the extracted content inline, clearly marked:

```
[Image: /path/to/file.png]
<extracted content: describe what is shown — text transcribed verbatim, diagrams described, equations written out>
```

If the file cannot be read (missing, inaccessible), note it: `[Image: /path/to/file.png — file not found]`

The goal is that the history file is fully self-contained — no dead links.

## Step 6: Save to History

**If marking a question_*.md file from the desktop:**

Move (not copy) the existing `.txt` file to `~/Desktop/CS_tripos/history/YYYY-MM-DD_HH-MM_<topic_id>.md`. The file already contains the question metadata (PAPER, MODULE, TOPIC, TOPIC_NAME), the question text, and the student's answer. Append the following to the end of the file:

```markdown

## Model Answer
<the correct answer>

## Result: <CORRECT / PARTIAL / INCORRECT>

**Score**: <0.0 - 1.0>

## Feedback
<specific feedback: what was right, what was wrong, what to review>
```

Then add the metadata headers at the top if they aren't already in the standard format. The final file should have this structure:

```markdown
# Question: <topic name>
**Paper**: <paper>
**Module**: <module>
**Topic ID**: <topic_id>
**Date**: <date and time>
**Score**: <0.0 - 1.0>

## Question
<the question>

## Student Answer
<what they wrote/said>

## Model Answer
<the correct answer>

## Result: <CORRECT / PARTIAL / INCORRECT>

## Feedback
<specific feedback: what was right, what was wrong, what to review>

## Student Questions
<If the student asked any questions within their answer (e.g., "is this right?", "does this also apply to X?", "I'm not sure about Y — can you explain?"), answer ALL of them here. If the student didn't ask any questions, omit this section entirely.>
```

**If in STUDY_MODE (conversational, no .md file):**

Create a new file at `~/Desktop/CS_tripos/history/YYYY-MM-DD_HH-MM_<topic_id>.md` with the full structure above, since there's no existing file to move.
