# Question: DFA construction
**Paper**: P2
**Module**: Discrete Mathematics
**Topic ID**: dm_dfa_construction
**Date**: 2026-04-02 12:25
**Score**: 0.2

## Question
Construct a DFA over the alphabet {0, 1} that accepts exactly the set of binary strings whose value is divisible by 3 (interpreting the string as a binary number read left-to-right, with the empty string representing 0). Specify the states, start state, accepting states, and transition function. Briefly explain the invariant each state represents.

## Student Answer
not sure how to prove but I'm assuming that all binary strings divisible by 3 have an even number of 1s?

we just need to build a DFA which accepts binary strings with an even number of 1s

Q = {even, odd}
F = Accepting states = {even}
s = Start state = even
transition function (q, l) = d(q, l)
d(even, 0) = even
d(even, 1) = odd
d(odd, 0) = odd
d(odd, 1) = even

The invariant of state 'even' is that we have seen an even number of 1s, and the invariant of state 'odd' is that we have seen an odd number of 1s (until the current character).

## Model Answer
The key insight is to track the **remainder when dividing by 3**. As you read bits left-to-right, the number built so far satisfies: new_value = 2 × old_value + new_bit. So the new remainder is (2 × old_remainder + bit) mod 3.

**States:** q0 (remainder 0), q1 (remainder 1), q2 (remainder 2)
**Start state:** q0
**Accepting states:** {q0} (remainder 0 means divisible by 3)

**Transition function:**
- δ(q0, 0) = q0 — (2×0+0) mod 3 = 0
- δ(q0, 1) = q1 — (2×0+1) mod 3 = 1
- δ(q1, 0) = q2 — (2×1+0) mod 3 = 2
- δ(q1, 1) = q0 — (2×1+1) mod 3 = 0
- δ(q2, 0) = q1 — (2×2+0) mod 3 = 1
- δ(q2, 1) = q2 — (2×2+1) mod 3 = 2

Each state's invariant: qi means "the binary number read so far has remainder i when divided by 3."

## Result: INCORRECT

**Score**: 0.2

## Feedback
**What was right:** You demonstrated correct DFA notation — properly specifying states, accepting states, start state, and transition function with clear invariants. The formal structure of your answer is good.

**What was wrong:** The core approach is fundamentally incorrect. Divisibility by 3 has nothing to do with the parity of 1s. Counterexample: 101 in binary = 5 (not divisible by 3) but has two 1s (even). Your assumption was wrong, and the DFA you built accepts/rejects the wrong strings.

**What to review:**
- The standard technique for divisibility DFAs: track the **remainder mod k**, using the recurrence remainder = (2 × old_remainder + new_bit) mod k. This gives exactly k states for divisibility by k.
- For divisibility by 3, you need **3 states** (remainders 0, 1, 2), not 2.
- Practice building mod-k DFAs for k = 2, 3, 4 to build intuition for this pattern.
