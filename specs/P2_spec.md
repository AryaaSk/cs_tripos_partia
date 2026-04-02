# Cambridge Computer Science Tripos Part IA -- Paper 2 Comprehensive Specification (2010-2025)

---

## TABLE OF CONTENTS

1. [Paper Structure](#1-paper-structure)
2. [Summary of All Topics](#2-summary-of-all-topics)
3. [Frequency Analysis](#3-frequency-analysis)
4. [Year-by-Year Breakdown](#4-year-by-year-breakdown)
5. [Detailed Subtopic Breakdown by Major Area](#5-detailed-subtopic-breakdown-by-major-area)
6. [Common Question Patterns and Styles](#6-common-question-patterns-and-styles)
7. [Trend Analysis](#7-trend-analysis)
8. [Must-Know List](#8-must-know-list)
9. [Blind Spots: Old-Era Topics That Disappeared](#9-blind-spots-old-era-topics-that-disappeared)

---

## 1. Paper Structure

Paper 2 covers courses from the Part IA Computer Science Tripos. The paper has followed a consistent core structure across all 16 years, but Section C and Section D changed significantly between 2010 and 2017.

### 1.1 Stable Structure (All Years 2010-2025)

- **Section A: Digital Electronics** -- Questions 1 and 2
- **Section B: Operating Systems** -- Questions 3 and 4

### 1.2 Section C Changes Over Time

| Years | Section C | Questions |
|-------|-----------|-----------|
| 2010-2013 | **Discrete Mathematics II** | Q5, Q6 |
| 2014 | **Software and Interface Design** | Q5, Q6 (transition year; Discrete Maths moved to Section D) |
| 2015-2016 | **Software and Interface Design** | Q5, Q6 |
| 2017 | **Software and Security Engineering** | Q5, Q6 |
| 2018-2025 | **Software and Security Engineering** | Q5, Q6 |

### 1.3 Section D Changes Over Time

| Years | Section D | Questions |
|-------|-----------|-----------|
| 2010 | **Professional Practice and Ethics** (Q7), **Probability** (Q8), **Regular Languages and Finite Automata** (Q9) | Q7, Q8, Q9 |
| 2011-2013 | **Probability** (Q7), **Regular Languages and Finite Automata** (Q8), **Software Design** (Q9) | Q7, Q8, Q9 |
| 2014-2017 | **Discrete Mathematics** | Q7, Q8, Q9, Q10 |
| 2018-2025 | **Discrete Mathematics** | Q7, Q8, Q9, Q10 |

### 1.4 Modules by Era

| Module | Years Active | Era |
|--------|-------------|-----|
| Digital Electronics | 2010-2025 (all 16 years) | Both |
| Operating Systems | 2010-2025 (all 16 years) | Both |
| Discrete Mathematics | 2010-2025 (all 16 years, but changed section) | Both |
| Regular Languages & Finite Automata | 2010-2013 (standalone), 2014-2025 (merged into DM) | Both (merged) |
| Probability | 2010-2013 only (4 years) | Old only |
| Professional Practice and Ethics | 2010 only (1 year) | Old only |
| Software Design / Software and Interface Design | 2011-2016 (6 years) | Old only |
| Software and Security Engineering | 2017-2025 (9 years) | New only |

### 1.5 Exam Rules (All Years)

- Answer ONE question from each of Sections A, B, and C, and TWO questions from Section D
- Total: 5 questions answered
- 3-hour exam (1.30-4.30 or similar; some COVID years slightly different)
- Approved calculator permitted

---

## 2. Summary of All Topics

### 2.1 Digital Electronics (Section A) -- All 16 Years

| Topic | Description | Era |
|-------|-------------|-----|
| Boolean Algebra Simplification | Minimising expressions using algebraic laws (SOP, POS forms) | 2010-2025 |
| Karnaugh Maps | 3-variable and 4-variable K-maps for simplification, don't-care terms | 2010-2025 |
| Quine-McCluskey Method | Systematic minimisation for 5+ variable functions, prime implicant charts | 2017-2024 (rare pre-2017) |
| Finite State Machines (FSMs) | Moore vs Mealy, state diagrams, state tables, state assignment | 2010-2025 |
| D-type Flip-Flops | Implementation of sequential circuits, counters, synchronous design | 2010-2025 |
| Combinational Logic Circuits | Truth tables, logic gate implementations (AND, OR, NOT, NOR, NAND, XOR) | 2010-2025 |
| Multiplexers | Implementing Boolean functions using 2:1, 4:1, 8:1, 16:1 multiplexers | 2010-2025 |
| Static Hazards | Timing diagrams, propagation delay, hazard elimination via consensus terms | 2013-2025 |
| State Minimisation | Row matching, equivalence/implication tables, state reduction | 2019-2024 |
| Counters | Synchronous counters, up/down counters, self-starting analysis | 2011-2025 |
| MOSFET Circuits | NMOS, CMOS, pull-up/pull-down networks, power dissipation, circuit analysis | 2012-2024 |
| Priority Encoders | Truth tables and Boolean expressions for encoder circuits | 2020 |
| Logic Array Devices | GLA vs GAL comparison, programmable logic | 2020 |
| XOR / XNOR | XOR properties, XOR-based implementations, exclusive-OR decomposition | 2016-2025 |
| Propagation Delay & Timing | Gate delays, glitches, timing analysis | 2019-2025 |
| Clock Frequency / Timing Constraints | Setup time, hold time, maximum clock frequency, metastability, clock skew | 2023-2025 |
| One-hot Encoding | One-hot state assignment for FSMs | 2022 |
| Synchroniser Design | Metastability, cascaded flip-flops, MTBF calculations | 2024-2025 |
| NAND-only / NOR-only implementations | Converting expressions to NAND-only or NOR-only gate circuits | 2010-2017 (old era) |
| Binary number representation | Unsigned binary, 2's complement, sign-magnitude | 2010 |
| Full adder / ripple carry adder | Single-bit full adder, 4-bit ripple carry, carry lookahead | 2010 |
| RS latches | NOR-gate RS latch, truth tables, contact bounce elimination | 2011-2017 |
| Sequence detectors | Detecting bit patterns in serial data streams | 2010-2016 |
| Ripple counters | Asynchronous counter design using T-type flip-flops | 2014 |
| Decoder circuits | 2-to-4 decoder using NOR/NOT gates | 2017 |
| Grey code counter | Grey code counting sequence | 2012 |
| Stray capacitance / rise-fall times | RC time constants, output waveform sketching | 2012 |

### 2.2 Operating Systems (Section B) -- All 16 Years

| Topic | Description | Era |
|-------|-------------|-----|
| Virtual Memory / Paging | Page tables, multi-level page tables, TLB, page faults, effective access time | 2010-2025 |
| Page Replacement Algorithms | OPT, LRU, FIFO, NRU, Belady's anomaly, reference/dirty bits | 2011-2024 |
| File Systems | Inodes, direct/indirect blocks, maximum file size, directory structure | 2012-2022 |
| Process Scheduling | FCFS, SJF, SRTF, Round Robin, CFS, convoy effect, turnaround/waiting time | 2010-2025 |
| Process Management | Process states, context switching, process creation | 2012-2024 |
| Memory Protection | Segmentation vs paging, access control, hardware support | 2010-2025 |
| Inter-Process Communication | Signals, pipes, named pipes, shared memory | 2019-2022 |
| Access Control | ACLs vs capabilities, UNIX permissions (rwx), file descriptors | 2011-2025 |
| I/O and Buffering | Single/double/circular buffering, I/O handling | 2010-2020 |
| Interrupts and Traps | Interrupt handling, software interrupts, system calls | 2010-2023 |
| Address Binding | Compile-time, load-time, runtime binding | 2011-2024 |
| Access Matrix | Subjects, objects, domains, ACL vs capability representation | 2025 |
| UNIX V7 process address space | Text segment, data segment, stack segment | 2010 |
| Blocking/non-blocking/async I/O | Three I/O models comparison | 2010-2014 |
| Device driver design | Hard-disk driver, disk scheduling | 2010 |
| DMA (Direct Memory Access) | DMA operation from driver perspective | 2014 |
| Copy-on-write | Definition, implementation in demand paging | 2013 |
| Page thrashing | Definition, avoidance strategies | 2015 |
| UNIX buffer cache vs Windows NT cache | Cross-OS caching comparison | 2010 |
| UNIX user authentication | Password handling, /etc/passwd | 2011 |
| Windows NT access control | NTFS ACLs | 2011 |
| External/internal fragmentation | Definitions, handling mechanisms | 2011-2022 |
| Contiguous file allocation | Performance of contiguous block allocation | 2012 |
| Single-level vs hierarchical file systems | Block reads to access files | 2016 |
| Cloud/serverless considerations | Modern deployment models | 2024 |

### 2.3 Software and Security Engineering (Section C: 2017-2025, 9 years)

| Topic | Description |
|-------|-------------|
| Testing | Unit testing, integration testing, regression testing, end-to-end testing, code coverage, test strategy |
| Security Policy Design | Safety policy, security policy, threat modelling, risk assessment |
| Security Engineering (Systems) | Authentication, encryption, TLS, public key, account recovery, 2FA |
| Safety Analysis | Fault tree analysis, FMEA, hazard analysis |
| Privacy and Surveillance | Data protection, tracking, monitoring systems, user privacy |
| Software Development Methodology | Agile, development environments, release processes, CI/CD |
| Real-world System Design | IoT security, payment systems (EMV), camera systems, social networks |
| Terminology | Error vs failure, hazard vs risk, safety vs reliability, dependability vs security |
| Insider Threats | Multilevel security, separation of duty, psychology of security |
| Bookkeeping / Audit Systems | Fraud prevention, Post Office Horizon, evidence systems |
| Psychology of Security | User error, behavioral approaches, nudging |
| A/B Testing | Experimental frameworks, behavioral analytics |
| Open Source / SaaS | Software distribution models, scaling advantages |
| Needham-Schroeder Protocol | Public-key version, man-in-middle attack, Lowe fix (2017) |
| Redundancy / Backup / Fallback | Definitions and failure mitigation (2017) |

### 2.4 Software Design / Software and Interface Design (Section C/D: 2011-2016, 6 years -- OLD ERA ONLY)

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

### 2.5 Professional Practice and Ethics (2010 ONLY -- OLD ERA)

| Topic | Description |
|-------|-------------|
| Ethical principles and justification | Comparing ethical frameworks |
| Professional bodies | Characteristics distinguishing professional bodies |
| Computer Misuse Act 1990 | Shortcomings, Police and Justice Bill 2006 amendments |
| Data Protection Act | 7th and 8th Principles (data security) |
| Proprietary vs free software | Arguments for/against each model |

### 2.6 Probability (2010-2013 ONLY -- OLD ERA)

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

### 2.7 Discrete Mathematics (All 16 Years)

| Topic | Description | Era |
|-------|-------------|-----|
| GCD and Number Theory | Euclidean algorithm, extended Euclidean, GCD properties, Bezout's identity | 2010-2025 |
| Modular Arithmetic | Congruences, Z_n, multiplicative inverses, CRT | 2010-2025 |
| Fermat's Little Theorem | Statement and applications, RSA-related proofs | 2014-2025 |
| Induction | Mathematical induction, strong induction, structural induction | 2010-2025 |
| Sets and Functions | Injections, surjections, bijections, powersets, Cartesian products | 2010-2025 |
| Cardinality | Countability, uncountability, Cantor's theorem, diagonalization | 2012-2025 |
| Relations | Equivalence relations, reflexive-transitive closure, well-founded relations | 2010-2025 |
| Formal Languages | Regular languages, regular expressions, DFAs, NFAs, NFA-to-DFA conversion | 2010-2025 |
| Inductive Definitions | Rule induction, inductively defined sets and relations | 2010-2025 |
| Automata Theory | DFA construction, NFA-epsilon, subset construction, language recognition | 2010-2025 |
| Isomorphisms | Bijections between sets, product types, function types, universal properties | 2013-2025 |
| Logic and Proofs | Predicate logic proofs, quantifier manipulation, propositional logic | 2010-2025 |
| Fixed Points | Monotone functions on powersets, least fixed points | 2011-2025 |
| Simulation (Automata) | Simulation relations between DFAs | 2018 |
| Palindromes | Inductive definition, regularity conditions | 2015, 2025 |
| Homomorphisms of DFAs | Structure-preserving maps between automata | 2024 |
| Pumping Lemma | Statement, application to prove languages non-regular | 2013-2018 |
| Binomial coefficients | Pascal's identity, sum identities, proofs by induction | 2015 |
| Commutative monoids | Definition, powerset monoid construction | 2017 |
| Preorders and down-closed sets | Complete primes, down-closure characterisations | 2010-2011 |
| Transitive sets / ordinals | Von Neumann ordinals | 2010 |
| Ultimately periodic sets | Characterisation of regular unary languages | 2015 |
| Section-retraction pairs | Injective sections, surjective retractions | 2017, 2024 |

---

## 3. Frequency Analysis

**Note: All frequencies are out of 16 years (2010-2025) unless otherwise stated.**

### 3.1 Digital Electronics -- Topic Frequency (out of 16 years)

| Topic | Appearances | Old Era (2010-2017) | New Era (2018-2025) |
|-------|------------|---------------------|---------------------|
| Boolean algebra simplification (SOP/POS) | **16/16** | 2010-2017 (8/8) | 2018-2025 (8/8) |
| Finite State Machines (design, analysis) | **14/16** | 2010, 2012, 2013, 2014, 2016, 2017 (6/8) | 2018-2025 (8/8) |
| D-type flip-flops and sequential logic | **15/16** | 2010, 2011, 2012, 2013, 2014, 2016, 2017 (7/8) | 2018-2025 (8/8) |
| Karnaugh Maps | **14/16** | 2010, 2011, 2013, 2014, 2015, 2016, 2017 (7/8) | 2018, 2019, 2020, 2021, 2023, 2024, 2025 (7/8) |
| State tables and state transition tables | **14/16** | 2010, 2011, 2012, 2013, 2014, 2016, 2017 (7/8) -- implicit in FSM questions | 2018-2025 (8/8) |
| Synchronous counters | **9/16** | 2011, 2012, 2013, 2014, 2016 (5/8) | 2019, 2023, 2024, 2025 (4/8) |
| NAND-only / NOR-only implementations | **7/16** | 2010, 2011, 2013, 2014, 2015, 2016, 2017 (7/8) | Absent (0/8) |
| MOSFET / CMOS circuits | **5/16** | 2012, 2015 (2/8) | 2021, 2024, 2025 (implicit) (3/8) |
| Multiplexer implementations | **7/16** | 2015, 2017 (2/8) | 2019, 2020, 2022 (implicit), 2023, 2025 (5/8) |
| Static hazards and timing | **5/16** | 2013, 2016 (2/8) | 2019, 2023, 2025 (3/8) |
| XOR / XNOR operations | **5/16** | 2016 (1/8) | 2022, 2024, 2025, 2018 (implicit) (4/8) |
| Quine-McCluskey method | **4/16** | 2017 (1/8) | 2018, 2022, 2024 (3/8) |
| State minimisation (row matching / implication table) | **4/16** | Absent (0/8) | 2019, 2022, 2023, 2024 (4/8) |
| RS latch (NOR-gate) | **4/16** | 2011, 2012, 2014, 2017 (4/8) | Absent (0/8) |
| Sequence detection in serial data | **3/16** | 2010, 2013, 2016 (implicit) (3/8) | Absent (0/8) |
| Clock frequency / timing constraints | **3/16** | Absent (0/8) | 2023, 2024, 2025 (3/8) |
| Metastability / synchroniser | **2/16** | Absent (0/8) | 2024, 2025 (2/8) |
| One-hot encoding | **1/16** | Absent (0/8) | 2022 (1/8) |
| Priority encoder | **1/16** | Absent (0/8) | 2020 (1/8) |
| GLA / GAL devices | **1/16** | Absent (0/8) | 2020 (1/8) |
| Full adder / ripple carry adder | **1/16** | 2010 (1/8) | Absent (0/8) |
| 2's complement arithmetic | **1/16** | 2010 (1/8) | Absent (0/8) |
| Carry lookahead adder | **1/16** | 2010 (1/8) | Absent (0/8) |
| Encoder (sign-mag to 2's comp) | **1/16** | 2011 (1/8) | Absent (0/8) |
| Ripple counter (T-type flip-flops) | **1/16** | 2014 (1/8) | Absent (0/8) |
| Decoder (2-to-4) | **1/16** | 2017 (1/8) | Absent (0/8) |
| Stray capacitance / rise-fall times | **1/16** | 2012 (1/8) | Absent (0/8) |
| Grey code counter | **1/16** | 2012 (1/8) | Absent (0/8) |
| Contact bounce elimination | **1/16** | 2014 (1/8) | Absent (0/8) |

### 3.2 Operating Systems -- Topic Frequency (out of 16 years)

| Topic | Appearances | Old Era (2010-2017) | New Era (2018-2025) |
|-------|------------|---------------------|---------------------|
| Virtual memory / Paging | **11/16** | 2011, 2013, 2015, 2017 (4/8) | 2018, 2020, 2021, 2022, 2023, 2024, 2025 (7/8) |
| CPU scheduling (FCFS/SJF/SRTF/RR/CFS) | **9/16** | 2010, 2013, 2016, 2017 (4/8) | 2019, 2021, 2023, 2024, 2025 (implicit) (5/8) |
| Access control (ACLs/capabilities/permissions) | **9/16** | 2011, 2014, 2015 (3/8) | 2018, 2019, 2021, 2022, 2024, 2025 (6/8) |
| Page tables (multi-level, TLB) | **8/16** | 2011, 2017 (2/8) | 2020, 2021, 2022, 2023, 2024, 2025 (6/8) |
| Context switching / process states | **6/16** | 2012, 2017 (implicit) (2/8) | 2020, 2021, 2023, 2024 (4/8) |
| UNIX file permissions (rwx, groups) | **5/16** | 2011, 2015 (2/8) | 2021, 2022, 2025 (3/8) |
| File systems (inodes, blocks) | **5/16** | 2012, 2016 (2/8) | 2018, 2021, 2022 (3/8) |
| Effective memory access time calculations | **6/16** | 2011, 2017 (2/8) | 2020, 2021, 2023, 2025 (4/8) |
| Page replacement (OPT/LRU/FIFO/NRU) | **4/16** | 2011 (1/8) | 2018, 2023 (implicit), 2024 (3/8) |
| Memory protection mechanisms | **5/16** | 2010, 2014 (2/8) | 2019, 2022, 2025 (3/8) |
| External/internal fragmentation | **3/16** | 2011, 2017 (2/8) | 2022 (1/8) |
| Address binding | **3/16** | 2011, 2013 (2/8) | 2024 (1/8) |
| Belady's anomaly | **2/16** | Absent (0/8) | 2018, 2024 (2/8) |
| IPC (signals, pipes) | **2/16** | Absent (0/8) | 2019, 2022 (2/8) |
| I/O Buffering | **3/16** | 2010, 2014 (2/8) | 2020 (1/8) |
| Interrupts and traps | **2/16** | 2010 (1/8) | 2023 (1/8) |
| Blocking/non-blocking/async I/O | **2/16** | 2010, 2014 (2/8) | Absent (0/8) |
| Page fault handling (detailed) | **3/16** | 2013, 2015 (2/8) | 2018 (1/8) |
| Process states and transitions | **3/16** | 2012 (1/8) | 2019, 2024 (2/8) |
| Page thrashing | **1/16** | 2015 (1/8) | Absent (0/8) |
| Copy-on-write | **1/16** | 2013 (1/8) | Absent (0/8) |
| DMA | **1/16** | 2014 (1/8) | Absent (0/8) |
| Polled I/O | **1/16** | 2014 (1/8) | Absent (0/8) |
| UNIX V7 address space | **1/16** | 2010 (1/8) | Absent (0/8) |
| UNIX buffer cache vs Windows NT cache | **1/16** | 2010 (1/8) | Absent (0/8) |
| Windows NT access control | **1/16** | 2011 (1/8) | Absent (0/8) |
| Device driver design | **1/16** | 2010 (1/8) | Absent (0/8) |
| Disk scheduling | **1/16** | 2010 (1/8) | Absent (0/8) |
| UNIX user authentication | **1/16** | 2011 (1/8) | Absent (0/8) |
| Contiguous file allocation | **1/16** | 2012 (1/8) | Absent (0/8) |
| Single-level directory | **1/16** | 2016 (1/8) | Absent (0/8) |
| I/O heterogeneity | **1/16** | 2014 (1/8) | Absent (0/8) |
| Principle of minimum privilege | **1/16** | 2015 (1/8) | Absent (0/8) |
| Cloud/serverless | **1/16** | Absent (0/8) | 2024 (1/8) |
| Access matrix | **1/16** | Absent (0/8) | 2025 (1/8) |
| File descriptors | **1/16** | Absent (0/8) | 2022 (1/8) |
| CFS scheduler | **1/16** | Absent (0/8) | 2024 (1/8) |

### 3.3 Software and Security Engineering -- Topic Frequency (out of 9 years: 2017-2025)

Note: This module only existed from 2017-2025. For the predecessor module (Software Design, 2011-2016), see Section 3.5.

| Topic | Appearances | Years |
|-------|------------|-------|
| Security policy / threat modelling | **8/9** | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024 (and implicit 2025) |
| Real-world system security analysis | **9/9** | Every year (scenario-based questions) |
| Testing (unit, integration, regression, E2E) | **5/9** | 2018, 2019, 2020, 2021, 2023 |
| Privacy concerns | **4/9** | 2018, 2021, 2023, 2025 |
| Safety analysis (FTA, FMEA) | **3/9** | 2020, 2022, 2024 |
| Authentication and account recovery | **3/9** | 2020, 2023, 2025 |
| Software development methodology | **4/9** | 2019, 2022, 2023, 2024 |
| Insider threat / separation of duty | **2/9** | 2021, 2022 |
| Safety terminology | **2/9** | 2019, 2020 |
| Psychology of security | **2/9** | 2021, 2022 |
| Redundancy / backup / fallback | **1/9** | 2017 |
| Protocol security (Needham-Schroeder) | **1/9** | 2017 |
| Payment systems (EMV) | **1/9** | 2024 |
| A/B testing / analytics | **1/9** | 2025 |
| Bookkeeping / audit | **1/9** | 2022 |
| Covert channels | **1/9** | 2018 |
| Open source / SaaS | **1/9** | 2023 |

### 3.4 Discrete Mathematics -- Topic Frequency (out of 16 years)

Note: Discrete Mathematics appeared in different sections depending on the year, but the core topics are continuous. Regular Languages / Finite Automata was a separate module 2010-2013, then merged into Discrete Maths from 2014 onwards.

| Topic | Appearances | Old Era (2010-2017) | New Era (2018-2025) |
|-------|------------|---------------------|---------------------|
| GCD properties and proofs | **13/16** | 2014, 2015, 2016, 2017 (+ implicit in others) (5/8) | 2018-2025 (8/8) |
| Injections / surjections / bijections | **12/16** | 2013, 2014, 2016, 2017 (4/8) | 2018-2025 (8/8) |
| Induction (standard, strong, structural) | **12/16** | 2014, 2015, 2016, 2017 (+ within proofs) (5/8) | 2018, 2019, 2020, 2021, 2022, 2023, 2025 (7/8) |
| Rule induction / inductive definitions | **13/16** | 2010, 2011, 2012, 2013, 2014, 2016 (6/8) | 2018, 2019, 2020, 2021, 2023, 2024, 2025 (7/8) |
| Sets and powersets | **12/16** | 2010, 2011, 2013, 2014, 2016 (5/8) | 2018, 2019, 2020, 2021, 2022, 2023, 2024 (7/8) |
| Modular arithmetic | **11/16** | 2014, 2015, 2016, 2017 (4/8) | 2018, 2019, 2020, 2021, 2022, 2024, 2025 (7/8) |
| Relations (equivalence, well-founded, etc.) | **10/16** | 2010, 2011, 2012, 2014, 2016 (some implicit) (4/8) | 2018, 2019, 2021, 2022, 2024, 2025 (6/8) |
| Fermat's Little Theorem | **5/16** | 2014, 2015 (2/8) | 2020, 2021 (related), 2025 (3/8) |
| Cardinality / countability | **5/16** | 2012 (1/8) | 2019, 2020, 2021, 2025 (4/8) |
| CRT (Chinese Remainder Theorem) | **4/16** | 2016, 2017 (2/8) | 2018, 2019 (2/8) |
| Extended Euclidean algorithm | **4/16** | 2016, 2017 (2/8) | 2019, 2024 (2/8) |
| Fixed points (on powersets) | **3/16** | 2011 (1/8) | 2020, 2025 (2/8) |
| Well-founded relations | **2/16** | 2012 (1/8) | 2019 (1/8) |
| Section-retraction pairs | **2/16** | 2017 (1/8) | 2024 (1/8) |
| Universal properties (products) | **1/16** | Absent | 2022 (1/8) |
| Homomorphisms of DFAs | **1/16** | Absent | 2024 (1/8) |
| Reflexive closure / binary relations | **5/16** | 2016 (1/8) | 2018, 2021, 2024, 2025 (4/8) |
| Fibonacci numbers | **1/16** | Absent | 2018 (1/8) |
| Simulation relations | **1/16** | Absent | 2018 (1/8) |
| Palindromes | **2/16** | 2015 (1/8) | 2025 (1/8) |
| Binomial coefficients | **1/16** | 2015 (1/8) | Absent |
| Commutative monoids | **1/16** | 2017 (1/8) | Absent |
| Transitive sets / ordinals | **1/16** | 2010 (1/8) | Absent |
| Down-closed sets / preorders | **2/16** | 2010, 2011 (2/8) | Absent |
| Complete primes | **1/16** | 2010 (1/8) | Absent |
| Ultimately periodic sets | **1/16** | 2015 (1/8) | Absent |

### 3.5 Regular Languages and Finite Automata -- Topic Frequency (out of 16 years)

This was a standalone module 2010-2013, then merged into Discrete Mathematics from 2014 onwards. The combined frequencies are:

| Topic | Appearances | Old Era (2010-2017) | New Era (2018-2025) |
|-------|------------|---------------------|---------------------|
| DFA construction for specific languages | **13/16** | 2010, 2011, 2014, 2015, 2017 (5/8) | 2018-2025 (8/8) |
| Regular expressions | **11/16** | 2010, 2011, 2012, 2013, 2015 (5/8) | 2018, 2019, 2020, 2021, 2023, 2025 (6/8) |
| Inductively defined languages | **10/16** | 2013, 2014, 2016, 2017 (4/8) | 2019, 2020, 2021, 2023, 2024, 2025 (6/8) -- increasing |
| Language regularity proofs (incl. pumping lemma) | **9/16** | 2013, 2014, 2015, 2016, 2017 (5/8) | 2018, 2020, 2023, 2025 (4/8) |
| NFA to DFA conversion (subset construction) | **5/16** | 2011 (1/8) | 2019 (implicit), 2021, 2022, 2024 (4/8) |
| NFA with epsilon-transitions | **4/16** | 2010, 2011 (2/8) | 2021, 2022 (2/8) |
| Pumping Lemma (explicit use) | **4/16** | 2013, 2014, 2017 (3/8) | 2018 (implicit) (1/8) |
| Product construction (language intersection) | **2/16** | Absent | 2019, 2024 (2/8) |
| Kleene's Theorem | **1/16** | 2016 (1/8) | Absent |
| Decidability of regex equivalence | **1/16** | 2012 (1/8) | Absent |
| Ultimately periodic characterisation | **1/16** | 2015 (1/8) | Absent |

### 3.6 Probability -- Topic Frequency (out of 4 years: 2010-2013 ONLY)

**This module was entirely removed after 2013.**

| Topic | Count | Years |
|-------|-------|-------|
| Mean and variance derivation | **4/4** | 2010, 2011, 2012, 2013 |
| Probability generating functions (PGFs) | **3/4** | 2011, 2012, 2013 |
| Poisson distribution | **3/4** | 2010, 2011, 2012 |
| Binomial distribution | **2/4** | 2010, 2012 |
| Geometric distribution | **2/4** | 2010, 2013 |
| Sum of independent random variables | **2/4** | 2011, 2012 |
| Exponential distribution | **1/4** | 2010 |
| Covariance and correlation | **1/4** | 2010 |

### 3.7 Software Design / Software and Interface Design -- Topic Frequency (out of 6 years: 2011-2016 ONLY)

**This module was replaced by Software and Security Engineering from 2017.**

| Topic | Count | Years |
|-------|-------|-------|
| UML use case diagrams | **3/6** | 2011, 2012, 2015 |
| UML class diagrams | **2/6** | 2011, 2012 |
| UML activity diagrams | **1/6** | 2012 |
| UML sequence/interaction diagrams | **2/6** | 2011, 2012 |
| System design from client brief | **3/6** | 2013, 2014, 2016 |
| Requirements gathering (MOSCOW) | **2/6** | 2011, 2013 |
| Software project phases (inception/elaboration/construction/transition) | **2/6** | 2014, 2016 |
| Testing techniques (regression, A/B, unit, load) | **2/6** | 2014, 2016 |
| Agile vs spiral methodology | **2/6** | 2014, 2016 |
| Usability testing | **2/6** | 2013, 2015 |
| Performance testing | **1/6** | 2013 |
| Formal specification / verification | **1/6** | 2015 |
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

### 2018

| Q | Module | Topic | Subtopics | Type |
|---|--------|-------|-----------|------|
| 1 | Digital Electronics | Boolean Algebra & Minimisation | (a) SOP simplification using algebra; (b) K-map: showing two different minimised forms for same function; (c) Quine-McCluskey method on 5-variable function | Calculation, Demonstration |
| 2 | Digital Electronics | FSMs and Sequential Logic | (a) Synchronous FSM features, two main forms; (b) Transparent D-Latch implementation using NOR gates; (c) FSM from state diagram: state table, shift register, clock rate effects, modified transitions | Explanation, Design, Analysis |
| 3 | Operating Systems | File Systems | (a) File Control Block metadata; (b) ACLs vs Capabilities in UNIX; (c) DAG filesystem: max files, disk block access calculations, max file size; (d) Protection info location trade-offs | Explanation, Calculation, Discussion |
| 4 | Operating Systems | Page Faults & Replacement | (a) Define page fault; (b) Page fault handling with free memory; (c) Ideal algorithm (OPT) and why impractical; (d) Practical replacement algorithm (clock/LRU approx); (e) Belady's Anomaly | Definition, Explanation, Design, Discussion |
| 5 | Software & Security Eng. | Testing & Covert Channels | (a) Critique a poor Java test (4 reasons); (b) Unit/integration/regression testing for covert-channel OS; (c) Load pattern changes and covert channels | Analysis, Discussion |
| 6 | Software & Security Eng. | Security of Surveillance System | Full essay: Bluetooth traffic monitoring -- performance, safety, security issues, policies to manage risks | Essay/Discussion |
| 7 | Discrete Mathematics | Modular Arithmetic & Set Isomorphisms | (a) Solve congruence in Z_187; (b) Prove set product/disjoint union isomorphisms, commutativity of addition operation | Proof |
| 8 | Discrete Mathematics | Logic, Injections, Surjections | (a) Prove predicate logic statement about relations; (b) Define injection/surjection; (c) Prove e(m,n)=2^m(2n+1) is injective and surjective | Proof, Definition |
| 9 | Discrete Mathematics | Fibonacci, Powersets, DFA Simulation | (a) GCD property of Fibonacci numbers; (b) Powerset identity proof; (c) Simulation relation on DFAs: prove properties by induction | Proof |
| 10 | Discrete Mathematics | Regular Languages & Formal Languages | (a) Determine regularity of 5 languages (pumping lemma, closure); (b) Alphabet for regular expressions, regularity of set R | Proof, Classification |

### 2019

| Q | Module | Topic | Subtopics | Type |
|---|--------|-------|-----------|------|
| 1 | Digital Electronics | Boolean Algebra & Circuit Design | (a) Distributive law proof, POS conversion; (b) Logic unit truth table, K-map simplification; (c) SOP circuit implementation, propagation delay analysis, hazard identification, hazard elimination | Proof, Design, Analysis |
| 2 | Digital Electronics | Sequential Logic & State Minimisation | (a) Sequential vs combinational, synchronous vs asynchronous; (b) 3-bit counter with mode control: state diagram, transition table, excitation logic; (c) Row matching for Mealy FSM state reduction | Explanation, Design, Calculation |
| 3 | Operating Systems | Process States & Scheduling | (a) UNIX process state machine transitions for various scenarios; (b) Pre-emptive vs non-preemptive scheduler; (c) FCFS scheduling calculation; (d) Convoy effect, alternative arrival orders | Analysis, Calculation, Explanation |
| 4 | Operating Systems | Protection & IPC | (a) OS protection of CPU/memory/IO resources, hardware support; (b) IPC: signals, pipes, named pipes comparison; (c) ACLs vs capabilities for file protection, capability API design | Explanation, Comparison, Design |
| 5 | Software & Security Eng. | Security Terminology & Audit | (a) Terminology pairs: error/failure, hazard/risk, safety/reliability, dependability/security; (b)-(d) PenAMessage audit: system elements, failure analysis, risk identification | Definition, Analysis |
| 6 | Software & Security Eng. | Development Environment & Testing | EvaCam IoT camera platform: (a) development environment components; (b) unit/integration/E2E tests; (c) 100% code coverage critique, testing strategy; (d) release process differences across components | Design, Discussion |
| 7 | Discrete Mathematics | Modular Arithmetic & CRT | (a) Equivalence relation proof for congruence; (b) Extended Euclidean algorithm; (c) Chinese Remainder Theorem: existence and uniqueness proofs | Proof, Algorithm |
| 8 | Discrete Mathematics | Well-founded Relations | (a) Well-founded iff minimal element; (b) Well-founded relation on pairs of naturals; (c) Termination proof using well-foundedness (relates to Euclidean algorithm) | Proof |
| 9 | Discrete Mathematics | Bijections & Cardinality | (a) Define injection/surjection/bijection; (b) Bijection P(A x B) to [A => P(B)]; (c) Currying bijection; (d) No injection from P(X) to X (Cantor-style) | Definition, Proof |
| 10 | Discrete Mathematics | Formal Languages & DFAs | (a) Regular expression and DFA for even number of 0s; (b) Inductively defined language: identify property, prove it, consecutive 1s; (c) Language intersection: DFAs for properties, product construction | Construction, Proof |

### 2020

| Q | Module | Topic | Subtopics | Type |
|---|--------|-------|-----------|------|
| 1 | Digital Electronics | Boolean Algebra & Multiplexers | (a) Simplify Boolean functions; (b) Implement using 8:1, 4:1, 2:1 multiplexers; (c) Priority encoder: truth table and simplified expressions | Calculation, Design |
| 2 | Digital Electronics | FSMs (Moore vs Mealy) | (a) Moore vs Mealy comparison with diagrams; (b) FSM design from specification: state table, Boolean functions, MUX implementation, async elimination; (c) GLA vs GAL comparison | Explanation, Design, Comparison |
| 3 | Operating Systems | Paging & TLB | (a) Paging for memory protection, space/time overheads, TLB; (b) 5-level page table: effective access latency, bandwidth comparison; (c) Partial TLB matching (superpages) | Explanation, Calculation, Design |
| 4 | Operating Systems | I/O Buffering & Context Switching | (a) Why buffering needed; (b)-(e) Single/double/circular buffering analysis, simultaneous R/W challenges; (f) Context switch: what state is saved, why not IO buffers | Explanation, Analysis, Design |
| 5 | Software & Security Eng. | Authentication & Account Recovery | Brokerage app: (a) Email recovery security/usability/cost; (b) KYC re-registration; (c) SMS 2FA evaluation; (d) Better alternative proposal | Analysis, Design |
| 6 | Software & Security Eng. | Safety Analysis Methods | (a) Fault tree analysis definition; (b) FMEA definition; (c) FMEA shortcomings (Therac-25 or 737 Max); (d) FTA as alternative | Definition, Discussion |
| 7 | Discrete Mathematics | Logic, Modular Arithmetic & RSA | (a) Contrapositive proof; (b) gcd(p,q)=1 implies mod p*q equivalence, Fermat's Little Theorem, RSA correctness proof (n^{ed} = n mod pq) | Proof |
| 8 | Discrete Mathematics | GCD Properties | (a) gcd(a,b)=gcd(a-b,b); (b) Induction on gcd(2^{qn+r}-1, 2^n-1); (c)-(d) Formula for gcd(2^m-1, 2^n-1); (e) No surjection from N to (N => {0,1}) | Proof, Calculation |
| 9 | Discrete Mathematics | Partitions, Fixed Points, Bijections | (a) Partition product proof; (b) Monotone function fixed point (Phi in F, f(Phi)=Phi); (c) Bijection N to {0,1}* | Proof, Construction |
| 10 | Discrete Mathematics | DFA & Regular Languages | (a) DFA for divisibility by 8; (b) "Never in debt" language regularity; (c) Inductively defined language: derivations, membership arguments | Construction, Proof |

### 2021

| Q | Module | Topic | Subtopics | Type |
|---|--------|-------|-----------|------|
| 1 | Digital Electronics | Boolean Algebra (SOP/POS) | (a) Prove Boolean identities; (b) Simplify 7-variable POS expression; (c) K-map to POS, NOR gate implementation | Proof, Calculation, Design |
| 2 | Digital Electronics | MOSFET Circuits | (a)-(b) MOSFET circuit: calculate R, power, rise time, capacitor analysis; (c) CMOS logic gate: truth table from transistor circuit, Boolean expression | Calculation, Analysis |
| 3 | Operating Systems | Paging & File Systems | (a) Paging: frame bits, page table size, TLB sizing, effective access time; (b) Unix i-node: max file size, disk accesses to read files | Calculation |
| 4 | Operating Systems | Scheduling & Permissions | (a) FCFS/SJF/SRTF average waiting time; (b) Minimum context switches; (c) RR fairness, priority without scheduler change; (d) UNIX permissions (rwx, groups, setuid) | Calculation, Explanation, Analysis |
| 5 | Software & Security Eng. | Insider Threat & Security Policy | (a) Multilevel security policy; (b) Separation of duty; (c) Psychology of user error; (d) Quick-win psychological approaches | Explanation, Discussion |
| 6 | Software & Security Eng. | Privacy & Surveillance | University COVID monitoring via WiFi: (a) performance/security/privacy issues; (b) policies; (c) alternative strategies | Analysis, Discussion |
| 7 | Discrete Mathematics | GCD & Induction | (a) gcd(c,ab)=1 iff gcd(c,a)=1 and gcd(c,b)=1; (b) Induction proof variants: downward induction, double-and-decrement; (c) Functions on [0,1]: injective-not-bijective, surjective-not-bijective, bijective-not-identity | Proof, Construction |
| 8 | Discrete Mathematics | Modular Arithmetic & Equivalence Relations | (a) Bezout-style identity, gcd and modular exponentiation; (b) Equivalence relation on functions (A=>B), quotient sets S_n and cardinality | Proof, Enumeration |
| 9 | Discrete Mathematics | Induction & Cardinality | (a) 4^n + 6n - 1 = 0 (mod 9); (b) Reflexive-transitive closure characterization; (c) Uncountability of pairwise-disjoint subsets | Proof |
| 10 | Discrete Mathematics | NFAs & DFAs | (a) NFA-epsilon: string acceptance, subset construction, regular expression; (b) Inductively defined language L1: DFA construction, arithmetic on binary numerals | Construction, Proof |

### 2022

| Q | Module | Topic | Subtopics | Type |
|---|--------|-------|-----------|------|
| 1 | Digital Electronics | XOR & Quine-McCluskey | (a) Boolean XOR identities; (b) Express function as XOR of AND terms; (c) Q-M method on 4-variable function, count equal-complexity solutions | Proof, Calculation |
| 2 | Digital Electronics | Flip-flops & FSM Design | (a) UV flip-flop: state-transition diagram, D-type implementation; (b) State machine analysis: operation identification, Boolean expressions, one-hot encoding, output glitch issues | Design, Analysis |
| 3 | Operating Systems | Paging & Segmentation | (a) Segmentation vs paging wastage; (b) 32-bit system: PTE sizing, 2-level page table, reducing page size challenges; (c) Software paging using segments | Explanation, Calculation, Design |
| 4 | Operating Systems | File Descriptors & Capabilities | (a) Stdout redirection kernel interactions, pipe efficiency; (b) File descriptors as capabilities: similarities and differences; (c) Idle process filesystem defragmentation disadvantages | Explanation, Analysis |
| 5 | Software & Security Eng. | Social Networks & Safety | (a) Social network safety effects; (b) VR psychology; (c) AR product safety policy and development methodology | Discussion, Design |
| 6 | Software & Security Eng. | Bookkeeping & Audit | (a) Bookkeeping fraud protection; (b) Systems failing to protect staff (dishonest firm); (c) Incentives for evidence; (d) Post Office Horizon prevention measures | Discussion |
| 7 | Discrete Mathematics | Modular Arithmetic & Bijections | (a) Congruence class proofs, f(k)=[nk]_m bijection iff gcd(m,n)=1; (b) Bijections on {0} union A, Bij([n],[n]) isomorphic to [n!] | Proof |
| 8 | Discrete Mathematics | GCD & Sequences, Universal Properties | (a) GCD multiplicativity proof; (b) Pell-like sequence: closed form and induction; (c) Universal property of products: isomorphism proof | Proof, Calculation |
| 9 | Discrete Mathematics | Functions & Inductive Definitions | (a) Retraction/surjection proofs, singleton implies R is singleton; (b) Inductively defined relation: totality and functionality proofs | Proof |
| 10 | Discrete Mathematics | DFAs & NFAs | (a)-(d) DFA construction over alphabet {0..5}: 4-state DFA, 6-state DFA, NFA-epsilon analysis, build equivalent DFA, string recognition | Construction, Analysis |

### 2023

| Q | Module | Topic | Subtopics | Type |
|---|--------|-------|-----------|------|
| 1 | Digital Electronics | Boolean Simplification & Hazards | (a) SOP and POS with don't-cares; (b) K-map POS to SOP; (c) Static hazard: timing diagram, K-map elimination; (d) Multiplexer implementations (8:1 and 2:1) | Calculation, Design, Analysis |
| 2 | Digital Electronics | Counters & State Minimisation & Timing | (a) Synchronous counter: next-state logic, self-start analysis; (b) 8-state FSM: equivalence/implication table, reduced state table; (c) Timing: max clock frequency, setup/hold constraints | Design, Calculation |
| 3 | Operating Systems | Interrupts & Page Faults | (a) Interrupt handling, traps as software interrupts; (b) Paged memory: max page-fault rate, effective access time calculations (3 scenarios); (c) Eager frame eviction scheme analysis | Explanation, Calculation, Design |
| 4 | Operating Systems | Scheduling | (a) Context and context switching; (b) RR vs SJF: turnaround time calculations with context switch overhead, unknown burst lengths; (c) SJF burst prediction mechanism | Definition, Calculation, Design |
| 5 | Software & Security Eng. | Software Development Innovations | (a) High-level languages; (b) Regression testing tools; (c) Open-source software; (d) Software as a service -- each: reduced effort and scaling | Discussion |
| 6 | Software & Security Eng. | IoT Security (Home Camera) | (a) Threat model; (b) Communications protection; (c) Camera-app enrolment; (d) Lost phone/password recovery; (e) Abuse prevention (stalking) | Design, Analysis |
| 7 | Discrete Mathematics | GCD (Coprimality) & Sets | (a) gcd(a,b)=1 implications with divisibility; (b) Set identity proof; (c) Existence of retraction f:A->S with f(s)=s | Proof |
| 8 | Discrete Mathematics | Divisibility & Induction & Sets | (a) (x-1) divides (x^n-1), composite n implies composite x^n-1; (b) Divisibility by 24 induction; (c) True/false statements about unions of function images | Proof, True/False |
| 9 | Discrete Mathematics | Inductive Definitions | (a) Inductively defined balanced brackets: identity test, bijection test; (b) Inductively defined relation on {a}* x N: derivation examples, property proofs | Proof, Construction |
| 10 | Discrete Mathematics | Regular Languages & DFAs | Specific string sets A, B: (a) Inductively defined language: shortest/longest string, regularity; (b)-(d) Regular expressions of varying length; (e)-(f) DFA for equal occurrences of 01 and 10 | Construction, Proof |

### 2024

| Q | Module | Topic | Subtopics | Type |
|---|--------|-------|-----------|------|
| 1 | Digital Electronics | XOR, Q-M, CMOS | (a) XOR decomposition proof; (b) POS to minterms, Q-M method; (c) CMOS circuit analysis: Boolean function from transistor diagram | Proof, Calculation, Analysis |
| 2 | Digital Electronics | Counter, State Minimisation, Metastability | (a) 3-bit up/down counter: state table, SOP logic, XOR implementation; (b) Mealy FSM: row matching, minimum states; (c) Synchroniser: MTBF, cascaded flip-flops for 100-day MTBF | Design, Calculation |
| 3 | Operating Systems | Scheduling (RR, CFS) | (a) Context switch contents; (b) 5-process scheduling under RR(5ms), RR(20ms), CFS(60ms/2ms), CFS(20ms/5ms); batch vs interactive preference | Explanation, Calculation, Comparison |
| 4 | Operating Systems | Address Binding & Page Replacement | (a) Address binding: compile/load/runtime; (b) Page references under OPT, LRU, FIFO; (c) Belady's anomaly explanation; (d) Emulating reference/dirty bits without hardware | Explanation, Calculation, Design |
| 5 | Software & Security Eng. | Payment Security (EMV) | EMV transaction flow: (a) authorisation process; (b) two attacks on protocol; (c) mitigation as security engineer | Analysis, Design |
| 6 | Software & Security Eng. | Safety Engineering (E-bike) | Electric bicycle motor kit: (a) unsafe action combinations (FMEA/FTA); (b) safety and security policy, test strategy; (c) development methodology | Design, Discussion |
| 7 | Discrete Mathematics | Modular Inverses & GCD | (a) Multiplicative inverse transfer between Z_m and Z_n; (b) GCD calculation (Euclidean algorithm), GCD associativity proof; (c) Powerset disjoint union isomorphism (true/false) | Proof, Calculation |
| 8 | Discrete Mathematics | Relations, Big Intersection/Union, Rule Induction | (a) Monotonicity of C_R, big intersection/union, complement of union proof; (b) A* inductive definition: rule induction method, cancellation proof | Proof |
| 9 | Discrete Mathematics | Sections, Retractions & Functions | (a) Define section and retraction; (b) Uniqueness proofs; (c) Locally subsingleton iff injective; (d) Locally singleton iff bijective; bijective functions in bijection with triples (f,g,h) | Definition, Proof |
| 10 | Discrete Mathematics | DFAs, NFAs, Homomorphisms | (a) DFA for L_3 (strings summing to 3), general L_n; (b) Complete and partially deterministic NFA, DFA construction from partial NFA; (c) Homomorphism of DFAs, product DFA construction | Construction, Proof |

### 2025

| Q | Module | Topic | Subtopics | Type |
|---|--------|-------|-----------|------|
| 1 | Digital Electronics | XOR/XNOR, Multiplexers, Hazards | (a) XOR/XNOR proofs; (b) Function implementation using AND+OR+XOR gates, 16:1 MUX, 8:1 MUX with NOT; (c) Static hazard from propagation delay, elimination | Proof, Design, Analysis |
| 2 | Digital Electronics | FSM Design & Timing Analysis | (a) FSM from state transition table: output sequence analysis, state diagram, flip-flop equations; (b) Timing analysis: max clock frequency, hold time constraint, clock skew effects | Design, Calculation |
| 3 | Operating Systems | Access Control & Permissions | (a) Access matrix representations (ACL vs capability); (b) Access matrix for peripherals; (c) UNIX users/groups/permissions configuration; (d) User ID change consequences | Explanation, Design, Analysis |
| 4 | Operating Systems | Page Tables & TLB | (a) 57-bit VA, 5-level page table: addressable memory; (b) Address translation walkthrough, page table sizes; (c) TLB effective access time; (d) Binary trie alternative analysis | Calculation, Analysis |
| 5 | Software & Security Eng. | Social Network Security & Testing | Decentralised social media: (a) testing strategies; (b) public key vs password authentication, cross-server authentication | Design, Discussion |
| 6 | Software & Security Eng. | A/B Testing & Privacy | Band website: (a) behavioral analytics; (b) A/B testing framework architecture; (c) user privacy/safety for politically sensitive content | Design, Discussion |
| 7 | Discrete Mathematics | Relations & GCD/Modular | (a) Quantifier statement (true/false with proof); (b) gcd(n,p)=1 related statements about quadratic residues | Proof, True/False |
| 8 | Discrete Mathematics | Fermat, Induction & Closure Systems | (a) gcd(n,m)=m iff m|n, Fermat-related gcd(n,p)=1 iff n^{p^2-1}=1 (mod p); (b) Sum of cubes divisibility; (c) Closure system: smallest element containing F | Proof |
| 9 | Discrete Mathematics | Injections, Cardinality & Relations | (a) True/false: retractions of injections, unique injections, cardinality from injections/surjections, Schroder-Bernstein; (b) Subset of countable is countable; (c) Binary relations: cardinality of Rel(A,A), reflexive closure, RxRel cardinality | Proof, True/False, Calculation |
| 10 | Discrete Mathematics | Equivalence Closure, DFA Cardinality, Palindromes | (a) Equivalence closure: rules, closed-form definition, derivation equivalence; (b) Cardinality of DFAs over Sigma with states Q; (c) Palindromes: inductive definition, regularity condition | Proof, Calculation, Construction |

---

## 5. Detailed Subtopic Breakdown by Major Topic Area

### 5.1 Digital Electronics -- Detailed Subtopics

#### 5.1.1 Boolean Algebra (appears EVERY year -- 16/16)
- **Sum of Products (SOP)** form: converting from POS, from truth table, from minterms
- **Product of Sums (POS)** form: converting from SOP, from maxterms
- **Key laws tested:** Distributive, De Morgan's, Absorption, Consensus, Idempotent
- **Don't-care terms:** using them in simplification (2013, 2023, 2024)
- **XOR properties:** XOR as SOP, XNOR, decomposition into XOR of AND terms (2016, 2022, 2024, 2025)
- Questions typically worth 4-6 marks; appear as part (a) of Q1

#### 5.1.2 Karnaugh Maps (14/16 years)
- 3-variable and 4-variable maps
- SOP and POS grouping
- Don't-care conditions
- Demonstrating multiple valid solutions (2018)
- Using K-maps to identify consensus terms for hazard elimination (2013, 2016, 2023, 2025)
- Comparing SOP vs POS complexity (2015)

#### 5.1.3 Quine-McCluskey (4/16 years -- 2017, 2018, 2022, 2024)
- 5-variable functions (2018)
- 4-variable functions (2022, 2024)
- Prime implicant identification
- Essential prime implicants
- Prime implicant chart
- Counting equal-complexity solutions (2022)
- **Note:** Only appeared once in the old era (2017), now a recurring modern-era topic

#### 5.1.4 Finite State Machines (14/16 years)
- **Moore machines:** output depends only on state (2010, 2013, 2016, 2020, 2023, 2025)
- **Mealy machines:** output depends on state and input (2010, 2013, 2016, 2019, 2020, 2022, 2024)
- **State diagrams:** drawing from description or table
- **State tables:** writing from diagram, deriving from specification
- **State assignment:** binary encoding, one-hot (2022)
- **Next-state logic:** Boolean expressions for D-type flip-flop inputs
- **Output logic:** separate from next-state for Moore; combined for Mealy
- **Output glitches:** Mealy machines can have asynchronous output changes (2020, 2022)
- **Sequence detectors:** detecting bit patterns (2010, 2013 -- old era only)

#### 5.1.5 NAND-only / NOR-only Implementations (7/16 years -- OLD ERA ONLY)
- Converting SOP expressions to NAND-only circuits
- Converting POS expressions to NOR-only circuits
- **Appeared 2010, 2011, 2013, 2014, 2015, 2016, 2017**
- **DISAPPEARED COMPLETELY from 2018 onwards**
- **BLIND SPOT:** This was tested 7/8 years in the old era but 0/8 in the new era

#### 5.1.6 State Minimisation (4/16 years -- NEW ERA ONLY: 2019, 2022, 2023, 2024)
- **Row matching:** identifying compatible states from transition tables (2019, 2024)
- **Equivalence/implication table:** systematic state pair analysis (2023)
- Both methods appear; row matching is more common
- **Note:** Did not appear in old era exams; entirely a modern-era addition

#### 5.1.7 Counters (9/16 years)
- Synchronous 3-bit counters (2011, 2012, 2019, 2024)
- Mode-controlled counters (up/down) (2012, 2019, 2024)
- Modulo-N counters (2011, 2023)
- Self-starting analysis (2011, 2014, 2023)
- Grey code counters (2012 -- old era only)
- Ripple counters with T-type flip-flops (2014 -- old era only)

#### 5.1.8 Multiplexer Implementations (7/16 years)
- 2:1 MUX with gates (2020, 2023, 2025)
- 4:1 MUX (2020)
- 8:1 MUX (2015, 2020, 2023, 2025)
- 16:1 MUX (2015, 2025)
- Shannon decomposition approach
- Choosing which variable for MSB of selector
- Building MUX from decoder + NAND (2017)

#### 5.1.9 Timing and Clock Analysis (3/16 years; increasing trend -- NEW ERA)
- Setup time (t_su), hold time (t_h)
- Propagation delay (t_pd), clock-to-Q delay (t_pc)
- Maximum clock frequency calculation: f_max = 1 / (t_pc + t_pd + t_su)
- Hold time constraint: t_pc_min + t_pd_min > t_h
- Clock skew effects (2025)
- Pipelining to increase clock speed (2023)

#### 5.1.10 Metastability and Synchronisers (2/16 years; newer topic -- 2024, 2025)
- P_fail for single input change (2024)
- MTBF calculation: MTBF = 1 / (N * P_fail)
- Cascaded flip-flops: P_fail reduces as P^k

#### 5.1.11 MOSFET / CMOS Circuits (5/16 years)
- **Old era:** MOSFET I-V characteristics, Vin-Vout curves, power dissipation (2012, 2015)
- **New era:** CMOS gate analysis -- derive Boolean function from PMOS/NMOS network (2021, 2024)
- N-channel MOSFET circuit analysis (2021)
- Resistor calculation, power dissipation (2021)
- Rise time with RC circuits (2021)
- Eliminating static power consumption (CMOS vs NMOS) (2015, 2021)

#### 5.1.12 RS Latches (4/16 years -- OLD ERA ONLY: 2011, 2012, 2014, 2017)
- NOR-gate RS latch construction and truth table
- Contact bounce elimination (2014)
- D latch construction from RS latch (2012)
- **BLIND SPOT:** Not tested since 2017

#### 5.1.13 Static Hazards (5/16 years)
- Static 1 and static 0 hazards (2013, 2016)
- Detection via K-maps
- Elimination via consensus terms
- Timing diagrams showing glitches (2019, 2023, 2025)

### 5.2 Operating Systems -- Detailed Subtopics

#### 5.2.1 Virtual Memory / Paging (11/16 years)
- **Page table structure:** single-level, two-level (2022), four-level (2017), five-level (2020, 2025)
- **Page Table Entry (PTE) contents:** frame number, valid bit, protection bits, dirty bit, reference bit
- **Address translation:** virtual address breakdown, page number + offset
- **TLB (Translation Lookaside Buffer):** hit ratio, search time, effective access time
- **Effective memory access time calculation:** t_eff = h*t_TLB + (1-h)*(t_TLB + levels*t_mem) + t_mem
- **Page table size calculations** (2021, 2022, 2025)
- **Multi-level motivation:** reducing memory overhead
- **Superpages / partial matching** (2020)
- **Large vs small page tradeoffs** (2017)

#### 5.2.2 Page Replacement Algorithms (4/16 years)
- **OPT (Optimal):** replace page used furthest in future; impractical (2018, 2024)
- **LRU:** replace least recently used; expensive to implement exactly (2024)
- **FIFO:** replace oldest page; simple but suffers Belady's anomaly (2024)
- **NRU:** using protection bits for not-recently-used (2011)
- **Belady's Anomaly:** more frames can lead to more faults with FIFO (2018, 2024)
- **LRU approximation:** clock algorithm, reference bit, dirty bit (2018, 2024)
- **Emulating reference/dirty bits without hardware** (2024)
- **Software use-count/dirty bits** (2013)

#### 5.2.3 File Systems (5/16 years)
- **Unix i-node structure:** direct blocks, single/double/triple indirect (2012, 2016, 2018, 2021)
- **Maximum file size calculation** (2012, 2016, 2018, 2021)
- **Disk accesses to read a file** (2012, 2018, 2021)
- **Directory structure** (2012, 2016, 2018)
- **File Control Block metadata** (2018)
- **Filesystem defragmentation** (2022)
- **Directory vs inode metadata storage** (2012)
- **Contiguous file allocation** (2012 -- old era only)
- **Single-level vs hierarchical directories** (2016 -- old era only)

#### 5.2.4 Process Scheduling (9/16 years)
- **FCFS (First Come First Served):** simple, convoy effect (2010, 2013, 2016, 2017, 2019, 2021)
- **SJF (Shortest Job First):** optimal for average waiting time, needs burst prediction (2010, 2021, 2023)
- **SRTF (Shortest Remaining Time First):** preemptive SJF (2010, 2016, 2021)
- **Round Robin (RR):** time quantum selection, fairness (2010, 2021, 2023, 2024)
- **CFS (Completely Fair Scheduler):** target latency, minimum granularity (2024 -- new)
- **Average waiting time calculation** (2010, 2013, 2019, 2021)
- **Turnaround time calculation** (2023, 2024)
- **Context switch overhead** (2023)
- **Burst prediction** (2023)
- **Batch vs interactive workloads** (2024)
- **Preemptive vs non-preemptive** (2013, 2016, 2017, 2019)
- **CPU-IO burst cycle** (2013, 2017)

#### 5.2.5 Access Control (9/16 years)
- **ACLs vs Capabilities:** conceptual differences (2011, 2014, 2015, 2018, 2019, 2022, 2025)
- **UNIX permissions:** rwx for user/group/other, setuid/setgid (2011, 2015, 2021, 2022, 2025)
- **Windows NT access control** (2011 -- old era only)
- **File descriptors as capabilities** (2022)
- **Access matrix:** subjects, objects, operations (2025)
- **Protection information location** (2018)
- **Principle of minimum privilege** (2015)

#### 5.2.6 Context Switching (6/16 years)
- What state is saved (registers, PC, PSW, page table pointer)
- What is flushed (TLB, sometimes caches)
- Address space preservation methods (2012)
- Why IO buffers not included in context (2020)
- Context switching overhead and its impact on scheduling (2023, 2024)
- Process state transition diagrams (2012, 2019, 2024)

#### 5.2.7 I/O Mechanisms (various -- mostly old era)
- **Buffering:** single/double/circular (2010, 2014, 2020)
- **Blocking vs non-blocking vs async I/O:** three-way comparison (2010, 2014 -- old era)
- **Polled I/O vs interrupt-driven I/O** (2014 -- old era)
- **DMA operation** (2014 -- old era)
- **Device driver design** (2010 -- old era)
- **I/O heterogeneity** (2014 -- old era)

#### 5.2.8 IPC Mechanisms (2/16 years -- 2019, 2022)
- UNIX signals (2019)
- Pipes and named pipes (2019)
- Shared memory (implicit)

### 5.3 Software and Security Engineering -- Detailed Subtopics (2017-2025)

#### 5.3.1 Security Scenario Analysis (EVERY year since 2017)
Every year features at least one question presenting a real-world system scenario and asking students to:
- Identify threats/risks
- Propose security/safety policies
- Evaluate trade-offs (security vs usability vs cost)

**Systems analysed across all years:**
- 2017: Needham-Schroeder protocol analysis
- 2018: Bluetooth traffic monitoring
- 2019: PenAMessage messaging app; EvaCam IoT camera
- 2020: Brokerage mobile app
- 2021: University COVID WiFi monitoring
- 2022: AR spectacles startup
- 2023: Home security camera
- 2024: EMV payment protocol; Electric bicycle kit
- 2025: Decentralised social media; Band website

#### 5.3.2 Testing (5/9 years in SSE; also 2/6 years in old Software Design)
- **Unit testing:** isolating components, mocking (2014, 2016, 2018, 2019, 2023)
- **Integration testing:** component interaction (2018, 2019)
- **Regression testing:** preventing regressions after changes (2014, 2016, 2018, 2023)
- **End-to-end testing:** full system (2019)
- **Load testing:** definitions (2014, 2016)
- **Code coverage:** why 100% is insufficient (2019)
- **Test quality:** identifying poor tests (2018)
- **Test strategy design** (2019, 2025)
- **A/B testing:** old era (2014, 2016), new era (2025)

#### 5.3.3 Safety Analysis (3/9 years in SSE)
- **Fault Tree Analysis (FTA):** top-down, from hazard to causes (2020, 2024)
- **Failure Modes and Effects Analysis (FMEA):** bottom-up, component failures to effects (2020, 2024)
- **Shortcomings of FMEA:** systemic failures, software bugs (2020)
- **Real accidents:** Therac-25, Boeing 737 Max (2020)

#### 5.3.4 Security Terminology (2/9 years)
- Error vs Failure (2019)
- Hazard vs Risk (2019)
- Safety vs Reliability (2019)
- Dependability vs Security (2019)

#### 5.3.5 Authentication and Recovery (3/9 years)
- Email-based recovery (2020)
- Know-your-customer (KYC) (2020)
- SMS 2FA effectiveness (2020)
- Public key vs password authentication (2025)
- Cross-server authentication (2025)
- Lost phone recovery (2023)

#### 5.3.6 Development Methodology (4/9 years in SSE; also 2/6 in old Software Design)
- Development environments and tools (2019)
- Release processes for heterogeneous systems (2019)
- Safety-oriented development (2022, 2024)
- High-level languages, open source, SaaS benefits (2023)
- **Old era:** Inception/elaboration/construction/transition phases (2014, 2016); Agile vs spiral (2014, 2016)

### 5.4 Software Design (OLD ERA) -- Detailed Subtopics (2011-2016)

#### 5.4.1 UML Diagrams (core of old-era Software Design questions)
- **Use case diagrams:** actors, use cases, relationships (2011, 2012, 2015)
- **Class diagrams:** classes, attributes, associations, inheritance (2011, 2012)
- **Activity diagrams:** workflow modelling (2012)
- **Sequence/interaction diagrams:** use case realisations (2011, 2012)
- **ENTIRELY ABSENT from 2017 onwards**

#### 5.4.2 Requirements Engineering (old era)
- MOSCOW prioritisation (2011, 2013)
- Detailed use case descriptions (10+ steps) (2013)
- OOP class identification from problem description (2013)

### 5.5 Discrete Mathematics -- Detailed Subtopics

#### 5.5.1 GCD and Number Theory (13/16 years)
- **Basic GCD properties:** gcd(a,b) = gcd(a-b,b), gcd(a,b) = gcd(b, a mod b)
- **Euclidean algorithm:** computing GCD step by step (2014, 2017, 2024)
- **Extended Euclidean algorithm:** finding Bezout coefficients (2016, 2019)
- **GCD with products:** gcd(c,ab)=1 iff gcd(c,a)=1 and gcd(c,b)=1 (2021)
- **GCD multiplicativity:** gcd(a,bc) = gcd(a,b)*gcd(a,c) when gcd(b,c)=1 (2022)
- **GCD associativity:** gcd(gcd(a,b),c) = gcd(a,gcd(b,c)) (2024)
- **GCD of Mersenne numbers:** gcd(2^m-1, 2^n-1) = 2^{gcd(m,n)}-1 (2020)
- **GCD with Fibonacci numbers** (2018)
- **Coprimality proofs** (2015, 2016, 2023)
- **Common divisors:** CD(a1,...,an), pairwise vs mutual coprimality (2017)

#### 5.5.2 Modular Arithmetic (11/16 years)
- **Congruence as equivalence relation** (2014, 2019)
- **Z_n operations:** [k]_m notation, modular addition, multiplication
- **Multiplicative inverses in Z_n:** existence iff gcd(k,n)=1 (2014, 2017, 2022, 2024)
- **Chinese Remainder Theorem** (2016, 2017, 2018, 2019)
- **Solving congruences:** quadratic congruences in Z_187 (2018)
- **RSA-related:** n^{ed} = n (mod pq) (2020)
- **Fermat's Little Theorem:** statement (2014, 2015, 2020), applications (2025)

#### 5.5.3 Proof by Induction (12/16 years)
- **Standard (weak) induction:** base case + inductive step
- **Strong induction:** assume for all k <= n (2023)
- **Structural induction:** on inductively defined structures (2015, 2016, 2018, 2022, 2023, 2024)
- **Rule induction:** on inductively defined relations (2010, 2011, 2012, 2013, 2014, 2016, 2022, 2024)
- **Downward induction:** P(m+1) => P(m) combined with doubling (2021)
- **Induction on GCD-related identities** (2020, 2022)
- **Induction on divisibility** (2015, 2016, 2023, 2025)

#### 5.5.4 Functions: Injections, Surjections, Bijections (12/16 years)
- **Definitions:** tested repeatedly (2013, 2014, 2018, 2019, 2024)
- **Proving injectivity/surjectivity** of specific functions (2018, 2020, 2022)
- **Cantor's theorem:** no injection P(X) -> X (2019), no surjection N -> (N=>{0,1}) (2020)
- **Bijection constructions:** N to {0,1}* (2020), powerset bijections (2013, 2019)
- **Sections and retractions** (2017, 2024)
- **Locally subsingleton/singleton** (2024)
- **Schroder-Bernstein theorem** (2025, stated)
- **Cardinality comparisons via injections/surjections** (2025)
- **Disjoint union, Cartesian product, powerset bijections** (2013)
- **Currying bijection** (2019)

#### 5.5.5 Formal Languages and Automata (16/16 years)
- **DFA construction:** from language description, always tested
- **Regular expressions:** writing and analysing (11/16 years)
- **NFA to DFA conversion:** subset construction (2011, 2021, 2022, 2024)
- **NFA-epsilon:** epsilon closure computation (2010, 2011, 2021, 2022)
- **Regularity proofs:** pumping lemma (2013, 2014, 2017, 2018), closure arguments (2018, 2020)
- **Proving non-regularity** (2013, 2015, 2018, 2020, 2023)
- **Inductively defined languages:** axiom/rule format, derivation trees (2014, 2016, 2019, 2020, 2021, 2023, 2024)
- **Language properties:** identifying what language an automaton accepts
- **Product construction** for intersection of languages (2019, 2024)
- **Palindromes:** inductive definition, regularity conditions (2015, 2025)
- **Equivalence closure and DFAs** (2025)
- **Homomorphisms of DFAs** (2024)
- **Cardinality of set of DFAs** (2025)
- **State elimination method** for NFA to regex (2013)
- **Kleene's Theorem** (2016)
- **Ultimately periodic sets** (2015)

#### 5.5.6 Sets and Powersets (12/16 years)
- **Powerset operations:** union, intersection, complement
- **Set identity proofs:** direct element-chasing proofs
- **Partitions:** product of partitions (2020)
- **Families of sets:** big union, big intersection (2024)
- **Closure systems** (2025)
- **Powerset isomorphisms:** P(X + {0}) = P(X) + P(X)? (2024 -- false)
- **Down-closed sets / preorders** (2010, 2011 -- old era only)

#### 5.5.7 Relations (10/16 years)
- **Binary relations:** definition, composition (2012, 2013)
- **Equivalence relations:** congruence (2014, 2016, 2019), on function spaces (2021)
- **Reflexive-transitive closure:** definition and characterization (2016, 2021)
- **Equivalence closure:** rules for generating, closed-form definition (2025)
- **Well-founded relations:** minimal elements, no infinite descending chains (2012, 2019)
- **Simulation relations:** on DFAs (2018)
- **Reflexive relations:** cardinality (2025)
- **Relational composition:** definition, countability (2012, 2013 -- old era)

#### 5.5.8 Countability and Cardinality (5/16 years)
- **Countable sets:** N, Z, Q
- **Uncountable sets:** R, P(N), (N => {0,1})
- **Proving uncountability:** diagonalization (2020), pairwise-disjoint subsets (2021)
- **Subset of countable is countable** (2025)
- **Cardinality of Rel(A,A)** = 2^{n^2} (2025)
- **Bijections as cardinality measure** (2022, 2025)
- **Countability of relational compositions** (2012)

---

## 6. Common Question Patterns and Styles

### 6.1 By Question Type

| Question Type | Frequency | Where it appears |
|---------------|-----------|------------------|
| **Proof** | Very High | Discrete Maths (every question), some Digital Electronics |
| **Calculation** | High | Digital Electronics (simplification), Operating Systems (access time, scheduling), Discrete Maths (GCD computation) |
| **Design** | High | Digital Electronics (circuit design), Operating Systems (system proposals), Software Eng (policies) |
| **Explanation** | High | Operating Systems (mechanisms), Software Eng (terminology) |
| **Analysis / Critique** | Medium | Software Eng (evaluate test, evaluate system), Digital Electronics (timing analysis) |
| **Essay / Discussion** | Medium | Software Eng Q6 (often 20-mark essay-style), Operating Systems (design trade-offs) |
| **Construction** | Medium | Discrete Maths (build DFA, write regex, define bijection) |
| **True/False with proof** | Medium (increasing) | Discrete Maths (2023, 2024, 2025 -- increasing trend) |
| **UML diagram drawing** | Historical only | Software Design 2011-2016 (no longer tested) |

### 6.2 Typical Question Structures (2018-2025 Pattern)

**Digital Electronics Q1 (Combinational):** Almost always: (a) Boolean simplification, (b) Implementation using K-maps or multiplexers, (c) More advanced topic (Q-M, hazards, CMOS)

**Digital Electronics Q2 (Sequential):** Almost always: (a) FSM-related theory/description, (b) FSM design problem with state tables and logic, (c) Additional topic (timing, state minimisation, counters)

**Operating Systems Q3:** Tends to be the "memory management" question -- paging, page tables, TLB, or memory protection

**Operating Systems Q4:** Tends to be more varied -- scheduling, file systems, IPC, or access control

**Software Engineering Q5:** Usually a shorter, more structured question with parts (a)-(d), often mixing theory and application

**Software Engineering Q6:** Usually a single long scenario requiring essay-style discussion (often 20 marks)

**Discrete Maths Q7-Q10:** Always proof-heavy. Q7 often focuses on number theory/GCD. Q10 very often involves formal languages/automata.

### 6.3 Old Era Question Structures (2010-2017 Differences)

- **Software Design questions (2011-2016):** Heavily UML-based -- "draw a use case diagram", "draw a class diagram", "draw an activity diagram", then evaluate
- **Probability questions (2010-2013):** Calculate PMFs, derive mean/variance, use PGFs -- purely computational
- **Professional Practice (2010):** Essay-style ethical and legal arguments
- **Digital Electronics:** More emphasis on NAND/NOR gate implementations, RS latches, adder design

### 6.4 Mark Distributions

- Digital Electronics questions: 20 marks each, typically 3-4 parts
- Operating Systems questions: 20 marks each, typically 4-6 parts
- Software Engineering questions: 20 marks each, Q5 typically 4 parts, Q6 often 1 scenario with multiple aspects
- Discrete Mathematics questions: 20 marks each, typically 2-3 major parts with sub-parts

---

## 7. Trend Analysis

### 7.1 Topics Increasing in Frequency (Old Era to New Era)

| Topic | Trend | Evidence |
|-------|-------|---------|
| **Timing analysis (setup/hold/clock frequency)** | INCREASING | Not present 2010-2022; appeared 2023, 2024, 2025 (three consecutive years) |
| **Metastability / synchroniser design** | NEW | First appeared 2024, timing-related in 2025 |
| **State minimisation (row matching / implication tables)** | NEW in modern era | Not in old era; appeared 2019, 2022, 2023, 2024 |
| **XOR-based questions** | INCREASING | 1/8 old era (2016); 4/8 new era (2022, 2024, 2025, 2018 implicit) |
| **Multiplexer implementations** | INCREASING | 2/8 old era; 5/8 new era |
| **Quine-McCluskey method** | INCREASING | 1/8 old era (2017); 3/8 new era (2018, 2022, 2024) |
| **Access control in OS** | INCREASING | 3/8 old era; 6/8 new era |
| **Page tables (multi-level, TLB)** | INCREASING | 2/8 old era; 6/8 new era |
| **CFS (Completely Fair Scheduler)** | NEW | First appeared 2024 |
| **True/false proof questions in DM** | INCREASING | Rare before 2023; appeared 2023, 2024, 2025 |
| **Sections and retractions** | INCREASING | 2017 (old); 2024 (new) |
| **CMOS circuit analysis** | INCREASING | 2015 (old); 2021, 2024 (new -- from transistor diagram to Boolean function) |
| **Authentication/public key** | INCREASING | 2020, 2023, 2025 |
| **Rule induction** | STABLE-HIGH | 6/8 old era; 7/8 new era |
| **A/B testing / analytics** | RE-EMERGING | Old era in Software Design (2014, 2016); new era in SSE (2025) |
| **Homomorphisms of DFAs** | NEW | First appeared 2024 |
| **Inductively defined languages** | INCREASING | 4/8 old era; 6/8 new era |
| **Security scenario analysis** | DOMINANT | Every year 2017-2025 |

### 7.2 Topics Decreasing in Frequency or Disappeared

| Topic | Trend | Evidence |
|-------|-------|---------|
| **NAND-only / NOR-only implementations** | DISAPPEARED | 7/8 old era; 0/8 new era |
| **RS latches** | DISAPPEARED | 4/8 old era; 0/8 new era |
| **Probability (entire module)** | REMOVED | 4 years (2010-2013); removed entirely |
| **Professional Practice and Ethics** | REMOVED | 1 year (2010); removed entirely |
| **UML diagrams (all types)** | REMOVED | 6 years (2011-2016); replaced by SSE |
| **Software project phases** | REMOVED | 2/6 in Software Design; replaced by SSE |
| **Agile vs spiral methodology** | REMOVED | 2/6 in Software Design; replaced by SSE |
| **Requirements gathering (MOSCOW)** | REMOVED | 2/6 in Software Design; replaced by SSE |
| **File systems (inodes)** | DECREASING | 2/8 old era; 3/8 new era but absent since 2022 |
| **I/O Buffering** | RARE | 2/8 old era; 1/8 new era (only 2020) |
| **Chinese Remainder Theorem** | DECREASING | 2/8 old era; 2/8 new era (2018, 2019 only) |
| **IPC mechanisms** | RARE | 0/8 old era; 2/8 new era (2019, 2022 only) |
| **Blocking/non-blocking/async I/O** | DISAPPEARED | 2/8 old era; 0/8 new era |
| **Device drivers / DMA** | DISAPPEARED | 2/8 old era; 0/8 new era |
| **Windows NT specifics** | DISAPPEARED | 1/8 old era; 0/8 new era |
| **Pumping Lemma (explicit)** | DECREASING | 3/8 old era; 1/8 new era (implicit) |
| **Sequence detectors** | DISAPPEARED | 3/8 old era; 0/8 new era |
| **Full adder / carry lookahead** | DISAPPEARED | 1/8 old era; 0/8 new era |
| **Fibonacci in DM** | RARE | 0/8 old era; 1/8 new era |
| **Well-founded relations** | RARE | 1/8 old era; 1/8 new era |
| **Down-closed sets / preorders** | DISAPPEARED | 2/8 old era; 0/8 new era |

### 7.3 Stable Topics (Consistent Throughout All 16 Years)

| Topic | Notes |
|-------|-------|
| Boolean algebra simplification | Every year without exception (16/16) |
| DFA/NFA/regular languages | Every year without exception (16/16) |
| GCD properties and proofs | 13/16 years; effectively every year |
| FSM design and analysis | 14/16 years |
| D-type flip-flop sequential logic | 15/16 years |
| Karnaugh Maps | 14/16 years |
| Injections/surjections/bijections | 12/16 years |
| Induction proofs | 12/16 years |
| Paging / virtual memory | 11/16 years |
| Process scheduling | 9/16 years |
| Access control | 9/16 years |
| Rule induction / inductive definitions | 13/16 years |
| Sets and powersets | 12/16 years |
| Modular arithmetic | 11/16 years |

---

## 8. Must-Know List

### TIER 1: Appears Almost Every Year (Must Master -- HIGH across all 16 years)

#### Digital Electronics
1. **Boolean algebra simplification** -- be fluent in all laws, converting between SOP and POS (16/16 years)
2. **Karnaugh Maps** -- 3 and 4 variable, with and without don't-cares (14/16 years)
3. **Finite State Machine design** -- both Moore and Mealy, from specification to state diagram to state table to Boolean equations (14/16 years)
4. **D-type flip-flop sequential circuits** -- excitation equations, next-state logic derivation (15/16 years)
5. **State transition tables** -- reading, writing, and deriving from specifications (14/16 years)

#### Operating Systems
6. **Paging and virtual memory** -- page table structure (especially multi-level), address translation process (11/16 years)
7. **TLB** -- purpose, hit ratio, effective access time calculations (8/16 years)
8. **Access control** -- ACLs vs capabilities, UNIX permissions model (rwx, user/group/other) (9/16 years)
9. **Process scheduling** -- FCFS, SJF, RR at minimum; be able to calculate waiting/turnaround times (9/16 years)

#### Software and Security Engineering (2017-2025 only)
10. **Security scenario analysis** -- be able to identify threats, propose policies, evaluate trade-offs for any given system (9/9 years)
11. **Testing strategies** -- unit, integration, regression, E2E; know when each is appropriate (7/16 combined with old Software Design)

#### Discrete Mathematics
12. **GCD proofs** -- properties, Euclidean algorithm, Bezout's identity, coprimality (13/16 years)
13. **Modular arithmetic** -- congruence, Z_n, multiplicative inverses (11/16 years)
14. **Proof by induction** -- standard, strong, structural, rule induction (12/16 years)
15. **Injections, surjections, bijections** -- definitions, proving functions have these properties (12/16 years)
16. **DFA construction** -- from a language description, with minimal states (13/16 years)
17. **Regular expressions** -- writing them for given languages (11/16 years)
18. **Inductively defined languages** -- understanding axiom/rule notation, derivations (10/16 years)
19. **Rule induction / inductive definitions** -- principle and application (13/16 years)

### TIER 2: Appears Frequently (Should Know Well)

#### Digital Electronics
20. **Multiplexer implementations** -- 2:1 through 16:1, Shannon decomposition (7/16 years; increasing)
21. **Synchronous counters** -- design and self-start analysis (9/16 years)
22. **Static hazards** -- identification via timing diagrams, elimination via K-maps (5/16 years)
23. **Timing analysis** -- setup time, hold time, max clock frequency (3/16 years but INCREASING -- very likely in future exams)
24. **State minimisation** -- row matching and equivalence/implication table (4/16 years; new-era focus)
25. **XOR decomposition** -- expressing functions as XOR of product terms (5/16 years; increasing)

#### Operating Systems
26. **Page replacement algorithms** -- OPT, LRU, FIFO; trace through page reference strings (4/16 years)
27. **Belady's anomaly** -- what it is, why FIFO exhibits it, why LRU/OPT do not (2/16 years)
28. **Context switching** -- what state is saved/restored (6/16 years)
29. **UNIX file permissions** -- practical permission configuration problems (5/16 years)
30. **File systems** -- inode structure, maximum file size calculations (5/16 years)
31. **Effective memory access time** -- calculating with TLB hit rates (6/16 years)

#### Software and Security Engineering
32. **Safety analysis** -- FTA and FMEA: definitions, when to use each, limitations (3/9 years)
33. **Authentication mechanisms** -- passwords, 2FA, public key, TLS (3/9 years)
34. **Development methodology** -- when different approaches are appropriate (4/9 years)
35. **Privacy considerations** -- data protection, surveillance, user tracking (4/9 years)

#### Discrete Mathematics
36. **NFA to DFA conversion** -- subset construction (5/16 years)
37. **Relations** -- equivalence relations, reflexive-transitive closure, equivalence closure (10/16 years)
38. **Set operations and proofs** -- element-chasing proofs, powerset properties (12/16 years)
39. **Cardinality** -- countability, Cantor's theorem, diagonalization (5/16 years)
40. **Fermat's Little Theorem** -- statement and application in proofs (5/16 years)
41. **Regular expression construction** -- from inductive definitions and language descriptions (11/16 years)
42. **Chinese Remainder Theorem** -- existence and uniqueness (4/16 years)
43. **Extended Euclidean algorithm** -- computing Bezout coefficients (4/16 years)

### TIER 3: Appears Occasionally (Good to Know)

#### Digital Electronics
44. **Quine-McCluskey method** -- full procedure including prime implicant chart (4/16 years)
45. **MOSFET/CMOS circuit analysis** -- deriving Boolean functions from transistor networks (5/16 years)
46. **Metastability and synchroniser design** -- MTBF calculations (2/16 years; NEW and increasing)
47. **One-hot encoding** -- for FSM implementation (1/16 years)
48. **Clock skew** -- effects on timing constraints (1/16 years; but bundled with timing)
49. **NAND-only / NOR-only implementations** -- old era staple; could return (7/16 years all in old era)
50. **RS latches** -- NOR-gate construction, truth tables (4/16 years all in old era)

#### Operating Systems
51. **IPC mechanisms** -- signals, pipes, named pipes (2/16 years)
52. **I/O buffering** -- single, double, circular (3/16 years)
53. **Interrupts and traps** -- handling mechanisms (2/16 years)
54. **Address binding** -- compile-time, load-time, runtime (3/16 years)
55. **Segmentation** -- comparison with paging (1/16 years new era; 2/16 old era)
56. **CFS scheduler** -- target latency, minimum granularity (1/16 years; NEW)
57. **External/internal fragmentation** (3/16 years)

#### Software and Security Engineering
58. **Security terminology pairs** -- error/failure, hazard/risk, safety/reliability (2/9 years)
59. **Insider threats** -- multilevel security, separation of duty (2/9 years)
60. **Psychology of security** -- user error reduction approaches (2/9 years)
61. **Bookkeeping and audit systems** (1/9 years)
62. **A/B testing and behavioral analytics** (1/9 years new era + 2/6 old era)

#### Discrete Mathematics
63. **Well-founded relations** -- minimal element characterization (2/16 years)
64. **Fixed points on powersets** -- monotone functions, least fixed points (3/16 years)
65. **Sections and retractions** -- definitions and properties (2/16 years)
66. **Homomorphisms of DFAs** -- structure-preserving maps (1/16 years)
67. **Palindrome languages** -- inductive definition, regularity (2/16 years)
68. **Pumping Lemma** -- explicit statement and application (4/16 years; decreasing)

---

## 9. Blind Spots: Old-Era Topics That Disappeared

These topics were tested in the 2010-2017 era but have not appeared (or barely appeared) since 2018. They represent potential blind spots -- topics that could return without warning.

### 9.1 MAJOR BLIND SPOT: Probability (Entirely Removed)

**Appeared: 2010, 2011, 2012, 2013 (4 years as a full question)**
**Appears in 2018-2025: NEVER**

Probability was a full examinable topic with its own question in Section D from 2010-2013. Topics included:
- Binomial distribution (PMF, mean, variance)
- Geometric distribution (first success)
- Poisson distribution and Poisson processes
- Exponential distribution (continuous, density, expectation, variance)
- Probability generating functions (PGFs) -- definition, derivatives, factorial moments
- Covariance and correlation coefficient
- Sum of independent random variables via PGFs
- Compound distributions (random number of trials)

**Status:** Removed from Paper 2 entirely after 2013. Likely moved to Mathematics papers or dropped from Part IA. Very unlikely to return to Paper 2.

### 9.2 MAJOR BLIND SPOT: Professional Practice and Ethics (Entirely Removed)

**Appeared: 2010 (1 year)**
**Appears in 2018-2025: NEVER**

Topics included: ethical principles, professional bodies, Computer Misuse Act 1990, Data Protection Act, proprietary vs free software.

**Status:** Already being phased out by 2011. Extremely unlikely to return.

### 9.3 MAJOR BLIND SPOT: Software Design / UML-Heavy Questions (Replaced)

**Appeared: 2011-2016 (6 years) with heavy UML focus**
**Appears in 2018-2025: Replaced by Software and Security Engineering**

The old "Software Design" questions were heavily focused on:
- **UML use case diagrams** -- drawing full diagrams with actors and use cases
- **UML class diagrams** -- identifying classes, attributes, relationships
- **UML activity diagrams** -- modelling workflow processes
- **UML interaction/sequence diagrams** -- use case realisations
- **Design from a client brief** -- translating prose into design models
- **Software project phases** -- inception, elaboration, construction, transition
- **Agile vs spiral/waterfall methodology** comparison
- **Requirements gathering** (MOSCOW)
- **Usability testing** and interaction design
- **Formal specification** for component verification

**Status:** The entire module was replaced. Security engineering now dominates Section C. UML skills are very unlikely to be tested unless the syllabus changes.

### 9.4 MODERATE BLIND SPOT: Specific Digital Electronics Topics

These topics appeared in 2010-2017 but are absent in 2018-2025:

| Topic | Old Era Appearances | Risk of Return |
|-------|---------------------|----------------|
| **NAND-only / NOR-only circuit design** | 7/8 years (2010-2017) | MODERATE -- was extremely dominant, but has been absent for 8 years |
| **RS latch (NOR-gate construction)** | 4/8 years | LOW-MODERATE -- fundamental but superseded by D-type focus |
| **Full adder / ripple carry adder design** | 1/8 years (2010) | LOW -- very basic, may be considered too simple |
| **2's complement arithmetic (worked problems)** | 1/8 years (2010) | LOW |
| **Carry lookahead adder concept** | 1/8 years (2010) | LOW |
| **MOSFET I-V curve reading and power calculations** | 2/8 years (2012, 2015) | LOW-MODERATE -- MOSFET still appears but with different focus |
| **Stray capacitance and rise/fall time analysis** | 1/8 years (2012) | LOW |
| **Grey code counters** | 1/8 years (2012) | LOW |
| **Contact bounce elimination** | 1/8 years (2014) | LOW |
| **Ripple (asynchronous) counters with T-FFs** | 1/8 years (2014) | LOW |
| **Sequence detectors** | 3/8 years (2010, 2013, 2016) | LOW-MODERATE -- a classic exercise |
| **Encoder design (sign-mag to 2's complement)** | 1/8 years (2011) | LOW |

### 9.5 MODERATE BLIND SPOT: Specific Operating Systems Topics

| Topic | Old Era Appearances | Risk of Return |
|-------|---------------------|----------------|
| **Blocking/non-blocking/async I/O (three-way comparison)** | 2/8 years (2010, 2014) | MODERATE -- fundamental I/O concept |
| **Device driver design** | 1/8 years (2010) | LOW |
| **Disk scheduling algorithms** | 1/8 years (2010) | LOW |
| **DMA operation from driver perspective** | 1/8 years (2014) | LOW |
| **Polled I/O vs interrupt-driven I/O** | 1/8 years (2014) | LOW |
| **UNIX V7 address space details** | 1/8 years (2010) | LOW |
| **UNIX buffer cache vs Windows NT cache** | 1/8 years (2010) | LOW |
| **Windows NT access control** | 1/8 years (2011) | LOW |
| **UNIX user authentication (/etc/passwd)** | 1/8 years (2011) | LOW |
| **Copy-on-write mechanism** | 1/8 years (2013) | LOW-MODERATE -- useful optimisation |
| **Page thrashing** | 1/8 years (2015) | LOW-MODERATE -- could combine with paging question |
| **Contiguous file allocation analysis** | 1/8 years (2012) | LOW |
| **Single-level directory file system** | 1/8 years (2016) | LOW |
| **I/O heterogeneity** | 1/8 years (2014) | LOW |

### 9.6 MINOR BLIND SPOT: Discrete Mathematics Topics

Most Discrete Mathematics topics have strong continuity between eras. However:

| Topic | Old Era Appearances | Risk of Return |
|-------|---------------------|----------------|
| **Transitive sets / ordinals** | 1/8 years (2010) | LOW -- domain theory flavour |
| **Complete primes in lattices** | 1/8 years (2010) | LOW |
| **Down-closed sets / preorders** | 2/8 years (2010, 2011) | LOW |
| **Commutative monoid proofs** | 1/8 years (2017) | LOW |
| **Well-foundedness of relational composition** | 1/8 years (2012) | LOW |
| **Ultimately periodic sets characterisation** | 1/8 years (2015) | LOW |
| **Binomial coefficient identities** | 1/8 years (2015) | LOW |
| **Pumping Lemma (explicit application)** | 3/8 old era; declining | MODERATE -- still a core concept even if less tested |

### 9.7 Priority List: What to Review from Old Era

If you want to ensure coverage of topics that WERE tested historically but could reappear, prioritise in this order:

1. **NAND-only / NOR-only implementations** -- was 7/8 in old era; a fundamental technique that could easily return
2. **RS latches** -- was 4/8 in old era; basic sequential logic building block
3. **Blocking/non-blocking/async I/O comparison** -- fundamental I/O concept, 2/8 old era
4. **Sequence detectors** -- classic FSM exercise, 3/8 old era
5. **Pumping Lemma** -- still relevant for proving non-regularity, 4/16 total
6. **Copy-on-write** -- practical virtual memory optimisation
7. **Page thrashing** -- could appear as part of a paging question
8. **Full adder / carry lookahead** -- classic digital electronics, though likely too simple now
9. **UML diagrams** -- only if the syllabus shifts back toward software design (very unlikely)
10. **Probability (PGFs, distributions)** -- only if probability returns to Paper 2 (very unlikely)

---

## Appendix: Quick Reference -- Question Number to Topic Mapping

### Modern Era (2018-2025) -- Every year follows this exact pattern:

| Question | Section | Module | Typical Focus |
|----------|---------|--------|---------------|
| 1 | A | Digital Electronics | Combinational logic (Boolean algebra, K-maps, multiplexers, Q-M) |
| 2 | A | Digital Electronics | Sequential logic (FSMs, counters, flip-flops, timing) |
| 3 | B | Operating Systems | Memory management (paging, TLB, protection) OR mixed |
| 4 | B | Operating Systems | Scheduling, file systems, IPC, or access control |
| 5 | C | Software & Security Eng. | Structured question with defined parts |
| 6 | C | Software & Security Eng. | Scenario-based essay/discussion |
| 7 | D | Discrete Mathematics | Number theory (GCD, modular arithmetic) |
| 8 | D | Discrete Mathematics | Proofs (induction, sets, functions) |
| 9 | D | Discrete Mathematics | More proofs (relations, functions, cardinality) |
| 10 | D | Discrete Mathematics | Formal languages (DFAs, NFAs, regular languages) |

### Old Era (2010-2017) -- Structure varied more:

| Year | Q1 | Q2 | Q3 | Q4 | Q5 | Q6 | Q7 | Q8 | Q9 | Q10 |
|------|----|----|----|----|----|----|----|----|----|----|
| 2010 | DE-comb | DE-seq | OS-sched | OS-proc/IO | DM-sets | DM-preorders | Ethics | Prob | RLFA | -- |
| 2011 | DE-comb | DE-seq | OS-protect | OS-mem | DM-mono | DM-down-closed | Prob | RLFA | SWDesign | -- |
| 2012 | DE-seq | DE-MOSFET | OS-ctx | OS-filesys | DM-relcomp | DM-ruleinduct | Prob | RLFA | SWDesign | -- |
| 2013 | DE-comb | DE-FSM | OS-sched | OS-VM | DM-card | DM-inductrel | Prob | RLFA | SWDesign | -- |
| 2014 | DE-comb | DE-seq | OS-protect | OS-IO | SWDesign | SWDesign | DM-mod | DM-sets | DM-ruleinduct | DM-automata |
| 2015 | DE-comb | DE-MOSFET | OS-AC | OS-paging | SWDesign | SWDesign | DM-GCD | DM-Fermat | DM-GCD | DM-automata |
| 2016 | DE-comb | DE-seq | OS-sched | OS-filesys | SWDesign | SWDesign | DM-mod | DM-numthy | DM-GCD | DM-automata |
| 2017 | DE-comb | DE-seq | OS-sched | OS-VM | SSE-protocol | SSE-depend | DM-GCD | DM-CD | DM-rec | DM-automata |

Key: DE=Digital Electronics, OS=Operating Systems, DM=Discrete Mathematics, SSE=Software & Security Engineering, SWDesign=Software Design, Prob=Probability, RLFA=Regular Languages & Finite Automata, Ethics=Professional Practice and Ethics

---

*This specification was compiled from all 16 Paper 2 exams (2010-2025). It merges the old-era (2010-2017) and new-era (2018-2025) specifications into a single comprehensive document. Last updated: March 2026.*
