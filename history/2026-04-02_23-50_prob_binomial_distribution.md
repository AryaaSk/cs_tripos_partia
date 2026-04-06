# Question: Binomial distribution
**Paper**: P1
**Module**: Introduction to Probability
**Topic ID**: prob_binomial_distribution
**Date**: 2026-04-02 23:50
**Score**: 0.9

## Question
A fair coin is flipped 6 times. Let X be the number of heads.

1. What distribution does X follow? State its parameters.
2. Calculate P(X = 2).
3. Calculate E[X] and Var(X).

## Student Answer
1) Binomial distribution (fixed number of trials, constant probability, independent trials, binary outcome)
X - B(6, 1/2)

2) P(X = 2) = (1/2)^6 * 6C2 (no calculator on hand but this is the answer)

3)  E(X) = np = 3
Y - B(1, 1/2) (Bernouli distribution)
Var(X) = Var(Y1 + Y2 + Y3 ... + Y6) = 6Var(Y) = 6/4 = 3/2
Var(Y) = E(Y^2) - E(Y)^2 = 1/4
E(Y^2) = 1/2 * 1^2 = 1/2
E(Y)^2 = 1/4

Var(X) = np(1-p)

## Model Answer
X ~ B(6, 1/2). P(X = 2) = C(6,2) × (1/2)^2 × (1/2)^4 = 15/64 ≈ 0.234. E[X] = np = 3. Var(X) = np(1−p) = 3/2.

## Result: CORRECT

**Score**: 0.9

## Feedback
**What was right:** All three parts are essentially correct. You correctly identified the Binomial distribution with parameters n=6, p=1/2, and even listed the four conditions for a Binomial. E[X] = 3 is correct. Your variance derivation via Bernoulli decomposition is impressive — breaking X into a sum of independent Bernoulli RVs and using Var(sum) = sum of Var shows genuine understanding beyond just memorising the formula. The final result Var(X) = 3/2 is correct.

**What was slightly off:** Your formula for P(X=2) is not quite right. The correct PMF is P(X=k) = C(n,k) × p^k × (1−p)^(n−k). For P(X=2) this gives C(6,2) × (1/2)^2 × (1/2)^4 = 15/64. You wrote (1/2)^6 × 6C2 — this happens to give the same numerical answer because (1/2)^2 × (1/2)^4 = (1/2)^6 when p = 1/2, but the formula you wrote doesn't reflect the general PMF structure. In an exam with p ≠ 1/2, you'd need to separate p^k and (1−p)^(n−k). Make sure you know the general form.
