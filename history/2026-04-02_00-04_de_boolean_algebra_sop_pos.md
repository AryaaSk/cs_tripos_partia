# Question: Boolean algebra SOP/POS simplification
**Paper**: P2
**Module**: Digital Electronics
**Topic ID**: de_boolean_algebra_sop_pos
**Date**: 2026-04-02 00:04
**Score**: 0.35

## Question
Simplify the Boolean expression F = A'BC + AB'C + ABC' + ABC to a minimal Sum-of-Products form using Boolean algebra laws. Name each law you apply at each step (e.g., Absorption, De Morgan's, Consensus, etc.).

## Student Answer
Factorise out BC from first and last term to get (A + A') = 1 via Absorption? Reduces to just BC

F = BC + AB'C + ABC'

## Model Answer
Start with F = A'BC + AB'C + ABC' + ABC. The key insight is that ABC can be reused multiple times (Idempotency: X + X = X, so we can duplicate ABC):

1. **Rewrite**: F = (A'BC + ABC) + (AB'C + ABC) + (ABC' + ABC) — using ABC three times
2. **Complementation on each pair**:
   - A'BC + ABC = BC(A' + A) = BC·1 = BC
   - AB'C + ABC = AC(B' + B) = AC·1 = AC
   - ABC' + ABC = AB(C' + C) = AB·1 = AB
3. **Result**: F = AB + AC + BC

This is the minimal SOP form. It can also be written as F = AB + BC + CA (the "majority function" — true when at least 2 of the 3 variables are true).

## Result: PARTIAL

**Score**: 0.35

## Feedback
You correctly identified that A'BC + ABC = BC using the complementation law (though you called it "Absorption" — it's actually the Complement/Inverse law: X + X' = 1, combined with the AND identity: Y·1 = Y). That first step was right.

However, the final answer F = BC + AB'C + ABC' is **not minimal**. The key technique you missed is that the term ABC can be **reused multiple times** (by Idempotency: ABC + ABC = ABC). This lets you pair ABC with each of the other three terms, reducing all of them. The correct minimal SOP is F = AB + AC + BC.

**To review**: Practice the technique of duplicating/reusing minterms to enable more pairwise simplifications. Also review the names of the Boolean algebra laws — what you used is Complementation (X + X' = 1), not Absorption (X + XY = X).
