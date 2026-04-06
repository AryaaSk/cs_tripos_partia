# Question: Asymptotic complexity analysis
**Paper**: P1
**Module**: Algorithms
**Topic ID**: alg_complexity_analysis
**Date**: 2026-04-05 15:45
**Score**: 0.8

## Question
Give the formal definitions of O(g(n)), Ω(g(n)), and Θ(g(n)). Using these definitions, prove that 5n² + 3n + 7 ∈ Θ(n²). Why is it not sufficient to only show the Big-O bound?

## Student Answer
A function f(n) belongs to set O(g(n)) if there exists an n0 and c such that for all n > n0, f(n) < cg(n)
A function f(n) belongs to set omega(g(n)) if there exists an n0 and c such that for all n > n0, f(n) > cg(n)
A function f(n) belongs to theta(g(n)) if f(n) belongs to omega(g(n)) and O(g(n))

5n^2 + 3n + 7 < 9n^2
-4n^2 + 3n + 7 < 0
(-4n + 7)(n + 1) < 0
x < -1 or x > 7/4
therefore choose c = 9, n = 2 and the condition is satisfied for 5n^2 + 3n + 7 is a subset of O(n^2)

[c = 1, n0 = 0]
5n^2 + 3n + 7 > n^2; this inequality is true for all positive n as 5n^2 > n^2 and 3n + 7 > 0 for all positive n

therefore 5n^2 + 3n + 7 is a subset of omega(n^2)

therefore 5n^2 + 3n + 7 is a subset of theta(n^2)

it is not just sufficient to show the big O bound as this is the upper bound complexity of the function, while theta is the exact bound (to a constant multiple); hence we must also show the lower bound (omega) holds for the given function

## Model Answer
**Definitions** (with c > 0, n₀ ≥ 0):
- f(n) ∈ O(g(n)) iff ∃c, n₀ such that ∀n ≥ n₀: f(n) ≤ c·g(n)
- f(n) ∈ Ω(g(n)) iff ∃c, n₀ such that ∀n ≥ n₀: f(n) ≥ c·g(n)
- f(n) ∈ Θ(g(n)) iff f(n) ∈ O(g(n)) ∧ f(n) ∈ Ω(g(n))

**O(n²) proof**: Choose c = 9, n₀ = 2. For n ≥ 2: 5n² + 3n + 7 ≤ 5n² + 3n² + 7n² = 15n² ≤ 9n² — or more directly, verify 5n² + 3n + 7 ≤ 9n² for n ≥ 2.

**Ω(n²) proof**: Choose c = 5, n₀ = 1. For n ≥ 1: 5n² + 3n + 7 ≥ 5n² ≥ 5n². (Or simply c = 1: 5n² + 3n + 7 > n² trivially.)

Therefore 5n² + 3n + 7 ∈ Θ(n²).

Big-O alone only gives an upper bound — it says "no worse than n²" but doesn't rule out the function being, say, O(n) or O(1). Θ requires showing the function is also at least Ω(n²), confirming n² is a tight bound, not just a ceiling.

## Result: CORRECT

**Score**: 0.8

## Feedback
All three definitions are correct and clearly stated. Both proofs are valid — the O proof with c=9, n₀=2 is rigorous (you actually factored the quadratic to find the crossover point, which is more thorough than necessary), and the Ω proof with c=1 is clean and correct. The Θ explanation about needing both bounds is accurate.

Minor points: the formal definitions conventionally use ≤ and ≥ (non-strict) rather than < and >. Also, the constants c should be specified as positive (c > 0). Neither of these would lose marks in practice but worth noting for precision.
