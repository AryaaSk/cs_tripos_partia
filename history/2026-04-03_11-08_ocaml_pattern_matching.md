# Question: Pattern matching in OCaml
**Paper**: P1
**Module**: Foundations of Computer Science
**Topic ID**: ocaml_pattern_matching
**Date**: 2026-04-03 11:08
**Score**: 0.85

## Question
Consider the following OCaml function:

```ocaml
let rec f xs ys = match (xs, ys) with
  | ([], _) -> ys
  | (_, []) -> xs
  | (x::xt, y::yt) -> if x < y then x :: f xt ys else y :: f xs yt
```

(a) What does this function compute? Give a one-sentence description.
(b) The pattern matching here is exhaustive. If we removed the second arm `(_, []) -> xs`, would the compiler warn about non-exhaustive matching? Explain why or why not.
(c) Write a pattern-matching function `last : 'a list -> 'a` that returns the last element of a non-empty list, and raises an exception on the empty list.

## Student Answer
a) This function merges 2 sorted lists into 1 larger sorted list. xs and ys are assumed to be sorted as a pre-condition.

b) The compiler would warn us because we have not considered all the possible cases which would arise; we would be missing the (x::xs, []) case.

Thus if this case was reached, the compiler wouldn't know which branch to take in the pattern-match, hence the warning.

c)
exception Empty;
(* how to give a type to exception, is it like exception E of string ? *) 

let rec last = function
    | [] -> raise Empty
    | [x] -> x
    | _ :: xs -> last xs

## Model Answer
(a) This function merges two sorted lists into a single sorted list — it is the merge step of merge sort. Both input lists are assumed to be sorted.

(b) Yes, the compiler would warn about non-exhaustive matching. The remaining patterns are `([], _)` and `(x::xt, y::yt)`. The first requires `xs` to be empty; the second requires both lists to be non-empty. The case `(x::xt, [])` (non-empty first list, empty second list) is not covered by either remaining pattern, so the compiler correctly warns that a `Match_failure` exception could be raised at runtime.

(c)
```ocaml
exception Empty

let rec last = function
  | [] -> raise Empty
  | [x] -> x
  | _ :: xs -> last xs
```

## Result: CORRECT

**Score**: 0.85

## Feedback
Excellent work overall. All three parts are substantially correct.

(a) Perfect — you correctly identified the merge function and noted the sorted precondition.

(b) You correctly identified the missing case `(x::xs, [])`. Minor imprecision: the compiler doesn't "not know which branch to take" — rather, *no* branch matches at all, which would cause a `Match_failure` exception at runtime. The warning is about the possibility of reaching a state where no pattern matches, not about ambiguity between branches.

(c) Your code is correct and clean. Good use of `function` syntax for direct pattern matching.

## Student Questions
**"How to give a type to exception, is it like `exception E of string`?"**
Yes, exactly. You can declare exceptions that carry data using `exception E of <type>`. For example:
- `exception Empty` — no payload
- `exception Not_found of string` — carries a string message
- `exception Error of int * string` — carries a tuple

You can then raise them with `raise (Not_found "key missing")` and catch them with `try ... with Not_found msg -> ...`. Exceptions in OCaml are essentially a special extensible variant type (`exn`).
