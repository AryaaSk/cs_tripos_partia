# Question: Amortised analysis (potential method)
**Paper**: P1
**Module**: Algorithms
**Topic ID**: alg_amortised_analysis
**Date**: 2026-04-04 00:13
**Score**: 0.85

## Question
Consider a **stack** data structure supporting two operations:
- `push(x)`: pushes element x onto the stack. Cost = 1.
- `multipop(k)`: pops min(k, |stack|) elements from the stack. Cost = number of elements actually popped.

Use the **potential method** to show that the amortised cost of each operation is O(1).

(a) Define a suitable potential function Phi for this stack. State explicitly:
    - What Phi measures
    - The value of Phi for an empty stack
    - Whether Phi is always non-negative (and why this matters)

(b) Using your potential function, compute the amortised cost of a `push` operation.

(c) Using your potential function, compute the amortised cost of a `multipop(k)` operation where the stack currently has n >= k elements.

(d) Given that amortised costs are O(1) for both operations, what is the worst-case **total** cost of any sequence of m operations starting from an empty stack? Explain the reasoning.

(e) Briefly explain why the potential method is more useful here than simply bounding the worst-case cost of a single `multipop` — which can be O(n) in isolation.

## Student Answer
[Image: /Users/aryaask/Desktop/working for stack/Working-2649.jpg]
<extracted content:
Stack: push(x); cost = 1, multipop(k); cost = min(k, stack.length)

a) Show that amortised cost is O(1)
c' = c + ΔΦ
∴ Find a potential function for all possible states.
Let capacity of stack be fixed at N.
Φ = Φ(Number of elements)
- Increase potential when doing push operation
- Use potential when multipopping
Φ(n) = an + Φ₀
c'(push) = c(push) + ΔΦ
c'(push) = 1 + a
>

[Image: /Users/aryaask/Desktop/working for stack/Working-2650.jpg]
<extracted content:
c'(multipop(k)) = c(multipop(k)) + ΔΦ
c'(multipop(k)) = min(k, n) + (Φ(max(n-k,0)) - Φ(n))
c'(multipop) = min(k,n) + (a(min(k,n) - n))

i) Φ ≥ 0 ∀n
ii) Φ(0) = 0 ∴ Φ₀ = 0

Case 1: k < n
c'(multipop) = k + a(n-k - n) = k - ak

Case 2: k ≥ n
c'(multipop) = n + a(0 - n) = n - an

∴ Let a = 1
⇒ c'(push) = 1 + 1 = 2 ∈ O(1)
c'(multipop) = 0 ∈ O(1) ✓

• We 'pay' for each element to be popped as we push them onto the stack.
>

[Image: /Users/aryaask/Desktop/working for stack/Working-2651.jpg]
<extracted content:
Potential function Φ(n) = n
where n = Number of elements in stack
Φ(0) = 0

Φ(n) ≥ 0 ∀n ∈ ℕ
• Always non-negative, which ensures that Σ Amortised costs = Σ True costs + Φ(final) - Φ(start) ≥ Σ True costs.
∴ Amortised cost is always an upper bound to the true cost.

d) Worst case total cost of m operations is bounded by O(m), as worst case sum of amortised costs is O(m) and amortised costs are an upper bound on true costs.

e) • The potential method allows us to assign amortised costs individually to different operations which work on shared state (e.g. push and multipop).
>

[Image: /Users/aryaask/Desktop/working for stack/Working-2652.jpg]
<extracted content:
• This gives us more accurate time complexities than simply using the worst case cost of multipop (in this case constant vs linear).
>

## Model Answer
**(a)** Define Φ(S) = |S|, the number of elements currently on the stack. Φ measures the stack size. Φ(empty stack) = 0. Φ ≥ 0 always since a stack cannot have a negative number of elements. Non-negativity ensures that total amortised cost ≥ total actual cost (since Σĉᵢ = Σcᵢ + Φ(final) − Φ(initial) ≥ Σcᵢ), so amortised analysis gives a valid upper bound.

**(b)** ĉ(push) = c(push) + ΔΦ = 1 + ((n+1) − n) = 1 + 1 = 2 = O(1).

**(c)** When n ≥ k: ĉ(multipop(k)) = c(multipop(k)) + ΔΦ = k + ((n−k) − n) = k − k = 0 = O(1).

**(d)** Since each operation has O(1) amortised cost, any sequence of m operations starting from an empty stack has total amortised cost O(m). Because Φ(final) ≥ 0 = Φ(initial), the total actual cost ≤ total amortised cost = O(m).

**(e)** A single multipop can cost O(n) in the worst case, but it can only be that expensive after n preceding push operations that each cost only 1. The potential method captures this dependency: push "stores" potential that multipop "consumes." This yields the tight O(1) amortised bound per operation, rather than the loose O(n) worst-case bound that ignores the relationship between operations.

## Result: CORRECT

**Score**: 0.85

## Feedback
**What was right:** Excellent work overall. You correctly identified Φ(n) = n as the potential function, properly derived it from the general form Φ(n) = an + Φ₀ (a sophisticated approach showing you understand *why* this potential works, not just what it is). Your computation of amortised costs for both push (= 2) and multipop (= 0) is correct, and you correctly handled both the k < n and k ≥ n cases. The explanation of non-negativity and its significance is accurate. Part (d) correctly identifies the O(m) bound with sound reasoning.

**What could be improved:** Part (e) captures the right idea — that the potential method gives per-operation amortised costs and yields tighter bounds (constant vs linear) — but could be more explicit about *how* the potential captures the dependency between push and multipop. The key insight is that each push "pre-pays" for a future pop via the potential increase, so when multipop fires, the cost is already covered. Your note "we pay for each element to be popped as we push them onto the stack" (from part b/c) actually captures this perfectly — it would have been stronger to reiterate this in part (e).

**Good intuition:** The comment about paying for pops during pushes shows genuine understanding beyond mechanical application of the formula.
