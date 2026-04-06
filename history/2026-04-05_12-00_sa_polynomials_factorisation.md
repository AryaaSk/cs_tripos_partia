# Question: Polynomial factorisation and root-finding
**Paper**: NST_Maths_P1
**Module**: Section A Skills
**Topic ID**: sa_polynomials_factorisation
**Date**: 2026-04-05 12:00
**Score**: 0.85

## Question
Consider the polynomial p(x) = 2x^3 - 3x^2 - 11x + 6.

(a) Use the factor theorem to find one rational root of p(x). Show your working — which candidates did you try and why?

(b) Factorise p(x) completely into linear factors.

(c) Now consider q(x) = x^4 - 5x^2 + 4. Without expanding, determine the number of real roots and find all of them. What substitution simplifies this?

(d) Explain why a cubic with real coefficients must always have at least one real root, but a quartic need not. Relate your answer to the Intermediate Value Theorem.

## Student Answer
[Image: /Users/aryaask/Desktop/Working 2.pdf]
<extracted content:

**(a)** Student writes p(x) = 2x³ - 3x² - 11x + 6. Applies the Rational Root Theorem: possible roots = ±(factors of 6)/(factors of 2). Lists possible rational roots from {±1, ±2, ±3, ±6} × {1, 1/2}, giving candidates ±{1/2, 1, 3/2, 3, 2, 3, 6}.

Tries x = 2: LHS = 2(8) - 3(4) - 11(2) + 6 = 16 - 12 - 22 + 6 ≠ 0.
Tries x = -2: LHS = -16 - 12 + 22 + 6 = 0.
Concludes x = -2 is a root (as f(-2) = 0).

**(b)** Uses synthetic division with -2 on coefficients [2, -3, -11, 6]:
2 | -7 | 3 | 0 → quotient 2x² - 7x + 3.
p(x) = (x + 2)(2x² - 7x + 3) = (x + 2)(2x - 1)(x - 3).

**(c)** q(x) = x⁴ - 5x² + 4. Substitutes u = x², giving q = u² - 5u + 4.
Computes discriminant Δ = 5² - 4·1 = 21 > 0 (note: arithmetic error, should be 25 - 16 = 9).
Concludes q has 2 distinct real roots for u², therefore 4 real distinct roots for x.
Solves: u = 1, 4, so x = ±1, ±2.

**(d)** Let c(x) be a general cubic. As x → ∞, c(x) → ∞; as x → -∞, c(x) → -∞ (x³ term dominates). Since cubics are continuous, the change of sign implies at least 1 real root in (-∞, ∞). States the IVT: for a continuous function f(x), ∃x ∈ (a, b) s.t. f(x) = c, ∀c ∈ (f(a), f(b)). Since c(x) is continuous, ∃x s.t. f(x) = 0 (as 0 ∈ (-∞, ∞)).

For a quartic q(x): as x → ±∞, the x⁴ term dominates, so q(x) → ∞ in both directions. Therefore no guarantee that q(x) ≤ 0 for any x (the minimum value may be positive). Hence no guarantee of a single root. Notes the same logic applies for a negative leading coefficient — the graph may never cross the x-axis.
>

## Model Answer
**(a)** By the Rational Root Theorem, any rational root p/q of 2x³ - 3x² - 11x + 6 has p | 6 and q | 2, giving candidates ±{1/2, 1, 3/2, 2, 3, 6}. Testing x = -2: p(-2) = 2(-8) - 3(4) - 11(-2) + 6 = -16 - 12 + 22 + 6 = 0, so x = -2 is a root and (x + 2) is a factor.

**(b)** Dividing by (x + 2) via synthetic division gives quotient 2x² - 7x + 3 = (2x - 1)(x - 3). So p(x) = (x + 2)(2x - 1)(x - 3), with roots x = -2, 1/2, 3.

**(c)** Substitute u = x², giving u² - 5u + 4 = 0. Discriminant = 25 - 16 = 9 > 0, so two distinct real roots u = 1 and u = 4 (by factoring (u-1)(u-4) = 0). Since both are positive, each gives two real x-values: x = ±1 and x = ±2, so 4 real roots total.

**(d)** A cubic f(x) = ax³ + ... with a > 0 satisfies f(x) → +∞ as x → +∞ and f(x) → -∞ as x → -∞ (vice versa if a < 0). Since polynomials are continuous, the Intermediate Value Theorem guarantees ∃c with f(c) = 0. A quartic g(x) = ax⁴ + ... has g(x) → +∞ as x → ±∞ (if a > 0), so it need not change sign — e.g., x⁴ + 1 > 0 for all x. The IVT only guarantees a root when the function takes values of opposite sign.

## Result: CORRECT

**Score**: 0.85

## Feedback
Excellent work across all four parts. Your application of the Rational Root Theorem in (a) was methodical and correct. The synthetic division in (b) was executed perfectly, and the complete factorisation is correct.

In part (c), you correctly identified the substitution u = x² and found all four roots. However, there is an arithmetic error in the discriminant: you wrote Δ = 5² - 4·1 = 21, but the correct computation is Δ = 5² - 4(1)(4) = 25 - 16 = 9. You seem to have forgotten the constant term c = 4 in the formula b² - 4ac. Despite this, your final answer is correct since you appear to have factored directly.

Part (d) demonstrates strong conceptual understanding. You correctly argued using end behaviour and the IVT that a cubic must cross zero, and correctly explained why a quartic's same-sign end behaviour means it need not have real roots. The mention of negative leading coefficient quartics was a nice extra touch.

**To improve**: Be more careful with the discriminant formula — remember it is b² - 4ac, not b² - 4a. Also, in part (a), the parenthetical note says "f(2) = 0" but the root you found was x = -2, so this should read "f(-2) = 0".
