# Question: Tree data structures in OCaml
**Paper**: P1
**Module**: Foundations of Computer Science
**Topic ID**: ocaml_tree_structures
**Date**: 2026-04-05 15:30
**Score**: 0.75 (adjusted up from 0.6 — Empty/None variant is valid for a general binary tree; question was underspecified)

## Question
Define an OCaml type for a binary tree that holds integers at its leaves (internal nodes hold no data). Write a function `tree_depth : tree -> int` that returns the depth, and a function `mirror : tree -> tree` that swaps left and right subtrees at every level. What is the time complexity of `mirror`, and why?

## Student Answer
First attempt (abandoned):
```ocaml
type tree =
| Leaf of int
| Branch of tree list

let rec tree_depth = function
| Leaf _ -> 1
| Branch x -> 1 + max (List.map (fun t -> tree_depth t) x)

let max = List.fold -infinity (fun a x -> if x > a then x else a)
```

Second attempt:
```ocaml
type tree =
| None
| Leaf of int
| Inter of tree * tree

let rec tree_depth = function
| None -> 0
| Leaf _ -> 1
| Inter (l, r) -> 1 + max (tree_depth l) tree_depth r

let rec mirror = function
| None -> None
| Leaf x -> Leaf x
| Inter (l, r) -> Inter (mirror r, mirror l)
```

Mirror has time complexity O(n) since we apply mirror to every node in the tree, and the non recursive calls have constant cost.

## Model Answer
```ocaml
type tree = Leaf of int | Node of tree * tree

let rec tree_depth = function
  | Leaf _ -> 1
  | Node (l, r) -> 1 + max (tree_depth l) (tree_depth r)

let rec mirror = function
  | Leaf x -> Leaf x
  | Node (l, r) -> Node (mirror r, mirror l)
```

`mirror` is O(n) where n is the number of nodes — it visits every node exactly once, doing O(1) work at each (constructing a new Node with swapped children).

## Result: PARTIAL

**Score**: 0.75 (adjusted up from 0.6)

## Feedback
`mirror` is correct and the O(n) complexity explanation is spot on. Type design with an Empty variant is a valid choice for a general binary tree (question was underspecified about strict vs general). Only real error: `tree_depth` has a syntax error — `max (tree_depth l) tree_depth r` needs parentheses: `max (tree_depth l) (tree_depth r)`. Minor: `None` as a constructor name shadows OCaml's built-in; prefer `Empty`.
