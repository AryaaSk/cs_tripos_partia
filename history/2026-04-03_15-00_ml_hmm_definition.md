# Question: Hidden Markov Model definition and parameters
**Paper**: P3
**Module**: Machine Learning and Real-world Data
**Topic ID**: ml_hmm_definition
**Date**: 2026-04-03 15:00
**Score**: 0.7

## Question
You are building a part-of-speech tagger using a Hidden Markov Model, where the hidden states are POS tags {Noun, Verb, Det} and the observations are words.

(a) Name the three sets of parameters an HMM requires, and explain what each represents in the context of POS tagging.
(b) Given the sentence "the dog runs", and assuming initial probabilities pi(Noun)=0.1, pi(Verb)=0.1, pi(Det)=0.8, transition matrix A, and emission matrix B of your choice (state them), write out the expression for the probability of the hidden state sequence (Det, Noun, Verb) generating the observation sequence ("the", "dog", "runs").
(c) Why can't we simply enumerate all possible state sequences to find the most likely one for a sentence of length T with N possible states? What is the complexity of brute-force vs. Viterbi?

## Student Answer

[Image: /Users/aryaask/Desktop/working/Working-2635.jpg]
<extracted content:
(a) A HMM requires a State transition matrix (A), a State probability matrix (B), and lists of all hidden and observed states (C).

A: Holds probabilities of transitioning from one hidden state to another.
e.g. probability of transitioning from Start State to Noun, or from Noun to Verb.

[Boxed question written in red: "2 properties of HMMs: Limited Horizon → Output independence?"]

B: Holds probabilities of producing each output from a given hidden state.
e.g. probability of producing the word 'cough' from hidden state Verb. [note: "what is det?"]

C: Set of hidden states, e.g. {Start, Noun, Verb, Det, End}
Set of all outputs, e.g. Set of all English words.
>

[Image: /Users/aryaask/Desktop/working/Working-2636.jpg]
<extracted content:
(b) (Ignoring start and end states)

      noun  verb  det
A = noun [ 1/3   1/3   1/3 ]
    verb [ 0.5   0.3   0.2 ]
    det  [ 0.7   0.1   0.2 ]

Assuming output set = {the, dog, runs}

         the   dog   runs
B = noun [ 0.1   0.8   0.1 ]
    verb [ 0.2   0.1   0.7 ]
    det  [ 0.8   0.1   0.1 ]

pi(Noun) = 0.1
pi(Verb) = 0.1    [annotation: "what does pi stand for?"]
pi(Det) = 0.8

Given sentence "the dog runs", calculate probability of Det, Noun, Verb.

Event X: output "the dog runs"
Event Y: Hidden States Det, Noun, Verb

P = P(Y|X) = P(X|Y)P(Y) / P(X)

To calculate P(X) we need to solve the likelihood problem using forward algorithm.
>

[Image: /Users/aryaask/Desktop/working/Working-2637.jpg]
<extracted content:
Perhaps the answer is just more simple.

P = pi(Det) · P("the" | Det) · P(Noun | Det) · P("dog" | Noun) · P(Verb | Noun) · P("runs" | Verb)

(c) • Brute force has time complexity O(N^T) (exponential in T)
    • Viterbi (decoding) algorithm has time complexity [underlined: Correct?]

Viterbi Algorithm
Find most likely state sequence given an output
e.g. O₁O₂O₃O₄... Oт

Find all Xᵢ s.t.
P = P(X₁)P(O₁|X₁) · P(X₂|X₁)P(O₂|X₂) · ... · P(Xт|Xт₋₁)P(Oт|Xт)
is maximised.
>

[Image: /Users/aryaask/Desktop/working/Working-2638.jpg]
<extracted content:
Viterbi uses D.P. to solve efficiently.

P = [PCX₁] * PCO₁|X₁)
  · P(X₂|X₁) * P(O₂|X₂)
  · P(X₃|X₂) * P(O₃|X₃)
  ...
  · P(Xт₋₁|Xт₋₂) * P(Oт₋₁|Xт₋₁)
  · P(Xт|Xт₋₁) * P(Oт|Xт)

Nт possible selections

Assume we have correct sequence up to and including (T-1)th slot.
Which state should we pick to maximise P.

δ(t) = argmax_i { P(Sᵢ|S_{δ(t-1)}) P(Oт|Sᵢ) }
where states Sᵢ, 1 ≤ i ≤ N cover all hidden states

Now recurse down to t = 1
δ(1) = argmax_i { P(Xᵢ) }
>

[Image: /Users/aryaask/Desktop/working/Working-2639.jpg]
<extracted content:
"I believe this is wrong; this is essentially just the greedy algorithm, but Viterbi is different."

t: 1  2  3  ...  T
Possible States:
S₁  S₁  →  .       S₁
S₂  S₂  .        S₂
S₃  S₄  .     → S₃
...
Sɴ  Sɴ ...       Sɴ

[Diagram showing state trellis with arrows representing paths]

Viterbi picks state sequence with greatest overall probability, which may not be the same as the greedy solution.

αт is the optimal probability at time point t.

[In blue/green: "Let's try to derive the Forward algorithm, as it is very similar to Viterbi."]
>

[Image: /Users/aryaask/Desktop/working/Working-2640.jpg]
<extracted content:
Given O₁O₂O₃...Oт, find the probability of this occurring.

P = Σ P(X₁)P(O₁|X₁)P(X₂|X₁)P(O₂|X₂) ... P(Xт|Xт₋₁)P(Oт|Xт)
For all possible state sequences Xᵢ (Nт)

