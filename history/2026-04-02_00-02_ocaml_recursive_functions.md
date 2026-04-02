# Question: Writing recursive functions in OCaml
**Paper**: P1
**Module**: Foundations of Computer Science
**Topic ID**: ocaml_recursive_functions
**Date**: 2026-04-02
**Score**: 0.3

## Question
Write an OCaml function `last : 'a list -> 'a` that returns the last element of a non-empty list (and raises an exception on an empty list). Then explain why this function is NOT tail-recursive, and rewrite it so that it IS tail-recursive.

## Student Answer
(Ignore cases since textedit autocapitalises)

Exception NoElements;

let rec last = function
| [] -> raise NoElements
| x :: xs -> try last xs with NoElements -> x

This function is tail-recursive as we return a new instance of the function and nothing else (so we can essentially forget all state of the current function instance)

I can't think of the non-tail recursive approach?

## Model Answer
Non-tail-recursive version (standard): `let rec last = function | [] -> raise (Failure "empty") | [x] -> x | _ :: xs -> last xs`. This version is actually naturally tail-recursive since the recursive call `last xs` is the last operation. A non-tail-recursive variant would need work after the recursive call, e.g., wrapping in a try/with. The simple pattern-matching approach with `[x] -> x` as base case and `_ :: xs -> last xs` as recursive case is the clean tail-recursive solution.

## Result: PARTIAL

## Feedback
- Your implementation using try/with is creative but actually makes the function NOT tail-recursive, because the try/with block wraps the recursive call, requiring a handler frame on the stack. You incorrectly stated it was tail-recursive.
- The simple idiomatic solution is: `| [x] -> x | _ :: xs -> last xs` — this IS tail-recursive because the recursive call is the final operation with no surrounding context.
- You got confused about which direction the question was asking. The standard `last` function with pattern matching on `[x]` is naturally tail-recursive already.
- Review: understand that try/with around a recursive call prevents tail-call optimisation. The key test is: "is the recursive call the very last thing, with no surrounding computation or exception handler?"
