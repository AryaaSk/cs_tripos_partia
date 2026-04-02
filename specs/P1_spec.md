# Cambridge Computer Science Tripos -- Paper 1 Comprehensive Specification (2010-2025)

This document is an exhaustive analysis of every question that has appeared on Paper 1 of the Cambridge Computer Science Tripos Part IA examinations from 2010 to 2025 inclusive (16 papers total). It merges data from the 2010-2017 era and the 2018-2025 era into a single definitive reference for exam preparation, covering topic frequency, question styles, subtopic breakdowns, trends, gap analysis, and strategic guidance.

---

## Table of Contents

1. [Paper Structure Overview](#1-paper-structure-overview)
2. [Year-by-Year Detailed Breakdown](#2-year-by-year-detailed-breakdown)
3. [Topic Frequency Analysis](#3-topic-frequency-analysis)
4. [Detailed Subtopic Breakdown by Module](#4-detailed-subtopic-breakdown-by-module)
5. [Common Question Patterns and Styles](#5-common-question-patterns-and-styles)
6. [Trends Over Time](#6-trends-over-time)
7. [Must-Know Topics](#7-must-know-topics)
8. [Gap Analysis: Disappeared Topics and Blind Spots](#8-gap-analysis-disappeared-topics-and-blind-spots)
9. [Exam Strategy Notes](#9-exam-strategy-notes)

---

## 1. Paper Structure Overview

### 2010-2011 Format (9 questions, answer 5)
- **Section A**: Foundations of Computer Science (Questions 1-2, choose 1)
- **Section B**: Discrete Mathematics I (Questions 3-4, choose 1)
- **Section C**: Algorithms I (Questions 5-6, choose 1)
- **Section D**: Mixed section (Questions 7-9, choose 2) -- typically contained OOP/Java, Software Design, Floating-Point Computation, and/or Computer Fundamentals

### 2012-2013 Format (8 questions, answer 5, at least 1 from each section)
- **Section A**: Foundations of Computer Science (Questions 1-2)
- **Section B**: Discrete Mathematics I (Questions 3-4)
- **Section C**: Algorithms I (Questions 5-6)
- **Section D**: Floating-Point Computation + OOP with Java (Questions 7-8)

### 2014-2017 Format (9 questions, answer 5)
- **Section A**: Foundations of Computer Science (Questions 1-2, choose 1)
- **Section B**: Object-Oriented Programming (Questions 3-4, choose 1)
- **Section C**: Numerical Methods (Questions 5-6, choose 1)
- **Section D**: Algorithms (Questions 7-9 or 7-10, choose 2)

### 2018-2021 Format (10 questions, answer 5)
- **Section A**: Foundations of Computer Science (Questions 1-2, choose 1)
- **Section B**: Object-Oriented Programming (Questions 3-4, choose 1)
- **Section C**: Numerical Methods (2018-2019) / Introduction to Probability (2020-2021) (Questions 5-6, choose 1)
- **Section D**: Algorithms (Questions 7-10, choose 2)

### 2022-2025 Format (10 questions, answer 5)
- **Section A**: Foundations of Computer Science (Questions 1-2, choose 1)
- **Section B**: Object-Oriented Programming (Questions 3-4, choose 1)
- **Section C**: Introduction to Probability (Questions 5-6, choose 1)
- **Section D**: Algorithms 1 (Questions 7-8, choose 1)
- **Section E**: Algorithms 2 (Questions 9-10, choose 1)

### Key Structural Changes (Chronological)
- **2014**: Discrete Mathematics I removed from Paper 1. Floating-Point Computation replaced by Numerical Methods. OOP promoted to its own section.
- **2018**: Paper expanded from 9 questions to 10 questions. Algorithms section expanded to 4 questions (choose 2).
- **2020**: Numerical Methods/Analysis replaced by Introduction to Probability in Section C. FoCS language shifted from Standard ML to OCaml.
- **2022**: Algorithms split into Algorithms 1 (Section D) and Algorithms 2 (Section E), each with 2 questions (choose 1 from each).

### Module Lifespans

| Module | Years Active | Papers |
|--------|-------------|--------|
| Foundations of Computer Science | 2010-2025 | All 16 years |
| Object-Oriented Programming (Java) | 2010-2025 | All 16 years |
| Algorithms (combined) | 2010-2025 | All 16 years |
| Discrete Mathematics I | 2010-2013 | 4 years only |
| Floating-Point Computation | 2010-2013 | 4 years only |
| Numerical Methods | 2014-2017 | 4 years only |
| Numerical Methods/Analysis | 2018-2019 | 2 years only |
| Introduction to Probability | 2020-2025 | 6 years |
| Software Design | 2010 only | 1 year only |
| Computer Fundamentals | 2011 only | 1 year only |

---

## 2. Year-by-Year Detailed Breakdown

---

### 2010 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Lazy lists in ML: datatype declaration, interleave, map on lazy lists, iterates (f^n(x)), iterates2 (all pairs f^m(x), g^n(y)) |
| 2 | A | FoCS | foldl in ML: explanation, nested foldl, partitioning function g; selection sort in ML with O-notation; multiplication table generation; 3D table generation with curried functions |
| 3 | B | Discrete Maths I | Structured proofs: propositional logic ((A=>B)^(C=>not B))=>(A=>not C); predicate logic with unique existence |
| 4 | B | Discrete Maths I | Predicate logic formalisation: membership, fighting societies; satisfiability of constraints; formalising "somebody talks about everything" with quantifier ordering |
| 5 | C | Algorithms I | Mergesort: basic principle, step-by-step illustration; insertion sort as mergesort variant, recurrence relation O(n^2); linked list mergesort O(n log n) space O(1); array-to-list conversion strategy |
| 6 | C | Algorithms I | Matrix multiplication: direct O(n^3); divide-and-conquer (Strassen's algorithm), recurrence relation, solving to O(n^log2(7)) |
| 7 | D | OOP with Java | Interface vs abstract class (3 differences); deep cloning of Car/Tyre objects; private fields; marker interfaces (Cloneable); shallow vs deep copy bugs |
| 8 | D | Software Design | UML use case diagram for medical system; UML class diagram; Java class declarations; UML interaction/sequence diagram; variable roles |
| 9 | D | Floating-Point | IEEE 64-bit double format; absolute/relative/rounding/truncation error; machine epsilon; IEEE basic operations error properties; Taylor series for cosine implementation issues |

---

### 2011 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Labyrinth representation in ML: next function for adjacent positions; reachability check with termination; shortest path via BFS (space-efficient) |
| 2 | A | FoCS | Exceptions in ML: exception handling, cannot function (detecting specific exception); tree datatype with bun/cheese functions; equivalent non-exception version |
| 3 | B | Discrete Maths I | Structured proofs: introduction/elimination rules for implication and negation; contrapositive proof; proof by contradiction |
| 4 | B | Discrete Maths I | Directed graphs as ordered pairs; reflexivity, transitivity, density, totality properties of relations; universal quantifier rules |
| 5 | C | Algorithms I | Binary min-heap: decreaseKey; generalised changeKey; k-ary min-heap: properties, array representation, heapify algorithm; complexity analysis as function of n and k |
| 6 | C | Algorithms I | Top-k elements: priority queue approach; order statistics approach; random key selection from hash table with chaining |
| 7 | D | Computer Fundamentals | Von Neumann architecture; DRAM vs SRAM; signed integer representation (two's complement); addressing modes; pseudo instructions; the stack; indirect jumps; register file design tradeoffs |
| 8 | D | Floating-Point | 3-bit mantissa/exponent representation; hidden bit; smallest positive IEEE float for sin(x); four rounding rules; iteration step count techniques; precision checking for (a+b+c)/(d+e) |
| 9 | D | OOP with Java | EncapsulatedTermDay: data encapsulation, exceptions on invalid input; bit-packing into single primitive; immutable version; Singleton/Flyweight design pattern for unique objects |

---

### 2012 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Binary search tree operations in ML: union of two BSTs; takeSlice (range query); dropSlice (range deletion); tree identity vs structural equality |
| 2 | A | FoCS | fn-notation, curried functions: replicate function; references in ML: shared references, aliasing diagram; side effects with map and references |
| 3 | B | Discrete Maths I | Tautologies and truth tables; structured proofs: implication intro/elim, negation elim, falsity elim; proof by contradiction; Peirce's law ((p=>q)=>p)=>p |
| 4 | B | Discrete Maths I | Relations as directed graphs on {1,2,3}; transitivity; universal quantifier intro/elim rules; structured proof of transitivity of implication |
| 5 | C | Algorithms I | Quicksort: explanation, partition analysis with constant ratio alpha, minimum recursion depth; all-equal elements case; random pivot selection advantages/disadvantages |
| 6 | C | Algorithms I | BST search sequence validation: valid/invalid sequences, linear validation algorithm; BST vs min-heap comparison: necessary/sufficient criteria, sorted output in linear time |
| 7 | D | Floating-Point | Floating-point multiplication steps; exceptions during multiplication; dividing by constant 10 in binary; Newton-Raphson iteration principle; square root iteration convergence |
| 8 | D | OOP with Java | Immutable Complex class; generics without/with Generics; disadvantages of Object-based approach; type erasure and LinkedList<Complex<Double>> issue |

---

### 2013 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | ML datatypes and pattern matching; generating all binary trees from label/tree-list pairs; all possible BSTs with given inorder traversal (Catalan number of trees) |
| 2 | A | FoCS | Permutation generation in ML: perms function analysis; lazy list version that fails to be lazy; fixing laziness in lperms |
| 3 | B | Discrete Maths I | Predicate logic formalisation of set assertions (equality, membership, disjointness/overlap); structural induction over lists; proving revapp(xs,[]) = rev(xs) |
| 4 | B | Discrete Maths I | Structured proof rules for universal/existential quantifiers and negation; proving (forall x. not P(x)) => not(exists x. P(x)); proving (not forall x. not P(x)) => exists x. P(x) |
| 5 | C | Algorithms I | FSA string matching: algorithm description, complexity; building FSA for pattern "pepep"; suffix function sigma_P(x); proofs/counterexamples about suffix function properties |
| 6 | C | Algorithms I | Dynamic programming: longest palindrome subsequence (LPS); recursive equation; bottom-up DP algorithm; O(n^2) complexity; recovering all LPSs |
| 7 | D | Floating-Point | Exponentiation error analysis: power1 (linear) vs power2 (fast/repeated squaring); worst-case relative error for n=100; expected error; random walk estimate; exact result conditions |
| 8 | D | OOP with Java | Sparse matrix in Java: Element with encapsulation; ArrayList<LinkedList<Element>> design rationale; constructor; get/set methods with exceptions; Comparable interface for sorted lists |

---

### 2014 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Polymorphism in ML: lists, @, map; datatype 'a se (Void/Unit/Join) as sequence encoding; encode_list/decode_list; cute function analysis; higher-order type inference |
| 2 | A | FoCS | Queue data structure in ML: efficient implementation, amortised cost; run-length encoding (rl_encode); generalised equality (genEquals) with element mismatch, left/right deletion |
| 3 | B | OOP | Access modifiers in Java: purpose, four modifiers table; Singleton pattern: Preference class with HashMap, lazy instantiation, final/Cloneable considerations; SingletonBase inheritance problem |
| 4 | B | OOP | Observer pattern: StudentInfo with equals/Comparable; UpdatableTreeSet with Observer for automatic re-sorting; subscribe/unsubscribe; overriding add/remove |
| 5 | C | Numerical Methods | Floating-point representation: single+double precision addition error; round-to-odd vs round-to-even bias; base-10 vs base-4 rounding; matrix multiplication conditioning; Gaussian elimination pivoting; backwards stability; condition number vs partial derivatives |
| 6 | C | Numerical Methods | Mars lander simulation: state vector, finite-difference time-domain; linear projection error; bisection method; CORDIC algorithm; cosine approximation accuracy |
| 7 | D | Algorithms | Radix sort: explanation, complexity, why least-significant-digit first; correctness proof by induction; two-sum problem in better than O(n^2) |
| 8 | D | Algorithms | Order statistics: k-th smallest (quickselect); k smallest numbers; BST drawing (4 distinct trees for {1,2,3,4}); height-balanced BST (AVL tree) insertion with invariant preservation proof |
| 9 | D | Algorithms | Amortised analysis: aggregate analysis, potential method; stack with PUSH/POP/MULTIPOP worst-case cost; dynamic array INSERT with doubling strategy, O(n) total cost proof |

---

### 2015 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Functional arrays (tree representation, binary indexing): lookup/update efficiency; arrayoflist conversion; finding subscripts satisfying a predicate |
| 2 | A | FoCS | Lazy lists in ML: type definition, tail, positive integers, map; diagonal of lazy list of lazy lists; Cartesian product f(xi,yj); enumerating all elements of 2D lazy list |
| 3 | B | OOP | FixedCapacityQueue: access modifiers (package-private risk); exceptions vs error return values; circular buffer fix; generics rewrite with ArrayList; why int[] cannot be generic |
| 4 | B | OOP | Image processing: source code vs machine code vs bytecode; static methods; inheritance to add filename; Decorator pattern for logging pixel access |
| 5 | C | Numerical Methods | Newton-Raphson for cube root: convergence analysis, order of convergence; Cholesky decomposition: when applicable, LU elements, advantage over Gaussian elimination, LDU decomposition |
| 6 | C | Numerical Methods | Floating-point normalisation: why and how, maximum shifts in multiplication; capsule trajectory simulation: state vector, finite-difference code, timestep selection, interval arithmetic |
| 7 | D | Algorithms | Red-black trees: validating trees against invariants; deriving r(h), b(h), l(h) for maximum and minimum node counts |
| 8 | D | Algorithms | Greedy algorithms: explanation, applicability; greedy vs DP advantages; stamp denomination problem: DP solution, greedy optimality proof for divisible denominations, counterexample |
| 9 | D | Algorithms | Graph representations: adjacency list vs matrix efficiency tradeoffs; DFS discovery/finishing time claim (prove/disprove); MST update algorithms (increase non-tree edge, decrease tree edge, add new edge) |
| 10 | D | Algorithms | Max-flow min-cut theorem; Ford-Fulkerson: slow convergence example, iteration with residual graph; edge-connectivity via max-flow |

---

### 2016 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Functions as values: map, exists, currying; foldr (zarg); branching trees (vtree): flat function (linearise), count occurrences, type inference |
| 2 | A | FoCS | Sieve of Eratosthenes in ML; eliminating duplicates from string list (better than quadratic); string chunking problem (word = concatenation of chunks) with backtracking |
| 3 | B | OOP | ArrayList<Object> problems; abstract ConstrainedArray base class: IntListArray extending it; defensive copying; protected vs private fields; get() returning Object is bad practice; generics solution |
| 4 | B | OOP | Overloading vs overriding vs shadowing in Java; tracing code output for 7 numbered lines with inheritance and polymorphism; dynamic polymorphism as optional design choice |
| 5 | C | Numerical Methods | Integer division conventions (negative operands); binary long division pseudocode; successive approximation by bisection; computing 2 bits per iteration; IEEE single-precision hex encoding (1.0, 0.125, 4096.0, -0.0); compiler optimisation and differing FP results |
| 6 | C | Numerical Methods | Thermal simulation (coffee+milk in flasks): state vector, finite-difference simulation; timestep selection and accuracy; flow-matrix formulation; backwards stability |
| 7 | D | Algorithms | Dab (set of disjoint segments): class design, records-and-pointers diagram; maximum cardinality dab algorithm in O(n^2), correctness proof, runtime derivation |
| 8 | D | Algorithms | Recurrence solving: f(x) = f(sqrt(x)) + c closed form; memoisation: explanation, Fibonacci example; memoisation effectiveness analysis (90% hit rate); randomised quicksort |
| 9 | D | Algorithms | Fibonacci heaps: validating 6 forests against properties; INSERT/EXTRACT-MIN/DECREASE-KEY: worst-case actual and amortised costs; modified marking rule and maximum degree analysis |

---

### 2017 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Game search (Rubik's cube / peg solitaire): winnable function with exists; DFS limitation (cycles); winpath returning path; bounded_winpath (depth-limited); iterative deepening; BFS alternative |
| 2 | A | FoCS | Infinite lists in ML (no finite possibility): map, iterate (x, f(x), f(f(x)),...); interleave for combining; generating 5^i * 7^j * 9^k; merging ordered infinite lists; merge sort generalisation |
| 3 | B | OOP | Online retailer: immutable Product class; LRU cache with HashMap + doubly-linked list (O(1) getProduct); Store class implementation; composition vs inheritance (Basket) |
| 4 | B | OOP | Checked exceptions: advantages over return values; exceptions in public/protected/private methods; exception hierarchy design (6 approaches compared) |
| 5 | C | Numerical Methods | Raising to power 2.4 via x^2 * fifth_root(x^2): Newton-Raphson for fifth root; worst-case error analysis; input approximation error; logarithm/exponential vs polynomial evaluation tradeoffs |
| 6 | C | Numerical Methods | Seismic probe simulation: state vector, Euler's method FDTD; timestep stability analysis; backwards stencil method; optimising drill depth |
| 7 | D | Algorithms | BST rotation: diagram and purpose; buggy left-rotate pseudocode: identify and fix bugs; red-black tree properties (at least one red node?); BST rotation count |
| 8 | D | Algorithms | Hash tables: hash functions, collisions; open addressing and probing sequences; quadratic probing: advantages/disadvantages (primary/secondary clustering); probing function formula; pseudocode analysis |
| 9 | D | Algorithms | Queue with get_max: linked list queue implementation; get_max O(n); maxrecord optimisation failure (Omega(n^2)); amortised cost and potential method; O(1) amortised get_max using decreasing subsequence stack |

---

### 2018 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Set operations in ML: ordered/unordered representations, set intersection and union, time complexity, currying and tuples, ML type inference |
| 2 | A | FoCS | Game theory (coin game): recursive function writing, functional deque implementation, amortised constant time, recurrence relations |
| 3 | B | OOP | Java equals/hashCode contract: encapsulation (public fields bad practice), method-by-method code explanation, null handling, method overriding vs overloading, hashCode consistency |
| 4 | B | OOP | Design patterns (Strategy pattern): UML class diagrams, refactoring with design patterns, multiple inheritance (type, method, state), Java interfaces vs abstract classes, default methods |
| 5 | C | Numerical Methods | Implementing ln(t) via McLaurin series: special floating-point values (NaN, infinity), range reduction, precision requirements, convergence; Trapezoidal Rule for numerical integration |
| 6 | C | Numerical Methods | Fixed-point vs floating-point arithmetic: bit requirements, rounding/normalisation; Gaussian elimination for tri-diagonal matrices, L/U decomposition, pivoting effects |
| 7 | D | Algorithms | Sorting: two-way vs three-way mergesort, worst-case comparisons, recurrence relations, bucket sort for non-uniform distributions |
| 8 | D | Algorithms | 2-3 trees: construction step-by-step, red-black tree red violations and resolution, left-leaning red-black trees, search/insert performance |
| 9 | D | Algorithms | Hash tables with chaining: average/worst-case complexity, load factor, replacing chains with red-black trees, dynamic arrays with amortised analysis (potential method) |
| 10 | D | Algorithms | Dijkstra's algorithm: correctness proof (early termination), second shortest path algorithm, algorithm tracing on a graph, complexity analysis with Fibonacci heap, top-k shortest paths |

---

### 2019 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Number representations (Peano, Binary, Church numerals): ML coding for conversion and addition, function composition, Church numeral arithmetic |
| 2 | A | FoCS | Nested lists in ML: datatype definitions, flatten, nested_map, pack_as, lazy evaluation with thunks (nested_zlist) |
| 3 | B | OOP | Java linked list (Element class): super(), this keyword, @Override annotation, immutability, implementing FuncList (functional list in Java), generics, covariance of generic types |
| 4 | B | OOP | OOP concepts: definition of an object, four benefits of OOP for large projects, Open-Closed principle, UML diagram design |
| 5 | C | Numerical Analysis | Newton-Raphson method: derivation from Taylor expansion, quadratic convergence proof, known problems, convergence analysis for f(x)=x^2-1, iteration count estimation |
| 6 | C | Numerical Analysis | Linear algebra: matrix factorisation techniques (LU, Cholesky, QR), least squares estimation (bus network travel times), diagonalisability, eigenvalues and eigenvectors |
| 7 | D | Algorithms | Dynamic programming: stamp problem (minimum stamps), optimal substructure formula, data structure for intermediate solutions, greedy algorithm for car refuelling, greedy correctness proof |
| 8 | D | Algorithms | Data structures: BST insertion of sequential keys, 2-3-4 tree construction, B-tree with t=3, hash table with chaining, binary min-heap -- all insert same sequence and draw |
| 9 | D | Algorithms | Random Access Queue: linked list implementation, amortised analysis impossibility proof (potential method), array-based implementation with circular buffer, amortised O(1) proof |
| 10 | D | Algorithms | Network flow: undirected network max-flow, flow conservation, algorithm for finding maximum flow, proof of validity, proof of maximality, max-flow min-cut theorem for undirected networks |

---

### 2020 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | OCaml datatypes and pattern matching: variant types (tree species), describe/identify functions, exhaustive pattern matching, exceptions vs option types, mutable state (spotter function), purely functional alternative |
| 2 | A | FoCS | OCaml game engine (Mastermind): colour type definition, feedback function, currying, generate all combinations, filtering valid lists |
| 3 | B | OOP | Multiple inheritance: definition, benefits, problems (diamond problem), Java interfaces (abstract methods, static final fields), UML design using interfaces instead of MI, default methods impact |
| 4 | B | OOP | Java type system: primitive types vs objects, memory storage, references, auto-boxing/auto-unboxing, generics with primitives (type erasure), immutable vs mutable list subtyping relationships |
| 5 | C | Probability | Binomial and Poisson distributions: European Cup attendance (Binomial to Poisson approximation), probability calculations, unbiased estimator for uniform distribution parameter |
| 6 | C | Probability | Probability distributions: PMFs (Poisson, Bernoulli, Binomial), choosing appropriate distributions for scenarios, hypergeometric distribution, joint distribution tables, independence, covariance |
| 7 | D | Algorithms | Binary trees: pre-order/in-order/post-order representations, string encoding, obfuscated code analysis (tree reconstruction from postorder), pseudocode writing |
| 8 | D | Algorithms | Sorting complexity: bubblesort (best/worst case Theta), heapsort, quicksort, duplicate elimination from linked list, lower bound (Omega notation) for duplicate elimination |
| 9 | D | Algorithms | Graph algorithms: DFS correctness proof (all reachable vertices visited), finding origin vertices in directed graphs, O(V+E) algorithm design and correctness proof |
| 10 | D | Algorithms | BST variants: balanced BST worst-case search, amortised cost definition, alpha-balanced trees, weighted union and path compression (Disjoint Set), tree rotations, splay tree concept |

---

### 2021 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Lazy sequences and trees in OCaml: merging ascending sequences, sequence equality, non-termination, tree fringe computation, equal_fringes |
| 2 | A | FoCS | Matrix representations in OCaml: flat list, list of lists, array of arrays, functional array of functional arrays, create/get functions, complexity analysis |
| 3 | B | OOP | Java without inheritance: static fields/methods implications, access modifiers, emulating static fields with shared environment objects, initialisation, drawbacks/benefits comparison |
| 4 | B | OOP | Decorator pattern: Swapper/Reader example, four OOP principles (encapsulation, abstraction, inheritance, polymorphism) applied to code, open-closed principle, Strategy pattern for flexibility |
| 5 | C | Probability | Binomial distribution and Normal approximation: customer satisfaction poll, expected value, variance, Normal approximation for probability ranges, proportion as random variable; joint density functions, marginal densities, independence |
| 6 | C | Probability | Binomial, geometric distributions: korfball shots (binomial), shots before first miss (geometric), Poisson approximation, urn problem (expectation, variance, covariance of draws without replacement), unbiased estimator |
| 7 | D | Algorithms | Sorting with BST and 2-3-4 trees: BST-sort complexity analysis, enhanced BST-sort, comparison with heapsort/mergesort/quicksort, 2-3-4 tree construction step-by-step, space analysis |
| 8 | D | Algorithms | Data structure design: e-commerce bestseller lists, record design, heaps vs search trees for top-k tracking, complexity analysis for different parameter regimes |
| 9 | D | Algorithms | Graph algorithms: Pareto efficient paths (multi-objective shortest paths), optimal substructure proof, algorithm design and correctness proof |
| 10 | D | Algorithms | Spanning trees: translation strategy for correctness, maximum spanning tree algorithm in O(E + V log V), rigorous correctness proof |

---

### 2022 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Wordle-style game in OCaml: mapi (indexed map), lookfor (association list search), game response logic, imperative game state with closures, exception handling |
| 2 | A | FoCS | Integer sets as interval lists: standard form validation, add_interval, standardize, equality testing, set intersection |
| 3 | B | OOP | Immutable classes: advantages/disadvantages, AssetLocation class design, optional immutability (bad practice), better class structure proposal |
| 4 | B | OOP | Java generics and type system: type checking, type erasure, casting with generics (Set<Integer> to Set<Number> etc.), wildcards, raw types vs parameterised types vs diamond operator |
| 5 | C | Probability | Binomial distribution: multiple-choice exam model, Normal approximation, Bayes' theorem (probability student knows answer given correct), joint distribution computation, independence testing |
| 6 | C | Probability | Exponential distribution: laptop lifetime (memoryless property), geometric distribution from exponential, exponential minimum, unbiased estimators for geometric parameter |
| 7 | D | Algorithms 1 | Binary search trees: BT1 vs BT2 properties (local vs global BST invariant), proof/counterexample, deleteRoot pseudocode with correctness and clarity marks |
| 8 | D | Algorithms 1 | Bottom-up mergesort: number of passes, merge operations per pass, bug finding in pseudocode (3 bugs), unit test design, stability analysis |
| 9 | E | Algorithms 2 | Matching/assignment: class roster allocation (bipartite matching), correctness property and proof, running time analysis, constraint extension |
| 10 | E | Algorithms 2 | BST operations: successor function, partial sum using successor iteration, amortised analysis with potential method, O(m + log n) proof |

---

### 2023 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Sorting and run-length encoding in OCaml: list reversal in O(n), sort with comparator function, RLE encode/decode, frequency sort composition |
| 2 | A | FoCS | Quadtrees in OCaml: compare_range function, point search in quadtree, rectangular region search, spatial data structure |
| 3 | B | OOP | Java variance and design: covariant arrays, runtime exceptions from covariant arrays, invariant generics, cohesion, coupling, Observer pattern, Strategy pattern, UML diagrams, Java code for Observer |
| 4 | B | OOP | Type erasure, immutability, SOLID principles: type erasure examples, immutable class requirements and implementation, Liskov Substitution Principle, Single Responsibility Principle, insurance policy class hierarchy |
| 5 | C | Probability | Combinatorics: UEFA playoff pairings (matching strong/weak teams), expected values, conditional probability, covariance, independence, estimation |
| 6 | C | Probability | Continuous distributions: Uniform distribution, CDF and expectation of min(X,Y), random geometric shapes (triangle area, circle circumference), expectation of functions of random variables |
| 7 | D | Algorithms 1 | Linked lists: DLLx (XOR doubly-linked list), memory-efficient linked list traversal, address arithmetic with XOR, pseudocode for length/insert, circular variant (CDLLx) |
| 8 | D | Algorithms 1 | Huffman coding: impossibility of universal lossless compression proof, Huffman tree construction, compression factor calculation, proof that Huffman cannot compress when frequency ratio < 2 |
| 9 | E | Algorithms 2 | Shortest paths: bidirectional Dijkstra (dijkstra + artskjid), running time analysis, correctness analysis, counterexample showing incorrectness of naive bidirectional approach |
| 10 | E | Algorithms 2 | Amortised analysis: stack with periodic backup to disk, potential function definition, amortised O(1) proof with bounded stack, impossibility proof for unbounded stack |

---

### 2024 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Statistical analysis in OCaml: fold, map, filter implementation, mean/standard deviation calculation, option type for undefined results, per-question statistics |
| 2 | A | FoCS | Primality testing and higher-order functions in OCaml: is_prime, fold_range (integer fold), fold over lists, tail recursion discussion, all_primes using fold_range |
| 3 | B | OOP | Java access modifiers: public/protected/private/default, final and static for public state, language design comparison (all-private variables), Python convention vs Java enforcement |
| 4 | B | OOP | Java class hierarchy design: Student/FirstYear/SecondYear/ThirdYear, abstract class vs interface choice, Comparator implementation, ConcurrentModificationException, iterator usage, design refactoring |
| 5 | C | Probability | Binomial distribution: USB stick defects, Poisson approximation, hypergeometric distribution, geometric distribution (days until acceptable bundle), continuous uniform distribution, P[X <= Y] |
| 6 | C | Probability | Normal distribution: Chebyshev's inequality, Normal CDF calculations, distribution of differences of normals, sample mean/variance estimation, CDF to PDF derivation, expectation computation |
| 7 | D | Algorithms 1 | Dynamic programming: longest descending subsequence, disproving incorrect optimal substructure claims, correct recursive formulation, reduction to known DP problem (LIS), memoised pseudocode |
| 8 | D | Algorithms 1 | Data structures and algorithms: online median (impossibility of O(1) time+space), linked list rearrangement by colour (stable partition), pointer manipulation pseudocode, optimality proof |
| 9 | E | Algorithms 2 | Shortest paths: bottleneck and opportunity edges, relaxed edge costs, Dijkstra-based algorithm for finding all opportunities, O(E + V log V) running time, correctness proof |
| 10 | E | Algorithms 2 | Hash tables: open addressing with rehashing, potential function for amortised O(1), load factor management, DELETED markers, memory constraint with delta overhead |

---

### 2025 Paper 1

| Q | Section | Module | Topic Summary |
|---|---------|--------|---------------|
| 1 | A | FoCS | Mergesort in OCaml: debugging incorrect code (find 5 errors), check_sorted function with complexity, checksort using higher-order functions for verification, exception mechanism |
| 2 | A | FoCS | Expression trees in OCaml: algebraic datatype for expressions, evaluator function, Polish notation representation, reduction (one step and full), type design for mixed token lists |
| 3 | B | OOP | Java Collections: Comparable vs Comparator, PriorityQueue usage, Observer pattern for AutoUpdatableQueue, design pattern application, wildcards (extends/super) |
| 4 | B | OOP | OOP principles: Open-Closed Principle, four OOP principles supporting OCP, wildcards with extends and super (PECS: Producer Extends Consumer Super), compile/no-compile reasoning |
| 5 | C | Probability | Distributions: Binomial PMF, Poisson PMF, Hypergeometric PMF, exponential distribution, Markov's inequality, Chebyshev's inequality, Central Limit Theorem |
| 6 | C | Probability | Geometric distribution: bus waiting times, expectation/variance, memoryless property (conditional probability), distribution of bus arrivals in interval, unbiased estimator construction, Mean-Squared Error |
| 7 | D | Algorithms 1 | Recurrence relations: Master Theorem application (T(n)=5T(n/5)+n^3), solving T(n)=T(n-1)+lg n, proving bounds for T(n)=T(n/a)+lg n, Akra-Bazzi style analysis (T(n)=T(n/5)+T(3n/5)+kn) |
| 8 | D | Algorithms 1 | Hash tables: chaining (construction and diagram), open addressing with quadratic probing (construction and diagram), DELETE/SEARCH pseudocode, probe sequence coverage |
| 9 | E | Algorithms 2 | Graph algorithms: BFS on adjacency matrix (running time), MST via Kruskal's, finding maximum path cost in tree, connected components labelling in O(V+E), Boruvka's algorithm analysis |
| 10 | E | Algorithms 2 | Fibonacci heaps: constructing degenerate heap structure, acyclic doubly linked list modifications, Dijkstra's algorithm with Fibonacci heap, alternative priority queue running times (sorted list, red-black tree, hash table) |

---

## 3. Topic Frequency Analysis

### Module Appearances (across all 16 papers)

| Module | Total Questions | Years Active | Frequency |
|--------|---------------|--------------|-----------|
| Foundations of Computer Science | 32 (2 per year) | 2010-2025 (all 16 years) | 16/16 (100%) |
| Algorithms (combined) | 51 | 2010-2025 (all 16 years) | 16/16 (100%) |
| Object-Oriented Programming (Java) | 28 | 2010-2025 (all 16 years) | 16/16 (100%) |
| Introduction to Probability | 12 (2 per year) | 2020-2025 (6 years) | 6/16 (38%) |
| Numerical Methods / Numerical Analysis | 12 | 2014-2019 (6 years) | 6/16 (38%) |
| Floating-Point Computation | 5 | 2010-2013 (4 years) | 4/16 (25%) |
| Discrete Mathematics I | 8 (2 per year) | 2010-2013 (4 years) | 4/16 (25%) |
| Software Design | 1 | 2010 only | 1/16 (6%) |
| Computer Fundamentals | 1 | 2011 only | 1/16 (6%) |

**Note**: Floating-Point Computation (2010-2013), Numerical Methods (2014-2017), and Numerical Methods/Analysis (2018-2019) form a continuum that was eventually replaced by Introduction to Probability (2020-2025). Collectively, "numerical" topics occupied the Section C slot for 10 of 16 years.

### Detailed Subtopic Frequency Within Modules

#### Foundations of Computer Science -- Subtopic Frequency (16 years)

| Subtopic | Count | Years | Era |
|----------|-------|-------|-----|
| Writing ML/OCaml functions from spec | 16 | All years | Both |
| ML datatypes and pattern matching / algebraic types | 12 | 2010, 2012, 2013, 2014, 2016, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | Both |
| Higher-order functions (map, fold, filter, exists) | 11 | 2010, 2012, 2014, 2016, 2017, 2018, 2020, 2022, 2023, 2024, 2025 | Both |
| List operations and manipulation | 10 | 2010, 2014, 2018, 2019, 2020, 2022, 2023, 2024, 2025(x2 implicit) | Both |
| Lazy lists / infinite lists / sequences | 8 | 2010, 2013, 2015(x2), 2017, 2019, 2021 | Mostly old era, declining |
| Trees (binary, branching, BST, quadtree, expression) in ML/OCaml | 8 | 2011, 2012, 2013, 2016, 2020, 2021, 2023, 2025 | Both |
| Time complexity analysis of ML/OCaml functions | 7 | 2018, 2021, 2023, 2024, 2025, 2015, 2010 | Both |
| Polymorphism and type inference | 7 | 2012, 2014, 2016, 2018, 2019, 2020, 2024 | Both |
| Currying and partial application | 4 | 2010, 2012, 2018, 2020 | Both |
| Exceptions and option types | 6 | 2011, 2016, 2020, 2022, 2024, 2025 | Both |
| Mutable state vs pure functional (refs, side effects) | 3 | 2012, 2020, 2021 | Both |
| Set representations and operations | 4 | 2010, 2018, 2022(x2) | Both |
| Sorting in ML/OCaml | 3 | 2010, 2023, 2025 | Both |
| Game implementation / game search | 4 | 2017, 2018, 2020, 2022 | Both |
| Graph/labyrinth search (DFS/BFS) in ML | 2 | 2011, 2017 | Old era only |
| Functional arrays | 2 | 2015, 2021 | Both |
| Matrix representations | 1 | 2021 | New era |
| Run-length encoding | 2 | 2014, 2023 | Both |
| Permutation generation | 1 | 2013 | Old era only |
| Number representations (Peano, Church, Binary) | 1 | 2019 | New era |
| Code debugging (find errors) | 1 | 2025 | New era |
| Expression evaluation / reduction / Polish notation | 1 | 2025 | New era |
| Queue data structure in ML | 1 | 2014 | Old era |
| String processing / sieve | 1 | 2016 | Old era |
| Spatial data structures (quadtree) | 1 | 2023 | New era |
| Statistical computation | 1 | 2024 | New era |
| Primality testing | 1 | 2024 | New era |
| Tail recursion | 1 | 2024 | New era |

#### Object-Oriented Programming -- Subtopic Frequency (16 years)

| Subtopic | Count | Years | Era |
|----------|-------|-------|-----|
| Encapsulation / access modifiers | 8 | 2010, 2013, 2014, 2015, 2016, 2018, 2021, 2024 | Both |
| Generics (type erasure, wildcards, variance) | 9 | 2012, 2015, 2016, 2019, 2020, 2022, 2023, 2024, 2025 | Both |
| Immutability | 6 | 2011, 2012, 2017, 2019, 2022, 2023 | Both |
| Inheritance and class hierarchy design | 7 | 2015, 2016, 2018, 2019, 2020, 2021, 2024 | Both |
| Design patterns: Observer | 3 | 2014, 2023, 2025 | Both |
| Design patterns: Strategy | 2 | 2018, 2023 | New era |
| Design patterns: Decorator | 2 | 2015, 2021 | Both |
| Design patterns: Singleton | 2 | 2011, 2014 | Old era only |
| Design patterns: Flyweight | 1 | 2011 | Old era only |
| Interfaces vs abstract classes | 4 | 2010, 2015, 2018, 2020 | Both |
| Overloading vs overriding vs shadowing | 2 | 2016, 2018 | Both |
| Exceptions (checked vs unchecked, hierarchy) | 3 | 2015, 2017, 2024 | Both |
| Open-Closed Principle | 3 | 2019, 2021, 2025 | New era only |
| Four OOP principles (encapsulation, abstraction, inheritance, polymorphism) | 3 | 2019, 2021, 2025 | New era only |
| UML diagrams | 5 | 2010, 2018, 2019, 2020, 2023 | Both |
| Comparable / Comparator | 3 | 2013, 2024, 2025 | Both |
| Composition vs inheritance | 1 | 2017 | Old era |
| LRU Cache implementation | 1 | 2017 | Old era |
| Deep vs shallow cloning | 1 | 2010 | Old era only |
| Marker interfaces (Cloneable) | 1 | 2010 | Old era only |
| Type erasure (specific) | 4 | 2012, 2020, 2022, 2023 | Both |
| Bytecode vs source code vs machine code | 1 | 2015 | Old era only |
| Dynamic polymorphism | 1 | 2016 | Old era |
| Liskov Substitution Principle | 1 | 2023 | New era |
| Single Responsibility Principle | 1 | 2023 | New era |
| Cohesion and coupling | 1 | 2023 | New era |
| Multiple inheritance / diamond problem | 2 | 2018, 2020 | New era |
| Java type system (primitive vs object, auto-boxing) | 1 | 2020 | New era |
| Subtyping relationships (mutable/immutable lists) | 1 | 2020 | New era |
| Static fields and methods | 2 | 2021, 2024 | New era |
| Writing Java classes from specification | 10 | 2010, 2011, 2013, 2018, 2019, 2022, 2023, 2024, 2025, 2017 | Both |
| PECS principle (Producer Extends, Consumer Super) | 1 | 2025 | New era |
| @Override annotation | 1 | 2019 | New era |

#### Algorithms -- Subtopic Frequency (16 years)

| Subtopic | Count | Years | Era |
|----------|-------|-------|-----|
| Sorting algorithms (mergesort, quicksort, heapsort, radix, bubblesort, insertion, BST-sort, bucket) | 12 | 2010, 2012, 2014, 2015, 2016, 2018, 2020, 2021, 2022, 2023, 2024, 2025 | Both |
| Binary search trees (properties, operations, variants) | 9 | 2012, 2014, 2016, 2017(x2), 2019, 2020, 2021, 2022 | Both |
| Hash tables (chaining, open addressing, probing, rehashing) | 7 | 2011, 2017(x2), 2018, 2019, 2024, 2025 | Both |
| Amortised analysis / potential method | 10 | 2014, 2016, 2017(x2), 2018, 2019, 2020, 2022, 2023, 2024 | Both |
| Heaps (binary, k-ary, Fibonacci) | 7 | 2011, 2015, 2016, 2019, 2021, 2025(x2) | Both |
| Dynamic programming | 5 | 2013, 2015, 2016, 2019, 2024 | Both |
| Dijkstra's algorithm / shortest paths | 7 | 2018, 2021, 2023, 2024, 2025, 2015 (implicit via MST), 2010 (implicit) | Mostly new era |
| Red-black trees | 4 | 2015, 2017, 2018, 2020(splay) | Both |
| Balanced trees (2-3, 2-3-4, B-tree, AVL) | 5 | 2014, 2018, 2019, 2021, 2022 | Both |
| Graph algorithms (DFS, BFS, connected components) | 5 | 2015, 2020, 2025, 2011, 2016 | Both |
| Correctness proofs for algorithms | 14 | 2010, 2012, 2014, 2015, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2016, 2017 | Both |
| Complexity analysis (big-O, Theta, Omega, recurrences) | 16 | Every year | Both |
| Recurrence relations (solving, Master Theorem) | 6 | 2010, 2016, 2018, 2021, 2025, 2013 | Both |
| Network flow (max-flow, Ford-Fulkerson) | 2 | 2015, 2019 | Both |
| Spanning trees (MST, Kruskal, Prim, Boruvka) | 3 | 2015, 2021, 2025 | Both |
| Greedy algorithms | 2 | 2015, 2019 | Both |
| Order statistics / top-k | 3 | 2011, 2014, 2021 | Both |
| Data structure design for specific applications | 5 | 2016, 2017, 2019, 2021, 2024 | Both |
| Linked lists (implementation, XOR tricks) | 2 | 2023, 2024 | New era |
| Huffman coding / compression | 1 | 2023 | New era |
| Bipartite matching | 1 | 2022 | New era |
| Disjoint sets (union-find) | 1 | 2020 | New era |
| Fibonacci heaps (detailed) | 2 | 2016, 2025 | Both |
| Tree traversals (pre/in/post-order) | 2 | 2012, 2020 | Both |
| Divide and conquer | 2 | 2010, 2016 | Old era |
| String matching (FSA) | 1 | 2013 | Old era only |
| Strassen's matrix multiplication | 1 | 2010 | Old era only |
| AVL trees (explicit) | 1 | 2014 | Old era only |
| Bug finding in pseudocode | 2 | 2017, 2022 | Both |
| Algorithm tracing on examples | 6 | 2010, 2012, 2018, 2019, 2021, 2025 | Both |
| Pseudocode writing | 10 | 2011, 2013, 2016, 2019, 2020, 2022, 2023, 2024, 2025, 2017 | Both |
| Lower bounds / impossibility arguments | 4 | 2020, 2023, 2024, 2013 | Both |
| Counterexample construction | 5 | 2012, 2015, 2022, 2023, 2024 | Both |
| Memoisation | 2 | 2016, 2024 | Both |
| Randomised algorithms (randomised quicksort) | 2 | 2012, 2016 | Old era |

#### Discrete Mathematics I -- Subtopic Frequency (2010-2013 ONLY, 4/16 years)

| Subtopic | Count | Years |
|----------|-------|-------|
| Structured proofs (propositional logic, natural deduction) | 4 | 2010, 2011, 2012, 2013 |
| Predicate logic / quantifier rules | 4 | 2010, 2011, 2012, 2013 |
| Proof by contradiction | 2 | 2011, 2012 |
| Relations and their properties (reflexive, transitive, symmetric) | 2 | 2011, 2012 |
| Formalisation of English to logic | 2 | 2010, 2013 |
| Structural induction (over lists) | 1 | 2013 |
| Truth tables / tautologies | 1 | 2012 |

#### Floating-Point / Numerical Methods / Numerical Analysis -- Subtopic Frequency (2010-2019, 10/16 years)

| Subtopic | Count | Years | Sub-era |
|----------|-------|-------|---------|
| Newton-Raphson iteration | 5 | 2012, 2013, 2015, 2017, 2019 | Both |
| IEEE format (single/double precision, encoding, special values) | 4 | 2010, 2011, 2016, 2018 | Both |
| Error analysis (absolute, relative, rounding, truncation) | 4 | 2010, 2013, 2014, 2017 | Old era |
| Finite-difference / time-domain simulation | 4 | 2014, 2015, 2016, 2017 | Old era (2014-2017) |
| State vector design | 4 | 2014, 2015, 2016, 2017 | Old era (2014-2017) |
| Timestep selection / stability | 3 | 2015, 2016, 2017 | Old era |
| Gaussian elimination / pivoting / L-U decomposition | 4 | 2014, 2015, 2018, 2019 | Both |
| Cholesky / LU / QR decomposition | 3 | 2014, 2015, 2019 | Both |
| Rounding rules / bias (round-to-even, round-to-odd) | 2 | 2011, 2014 | Old era |
| Backwards stability | 2 | 2014, 2016 | Old era |
| Machine epsilon | 1 | 2010 | Old era |
| Floating-point multiplication/division steps | 2 | 2012, 2016 | Old era |
| Bisection method | 2 | 2014, 2016 | Old era |
| Condition number | 1 | 2014 | Old era |
| CORDIC algorithm | 1 | 2014 | Old era |
| Interval arithmetic | 1 | 2015 | Old era |
| Taylor/McLaurin series for function approximation | 2 | 2010, 2018 | Both |
| Trapezoidal rule for numerical integration | 1 | 2018 | New era |
| Fixed-point arithmetic | 1 | 2018 | New era |
| Eigenvalues and eigenvectors | 1 | 2019 | New era |
| Least squares estimation | 1 | 2019 | New era |
| Normalisation of FP numbers | 1 | 2015 | Old era |
| Compiler optimisation affecting FP results | 1 | 2016 | Old era |
| Random walk error estimation | 1 | 2013 | Old era |
| Exponentiation error (power1 vs power2) | 1 | 2013 | Old era |

#### Introduction to Probability -- Subtopic Frequency (2020-2025, 6/16 years)

| Subtopic | Count | Years | Frequency (of 6 prob years) |
|----------|-------|-------|-----------------------------|
| Binomial distribution | 5 | 2020, 2021, 2022, 2024, 2025 | 5/6 |
| Poisson distribution / approximation | 4 | 2020, 2021, 2024, 2025 | 4/6 |
| Geometric distribution | 4 | 2021, 2022, 2024, 2025 | 4/6 |
| Expectation and variance | 6 | 2020, 2021, 2022, 2023, 2024, 2025 | 6/6 |
| Unbiased estimators | 5 | 2020, 2021, 2022, 2024, 2025 | 5/6 |
| Joint distributions (discrete or continuous) | 4 | 2020, 2021, 2022, 2023 | 4/6 |
| Independence | 4 | 2020, 2021, 2022, 2023 | 4/6 |
| Normal distribution / Normal approximation | 3 | 2021, 2022, 2024 | 3/6 |
| Exponential distribution | 3 | 2022, 2024, 2025 | 3/6 |
| Uniform distribution (continuous) | 3 | 2020, 2023, 2024 | 3/6 |
| Hypergeometric distribution | 3 | 2020, 2024, 2025 | 3/6 |
| Covariance | 3 | 2020, 2021, 2023 | 3/6 |
| Approximation methods (Poisson for Binomial, Normal for Binomial) | 3 | 2020, 2021, 2024 | 3/6 |
| Conditional probability / Bayes' theorem | 2 | 2022, 2025 | 2/6 |
| CDF and PDF derivation | 2 | 2023, 2024 | 2/6 |
| Chebyshev's inequality | 2 | 2024, 2025 | 2/6 |
| Probability mass functions (define/state) | 2 | 2020, 2025 | 2/6 |
| Markov's inequality | 1 | 2025 | 1/6 |
| Central Limit Theorem | 1 | 2025 | 1/6 |
| Mean-Squared Error | 1 | 2025 | 1/6 |
| Marginal density functions | 1 | 2021 | 1/6 |
| Bernoulli distribution | 1 | 2020 | 1/6 |

---

## 4. Detailed Subtopic Breakdown by Module

### 4.1 Foundations of Computer Science (FoCS)

This section always requires writing functional code. The language was **Standard ML (SML)** from 2010-2019 and shifted to **OCaml** from 2020 onward. The conceptual topics are largely the same but syntax and specific constructs differ.

#### Core Skills Required Every Year (16/16)
- **Defining recursive functions** on lists and custom types
- **Pattern matching** with match/case expressions
- **Defining algebraic datatypes** (variant types, records)
- **Using higher-order functions** (map, fold, filter, function composition)

#### Data Structures Implemented in FoCS Questions (Chronological)
- **Lists**: selection sort (2010), partitioning (2010), nested lists (2019), interval lists (2022), RLE encoded lists (2014, 2023)
- **Lazy lists / Infinite sequences**: interleave (2010), permutations (2013), diagonal/Cartesian (2015), iterate (2017), thunks (2019), merging sequences (2021)
- **Trees**: BST operations (2012), binary tree generation (2013), branching trees (2016), variant types on trees (2020), quadtrees (2023), expression trees (2025)
- **Functional arrays**: binary-indexed tree (2015), array of arrays (2021)
- **Sets**: ordered/unordered (2018), interval-based (2022)
- **Queues/Deques**: efficient queue (2014), functional deque (2018)
- **Matrices**: flat list, list of lists, functional arrays (2021)
- **Game types**: game search (2017), coin game (2018), Mastermind (2020), Wordle (2022)
- **Graphs/Labyrinths**: maze BFS/reachability (2011)
- **Statistical/numerical**: primality (2024), statistics (2024)

#### Typical Question Patterns for FoCS
1. Define a type, then implement several functions on it with increasing difficulty
2. Given code, determine types or explain behaviour
3. Compare representations (e.g., ordered vs unordered sets) with complexity
4. Implement a small application or game engine
5. Debug provided code and explain corrections (2025)
6. Lazy list manipulation and enumeration (more common pre-2020)

#### Language Features Tested
- `let rec` for recursive definitions
- `match ... with` / `case ... of` pattern matching (exhaustiveness)
- `option` types (`Some`/`None`) vs exceptions for error handling
- Currying and partial application
- Closures and mutable state (`ref` cells)
- Standard library functions (`List.map`, `List.filter`, `List.length`, etc.)
- Polymorphic types (`'a list`, `'a -> 'b`)
- Tail recursion (2024)

#### Key Differences Between Eras
- **2010-2017 (SML)**: Heavy emphasis on lazy lists (6/16 FoCS questions), explicit `ref` testing (2012), labyrinth/graph search (2011, 2017), permutation generation (2013), 3D table generation (2010)
- **2018-2025 (ML then OCaml)**: More emphasis on option types and exceptions, game implementations, debugging, spatial data structures (quadtree), expression evaluation

---

### 4.2 Object-Oriented Programming (OOP)

This section is always Java-based and tests both coding ability and conceptual understanding. Present in all 16 years.

#### Core Java Concepts Tested

**Type System and Generics (appears 9/16 years)**
- Generics: `List<T>`, `Set<Integer>`, bounded wildcards (`? extends`, `? super`)
- Type erasure: what happens at runtime, implications (2012, 2020, 2022, 2023)
- Covariance: arrays are covariant (dangerous), generics are invariant (safe)
- Casting rules between generic types
- PECS principle (Producer Extends, Consumer Super) -- tested 2025
- Raw types vs parameterised types vs diamond operator (2022)

**Encapsulation and Access Modifiers (8/16 years)**
- `public`, `private`, `protected`, default (package-private)
- `final` and `static` modifiers
- Best practices for field visibility
- Defensive copying (2016)

**Inheritance and Polymorphism (7/16 years)**
- Abstract classes vs interfaces (when to use each)
- Method overriding vs overloading
- `extends` and `implements` keywords
- Diamond problem with multiple inheritance
- `default` methods in interfaces (Java 8+)
- Dynamic polymorphism (2016)

**Immutability (6/16 years)**
- Making classes immutable (`final` fields, no setters, defensive copies)
- Advantages: thread safety, simplicity, cache-friendly
- Disadvantages: performance overhead for frequent changes
- Immutable vs mutable collections and subtyping (2020)

**Design Patterns (8/16 years)**
- **Observer pattern**: 2014, 2023, 2025
- **Strategy pattern**: 2018, 2023
- **Decorator pattern**: 2015, 2021
- **Singleton pattern**: 2011, 2014 (old era only -- POTENTIAL BLIND SPOT)
- **Flyweight pattern**: 2011 (old era only)
- UML class diagrams to represent patterns: 2010, 2018, 2019, 2020, 2023

**Design Principles (appears from 2019 onward)**
- **Open-Closed Principle**: 2019, 2021, 2025 (3/16, all new era)
- **Liskov Substitution Principle**: 2023 (1/16)
- **Single Responsibility Principle**: 2023 (1/16)
- **Four pillars of OOP**: Encapsulation, abstraction, inheritance, polymorphism (2019, 2021, 2025)
- **Cohesion and coupling**: 2023

**Other Notable OOP Topics**
- equals/hashCode contract (2018)
- Comparable/Comparator (2013, 2024, 2025)
- Composition vs inheritance (2017)
- LRU Cache implementation (2017)
- Deep vs shallow cloning (2010 -- old era only)
- Marker interfaces / Cloneable (2010 -- old era only)
- Bytecode vs source code vs machine code (2015 -- old era only)
- ConcurrentModificationException / iterators (2024)
- Sparse matrix implementation (2013)

#### Typical Question Patterns for OOP
1. Given Java code, explain what each line does and identify issues
2. Design or refactor a class hierarchy using specified patterns/principles
3. State whether generic type operations compile and explain why/why not
4. Write Java code implementing a given specification
5. Compare language design choices (Java vs Python, etc.)
6. Trace code output through inheritance and polymorphism (2016)

---

### 4.3 Algorithms

The algorithms section is the largest and most varied across all 16 years. Present every year with 2-4 questions per paper.

#### Sorting Algorithms (tested 12/16 years)

| Algorithm | Years Tested | Concepts |
|-----------|-------------|----------|
| Mergesort | 2010, 2018, 2021, 2022, 2025 | Two-way vs three-way, bottom-up, linked-list mergesort, recurrences, stability, bug finding |
| Quicksort | 2012, 2016, 2020, 2021 | Best/worst case, pivot selection, random pivot, partition analysis, all-equal elements |
| Heapsort | 2020, 2021 | Best/worst case complexity |
| Bubblesort | 2020 | Best/worst case Theta complexity |
| Insertion sort | 2010 | As mergesort variant, O(n^2) recurrence |
| Radix sort | 2014 | LSD-first, correctness by induction |
| BST-sort | 2021 | Insert all then extract min |
| 2-3-4-sort | 2021 | Enhanced sorting with balanced trees |
| Bucket/distribution sort | 2018 | For known non-uniform distributions |
| Selection sort in ML | 2010 | Functional implementation |

#### Data Structures

**Hash Tables (7/16 years: 2011, 2017, 2018, 2019, 2024, 2025, plus implicit)**
- Chaining: linked lists in each slot, load factor analysis
- Open addressing: linear/quadratic probing, DELETED markers
- Rehashing: when to trigger, amortised cost
- Replacing chains with trees (2018)
- Dynamic array expansion (2018)
- Probe sequence coverage (2025)
- Random key selection from hash table with chaining (2011)

**Binary Search Trees (9/16 years: 2012, 2014, 2016, 2017x2, 2019, 2020, 2021, 2022)**
- BST property (local vs global invariant -- 2022)
- Insertion, deletion (deleteRoot -- 2022), search
- BST search sequence validation (2012)
- Balanced vs unbalanced performance
- alpha-balanced trees (2020)
- Successor function and in-order traversal (2022)
- BST rotation: diagram, purpose, bugs (2017)
- Splay trees (2020)

**Balanced Trees (5/16 years: 2014, 2018, 2019, 2021, 2022)**
- 2-3 trees: construction, differences from 2-3-4 (2018)
- 2-3-4 trees: step-by-step construction, splitting 4-nodes (2019, 2021)
- Red-black trees: red violations, resolution, left-leaning variant (2015, 2017, 2018)
- B-trees: construction with t=3 (2019)
- AVL trees: insertion, invariant preservation (2014)

**Heaps (7/16 years: 2011, 2015, 2016, 2019, 2021, 2025x2)**
- Binary min-heap: insertion, decreaseKey, changeKey (2011, 2019)
- k-ary min-heap: properties, array representation, heapify (2011)
- Priority queues for Dijkstra (2025)
- Fibonacci heaps: structure, operations, amortised costs, marking rules (2016, 2025)
- Alternative priority queue implementations (sorted list, RB tree, hash table) (2025)
- Heaps vs search trees for top-k tracking (2021)

**Linked Lists (4/16 years: 2017, 2023, 2024, plus implicit)**
- Doubly-linked lists with XOR trick (DLLx) (2023)
- Singly-linked list rearrangement (stable partition) (2024)
- Queue implementation with linked lists (2017)
- Pointer manipulation pseudocode

**Disjoint Sets / Union-Find (1/16 years: 2020)**
- Weighted union and path compression, tree rotations

#### Graph Algorithms

**Shortest Paths / Dijkstra (7/16 years: 2018, 2021, 2023, 2024, 2025, plus 2015, 2010 implicit)**
- Dijkstra correctness proof (early termination) (2018)
- Second shortest path (2018)
- Pareto efficient paths (multi-objective) (2021)
- Bidirectional Dijkstra and counterexample (2023)
- Bottleneck/opportunity edges via Dijkstra (2024)
- Dijkstra with different priority queues (2025)

**DFS/BFS (5/16 years: 2015, 2016, 2020, 2025, plus implicit)**
- DFS correctness (all reachable vertices) (2020)
- DFS discovery/finishing time (2015)
- Origin finding in directed graphs (2020)
- BFS running time on adjacency matrix (2025)
- Connected components labelling (2025)

**Network Flow (2/16 years: 2015, 2019)**
- Max-flow min-cut theorem (2015, 2019)
- Ford-Fulkerson: slow convergence, residual graph (2015)
- Undirected network max-flow (2019)
- Edge-connectivity via max-flow (2015)

**Spanning Trees / MST (3/16 years: 2015, 2021, 2025)**
- MST update algorithms (2015)
- Maximum spanning tree (2021)
- Kruskal's algorithm (2025)
- Boruvka's algorithm (2025)
- Connected components (2025)

#### Algorithm Design Paradigms

**Dynamic Programming (5/16 years: 2013, 2015, 2016, 2019, 2024)**
- Longest palindrome subsequence (LPS) (2013)
- Stamp problem (minimum stamps) (2015, 2019)
- Longest descending subsequence / LIS reduction (2024)
- Optimal substructure (correct and incorrect claims)
- Memoisation (top-down) pseudocode (2016, 2024)

**Greedy Algorithms (2/16 years: 2015, 2019)**
- Greedy vs DP advantages (2015)
- Car refuelling problem (2019)
- Greedy correctness proof (2015, 2019)
- Greedy optimality for divisible denominations (2015)

**Amortised Analysis (10/16 years: 2014, 2016, 2017x2, 2018, 2019, 2020, 2022, 2023, 2024)**
- Potential method: definition, choosing potential function, computing amortised cost
- Aggregate analysis (2014)
- Stack with PUSH/POP/MULTIPOP (2014)
- Dynamic array expansion (2014, 2018)
- Random access queue impossibility (2019)
- alpha-balanced BST (2020)
- BST successor for partialsum (2022)
- Stack with periodic backup (2023)
- Hash table rehashing (2024)
- Queue with get_max (2017)

#### Complexity Analysis (every year)
- Big-O, Theta, Omega definitions and usage
- Deriving complexity from pseudocode
- Recurrence relation solving (Master Theorem: 2025; Akra-Bazzi: 2025; substitution: multiple years)

#### Correctness and Proofs (14/16 years)
- Prove algorithm returns correct result
- Prove/disprove optimality claims
- Counterexample construction (increasingly common from 2022 onward)
- Inductive proofs on data structures
- Lower bound / impossibility arguments
- Loop invariant arguments

---

### 4.4 Introduction to Probability (2020-2025, 6 years)

#### Discrete Distributions
- **Binomial**: B(n,p) -- most common, appears 5/6 years
- **Poisson**: Poi(lambda) -- appears 4/6 years, often as approximation to Binomial
- **Geometric**: Geo(p) -- appears 4/6 years (memoryless property tested 2025)
- **Bernoulli**: Ber(p) -- appears 1/6 explicitly, implicit in Binomial
- **Hypergeometric**: appears 3/6 years (sampling without replacement)

#### Continuous Distributions
- **Normal/Gaussian**: N(mu, sigma^2) -- appears 3/6 years
- **Exponential**: Exp(lambda) -- appears 3/6 years (memoryless property)
- **Uniform**: Uni(a,b) -- appears 3/6 years

#### Key Probability Concepts
- **Expectation and Variance**: Every probability year (6/6)
- **Independence**: 4/6 years -- prove/disprove using P(A and B) = P(A)P(B)
- **Covariance**: 3/6 years -- Cov(X,Y) = E[XY] - E[X]E[Y]
- **Joint distributions**: 4/6 years (discrete tables or continuous density functions)
- **Conditional probability**: 2/6 years (including Bayes' theorem)
- **Unbiased estimators**: 5/6 years -- construct estimator, prove unbiasedness
- **Approximation**: Poisson for Binomial (np small), Normal for Binomial (n large) -- 3/6 years
- **Concentration inequalities**: Markov (2025), Chebyshev (2024, 2025), CLT (2025)
- **CDF and PDF**: Deriving one from the other -- 2/6 years

#### Typical Question Structure for Probability
1. Part (a): Define a random variable and identify its distribution with parameters
2. Intermediate parts: Compute specific probabilities, expectations, variances
3. Later parts: Prove independence or compute covariance
4. Final parts: Construct unbiased estimators or apply approximation theorems

---

### 4.5 Numerical Methods / Numerical Analysis (2014-2019) and Floating-Point Computation (2010-2013)

These modules occupied the Section C/D slot for 10 of 16 years before being replaced by Probability in 2020.

#### Topics Covered in 2018-2019 (Numerical Analysis)
- McLaurin/Taylor series for function approximation (2018)
- Range reduction for convergence (2018)
- Floating-point precision requirements (2018)
- Fixed-point arithmetic (2018)
- Trapezoidal rule for numerical integration (2018)
- Gaussian elimination and L/U decomposition (2018)
- Newton-Raphson method: derivation, convergence proof, iteration estimation (2019)
- Matrix factorisation: LU, Cholesky, QR (2019)
- Least squares estimation (2019)
- Eigenvalues and eigenvectors (2019)

#### Topics Covered in 2014-2017 (Numerical Methods)
- Newton-Raphson: cube root, fifth root, convergence order (2015, 2017)
- Cholesky / LU / LDU decomposition (2014, 2015)
- Gaussian elimination with pivoting (2014, 2015)
- Backwards stability (2014, 2016)
- Condition number and partial derivatives (2014)
- CORDIC algorithm (2014)
- Bisection method / successive approximation (2014, 2016)
- Finite-difference time-domain simulation (2014, 2015, 2016, 2017) -- Mars lander, capsule, coffee flasks, seismic probe
- State vector design for physical simulations (2014, 2015, 2016, 2017)
- Timestep selection and stability analysis (2015, 2016, 2017)
- Interval arithmetic (2015)
- IEEE format encoding and hex representation (2016)
- Binary long division pseudocode (2016)
- Compiler optimisation affecting FP results (2016)

#### Topics Covered in 2010-2013 (Floating-Point Computation)
- IEEE 64-bit double format, bit-level encoding (2010)
- Machine epsilon (2010)
- Error types: absolute, relative, rounding, truncation (2010, 2013)
- Taylor series implementation issues (2010)
- Rounding rules (round-to-nearest-even, four rounding modes) (2011)
- Hidden bit in floating-point representation (2011)
- Floating-point multiplication step-by-step (2012)
- Newton-Raphson for square root (2012)
- Exponentiation error analysis (power1 vs power2) (2013)
- Random walk error estimation (2013)

---

### 4.6 Discrete Mathematics I (2010-2013 ONLY)

This entire module has NO equivalent on Paper 1 from 2014 onward.

#### Topics Covered
- **Structured proofs with natural deduction rules**: All 4 years (2010-2013)
  - Introduction and elimination rules for: implication (=>), negation (not), falsity, universal quantifier (forall), existential quantifier (exists)
- **Propositional logic**: tautologies, truth tables (2012), structured proofs (all years)
- **Predicate logic formalisation**: translating English to formal logic (2010, 2013)
- **Proof by contradiction**: 2011, 2012, including Peirce's law
- **Relations and their properties**: reflexive, symmetric, transitive, dense, total (2011, 2012)
- **Directed graphs as relations**: ordered pairs representation (2011, 2012)
- **Structural induction**: over lists, proving properties of rev and app (2013)
- **Quantifier ordering and scope** (2010, 2013)

---

### 4.7 Software Design (2010 ONLY)

- UML use case diagrams
- UML class diagrams
- UML interaction/sequence diagrams
- Variable roles in implementation
- System design from requirements

---

### 4.8 Computer Fundamentals (2011 ONLY)

- Von Neumann architecture
- DRAM vs SRAM
- Two's complement representation
- Addressing modes
- Pseudo instructions
- The stack in assembly
- Indirect jumps
- Register file design tradeoffs (32x32-bit vs 16x64-bit)

---

## 5. Common Question Patterns and Styles

### Question Type Distribution (across 16 years)

| Type | Description | Frequency |
|------|------------|-----------|
| **Coding** | Write ML/OCaml or Java code implementing a specification | Every paper, multiple questions |
| **Explanation** | Explain a concept, purpose of code, or design decision | Every paper |
| **Proof** | Prove correctness, complexity bound, or mathematical property | Every paper, especially Algorithms |
| **Analysis** | Derive or state time/space complexity | Every paper |
| **Design** | Propose a data structure, class hierarchy, or algorithm | Most papers |
| **Tracing** | Step through an algorithm on given input | ~6/16 papers |
| **Comparison** | Compare approaches (e.g., two representations, two algorithms) | Most papers |
| **Debugging** | Find and fix bugs in provided code | 2017, 2022, 2025 |
| **Counterexample** | Disprove a claim by providing a counterexample | 2012, 2015, 2022, 2023, 2024 |
| **UML Drawing** | Draw UML class/use-case/sequence diagrams | 2010, 2018, 2019, 2020, 2023 |
| **Proof of impossibility** | Show something cannot be done | 2019, 2023, 2024 |
| **Structured natural deduction proof** | Formal logical proof (old era) | 2010, 2011, 2012, 2013 |
| **Physical simulation design** | State vector + FDTD + timestep (old era) | 2014, 2015, 2016, 2017 |

### Mark Distribution Patterns
- Questions typically total 20 marks each
- FoCS questions tend to have many small parts (1-6 marks each, 5-7 parts)
- OOP questions mix small explanation parts (1-3 marks) with larger coding/design parts (5-8 marks)
- Algorithms questions often have fewer but larger parts (5-10 marks each)
- The final part of algorithm questions often asks for a proof (6-10 marks)

### Common Exam Techniques Required
1. **Reading and understanding provided code**: Many questions give code and ask you to explain, extend, or fix it
2. **Writing clean pseudocode**: Algorithms questions require well-structured pseudocode
3. **Constructing mathematical proofs**: Especially for algorithms correctness and complexity
4. **Drawing diagrams**: Tree structures, UML class diagrams, hash table states
5. **Justifying design choices**: Especially in OOP -- explain why one approach is better
6. **Formal logic proofs** (if Discrete Maths returns): Natural deduction with intro/elim rules

---

## 6. Trends Over Time

### Major Curriculum Changes (Chronological)
- **2014**: Discrete Mathematics I removed from Paper 1; Floating-Point Computation replaced by Numerical Methods; OOP promoted to its own section
- **2018**: Paper expanded from 8-9 questions to 10. Algorithms section gets 4 questions (choose 2)
- **2020**: Numerical Methods/Analysis replaced by Introduction to Probability. FoCS language shifted from SML to OCaml
- **2022**: Algorithms split into Algorithms 1 and Algorithms 2 (separate sections D and E, choose 1 from each)

### Topics That Increased Over Time (appear more in recent years)
- **Java generics, type erasure, wildcards**: Increasingly prominent from 2019 onward
- **Amortised analysis / potential method**: Tested 10/16 years, almost every year from 2014 onward
- **Unbiased estimators**: Appear in nearly every probability paper (5/6)
- **Dijkstra's algorithm variants**: Consistently appearing in new forms from 2018 onward
- **Hash tables**: Returned strongly in 2024-2025 after a brief gap
- **Concentration inequalities** (Markov, Chebyshev, CLT): Emerging in 2024-2025
- **Recurrence relations**: Returned explicitly and thoroughly in 2025
- **Open-Closed Principle**: Increasingly tested (2019, 2021, 2025)
- **Counterexample construction**: Increasingly common from 2022 onward
- **SOLID principles**: Emerging from 2023 onward (LSP, SRP)
- **PECS / wildcard reasoning**: Emerging 2025

### Topics That Decreased or Disappeared
- **Discrete Mathematics I**: Completely gone from Paper 1 after 2013
- **Floating-Point Computation (deep)**: Gone after 2013; lighter Numerical Methods 2014-2019; gone entirely after 2019
- **Numerical Methods / Physical simulations**: Completely gone after 2019
- **Lazy lists / infinite sequences**: Very prominent 2010-2017 (8 appearances), much rarer 2018-2025 (2 appearances)
- **Network flow**: Only 2015 and 2019 (2/16)
- **2-3 / 2-3-4 trees**: Not tested since 2021
- **Red-black trees**: Not explicitly tested since 2018
- **Dynamic programming**: Surprisingly infrequent -- only 5/16 years
- **UML diagrams**: Less frequent from 2022 onward
- **Singleton pattern**: Not tested since 2014
- **Newton-Raphson**: Was tested 5 times (2012-2019), completely absent since
- **Graph/labyrinth search in ML**: Only in old era (2011, 2017)

### Stable Topics (appear consistently across both eras)
- Writing ML/OCaml code for FoCS (every year)
- Java class design and generics for OOP (every year, since 2012)
- Sorting algorithm analysis (12/16 years)
- Complexity analysis and proofs (every year)
- BST-related questions (9/16 years)
- Amortised analysis (10/16 years)
- Hash tables (7/16 years, spread across both eras)
- Higher-order functions (11/16 years)
- Encapsulation / access modifiers (8/16 years)

---

## 7. Must-Know Topics

These topics are ranked by frequency across all 16 years (2010-2025).

### ABSOLUTE ESSENTIALS (appear 12-16/16 years)

1. **Writing recursive ML/OCaml functions on lists and custom types** (16/16) -- You WILL write functional code. Practice defining types and implementing functions with pattern matching. Know both SML and OCaml syntax if revising old papers.

2. **Complexity analysis (Big-O, Theta, Omega)** (16/16) -- Deriving complexity from pseudocode or recurrences. Tested every single year without exception.

3. **Sorting algorithm complexity analysis** (12/16) -- Know best/worst/average case for: mergesort, quicksort, heapsort, bubblesort, insertion sort, radix sort. Be ready to analyse variants and prove stability/correctness.

4. **Correctness proofs for algorithms** (14/16) -- Nearly every algorithms section requires at least one proof. Practice inductive proofs and loop invariant arguments.

5. **Algebraic/variant datatypes and pattern matching** (12/16) -- Defining custom types and writing exhaustive pattern matches. Core FoCS skill.

6. **Higher-order functions (map, fold, filter)** (11/16) -- Writing and using these in ML/OCaml. Tested almost every year.

### VERY HIGH PRIORITY (appear 7-10/16 years)

7. **Amortised analysis using the potential method** (10/16) -- Define a potential function, compute amortised costs, prove bounds. The single most reliably tested algorithms concept.

8. **Java generics (type erasure, wildcards, variance)** (9/16) -- Know the casting rules, PECS principle, type erasure behaviour, covariant arrays vs invariant generics. Increasingly prominent.

9. **Binary search trees (properties, operations, variants)** (9/16) -- Insertion, deletion, search, traversal, rotation, validation. Know the BST invariant thoroughly.

10. **Encapsulation / access modifiers in Java** (8/16) -- public/private/protected/default, final, static. Design best practices.

11. **Lazy lists / infinite sequences** (8/16) -- Defining, manipulating, and enumerating. More common in old era but still appears. Essential for pre-2020 papers.

12. **Trees in ML/OCaml** (8/16) -- Binary trees, branching trees, BSTs, expression trees. Defining types and recursive functions on them.

13. **Hash tables** (7/16) -- Chaining, open addressing, load factor, rehashing, probing sequences. Tested across both eras.

14. **Heaps (binary, k-ary, Fibonacci)** (7/16) -- Insertion, deletion, decrease-key, amortised analysis. Know array representation.

15. **Dijkstra's algorithm and shortest path variants** (7/16) -- Know the algorithm, its correctness proof, and be ready for novel extensions. Mostly tested from 2018 onward.

16. **Inheritance and class hierarchy design** (7/16) -- Abstract classes vs interfaces, when to use each, refactoring for flexibility.

### HIGH PRIORITY (appear 4-6/16 years)

17. **Expectation, variance, and standard distributions** (6/6 probability years = 6/16 total) -- Binomial, Poisson, Geometric, Normal, Exponential, Hypergeometric. Every probability paper tests this.

18. **Unbiased estimators** (5/6 probability years) -- Construct an unbiased estimator for a parameter. A signature probability topic.

19. **Immutability in Java** (6/16) -- Making classes immutable, advantages/disadvantages.

20. **Dynamic programming** (5/16) -- Optimal substructure, recurrence formulation, memoisation, bottom-up computation. Less frequent than expected but still important.

21. **Recurrence relations** (6/16) -- Solving using Master Theorem, substitution, Akra-Bazzi. Returned strongly in 2025.

22. **Balanced trees (2-3, 2-3-4, red-black, AVL, B-tree)** (5/16) -- Step-by-step construction, splitting rules, rotation rules.

23. **Design patterns (Observer, Strategy, Decorator)** (8/16) -- Know intent, structure, and UML representation. Observer is the most frequently tested (3 times).

24. **UML diagrams** (5/16) -- Class diagrams especially. Know notation for inheritance, interface implementation, composition, aggregation.

25. **Data structure design for specific applications** (5/16) -- Given a problem, choose/design the right data structure with complexity justification.

26. **Pseudocode writing** (10/16) -- Clean, correct pseudocode for data structure operations and algorithms.

27. **Joint distributions, independence, and covariance** (4/6 probability years) -- Working with joint PMFs/PDFs, proving/disproving independence.

28. **Counterexample construction** (5/16) -- Disprove a claim by providing a specific counterexample. Increasingly important.

### MODERATE PRIORITY (appear 2-3/16 years but could return)

29. **Network flow (max-flow, Ford-Fulkerson)** (2/16) -- Max-flow min-cut theorem, residual graphs
30. **Spanning trees / MST** (3/16) -- Kruskal, Prim, Boruvka
31. **Greedy algorithms** (2/16) -- Greedy choice property, correctness proofs
32. **Linked list pointer manipulation** (2/16) -- XOR tricks, circular lists, stable partition
33. **Huffman coding** (1/16) -- Tree construction, compression analysis
34. **Concentration inequalities** (2/6 probability) -- Markov, Chebyshev, CLT
35. **CDF/PDF derivation** (2/6 probability)
36. **Bipartite matching** (1/16)
37. **Disjoint sets / union-find** (1/16)
38. **Memoisation** (2/16) -- As explicit topic beyond DP

---

## 8. Gap Analysis: Disappeared Topics and Blind Spots

These are topics that were tested in the 2010-2017 era but have NOT appeared (or appeared far less frequently) in the 2018-2025 papers. Students studying only recent papers risk being blindsided if these topics return.

### CRITICAL GAPS (Entire modules removed from Paper 1)

#### 1. Discrete Mathematics I (tested 2010-2013, 8 questions total, NEVER on Paper 1 again)
**Risk level: HIGH if it returns to Paper 1**
- Structured natural deduction proofs (tested every year 2010-2013)
- Introduction/elimination rules for logical connectives and quantifiers
- Proof by contradiction
- Predicate logic formalisation (English to formal logic)
- Properties of relations (reflexive, transitive, symmetric, dense, total)
- Directed graphs as relations
- Structural induction proofs over lists/datatypes
- Truth tables and tautologies
- Quantifier ordering and scope

**NOTE**: Discrete Maths likely moved to a different paper after 2013. However, structural induction appears implicitly in FoCS and Algorithms proofs.

#### 2. Floating-Point Computation (deep treatment, tested 2010-2013)
**Risk level: MEDIUM** -- While lighter numerical topics survived until 2019, these deep FP topics are absent from all recent papers:
- IEEE format encoding at bit level (hex representation)
- Machine epsilon definition and use
- Floating-point multiplication/division step-by-step algorithms
- Four rounding modes (round-to-nearest-even, round-to-odd, etc.)
- Error types: absolute vs relative vs rounding vs truncation
- Random walk error estimation
- Hidden bit in FP representation

#### 3. Physical Simulation / FDTD (tested 4 times: 2014-2017)
**Risk level: LOW** (module gone entirely since 2019)
- State vector design for physical systems (Mars lander, capsule, coffee flasks, seismic probe)
- Finite-difference time-domain simulation
- Timestep selection and stability analysis
- Backwards stability
- Flow-matrix formulation

#### 4. Software Design (tested 2010 only)
**Risk level: VERY LOW** -- UML diagrams are still occasionally tested in OOP section.

#### 5. Computer Fundamentals (tested 2011 only)
**Risk level: VERY LOW** -- Von Neumann architecture, DRAM/SRAM, addressing modes covered in other papers.

### MODERATE GAPS (Subtopics that were common pre-2017 but rare/absent post-2017)

| Gap Topic | Old Era Count | New Era Count | Notes |
|-----------|--------------|---------------|-------|
| Newton-Raphson iteration | 4 (2012-2017) | 1 (2019) | Heavily tested in old era, nearly absent now |
| Finite-difference simulation / state vectors | 4 (2014-2017) | 0 | Physical simulations completely gone |
| Lazy lists (as dominant FoCS topic) | 6 (2010-2017) | 2 (2019, 2021) | Still tested but much less central |
| CORDIC algorithm | 1 (2014) | 0 | Unique to old spec |
| Cholesky / LU decomposition | 2 (2014-2015) | 1 (2019) | Matrix factorisation was common |
| Gaussian elimination / pivoting | 2 (2014-2015) | 1 (2018) | Rare in new spec |
| Backwards stability | 2 (2014, 2016) | 0 | Concept not tested recently |
| Condition number | 1 (2014) | 0 | Numerical stability concept |
| Interval arithmetic | 1 (2015) | 0 | Unique to old spec |
| Bisection method | 2 (2014, 2016) | 0 | Root-finding technique |
| Strassen's matrix multiplication | 1 (2010) | 0 | Divide-and-conquer classic |
| FSA string matching | 1 (2013) | 0 | Automata-based algorithm |
| Singleton design pattern | 2 (2011, 2014) | 0 | Less emphasis on creational patterns |
| Flyweight pattern | 1 (2011) | 0 | Unique to old spec |
| Deep vs shallow cloning | 1 (2010) | 0 | Not tested in new era |
| Marker interfaces (Cloneable) | 1 (2010) | 0 | Java-specific, old era only |
| Bytecode vs source vs machine code | 1 (2015) | 0 | Not tested in new era |
| k-ary heaps | 1 (2011) | 0 | Only binary heaps in new era |
| AVL trees (by name) | 1 (2014) | 0 | alpha-balanced trees tested instead (2020) |
| Red-black trees (detailed) | 2 (2015, 2017) | 1 (2018) | Declining |
| Selection sort in ML | 1 (2010) | 0 | Not tested again |
| Longest palindrome subsequence (LPS) | 1 (2013) | 0 | Specific DP problem |
| Edge-connectivity via max-flow | 1 (2015) | 0 | Network flow application |

### MINOR GAPS (Subtopics present in both eras but with different emphasis)

| Topic | Old Era Treatment | New Era Treatment |
|-------|------------------|-------------------|
| Lazy lists / streams | Very prominent (6/16 FoCS questions) | Present but much less central (2/16) |
| ML references / mutable state | Explicitly tested with aliasing diagrams (2012) | OCaml refs tested via closures (2020, 2021) |
| Permutation generation | Tested explicitly (2013) | Not tested |
| Red-black trees | 2 detailed questions (2015, 2017) | 1 question (2018), then absent |
| Ford-Fulkerson (detailed) | 1 detailed question (2015) | 1 question (2019) |
| Fibonacci heaps | 1 detailed question (2016) | 1 question (2025) |
| Randomised algorithms | 2 questions (2012, 2016) | Not explicitly tested |

### Summary: Highest-Priority Gap Topics for Revision

If exams might draw on older material, or if you want truly comprehensive preparation, prioritise these topics that were tested repeatedly in 2010-2017 but are absent from 2018-2025:

1. **Structured natural deduction proofs** (propositional and predicate logic) -- 8 questions in 4 years, then gone
2. **Newton-Raphson method** (derivation, convergence order, error analysis) -- 5 times, then gone
3. **Finite-difference time-domain simulation** (state vectors, timestep selection, stability) -- 4 times, then gone
4. **IEEE floating-point format details** (encoding, special values, machine epsilon) -- 4 times, then gone
5. **Error analysis** (absolute/relative/rounding/truncation, random walk estimates) -- 4 times, then gone
6. **Matrix decomposition** (Cholesky, LU, Gaussian elimination, pivoting) -- 4 times, then nearly gone
7. **Backwards stability** as a concept -- 2 times, then gone
8. **CORDIC and bisection** root-finding methods -- 3 times combined, then gone
9. **Properties of relations** (reflexive, transitive, etc.) and formalisation to predicate logic -- 4 years, then gone
10. **Structural induction proofs** over recursive datatypes -- tested in DM but implicitly useful in FoCS/Algorithms

---

## 9. Exam Strategy Notes

### Time Allocation
- 3 hours for 5 questions = 36 minutes per question
- Each question is worth 20 marks
- Budget time proportionally to marks within each question

### Section Selection Strategy
- **Section A (FoCS)**: Both questions always require heavy ML/OCaml coding. Pick the one whose data structure you find more natural to work with. In older papers, one question often involves lazy lists.
- **Section B (OOP)**: One question often leans more toward coding, the other toward concepts/explanation. Choose based on your strength. In recent papers, generics/type questions are very common.
- **Section C**: In 2020-2025, this is Probability -- questions vary in difficulty, scan both carefully. In 2018-2019, this is Numerical Methods/Analysis. In 2014-2017, Numerical Methods. In 2010-2013, Discrete Maths I.
- **Sections D/E (Algorithms)**: These are often the highest-variance questions. Proof-heavy questions can be hard to recover marks on if you get stuck. From 2022 onward, you must answer 1 from each of D and E (no longer choose 2 from 4).

### Common Pitfalls
1. **FoCS**: Forgetting base cases in recursive functions; incorrect pattern matching syntax; confusing SML and OCaml syntax when using old papers
2. **OOP**: Confusing generics invariance with array covariance; forgetting that type erasure removes generic info at runtime; incorrectly applying design patterns
3. **Probability**: Misidentifying the correct distribution for a scenario; forgetting conditions for approximations to hold; algebra errors in expectation/variance calculations
4. **Algorithms**: Incomplete proofs (not handling all cases); off-by-one errors in pseudocode; forgetting to argue about complexity constants; not providing counterexamples when asked to disprove
5. **Numerical Methods (old papers)**: Confusing error types; incorrect Newton-Raphson convergence analysis; forgetting stability conditions for timestep
6. **Discrete Maths (old papers)**: Incorrect application of intro/elim rules in structured proofs; confusing quantifier scope

### Marks Optimisation
- Always attempt the "state/define" parts (typically 1-3 marks) even if you cannot do the harder parts
- For proof questions, clearly state what you are proving, the proof technique, and conclude explicitly
- For coding questions, ensure correct syntax and handle edge cases (empty lists, null, etc.)
- Draw diagrams where they help -- examiners value clarity

### Cross-Era Revision Notes
- **If revising 2010-2013 papers**: Be aware that Discrete Maths I and Floating-Point Computation are no longer on Paper 1. However, practising these sections builds transferable proof and analysis skills.
- **If revising 2014-2017 papers**: Numerical Methods questions involve physical simulations not seen since. The FoCS and Algorithms questions are still highly relevant.
- **If revising 2018-2019 papers**: Everything is directly relevant to the current format, except Numerical Methods/Analysis which is now Probability.
- **If revising 2020-2025 papers**: This is the current format. All content is directly examinable.

---

*Document compiled from exhaustive analysis of Cambridge CS Tripos Part IA Paper 1 examinations, 2010-2025 inclusive (16 papers). Cross-referenced between the 2010-2017 old spec and the 2018-2025 spec to produce a single definitive reference.*
