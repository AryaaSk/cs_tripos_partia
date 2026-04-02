# Question: Asymptotic complexity analysis
**Paper**: P1
**Module**: Algorithms
**Topic ID**: alg_complexity_analysis
**Date**: 2026-04-02
**Score**: 0.4

## Question
Define what it means for f(n) = O(g(n)), f(n) = Omega(g(n)), and f(n) = Theta(g(n)) using their formal definitions. Then determine the tightest asymptotic bound (using Theta notation) for the function T(n) = 3n^2 + 5n log n + 100n + 42, and briefly justify why.

## Student Answer
So Big O notation refers to a function on the same order of magnitude within a constant multiple. Theta is an upper bound and Omega is a lower bound, I'm fairly sure. Or no, Theta is correct with the constant, and yeah, for this specific function T(n), it would be 3n^2 because quadratic is of a higher order than logarithmic and even linear logarithmic, and keeping the constant in as n goes to infinity, we can approximate this is simply 3n^2. What's Omega though?

## Model Answer
f(n) = O(g(n)) means there exist constants c > 0 and n_0 such that f(n) <= c*g(n) for all n >= n_0 (upper bound). f(n) = Omega(g(n)) means there exist constants c > 0 and n_0 such that f(n) >= c*g(n) for all n >= n_0 (lower bound). f(n) = Theta(g(n)) means f(n) = O(g(n)) AND f(n) = Omega(g(n)) (tight bound). For T(n) = 3n^2 + 5n log n + 100n + 42, the dominant term is n^2 since n^2 grows faster than n log n and n. Thus T(n) = Theta(n^2), because we can find constants c1, c2 such that c1*n^2 <= T(n) <= c2*n^2 for sufficiently large n.

## Result: PARTIAL

## Feedback
- You confused the definitions: Big O is the upper bound, Omega is the lower bound, and Theta is the tight bound (both upper and lower). You had these mixed up.
- You did not provide formal definitions with the existential quantifiers (constants c and n_0).
- You correctly identified the dominant term as quadratic, but wrote Theta(3n^2) instead of Theta(n^2) - the constant factor is absorbed into Theta notation.
- Review: memorise the formal definitions of O, Omega, and Theta. Remember that asymptotic notation absorbs constant factors.
