# Cambridge Computer Science Tripos -- Paper 3 Comprehensive Specification (2010--2025)

This document is an exhaustive analysis of every question that has appeared on Paper 3 of the Cambridge Computer Science Tripos from 2010 to 2025 inclusive (16 years). It is intended as a definitive exam-preparation resource.

---

## IMPORTANT: Paper 3 Restructuring in 2017

**Paper 3 was completely restructured between 2016 and 2017.** The 2010--2016 papers were Part IB exams covering entirely different modules (Algorithms II, Compiler Construction, Concepts in Programming Languages, Programming in C and C++, Prolog, Further Java, Software Engineering). These modules are **irrelevant** to the current Paper 3 format.

From 2017 onwards, Paper 3 uses the current format: **Databases, Introduction to Graphics, Interaction Design, and Machine Learning and Real-world Data**. The detailed analysis in this document focuses on the **9 years of the current format (2017--2025)**.

A brief historical summary of the old format (2010--2016) is included in [Section 9](#9-historical-context-paper-3-before-2017-2010-2016) for context.

---

## TABLE OF CONTENTS

1. [Paper Structure and Format](#1-paper-structure-and-format)
2. [Summary of All Topics Across All Years (2017--2025)](#2-summary-of-all-topics-across-all-years-2017-2025)
3. [Frequency Analysis (2017--2025)](#3-frequency-analysis-2017-2025)
4. [Year-by-Year Breakdown (2017--2025)](#4-year-by-year-breakdown-2017-2025)
5. [Detailed Subtopic Breakdown by Major Topic Area](#5-detailed-subtopic-breakdown-by-major-topic-area)
6. [Common Question Patterns and Styles](#6-common-question-patterns-and-styles)
7. [Trend Analysis -- Topics Increasing or Decreasing Over Time](#7-trend-analysis----topics-increasing-or-decreasing-over-time)
8. [Must-Know List](#8-must-know-list)
9. [Historical Context: Paper 3 Before 2017 (2010--2016)](#9-historical-context-paper-3-before-2017-2010-2016)

---

## 1. Paper Structure and Format

### Current format (2017--2025)

#### Exam logistics
- **Duration**: 3 hours (1.30--4.30 in earlier years; shifted to 09:00--12:00 or 13:30--16:30 in later years)
- **Total questions on paper**: 9 (Questions 1--9)
- **Questions to answer**: 5 (one from each of Sections A, B, C, plus two from Section D)
- **Each question**: 20 marks total

#### Section allocation (consistent every year since 2017)
| Section | Questions | Course / Module | Choose |
|---------|-----------|----------------|--------|
| A | 1, 2 | Databases | 1 of 2 |
| B | 3, 4 | Introduction to Graphics | 1 of 2 |
| C | 5, 6 | Interaction Design | 1 of 2 |
| D | 7, 8, 9 | Machine Learning and Real-world Data | 2 of 3 |

#### Administrative note on Tripos level
- 2017--2021: labelled "Part IA 75%, Part IB 50%" (CST0+CST1)
- 2022--2025: labelled "Part IA" only (CST0), reflecting a curriculum restructure. The content and structure of the paper remain essentially the same.

### Old format (2010--2016)
- **Duration**: 3 hours (1.30--4.30)
- **Questions on paper**: 9 (numbered 1--9)
- **Questions to answer**: 5
- **No section structure** -- students could choose any 5 of 9
- **Modules covered**: Algorithms II, Compiler Construction, Concepts in Programming Languages, Programming in C and C++, Prolog, Further Java, Software Engineering
- These modules are **entirely different** from the current Paper 3 content. See [Section 9](#9-historical-context-paper-3-before-2017-2010-2016) for details.

---

## 2. Summary of All Topics Across All Years (2017--2025)

### A. Databases (Section A -- every year, 2 questions)
- SQL query writing (SELECT, JOIN, GROUP BY, HAVING, subqueries, views, DISTINCT, aggregation)
- Entity-Relationship (E/R) modelling and diagrams
- Relational schema design (keys, foreign keys, referential integrity)
- Relationship cardinality (one-to-many, many-to-many, one-to-one)
- Redundancy, normalisation, and consistency
- Relational algebra (union, intersection, join, project, select)
- Three-valued logic / NULL handling
- Transitive closure and recursive queries
- Indexing and query performance
- Distributed databases / eventual consistency / CAP theorem
- Non-relational models (XML/JSON documents, graph databases)
- Data modelling trade-offs (is_a hierarchies, schema rearrangement)
- Relational vs JSON representation comparison

### B. Introduction to Graphics (Section B -- every year, 2 questions)
- Ray tracing (sphere intersection, cone intersection, ray equation, recursive ray tracing)
- Phong reflection/shading model (ambient, diffuse, specular terms; parameters)
- Gouraud vs Phong shading comparison
- Geometric transformations (translation, rotation, scaling, projection; homogeneous coordinates; transformation matrices)
- Colour spaces (RGB, HLS, CIE L*a*b*, CIE XYZ, ITU-R BT.709, ITU-R BT.2020)
- Gamma correction / display encoding / tone mapping
- Texture mapping (mipmaps, interpolation, UV coordinates, fragment vs. vertex shaders)
- OpenGL rendering pipeline (vertex shaders, fragment shaders, GLSL, Z-buffer, rasterization)
- Aliasing (spatial, temporal) and anti-aliasing (super-sampling, distributed ray tracing)
- Triangle meshes and barycentric coordinates
- Scene graphs and hierarchical modelling
- Shadow rendering (shadow rays, shadow maps, soft shadows)
- Colour management (colour matching functions, metamers, display primaries, colour gamuts)
- Image storage (pixel order, interleaved vs. planar, row-major vs. column-major)
- Pinhole camera model
- Augmented/virtual reality rendering considerations
- Normal transformations under geometric transforms
- Display technologies (LCD, electrophoretic/e-paper)

### C. Interaction Design (Section C -- every year, 2 questions)
- Heuristic Evaluation (Nielsen's 10 heuristics; applying to real interfaces)
- Cognitive Walkthrough
- Requirements gathering (functional, non-functional, data requirements)
- Stakeholder analysis (CUSTOM analysis)
- Prototyping (low-fidelity, high-fidelity, Wizard-of-Oz)
- Gestalt principles (proximity, similarity, closure, continuity, figure-ground, common fate)
- Fitts' Law and Hick's Law
- GOMS / KLM analysis
- User-centred design process (iterative design)
- Data gathering techniques (interviews, questionnaires, observation, focus groups)
- Task analysis and task models
- Card sorting and similarity analysis
- Information architecture
- Human memory and attention in design
- User personas
- Design principles (product-specific)
- Usability vs. security/privacy trade-offs
- Mobile vs. desktop design considerations
- Winograd's interaction spaces
- Principles of good design (balancing automated and human control)

### D. Machine Learning and Real-world Data (Section D -- every year, 3 questions)
- Naive Bayes classification (formulae, parameter estimation, smoothing, MLE)
- Hidden Markov Models (HMMs) (definition, transition/emission matrices, Viterbi algorithm, assumptions, shortcomings)
- Evaluation metrics (accuracy, precision, recall, F-measure, confusion matrices)
- Statistical significance testing (sign test, null hypothesis, p-values)
- Social network analysis (betweenness centrality, diameter, clustering coefficient, local bridges, strong connectivity, degree, Newman-Girvan method)
- Text classification (types/tokens, Zipf's law, bag-of-words, feature extraction)
- Inter-annotator agreement (Kappa, Fleiss' Kappa, raw agreement, chance correction)
- Cross-validation and train/test splits
- Feature engineering and feature selection
- Bias in classifiers and fairness
- Language change and classifier robustness
- Lexicon-based approaches (sentiment lexicon)
- Clustering (unsupervised grouping of data)
- Data sparsity and smoothing

---

## 3. Frequency Analysis (2017--2025)

All frequency counts in this section are out of **9 years** (2017--2025 inclusive).

### 3.1 Course-level frequency (all appear every year -- 9/9)

| Course | Appearances | Notes |
|--------|-------------|-------|
| Databases | 9/9 | Always Questions 1 and 2 |
| Introduction to Graphics | 9/9 | Always Questions 3 and 4 |
| Interaction Design | 9/9 | Always Questions 5 and 6 |
| Machine Learning and Real-world Data | 9/9 | Always Questions 7, 8, and 9 |

### 3.2 Subtopic frequency within Databases

| Subtopic | Years appeared | Count |
|----------|--------------|-------|
| SQL query writing | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 9/9 |
| E/R modelling / diagrams | 2017, 2019, 2021, 2022, 2023, 2024, 2025 | 7/9 |
| Keys, foreign keys, referential integrity | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 9/9 |
| Relationship cardinality | 2017, 2019, 2021, 2022 | 4/9 |
| Redundancy / normalisation / consistency | 2018, 2019, 2021 | 3/9 |
| Indexing / query performance | 2018 | 1/9 |
| Relational algebra | 2023, 2024, 2025 | 3/9 |
| Three-valued logic / NULLs | 2017, 2018, 2025 | 3/9 |
| Transitive closure / recursive queries | 2018 | 1/9 |
| Views in SQL | 2019 | 1/9 |
| SELECT vs. SELECT DISTINCT semantics | 2020 | 1/9 |
| Distributed databases / eventual consistency | 2023 | 1/9 |
| CAP theorem | 2024 | 1/9 |
| XML / document databases | 2023 | 1/9 |
| Graph databases | 2023, 2025 | 2/9 |
| JSON in rDBMS / relational vs JSON | 2017, 2025 | 2/9 |
| is_a hierarchies in relational modelling | 2024 | 1/9 |
| Schema rearrangement / functional dependencies | 2024 | 1/9 |
| Outer joins (left/right) | 2025 | 1/9 |
| Sets vs. lists in relational model | 2025 | 1/9 |
| GROUP BY semantics and reduction operators | 2023 | 1/9 |
| Join associativity / query optimisation | 2023 | 1/9 |
| Candidate keys / primary key selection | 2023 | 1/9 |

### 3.3 Subtopic frequency within Introduction to Graphics

| Subtopic | Years appeared | Count |
|----------|--------------|-------|
| Phong reflection model | 2020, 2023, 2025 | 3/9 |
| Gouraud vs Phong shading | 2017 | 1/9 |
| Ray tracing (general) | 2018, 2022, 2025 | 3/9 |
| Geometric transformations (matrices) | 2019, 2021, 2022, 2025 | 4/9 |
| Colour spaces and colour management | 2019, 2020, 2022, 2023, 2024 | 5/9 |
| Gamma correction / display encoding / tone mapping | 2019, 2020, 2022, 2023 | 4/9 |
| Texture mapping (mipmaps, interpolation, UV) | 2018, 2022 | 2/9 |
| OpenGL pipeline / shaders (GLSL) | 2017, 2018, 2022, 2025 | 4/9 |
| Aliasing and anti-aliasing | 2018 | 1/9 |
| Triangle meshes / barycentric coordinates | 2021, 2025 | 2/9 |
| Scene graphs / hierarchical modelling | 2021 | 1/9 |
| Shadow rendering (shadow rays, shadow maps) | 2023, 2025 | 2/9 |
| Z-buffer | 2021, 2025 | 2/9 |
| Ray-surface intersection (sphere, cone, plane) | 2018, 2022 | 2/9 |
| Image storage / pixel formats | 2023 | 1/9 |
| Colour matching functions / metamers | 2020, 2024 | 2/9 |
| Glare simulation / HDR | 2020 | 1/9 |
| Pinhole camera model | 2025 | 1/9 |
| AR/VR rendering pipeline | 2024 | 1/9 |
| View matrices (stereo rendering) | 2024 | 1/9 |
| Normal transformation | 2025 | 1/9 |
| Distributed ray tracing | 2018 | 1/9 |
| Rendering artifacts (Moire, Z-fighting) | 2022 | 1/9 |
| Microfacet model / BRDF concepts | 2020 | 1/9 |
| Spherical coordinates / random point generation | 2021 | 1/9 |
| Display technologies (LCD, e-paper) | 2017 | 1/9 |

### 3.4 Subtopic frequency within Interaction Design

| Subtopic | Years appeared | Count |
|----------|--------------|-------|
| Heuristic Evaluation (Nielsen's heuristics) | 2017, 2018, 2019, 2021, 2024, 2025 | 6/9 |
| Cognitive Walkthrough | 2020, 2021, 2022, 2025 | 4/9 |
| Requirements analysis (functional/non-functional/data) | 2017, 2018, 2021, 2022, 2023, 2024, 2025 | 7/9 |
| Stakeholder analysis / CUSTOM | 2018, 2020, 2022, 2023, 2024 | 5/9 |
| Prototyping (lo-fi, hi-fi, Wizard-of-Oz) | 2018, 2021, 2023 | 3/9 |
| Gestalt principles | 2017, 2019, 2020, 2024 | 4/9 |
| Fitts' Law / Hick's Law | 2018 | 1/9 |
| GOMS / KLM analysis | 2018 | 1/9 |
| Iterative user-centred design | 2019, 2021 | 2/9 |
| Data gathering techniques | 2019, 2020, 2022, 2023 | 4/9 |
| Card sorting / similarity analysis | 2019 | 1/9 |
| Task analysis / task models | 2017, 2020 | 2/9 |
| Information architecture | 2023, 2025 | 2/9 |
| Human memory in design | 2023, 2025 | 2/9 |
| Human attention in design | 2023, 2025 | 2/9 |
| User personas | 2024 | 1/9 |
| Design principles (product-specific) | 2017, 2022, 2023, 2024, 2025 | 5/9 |
| Usability vs. security/privacy | 2022 | 1/9 |
| Mobile vs. desktop design | 2022 | 1/9 |
| Interviews / qualitative data analysis | 2024 | 1/9 |
| App design from scratch (open-ended design) | 2021, 2023, 2024, 2025 | 4/9 |
| Winograd's interaction spaces | 2017 | 1/9 |

### 3.5 Subtopic frequency within Machine Learning and Real-world Data

| Subtopic | Years appeared | Count |
|----------|--------------|-------|
| Naive Bayes classifier | 2017, 2018, 2020, 2021, 2022, 2023, 2024, 2025 | 8/9 |
| Hidden Markov Models (HMMs) | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024 | 8/9 |
| Viterbi algorithm | 2019, 2021, 2022, 2023, 2024 | 5/9 |
| Evaluation metrics (accuracy, precision, recall, F1) | 2017, 2019, 2021, 2022, 2025 | 5/9 |
| Sign test / significance testing | 2019, 2022 | 2/9 |
| Social network analysis / graph metrics | 2017, 2018, 2020, 2021, 2025 | 5/9 |
| Betweenness centrality | 2017, 2018, 2020, 2021, 2025 | 5/9 |
| Graph diameter | 2018, 2020, 2025 | 3/9 |
| Clustering coefficient | 2017, 2025 | 2/9 |
| Local bridges | 2018, 2020 | 2/9 |
| Newman-Girvan clustering | 2018, 2025 | 2/9 |
| Strong connectivity (directed graphs) | 2021, 2025 | 2/9 |
| Text classification / NLP features | 2019, 2021, 2022, 2025 | 4/9 |
| Types and tokens / Zipf's law | 2019 | 1/9 |
| Inter-annotator agreement (Kappa / Fleiss' Kappa) | 2017, 2023, 2025 | 3/9 |
| Train/test splits / cross-validation | 2018, 2020, 2022, 2023, 2024 | 5/9 |
| Feature engineering / selection | 2020, 2022 | 2/9 |
| Smoothing (Laplace / add-one) | 2017, 2019, 2024, 2025 | 4/9 |
| Bias / fairness in classifiers | 2024 | 1/9 |
| Language change and classifier drift | 2021 | 1/9 |
| Lexicon-based classification | 2017, 2021, 2025 | 3/9 |
| HMM assumptions and limitations | 2019, 2020, 2022, 2023, 2024 | 5/9 |
| Parameter estimation (MLE) | 2019, 2020, 2021, 2022, 2023, 2024, 2025 | 7/9 |
| Transition and emission probability tables | 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024 | 8/9 |
| Image classification (bag of pixels/features) | 2020 | 1/9 |
| Clustering (unsupervised) | 2024 | 1/9 |
| Citation networks / similarity visualisation | 2023 | 1/9 |
| In-degree / out-degree (directed graphs) | 2021 | 1/9 |
| Sentiment lexicon | 2017 | 1/9 |
| Data sparsity | 2017 | 1/9 |
| Degree (undirected) | 2017, 2025 | 2/9 |

---

## 4. Year-by-Year Breakdown (2017--2025)

### 2017 Paper 3 (Transition Year -- Part IA)

**Section A -- Databases**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 1 | Databases (E/R + schema) | ER diagram to relational schema; relationship cardinality (1:1, 1:N, M:N); foreign key embedding; derived relationships via SQL joins | E/R design, SQL writing |
| 2 | Databases (data representation) | Single table with NULLs; JSON objects by sid; JSON objects by tid; comparing relational vs JSON representations | Data modelling, comparison |

**Section B -- Introduction to Graphics**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 3 | Display technologies | LCD principles; electrophoretic (e-paper) principles; comparison; colour display | Explanation, comparison |
| 4 | Shading and rendering | Gouraud vs Phong shading interpolation; quality/cost trade-offs; artefacts; vertex/fragment shader implementation in OpenGL | Explanation, reasoning |

**Section C -- Interaction Design**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 5 | Design principles + task models | Principles of good design (balance automated and human control); Winograd's 5 interaction spaces; task model for GestureDriver; task analysis benefits | Explanation, applied analysis |
| 6 | Requirements + evaluation | Requirements gathering problems and solutions; Gestalt principles applied to Twitter UI; heuristic evaluation of music player | Explanation, applied evaluation |

**Section D -- ML and Real-world Data**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 7 | Sentiment classification | Fleiss' Kappa calculation; sentiment lexicon classification; evaluation metrics (precision, recall); Naive Bayes from lexicon labels | Calculation, explanation, application |
| 8 | Social network analysis | Degree, clustering coefficient, betweenness centrality; network modifications; multiple shortest paths; exponential number of shortest paths | Calculation, explanation, reasoning |
| 9 | Hidden Markov Models | HMM for name recognition; transition/emission probabilities; probability calculations; data sparsity and smoothing | Modelling, calculation, critique |

---

### 2018 Paper 3

**Section A -- Databases**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 1 | Databases (theory + SQL) | Redundant data (definition, pros, cons); indexing for joins; three-valued logic (NULL in Boolean); SQL for 3-hop paths; transitive closure and why it is hard in SQL | Explanation, SQL writing, reasoning |
| 2 | Databases (SQL + schema) | Movie database schema; role in composite key interpretation; schema redesign trade-offs; SQL with NOT EXISTS (movies with no genre); SQL with JOIN (actors in Drama); SQL for movies with exactly one genre | SQL writing, schema reasoning |

**Section B -- Introduction to Graphics**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 3 | Ray tracing | Mathematics of ray-sphere intersection; ray equation; lighting models (diffuse, specular, ambient); refraction and mirrored materials; spatial and temporal aliasing; super-sampling; distributed ray tracing | Explanation, mathematical derivation |
| 4 | Texture mapping | Mipmapping (multiple texels per pixel); bilinear/nearest-neighbour interpolation; cylindrical panorama texture mapping (formula derivation); fragment vs. vertex shader for non-linear mapping | Explanation, formula derivation, design reasoning |

**Section C -- Interaction Design**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 5 | Requirements + HE + GOMS | Functional, non-functional, data requirements for Weather App; Heuristic Evaluation of an Order Search page (identify violations, severity); GOMS analysis and KLM description; limitations of GOMS | Explanation, applied evaluation, critique |
| 6 | Stakeholders + prototyping + Fitts'/Hick's | CUSTOM stakeholder analysis (4 types with examples); Lo-Fi prototyping and Wizard-of-Oz; advantages of Lo-Fi over Hi-Fi; Hick's Law and Fitts' Law applied to compare two Weather App layouts | Explanation, comparative analysis |

**Section D -- ML and Real-world Data**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 7 | Naive Bayes classification | Two approaches to Naive Bayes for land-use classification; parameter estimation; train/test methodology; incorporating external catalogue data; evaluation of revised method | Explanation, formula derivation, experimental design |
| 8 | Hidden Markov Models | HMM for home/away sports prediction; HMM parameters; probability calculation; extending HMM with opponent data; predicting future results | Modelling, calculation, critique |
| 9 | Social network analysis | Graph diameter; local bridges; betweenness centrality of central node (calculation); Newman-Girvan clustering; real-world graph example | Calculation, explanation, application |

---

### 2019 Paper 3

**Section A -- Databases**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 1 | Databases (SQL + schema) | Foreign key meaning; data redundancy problems; SQL for genre pairs with counts (no duplicates); Bacon number = 2 query; simplifying with views | Explanation, SQL writing |
| 2 | Databases (E/R modelling) | Meta-ER model; defining relationships (EntityHasAttribute, RelationshipHasAttribute, RelationshipRelatesEntity) with cardinalities; relationship attributes; relational implementation; complex SQL query across the model | E/R design, SQL writing, reasoning |

**Section B -- Introduction to Graphics**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 3 | Geometric transformations | Identifying transformation types from 4x4 matrices (rotation, scaling, translation, projection); composite transformations for repositioning a cone | Matrix identification, mathematical derivation |
| 4 | Colour spaces | RGB vs. HLS vs. CIE L*a*b* (applications, comparison); scene-referred to display-encoded colour transformation; colour space conversion with gamma (ITU-R 2020 to ITU-R 709) | Explanation, formula derivation |

**Section C -- Interaction Design**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 5 | User-centred design + HE + card sorting | Iterative user-centred design process; applying Nielsen's heuristics to a retail website; combining/reducing heuristics trade-offs; card sorting and similarity analysis (calculation) | Explanation, applied evaluation, calculation |
| 6 | Data gathering + CW vs. HE + Gestalt | Primary stakeholder description; data gathering techniques (3 methods); Cognitive Walkthrough vs. Heuristic Evaluation (criteria for choosing); Gestalt theory (identifying principles in interface screenshots) | Explanation, comparative analysis, applied analysis |

**Section D -- ML and Real-world Data**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 7 | Significance testing | Accuracy metric (formula and calculation); sign test at alpha=0.05; one-sided vs. two-sided tests; permutation/randomisation test design; effect of ties on sign test and randomisation test | Calculation, explanation, experimental design |
| 8 | Hidden Markov Models | HMM for crop prediction; Viterbi algorithm simulation (step-by-step calculation); HMM assumptions and their validity; effect of increasing HMM order; smoothing vs. not smoothing | Modelling, calculation, critique |
| 9 | Text classification / NLP | Types vs. tokens; frequency distribution (Zipf's law); vocabulary size estimation; Naive Bayes for authorship attribution (MLE); type/token ratio effects; authorship dispute resolution | Explanation, formula derivation, application |

---

### 2020 Paper 3

**Section A -- Databases**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 1 | Databases (SQL + joins) | SQL for joining through intermediate tables; SELECT vs. SELECT DISTINCT; comparing query result sizes; counting paths through an intermediate node | SQL writing, reasoning |
| 2 | Databases (SQL + schema reasoning) | Key meaning (attribute C in composite key); SQL for unrelated records (NOT EXISTS); analysing two queries (with/without DISTINCT) under various WHERE clauses; reasoning about data properties from query equivalence | SQL writing, deep reasoning |

**Section B -- Introduction to Graphics**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 3 | Colour science | Scene-referred vs. display-referred colours; display encoding for standard vs. HDR; glare simulation; gamma encoding formula; metamers and cone response functions | Explanation, formula derivation |
| 4 | Phong reflection model | Phong equation (draw diagram with vectors); diffuse, specular, ambient terms; dot product physical meaning; microfacet distribution; vector algebra for reflected ray intersection | Explanation, diagram, calculation |

**Section C -- Interaction Design**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 5 | CUSTOM + task analysis + evaluation | CUSTOM stakeholder analysis; limitations of task analysis; evaluating findings from questionnaires/observations/logs; comparing HE and CW for a novel system (colour-to-sound for visually impaired) | Explanation, critical evaluation |
| 6 | Task models + data gathering + Gestalt | Primary stakeholders and task justification; task model sketch; data collection techniques for a novel system; Gestalt theory (6 principles applied to a webpage) | Explanation, design, applied analysis |

**Section D -- ML and Real-world Data**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 7 | Naive Bayes + image classification | Naive Bayes with bag-of-pixels; training material and parameter estimation; feature preprocessing; higher-level feature design; combining pixel and holistic features | Explanation, formula, experimental design |
| 8 | Hidden Markov Models | HMM for crop/cultivation; defining components with equations; HMM assumptions in context; probability queries; naming the four HMM problems (learning, evaluation, decoding, labelled learning) | Modelling, calculation, explanation |
| 9 | Social network analysis | Grid graph; shortest path definition and counting; graph diameter; betweenness centrality (definition, minimum node); bridges and local bridges; real-world network comparison | Definition, calculation, reasoning |

---

### 2021 Paper 3

**Section A -- Databases**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 1 | Databases (schema + SQL) | Library database; SQL for consistency checking (comparing redundant columns); E/R redesign (Copy_Of entity); relational implementation options; SQL to reconstruct original table from redesigned schema | SQL writing, E/R design, schema reasoning |
| 2 | Databases (SQL debugging) | Movie database; analysing SQL queries and their conclusions; identifying logical errors in queries; correcting SQL queries; understanding COUNT, JOIN, GROUP BY interactions | SQL analysis, debugging, reasoning |

**Section B -- Introduction to Graphics**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 3 | Triangle meshes | Triangle index table; pseudocode for barycentric coordinate lookup; handling overlapping triangles without Z-buffer; linear interpolation of attributes | Pseudocode writing, mathematical derivation |
| 4 | Scene graphs + transformations | Scene graph for SARS-CoV-2 model; transformation matrices for hierarchical object; spherical coordinate generation (even distribution, minimum spacing) | Design, mathematical derivation, pseudocode |

**Section C -- Interaction Design**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 5 | Requirements + prototyping + HE | Designing a timepiece; functional and non-functional requirements; lo-fi prototype sketching (two alternatives); Heuristic Evaluation of own prototypes | Design task, applied evaluation |
| 6 | Cognitive Walkthrough | Weather app CW for 5 tasks (view details, add event, view forecast, change units, modify volume); redesign suggestions from CW; data gathering techniques for iteration | Applied CW (extensive), design critique |

**Section D -- ML and Real-world Data**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 7 | Social network analysis (directed) | Betweenness centrality (directed graph); directed vs. undirected comparison; general statements about centrality in directed vs. undirected; in-degree/out-degree meaning; strong connectivity | Calculation, proof/counterexample, reasoning |
| 8 | Hidden Markov Models | HMM for COVID policy levels; constructing transition probability table; Viterbi algorithm for most likely policy sequence; HMM limitations for epidemic modelling | Modelling, calculation, critique |
| 9 | Naive Bayes + text classification | Naive Bayes for cyberbullying detection; precision vs. recall vs. accuracy; inter-annotator agreement; adapting to policy changes (dev corpus); language change and lexicon-based robustness | Explanation, application, experimental design |

---

### 2022 Paper 3

**Section A -- Databases**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 1 | Databases (SQL -- IMDb) | SQL for counting romantic comedies; co-actor query (symmetric table); complex multi-join for 3-actor chain across 2 movies with exclusion conditions | SQL writing (increasingly complex) |
| 2 | Databases (E/R + SQL) | Comparing two E/R models (M1 vs. M2 for supervision system); implementing M2 in relational DB with cardinalities; SQL with LEFT JOIN (NULL for missing groups) | E/R evaluation, schema design, SQL writing |

**Section B -- Introduction to Graphics**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 3 | Ray tracing (cone) | Ray-cone intersection (base and sides); surface normal of cone; transforming ray for rotated/translated cone | Mathematical derivation |
| 4 | OpenGL + colour | Identifying rendering artifacts (Moire, Z-fighting); GLSL shader modification (checkerboard pattern); colour space conversion (display primaries to native colour space with gamma) | Identification, code writing, formula derivation |

**Section C -- Interaction Design**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 5 | Dashboard design + CW + mobile | Gestalt principles in dashboard design; Cognitive Walkthrough instruction sheet writing; mobile vs. desktop redesign considerations | Applied analysis, instruction writing, design |
| 6 | COVID app design | User research methods; stakeholder and requirements analysis; design principles; usability vs. security/privacy trade-off | Design process, reasoning |

**Section D -- ML and Real-world Data**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 7 | Evaluation metrics + significance testing | Fraud detection: FN, TN, FP, TP calculation; accuracy, precision, recall; sign test procedure; comparing systems on different metrics | Calculation, explanation, experimental design |
| 8 | Hidden Markov Models | COVID infections HMM; parameter estimation without smoothing; HMM assumptions; Viterbi algorithm (step-by-step); shortcomings | Modelling, calculation, critique |
| 9 | Naive Bayes + text classification | Brand safety classifier; Naive Bayes equations; train/test split; feature analysis (brand-specific vs. generalisable); feature extraction improvements; post-level vs. brand-level classification | Explanation, application, experimental design |

---

### 2023 Paper 3

**Section A -- Databases**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 1 | Databases (E/R + theory) | E/R diagram for vehicles/engines; relational schema with keys; foreign keys and referential integrity; GROUP BY semantics and reduction operators; eventual consistency; graph databases | E/R design, explanation, theory |
| 2 | Databases (theory + XML) | Join associativity and performance; candidate keys vs. primary keys; XML document structure and schema validation; exporting rDBMS to XML; relational algebra project operator equivalence in document/graph DB | Explanation, reasoning, theory |

**Section B -- Introduction to Graphics**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 3 | Phong model + shadows | Phong reflection: negative dot products; shadow rays in ray tracing; soft shadows; reusable shading terms (ambient/diffuse/specular) when camera/lights move; shadow mapping (rasterization approach); shadow map artifacts | Explanation, reasoning |
| 4 | Image storage + colour | Java class for image storage (strides, pixel order); get_index/get_pixel/set_pixel implementation; region-of-interest without copy; linear vs. display-encoded storage; colour conversion with non-standard primaries and colour matching functions | Code writing, formula derivation |

**Section C -- Interaction Design**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 5 | CamCORS system evaluation | Human memory in design; human attention in design; information architecture (definition and diagram); identifying usability issues; evaluation planning (research method, data collection, analysis) | Applied analysis, evaluation planning |
| 6 | Mindfulness app design | User research methods; stakeholder analysis; requirements analysis; product-specific design principle; prototyping methods | Design process |

**Section D -- ML and Real-world Data**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 7 | Inter-annotator agreement | Raw pairwise agreement calculation; chance-corrected agreement (Kappa); partial annotation handling; crowd-sourcing problems with agreement metrics | Calculation, formula derivation, reasoning |
| 8 | Naive Bayes classification | Naive Bayes for paper routing; parameter estimation; evaluation methods; handling category changes (removal, addition, split, merge); ranking damage to classifier; citation network similarity and visualisation | Explanation, application, experimental design |
| 9 | Hidden Markov Models | HMM for inflation/interest rates; parameter estimation; Viterbi for most probable sequence; probability queries from model; shortcomings of the model | Modelling, calculation, critique |

---

### 2024 Paper 3

**Section A -- Databases**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 1 | Databases (relational algebra + E/R) | Relational union/intersection (schema requirements); min/max records for union and natural join; E/R diagram for textbooks; schema design with keys; consistency rules | Explanation, E/R design, reasoning |
| 2 | Databases (theory) | CAP theorem; reflexive relations (math vs. DB); schema rearrangement with functional dependencies; is_a hierarchy modelling (3 approaches); multi-level is_a | Explanation, theory, design |

**Section B -- Introduction to Graphics**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 3 | Colour spaces + colour management | Colour space selection for applications (picker, error metric, HDR textures); BT.709 vs. BT.2020 primaries motivation; colour management system (transformation matrix derivation for display with atypical primaries) | Explanation, mathematical derivation |
| 4 | AR headset rendering | Rendering quality improvements (6-bit dithering, low-res magnification, see-through display compositing); stereo view matrix derivation | Explanation, mathematical derivation |

**Section C -- Interaction Design**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 5 | ChatGPT Heuristic Evaluation | Stakeholder identification; Heuristic Evaluation of ChatGPT Free interface (6 screenshots); interview design for stakeholders; data analysis methodology | Applied HE, stakeholder analysis, interview design |
| 6 | Financial literacy app design | Requirements identification; app screen design; user personas; Gestalt principles applied to design | Design task, persona creation |

**Section D -- ML and Real-world Data**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 7 | Naive Bayes classification | Language school student level prediction; Naive Bayes with smoothing; probability calculation from data; feature relevance determination (two methods); clustering for class assignment | Calculation, formula, experimental design |
| 8 | Hidden Markov Models | Weather/temperature HMM; parameter estimation; prediction queries; Viterbi for most likely temperature sequence given weather; improving model with seasonal hidden states | Modelling, calculation, model improvement |
| 9 | Naive Bayes + fairness | Football academy recruitment; Naive Bayes parameter estimation; bias identification (gender, position); fairness properties; incorporating older data; trajectory modelling over time | Calculation, fairness analysis, modelling |

---

### 2025 Paper 3

**Section A -- Databases**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 1 | Databases (SQL + relational theory) | Set operations via SQL (intersection of union); lists vs. sets in relational model; rDBMS schemas for lists and sets; representing nested structures; three-valued logic; outer joins (left, equijoin definitions) | SQL writing, theory, formal definitions |
| 2 | Databases (E/R + JSON) | E/R diagram for vineyard; rDBMS schemas (hardcoded limit vs. unlimited grape types); graph database schema; comparing schema merits; JSON in rDBMS (expansion, querying) | E/R design, schema comparison, reasoning |

**Section B -- Introduction to Graphics**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 3 | Ray tracing + Phong | Pinhole camera model; ray tracing time complexity (loop analysis); shadow rays; Phong model zero conditions (specular/diffuse); specular vs. diffuse highlights; spectral rendering | Explanation, complexity analysis |
| 4 | Transformations + OpenGL pipeline | Cylinder transformation (scaling, rotation, translation); normal transformation; Z-buffer; vertex attributes vs. uniforms; barycentric coordinates in pipeline | Explanation, mathematical reasoning |

**Section C -- Interaction Design**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 5 | Career guidance app design | Requirements; app screen sketching; information architecture; Cognitive Walkthrough of own design; redesign suggestions | Design task, applied CW |
| 6 | Microsoft Teams evaluation | Heuristic Evaluation (9 usability problems mapped to heuristics); human attention in design; human memory in design; product-specific design principle; user research for adoption study | Applied HE (extensive), cognitive psychology |

**Section D -- ML and Real-world Data**

| Q | Topic | Subtopics Tested | Question Type |
|---|-------|-----------------|---------------|
| 7 | Text classification + Naive Bayes | Offensive message detection; lexicon development; lexicon-based detector design; evaluation metrics and data splits; inter-rater reliability; Naive Bayes classifier (formulae, smoothing); comparing lexicon vs. NB approaches | Explanation, formula, experimental design |
| 8 | Social network analysis | Undirected graph analysis; degree, clustering coefficient, betweenness centrality (calculation); finding clusters/cliques; finding connectors; diameter; edge modification effects on centrality; strong connectivity; Newman-Girvan algorithm | Calculation, explanation, reasoning |

---

## 5. Detailed Subtopic Breakdown by Major Topic Area

### 5.1 DATABASES -- Complete Subtopic Taxonomy

#### 5.1.1 SQL Query Writing
This is the single most-tested skill in the Databases section. The following SQL constructs have been tested:

- **Basic SELECT/FROM/WHERE**: Every year
- **JOINs (INNER, LEFT/RIGHT OUTER)**: 2017, 2018, 2019, 2020, 2021, 2022, 2025
- **GROUP BY + aggregation (COUNT, SUM)**: 2019, 2020, 2021, 2022, 2023
- **HAVING**: Implicit in several questions
- **Subqueries (nested SELECT)**: 2018, 2019, 2020, 2021
- **NOT EXISTS / NOT IN**: 2018, 2020, 2021
- **DISTINCT vs. non-DISTINCT**: 2020 (extensively tested)
- **Views (CREATE VIEW)**: 2019
- **Self-joins**: 2020, 2021, 2022
- **Complex multi-table joins (4+ tables)**: 2019, 2021, 2022
- **Derived relationships via joins**: 2017

**Common patterns**: Given a schema, write a query that returns specific information. Often involves multiple joins, sometimes subqueries, sometimes aggregation. Difficulty escalates within a question (early parts are simple, later parts require nested queries or complex reasoning).

#### 5.1.2 Entity-Relationship Modelling
- Drawing E/R diagrams from descriptions: 2017, 2019, 2023, 2024, 2025
- Determining cardinalities: 2017, 2019, 2021, 2022
- Comparing alternative E/R models: 2022
- Converting E/R to relational schema: 2017, 2019, 2021, 2022, 2023, 2024, 2025
- Relationship attributes: 2019

#### 5.1.3 Schema Design and Theory
- Primary keys, foreign keys, referential integrity: Every year
- Composite keys and their meaning: 2018, 2020
- Redundancy and consistency: 2018, 2019, 2021
- Normalisation concepts: 2024 (functional dependencies, schema rearrangement)
- is_a hierarchies: 2024
- Candidate key identification: 2023
- Foreign key embedding: 2017

#### 5.1.4 Advanced/Theoretical Topics
- Relational algebra: 2023, 2024, 2025
- Three-valued logic / NULLs: 2017, 2018, 2025
- Transitive closure: 2018
- CAP theorem: 2024
- Eventual consistency: 2023
- Graph databases: 2023, 2025
- XML documents: 2023
- JSON in rDBMS / relational vs JSON: 2017, 2025

---

### 5.2 INTRODUCTION TO GRAPHICS -- Complete Subtopic Taxonomy

#### 5.2.1 Ray Tracing
- Ray equation (O + tD): 2018, 2022
- Ray-sphere intersection: 2018
- Ray-cone intersection: 2022
- Ray-plane intersection: 2022
- Recursive ray tracing (reflection, refraction): 2018
- Shadow rays: 2023, 2025
- Distributed ray tracing: 2018
- Time complexity of ray tracing: 2025
- Pinhole camera model: 2025

#### 5.2.2 Phong Reflection Model
- Ambient, diffuse, specular terms: 2020, 2023, 2025
- Parameters (ka, kd, ks, n): 2020, 2023, 2025
- Negative dot products handling: 2023
- Specular vs. diffuse distinction: 2025
- Diagram with vectors (L, N, R, V): 2020
- Microfacet model concepts: 2020
- Gouraud vs Phong shading comparison: 2017

#### 5.2.3 Geometric Transformations
- Identifying transformation type from matrix: 2019
- Composite transformations (product of matrices): 2019, 2021, 2025
- Translation, rotation, scaling matrices: 2019, 2021, 2022, 2025
- Homogeneous coordinates: 2019
- Normal transformation under geometric transform: 2025
- Spherical coordinates: 2021

#### 5.2.4 Colour Science
- RGB, HLS, CIE L*a*b*, CIE XYZ: 2019, 2024
- ITU-R BT.709 and BT.2020: 2019, 2022, 2024
- Gamma correction formula: 2019, 2020, 2022, 2023
- Scene-referred vs. display-referred: 2019, 2020
- Tone mapping: 2020
- Colour matching functions: 2020, 2023, 2024
- Metamers: 2020, 2024
- Display primaries and colour gamuts: 2024
- Colour management system design: 2024
- HDR displays: 2020
- Spectral rendering: 2025
- Colour display principles: 2017

#### 5.2.5 Rendering Pipeline and OpenGL
- Vertex and fragment shaders: 2017, 2018, 2022
- GLSL code writing/modification: 2022
- Z-buffer: 2021, 2025
- Rasterization: 2025
- Vertex attributes vs. uniforms: 2025
- Barycentric coordinates: 2021, 2025
- Triangle meshes: 2021

#### 5.2.6 Texture Mapping
- Mipmaps: 2018
- Bilinear/nearest-neighbour interpolation: 2018
- UV coordinate computation: 2018
- Texture in fragment vs. vertex shader: 2018
- Checkerboard procedural texture: 2022

#### 5.2.7 Shadows
- Shadow rays in ray tracing: 2023, 2025
- Shadow mapping (rasterization): 2023
- Soft shadows: 2023
- Shadow map artifacts: 2023

#### 5.2.8 Display Technologies
- LCD principles: 2017
- Electrophoretic (e-paper) principles: 2017

#### 5.2.9 Other
- Scene graphs: 2021
- Image pixel storage formats: 2023
- AR/VR rendering: 2024
- Stereo view matrices: 2024
- Rendering artifacts (Moire, Z-fighting): 2022
- Aliasing and anti-aliasing: 2018
- Glare simulation: 2020

---

### 5.3 INTERACTION DESIGN -- Complete Subtopic Taxonomy

#### 5.3.1 Evaluation Methods
- **Heuristic Evaluation**: 2017 (music player), 2018 (Order Search page), 2019 (retail website), 2021 (timepiece prototypes), 2024 (ChatGPT), 2025 (Microsoft Teams -- 9 problems)
- **Cognitive Walkthrough**: 2020 (novel system comparison), 2021 (Weather App -- 5 tasks), 2022 (dashboard), 2025 (career app)
- **HE vs. CW comparison**: 2019, 2020

#### 5.3.2 Requirements Engineering
- Functional requirements: 2017, 2018, 2021, 2024, 2025
- Non-functional requirements: 2018, 2021, 2024, 2025
- Data requirements: 2018
- Requirements analysis process: 2022, 2023
- Requirements gathering problems: 2017

#### 5.3.3 Stakeholder Analysis
- CUSTOM analysis (4 stakeholder types): 2018, 2020
- General stakeholder identification: 2022, 2023, 2024

#### 5.3.4 Design Psychology
- Gestalt principles: 2017, 2019, 2020, 2024
- Fitts' Law: 2018
- Hick's Law: 2018
- GOMS / KLM: 2018
- Human memory: 2023, 2025
- Human attention: 2023, 2025

#### 5.3.5 Design Process
- Iterative user-centred design: 2019, 2021
- Prototyping (lo-fi, hi-fi): 2018, 2021, 2023
- Wizard-of-Oz: 2018
- Information architecture: 2023, 2025
- User personas: 2024
- Design principles (product-specific): 2017, 2022, 2023, 2024, 2025
- App design from scratch: 2021, 2023, 2024, 2025
- Principles of good design: 2017
- Winograd's interaction spaces: 2017

#### 5.3.6 Data Gathering
- Interviews: 2019, 2022, 2024
- Questionnaires: 2020
- Observation: 2020
- Card sorting: 2019
- Choosing appropriate methods: 2020, 2022, 2023

#### 5.3.7 Task Analysis
- Task models: 2017, 2020
- Task analysis benefits: 2017
- Limitations of task analysis: 2020

---

### 5.4 MACHINE LEARNING AND REAL-WORLD DATA -- Complete Subtopic Taxonomy

#### 5.4.1 Naive Bayes Classification
- **Bayes' formula and Naive Bayes equation**: 2017, 2018, 2020, 2021, 2022, 2023, 2024, 2025
- **Maximum Likelihood Estimation (MLE)**: 2019, 2020, 2021, 2022, 2023, 2024, 2025
- **Laplace / add-one smoothing**: 2017, 2019, 2024, 2025
- **Multinomial vs. Bernoulli model**: 2018 (two approaches)
- **Applying to text classification**: 2017, 2019, 2021, 2022, 2025
- **Applying to non-text data**: 2018, 2020, 2023, 2024
- **Feature selection / engineering**: 2020, 2022
- **Handling new/changed categories**: 2023
- **Bias and fairness**: 2024
- **Sentiment lexicon as training labels**: 2017

#### 5.4.2 Hidden Markov Models
- **HMM components (states, observations, transitions, emissions, initial probs)**: 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024
- **Parameter estimation from data**: 2017, 2019, 2020, 2021, 2022, 2023, 2024
- **Viterbi algorithm**: 2019, 2021, 2022, 2023, 2024
- **Viterbi step-by-step calculation**: 2019, 2022, 2024
- **HMM assumptions**: 2019, 2020, 2022, 2023, 2024
- **HMM shortcomings / limitations**: 2022, 2023, 2024
- **Probability queries using model**: 2017, 2018, 2023, 2024
- **Smoothing in HMMs**: 2017, 2019
- **Improving the model**: 2018, 2024
- **Data sparsity**: 2017

Application domains for HMMs across years:
- Name recognition: 2017
- Sports results (home/away): 2018
- Crop/agriculture prediction: 2019, 2020
- COVID policy levels: 2021
- COVID infection estimation: 2022
- Inflation/interest rates: 2023
- Weather/temperature: 2024

#### 5.4.3 Social Network Analysis
- **Betweenness centrality**: 2017, 2018, 2020, 2021, 2025
- **Graph diameter**: 2018, 2020, 2025
- **Local bridges**: 2018, 2020
- **Bridges**: 2020
- **Newman-Girvan method**: 2018, 2025
- **Shortest paths**: 2020
- **Degree (in-degree, out-degree, undirected)**: 2017, 2021, 2025
- **Strong connectivity**: 2021, 2025
- **Clustering coefficient**: 2017, 2025
- **Directed vs. undirected graph comparison**: 2021
- **Multiple shortest paths / exponential paths**: 2017
- **Edge modification effects on centrality**: 2025

#### 5.4.4 Evaluation and Experimental Design
- **Accuracy, precision, recall, F-measure**: 2017, 2019, 2021, 2022, 2025
- **Sign test**: 2019, 2022
- **Null hypothesis**: 2019, 2022
- **Train/test splitting**: 2018, 2022, 2023, 2024
- **Cross-validation**: 2018
- **Permutation/randomisation test**: 2019
- **Inter-annotator agreement / Kappa / Fleiss' Kappa**: 2017, 2021, 2023, 2025
- **Development corpus**: 2021

#### 5.4.5 Text / NLP Specific
- **Bag-of-words representation**: 2021, 2022, 2025
- **Types and tokens**: 2019
- **Zipf's law**: 2019
- **Lexicon-based classification**: 2017, 2021, 2025
- **Language change effects**: 2021
- **Feature extraction for text**: 2022, 2025
- **Sentiment lexicon**: 2017

---

## 6. Common Question Patterns and Styles

### 6.1 Databases Patterns
1. **"Given this schema, write SQL"**: The dominant pattern. Typically 3--4 SQL queries of escalating difficulty. Appears every year.
2. **"Design an E/R model and convert to relational"**: Appears 7/9 years. Usually involves drawing a diagram, then implementing it as tables.
3. **"Analyse/critique a query or conclusion"**: 2021 uniquely presented SQL queries with incorrect conclusions and asked students to identify the errors.
4. **"Explain a theoretical concept"**: CAP theorem, eventual consistency, relational algebra -- more common from 2023 onwards.
5. **"Schema design trade-offs"**: Compare two approaches, discuss pros/cons.
6. **"Compare data representations"**: 2017 compared relational vs JSON representations of the same data.

### 6.2 Graphics Patterns
1. **"Derive the mathematics"**: Ray-surface intersection equations, transformation matrices, colour conversion formulae. Pure mathematical derivation.
2. **"Write pseudocode or shader code"**: 2017 (shader implementation), 2021 (barycentric lookup), 2022 (GLSL checkerboard), 2023 (Java image class).
3. **"Explain the concepts behind X"**: Phong model, aliasing, colour spaces, display technologies. Requires clear conceptual understanding.
4. **"Identify and explain artifacts"**: 2022 (rendering artifacts from screenshots).
5. **"Design a rendering approach"**: 2024 (AR headset pipeline).
6. **"Compare two techniques"**: 2017 (Gouraud vs Phong shading, LCD vs e-paper).

### 6.3 Interaction Design Patterns
1. **"Apply Heuristic Evaluation to this interface"**: Given screenshots, identify violated heuristics with justification. Extremely common (6/9 years).
2. **"Conduct a Cognitive Walkthrough"**: Given a task and screenshots, walk through the steps and identify usability issues. (4/9 years).
3. **"Design an app from scratch"**: Given a scenario, produce requirements, sketches, and evaluate. Increasingly common (4/9 years from 2021 onwards).
4. **"What data gathering methods would you use?"**: Choose and justify methods for a given context. (4/9 years).
5. **"Apply Gestalt principles"**: Identify principles in a given interface. (4/9 years).
6. **"Identify stakeholders"**: CUSTOM or general stakeholder analysis. (5/9 years).
7. **"Discuss design principles"**: Including Winograd's interaction spaces (2017) and product-specific principles (2022--2025).

### 6.4 ML and Real-world Data Patterns
1. **"Set up a Naive Bayes classifier for this task"**: Give the formula, estimate parameters from data, classify a new instance. The single most common ML question pattern (8/9 years).
2. **"Define and estimate an HMM"**: Specify states, observations, transition/emission matrices; estimate from data. (8/9 years).
3. **"Apply the Viterbi algorithm"**: Step-by-step calculation showing intermediate values. (5/9 years).
4. **"Analyse a social network"**: Given a graph, calculate centrality, diameter, identify bridges, apply clustering. (5/9 years).
5. **"Discuss evaluation methodology"**: How to split data, what metrics to use, how to test significance. (5/9 years).
6. **"Critique the model"**: What assumptions does it make? Are they valid? What are the shortcomings? (Every HMM question).
7. **"Calculate inter-annotator agreement"**: Raw agreement and Kappa. (3/9 years, including Fleiss' Kappa in 2017).

### 6.5 Question Type Distribution

| Type | Frequency |
|------|-----------|
| SQL/code writing | Very High (every year, multiple questions) |
| Explanation/definition | Very High (every question has some) |
| Mathematical derivation/formula | High (graphics, ML) |
| Applied evaluation (HE, CW) | High (interaction design) |
| Calculation from data | High (ML -- parameter estimation, Viterbi) |
| Design (E/R diagram, app sketch, prototype) | High |
| Reasoning/critique | Medium-High (especially "what are the limitations?") |
| Pseudocode writing | Low (2017, 2021, 2023) |
| Proof/counterexample | Low (2021 Q7 -- directed/undirected centrality statements) |
| Comparison of approaches/techniques | Medium (2017 added several comparison-type questions) |

---

## 7. Trend Analysis -- Topics Increasing or Decreasing Over Time

### 7.1 Databases Trends
- **SQL query writing**: Constant throughout. Always the core skill tested.
- **E/R modelling**: Consistent but question style varies. Earlier years gave schemas and asked queries; later years (2022--2025) more often ask students to design schemas from descriptions.
- **Theory topics (relational algebra, CAP, eventual consistency, graph databases, XML, JSON)**: Clearly INCREASING from 2023 onwards. Before 2023, databases questions were almost entirely practical SQL and schema. From 2023, there is a significant shift toward theoretical and alternative-database concepts. Note that JSON/relational comparison appeared in 2017 but then did not recur until 2025.
- **Indexing, redundancy**: DECREASING. Tested in 2018--2019 but not recently.
- **NULL handling**: Appeared in 2017 and 2018, then not until 2025. Sporadic.

### 7.2 Graphics Trends
- **Ray tracing**: Periodic -- appears every 2--3 years (2018, 2022, 2025).
- **Colour science / colour spaces**: INCREASING. Absent in 2017--2018, then appears consistently from 2019 to 2024.
- **Geometric transformations**: Stable -- appears roughly every other year.
- **Phong model**: Periodic -- 2020, 2023, 2025. The Gouraud vs Phong comparison appeared only in 2017.
- **OpenGL/pipeline concepts**: Appeared 2017, 2018, 2022, 2025 -- roughly every 2--3 years.
- **Texture mapping**: DECREASING. Prominent in 2018 but not tested since (except procedural texture in 2022).
- **Shadow rendering**: NEW topic emerging in 2023, continued in 2025.
- **AR/VR**: NEW in 2024.
- **Display technologies (LCD, e-paper)**: Appeared in 2017 only and has NOT recurred.

### 7.3 Interaction Design Trends
- **Heuristic Evaluation**: Consistently high frequency throughout (6/9 years).
- **Cognitive Walkthrough**: INCREASING from 2020 onwards.
- **Open-ended app design**: Strongly INCREASING. Not present 2017--2020, then appears every year from 2021 to 2025.
- **GOMS / KLM / Fitts' / Hick's**: DECREASING. Tested in 2018 only.
- **CUSTOM analysis**: Was common 2018--2020, less explicit recently.
- **Human memory/attention**: NEW from 2023, continues in 2025.
- **Information architecture**: NEW from 2023, continues in 2025.
- **Design principles (product-specific)**: INCREASING from 2017 onwards (appeared 2017, then 2022--2025).
- **User personas**: NEW in 2024.
- **Winograd's interaction spaces**: Appeared in 2017 only and has NOT recurred.
- **Task models/analysis**: Appeared in 2017 and 2020 only.
- **Gestalt principles**: Stable (4/9 years), appearing roughly every other year.

### 7.4 ML and Real-world Data Trends
- **Naive Bayes**: Consistently very high (8/9 years -- every year except 2019, where it appeared in NLP form). The go-to classifier for this paper.
- **HMMs**: Consistently very high (8/9 years -- every year except 2025).
- **Viterbi algorithm**: Stable high frequency from 2019.
- **Social network analysis**: Was common in early years (2017, 2018, 2020, 2021), then absent 2022--2024, returned in 2025. Somewhat cyclical.
- **Significance testing (sign test)**: Appeared 2019 and 2022. Periodic.
- **Inter-annotator agreement**: Appeared 2017, 2023, and 2025. Likely INCREASING.
- **Text classification**: INCREASING steadily. Present in 4 of the last 5 years (2021--2025).
- **Bias/fairness**: NEW in 2024.
- **Lexicon-based approaches**: Appeared 2017, 2021, 2025 -- roughly every 4 years.
- **Smoothing**: Appeared in 2017, 2019, 2024, 2025 -- stable throughout.
- **Data sparsity**: Explicitly discussed in 2017, implicitly relevant whenever smoothing is tested.

---

## 8. Must-Know List

These are topics that appear so frequently that any serious exam preparation MUST cover them thoroughly. All counts are out of 9 years (2017--2025).

### TIER 1: ABSOLUTE ESSENTIALS (appear 7--9 out of 9 years)

1. **SQL query writing** -- JOINs, GROUP BY, aggregation, subqueries, NOT EXISTS/NOT IN, DISTINCT. You WILL write SQL. 9/9 years.
2. **Keys, foreign keys, referential integrity** -- Understanding what they mean and checking them. 9/9 years.
3. **E/R modelling** -- Drawing diagrams, determining cardinalities, converting to relational schema. 7/9 years.
4. **Naive Bayes classifier** -- The formula, parameter estimation (MLE), smoothing, applying to a new data point. 8/9 years.
5. **Hidden Markov Models** -- Components, parameter estimation from data, transition/emission tables. 8/9 years.
6. **Requirements analysis** -- Functional, non-functional requirements. Identifying them for a given scenario. 7/9 years.
7. **Parameter estimation (MLE)** -- Calculating probabilities from data for both NB and HMMs. 7/9 years.

### TIER 2: VERY IMPORTANT (appear 4--6 out of 9 years)

8. **Heuristic Evaluation** -- Know all 10 of Nielsen's heuristics. Be ready to apply them to any interface. 6/9 years.
9. **Viterbi algorithm** -- Step-by-step calculation. You must be able to do this by hand. 5/9 years.
10. **Colour spaces and colour management** -- RGB, CIE XYZ, BT.709/2020, gamma correction. 5/9 years.
11. **Betweenness centrality** -- Definition, calculation on a graph. 5/9 years.
12. **Social network graph metrics** -- Diameter, bridges, local bridges, degree, clustering coefficient. 5/9 years.
13. **Evaluation metrics** -- Accuracy, precision, recall, F-measure. When to use each. 5/9 years.
14. **Stakeholder analysis** -- Identifying and classifying stakeholders (including CUSTOM). 5/9 years.
15. **HMM assumptions and limitations** -- First-order Markov assumption, observation independence. 5/9 years.
16. **Design principles** -- Product-specific design principles. 5/9 years.
17. **Train/test split methodology** -- How to properly split data, cross-validation. 5/9 years.
18. **Geometric transformation matrices** -- Translation, rotation, scaling, composite. 4/9 years.
19. **Cognitive Walkthrough** -- Conducting one step-by-step on a given interface/prototype. 4/9 years.
20. **Gestalt principles** -- Know all six and be able to identify them in interfaces. 4/9 years.
21. **Data gathering techniques** -- Interviews, questionnaires, observation, card sorting. Choosing the right one. 4/9 years.
22. **Text classification features** -- Bag-of-words, feature engineering for NLP tasks. 4/9 years.
23. **Open-ended app design** -- Requirements, sketching screens, evaluating own design. 4/9 years.
24. **OpenGL pipeline / shaders** -- Vertex/fragment shaders, Z-buffer, barycentric coordinates. 4/9 years.
25. **Gamma correction** -- Formula, scene-referred vs display-referred. 4/9 years.
26. **Smoothing (Laplace)** -- When and why to apply it in Naive Bayes and HMMs. 4/9 years.
27. **Relationship cardinality** -- 1:1, 1:N, M:N in E/R diagrams. 4/9 years.

### TIER 3: GOOD TO KNOW (appear 1--3 out of 9 years, but could return)

28. **Relational algebra** -- Union, intersection, project, join operators. Growing in importance (3/9 years, all recent).
29. **Three-valued logic / NULLs in SQL** -- 3/9 years.
30. **Phong reflection model** -- All three terms, parameters, when they become zero. 3/9 years.
31. **Ray tracing fundamentals** -- Ray equation, ray-sphere intersection, recursive tracing. 3/9 years.
32. **Inter-annotator agreement (Kappa / Fleiss' Kappa)** -- 3/9 years and increasing.
33. **Lexicon-based text classification** -- 3/9 years.
34. **CAP theorem and eventual consistency** -- Growing in importance.
35. **Graph databases, XML, JSON in databases** -- Growing in importance.
36. **Shadow mapping and shadow rays** -- New and growing.
37. **OpenGL pipeline details** (Z-buffer, barycentric coords, vertex attributes vs. uniforms)
38. **GOMS / KLM, Fitts' Law, Hick's Law** -- Tested in 2018 only but still in the syllabus.
39. **Sign test for significance** -- 2/9 years.
40. **Newman-Girvan clustering algorithm** -- 2/9 years.
41. **Strong connectivity in directed graphs** -- 2/9 years.
42. **Bias and fairness in ML classifiers** -- New in 2024, likely to recur.
43. **Information architecture** -- New from 2023.
44. **Human memory and attention in design** -- New from 2023.
45. **User personas** -- New in 2024.
46. **Prototyping methods (lo-fi, hi-fi, Wizard-of-Oz)** -- 3/9 years.
47. **AR/VR rendering considerations** -- New in 2024.
48. **Display technologies (LCD, e-paper)** -- 2017 only, low risk of return but worth knowing.
49. **Winograd's interaction spaces** -- 2017 only, low risk of return.
50. **Task models and task analysis** -- 2/9 years (2017, 2020).
51. **Gouraud vs Phong shading** -- 2017 only.

---

### Key Exam Strategy Notes

1. **Section D gives the most choice** -- you pick 2 of 3 questions. In most years, one question is on social networks/graph theory, one is on HMMs, and one is on Naive Bayes/text classification. In some years, two questions cover NB/HMM and one covers networks.

2. **Databases questions often have a "gentle start, hard finish"** -- early parts (a), (b) are definitions or simple queries worth 2--3 marks; the final parts require complex SQL or deep reasoning worth 7--8 marks.

3. **Graphics questions split into two flavours**: one is typically more mathematical (ray tracing, colour maths, transformations) and the other is more conceptual/applied (pipeline, rendering concepts, shader code). In 2017, one question was entirely about display hardware (LCD/e-paper) which has not recurred.

4. **Interaction Design questions increasingly require you to design something** -- in recent years (2021--2025), at least one of the two questions asks you to sketch an app, write requirements, and then evaluate it. Practice this skill.

5. **ML questions reward showing your working** -- for Viterbi and Naive Bayes calculations, marks are awarded for intermediate steps, not just final answers.

6. **The paper has shifted toward more theoretical/conceptual content in later years** (2023--2025), especially in Databases (relational algebra, CAP theorem, alternative databases) and Interaction Design (human cognition, information architecture). Earlier years were more practical/computational.

7. **2017 as a transition year** -- some subtopics from 2017 (display technologies, Winograd's interaction spaces, Gouraud shading comparison) have not recurred. However, the core topics from 2017 (E/R modelling, SQL joins, Phong shading, OpenGL pipeline, heuristic evaluation, Gestalt principles, Naive Bayes, HMMs, social network analysis) are all staples of the later years.

---

## 9. Historical Context: Paper 3 Before 2017 (2010--2016)

### Overview

From 2010 to 2016, Paper 3 was a **Part IB** exam covering seven entirely different modules. Students chose any 5 of 9 questions (no section structure). These modules are **completely irrelevant** to the current Paper 3 format and are tested on other papers (if at all) in the current Tripos.

### Modules Covered (2010--2016)

| Module | Years on Paper 3 |
|--------|-----------------|
| Algorithms II | 2010--2014 (5 years) |
| Compiler Construction | 2010--2016 (7 years) |
| Concepts in Programming Languages | 2010--2016 (7 years) |
| Programming in C and C++ | 2010--2016 (7 years) |
| Prolog | 2010--2016 (7 years) |
| Further Java | 2010--2016 (7 years) |
| Software Engineering | 2010--2016 (7 years) |

### Brief Topic Summary per Module

**Algorithms II**: Dijkstra's algorithm, disjoint-set/union-find, Kruskal's MST, Fibonacci heaps, Van Emde Boas trees, convex hull (Jarvis's march), maximum flow, multithreaded algorithms (work, span, parallelism, determinacy races).

**Compiler Construction**: Lexical analysis, parsing (recursive-descent, LR(0), SLR), code generation for stack machines, run-time call stack/activation records, static links and lambda lifting, closures, tail recursion elimination, OO compilation (virtual method tables, multiple inheritance), exception handling, inline expansion, short-circuit evaluation.

**Concepts in Programming Languages**: Historical language comparisons (FORTRAN, Pascal, SIMULA, Smalltalk, Algol, LISP), type checking vs inference, static vs dynamic typing, SML Modules (signatures, structures, functors), Scala features, parameter-passing mechanisms, scoping, ML type inference, monads, Java generics.

**Programming in C and C++**: Memory layout, pointer arithmetic, virtual functions/vtables, C++ templates, copy constructors, RAII/destructors, references vs pointers, undefined/unspecified behaviour, struct alignment, binary file I/O, linking C and C++, C preprocessor, debugging with lldb.

**Prolog**: Unification, cut (!), negation as failure, difference lists, Last Call Optimisation, tree traversals, regular expression matching, CNF conversion, backtracking.

**Further Java**: Concurrency (dining philosophers, deadlock), thread safety (locking), networking (Socket/ServerSocket, TCP), serialisation, class loaders, Futures, wait()/notifyAll().

**Software Engineering**: London Ambulance Service disaster, waterfall model, safety-critical systems (FMEA, fault trees), project management (PERT/GANTT), real-world case studies (smart meters, self-driving cars, Universal Credit).

### Relevance to Current Exam Preparation

**For Paper 3 preparation: the 2010--2016 papers are NOT useful.** The modules tested are completely different. Only the 2017 paper (the transition year) and 2018--2025 papers are relevant.

**For general Tripos knowledge**: These topics (especially Algorithms, Compilers, Prolog, and C/C++) may still appear on OTHER Tripos papers and are valuable foundational CS knowledge.
