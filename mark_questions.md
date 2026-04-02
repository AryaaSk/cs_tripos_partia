 # Mark Questions

You are marking study questions for Cambridge CS Tripos Part IA exam preparation.

## Step 1: Load State

1. Read the knowledge map at /Users/aryaask/Desktop/CS_tripos/knowledge_map.json
2. Read the evaluation instructions at /Users/aryaask/Desktop/CS_tripos/evaluate_answer.md
3. Find all question_*.md files on the desktop: /Users/aryaask/Desktop/question_*.md

## Step 2: Check Completeness

For each question file, check if there is an answer written below the "YOUR ANSWER" line.

- If the answer section is empty or only whitespace → SKIP this question. Leave the file on the desktop.
- If there is an answer written → proceed to mark it.

If ALL questions are incomplete, output "No completed questions found. Answer some questions first!" and stop.

## Step 3: Mark Each Completed Question

For each completed question:

1. Read the TOPIC field to identify which spec point this tests
2. Read the student's answer
3. Follow evaluate_answer.md exactly — generate model answer, score 0.0-1.0, derive result label, update confidence using the EMA formula, save to history

## Step 4: Clean Up

Delete the marked question files from the desktop (only the ones that were answered and marked — leave unanswered ones).

## Step 5: Output Summary

Print a summary:
- How many questions marked
- Scores for each question (topic + score + result label)
- Which topics improved
- Which topics need more work
- Overall confidence change
- How many unanswered questions remain on desktop
