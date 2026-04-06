# Question: Homomorphisms of DFAs
**Paper**: P2
**Module**: Discrete Mathematics
**Topic ID**: dm_homomorphisms_dfa
**Date**: 2026-04-06 13:53
**Score**: 0.7

## Question
Let M1 = ({q0, q1}, {a, b}, delta1, q0, {q1}) recognise strings over {a,b} that contain an odd number of a's.
Let M2 = ({s0, s1}, {a, b}, delta2, s0, {s1}) recognise strings that end with b.

(a) Construct the product DFA M1 x M2 that recognises L(M1) ∩ L(M2) — strings with an odd number of a's that also end with b. List all states, the start state, and the accept states. Give the transition table.

(b) A homomorphism between DFAs M and M' is a function h: Q -> Q' that preserves transitions (h(delta(q, a)) = delta'(h(q), a)) and maps the start state to the start state. Explain why such a homomorphism also implies L(M) ⊆ L(M') if h maps accept states of M to accept states of M'.

(c) Give an example of two DFAs where no homomorphism exists from one to the other, even though they recognise the same language. What does this tell you about what homomorphisms capture versus language equivalence?

## Student Answer
[Image: /Users/aryaask/Desktop/Working 6.pdf]
<extracted content from handwritten notes:

**(a)** Restates definitions of M1 (recognises odd #a's) and M2 (ends in b). Constructs M3 = M1 × M2 to recognise L(M1) ∩ L(M2) (odd #a's AND ends in b).

State labels:
- q0: even #a's
- q1: odd #a's
- s0: does not end in b
- s1: ends in b

M3 = ({q0s0, q0s1, q1s0, q1s1}, {a,b}, δ3, q0s0, {q1s1})

Transition table for δ3 (states on columns):

| δ3 | q0s0 | q0s1 | q1s0 | q1s1 |
|----|------|------|------|------|
| a  | q1s0 | q1s0 | q0s0 | q0s0 |
| b  | q0s1 | q0s1 | q1s1 | q1s1 |

(Side note in red: "Q on columns or rows?")

**(b)** Sets up: h: Q → Q', h(δ(q,a)) = δ'(h(q),a), h(q0) = q0'. RTP: if h also maps accept states F → F', then L(M) ⊆ L(M').

Proof sketch: Let w be a string accepted by M, with characters w_i (i ≥ 1). The state sequence in M is q0, q1=δ(q0,w1), q2=δ(q1,w2), ..., qi=δ(q_{i-1}, w_i). Since w accepted, qi ∈ F.

Now consider w in M' starting from h(q0). State sequence:
- q0' = h(q0)
- q1' = δ'(q0', w1) = δ'(h(q0), w1) = h(δ(q0,w1)) = h(q1)
- q2' = δ'(q1', w2) = δ'(h(q1), w2) = h(q2)
- ...
- qi' = h(qi)

Since h also maps accepting states, qi' = h(qi) ∈ F'. Therefore L(M) ⊆ L(M'). ∎

(Side note in red: "Kleene Star?")

**(c)** Initially attempts to define homomorphisms in both directions A↔B with both mapping accept states; then crosses this out in purple ("This is not really the correct direction").

Restates goal: A and B are distinct DFAs with L(A) = L(B) but no homomorphism exists A → B or B → A.

Example: alphabet {1}, language = strings with even number of 1s.
- A: keeps track of n mod 2 (2 states, n≡0 accepting)
- B: keeps track of n mod 4 (4 states, n≡0 and n≡2 accepting)

Diagrams of both DFAs drawn.

Notes "Now we need to prove no homomorphisms exist from A→B and B→A. How to prove?" — does not actually carry out the proof.

Final reflections:
- "Homomorphisms show us that 2 DFAs share the same internal structure (M internal structure is part of M' internal structure)."
- "Language equivalence is broader, as a language can be defined by different sets of rules.">

## Model Answer
**(a)** States: {(q0,s0), (q0,s1), (q1,s0), (q1,s1)}; start (q0,s0); accept {(q1,s1)}.
Transitions (correctly given by student): on `a`, the M1 component flips parity and the M2 component resets to s0 (since `a` is not `b`); on `b`, the M1 component is unchanged and the M2 component goes to s1.

**(b)** By induction on |w|: if w = w1…wn drives M from q0 through q1,…,qn, then because h preserves transitions and start state, w drives M' through h(q0), h(q1),…, h(qn). So if qn ∈ F, then h(qn) ∈ F' (since h maps F into F'), so M' accepts w. Hence L(M) ⊆ L(M').

**(c)** Standard example: over {1}, both A (2 states, mod-2) and B (4 states, mod-4) recognise "even number of 1s". A homomorphism A → B does NOT exist: it would force h(q0_A)=q0_B, h(q1_A)=q1_B (by transition preservation), but then transition on `1` from q1_A goes to q0_A, requiring h(q0_A)=q0_B to equal δB(q1_B,1)=q2_B — contradiction. (Note: in the *reverse* direction B → A, the homomorphism h(n≡k)=n≡(k mod 2) **does** exist, so this example only blocks one direction.) A cleaner symmetric example uses two non-isomorphic minimal DFAs, e.g. take a minimal DFA M and a DFA M' obtained by duplicating one state in a way that produces the same language but a structurally distinct graph; no homomorphism exists either way because state counts and reachability patterns disagree.

**Conclusion**: Homomorphisms capture *structural simulation* — one automaton's transition graph embeds inside the other's. Language equivalence is strictly weaker: two automata may compute the same language via completely different internal bookkeeping (different numbers of states, different equivalence classes), so language equality does NOT imply the existence of a homomorphism in either direction. Minimal DFAs are unique up to isomorphism, but non-minimal DFAs for the same language can be structurally incomparable.

## Result: PARTIAL

**Score**: 0.7

## Feedback
**(a) — full marks.** State set, start state, accept set, and transition table are all correct. The transition table convention (states on columns, symbols on rows) is fine — your red side-note is unnecessary, both conventions are accepted as long as labelled.

**(b) — strong.** Your proof is essentially a clean induction on the state sequence and is correct. Two small things to tighten:
- State explicitly that this is an induction on |w| (or on the index i). You write the chain qi' = h(qi) but don't name the inductive structure.
- The "Kleene star?" note in red — Σ* just means "all finite strings over Σ", you don't need to worry about it; w ∈ L(M) ⊆ Σ* simply means w is some finite string. Nothing infinite is involved.

**(c) — partial; this is where the answer weakens.**
1. Your initial attempt (requiring homomorphisms in *both* directions and self-correcting in purple) shows you knew something was off — good instinct, but the cleanup leaves the example unfinished.
2. Your mod-2 vs mod-4 example actually has a homomorphism B → A (collapse n≡k to n≡(k mod 2)). It only blocks one direction (A → B), so it doesn't fully answer the question as posed. Either (i) restrict the question to "no homomorphism A → B" and prove it (the proof is short: forced assignments h(q0_A)=q0_B and h(q1_A)=q1_B contradict transition preservation on `1`), or (ii) pick an example where neither direction works.
3. You never actually executed the non-existence proof ("How to prove?"). The technique is: assume h exists, use h(q0)=q0' and transition preservation to *force* the value of h on every reachable state, then derive a contradiction (usually a state that should be accepting being mapped to a non-accepting state, or two transitions disagreeing).
4. The conceptual conclusion ("homomorphisms capture internal structure, language equivalence is broader") is correct and well-phrased — this saves the part from being weaker.

**To review**:
- Practice the "force the homomorphism, derive a contradiction" technique on small examples.
- Recall that minimal DFAs are unique up to isomorphism, which is *why* non-minimal DFAs are needed to construct examples of language-equivalent but homomorphism-incomparable automata.