We can define αт(Xᵢ) to be the sum of all probabilities of length t ending with state Xᵢ

P = Σᵢ₌₁ᴺ αт(Xᵢ) P(O; |Xᵢ)

αт(Xⱼ) = Σᵢ₌₁ᴺ αт₋₁(Xᵢ) · P(Xⱼ|Xᵢ) P(Oⱼ|Xⱼ)
α₁(Xᵢ) = pi(Xᵢ)

• This is the d.p. formula for Forward algorithm.
• Viterbi uses a similar technique but instead of summing we find the maximum probability path.
>

[Image: /Users/aryaask/Desktop/working/Working-2641.jpg]
<extracted content:
Define βт(Xᵢ) to be the maximum probability of all paths ending with state Xᵢ at length t.
Let δт be the index of the state output at time t.

∴ δт = argmax_{1≤i≤N} { βт(Xᵢ) }

βт(Xⱼ) = max { βт₋₁(Xᵢ) P(Xⱼ|Xᵢ) P(Oт|Xⱼ) | 1 ≤ i ≤ N }
[annotation: "More elegant way of writing?"]

β₁(Xᵢ) = pi(Xᵢ)

∴ Viterbi has time complexity O(N²T)
Brute force time complexity is O(Nт)
Linear vs exponential!
>

## Model Answer

**(a) Three HMM parameters:**
1. **Initial state distribution π**: π(s) = probability of starting in state s. In POS tagging, the probability that the first word is a Noun, Verb, or Det.
2. **Transition matrix A**: A(i,j) = probability of moving from hidden state i to hidden state j. In POS tagging, the probability that a Noun is followed by a Verb, etc.
3. **Emission matrix B**: B(s,o) = probability of emitting observation o from state s. In POS tagging, the probability that the word "the" is generated when in state Det.

(The state space Q and observation vocabulary V are also part of the model specification, but the three *probabilistic parameter sets* are π, A, and B.)

**(b) Joint probability expression:**

P(states=(Det,Noun,Verb), obs=("the","dog","runs")) =
π(Det) · B(Det,"the") · A(Det,Noun) · B(Noun,"dog") · A(Noun,Verb) · B(Verb,"runs")

Using the student's chosen matrices:
= 0.8 × 0.8 × 0.7 × 0.8 × 1/3 × 0.7

**(c) Complexity:**
- Brute force: there are N^T possible state sequences; for each we compute a product of T terms → **O(N^T · T) ≈ O(N^T)** — exponential in T.
- Viterbi: uses dynamic programming; at each of T time steps, for each of N states, we consider N predecessor states → **O(N²T)** — polynomial (linear in T for fixed N).

## Result: PARTIAL

**Score**: 0.7

## Feedback

**What was right:**
- A (transition) and B (emission) correctly identified and explained with good examples.
- Part (b): the final expression P = π(Det)·P("the"|Det)·P(Noun|Det)·P("dog"|Noun)·P(Verb|Noun)·P("runs"|Verb) is exactly correct.
- Part (c): both complexities are correct — O(N^T) brute force and O(N²T) Viterbi — and the DP derivation is thorough and accurate.
- Strong self-correction: recognised that greedy ≠ Viterbi and that the initial greedy formulation was wrong.
- Correctly derived the Forward algorithm recurrence and explained how Viterbi uses max instead of sum.

**What was missing / wrong:**
- Part (a): the three *parameters* of an HMM are **π (initial distribution), A (transition), B (emission)**. You identified A and B correctly but listed C as "set of hidden states + set of all outputs" — these are the model's *alphabets*, not the third probabilistic parameter. The missing one is **π (initial state distribution)**, which you implicitly used in (b) but didn't name as the third parameter in (a).
- Part (b): initial detour through Bayes' theorem (P(Y|X) = P(X|Y)P(Y)/P(X)) is unnecessary — the question asks for the *joint* probability P(obs, states), not the posterior. You arrived at the right answer anyway, but the detour shows a conceptual wobble.

**What to review:**
- Memorise the canonical trio: **λ = (π, A, B)**. π is just as much a "parameter" as A and B.
- The three fundamental HMM problems: (1) Evaluation/Likelihood → Forward algorithm, (2) Decoding → Viterbi, (3) Learning → Baum-Welch.

## Student Questions

**"2 properties of HMMs: Limited Horizon → Output independence?"**
Yes — these are exactly the two Markov assumptions an HMM makes:
1. **Limited Horizon (Markov property)**: the current hidden state depends only on the immediately previous state: P(Xт|X₁,...,Xт₋₁) = P(Xт|Xт₋₁).
2. **Output independence**: the current observation depends only on the current hidden state, not on any other states or observations: P(Oт|X₁,...,Xт,O₁,...,Oт₋₁) = P(Oт|Xт).

**"what is det?" (circled in (a))**
"Det" = **determiner** — a POS tag for words like "the", "a", "an", "this", "that". In the example {Noun, Verb, Det}, it represents the determiner class.

**"what does pi stand for?" (part b)**
π (pi) is the **initial state distribution** — the vector of probabilities over states at time step 1, before any transitions. π(s) = P(X₁ = s). In your example, π(Det) = 0.8 means there's an 80% chance the first word is a determiner, which makes sense for English sentences starting with "the".

**"More elegant way of writing?" (Viterbi recurrence)**
The standard notation is: β_t(j) = max_{1≤i≤N} [ β_{t-1}(i) · A(i,j) · B(j, Oт) ]. Your version is equivalent but using function-call style P(Xⱼ|Xᵢ) etc., which is fine — both are correct.
