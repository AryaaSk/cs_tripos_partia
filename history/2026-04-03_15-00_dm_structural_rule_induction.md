# Question: Discrete Maths Structural Rule Induction
**Paper**: P2
**Module**: Discrete Mathematics
**Topic ID**: dm_structural_rule_induction
**Date**: 2026-04-03 15:00
**Score**: 0.7

## Question
Consider the inductively defined set S of binary strings, defined by:
- Axiom: the empty string epsilon is in S.
- Rule: if w is in S, then 0w1 is in S.
- Rule: if w is in S, then 1w0 is in S.
- Rule: if u and v are both in S, then uv (concatenation) is in S.

(a) List all strings in S of length <= 4.
(b) Characterise S in one sentence (what property do all strings in S share?).
(c) Using rule induction on the definition of S, prove that every string in S has an equal number of 0s and 1s.

## Student Answer

[Image: /Users/aryaask/Desktop/Working-2632.jpg]
<extracted content: Part (a) — Derivation tree starting from epsilon. Applies Rule 1 (w/0w1) and Rule 2 (w/1w0) to epsilon to get 01 and 10. From 01: 0011 (rule 1), 1010 (rule 2). From 10: 0101 (rule 1), 1100 (rule 2). Then applies Rule 3 to every pair of length-2 strings (01,10) and (10,01), giving 0110 and 1001. Concludes: S_4 = {ε, 01, 10, 0011, 1010, 0101, 1100, 0110, 1001}. Also writes Denary(S_4) = {0, 1, 2, 3, 10, 5, 12, 6, 9}. Part (b): "All strings in S have the same number of 1s and 0s. (*)">

[Image: /Users/aryaask/Desktop/Working-2633.jpg]
<extracted content: Part (c) — "Use rule induction to prove (*) for all strings in S." Base case: "The empty string has 0 0s and 0 1s." Induction: "Assume a string w ∈ S satisfies (*)." Rule 1 (w/0w1): "The new string 0w1 also satisfies (*), as an equal number of 0s and 1s were concatenated." Rule 2 (w/1w0): "Similarly, the new string 1w0 also preserves the (*) property." Rule 3: "Assume u, v ∈ S are only defined by previous rules and base cases. Therefore u and v satisfy (*). u,v / uv: The new string uv will also satisfy (*) as we add equal numbers of 1s and 0s from the already-belonging u string.">

[Image: /Users/aryaask/Desktop/Working-2634.jpg]
<extracted content: "∴ All rules preserve the (*) property. Since (*) holds for the empty string, (*) holds for all strings via mathematical induction.">

## Model Answer

**(*) Property**: Every string in S has an equal number of 0s and 1s.

**(a)** S₄ = {ε, 01, 10, 0011, 0101, 0110, 1001, 1010, 1100}.

**(b)** Every string in S has exactly as many 0s as 1s.

**(c)** Proof by rule induction. Let P(w) = "w has an equal number of 0s and 1s".

- **Base case**: P(ε) holds — ε has 0 zeros and 0 ones.
- **Rule 1** (w → 0w1): Assume P(w) holds, i.e. w has n 0s and n 1s. Then 0w1 has n+1 zeros and n+1 ones, so P(0w1) holds.
- **Rule 2** (w → 1w0): Assume P(w) holds, i.e. w has n 0s and n 1s. Then 1w0 has n+1 zeros and n+1 ones, so P(1w0) holds.
- **Rule 3** (u, v → uv): Assume P(u) holds (u has n 0s and n 1s) and P(v) holds (v has m 0s and m 1s). Then uv has n+m zeros and n+m ones, so P(uv) holds.

Since all rules preserve P and P holds for the base case ε, by rule induction P(w) holds for all w ∈ S.

## Result: PARTIAL

**Score**: 0.7

## Feedback

**What was right:**
- Part (a) is fully correct — all 9 strings enumerated correctly using the derivation tree and Rule 3 pairs.
- Part (b) is correct — the right characterisation identified.
- Part (c) has the correct overall structure: base case, three separate rule cases, and a proper conclusion.
- Correctly identifies that Rule 3 requires two induction hypotheses (for both u and v).

**What was wrong / missing:**
- **Rules 1 and 2**: The argument is informal. You need to explicitly count: "w has n 0s and n 1s (by IH), so 0w1 has n+1 zeros and n+1 ones." Just saying "an equal number were concatenated" is vague and doesn't show the counting step that makes the proof rigorous.
- **Rule 3**: The conclusion says "equal numbers from the already-belonging u string" — you need to mention both u and v explicitly. The concatenation uv has the 0s and 1s from u plus the 0s and 1s from v; since both are balanced, the total is balanced.
- The conclusion refers to "mathematical induction" — more precisely, this is **rule induction** (or structural induction), not ordinary mathematical induction.

**What to review:**
- Practise writing formal counting arguments in inductive proofs — always state the IH explicitly in terms of a variable (e.g. "n 0s and n 1s"), then show the conclusion follows by arithmetic.
