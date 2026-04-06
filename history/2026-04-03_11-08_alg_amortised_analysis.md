# Question: Amortised analysis (potential method)
**Paper**: P1
**Module**: Algorithms
**Topic ID**: alg_amortised_analysis
**Date**: 2026-04-03 11:08
**Score**: 0.5

## Question
A dynamic array (like Java's ArrayList) starts with capacity 1 and doubles its capacity whenever it is full. Inserting into a non-full array costs 1 operation; inserting into a full array of size n costs n+1 operations (n to copy, 1 to insert).

(a) Define a suitable potential function for this data structure.
(b) Using your potential function, prove that the amortised cost of each insert operation is O(1).
(c) Briefly explain why the aggregate method (total cost / number of operations) would give the same O(1) amortised bound here, but why the potential method is generally more powerful.

## Student Answer
Arraylist vs array vs list in java?

a) A piecewise function in terms of n (number of elements) and c (current capacity)

Let c0 be initial capacity
phi(n, c) = {
    n if c = c0
    2(n - c0) if c = 2c0
    4(n - 2c0) if c = 4c0
    8(n - 4c0) if c = 8c0
    ...
} 

Therefore, we can use the floor function to get a closed form expression for phi
phi(n, c) = c/c0 (n - floor(c/(2c0))c0)

Is it possible create a potential function without floor?

I believe this is messy because we assume we just spawn in with an array of size c0
In reality, we have already expended some potential in order to create the array of size c0 (from nothing)
i.e. we never consider phi(0, c0) - phi(0, 0), which should cost on the order of c0 (provisioning of array of size c0)

b) Now using the potential method:
amortized cost = true cost + change in potential

Therefore we need to split the insert operation into 2 cases

case 1: n < c
amortized cost = c(insert) + phi(n + 1, c) - phi(n, c)
= 1 + c/c0(n + 1 -floor(c/(2c0))c0) - c/c0(n - floor(c/(2c0))c0)
amortized cost = 1 + c/c0
i.e. O(1)

case 2: n = c
In this case we need to resize and then insert
amortized cost = c(resize c -> 2c) + phi(n, 2c) - phi(n, c) + c(insert) + phi(n + 1, 2c) - phi(n, 2c)
= c(resize c -> 2c) + c(insert) + phi(n + 1, 2c) - phi(n, c)

= c + 1 + 2c/c0 (n + 1 - floor(c/c0)c0) - c/c0(n - (c/2c0)c0)
= c + 1 + n(2c/c0 - c/c0)  + 2c/c0 - 2c/c0 floor(c/c0)c0  + c/c0 (c/2c0)c0

c)
One way to show that the average cost of inserting is still constant is as follows.

Consider true cost of inserting N elements into array of initial size c0
where 2^(p-1) c0 < N <= 2^p c0

Cost = N*c(insert) + [ c(resize c0 -> 2c0) + c(resize 2c0 -> 4c0) ... + c(resize 2^(p-1) c0 -> 2^p c0 ]
Cost = N*1 + [c0 + 2c0 + 4c0 ... + 2^(p-1) c0] = N + c0 (2^p - 1)
Therefore true cost < N + N = 2N

Thus aggregate cost to insert N elements = 2, i.e. O(1) constant 

## Model Answer
(a) The standard potential function is **Φ(n) = 2n − c**, where n is the number of elements currently stored and c is the current capacity. Intuitively, this measures how much "credit" has been saved up from cheap insertions to pay for the next expensive resize. When the array is half-full (right after a resize), Φ = 0; when full (n = c), Φ = c, exactly enough to pay for the copy cost.

(b) **Case 1 (no resize, n < c):** Amortised cost = 1 + Φ(n+1) − Φ(n) = 1 + (2(n+1) − c) − (2n − c) = 1 + 2 = **3**.

**Case 2 (resize, n = c):** True cost = c + 1. New state: n+1 elements, capacity 2c. Amortised cost = (c + 1) + Φ_new − Φ_old = (c + 1) + (2(c+1) − 2c) − (2c − c) = (c + 1) + 2 − c = **3**.

In both cases the amortised cost is exactly 3 = O(1).

(c) The aggregate method sums all true costs over N insertions: N individual inserts cost N, and resizes cost 1 + 2 + 4 + ... ≤ 2N, giving total ≤ 3N, so amortised cost is 3 = O(1). The potential method is more powerful because it assigns a per-operation amortised cost that holds regardless of the sequence of operations — this matters for data structures that support multiple operation types (e.g., a stack with push and multipop), where the aggregate method cannot easily attribute costs to individual operations.

## Result: PARTIAL

**Score**: 0.5

## Feedback
**What went well:**
- Part (c) is strong — your aggregate analysis using the geometric series is correct and clearly presented.
- You understand the general framework (amortised cost = true cost + ΔΦ) and correctly split into resize/no-resize cases.

**What needs work:**
- Part (a): The standard potential function is simply **Φ = 2n − c**. Your piecewise formulation is unnecessarily complex and the closed-form expression is incorrect. The beauty of 2n − c is that it's simple, always non-negative (since n ≥ c/2 after any resize), and accumulates exactly enough credit (c) by the time a resize is needed.
- Part (b): Your calculation for case 1 gives "1 + c/c₀" which is **not** O(1) — it grows as the array grows. This should have been a red flag that the potential function was wrong. With Φ = 2n − c, you cleanly get a constant (3) in both cases.
- Part (c): You showed the aggregate bound well but didn't explain **why** the potential method is more powerful (it gives per-operation bounds valid in any sequence, crucial for multi-operation data structures).

**Key takeaway:** Learn the standard potential function Φ = 2n − c. It's the one examiners expect and it makes the proof clean and elegant.

## Student Questions
**"Arraylist vs array vs list in java?"**
- **Array** (`int[]`): Fixed-size, contiguous memory, O(1) access, cannot resize.
- **ArrayList** (`ArrayList<Integer>`): Dynamic array wrapper — backed by an array internally, automatically resizes (doubles capacity) when full. O(1) amortised append, O(1) random access, O(n) insert/delete in middle.
- **LinkedList** (`LinkedList<Integer>`): Doubly-linked list. O(1) insert/delete at ends, O(n) random access, higher memory overhead per element due to node pointers.

The dynamic array in this question is modelling ArrayList's internal behaviour.

**"Is it possible to create a potential function without floor?"**
Yes — that's exactly why Φ = 2n − c is the standard choice. It uses no floor, no piecewise cases, and no reference to initial capacity. It depends only on the current number of elements and the current capacity.
