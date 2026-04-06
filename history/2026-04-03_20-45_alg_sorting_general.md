# Question: Sorting algorithm comparison
**Paper**: P1
**Module**: Algorithms
**Topic ID**: alg_sorting_general
**Date**: 2026-04-03 20:45
**Score**: 0.4

## Question
Answer the following questions about sorting algorithms.

(a) Complete the table below for the five algorithms listed. For time complexity, give tight bounds (Theta notation where appropriate, Big-O otherwise):

| Algorithm      | Best case | Worst case | Average case | Stable? | In-place? |
|----------------|-----------|------------|--------------|---------|-----------|
| Insertion sort |           |            |              |         |           |
| Mergesort      |           |            |              |         |           |
| Heapsort       |           |            |              |         |           |
| Quicksort      |           |            |              |         |           |
| Counting sort  |           |            |              |         |           |

(b) Explain why no comparison-based sorting algorithm can do better than Omega(n log n) in the worst case.

(c) You have an array of 1,000,000 integers, each in the range [0, 9]. Which algorithm from the table above is most efficient for this input? Justify your answer with a complexity argument.

(d) Mergesort is described as "stable." What does stability mean, and why might it matter in practice? Give a concrete example where stability is important.

## Student Answer
a) Big O is upper bound, and theta is exact bound right. Why do we usually just work with big O rather than theta?
How do you even define theta bound mathematically?

Insertion Sort: O(n), O(n^2), O(n^2), Yes, Yes
Mergesort: O(nlogn), O(nlogn), O(nlogn), Yes?, No
Heapsort: O(n), O(nlogn), O(nlogn), No, No
Quicksort: O(nlogn), O(n^2), O(nlogn), No, Yes
Counting Sort: O(n), O(M) where M is the largest integer in the list, O(n), yes, no

Not really sure on stability for these algorithnms?

Also please explain counting sort?

Please explain heap sort clearer:
Heapsort is the use of a binary min/max heap to sort. A min heap is a binary tree where children nodes are always smaller their parent; this makes the root node have the lowest value; tree layers are filled left to right.

n is number of elements being sorted
Thus a heap has insertion time O(logn) per element, so O(nlogn) to fill the whole heap
Extracting min element involves swapping the min with the final leaf node, then remove min from heap, then heapifying to preserve the heap's property;
O(1) to swap and remove, and O(logn) to heapify-down. Overall heapsort has time complexity O(nlogn)

In best case, building heap is O(n) and but extracting min is still O(logn) per element; luckily the heap gets progressively smaller as we continue, so the total cost actually looks more like O(logn + logn-1 + logn-2 ... + log1 = log(1/2 n (n + 1))) which is equivalent to O(log(n))
Thus best case is O(n)

b) Why is the lowest possible worst case bound omega(nlogn)
In order to sort n elements into a list, we need to compare every element with every other element (either implictly or explictly)

In order to track comparisons, we can build a graph

Initially the graph has no edges, and n nodes (for each element)

When we compare 2 elements, we add a directed arc between their nodes depending on the sort function.
E.g. if a <= b, then add a directed edge from a to b

Finding a sorted order is now equivalent to finding an origin (mother vertex).

In the worst case every node must be connected to log(n) other nodes for a mother vertex to exist.

Therefore there is no way to get better performance than O(nlogn) for comparison based sorts.

c) Counting sort is ideal for this, and will run in linear time complexity while others will require linearithmic time complexity

O(n) vs O(nlogn)

n = 1,000,000, which is relatively low when working with logarithms (log(1,000,000) = 6), implying the linearithmic algorithms can be approximated to linear time complexity too (ignore the constant 6).

Regardless, counting sort will likely still outperform them because of its simple design when working with numbers within a small range.

d) A sorting algorithm is stable if it preserves all ordering unless there is a violation of the sorting constraint (i.e. a is before b but a > b and we are sorting into ascending order).

Stability is important in cases where you would like to keep the number of swaps as low as possible.
For example, if you are sorting specific images of an operating system to assign them to virtual machines (e.g. based off CPU usage), you only want to re-assign an image to different virtual machines if it is actually required, as swapping different images onto a virtual machine is a long process.

## Model Answer
**(a)**

| Algorithm      | Best case     | Worst case    | Average case  | Stable? | In-place? |
|----------------|---------------|---------------|---------------|---------|-----------|
| Insertion sort | Θ(n)          | Θ(n²)         | Θ(n²)         | Yes     | Yes       |
| Mergesort      | Θ(n log n)    | Θ(n log n)    | Θ(n log n)    | Yes     | No        |
| Heapsort       | Θ(n log n)    | Θ(n log n)    | Θ(n log n)    | No      | Yes       |
| Quicksort      | Θ(n log n)    | Θ(n²)         | Θ(n log n)    | No      | Yes       |
| Counting sort  | Θ(n + k)      | Θ(n + k)      | Θ(n + k)      | Yes     | No        |

Where k is the range of input values. Note: the question asks for Theta (tight) bounds where possible.

**(b)** Any comparison-based sort can be modelled as a decision tree, where each internal node is a comparison and each leaf is one of the n! possible permutations of the input. Since a binary tree of height h has at most 2^h leaves, we need 2^h >= n!, giving h >= log₂(n!) = Ω(n log n) by Stirling's approximation. Therefore at least Ω(n log n) comparisons are required in the worst case.

