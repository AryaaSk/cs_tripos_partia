# Question: Algebraic/variant datatypes in OCaml
**Paper**: P1
**Module**: Foundations of Computer Science
**Topic ID**: ocaml_algebraic_datatypes
**Date**: 2026-04-03 18:48
**Score**: 0.7

## Question
In OCaml, define an algebraic datatype `expr` to represent arithmetic expressions. The type should support:
- Integer literals
- Addition of two expressions
- Multiplication of two expressions
- A conditional expression: if the first expression evaluates to zero, use the second; otherwise use the third.

(a) Write the type definition for `expr`.

(b) Write a function `eval : expr -> int` that evaluates an expression to an integer. Use pattern matching.

(c) What is the type of the following OCaml expression? Explain your answer.
    `fun f x -> f (f x)`

(d) Define a function `depth : expr -> int` that returns the depth of the expression tree (where a leaf has depth 1).

## Student Answer
a) 
type expr =
| Int of int
| Add of expr * expr
| Mult of expr * expr
| Cond of expr * expr * expr

b)
let rec eval = function
| Int x -> x
| Add (e1, e2) -> (eval e1) + (eval e2)
| Mult (e1, e2) -> (eval e1) * (eval e2)
| Cond (p, e1, e2) -> if ((eval p) = 0) then (eval e1) else (eval e2)

c) This expression has type ('a -> 'a) -> 'a -> 'a

The function's 2 parameters are curried, i.e. the function fun f x -> ... is equivalent to fun f -> fun x -> ...

Hence why the expression starts with ('a -> 'a) -> 'a ...

Now within the function's body, we notice a composition f (f x); this implies that the input and output type of the function are the same, hence why I was able to label the function as 'a -> 'a rather than 'a -> 'b

Next, we now that the function's second parameter is used as input to the function, so it must also be of the same type; and since we return an output of f, we know this must also be the same type, hence why we end with ... -> 'a

d)
let max a b = if a > b then a else b ;;

let rec depth = function
| Int _ -> 1
| Add (e1, e2) -> 1 + max (depth e1) (depth e2)
| Mult (e1, e2) -> 1 + max (depth e1) (depth e2)
| Cond (p, e1, e2) -> (* first eval p to know which branch to follow *)
                    let val = eval p in;
                    let pDepth = depth p in;
                    if val = 0 then
                        1 + max pDepth (depth e1)
                    else
                        1 + max pDepth (depth e2)

## Model Answer
(a) `type expr = Int of int | Add of expr * expr | Mult of expr * expr | Cond of expr * expr * expr`

(b)
```ocaml
let rec eval = function
  | Int n -> n
  | Add (e1, e2) -> eval e1 + eval e2
  | Mult (e1, e2) -> eval e1 * eval e2
  | Cond (e1, e2, e3) -> if eval e1 = 0 then eval e2 else eval e3
```

(c) The type is `('a -> 'a) -> 'a -> 'a`. Since `f` is applied to `x` and then to the result of `f x`, both the input and output of `f` must be the same type `'a`. Since `x` is passed to `f`, it must also be `'a`, and the final result is `'a`.

(d) Depth is a **structural** property of the expression tree — it does not depend on evaluation. All children must be considered regardless of what they evaluate to:
```ocaml
let rec depth = function
  | Int _ -> 1
  | Add (e1, e2) | Mult (e1, e2) -> 1 + max (depth e1) (depth e2)
  | Cond (e1, e2, e3) -> 1 + max (depth e1) (max (depth e2) (depth e3))
```
Note: OCaml has a built-in `max` function, so defining your own is unnecessary. Also, or-patterns (`Add (e1, e2) | Mult (e1, e2)`) can combine cases with the same structure.

## Result: PARTIAL

**Score**: 0.7

## Feedback
Parts (a)–(c) are excellent — correct type definition, correct eval with clean pattern matching, and a thorough type inference explanation.

Part (d) has two issues:
1. **Conceptual error**: Tree depth is a *structural* property, not a semantic one. You should not call `eval` to decide which branch to follow — all three children of `Cond` contribute to the tree's depth regardless of what the condition evaluates to. The correct approach is `1 + max (depth p) (max (depth e1) (depth e2))`.
2. **Syntax errors**: `let val = eval p in;` — the semicolons after `in` are not valid OCaml. `let ... in` is an expression that continues with the body; no semicolon is needed.

## Student Questions
**"Is there a concise way to handle the last 3 cases in 1?"** — Not all three in one pattern since `Cond` has three sub-expressions while `Add`/`Mult` have two. However, you can combine the two binary cases using an or-pattern: `Add (e1, e2) | Mult (e1, e2) -> 1 + max (depth e1) (depth e2)`. The `Cond` case must remain separate.

**"What is the OCaml built-in max function?"** — OCaml provides `max : 'a -> 'a -> 'a` in the standard library (Stdlib). It works on any comparable type using polymorphic comparison, so `max 3 5` returns `5`. No need to define your own.

**"Are Java math functions at java.lang.Math?"** — Yes, `java.lang.Math` provides static methods like `Math.pow`, `Math.abs`, `Math.max`, `Math.min`, `Math.sqrt`, etc. However, there is no `Math.gcd` in the standard library (prior to Java 9's internal use) — you'd typically write your own using Euclid's algorithm, or use `BigInteger.gcd()`.
