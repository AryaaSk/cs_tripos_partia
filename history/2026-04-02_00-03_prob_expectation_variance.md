# Question: Expectation and variance
**Paper**: P1
**Module**: Introduction to Probability
**Topic ID**: prob_expectation_variance
**Date**: 2026-04-02
**Score**: 0.8

## Question
Let X and Y be independent random variables with E[X] = 3, Var(X) = 4, E[Y] = -1, Var(Y) = 2. Compute E[2X - 3Y + 5] and Var(2X - 3Y + 5). State clearly which properties of expectation and variance you are using at each step.

## Student Answer
Expectation is linear, therefore E(2x - 3y + 5) = 2.3 - 3.-1 + 5 = 14

Variance is linear if variables are independent

If variables are independent then we also need to consider covariance and use the following derivation
Var(Z) = E(Z^2) - E(Z)^2;
Therefore Var(aX) = E(a^2X^2) - E(aX)^2 = a^2(Var(X))

Var(constant) = 0

Therefore Var(2x - 3y + 5) = 4.4 + 9.2 = 34

## Model Answer
By linearity of expectation: E[2X - 3Y + 5] = 2E[X] - 3E[Y] + 5 = 2(3) - 3(-1) + 5 = 6 + 3 + 5 = 14. For variance, since X and Y are independent: Var(2X - 3Y + 5) = 2^2 * Var(X) + (-3)^2 * Var(Y) + 0 = 4(4) + 9(2) = 16 + 18 = 34. Properties used: linearity of expectation, Var(aX) = a^2 Var(X), Var(X + Y) = Var(X) + Var(Y) when X,Y independent, Var(constant) = 0.

## Result: CORRECT

## Feedback
- Both numerical answers are correct: E = 14, Var = 34.
- You correctly identified and applied linearity of expectation, derived Var(aX) = a^2 Var(X) from first principles, and noted Var(constant) = 0.
- Minor imprecision: saying "variance is linear if variables are independent" is not quite right — variance of a sum equals the sum of variances when independent, but variance is not linear in the usual sense (it scales quadratically with constants). Be more precise with terminology in an exam.
- The mention of covariance was slightly confusing in context — since the variables are independent, Cov(X,Y) = 0, so it drops out. You could have stated this more clearly.
