# Question: Conditional probability and Bayes (P2)
**Paper**: NST_Maths_P2
**Module**: Probability (P2)
**Topic ID**: prob_p2_conditional_bayes
**Date**: 2026-04-06 10:45
**Score**: 0.65

## Question
A medical test for a rare disease has 99% sensitivity (P(positive | disease) = 0.99) and 95% specificity (P(negative | no disease) = 0.95). The disease affects 1 in 1000 people. If a randomly chosen person tests positive, what is the probability they actually have the disease? State Bayes' theorem and show the calculation. Why is the result so counterintuitive — what does it tell you about screening tests for rare conditions?

## Student Answer
[Image: handwritten working]
<extracted content>
P(positive | disease) = 0.99
P(negative | no disease) = 0.95
P(disease) = 0.001

Find P = P(disease | positive)

Bayes Theorem: P(disease | positive) = P(positive | disease) · P(disease) / P(positive)

P(positive) = P(positive | disease) + P(positive | no disease)  ← (marked "this is true")

Scratch work questioning formulas:
- P(X) = P(A|X) + P(B|X) + P(C|X)... ← marked "true" then "no, true"
- P(X) = P(X|A) + P(X|B)... ? ← marked "?"
- P(X) = P(X∩A) + P(X∩B)... ? ← "is this also true?"

Tree diagram:
- 0.001 → disease → 0.99 P, 0.01 N
- 0.999 → no disease → 0.05 P, 0.95 N
(With note: "Assuming A and B are mutually exclusive, P(A∩B)=0")

P(N ∩ no disease) = P(no disease) · P(N | no disease)
P(P) = P(P ∩ disease) + P(P ∩ no disease)
P(P) = 0.00099 + 0.0999 · (1/2)

(Calculation incomplete)

Conceptual answer: "It's clear that the probability of disease given positive is going to be very, very small due to the large term of the probability of positive and no disease. This is counterintuitive because we would assume there's a high probability of having the disease if it tests positive, but this actually isn't the case when the probability of the disease is very low."
</extracted content>

## Model Answer
**Bayes' theorem**: P(D | +) = P(+ | D) · P(D) / P(+)

**Law of total probability** for the denominator:
P(+) = P(+ | D)·P(D) + P(+ | ¬D)·P(¬D)
     = 0.99 · 0.001 + 0.05 · 0.999
     = 0.00099 + 0.04995
     = 0.05094

**Bayes**:
P(D | +) = (0.99 · 0.001) / 0.05094 = 0.00099 / 0.05094 ≈ **0.0194 ≈ 1.94%**

**Why counterintuitive**: Despite a "highly accurate" test (99% sensitivity, 95% specificity), a positive result means only ~2% chance of actually having the disease. The reason: with 999 healthy people, a 5% false positive rate produces ~50 false positives, swamping the ~1 true positive from the single sick person. **For rare conditions, false positives dominate true positives even when the false positive rate is small** — base rate matters enormously. This is why screening tests are usually followed by more specific confirmatory tests rather than acted on directly.

## Result: PARTIAL

**Score**: 0.65

## Feedback
Good conceptual setup. Bayes' theorem stated correctly, tree diagram is right, and you understand qualitatively why the answer should be small (false positive contribution dominates). Your explanation of why the result is counterintuitive is correct.

Issues:
1. **Calculation incomplete**: P(P) = 0.00099 + 0.04995 = 0.05094, then P(D|+) = 0.00099 / 0.05094 ≈ 1.94%. You wrote "0.0999 · (1/2)" which doesn't match the right values (should be 0.999 · 0.05).
2. **Confusion about total probability formulas**: You correctly questioned this but didn't resolve it. The right formula is **P(X) = P(X|A)P(A) + P(X|B)P(B) + ...** when A, B, ... partition the sample space — note both the conditional probabilities AND their priors. Equivalently P(X) = P(X∩A) + P(X∩B) + ... (which is what you wrote in scratch). Your initial line "P(positive) = P(positive | disease) + P(positive | no disease)" is **wrong** — missing the priors.
3. **Could have made the base-rate point more explicit**: out of 1000 people, you expect 1 true positive but ~50 false positives. That's the intuition driving the ~2% answer.

## Student Questions

> Is P(X) = P(X∩A) + P(X∩B) + ... correct?

Yes, **provided A, B, C, ... partition the sample space** (mutually exclusive and exhaustive). Then X is the disjoint union of (X∩A), (X∩B), ..., so by additivity P(X) = Σ P(X∩A_i). Combined with P(X∩A) = P(X|A)·P(A), this gives the law of total probability: P(X) = Σ P(X|A_i)·P(A_i).

The formula **P(X) = P(A|X) + P(B|X) + ...** is also correct when A, B, ... partition the sample space — but it just sums to 1, which isn't useful.

The formula **P(X) = P(X|A) + P(X|B)** (which you initially wrote) is **wrong** — you need to weight each conditional by the prior P(A_i). Without the weighting, you can easily exceed 1.
