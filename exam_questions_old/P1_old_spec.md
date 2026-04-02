# Cambridge CS Tripos Paper 1 -- Old Specification (2010-2017)

This document is an exhaustive analysis of every question from Paper 1 of the Cambridge Computer Science Tripos Part IA examinations from 2010 to 2017 inclusive (8 papers). It identifies all topics, their frequencies, and critically highlights "gap topics" that appeared in this era but may have disappeared from the 2018-2025 papers.

---

## Table of Contents

1. [Paper Structure Overview](#1-paper-structure-overview)
2. [Year-by-Year Detailed Breakdown](#2-year-by-year-detailed-breakdown)
3. [Topic Frequency Analysis](#3-topic-frequency-analysis)
4. [Detailed Subtopic Breakdown by Module](#4-detailed-subtopic-breakdown-by-module)
5. [Gap Analysis: Topics That Disappeared After 2017](#5-gap-analysis-topics-that-disappeared-after-2017)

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

**KEY STRUCTURAL DIFFERENCES FROM 2018-2025**:
- **Discrete Mathematics I** appeared as a full section (2010-2013) but was REMOVED from Paper 1 entirely from 2014 onward.
- **Floating-Point Computation** appeared as a dedicated topic (2010-2013), then became **Numerical Methods** (2014-2017), then was renamed **Numerical Analysis** (2018-2019) before being replaced by **Introduction to Probability** from 2020 onward.
- **Software Design** appeared in 2010 but never again.
- **Computer Fundamentals** appeared in 2011 but never again on Paper 1.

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

## 3. Topic Frequency Analysis

### Module Appearances (number of questions across all 8 papers)

| Module | Total Questions | Years Active |
|--------|---------------|--------------|
| Foundations of Computer Science | 16 (2 per year) | All 8 years |
| Algorithms | 19 | All 8 years |
| Object-Oriented Programming (Java) | 12 | All 8 years |
| Floating-Point Computation | 5 | 2010, 2011, 2012, 2013 |
| Numerical Methods | 8 | 2014, 2015, 2016, 2017 |
| Discrete Mathematics I | 8 (2 per year) | 2010, 2011, 2012, 2013 |
| Software Design | 1 | 2010 only |
| Computer Fundamentals | 1 | 2011 only |

### Detailed Subtopic Frequency

#### Foundations of Computer Science -- Subtopics

| Subtopic | Count | Years |
|----------|-------|-------|
| Lazy lists / infinite lists | 6 | 2010, 2013, 2015(x2), 2017 |
| ML datatypes and pattern matching | 5 | 2010, 2012, 2013, 2014, 2016 |
| Trees (binary, branching, BST) in ML | 4 | 2011, 2012, 2013, 2016 |
| Higher-order functions (map, fold, exists) | 5 | 2010, 2012, 2014, 2016, 2017 |
| Exceptions in ML | 2 | 2011, 2016 |
| References and side effects in ML | 1 | 2012 |
| Polymorphism and type inference | 3 | 2012, 2014, 2016 |
| Functional arrays | 1 | 2015 |
| Queue data structure in ML | 1 | 2014 |
| Graph/labyrinth search (DFS/BFS) in ML | 2 | 2011, 2017 |
| Sorting in ML (selection sort) | 1 | 2010 |
| String processing / sieve | 1 | 2016 |
| Run-length encoding | 1 | 2014 |
| Permutation generation | 1 | 2013 |
| Game search / state-space search | 1 | 2017 |

#### Algorithms -- Subtopics

| Subtopic | Count | Years |
|----------|-------|-------|
| Sorting (mergesort, quicksort, radix, insertion) | 5 | 2010, 2012, 2014, 2015(implicit), 2016 |
| Binary search trees (BST) | 5 | 2012, 2014, 2016, 2017(x2) |
| Heaps (binary, k-ary, Fibonacci) | 4 | 2011, 2015, 2016, 2017 |
| Hash tables (chaining, open addressing, quadratic probing) | 3 | 2011, 2017(x2) |
| Dynamic programming (LPS, stamps, memoisation) | 3 | 2013, 2015, 2016 |
| Red-black trees | 3 | 2015, 2017 |
| Amortised analysis / potential method | 4 | 2014, 2016, 2017(x2) |
| Greedy algorithms | 1 | 2015 |
| Matrix multiplication (Strassen) | 1 | 2010 |
| Divide and conquer | 2 | 2010, 2016 |
| String matching (FSA) | 1 | 2013 |
| Graph algorithms (MST, DFS, max-flow) | 3 | 2015(x2), 2016(implicit) |
| Max-flow / Ford-Fulkerson / edge-connectivity | 1 | 2015 |
| Order statistics / top-k | 2 | 2011, 2014 |
| AVL trees / height-balanced BST | 1 | 2014 |
| Recurrence relations / solving | 3 | 2010, 2016 |
| Data structure design (dab, queue+max) | 2 | 2016, 2017 |

#### Discrete Mathematics I -- Subtopics (2010-2013 ONLY)

| Subtopic | Count | Years |
|----------|-------|-------|
| Structured proofs (propositional logic) | 4 | 2010, 2011, 2012, 2013 |
| Predicate logic / quantifier rules | 4 | 2010, 2011, 2012, 2013 |
| Proof by contradiction | 2 | 2011, 2012 |
| Relations and their properties (reflexive, transitive) | 2 | 2011, 2012 |
| Formalisation of English to logic | 2 | 2010, 2013 |
| Structural induction (over lists) | 1 | 2013 |
| Truth tables / tautologies | 1 | 2012 |

#### Floating-Point Computation (2010-2013) / Numerical Methods (2014-2017)

| Subtopic | Count | Years |
|----------|-------|-------|
| IEEE format (single/double precision, encoding) | 3 | 2010, 2011, 2016 |
| Error analysis (absolute, relative, rounding, truncation) | 4 | 2010, 2013, 2014, 2017 |
| Newton-Raphson iteration | 4 | 2012, 2013, 2015, 2017 |
| Rounding rules / bias | 2 | 2011, 2014 |
| Machine epsilon | 1 | 2010 |
| Floating-point multiplication/division steps | 2 | 2012, 2016 |
| Finite-difference / time-domain simulation | 4 | 2014, 2015, 2016, 2017 |
| State vector design | 4 | 2014, 2015, 2016, 2017 |
| Timestep selection / stability | 3 | 2015, 2016, 2017 |
| Backwards stability | 2 | 2014, 2016 |
| Cholesky / LU decomposition | 2 | 2014, 2015 |
| Gaussian elimination / pivoting | 2 | 2014, 2015 |
| Condition number | 1 | 2014 |
| CORDIC algorithm | 1 | 2014 |
| Bisection method | 2 | 2014, 2016 |
| Interval arithmetic | 1 | 2015 |
| Taylor series implementation issues | 1 | 2010 |
| Random walk error estimation | 1 | 2013 |
| Exponentiation error (power1 vs power2) | 1 | 2013 |
| Normalisation of FP numbers | 1 | 2015 |
| Compiler optimisation affecting FP results | 1 | 2016 |

#### OOP with Java -- Subtopics

| Subtopic | Count | Years |
|----------|-------|-------|
| Encapsulation / access modifiers | 5 | 2010, 2013, 2014, 2015, 2016 |
| Interfaces vs abstract classes | 2 | 2010, 2015 |
| Deep vs shallow cloning | 1 | 2010 |
| Generics | 3 | 2012, 2015, 2016 |
| Immutability | 3 | 2011, 2012, 2017 |
| Design patterns: Singleton | 2 | 2011, 2014 |
| Design patterns: Observer | 1 | 2014 |
| Design patterns: Decorator | 1 | 2015 |
| Design patterns: Flyweight | 1 | 2011 |
| Overloading vs overriding vs shadowing | 1 | 2016 |
| Dynamic polymorphism | 1 | 2016 |
| Exceptions (checked vs unchecked, hierarchy) | 2 | 2015, 2017 |
| Comparable / Comparator | 1 | 2013 |
| Composition vs inheritance | 1 | 2017 |
| LRU Cache implementation | 1 | 2017 |
| Type erasure | 1 | 2012 |
| Bytecode vs source code vs machine code | 1 | 2015 |
| UML diagrams | 1 | 2010 |

---

## 4. Detailed Subtopic Breakdown by Module

### Foundations of Computer Science

The FoCS questions in 2010-2017 used **Standard ML** (SML) exclusively. Starting around 2020, the language shifted to **OCaml**. The conceptual topics are largely the same, but the specific language constructs differ.

Key FoCS topics unique or more prominent in 2010-2017:
- **Lazy lists** were tested extremely frequently (6 times in 8 years) -- still appears in 2018-2025 but perhaps less centrally
- **References and side effects** in ML (2012) -- mutable state via ref cells
- **Permutation generation** algorithms (2013) -- combinatorial enumeration
- **Labyrinth/maze solving** (2011) -- graph search in functional style
- **3D table generation** with curried functions (2010)
- **Selection sort** implementation in ML (2010)
- **Run-length encoding** (2014)

### Discrete Mathematics I (DISAPPEARED entirely after 2013)

This entire module has NO equivalent in the 2018-2025 Paper 1. Topics covered:
- Structured proofs with natural deduction rules
- Introduction and elimination rules for: implication (=>), negation (not), falsity, universal quantifier (forall), existential quantifier (exists)
- Proof by contradiction
- Propositional logic tautologies and truth tables
- Predicate logic formalisation (translating English to formal logic)
- Relations and their properties (reflexive, symmetric, transitive, etc.)
- Directed graphs as relations
- Structural induction over lists (proving properties of rev, app, etc.)

### Floating-Point Computation / Numerical Methods (DISAPPEARED after 2019)

While Numerical Methods/Analysis appeared in 2018-2019 of the new spec, many specific subtopics from the 2010-2017 era were tested more deeply:
- **CORDIC algorithm** (2014) -- unique to old spec
- **Interval arithmetic** (2015) -- unique to old spec
- **Random walk error estimation** (2013) -- unique to old spec
- **Binary long division** pseudocode (2016) -- unique to old spec
- **Floating-point multiplication step-by-step** (2012) -- unique to old spec
- **Physical simulation design** (Mars lander, capsule, seismic probe, coffee flasks) -- 4 questions with state vectors and timestep analysis
- **Backwards stability** (2014, 2016) -- tested explicitly, may still appear in NA 2018-2019

### Software Design (2010 ONLY)

- UML use case diagrams
- UML class diagrams
- UML interaction/sequence diagrams
- Variable roles in implementation
- System design from requirements

### Computer Fundamentals (2011 ONLY)

- Von Neumann architecture
- DRAM vs SRAM
- Two's complement representation
- Addressing modes
- Pseudo instructions
- The stack in assembly
- Indirect jumps
- Register file design tradeoffs (32x32-bit vs 16x64-bit)

---

## 5. Gap Analysis: Topics That Disappeared After 2017

These are topics that were tested in the 2010-2017 era but have NOT appeared (or appeared far less frequently) in the 2018-2025 papers. These represent potential blind spots for students studying only recent papers.

### CRITICAL GAPS (Entire modules removed)

#### 1. Discrete Mathematics I (tested 2010-2013, never on Paper 1 again)
**Risk level: HIGH** -- This module was tested 8 times (2 questions per year for 4 years). Students studying only 2018-2025 will have ZERO exposure to:
- Structured natural deduction proofs
- Introduction/elimination rules for logical connectives and quantifiers
- Proof by contradiction
- Predicate logic formalisation
- Properties of relations (reflexive, transitive, symmetric)
- Structural induction proofs over lists/datatypes
- Truth tables and tautologies

**NOTE**: Discrete Mathematics may have moved to a different paper. However, if it returns to Paper 1, students would be completely unprepared.

#### 2. Floating-Point Computation (deep treatment, tested 2010-2013)
**Risk level: MEDIUM** -- While Numerical Methods/Analysis existed in 2018-2019, the deep floating-point topics from 2010-2013 are distinct:
- IEEE format encoding (bit-level, hex representation)
- Machine epsilon definition and use
- Floating-point multiplication/division step-by-step algorithms
- Rounding rules (round-to-nearest-even, round-to-odd, etc.)
- Error types: absolute vs relative vs rounding vs truncation
- Random walk error estimation

#### 3. Software Design (tested 2010 only)
**Risk level: LOW** -- Appeared only once, but UML diagrams and system design from requirements are skills not tested anywhere in 2018-2025 Paper 1.

#### 4. Computer Fundamentals (tested 2011 only)
**Risk level: LOW** -- Appeared only once on Paper 1. Topics like von Neumann architecture, DRAM/SRAM, addressing modes are covered in other papers.

### MODERATE GAPS (Subtopics that were common pre-2017 but rare/absent post-2017)

| Gap Topic | Old Frequency | New Frequency (2018-2025) | Notes |
|-----------|--------------|--------------------------|-------|
| Newton-Raphson iteration | 4 times (2012-2017) | 1 time (2019) | Heavily tested in old era, nearly absent now |
| Finite-difference simulation / state vectors | 4 times (2014-2017) | 0 times | Physical simulations completely gone |
| CORDIC algorithm | 1 time (2014) | 0 times | Unique to old spec |
| Cholesky / LU decomposition | 2 times (2014-2015) | 1 time (2019) | Matrix factorisation was common |
| Gaussian elimination / pivoting | 2 times (2014-2015) | 1 time (2018) | Rare in new spec |
| Backwards stability | 2 times (2014, 2016) | 0 times | Concept not tested recently |
| Condition number | 1 time (2014) | 0 times | Numerical stability concept |
| Interval arithmetic | 1 time (2015) | 0 times | Unique to old spec |
| Bisection method | 2 times (2014, 2016) | 0 times | Root-finding technique |
| Strassen's matrix multiplication | 1 time (2010) | 0 times | Divide-and-conquer classic |
| FSA string matching | 1 time (2013) | 0 times | Automata-based algorithm |
| Marker interfaces (Cloneable) | 1 time (2010) | 0 times | Java-specific concept |
| UML diagrams (all types) | 1 time (2010) | 1 time (2018-2019) | Much less emphasis |
| Singleton design pattern | 2 times (2011, 2014) | 0 times | Less emphasis on creational patterns |
| Flyweight pattern | 1 time (2011) | 0 times | Unique to old spec |
| Deep vs shallow cloning | 1 time (2010) | 0 times | Not tested in new era |
| Bytecode vs source vs machine code | 1 time (2015) | 0 times | Not tested in new era |
| Longest palindrome subsequence (LPS) | 1 time (2013) | 0 times | Specific DP problem |
| Edge-connectivity via max-flow | 1 time (2015) | 0 times | Network flow application |
| Selection sort in ML | 1 time (2010) | 0 times | Specific sorting algorithm |

### MINOR GAPS (Subtopics present in both eras but with different emphasis)

| Topic | Old Treatment | New Treatment |
|-------|-------------|---------------|
| Lazy lists / streams | Very prominent (6/16 FoCS questions) | Present but less central |
| ML references / mutable state | Explicitly tested (2012) | OCaml refs tested differently |
| Permutation generation | Tested (2013) | Not tested |
| k-ary heaps | Tested (2011) | Only binary heaps tested |
| Red-black trees | 2 questions | 1-2 questions, plus 2-3 and 2-3-4 trees more prominent |
| AVL trees | 1 explicit question (2014) | Not tested by name |
| Ford-Fulkerson details | 1 detailed question (2015) | 1 question (2019) |
| Fibonacci heaps | 1 detailed question (2016) | 1 question (2025) |

### Summary of Highest-Priority Gap Topics for Revision

If exams might draw on older material, prioritise these topics that were tested repeatedly in 2010-2017 but are absent from 2018-2025:

1. **Structured natural deduction proofs** (propositional and predicate logic)
2. **Newton-Raphson method** (derivation, convergence order, error analysis)
3. **Finite-difference time-domain simulation** (state vectors, timestep selection, stability)
4. **IEEE floating-point format details** (encoding, special values, machine epsilon)
5. **Error analysis** (absolute/relative/rounding/truncation, random walk estimates)
6. **Matrix decomposition** (Cholesky, LU, Gaussian elimination, pivoting)
7. **Backwards stability** as a concept
8. **CORDIC and bisection** root-finding methods
9. **Properties of relations** (reflexive, transitive, etc.) and formalisation to predicate logic
10. **Structural induction proofs** over recursive datatypes

---

*Document generated from analysis of 2010_Paper1.pdf through 2017_Paper1.pdf, cross-referenced against the 2018-2025 P1_spec.md.*
