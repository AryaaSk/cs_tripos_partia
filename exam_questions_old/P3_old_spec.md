# Cambridge Computer Science Tripos -- Paper 3 Specification (2010--2017)

This document is an exhaustive analysis of every question on Paper 3 from 2010 to 2017. It is designed for gap analysis against the 2018--2025 papers.

**IMPORTANT CONTEXT**: The Tripos underwent a major restructure between 2016 and 2017. Papers from 2010--2016 are **Part IB** exams, while 2017 onward moved to **Part IA** (later CST0). The modules on Paper 3 changed completely in 2017.

---

## TABLE OF CONTENTS

1. [Paper Structure and Format](#1-paper-structure-and-format)
2. [Summary of All Topics Across All Years](#2-summary-of-all-topics-across-all-years)
3. [Frequency Analysis](#3-frequency-analysis)
4. [Year-by-Year Breakdown](#4-year-by-year-breakdown)
5. [Gap Analysis: Topics in 2010--2017 That Disappeared from 2018--2025](#5-gap-analysis)

---

## 1. Paper Structure and Format

### 2010--2016 (Part IB)
- **Duration**: 3 hours (1.30--4.30)
- **Questions on paper**: 9 (numbered 1--9)
- **Questions to answer**: 5
- **No section structure** -- students could choose any 5 of 9
- **Modules covered**: Algorithms II, Compiler Construction, Concepts in Programming Languages, Programming in C and C++, Prolog, Further Java, Software Engineering

### 2017 (Transition year -- Part IA)
- **Duration**: 3 hours (1.30--4.30)
- **Questions on paper**: 9 (numbered 1--9)
- **Questions to answer**: 5 (one from each of Sections A, B, C, plus two from Section D)
- **New section structure introduced**:
  - Section A (Q1--2): Databases
  - Section B (Q3--4): Graphics
  - Section C (Q5--6): Interaction Design
  - Section D (Q7--9): Machine Learning and Real-world Data

---

## 2. Summary of All Topics Across All Years

### A. Algorithms II (2010--2014 only -- 7 years of questions, then REMOVED)
- Dijkstra's shortest-path algorithm (priority queue variants, complexity analysis)
- Disjoint-set data structure (union-find, weighted union, path compression)
- Minimum spanning trees (Kruskal's algorithm, safe edges, cut property)
- Fibonacci heaps (insert, extract-min, decrease-key, cascading cuts, amortised analysis)
- Van Emde Boas (vEB) trees and proto-vEB trees (structure, insert, delete)
- Convex hull algorithms (Jarvis's march, cross-product trick)
- Maximum flow (enumerating all paths from source to sink)
- Multithreaded algorithms (work, span, parallelism, greedy scheduler, computation DAGs)
- Determinacy races (definition, detection in pseudocode)
- Concurrent keywords: spawn, sync, parallel for

### B. Compiler Construction (2010--2016 -- 7 years, then REMOVED)
- Lexical analysis (regular languages, lexical analyser design)
- Parsing (recursive-descent, SLR(k), LR(0) items, shift-reduce, left-recursion elimination)
- Grammars (context-free, regular, ambiguous, non-terminal symbols, productions)
- Code generation for stack machines (arithmetic expressions, instruction sets)
- Run-time call stack (stack pointer, frame pointer, activation records)
- Static links and lambda lifting (nested functions, first-order vs higher-order)
- Closures (compiling higher-order functions, heap-allocated closures)
- Tail recursion elimination (source-to-source transformation, mutual tail recursion)
- Inline expansion of functions (costs and benefits)
- Object-oriented compilation (inheritance, virtual method tables, multiple inheritance)
- Type checking and type errors in compilation
- Short-circuit evaluation of Boolean operators
- Storage allocation (global, local, free variables; heap vs stack allocation)
- Garbage collection considerations
- Exception handling implementation (stack-oriented machines)
- Compiler optimisation (simplification rules, semantic preservation)

### C. Concepts in Programming Languages (2010--2016 -- 7 years, then REMOVED)
- Historical language comparisons (FORTRAN vs Pascal, SIMULA vs Smalltalk, Algol vs Pascal, LISP vs Smalltalk)
- Type checking vs type inference
- Static vs dynamic typing; type safety
- SML Modules (signatures, structures, functors, opaque types)
- Scala features (case classes, implicit parameters, parameter passing by name)
- Parameter-passing mechanisms (by value, by reference, by result, by name)
- Scoping (static vs dynamic; detecting scoping in LISP)
- Execution models of languages (Fortran, Lisp, Algol-60, Pascal, C, ML, Java)
- Covariance and non-variant arrays (Java arrays)
- ML type inference (inferring types of higher-order expressions)
- ML references, exceptions, and type safety (polymorphic exceptions, ref [])
- Monads (IO monad, operations and types, using monads for side effects)
- Java generics and wildcards (bounded wildcards, type erasure)
- The private keyword in OO languages
- Parallel programming in Java vs functional languages

### D. Programming in C and C++ (2010--2016 -- 7 years, then REMOVED)
- XOR linked lists (implementation, traversal, comparison)
- Memory layout (code segment, data segment, stack, heap)
- Stack unwinding in C++
- Template metaprogramming (inlining recursive functions)
- Empty class size in C++
- Declaration vs definition
- Pointer arithmetic (pointers vs arrays, void* polymorphism)
- Virtual functions and virtual method tables
- Copy constructors and assignment operators
- C++ references vs pointers
- Linking C and C++ object files (extern "C")
- Undefined and unspecified behaviour in C
- Struct vs union in C
- C preprocessor
- Destructors and RAII (resource management, file handle leaks)
- Struct alignment and sizeof
- Binary file I/O (fread/fwrite, portability across architectures)
- C++ templates (type-safe generics vs void*)
- Bit manipulation (reversing bits in a char)
- Debugging (lldb, breakpoints, watchpoints, symbol tables)
- Inline keyword
- Address-space layout (x86 C program)

### E. Prolog (2010--2016 -- 7 years, then REMOVED)
- Unification and variable binding
- Cut (!) -- red cuts, green cuts, rewriting without cut
- Negation as failure (not / \+)
- Difference lists (efficiency, empty difference list representation)
- Last Call Optimisation (LCO)
- Quicksort in Prolog
- Flatten predicate
- Tree traversals (pre-order, breadth-first)
- Binary tree representation and manipulation
- Regular expression matching in Prolog
- Propositional logic in Prolog (CNF conversion, De Morgan's laws)
- State machines encoded as Prolog facts/rules
- Backtracking behaviour and execution tracing

### F. Further Java (2010--2016 -- 7 years, then REMOVED)
- Concurrency: dining philosophers problem (locks, deadlock, deadlock avoidance)
- Thread safety (fine-grained vs coarse-grained locking)
- Iterators and generics
- Parallel computation (creating threads, Joinable class, parallel max)
- Sockets and networking (ServerSocket, Socket, TCP client-server)
- Java serialisation (ObjectOutputStream, serialised vs text protocol)
- Java class loaders (custom ClassLoader, NetworkClassLoader, security)
- Futures (implementing Future with wait/notifyAll)
- wait() and notifyAll() vs notify()
- Stack implementation (thread-safe and non-thread-safe)

### G. Software Engineering (2010--2016 -- 7 years, then REMOVED)
- London Ambulance Service disaster (requirements, human factors, testing, project management)
- Waterfall model (advantages, disadvantages, Brooks "plan to throw one away")
- Safety-critical systems (failure modes and effects analysis, fault tree analysis)
- Cognitive factors in operator errors
- Project management (PERT charts, GANTT charts, sprints, scrumming)
- Real-world case studies (smart meters, self-driving cars, Universal Credit)
- Source code management tools
- Automated regression testing
- Crisis project management (worm outbreak scenario)

### H. Databases (2017 only in this range)
- Entity-Relationship (ER) diagrams and relational schema design
- Relationship cardinality (one-to-many, many-to-many, one-to-one)
- SQL joins and derived relationships
- Relational vs JSON representation (comparing data models)
- NULL handling

### I. Graphics (2017 only in this range)
- Display technologies (LCD, electrophoretic/e-paper)
- Gourand vs Phong shading
- Vertex and fragment shaders in OpenGL
- Rendering pipeline

### J. Interaction Design (2017 only in this range)
- Principles of good design (balance automated and human control)
- Winograd's interaction spaces
- Task models and task analysis
- Heuristic evaluation (Nielsen's heuristics applied to real interfaces)
- Gestalt principles applied to UI design
- Requirements gathering problems and solutions

### K. Machine Learning and Real-world Data (2017 only in this range)
- Sentiment classification (Fleiss' Kappa, sentiment lexicon, Naive Bayes)
- Social network analysis (degree, clustering coefficient, betweenness centrality)
- Hidden Markov Models (transition/emission probabilities, name recognition)
- Evaluation metrics (precision, recall)

---

## 3. Frequency Analysis

### 3.1 Module-level frequency (2010--2017)

| Module | Years Appeared | Count |
|--------|---------------|-------|
| Algorithms II | 2010, 2011, 2012, 2013, 2014 | 5/8 (absent 2015--2017) |
| Compiler Construction | 2010, 2011, 2012, 2013, 2014, 2015, 2016 | 7/8 (absent 2017) |
| Concepts in Programming Languages | 2010, 2011, 2012, 2013, 2014, 2015, 2016 | 7/8 (absent 2017) |
| Programming in C and C++ | 2010, 2011, 2012, 2013, 2014, 2015, 2016 | 7/8 (absent 2017) |
| Prolog | 2010, 2011, 2012, 2013, 2014, 2015, 2016 | 7/8 (absent 2017) |
| Further Java | 2010, 2011, 2012, 2013, 2014, 2015, 2016 | 7/8 (absent 2017) |
| Software Engineering | 2010, 2011, 2012, 2013, 2014, 2015, 2016 | 7/8 (absent 2017) |
| Databases | 2017 | 1/8 |
| Graphics | 2017 | 1/8 |
| Interaction Design | 2017 | 1/8 |
| ML and Real-world Data | 2017 | 1/8 |

### 3.2 Subtopic frequency -- Algorithms II

| Subtopic | Years | Count |
|----------|-------|-------|
| Dijkstra's shortest-path / priority queues | 2010 | 1 |
| Disjoint-set / union-find | 2010 | 1 |
| Kruskal's MST algorithm | 2010, 2013 | 2 |
| Minimum spanning trees (theory, proofs) | 2013 | 1 |
| Fibonacci heaps (operations, cascading cuts) | 2010, 2013 | 2 |
| Van Emde Boas trees | 2012, 2014 | 2 |
| Convex hull (Jarvis's march) | 2011 | 1 |
| Maximum flow / all paths enumeration | 2011 | 1 |
| Multithreaded algorithms (work, span, parallelism) | 2012, 2014 | 2 |
| Determinacy races | 2012 | 1 |
| Greedy scheduler optimality | 2014 | 1 |
| Computation DAGs | 2014 | 1 |

### 3.3 Subtopic frequency -- Compiler Construction

| Subtopic | Years | Count |
|----------|-------|-------|
| Lexical analysis / regular languages | 2010, 2012 | 2 |
| Parsing (recursive descent, LR, SLR) | 2010, 2013, 2015 | 3 |
| Grammar definitions and types | 2012, 2013 | 2 |
| Code generation (stack machine) | 2011, 2016 | 2 |
| Run-time call stack / activation records | 2014 | 1 |
| Static links / lambda lifting | 2011, 2014, 2015 | 3 |
| Closures / higher-order functions | 2013, 2015 | 2 |
| Tail recursion elimination | 2013, 2014, 2016 | 3 |
| Inline expansion | 2013 | 1 |
| OO compilation (inheritance, vtables) | 2010, 2013 | 2 |
| Multiple inheritance / downcasting | 2010 | 1 |
| Type checking / type errors | 2012 | 1 |
| Short-circuit evaluation | 2012 | 1 |
| Storage allocation (variables) | 2012 | 1 |
| Garbage collection | 2012 | 1 |
| Exception handling implementation | 2011 | 1 |
| Compiler optimisation / simplification | 2016 | 1 |
| Front-end tasks / difficulties | 2016 | 1 |
| Virtual machine design | 2016 | 1 |

### 3.4 Subtopic frequency -- Concepts in Programming Languages

| Subtopic | Years | Count |
|----------|-------|-------|
| Historical language comparisons | 2010, 2011, 2013, 2015 | 4 |
| Type checking vs inference | 2010, 2015 | 2 |
| Static vs dynamic typing / type safety | 2012, 2015 | 2 |
| SML Modules (signatures, structures, functors) | 2010, 2011, 2013, 2014 | 4 |
| Scala features | 2010, 2011, 2013 | 3 |
| Parameter-passing mechanisms | 2011, 2013 | 2 |
| Scoping (static/dynamic) | 2012, 2014 | 2 |
| Execution models of languages | 2012 | 1 |
| Covariant arrays / Java arrays | 2012, 2016 | 2 |
| ML type inference | 2011, 2013 | 2 |
| ML exceptions and type safety | 2012, 2014 | 2 |
| Monads (IO monad) | 2016 | 1 |
| Java generics and wildcards | 2016 | 1 |
| Parallel programming / functional vs imperative | 2014 | 1 |
| Private keyword in OO | 2012 | 1 |

### 3.5 Subtopic frequency -- Programming in C and C++

| Subtopic | Years | Count |
|----------|-------|-------|
| Memory layout / address space | 2011, 2016 | 2 |
| Pointer arithmetic / pointers vs arrays | 2012, 2014 | 2 |
| Virtual functions / vtables | 2012, 2016 | 2 |
| Templates (C++) | 2011, 2015, 2016 | 3 |
| Copy constructors / assignment operators | 2012 | 1 |
| Pointers vs references (C++) | 2015 | 1 |
| Linking C and C++ | 2015 | 1 |
| Undefined / unspecified behaviour | 2015, 2016 | 2 |
| Struct vs union | 2016 | 1 |
| Destructors / RAII | 2013, 2014 | 2 |
| Struct alignment / sizeof | 2013 | 1 |
| Binary file I/O / portability | 2013 | 1 |
| Bit manipulation | 2014 | 1 |
| XOR linked list | 2010 | 1 |
| Stack unwinding | 2011 | 1 |
| Preprocessor | 2016 | 1 |
| Debugging (lldb) | 2015 | 1 |
| Inline keyword | 2015 | 1 |
| Local/global variables, static members | 2012 | 1 |
| void* polymorphism vs templates | 2012, 2016 | 2 |
| Swap (pass-by-value vs pass-by-pointer/reference) | 2016 | 1 |

### 3.6 Subtopic frequency -- Prolog

| Subtopic | Years | Count |
|----------|-------|-------|
| Unification / variable binding / query tracing | 2010, 2011, 2012, 2016 | 4 |
| Cut (!) | 2010, 2012, 2016 | 3 |
| Negation as failure (not / \+) | 2016 | 1 |
| Difference lists | 2012, 2014 | 2 |
| Last Call Optimisation | 2014, 2016 | 2 |
| Quicksort in Prolog | 2010 | 1 |
| Flatten | 2010 | 1 |
| Tree traversal (pre-order, BFS) | 2011, 2014 | 2 |
| Binary tree manipulation | 2011, 2012, 2014 | 3 |
| Regular expression matching | 2015 | 1 |
| CNF conversion / propositional logic | 2013 | 1 |
| State machines as facts/rules | 2015 | 1 |
| Rewriting predicates without cut/not | 2016 | 1 |

### 3.7 Subtopic frequency -- Further Java

| Subtopic | Years | Count |
|----------|-------|-------|
| Concurrency / dining philosophers / deadlock | 2010 | 1 |
| Thread safety / locking (fine vs coarse grained) | 2012 | 1 |
| Iterators and generics | 2011 | 1 |
| Parallel computation / threads / Joinable | 2011 | 1 |
| Sockets / TCP networking | 2013, 2014, 2015 | 3 |
| Serialisation (ObjectOutputStream) | 2014, 2015 | 2 |
| Class loaders (custom ClassLoader) | 2013 | 1 |
| Futures (implementing with wait/notifyAll) | 2016 | 1 |
| wait() / notifyAll() / notify() | 2016 | 1 |
| Non-thread-safe implementation + trace | 2012 | 1 |

### 3.8 Subtopic frequency -- Software Engineering

| Subtopic | Years | Count |
|----------|-------|-------|
| London Ambulance Service disaster | 2010, 2014 | 2 |
| Waterfall model / Brooks | 2011 | 1 |
| Safety-critical systems (FMEA, fault trees) | 2012 | 1 |
| Cognitive factors / operator errors | 2012 | 1 |
| Project management (PERT, GANTT, sprints, scrum) | 2016 | 1 |
| Case study: smart meters | 2010 | 1 |
| Case study: self-driving cars | 2013 | 1 |
| Case study: Universal Credit | 2015 | 1 |
| Case study: worm/security crisis | 2011 | 1 |
| Source code management | 2016 | 1 |
| Automated regression testing | 2016 | 1 |
| Development processes / agile | 2011, 2016 | 2 |
| Requirements engineering | 2010, 2015 | 2 |
| Public sector system failures | 2015 | 1 |

---

## 4. Year-by-Year Breakdown

### 2010 Paper 3 (Part IB)

| Q | Module | Topic | Subtopics |
|---|--------|-------|-----------|
| 1 | Algorithms II | Dijkstra's shortest-path | Priority queue operations; negative weights; complexity with different data structures (unsorted array, linked list, binary heap, binomial heap, Fibonacci heap) |
| 2 | Algorithms II | Disjoint-set / Kruskal's MST | Disjoint-set operations; linked-list implementation without optimisations; Kruskal's algorithm; complexity analysis |
| 3 | Compiler Construction | Lexical and syntax analysis | Regular vs context-free languages; recursive-descent vs SLR(k) parsers; C++ ">>" ambiguity; lexer-parser interaction for user-defined types |
| 4 | Compiler Construction | OO compilation | Inheritance of class variables; multiple inheritance (casting, identifier clashes); erroneous downcasts; assembly code for runtime type checking and exception handling |
| 5 | Concepts in Programming Languages | Language comparison and features | FORTRAN vs Pascal; SIMULA vs Smalltalk; type checking vs type inference; SML Modules signatures/structures; Scala case classes |
| 6 | Programming in C and C++ | XOR linked list | XOR doubly-linked list implementation (create, insert, delete, traverse); comparison with standard doubly-linked list |
| 7 | Prolog | Query tracing and predicates | Query evaluation with cut; partition predicate (p/4); red/green cuts; quicksort in Prolog; flatten predicate |
| 8 | Software Engineering | Case studies | London Ambulance Service disaster (requirements, human factors, testing, project management); smart meter deployment project management |
| 9 | Further Java | Dining philosophers | Fork class as lock; Fellow class (Thread); deadlock detection and avoidance via fork ordering |

### 2011 Paper 3 (Part IB)

| Q | Module | Topic | Subtopics |
|---|--------|-------|-----------|
| 1 | Algorithms II | Maximum flow / all paths | Debugging recursive allPaths algorithm; correctness proof |
| 2 | Algorithms II | Convex hull | Jarvis's march algorithm; cross-product trick; single-pass variant |
| 3 | Programming in C and C++ | Memory and C++ features | Declaration vs definition; memory layout (heap, data, code, stack); stack unwinding; template metaprogramming; empty class size |
| 4 | Compiler Construction | Static linking and exceptions | Static link method; first-class functions vs static linking; exception implementation on stack machine; debugging top-level exceptions |
| 5 | Compiler Construction | Code generation | Stack machine code generation for arithmetic expressions; negation, addition; extending to multiplication |
| 6 | Concepts in Programming Languages | Language comparisons and SML | Algol/SIMULA, LISP/Smalltalk comparisons; SML type inference (fn f => fn x => f(f(x))); SML Modules (functors); Scala parameter passing (call-by-name) |
| 7 | Further Java | Iterators, threads, parallelism | maxf with Iterator; Joinable abstract class (run/join); parallel parmaxf with n threads |
| 8 | Prolog | Queries, trees, difference lists | Variable binding queries; cut with clauses; binary tree pre-order traversal; difference lists for pre-order |
| 9 | Software Engineering | Development models | Waterfall model; Brooks "plan to throw one away"; agile alternative; crisis management (worm outbreak) |

### 2012 Paper 3 (Part IB)

| Q | Module | Topic | Subtopics |
|---|--------|-------|-----------|
| 1 | Algorithms II | Van Emde Boas trees | Proto-vEB vs vEB node structure; drawing vEB tree; insertInProtoVEB and insertInVEB pseudocode; recurrence complexity |
| 2 | Algorithms II | Multithreaded algorithms | spawn/sync/parallel-for keywords; determinacy races (definition, examples); race detection in Fibonacci and matrixMultiply; races and correctness |
| 3 | Programming in C and C++ | C/C++ fundamentals | Local/global variables, static members; pointer arithmetic; virtual functions; void* polymorphism vs C++ templates; copy constructors and assignment operators |
| 4 | Compiler Construction | Grammars and type checking | Grammar definitions (non-terminal, ambiguous, production, CFG, regular); type errors; modified grammar for type safety; short-circuit evaluation |
| 5 | Compiler Construction | Storage allocation | Variable types (global, local, free); OO fields; storage allocation by compiler/linker; addressing modes; dynamic allocation (new); garbage collection in typed vs untyped languages; stack vs heap allocation |
| 6 | Concepts in Programming Languages | Execution models and type safety | Execution models of 7 languages; static scoping, static type checking, type safety; function parameters (Algol vs ML); covariant arrays; ML exceptions/references and type safety; private keyword |
| 7 | Further Java | Thread-safe stack | Non-thread-safe Stack implementation; thread-unsafe execution trace; fine vs coarse-grained locking; performance comparison |
| 8 | Prolog | Unification and tree manipulation | Unification queries (=, is, =); cut with clauses; tree predicate p/3 (finding parents); difference lists for p/3 |
| 9 | Software Engineering | Safety-critical systems | FMEA and fault tree analysis; cognitive factors in operator errors; fault tree effectiveness |

### 2013 Paper 3 (Part IB)

| Q | Module | Topic | Subtopics |
|---|--------|-------|-----------|
| 1 | Algorithms II | Minimum spanning trees | MST definitions ("respects", "safe edge"); proofs/counterexamples for MST properties with positive/negative weights; cut property proof |
| 2 | Algorithms II | Fibonacci heaps | Insert, extract-min, decrease-key operations on Fibonacci heap; cascading cuts; why cascading cuts are necessary for performance; degree bound proof |
| 3 | Programming in C and C++ | Struct alignment and C++ classes | Struct alignment/sizeof across architectures; binary file portability (fread/fwrite); C++ class T with const field, constructors, destructor; heap/stack/static allocation; virtual destructors |
| 4 | Compiler Construction | Optimisations and closures | Inline expansion (costs/benefits); tail recursion elimination; compiling ML closures (function returning function, evaluation of (f1 a) + (f2 a)) |
| 5 | Compiler Construction | Parsing and OO compilation | Left-recursion elimination; recursive descent parser; object memory representation with simple inheritance; virtual method implementation |
| 6 | Concepts in Programming Languages | Language comparisons and SML | Algol/Pascal, SIMULA/Smalltalk comparisons; parameter-passing mechanisms (value, reference, result, name); SML type inference (fn f => fn g => fn x => f(g(f x))); opaque type specification; Scala innovations |
| 7 | Further Java | Class loaders and networking | Java class loader purpose; TCP server sending class file; custom findClass via network; security vulnerability |
| 8 | Prolog | Propositional logic / CNF | Representing propositional logic in Prolog; CNF conversion (De Morgan's, double negation, distribution); implementation with appropriate backtracking |
| 9 | Software Engineering | Self-driving cars | Safety case for autonomous vehicles; government/vendor requirements |

### 2014 Paper 3 (Part IB)

| Q | Module | Topic | Subtopics |
|---|--------|-------|-----------|
| 1 | Algorithms II | Multithreaded algorithms | Work, span, work law, span law; greedy scheduler optimality proof; parallelism computation; running time estimates; computation DAGs |
| 2 | Algorithms II | Van Emde Boas trees | Drawing vEB tree; min/max optimisation in vEB vs proto-vEB; debugging delete pseudocode for proto-vEB |
| 3 | Programming in C and C++ | Bit manipulation and RAII | revbits() function; revbytes() function; C resource leak bug (fclose not called on error path); C++ RAII fix with destructor |
| 4 | Compiler Construction | Run-time call stack | Run-time stack purpose; stack pointer vs frame pointer; static links; call stack diagram with nested functions; variable access via static links |
| 5 | Compiler Construction | Tail recursion elimination | Tail recursion optimisation explanation; source-to-source transformation (ML factorial with accumulator to while loop); continuations as accumulators (does optimisation still work?) |
| 6 | Concepts in Programming Languages | Scoping, parallelism, ML/SML | LISP dynamic vs static scoping detection; Java vs functional parallel programming; ML exceptions (local vs global scope); SML Modules (opaque/transparent ascription with :> vs :) |
| 7 | Further Java | TCP status server | TCP server implementation in Java; serialisation vs text protocol (advantages/disadvantages); persistent connections |
| 8 | Prolog | Binary trees and difference lists | Tree representation in Prolog; BFS predicate; difference lists for BFS; empty difference list representation ([]-[] vs A-A); Last Call Optimisation |
| 9 | Software Engineering | London Ambulance Service | Lessons from LAS collapse; modern software tools and continuing lessons |

### 2015 Paper 3 (Part IB)

| Q | Module | Topic | Subtopics |
|---|--------|-------|-----------|
| 1 | Programming in C and C++ | Bit decoding and templates | Inline keyword; receive_int() from bits; C++ template for generic receive; undefined behaviour analysis in C code |
| 2 | Programming in C and C++ | C/C++ features | Pointers vs references; linking C and C++ object files; implementation-defined vs unspecified behaviour; debugging with lldb (breakpoints, watchpoints, symbol tables) |
| 3 | Compiler Construction | LR(0) parsing | Right-most derivation; LR(0) items; DFA states construction; goto function; shift/reduce operations trace |
| 4 | Compiler Construction | Lambda lifting and closures | Lambda lifting vs static links (first-order); higher-order functions breaking static link/lambda lifting; compiling closures (heap allocation) |
| 5 | Concepts in Programming Languages | Language history and type systems | Algol/Fortran programming concepts; non-Algol language innovations; structured values and tag fields (Java, ML, Pascal); static vs dynamic typing; type safety; downcasts in Java/C++ |
| 6 | Further Java | Socket server | Socket vs ServerSocket; client program; security risk of toString(); multi-threaded server with periodic broadcasts |
| 7 | Prolog | Regular expression matching | State machine for a+b+a; transition predicate; Prolog matches predicate (testing); generating vs testing; generating strategy |
| 8 | Software Engineering | Public sector systems | Universal Credit failure; requirements, prototyping, emergent properties (security/safety/fairness); public sector lessons |

### 2016 Paper 3 (Part IB)

| Q | Module | Topic | Subtopics |
|---|--------|-------|-----------|
| 1 | Programming in C and C++ | C fundamentals | char vs string constants; pass-by-value swap bug (C pointer fix, C++ reference fix); address-space layout (x86); undefined behaviour in division |
| 2 | Programming in C and C++ | C/C++ concepts | Unspecified behaviour; struct vs union; virtual keyword; C preprocessor; C++ templates vs void* |
| 3 | Compiler Construction | Tail recursion | Tail recursion definition; eliminating tail recursion from foldl; mutual tail recursion elimination (is_even/is_odd) |
| 4 | Compiler Construction | Compiler for expression language | Front-end tasks; stack-oriented VM design; instruction set for pairs/projections; optimisation rules with semantic correctness |
| 5 | Concepts in Programming Languages | Monads and Java generics | Monad definition; IO monad (readint/writeint types); ML side effects vs IO monad; run2diff function; Java array covariance (runtime ArrayStoreException); Java wildcards (? extends) |
| 6 | Further Java | Futures and wait/notifyAll | wait()/notifyAll() operation; Future class implementation; notify() vs notifyAll() trade-offs |
| 7 | Prolog | Cut, not, and predicates | Cut (!) operation; rewriting choose without cut; choose/chooseAll rewrite without cut or not; Last Call Optimisation; rewriting pos for LCO |
| 8 | Software Engineering | Development tools | Sprints; PERT/GANTT charts; regression testing; source code management; scrumming |

### 2017 Paper 3 (Part IA -- Transition Year)

| Q | Module (Section) | Topic | Subtopics |
|---|-----------------|-------|-----------|
| 1 | Databases (A) | ER modelling and schema design | ER diagram to relational schema; relationship cardinality (1:1, 1:N, M:N); foreign key embedding; derived relationships via SQL joins |
| 2 | Databases (A) | Data representation | Single table with NULLs; JSON objects by sid; JSON objects by tid; comparing relational vs JSON representations |
| 3 | Graphics (B) | Display technologies | LCD principles; electrophoretic (e-paper) principles; comparison; colour display |
| 4 | Graphics (B) | Shading and rendering | Gourand vs Phong shading interpolation; quality/cost trade-offs; artefacts; vertex/fragment shader implementation in OpenGL |
| 5 | Interaction Design (C) | Design principles and task models | Principles of good design; Winograd's 5 interaction spaces; task model for GestureDriver; task analysis benefits |
| 6 | Interaction Design (C) | Requirements and evaluation | Requirements gathering problems; Gestalt principles applied to Twitter UI; heuristic evaluation of music player |
| 7 | ML and Real-world Data (D) | Sentiment classification | Fleiss' Kappa; sentiment lexicon classification; evaluation metrics; Naive Bayes from lexicon labels |
| 8 | ML and Real-world Data (D) | Social network analysis | Degree, clustering coefficient, betweenness centrality; network modifications; multiple shortest paths; exponential number of shortest paths |
| 9 | ML and Real-world Data (D) | Hidden Markov Models | HMM for name recognition; transition/emission probabilities; probability calculations; data sparsity and smoothing |

---

## 5. Gap Analysis: Topics in 2010--2017 That Disappeared from 2018--2025

The following entire modules appeared on Paper 3 from 2010--2016 but were **completely removed** from Paper 3 in the 2017 restructure. They do NOT appear in any form on the 2018--2025 Paper 3.

### ENTIRELY REMOVED MODULES (high-risk gap topics)

#### 1. Algorithms II
These topics are tested nowhere on the 2018--2025 Paper 3. They may appear on other papers.
- **Dijkstra's algorithm** -- complexity analysis with different priority queue implementations
- **Disjoint-set / union-find** -- linked-list implementation, weighted union, path compression
- **Kruskal's algorithm / minimum spanning trees** -- safe edges, cut property proofs
- **Fibonacci heaps** -- insert, extract-min, decrease-key, cascading cuts, amortised analysis
- **Van Emde Boas (vEB) trees** -- proto-vEB structure, insert/delete, recurrence analysis
- **Convex hull algorithms** -- Jarvis's march, cross-product trick
- **Maximum flow** -- path enumeration
- **Multithreaded algorithm analysis** -- work, span, parallelism, greedy scheduler, computation DAGs, determinacy races

#### 2. Compiler Construction
- **Parsing theory** -- LR(0) items, DFA construction, shift-reduce parsing, recursive descent, left-recursion elimination, SLR
- **Code generation** -- stack machine instruction sets, expression compilation
- **Run-time system** -- call stack, stack/frame pointers, static links, activation records
- **Closures and lambda lifting** -- compiling first-order vs higher-order functions
- **Tail recursion elimination** -- source-to-source transformation, mutual tail recursion
- **OO compilation** -- virtual method tables, inheritance layout, multiple inheritance, downcasting
- **Exception handling** -- stack-oriented implementation
- **Inline expansion**, **short-circuit evaluation**, **storage allocation**, **garbage collection**

#### 3. Concepts in Programming Languages
- **Historical language comparisons** -- FORTRAN, Pascal, SIMULA, Smalltalk, Algol, LISP
- **SML Modules** -- signatures, structures, functors, opaque type ascription
- **ML type inference** -- inferring types of complex higher-order expressions
- **Parameter-passing mechanisms** -- by value, reference, result, name
- **Execution models** of different languages
- **Monads** (IO monad for side effects)
- **ML exceptions and references** affecting type safety

#### 4. Programming in C and C++
- **Memory layout** -- code/data/stack/heap segments, address-space layout
- **Pointer arithmetic** -- pointers vs arrays, void* polymorphism
- **C++ features** -- virtual functions/vtables, templates, copy constructors, RAII/destructors, references, operator overloading
- **Undefined/unspecified behaviour** in the C standard
- **Struct alignment and sizeof** across architectures
- **Binary file I/O portability** (fread/fwrite)
- **C preprocessor**, **linking C and C++**, **debugging with lldb**

#### 5. Prolog
- **Unification and variable binding** -- query evaluation, execution tracing
- **Cut (!)** -- red/green cuts, rewriting without cut
- **Difference lists** -- efficiency improvements
- **Last Call Optimisation (LCO)**
- **Tree manipulation** -- pre-order traversal, BFS in Prolog
- **Logic programming** -- CNF conversion, regular expression matching
- **Quicksort and flatten** in Prolog
- **Negation as failure**

#### 6. Further Java
- **Concurrency primitives** -- wait()/notifyAll()/notify(), synchronized, deadlock
- **Thread safety** -- fine vs coarse-grained locking, thread-unsafe execution traces
- **Networking** -- Socket/ServerSocket, TCP client-server, serialisation
- **Class loaders** -- custom ClassLoader implementation
- **Futures** -- implementing Future with wait/notifyAll
- **Dining philosophers** problem

#### 7. Software Engineering
- **London Ambulance Service** disaster case study
- **Waterfall model** and alternatives (agile, sprints, scrum)
- **Safety-critical systems** -- FMEA, fault tree analysis
- **Project management tools** -- PERT/GANTT charts
- **Real-world case studies** (smart meters, self-driving cars, Universal Credit)

### TOPICS THAT CONTINUED (present in both eras)

The following topics appeared in 2017 (the transition year) and continued into 2018--2025:

| Topic | 2017 | 2018--2025 | Notes |
|-------|------|-----------|-------|
| Databases (ER, SQL, schema) | Yes | Yes | Became Section A |
| Graphics (shading, rendering, displays) | Yes | Yes | Became Section B |
| Interaction Design (heuristics, Gestalt, task models) | Yes | Yes | Became Section C |
| ML and Real-world Data (NB, HMM, SNA, evaluation) | Yes | Yes | Became Section D |

### SUBTOPIC-LEVEL GAPS WITHIN CONTINUING MODULES

Even within modules that continued, some specific subtopics from 2017 may be less emphasised in later years:

| Subtopic | 2017 | 2018--2025 frequency | Gap risk |
|----------|------|---------------------|----------|
| Display technologies (LCD, e-paper) | Q3 | Not seen | HIGH |
| Winograd's interaction spaces | Q5 | Not seen | HIGH |
| Relational vs JSON comparison | Q2 | 2025 only (JSON in rDBMS) | MEDIUM |
| Gourand shading specifically | Q4 | Phong dominates | LOW |

---

## Summary

**The single most important finding**: Paper 3 was a completely different exam before 2017. The 2010--2016 papers test seven Part IB modules (Algorithms II, Compiler Construction, Concepts in Programming Languages, Programming in C and C++, Prolog, Further Java, Software Engineering) that are **entirely absent** from the 2018--2025 papers. The 2017 paper represents the transition to the current format (Databases, Graphics, Interaction Design, ML/Real-world Data).

**For exam preparation focused on the 2018--2025 format**: The 2010--2016 papers are NOT useful for Paper 3 revision. Only the 2017 paper has relevant content, and even then some of its subtopics (LCD/e-paper display technology, Winograd's interaction spaces) have not recurred.

**For breadth of knowledge**: The 2010--2016 topics (especially Algorithms, Compilers, Prolog, and C/C++) may still appear on OTHER Tripos papers and are valuable foundational CS knowledge.
