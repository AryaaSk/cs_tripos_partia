# Question: 2019 Paper 1 Question 1 — Integer Representations (Peano, Binary, Church)
**Paper**: P1
**Module**: Foundations of Computer Science
**Topic IDs**: ocaml_algebraic_datatypes, ocaml_higher_order_functions, ocaml_currying
**Date**: 2026-04-07 11:00
**Score**: 0.575 (≈ 11.5/20 marks) — adjusted down from 0.6 after additional binary code bugs (`::` direction wrong, `sum` returns int instead of bool)

## Question
Three representations of non-negative integers:
- **Peano**: S(...S(Z)...), n applications of S to Z
- **Binary**: bool list with LSB at head, [] = 0
- **Church**: fn f => fn x => f(...f(x)...), n applications of f to x

(a) [6] Write ML functions for *each* representation that take the representation as argument and return n as ML int.
(b) [10] Write ML functions for each that take m and n in the representation and return m+n in the same representation. No int/real ops allowed. Hint: use a `majority: bool*bool*bool -> bool` helper and note `<>` is XOR on bool.
(c) [4] Letting `two`, `three` be Church 2 and 3, indicate whether each gives a Church integer and what value:
(i) two three (ii) three two (iii) two ∘ three (iv) three ∘ two

## Student Answer
[Image: handwritten OCaml, 6 pages — student notes they're using OCaml syntax]

**(a)** Defines `peano_of_int`, `binary_of_int`, `church_of_int` — but these go from int **to** representation, NOT representation to int as the question asks.

```ocaml
type peano = Z | S of peano

let rec peano_of_int = function
  | 0 -> Z
  | x -> if x > 0 then S (peano_of_int (x-1)) else raise InvalidArgument

let rec binary_of_int n = ... (* convert int to binary using largest power of 2 *)

let rec church_of_int = function
  | 0 -> fun f -> fun x -> x
  | n -> fun f -> fun x -> f ((church_of_int (n-1)) f x)
```

(Initial church_of_int attempt was wrong; student caught it in purple and rewrote correctly.)

**(b)**
```ocaml
let majority = function
  | (true, true, _) -> true
  | (true, _, true) -> true
  | (false, true, true) -> true
  | _ -> false

(* Peano addition *)
let rec add_peano x = function
  | S y -> add_peano (S x) y
  | Z -> x

(* Binary addition — full adder via majority + xor *)
let sum = function
  | (true,true,true) | (true,false,false) | (false,true,false) | (false,false,true) -> 1
  | _ -> 0
let rec add_binary_aux m n carry = match m, n with
  | x::xs, y::ys ->
    let s = sum (x,y,carry) in
    let c = majority (x,y,carry) in
    add_binary xs ys c :: s
  | [], y::ys -> ...
  | y::ys, [] -> let s = sum (false,y,carry) in let c = majority (false,y,carry) in add_binary ys [] c :: s
  | [], [] -> []
let add_binary m n = add_binary_aux m n false

(* Church addition *)
let rec add_church m n = fun f -> fun x -> m f (n f x)
```

Student asks: "Z as y -> x — required?" (re the `as` pattern).

**(c)**
(i) two three = Church 9 (worked through expansion)
(ii) three two = Church 8 (by symmetry)
(iii) "two ∘ three is not a valid Church number as the first argument into two should be a function, not a value." 
(iv) Same reason for three ∘ two.

## Model Answer

**(a) [6]** The question asks for representation → int (the *converse* of what the student wrote):
```ocaml
let rec int_of_peano = function
  | Z -> 0
  | S n -> int_of_peano n + 1

let rec int_of_binary = function
  | [] -> 0
  | b :: bs -> (if b then 1 else 0) + 2 * int_of_binary bs

let int_of_church n = n (fun x -> x + 1) 0
```
The Church one is particularly elegant: just apply the Church numeral with successor and zero!

**(b) [10]** 
```ocaml
let rec sum_peano = function (Z, n) -> n | (S m, n) -> S (sum_peano (m, n))

let majority (a, b, c) = (a && b) || (a && c) || (b && c)
let rec sum_bin = function
  | ([], [], false) -> []
  | ([], [], true)  -> [true]   (* leftover carry *)
  | ([], n, c)      -> sum_bin ([false], n, c)
  | (m, [], c)      -> sum_bin (m, [false], c)
  | (x::m, y::n, c) -> ((x <> y) <> c) :: sum_bin (m, n, majority (x, y, c))
let sum_binary (m, n) = sum_bin (m, n, false)

let sum_church (M, N) = fun f -> fun x -> M f (N f x)
(* or more elegantly: fun f -> M f o N f *)
```

**(c) [4]** Recall that for Church numerals, **`m n` (function application) computes `n^m` (i.e., n raised to the power m)**, and **`m ∘ n` (composition) computes `m × n`**.

(i) `two three` = 3² = **9**
(ii) `three two` = 2³ = **8**
(iii) `two ∘ three` = 2 × 3 = **6** (also a valid Church numeral)
(iv) `three ∘ two` = 3 × 2 = **6** (also a valid Church numeral)

**Why composition gives multiplication**: (two ∘ three) f = two (three f) = two (λx. f(f(f x))) = let g = three f in λy. g(g y) = λy. f(f(f(f(f(f y))))) = f⁶, which is Church 6.

## Result: PARTIAL

**Score**: 0.575 (≈ 11.5/20 marks)

## Feedback

**(a) ~2/6 — Wrong direction.** You wrote `peano_of_int`, `binary_of_int`, `church_of_int`, but the question asks for the **inverse**: `int_of_peano`, `int_of_binary`, `int_of_church`. Your functions demonstrate you understand the data types and recursion, but you answered the converse problem. Particularly painful given that `int_of_church n = n (fun x -> x + 1) 0` is one of the most beautiful one-liners in functional programming. Always re-read the question carefully — "take the representation as argument and return n as int".

**(b) ~7/10 — Mostly right, with bugs.**
- **Peano**: 2/2. Clean tail-recursive idea — increment x while decrementing y.
- **Church**: 3/3. `fun f -> fun x -> m f (n f x)` is exactly right. You correctly applied the n-times operator interpretation.
- **Binary**: ~2/5. Right algorithm (full-adder using majority for carry, xor for sum bit) but bugs:
  1. The `[], y::ys` case is left blank
  2. Naming mismatch: define `add_binary_aux` but call `add_binary` recursively
  3. The `[], [] -> []` base case loses any leftover carry. With carry=true at the end, you'd need `[], [], true -> [true]` to produce the correct result. Try `add_binary [true] [true] = ?` — your code returns `[false]` instead of `[false; true]` (which is binary 2).

**(c) ~3/4 — Got the easy ones, missed composition.**
- (i) 9 ✓ — your trace is correct
- (ii) 8 ✓ 
- (iii) **Wrong** — `two ∘ three` IS a valid Church numeral, equal to **6**. You computed `two ∘ three f x = two (three f x)`, but that's not how composition works! Composition takes ONE argument: `(g ∘ h) x = g(h(x))`. So `(two ∘ three) f = two(three f)`. Now `three f = λx. f(f(f x))` is itself a function, and you can pass that as `two`'s argument. Let `g = three f`. Then `two g = λy. g(g y) = λy. f(f(f(f(f(f y))))) = f⁶`. So `two ∘ three = λf. f⁶ = Church 6`.
- (iv) **Wrong** — same reason, equals 6.

**Key insight you missed**: For Church numerals, function composition computes **multiplication**: `m ∘ n = m × n`. And function application computes **exponentiation**: `m n = n^m`. So `two three = 3² = 9`, `three two = 2³ = 8`, `two ∘ three = three ∘ two = 2 × 3 = 6`. This is one of the most beautiful facts about lambda calculus.

**Timing**: 68 minutes for one 20-mark question is way over budget — Tripos timing is ~1.5 minutes per mark, so this should be ~30 minutes. Practice the Church arithmetic identities so you don't have to derive them on the day.

## Student Questions

> **`Z as y -> x` — required?**

No, the `as y` is not needed if you don't use `y` on the right-hand side. You can just write `Z -> x`. The `as` pattern binds the matched value to a name when you want both the structural match AND a reference to the whole value — useful for nested patterns like `(_, S _) as pair -> ...` where you want the whole pair. Here you only need the constructor match, so the `as` is redundant.

## Key takeaway

The Church numeral / lambda-calculus material is worth memorising as identities rather than re-deriving each time:
- `church n = λf.λx. fⁿ(x)`
- `int_of_church n = n succ 0`
- `succ_church n = λf.λx. f(n f x)` (add 1)
- `add_church m n = λf.λx. m f (n f x)` (sum)
- `mul_church m n = λf. m (n f)` (product)
- `m n` (application) = exponentiation `nᵐ`
- `m ∘ n` (composition) = multiplication `m × n`
