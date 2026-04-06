# Convert Nudge Topics

Convert the plain-English topics in nudge_questions.md into knowledge map topic IDs.

## Step 1: Read inputs

1. Read `~/Desktop/CS_tripos/nudge_questions.md` — these are plain-English study topics the student wants to focus on. Lines starting with `#` are comments, ignore them.
2. Read `~/Desktop/CS_tripos/knowledge_map.json` — this contains all topic IDs, names, and descriptions.

## Step 2: Match each query to topic IDs

For each non-comment line in nudge_questions.md, find ALL matching topic IDs in the knowledge map.

Matching rules:
- Use semantic understanding, not just keyword matching. "The potential method" should match `alg_amortised_analysis` because amortised analysis uses the potential method.
- A broad query like "Java design patterns" should match ALL individual pattern topics (singleton, observer, strategy, etc.).
- A specific query like "Bellman-Ford algorithm" should match just that one topic.
- If a query spans multiple related topics (e.g., "covariance and invariance in Java"), include all relevant topic IDs.
- Only include topic IDs that actually exist in the knowledge map. Do not invent IDs.
- If a query has no match, skip it silently.

## Step 3: Write nudge_topics.json

Write the result to `~/Desktop/CS_tripos/nudge_topics.json` in this exact format:

```json
{
  "generated_from": "nudge_questions.md",
  "mappings": [
    { "query": "<original plain-English line>", "topic_ids": ["id1", "id2"] },
    ...
  ],
  "topic_ids": ["id1", "id2", "id3", ...]
}
```

The `topic_ids` array at the top level is the flat deduplicated list of all matched IDs — this is what pick_topics.py reads. The `mappings` array is for human inspection.

## Step 4: Confirm

Print a summary showing each query and which topic IDs it matched.