**(c)** Counting sort, with complexity Θ(n + k) where k = 10 (range [0,9]). This gives Θ(n) = Θ(1,000,000), which is linear. Comparison-based sorts require Ω(n log n) ≈ 20,000,000 operations. Counting sort is asymptotically faster and also has very low constant factors for integer data.

**(d)** A stable sorting algorithm preserves the relative order of elements with equal keys. This matters when sorting by multiple criteria: e.g., if you sort a list of students first by name (alphabetically), then stable-sort by grade, students with the same grade remain in alphabetical order. Without stability, the second sort could scramble the ordering from the first sort.

## Result: PARTIAL

**Score**: 0.4

## Feedback
**What was right:**
- Insertion sort, mergesort, and quicksort entries are mostly correct (values are right, though you should use Θ notation as the question asks for tight bounds).
- Correct identification of counting sort for part (c) with a reasonable justification.
- The general idea of stability in part (d) is roughly captured.

**What was wrong or missing:**
- **Heapsort best case is Θ(n log n), not O(n).** Your derivation contains a critical error: Σ log(i) for i=1 to n = log(n!) = Θ(n log n) by Stirling's approximation, NOT O(log n). The sum log(1) + log(2) + ... + log(n) grows as n log n, not log n.
- **Heapsort IS in-place** — it sorts within the array by swapping elements into the sorted portion at the end of the array. You wrote "No" which is incorrect.
- **Counting sort complexity** is Θ(n + k) where k is the range, not O(M) where M is the maximum. The distinction matters: if values are in [1000, 1009], k = 10 not 1009.
- **Part (b) is incorrect.** The standard proof uses a decision tree argument (see model answer), not a graph/mother-vertex argument. Your claim that "every node must be connected to log(n) other nodes for a mother vertex to exist" is not a valid theorem.
- **Part (d):** Stability is NOT about minimising swaps. It is about preserving relative order of equal-key elements. Your VM example doesn't clearly illustrate stability — the classic example is multi-key sorting (sort by one field, then stable-sort by another).
- You used Big-O throughout when the question specifically asked for Theta (tight bounds) where appropriate.

**Key topics to review:**
- Decision tree lower bound for comparison-based sorting
- Heapsort analysis (especially best case and in-place property)
- Counting sort complexity (n + k, not n + M)
- Formal definitions of Θ, O, and Ω notation
- What stability actually means and why it matters for multi-key sorting

## Student Questions

**Q: Why do we usually just work with Big O rather than Theta?**
Big O gives an upper bound, which is often sufficient when we want to guarantee "this algorithm won't be worse than X." Θ (Theta) is a tight bound meaning the function grows at exactly that rate (both upper and lower bounded). We use Big O more casually because: (1) worst-case upper bounds are often what we care about for guarantees, (2) proving tight bounds requires showing both directions which is harder, and (3) in practice, saying "this is O(n²)" is usually understood to mean "this is about n²." However, in formal analysis (like this question), Θ is more precise and preferred when you can prove it.

**Q: How do you define Theta bound mathematically?**
f(n) = Θ(g(n)) means there exist positive constants c₁, c₂, and n₀ such that for all n >= n₀: c₁·g(n) <= f(n) <= c₂·g(n). In other words, f(n) is sandwiched between two constant multiples of g(n) for sufficiently large n. Compare: O gives only the upper half (f(n) <= c·g(n)), and Ω gives only the lower half (f(n) >= c·g(n)). So Θ(g(n)) = O(g(n)) ∩ Ω(g(n)).

**Q: Not really sure on stability for these algorithms?**
- **Insertion sort**: Stable — equal elements are never swapped past each other (the inner loop uses `<=` not `<`).
- **Mergesort**: Stable — when merging, if two elements are equal, the one from the left subarray is taken first, preserving original order.
- **Heapsort**: Not stable — the heap operations can rearrange equal elements unpredictably.
- **Quicksort**: Not stable (standard implementation) — partitioning swaps elements across the pivot, potentially reordering equal elements.
- **Counting sort**: Stable — by iterating the input array from right to left when placing elements into the output, equal elements maintain their original relative order.

**Q: Please explain counting sort?**
Counting sort works for integers in a known range [0, k]. Steps: (1) Create a count array of size k+1, initialized to 0. (2) For each element in the input, increment count[element]. (3) Compute prefix sums of the count array so count[i] now tells you the position where elements with value i should end in the output. (4) Iterate through the input array (right to left for stability), place each element at position count[element]-1 in the output, and decrement count[element]. Time: Θ(n + k). Space: Θ(n + k). It is NOT comparison-based, which is why it can beat the Ω(n log n) lower bound.

**Q: Please explain heap sort clearer (feedback on your explanation)?**
Your understanding of the heap structure is correct. A few clarifications: (1) In a min-heap, children are always *greater than or equal to* their parent (you wrote "smaller," which describes a max-heap from the child's perspective — be careful with the direction). (2) Building a heap via Floyd's algorithm (bottom-up heapify) is O(n), not O(n log n) — this is a well-known result because most nodes are near the bottom and need little sifting. (3) Your best-case analysis is wrong: the extraction phase still requires Θ(n log n) total work because Σ log(i) = log(n!) = Θ(n log n), not O(log n). The sum log(1) + log(2) + ... + log(n) doesn't simplify to log(n) — it's much larger. (4) Heapsort is in-place: the sorted elements are placed at the end of the same array as the heap shrinks — no auxiliary array is needed.
