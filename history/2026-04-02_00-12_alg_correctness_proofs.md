# Question: Algorithm correctness proofs
**Paper**: P1
**Module**: Algorithms
**Topic ID**: alg_correctness_proofs
**Date**: 2026-04-02 00:12
**Score**: 0.55

## Question
Consider this algorithm that computes the sum of an array A[0..n-1]:

s = 0
i = 0
while i < n:
    s = s + A[i]
    i = i + 1
return s

1. What is a loop invariant, and why is it useful for proving algorithm correctness?
2. State a suitable loop invariant for the while loop above.
3. Briefly explain how you would prove the invariant holds at initialisation, maintenance, and termination.

## Student Answer
1. A loop invariant is a property which remains constant throughout the whole loop; it is useful for proving correctness as it allows us to explicitly quantify what a correct outcome looks like.

2. s + sum(A[i:]) = constant

3. Showed it holds at i=0, i=k, and i=n by calculating values at each point.

## Model Answer
1. A loop invariant is a predicate that is true before and after every iteration. Proving it via initialisation, maintenance, termination constitutes a formal correctness proof — essentially induction over loop iterations.

2. s = sum(A[0..i-1])

3. Initialisation: i=0, s=0, sum(A[0..-1])=0. Holds.
   Maintenance: Assume s=sum(A[0..i-1]). After s+=A[i] and i+=1, s=sum(A[0..new_i-1]). Preserved.
   Termination: Loop exits when i=n. By invariant, s=sum(A[0..n-1]). Correct.

## Result: PARTIAL

## Feedback
- Part 1: Roughly right but imprecise — an invariant is a predicate that holds at the loop head every iteration, not just "constant".
- Part 2: Valid alternative invariant.
- Part 3: Showed values at specific points but didn't do inductive maintenance (if holds for k, show holds for k+1). Termination must combine invariant with exit condition to conclude postcondition.
