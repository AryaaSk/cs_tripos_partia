# Question: Higher-order functions (map, fold, filter)
**Paper**: P1
**Module**: Foundations of Computer Science
**Topic ID**: ocaml_higher_order_functions
**Date**: 2026-04-02 23:01
**Score**: 0.6

## Question
1. What does `List.fold_left f a [x1; x2; x3]` compute? Write out the expression it evaluates to in terms of f, a, x1, x2, x3.
2. Write an OCaml function using `fold_left` to compute the length of a list (without using `List.length`).
3. `fold_left` is tail-recursive but `fold_right` is not. Why does this matter in practice, and in what situation would you still prefer `fold_right`?

## Student Answer
1) List.fold_left applies a function to each element of the list from left to right, storing the ongoing result in an accumulator.

The given line would evaluate to f(f(f(a, x1), x2), x3)

fold_left starts from the left and goes right?

2) let length l = List.fold_left 0 (fun a x -> a + 1) l

3)
Let's see why fold_left is tail recursive and fold_right is not
let rec fold_left a f = function
    | x :: xs -> fold_left (f a x) xs
    | [] -> a
    
How to implement fold right (from right -> left) in ocaml?

If a function is tail-recursive, that is that the recursive call to the function is not surrounded by any logic (wrapping functions, exception handelrs), then the compiler can optimise at runtime to clear the previous recursion instance from the memory stack as the tail-recursive function contains all the information it requires in the function's arguments.

Thus, tail-recursive functions perform better in practice.

You may still use a fold_right operation if you require to go through elements in that specific order (right to left), e.g. if you are parsing some language text written in Arabic.

## Model Answer
1. `List.fold_left f a [x1; x2; x3]` evaluates to `f (f (f a x1) x2) x3`. It applies f to the accumulator and each element from left to right, threading the result through.

2. `let length l = List.fold_left (fun acc _ -> acc + 1) 0 l` — the function argument comes first, then the initial accumulator, then the list. The signature is `fold_left : ('a -> 'b -> 'a) -> 'a -> 'b list -> 'a`.

3. `fold_left` is tail-recursive because the recursive call is the last operation — the result of `fold_left` on the tail is the final result, so OCaml can reuse the stack frame. `fold_right` must first recurse to the end of the list, then apply f as the stack unwinds, so it uses O(n) stack space and can cause stack overflow on long lists. You would still prefer `fold_right` when building a list with cons (::), since `fold_right (fun x acc -> x :: acc) [1;2;3] []` preserves order naturally, whereas `fold_left` would reverse it.

## Result: PARTIAL

**Score**: 0.6

## Feedback
Part 1 is correct — good expansion of the expression. Part 2 has a parameter order error: `List.fold_left` takes the function first, then the accumulator, then the list. You wrote `List.fold_left 0 (fun a x -> a + 1) l` but it should be `List.fold_left (fun acc _ -> acc + 1) 0 l`. This is an important detail — getting the API signature right matters in exams. Part 3 shows good understanding of tail recursion and why it matters (stack frame reuse), and the fold_left implementation is structurally correct. However, the example for when to prefer fold_right is weak — the canonical reason is for building lists with cons (::), which naturally associates right. `fold_right (fun x acc -> x :: acc) lst []` preserves list order, while fold_left with cons would reverse it. The Arabic text example doesn't really apply since fold direction is about how the function associates, not text directionality.

## Student Questions
**"fold_left starts from the left and goes right?"** — Yes, exactly. `fold_left f a [x1; x2; x3]` processes x1 first, then x2, then x3, accumulating from the left: `f (f (f a x1) x2) x3`. `fold_right` goes the other direction: `f x1 (f x2 (f x3 a))` — it processes x3 first (at the bottom of the recursion), then x2, then x1 as the stack unwinds.

**"How to implement fold right (from right → left) in OCaml?"** — Here is a standard implementation:
```ocaml
let rec fold_right f lst a = match lst with
  | [] -> a
  | x :: xs -> f x (fold_right f xs a)
```
Notice the recursive call `fold_right f xs a` is NOT in tail position — its result is passed to `f`, so the stack frame can't be reused. That's why it's not tail-recursive. A tail-recursive version can be written by reversing the list first: `let fold_right f lst a = List.fold_left (fun acc x -> f x acc) a (List.rev lst)`.
