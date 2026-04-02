# Cambridge Computer Science Tripos Part IA -- Paper 2 Specification (2010-2017)

---

## TABLE OF CONTENTS

1. [Paper Structure](#1-paper-structure)
2. [Summary of All Topics](#2-summary-of-all-topics)
3. [Frequency Analysis](#3-frequency-analysis)
4. [Year-by-Year Breakdown](#4-year-by-year-breakdown)
5. [Gap Analysis: Topics in 2010-2017 but NOT in 2018-2025](#5-gap-analysis)

---

## 1. Paper Structure

Paper 2 covers courses from the Part IA Computer Science Tripos. From 2010-2017, the paper followed this structure:

- **Section A: Digital Electronics** -- Questions 1 and 2
- **Section B: Operating Systems** -- Questions 3 and 4
- **Section C** -- varied over the years (see below)
- **Section D** -- varied over the years (see below)

**Section C changes:**
- 2010-2014: **Discrete Mathematics II** (Questions 5 and 6)
- 2015-2017: Discrete Mathematics moved to Section D; Section C became **Software and Interface Design** (2015-2016) or **Software and Security Engineering** (2017)

**Section D changes:**
- 2010: **Professional Practice and Ethics** (Q7), **Probability** (Q8), **Regular Languages and Finite Automata** (Q9)
- 2011: **Probability** (Q7), **Regular Languages and Finite Automata** (Q8), **Software Design** (Q9)
- 2012-2013: **Probability** (Q7), **Regular Languages and Finite Automata** (Q8), **Software Design** (Q9)
- 2014: **Discrete Mathematics** (Q7, Q8, Q9, Q10) -- transition year
- 2015-2017: **Discrete Mathematics** (Q7, Q8, Q9, Q10) in Section D

**Exam Rules:**
- Answer ONE question from each of Sections A, B, and C, and TWO from Section D
- Total: 5 questions answered
- 3-hour exam (1.30-4.30)
- Approved calculator permitted

---

## 2. Summary of All Topics

### 2.1 Digital Electronics (Section A) -- All Years 2010-2017

| Topic | Description |
|-------|-------------|
| Binary number representation | Unsigned binary, 2's complement, sign-magnitude, 4-bit words |
| Full adder / ripple carry adder | Single-bit full adder truth tables, 4-bit ripple carry adder, carry lookahead |
| Boolean algebra simplification | SOP, POS minimisation using algebraic laws |
| Karnaugh Maps | 4-variable K-maps, essential terms/prime implicants, don't-care terms |
| Quine-McCluskey method | Systematic minimisation for multi-variable functions |
| NAND-only / NOR-only implementations | Converting Boolean expressions to NAND-only or NOR-only gate circuits |
| Moore vs Mealy FSMs | Operation, differences, state diagrams for both types |
| Sequence detectors | Detecting bit patterns in serial data streams (overlapping and non-overlapping) |
| Synchronous counters | Up/down counters, modulo-N counters, Grey code counters, self-starting analysis |
| Ripple counters | Asynchronous counter design using T-type flip-flops |
| RS latches | NOR-gate RS latch construction, truth tables, operation, contact bounce elimination |
| D-type flip-flops | D latches, master-slave D-type, transparent D latch from RS latch |
| D-type state register design | State tables, next-state logic derivation using D flip-flops |
| MOSFET circuits | p-channel and n-channel MOSFET operation, I-V characteristics |
| NMOS NOT gate with resistor | Circuit diagram, Vin-Vout transfer characteristic, power dissipation |
| CMOS circuits | Complementary MOS for eliminating static power dissipation |
| Stray capacitance / rise-fall times | RC time constants, output waveform sketching |
| Static hazards | Static 1 and static 0 hazards, detection via K-maps, elimination |
| Multiplexer implementations | 16:1 and 8:1 mux implementations of Boolean functions |
| Decoder circuits | 2-to-4 decoder using NOR/NOT gates |
| XOR gate implementations | Parity detection, 4-input XOR using 2-input gates |
| Encoder circuits | Sign-magnitude to 2's complement encoder |
| 2-bit binary adder | Truth table, K-map simplification of outputs |
| Combinational vs sequential logic | Definitions and distinctions |
| Synchronous vs asynchronous design | Advantages/disadvantages, timing considerations |

### 2.2 Operating Systems (Section B) -- All Years 2010-2017

| Topic | Description |
|-------|-------------|
| CPU scheduling algorithms | SJF, SRTF, FCFS, Round Robin -- definitions and worked examples |
| Preemptive vs non-preemptive scheduling | Definitions, hardware requirements, comparative analysis |
| CPU-IO burst cycle | I/O bound vs CPU bound processes, motivation for multiprogramming |
| Time quantum analysis | Effects of varying Round Robin quantum size |
| Average waiting time computation | Gantt chart-style scheduling diagrams |
| UNIX buffer cache vs Windows NT cache manager | Comparison of caching approaches |
| UNIX V7 process address space | Text segment, data segment, stack segment |
| Kernel memory protection | Hardware protection mechanisms, system calls |
| Blocking, non-blocking, asynchronous I/O | Definitions and comparison of three I/O models |
| Device driver design | Hard-disk drive driver, interrupt handling, disk scheduling for performance |
| Polled I/O vs interrupt-driven I/O | When polling is appropriate, interrupt alternatives |
| Direct Memory Access (DMA) | Advantages, operation description from device driver perspective |
| Access control | ACLs, capabilities, definitions and comparison |
| UNIX file system access control | rwx permissions, user/group/other model |
| Windows NT access control | NTFS access control lists |
| Page replacement / NRU scheme | Using page protection bits for not-recently-used replacement |
| Address binding problem | Compile-time, load-time, run-time binding |
| External and internal fragmentation | Definitions, handling mechanisms |
| Translation Lookaside Buffer (TLB) | Purpose, effective memory access time |
| Multi-level page tables | 4-level page table walk, virtual address translation |
| UNIX user authentication | Password handling, /etc/passwd |
| Context switching | Saving/restoring process context, state preservation mechanisms |
| Process state transition diagrams | Running, ready, waiting, kernel, interrupted states |
| Virtual vs physical memory addresses | Definitions, address binding during execution |
| Demand paging | Page faults, victim selection factors, dirty bits |
| Copy-on-write | Definition, implementation in demand paging |
| Page thrashing | Definition, avoidance strategies |
| Page fault handling | Hardware and software steps during page fault |
| File system structure | Inodes, direct/indirect block pointers, immediate data, file size calculations |
| Directory vs inode storage | Where file metadata is stored and why (name, creation time, access rights) |
| Contiguous file allocation | Performance of contiguous block allocation for reading/writing/creating |
| Multiuser OS protection | Mechanisms for protecting user information and resources |
| Single-level vs hierarchical file systems | Block reads to access files, upper/lower bounds |
| Principle of minimum privilege | Definition, ACLs vs capabilities for supporting it |
| Segment faults | Definition, response for stack segments |
| I/O heterogeneity | Complexity added to OS by diverse I/O devices |

### 2.3 Discrete Mathematics (Section C: 2010-2013; Section D: 2014-2017)

| Topic | Description |
|-------|-------------|
| Rule induction | Statement of principle, proofs using rule induction |
| Inductively defined sets | Least sets satisfying rules, transitive sets, ordinals |
| Preorders and down-closed sets | Complete primes, down-closure characterisations |
| Relational composition | Definition, countability of compositions, well-foundedness |
| Set operations (union, intersection, power set) | Closure properties, lattice structures |
| Bijections between finite sets | Disjoint union, Cartesian product, powerset, function space cardinalities |
| Surjections and Cantor-style arguments | D to D=>D surjection implies |D|=1 |
| GCD and Euclid's algorithm | Extended Euclidean algorithm, integer linear combinations |
| Modular arithmetic | Congruences, Z_n, multiplicative inverses, Chinese Remainder Theorem |
| Fermat's Little Theorem | Statement, application to modular exponentiation |
| Mathematical induction | Standard induction, strong induction |
| Structural induction | On strings, on inductively defined structures |
| Binomial coefficients | Pascal's identity, sum identities, proofs by induction |
| Countability | Countable relations, countable composition |
| Well-founded relations | Definition, composition of well-founded relations |
| Monotone functions on power sets | Chains, continuity, least fixed points |
| Equivalence relations | Reflexive, symmetric, transitive; equivalence classes |
| Commutative monoids | Definition, powerset monoid construction |
| Section-retraction pairs | Injective sections, surjective retractions |
| Common divisors | CD(a1,...,an), pairwise coprimality vs mutual coprimality |
| Reflexive-transitive closure | Multiple equivalent definitions, proofs |

### 2.4 Regular Languages and Finite Automata (Section D: 2010-2013; combined into Discrete Maths 2014-2017)

| Topic | Description |
|-------|-------------|
| Deterministic vs non-deterministic FA | Definition of deterministic, complement construction |
| NFA with epsilon-transitions | Drawing NFAs for given languages |
| NFA to DFA conversion (subset construction) | Determinisation of automata |
| Regular expressions | Constructing regex for given languages, regex equivalence |
| Pumping Lemma | Statement, application to prove languages non-regular |
| Regex inclusion/containment proofs | Proving r <= s using algebraic properties |
| Decidability of regex equivalence | Algorithm existence via DFA equivalence |
| Kleene's Theorem | Converting NFA to regex and vice versa |
| Ultimately periodic sets | Characterisation of regular unary languages |
| Language regularity proofs | Specific languages: a^n b^m c^k with constraints |
| DFA for specific languages | Constructing DFAs for divisibility, parity conditions |
| Palindrome languages | Inductive characterisation of palindromes |

### 2.5 Probability (Section D: 2010-2013 ONLY)

| Topic | Description |
|-------|-------------|
| Binomial distribution | PMF, mean, variance for coin tosses |
| Geometric distribution | First success, mean and variance |
| Poisson distribution | PMF, mean, variance, Poisson process |
| Exponential distribution | Density function, expectation, variance derivation |
| Probability generating functions (PGFs) | Definition, derivatives for factorial moments, sum of independent RVs |
| Covariance and correlation | Definition, calculation |
| Convolution of independent RVs | PGF product property |
| Geometric random variable PGF | Derivation, mean and variance via PGF |

### 2.6 Professional Practice and Ethics (Section D: 2010 ONLY)

| Topic | Description |
|-------|-------------|
| Ethical principles and justification | Comparing ethical frameworks |
| Professional bodies | Characteristics distinguishing professional bodies |
| Computer Misuse Act 1990 | Shortcomings, Police and Justice Bill 2006 amendments |
| Data Protection Act | 7th and 8th Principles (data security) |
| Proprietary vs free software | Arguments for/against each model |

### 2.7 Software Design / Software and Interface Design (Section C/D: 2011-2016)

| Topic | Description |
|-------|-------------|
| UML use case diagrams | Drawing use cases, detailed use case descriptions |
| UML class diagrams | Identifying classes, relationships, attributes |
| UML activity diagrams | Modelling workflow/processes |
| UML interaction/sequence diagrams | Use case realisations, runtime behaviour |
| Requirements gathering | Determining requirements, obstacles, MOSCOW prioritisation |
| Regression testing | Definition, purpose, methodology |
| A/B testing | Definition, purpose, methodology |
| Unit testing | Definition, purpose, methodology |
| Load testing | Definition, purpose, methodology |
| Software project phases | Inception, elaboration, construction, transition |
| Agile vs spiral project management | Differences in approach |
| System design from brief | Translating design brief to models and diagrams |
| Usability testing | Methods for evaluating user interface |
| Performance testing | Approaches for system performance evaluation |
| Formal specification / verification | Verifying component properties when combined |

### 2.8 Software and Security Engineering (2017 ONLY in this era)

| Topic | Description |
|-------|-------------|
| Needham-Schroeder protocol | Public-key version, notation, man-in-middle attack, Lowe fix |
| Redundancy, backup, fallback | Definitions and differences |
| Failure mitigation | Failures that backup cannot mitigate |
| Managing redundancy | Easy vs hard cases, general principles |

---

## 3. Frequency Analysis

### 3.1 Digital Electronics -- Topic Frequency (out of 8 years)

| Topic | Count | Years |
|-------|-------|-------|
| Boolean algebra simplification (SOP/POS) | **8/8** | 2010-2017 (every year) |
| Karnaugh Maps | **7/8** | 2010, 2011, 2013, 2014, 2015, 2016, 2017 |
| NAND-only / NOR-only circuit design | **7/8** | 2010, 2011, 2013, 2014, 2015, 2016, 2017 |
| Finite State Machines (Moore/Mealy) | **6/8** | 2010, 2012, 2013, 2014, 2016, 2017 |
| D-type flip-flop based design | **7/8** | 2010, 2011, 2012, 2013, 2014, 2016, 2017 |
| RS latch (NOR-gate) | **4/8** | 2011, 2012, 2014, 2017 |
| Synchronous counters | **5/8** | 2011, 2012, 2013, 2014, 2016 |
| Sequence detection in serial data | **3/8** | 2010, 2013, 2016 (implicit) |
| MOSFET characteristics and circuits | **2/8** | 2012, 2015 |
| Static hazards (static 0, static 1) | **2/8** | 2013, 2016 |
| Multiplexer implementations | **2/8** | 2015, 2017 |
| Quine-McCluskey method | **1/8** | 2017 |
| Full adder / ripple carry adder | **1/8** | 2010 |
| 2's complement arithmetic | **1/8** | 2010 |
| Carry lookahead adder concept | **1/8** | 2010 |
| Encoder (sign-mag to 2's comp) | **1/8** | 2011 |
| Ripple counter (T-type flip-flops) | **1/8** | 2014 |
| Decoder (2-to-4) | **1/8** | 2017 |
| XOR gate implementations | **1/8** | 2016 |
| Stray capacitance / rise-fall times | **1/8** | 2012 |
| Grey code counter | **1/8** | 2012 |
| CMOS complementary circuit | **1/8** | 2015 |
| Synchronous vs asynchronous design tradeoffs | **1/8** | 2014 |
| Contact bounce elimination | **1/8** | 2014 |
| 2-bit binary adder | **1/8** | 2017 |

### 3.2 Operating Systems -- Topic Frequency (out of 8 years)

| Topic | Count | Years |
|-------|-------|-------|
| CPU scheduling (SJF/SRTF/RR/FCFS) | **4/8** | 2010, 2013, 2016, 2017 |
| Preemptive vs non-preemptive scheduling | **3/8** | 2013, 2016, 2017 |
| Access control (ACLs, capabilities) | **3/8** | 2011, 2014, 2015 |
| Virtual/physical memory, paging | **4/8** | 2011, 2013, 2015, 2017 |
| Page faults and handling | **2/8** | 2013, 2015 |
| Page replacement / NRU | **1/8** | 2011 |
| TLB and effective access time | **2/8** | 2011, 2017 |
| Multi-level page tables | **1/8** | 2017 |
| File system structure (inodes, blocks) | **2/8** | 2012, 2016 |
| Context switching / process states | **2/8** | 2012, 2017 (implicit) |
| UNIX V7 address space (text/data/stack) | **1/8** | 2010 |
| Blocking/non-blocking/async I/O | **2/8** | 2010, 2014 |
| Device drivers and interrupts | **1/8** | 2010 |
| Polled I/O | **1/8** | 2014 |
| DMA (Direct Memory Access) | **1/8** | 2014 |
| Copy-on-write | **1/8** | 2013 |
| Page thrashing | **1/8** | 2015 |
| UNIX buffer cache vs Windows NT cache | **1/8** | 2010 |
| UNIX user authentication | **1/8** | 2011 |
| Address binding problem | **1/8** | 2011 |
| External/internal fragmentation | **2/8** | 2011, 2017 |
| Kernel memory protection | **1/8** | 2010 |
| Multiuser protection mechanisms | **1/8** | 2014 |
| Principle of minimum privilege | **1/8** | 2015 |
| UNIX file permissions | **2/8** | 2011, 2015 |
| Windows NT access control | **1/8** | 2011 |
| Directory vs inode metadata storage | **1/8** | 2012 |
| Contiguous file allocation | **1/8** | 2012 |
| Single-level vs hierarchical file systems | **1/8** | 2016 |
| Segment faults | **1/8** | 2015 |
| I/O heterogeneity | **1/8** | 2014 |
| CPU-IO burst cycle | **1/8** | 2017 |
| Disk scheduling for performance | **1/8** | 2010 |

### 3.3 Discrete Mathematics -- Topic Frequency (out of 8 years)

| Topic | Count | Years |
|-------|-------|-------|
| Rule induction / inductive definitions | **6/8** | 2010, 2011, 2012, 2013, 2014, 2016 |
| Mathematical induction | **5/8** | 2014, 2015, 2016, 2017 (and within other proofs) |
| GCD / Euclid's algorithm | **5/8** | 2014, 2015, 2016, 2017 (and implicitly earlier) |
| Modular arithmetic / congruences | **4/8** | 2014, 2015, 2016, 2017 |
| Fermat's Little Theorem | **2/8** | 2014, 2015 |
| Bijections between sets | **4/8** | 2013, 2014, 2016, 2017 |
| Sets, powersets, functions | **5/8** | 2010, 2011, 2013, 2014, 2016 |
| Relational composition | **2/8** | 2012, 2013 |
| Down-closed sets / preorders | **2/8** | 2010, 2011 |
| Complete primes | **1/8** | 2010 |
| Well-founded relations | **1/8** | 2012 |
| Transitive sets / ordinals | **1/8** | 2010 |
| Countability of relations | **1/8** | 2012 |
| Binomial coefficient identities | **1/8** | 2015 |
| Commutative monoids | **1/8** | 2017 |
| Section-retraction pairs | **1/8** | 2017 |
| Reflexive-transitive closure | **1/8** | 2016 |
| Chinese Remainder Theorem | **2/8** | 2016, 2017 |
| Surjections and Cantor arguments | **1/8** | 2013 |
| Monotone functions / chains | **1/8** | 2011 |
| Structural induction on strings | **2/8** | 2015, 2016 |
| Equivalence relations | **2/8** | 2014, 2016 |
| Common divisors (pairwise vs mutual) | **1/8** | 2017 |

### 3.4 Regular Languages and Finite Automata -- Topic Frequency (out of 8 years)

| Topic | Count | Years |
|-------|-------|-------|
| DFA construction for specific languages | **5/8** | 2010, 2011, 2014, 2015, 2017 |
| Regular expressions | **5/8** | 2010, 2011, 2012, 2013, 2015 |
| Pumping Lemma | **3/8** | 2013, 2014, 2017 |
| NFA with epsilon-transitions | **2/8** | 2010, 2011 |
| NFA to DFA conversion | **1/8** | 2011 |
| Regex containment/equivalence | **1/8** | 2012 |
| NFA to regex conversion (state elimination) | **1/8** | 2013 |
| Ultimately periodic sets | **1/8** | 2015 |
| Language regularity proofs | **4/8** | 2013, 2015, 2016, 2017 |
| Kleene's Theorem | **1/8** | 2016 |
| Decidability of regex equivalence | **1/8** | 2012 |
| Language complement via DFA | **1/8** | 2010 |

### 3.5 Probability -- Topic Frequency (out of 4 years: 2010-2013)

| Topic | Count | Years |
|-------|-------|-------|
| Probability generating functions (PGFs) | **3/4** | 2011, 2012, 2013 |
| Poisson distribution | **3/4** | 2010, 2011, 2012 |
| Binomial distribution | **2/4** | 2010, 2012 |
| Mean and variance derivation | **4/4** | 2010, 2011, 2012, 2013 |
| Geometric distribution | **2/4** | 2010, 2013 |
| Exponential distribution | **1/4** | 2010 |
| Covariance and correlation | **1/4** | 2010 |
| Sum of independent random variables | **2/4** | 2011, 2012 |

### 3.6 Software Design -- Topic Frequency (out of 6 years: 2011-2016)

| Topic | Count | Years |
|-------|-------|-------|
| UML use case diagrams | **3/6** | 2011, 2012, 2015 |
| UML class diagrams | **2/6** | 2011, 2012 |
| UML activity diagrams | **1/6** | 2012 |
| UML sequence/interaction diagrams | **2/6** | 2011, 2012 |
| Requirements gathering | **2/6** | 2011, 2013 |
| Software project phases (inception/elaboration/construction/transition) | **2/6** | 2014, 2016 |
| Testing techniques (regression, A/B, unit, load) | **2/6** | 2014, 2016 |
| Agile vs spiral methodology | **2/6** | 2014, 2016 |
| Usability testing | **2/6** | 2013, 2015 |
| Performance testing | **1/6** | 2013 |
| Formal specification / verification | **1/6** | 2015 |
| System design from client brief | **3/6** | 2013, 2014, 2016 |
| OOP class identification | **1/6** | 2013 |

---

## 4. Year-by-Year Breakdown

### 2010

| Q# | Section | Module | Topic | Subtopics |
|----|---------|--------|-------|-----------|
| 1 | A | Digital Electronics | Binary arithmetic and adders | Unsigned range, 2's complement, full adder truth table, 4-bit ripple carry adder, carry lookahead improvement, NAND-only COUT |
| 2 | A | Digital Electronics | FSMs and state machines | Moore vs Mealy FSMs, sequence detector (10010), 3-state machine (Idle/Working/Down), state table, D-FF next-state logic |
| 3 | B | Operating Systems | CPU scheduling | SJF, SRTF, Round Robin descriptions and worked examples, average waiting time, quantum size tradeoffs, UNIX buffer cache vs Windows NT cache |
| 4 | B | Operating Systems | UNIX process model and I/O | UNIX V7 address space (text/data/stack segments), kernel protection, blocking/non-blocking/async I/O, hard-disk device driver |
| 5 | C | Discrete Mathematics II | Set theory (ordinals) | Characterising set Omega, transitive sets, rule induction |
| 6 | C | Discrete Mathematics II | Preorders and down-closed sets | Down-closed subsets, complete primes, complement via N(x) |
| 7 | D | Professional Practice and Ethics | Ethics and law | Ethical principles, professional bodies, Computer Misuse Act, Data Protection Act, proprietary vs free software |
| 8 | D | Probability | Discrete and continuous distributions | Binomial, geometric, Poisson, exponential distributions; covariance, correlation |
| 9 | D | Regular Languages and Finite Automata | DFAs, NFAs, complement | Deterministic definition, complement via state swap, NFA counterexample, NFA constructions for specific languages |

### 2011

| Q# | Section | Module | Topic | Subtopics |
|----|---------|--------|-------|-----------|
| 1 | A | Digital Electronics | Boolean algebra and K-maps | Algebraic simplification (3 expressions), encoder truth table (sign-mag to 2's comp), K-map SOP with hazard, K-map POS with NOR implementation |
| 2 | A | Digital Electronics | Sequential logic | RS latch from NOR gates, modulo-4 up/down counter state diagram, synchronous modulo-6 counter with D-FFs, self-start analysis |
| 3 | B | Operating Systems | Protection and paging | Access control (ACL, capability), UNIX file access control, Windows NT access control, NRU page replacement via page protection bits |
| 4 | B | Operating Systems | Memory management | Address binding problem (compile/load/runtime), external/internal fragmentation, TLB purpose, UNIX user authentication |
| 5 | C | Discrete Mathematics II | Monotone functions on powersets | Functions defined via subsets, monotonicity proof, chain continuity, finite vs infinite elements |
| 6 | C | Discrete Mathematics II | Down-closed sets and preorders | Closure under union/intersection, reflexive/transitive relation, down-closed characterisation |
| 7 | D | Probability | Poisson distribution and PGFs | Poisson PMF, PGF definition and derivation, factorial moments via PGF derivatives, mean/variance, sum of independent Poisson RVs |
| 8 | D | Regular Languages and Finite Automata | Regex, NFA, DFA, pumping | Regex for strings containing all symbols, NFA-to-DFA conversion, regex for NFA language, short acceptance proof, language regularity (pumping) |
| 9 | D | Software Design | UML-based system design | Requirements gathering, UML use case + class diagrams, runtime behaviour diagram, system introduction precautions, modifiability |

### 2012

| Q# | Section | Module | Topic | Subtopics |
|----|---------|--------|-------|-----------|
| 1 | A | Digital Electronics | Sequential logic | D latch from RS latch, 3-bit counter with mode control (binary/Grey code), state machine with two inputs, state table, D-FF next-state logic |
| 2 | A | Digital Electronics | MOSFET circuits | p-channel MOSFET operation, NMOS NOT gate with resistor, Vin-Vout characteristic from I-V curves, power dissipation, stray capacitance, rise/fall times |
| 3 | B | Operating Systems | Context switching | Execution point preservation, address space preservation (2 methods), process context elements, process state transition diagram scenarios |
| 4 | B | Operating Systems | File systems | Inode-like structure with immediate data, direct/indirect/double-indirect pointers, byte access actions, max file size, directory vs inode metadata, contiguous allocation |
| 5 | C | Discrete Mathematics II | Relational composition | Definition, inverse/direct images, composition as image of intersection, countability, well-foundedness of composition |
| 6 | C | Discrete Mathematics II | Rule induction | Principle statement, inductively defined subset of N0, membership proofs, property characterisation |
| 7 | D | Probability | PGFs and compound distributions | Binomial PGF, compound distribution (random N coin tosses), E(Y) and Var(Y), Poisson N gives Poisson Y |
| 8 | D | Regular Languages and Finite Automata | Regex containment | Regex inclusion proofs (r <= s), induction on r^n, specific instances, decidability of containment |
| 9 | D | Software Design | Restaurant ordering system | MOSCOW requirements, use case diagram, class diagram, activity diagram, interaction diagram |

### 2013

| Q# | Section | Module | Topic | Subtopics |
|----|---------|--------|-------|-----------|
| 1 | A | Digital Electronics | K-maps and hazards | 4-variable simplification with don't-cares, NAND-only and NOR-only circuits, static 1 and 0 hazard definitions, hazard-free minimisation |
| 2 | A | Digital Electronics | FSMs and sequence detection | Moore vs Mealy (again), serial sequence detector (010), non-overlapping, FSM with two separate state sequences, next-state logic |
| 3 | B | Operating Systems | Scheduling | I/O bound vs CPU bound, preemptive vs non-preemptive, worked scheduling examples (2 processes), comparison of methods |
| 4 | B | Operating Systems | Virtual memory | Logical vs physical address, address binding, page replacement victim selection, software use-count/dirty bits, copy-on-write |
| 5 | C | Discrete Mathematics II | Finite set cardinalities | Disjoint union, Cartesian product, powerset, function space bijections with [m+n], [m*n], [2^m], [n^m]; surjection from D to (D=>D) |
| 6 | C | Discrete Mathematics II | Inductively defined relations | Transitive closure variants (R-dagger vs R-bullet), R-diamond closure, odd powers of R, inverse of closures |
| 7 | D | Probability | Geometric distribution and PGFs | Geometric PMF, PGF derivation, mean/variance via PGF, E(X) = sum P(X>k) proof |
| 8 | D | Regular Languages and Finite Automata | NFA to regex, pumping lemma | State elimination method, regex for NFA, pumping lemma statement, three language regularity proofs |
| 9 | D | Software and Interface Design | File-sharing system design | Detailed use case (10+ steps), OOP class identification, performance testing, usability testing, requirements for new users, system configuration roles |

### 2014

| Q# | Section | Module | Topic | Subtopics |
|----|---------|--------|-------|-----------|
| 1 | A | Digital Electronics | Combinational logic | K-map for prime detector (4-bit), essential terms, SOP and POS forms, NAND-only circuit with don't-cares, algebraic identities for POS simplification |
| 2 | A | Digital Electronics | Sequential logic | RS latch (NOR), contact bounce elimination, 4-bit ripple counter with T-FFs, synchronous counter design with D-FFs, self-start problems, sync vs async tradeoffs |
| 3 | B | Operating Systems | Multiuser protection | Process scheduling protection (hardware), memory isolation (2 mechanisms), long-term file protection, single-user utility, OS kernel privilege |
| 4 | B | Operating Systems | I/O operations | Blocking vs non-blocking I/O, double buffering for disk reads, polled I/O, DMA operation, I/O heterogeneity |
| 5 | C | Software and Interface Design | Testing techniques | Regression testing, A/B testing, unit testing, load testing -- definitions and early-cycle alternatives |
| 6 | C | Software and Interface Design | Design phases | Design brief to models: inception, elaboration, construction, transition phases; evaluation at each phase; agile vs spiral |
| 7 | D | Discrete Mathematics | Modular arithmetic | Congruence classes K_c, least elements, Fermat's Little Theorem, Euclid's algorithm (34 and 21), solving congruence equations |
| 8 | D | Discrete Mathematics | Sets and functions | Cardinality predicate, powerset functions, bijections, injections modulo equivalence |
| 9 | D | Discrete Mathematics | Rule induction and Kleene star | Inductively defined set S, rule induction principle, no element divisible by 5, mathematical induction, X*Y from Z=XZ+Y |
| 10 | D | Discrete Mathematics | Automata theory | DFA for O_a, regex for O_a, DFA for O_a intersect E_b, pumping lemma proof and application |

### 2015

| Q# | Section | Module | Topic | Subtopics |
|----|---------|--------|-------|-----------|
| 1 | A | Digital Electronics | Boolean algebra and multiplexers | SOP/POS for XOR, K-map comparisons SOP vs POS, 16:1 and 8:1 mux implementations |
| 2 | A | Digital Electronics | MOSFET circuits | n-channel MOSFET structure, NMOS NOT gate, Vin-Vout from I-V curves, power dissipation, reducing power, CMOS alternative |
| 3 | B | Operating Systems | Access control | ACL definition, capability definition, UNIX file access control simplifications, principle of minimum privilege |
| 4 | B | Operating Systems | Paging and faults | Page fault, segment fault, page fault handling (HW+SW), page thrashing, page fault complexity vs interrupt/trap |
| 5 | C | Software and Interface Design | Embedded system design | UML diagrams for timing-dependent A/V system, formal specification for component verification, upgrade approach |
| 6 | C | Software and Interface Design | User interface design | UML diagrams for multi-user A/V system, interaction design approach for usability, UI component replacement approach |
| 7 | D | Discrete Mathematics | GCD and binomial identities | gcd(m,n)=1 proof without FTA, Pascal's identity, sum of binomial coefficients, monotone function chain union |
| 8 | D | Discrete Mathematics | Fermat and relations | n^13 mod 1365, Even/Odd by induction, relation as total function characterisation |
| 9 | D | Discrete Mathematics | GCD properties and palindromes | gcd(a,c)=1 implications, P(X+Y) isomorphism, palindrome language inductive characterisation |
| 10 | D | Discrete Mathematics | Ultimately periodic sets | DFA for unary language, regular language definition, ultimately periodic characterisation of regular unary languages |

### 2016

| Q# | Section | Module | Topic | Subtopics |
|----|---------|--------|-------|-----------|
| 1 | A | Digital Electronics | Combinational logic and hazards | XOR with 2-input gates, decoder + NAND implementation, SOP/POS conversion, static hazards from propagation delay, K-map hazard elimination |
| 2 | A | Digital Electronics | Sequential logic | Synchronous logic definition, master-slave D-FF from D-latches, Moore vs Mealy FSMs, up/down counter with direction detection system |
| 3 | B | Operating Systems | Scheduling | Four scheduling conditions, preemptive vs non-preemptive, SRTF worked example, SRTF implementation difficulty, blocking/non-blocking IO effects |
| 4 | B | Operating Systems | File systems | Directory entry vs file entry, single-level directory, hierarchical file system block reads, Unix inodes (direct/indirect/double/triple), max file size |
| 5 | C | Software and Interface Design | Design from brief (Pebble) | Software project phases with design models, design evaluation between phases, agile vs spiral |
| 6 | C | Software and Interface Design | Testing and system design | Testing vs debugging, four testing approaches, preliminary design for inception phase |
| 7 | D | Discrete Mathematics | Modular arithmetic and CRT | Sufficient condition for CRT, Z_ab isomorphism via functions f and g, reflexive-transitive closure proof |
| 8 | D | Discrete Mathematics | Number theory and combinatorics | Extended Euclidean (177x+78y=3), 2^n > n^2 proof, combinations C(X,Y) cardinality, bijection proof |
| 9 | D | Discrete Mathematics | GCD and string maps | gcd(p,m) = gcd(p,p-m), gcd(p,m)=1 implies p|C(p,m), map_h structural induction, total cover relations |
| 10 | D | Discrete Mathematics | Inductively defined languages | Axiom/rule defined subsets of {a,b,c}*, proving #_a >= #_b, regularity of defined languages, Kleene's theorem application |

### 2017

| Q# | Section | Module | Topic | Subtopics |
|----|---------|--------|-------|-----------|
| 1 | A | Digital Electronics | Combinational logic | Combinational logic definition, Boolean algebra simplification (multi-variable), 2-bit adder truth table and K-map, POS with NOR gates, Quine-McCluskey method |
| 2 | A | Digital Electronics | Sequential logic and multiplexers | RS latch truth table and state diagram, 2-to-4 decoder, 4-to-1 mux from decoder + NAND, Mealy machine state diagram, implementation with D-FFs and muxes |
| 3 | B | Operating Systems | Scheduling | CPU-IO burst cycle, CPU/IO bound, non-preemptive vs preemptive scheduling worked example, cost-benefit analysis |
| 4 | B | Operating Systems | Virtual memory | External fragmentation, 4-level page table walk (48-bit VA), TLB effective access time, single-level page table impracticality, large vs small page tradeoffs |
| 5 | C | Software and Security Engineering | Protocol security | Needham-Schroeder public-key protocol, notation, man-in-middle attack, Lowe fix, implementation verification |
| 6 | C | Software and Security Engineering | Dependability | Redundancy vs backup vs fallback, failures backup cannot mitigate, easy/hard redundancy examples, general principles |
| 7 | D | Discrete Mathematics | GCD and CRT | gcd(144,77), multiplicative inverses, solving simultaneous congruences, string sum sets and bijections |
| 8 | D | Discrete Mathematics | Common divisors | CD(a,a') coprimality and divisibility, pairwise vs mutual coprimality, set isomorphisms |
| 9 | D | Discrete Mathematics | Recurrences and monoids | Quadratic recurrence d_n = r^n - s^n, commutative monoid on powerset, section-retraction pairs |
| 10 | D | Discrete Mathematics | Regular languages | Divisibility-based regular language, {a,b} is regular, a^m b^n with m!=n, uww^Rv regularity, twin primes language |

---

## 5. Gap Analysis: Topics in 2010-2017 but NOT (or rarely) in 2018-2025

This is the critical section for identifying "gap" topics -- material that was regularly tested in the older papers but has disappeared or been significantly reduced in recent exams.

### 5.1 MAJOR GAP: Probability (Entirely Removed)

**Appeared: 2010, 2011, 2012, 2013 (4 years as a full question)**
**Appears in 2018-2025: NEVER**

This is the single largest gap. Probability was a full examinable topic with its own question in Section D from 2010-2013. Topics included:
- Binomial distribution (PMF, mean, variance)
- Geometric distribution (first success)
- Poisson distribution and Poisson processes
- Exponential distribution (continuous, density, expectation, variance)
- Probability generating functions (PGFs) -- definition, derivatives, factorial moments
- Covariance and correlation coefficient
- Sum of independent random variables via PGFs
- Compound distributions (random number of trials)

**Status:** Probability was removed from Paper 2 entirely after 2013. It likely moved to the Mathematics papers or was dropped from Part IA.

### 5.2 MAJOR GAP: Professional Practice and Ethics (Entirely Removed)

**Appeared: 2010 (1 year)**
**Appears in 2018-2025: NEVER**

Topics included:
- Ethical principles and their justification
- Characteristics of professional bodies
- Computer Misuse Act 1990 and Police and Justice Bill 2006
- Data Protection Act (7th and 8th Principles)
- Proprietary vs free software arguments

**Status:** This was already being phased out by 2011. The ethics/professional practice content does not appear in Paper 2 at all in 2018-2025.

### 5.3 MAJOR GAP: Software Design / UML-Heavy Questions (Significantly Changed)

**Appeared: 2011-2016 (6 years) with heavy UML focus**
**Appears in 2018-2025: Replaced by Security Engineering**

The old "Software Design" / "Software and Interface Design" questions were heavily focused on:
- **UML use case diagrams** -- drawing full diagrams with actors and use cases
- **UML class diagrams** -- identifying classes, attributes, relationships
- **UML activity diagrams** -- modelling workflow processes
- **UML interaction/sequence diagrams** -- use case realisations
- **Design from a client brief** -- translating prose into design models
- **Software project phases** -- inception, elaboration, construction, transition
- **Agile vs spiral methodology** comparison

In 2018-2025, Section C became "Software and Security Engineering" which focuses almost entirely on:
- Security policy and threat modelling
- Safety analysis (FTA, FMEA)
- Real-world system security scenarios
- Authentication, encryption, privacy

**Gap topics that disappeared:**
- UML diagram construction (use case, class, activity, sequence)
- Detailed design phase knowledge (inception/elaboration/construction/transition)
- Agile vs spiral/waterfall methodology comparison
- Requirements gathering techniques (MOSCOW)
- Usability testing and interaction design
- Formal specification for component verification

### 5.4 MODERATE GAP: Specific Digital Electronics Topics

These topics appeared in 2010-2017 but are rare or absent in 2018-2025:

| Topic | Old Era | New Era | Notes |
|-------|---------|---------|-------|
| Full adder / ripple carry adder design | 2010 | Absent | Complete adder circuit design not tested recently |
| 2's complement arithmetic (worked problems) | 2010 | Absent | Basic number representation not examined |
| Carry lookahead adder concept | 2010 | Absent | Speed improvement for adders not tested |
| MOSFET I-V characteristics from curves | 2012, 2015 | Rare (2021, 2024 have MOSFET) | Less emphasis on reading I-V characteristic curves |
| Power dissipation calculations | 2012, 2015 | Rare | Quantitative power calculations less common |
| Stray capacitance and rise/fall time analysis | 2012 | Absent | RC timing analysis of logic gates |
| Grey code counters | 2012 | Absent | Specific counter type not tested recently |
| Contact bounce elimination with RS latch | 2014 | Absent | Practical application of latches |
| Ripple (asynchronous) counters with T-FFs | 2014 | Absent | Asynchronous counter design |
| Synchronous vs asynchronous design tradeoffs | 2014 | Absent | Explicit comparison question |
| Encoder design (sign-magnitude to 2's complement) | 2011 | Absent | Specific encoder type |

### 5.5 MODERATE GAP: Specific Operating Systems Topics

| Topic | Old Era | New Era | Notes |
|-------|---------|---------|-------|
| UNIX V7 process address space details | 2010 | Absent | Specific text/data/stack segment content |
| UNIX buffer cache vs Windows NT cache manager | 2010 | Absent | Cross-OS comparison |
| Windows NT access control | 2011 | Absent | Windows-specific security |
| Device driver design (hard-disk) | 2010 | Absent | Writing device drivers |
| Disk scheduling algorithms | 2010 | Absent | SCAN, C-SCAN, SSTF etc. |
| DMA operation from driver perspective | 2014 | Absent | DMA described in pseudo-code |
| Polled I/O vs interrupt-driven I/O | 2014 | Absent | Explicit comparison |
| Blocking vs non-blocking vs async I/O (three-way) | 2010, 2014 | Absent | Three-way I/O comparison |
| UNIX user authentication (/etc/passwd) | 2011 | Absent | Password storage and verification |
| Copy-on-write mechanism | 2013 | Absent | Implementation details |
| Contiguous file allocation analysis | 2012 | Absent | Performance of contiguous allocation |
| Single-level directory file system | 2016 | Absent | Flat directory analysis |
| I/O heterogeneity | 2014 | Absent | Complexity from diverse I/O devices |

### 5.6 MINOR GAP: Discrete Mathematics Topics

Most Discrete Mathematics topics have strong continuity between eras. However:

| Topic | Old Era | New Era | Notes |
|-------|---------|---------|-------|
| Transitive sets / ordinals | 2010 | Absent | Von Neumann ordinals |
| Complete primes in lattices | 2010 | Absent | Domain theory flavour |
| Down-closed sets / preorders | 2010, 2011 | Absent | Topology/order theory |
| Monotone functions on powersets / chains | 2011 | Very rare | Fixed point theory |
| Commutative monoid proofs | 2017 | Absent | Algebraic structure proofs |
| Compound Poisson-related PGF proofs | 2012 | Absent | Was in probability section |
| Well-foundedness of relational composition | 2012 | Absent | Specific proof type |
| Ultimately periodic sets characterisation | 2015 | Absent | Specific theorem |
| Section-retraction pairs | 2017 | Absent | Category theory flavour |

### 5.7 Summary of Highest-Risk Gap Topics

If you are studying for exams and want to ensure coverage of topics that WERE tested historically but may reappear, prioritise:

1. **Probability** -- If probability ever returns to Paper 2, the PGF technique and standard distributions (Binomial, Poisson, Geometric, Exponential) are essential
2. **UML diagrams** -- If the exam shifts back toward software design, know how to draw use case, class, activity, and sequence diagrams
3. **Full adder / carry lookahead** -- Classic digital electronics that could reappear
4. **MOSFET I-V curve reading and power calculations** -- Quantitative circuit analysis
5. **Device drivers and DMA** -- Low-level OS topics
6. **Blocking/non-blocking/async I/O three-way comparison** -- I/O model comparison
7. **UNIX buffer cache vs Windows NT cache** -- Cross-platform OS comparison
8. **Software project phases and methodology** -- Inception/elaboration/construction/transition
9. **Copy-on-write** -- Virtual memory optimisation
10. **Contiguous file allocation** -- Alternative file system design

---

*Generated from analysis of Cambridge CS Tripos Part IA Paper 2 exams, 2010-2017.*
