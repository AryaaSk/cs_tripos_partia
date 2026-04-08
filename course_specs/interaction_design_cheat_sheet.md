# Interaction Design — Complete Cheat Sheet

Based on the P3 spec. Section C of Paper 3, always 2 questions, 9/9 years. Focus on applied evaluation and design.

---

## 1. Nielsen's 10 Heuristics ⭐ (6/9 years — MUST KNOW)

Memorize these verbatim. You will be asked to apply them to a screenshot.

1. **Visibility of system status** — keep users informed of what's going on (loading spinners, progress bars, "saved" indicators)
2. **Match between system and real world** — use familiar concepts, avoid jargon, real-world metaphors (trash can, folders)
3. **User control and freedom** — undo/redo, cancel, exits from mistakes ("emergency exits")
4. **Consistency and standards** — follow platform conventions; same word = same thing throughout
5. **Error prevention** — design to prevent errors before they happen (confirmations, constraints, disabled states)
6. **Recognition rather than recall** — minimize memory load; options/actions visible, not hidden
7. **Flexibility and efficiency of use** — shortcuts for experts, simple flow for novices (accelerators)
8. **Aesthetic and minimalist design** — every extra piece of info competes with relevant info
9. **Help users recognize, diagnose, and recover from errors** — plain language, precise problem, constructive solution
10. **Help and documentation** — searchable, task-focused, concrete steps

**How to answer HE questions**: For each issue → `Heuristic violated + why it's violated + severity (cosmetic/minor/major/catastrophic) + how to fix`. Always give concrete screen evidence.

---

## 2. Cognitive Walkthrough ⭐ (4/9, increasing)

**What**: Expert evaluation method that simulates a new user completing a task step-by-step.

**When to use**: Learnability for first-time users. Good for novel systems where heuristics don't quite fit.

**Setup**: Define (a) the user, (b) the task(s), (c) the correct action sequence, (d) the interface.

**For each step, ask 4 questions**:
1. Will the user try to achieve the right effect? (Do they know what to do?)
2. Will they notice the correct action is available? (Is it visible?)
3. Will they associate the correct action with the effect? (Does the label make sense?)
4. If the action is performed, will they see progress toward the goal? (Feedback?)

**HE vs CW** (common exam question):

|  | Heuristic Evaluation | Cognitive Walkthrough |
|---|---|---|
| Focus | General usability | Learnability for new users |
| Guided by | 10 heuristics | Task + 4 questions per step |
| Requires | Expert evaluators | Task definition beforehand |
| Output | Heuristic violations list | Step-by-step problems |
| Best for | Mature/refined UIs | Novel/first-use systems |

---

## 3. Requirements Analysis ⭐ (7/9 — MUST KNOW)

Four categories:

| Type | What it is | Example (weather app) |
|---|---|---|
| **Functional** | What the system *does* | "Show 7-day forecast" |
| **Non-functional** | Qualities/constraints | "Load in <2s over 3G" |
| **Data** | What data is needed | "Location, humidity, wind, temp" |
| **Environmental** | Physical/social context | "Used outdoors with gloves" |

Non-functional covers: performance, reliability, scalability, security, usability, accessibility, legal/regulatory.

Write as **testable statements**, not vague goals.

---

## 4. Stakeholder Analysis — CUSTOM (5/9)

**CUSTOM** = method of identifying stakeholders in four categories:

| Type | Definition | Example (library system) |
|---|---|---|
| **Primary** | Use the system directly, frequently | Library visitors, librarians |
| **Secondary** | Use occasionally, or use the outputs | Library board, IT admins |
| **Tertiary** | Don't use but affected by outcomes | Publishers, other libraries |
| **Facilitating** | Build, maintain, or support the system | Developers, support staff |

For each, state: role, goals, concerns, interaction with the system.

---

## 5. Prototyping (3/9)

| Type | When | Pros | Cons |
|---|---|---|---|
| **Lo-fi** (paper, sketches) | Early, explore ideas | Cheap, fast, invites criticism | Can't test interactions realistically |
| **Hi-fi** (Figma, clickable) | Later, refine | Realistic, tests actual flow | Expensive, users reluctant to criticize, premature commitment |
| **Wizard-of-Oz** | Simulate features not built yet (voice, AI) | Tests UX of intelligent systems cheaply | Wizard fatigue, inconsistent behavior |

**Why lo-fi over hi-fi early**: Cheaper, faster to iterate, easier to discard, users more willing to suggest changes to a sketch than a polished design.

---

## 6. Gestalt Principles ⭐ (4/9)

Six perceptual grouping principles. Identify them in interface screenshots.

| Principle | Definition | UI example |
|---|---|---|
| **Proximity** | Items near each other grouped | Form field labels next to inputs |
| **Similarity** | Items with same appearance grouped | All buttons same color = all clickable |
| **Closure** | Mind fills gaps to perceive whole | Incomplete circle still seen as circle |
| **Continuity** | Eye follows smooth lines/curves | Aligning items on a grid |
| **Figure-ground** | Object vs background separation | Modal over dimmed page |
| **Common fate** | Things moving together grouped | All cards sliding together on scroll |

---

## 7. Fitts' Law and Hick's Law (1/9 — 2018, but in syllabus)

**Fitts' Law**: Time to acquire a target = a + b·log₂(D/W + 1) where D = distance, W = target width. → Make frequent targets **big and close**. Corner/edge targets are effectively infinite size (infinite Fitts target).

**Hick's Law**: Time to make a decision = a + b·log₂(n + 1) where n = choices. → Fewer choices = faster decisions. Group/hierarchize rather than flat lists.

---

## 8. GOMS / KLM (1/9 — 2018, still in syllabus)

**GOMS**: **G**oals, **O**perators, **M**ethods, **S**election rules. Models expert performance on routine tasks.
- **Goals**: what user wants to accomplish
- **Operators**: basic actions (keystroke, click, mental step)
- **Methods**: procedures (sequences of operators) to achieve a goal
- **Selection rules**: choose between methods

**KLM (Keystroke-Level Model)**: simplified GOMS with fixed times:
- K (keystroke) = 0.2s
- P (point with mouse) = 1.1s
- H (home hands) = 0.4s
- M (mental act) = 1.35s
- R (response) = variable

**Limitations**: only models error-free expert execution. No learning, errors, fatigue, emotion. Only keyboard/mouse. Sequential tasks only.

---

## 9. User-Centred Design (iterative) (2/9)

Four phases in a loop: **Understand → Specify → Design → Evaluate**. Then back to Understand. Key principles:
1. Early focus on users & tasks
2. Empirical measurement (test with real users)
3. Iterative design (expect to revise)

---

## 10. Data Gathering Techniques (4/9)

| Method | Strengths | Weaknesses | When |
|---|---|---|---|
| **Interviews** | Deep qualitative insight | Time-consuming, small sample | Early requirements, motivations |
| **Questionnaires** | Scale, quantitative | Shallow, no follow-up, self-report bias | Broad trends, validation |
| **Observation** (direct / ethnographic) | See actual behavior, context | Observer effect, interpretive | Real-world use, workflow issues |
| **Focus groups** | Group dynamics, debate | Dominant voices, groupthink | Brainstorming, opinions |
| **Diary studies** | Longitudinal, in-context | Compliance issues | Long-term behavior |
| **Logs/analytics** | Objective, cheap, large | No *why* | Post-launch usage patterns |

Always justify **which method for which question** — examiners love "why this method for this context".

---

## 11. Task Analysis / Task Models (2/9)

**Hierarchical Task Analysis (HTA)**: break down a task into subtasks recursively, show sequence/selection/iteration. Draw as a tree with **plans** attached (e.g., "do 1 then 2; repeat 3 until done").

**Limitations**: Only captures *what* the user does, not *why*. Doesn't model cognition, errors, parallel activities well.

---

## 12. Card Sorting (1/9)

Method for designing **information architecture**. Give users cards labeled with content/features, ask them to group them.

- **Open**: users create their own groups/names (exploratory)
- **Closed**: users sort into predefined groups (validating)

Then use **similarity analysis**: for each pair of cards, what fraction of users put them in the same group? Build a similarity matrix → cluster to reveal groupings.

---

## 13. Information Architecture (2/9, new from 2023)

Structuring content for findability:
- **Hierarchical** (tree) — e.g., file system
- **Faceted** (multiple orthogonal attributes) — e.g., Amazon filters
- **Linear** (sequence) — e.g., tutorials
- **Network** (web of links) — e.g., Wikipedia

Good IA is based on the user's mental model, not the company org chart. Labels should be the user's words.

---

## 14. Human Memory & Attention in Design (2/9, new from 2023)

**Memory types**:
- **Sensory** (<1s)
- **Short-term / working** (~7±2 items, ~30s without rehearsal) — **design implication**: don't require users to remember multi-step info; keep options visible
- **Long-term** (unlimited, days+) — relies on retrieval cues, recognition > recall

**Design implications**: Prefer recognition (menus, lists) over recall (blank text fields). Minimize items held in working memory across screens. Use familiar metaphors so long-term memory helps.

**Attention**:
- **Selective** — we focus on one thing; rest is ignored ("gorilla test")
- **Divided** — poor for similar tasks, okay for dissimilar
- **Sustained** — degrades over time

**Design implications**: Single focal point per screen. Don't compete with animation/motion. Reduce distractions during critical tasks.

---

## 15. User Personas (1/9, new 2024)

Fictional but data-grounded character representing a user group. Include: demographics, goals, pain points, behaviors, tech comfort, context. Used to prevent "designing for yourself".

---

## 16. Winograd's Interaction Spaces (1/9 — 2017)

Four distinct spaces where interaction happens:
1. **Operational** — physical controls (keyboard, mouse)
2. **Task** — abstract actions the user is trying to do
3. **Social** — communication and collaboration
4. **Representational** — how info is displayed and manipulated

Good design aligns all four.

---

## 17. Mobile vs Desktop (1/9 — 2022)

Key differences:
- **Screen size** → prioritize content, hide less-used features, vertical scrolling
- **Input** → touch: bigger targets (≥44×44px, Fitts'), no hover
- **Context** → mobile used on-the-go, interruptions, one-handed, outdoors (glare, gloves)
- **Connectivity** → flaky networks, handle offline gracefully
- **Battery/perf** → minimize background work
- **Notifications** → push is prominent on mobile

Mobile-first forces prioritization.

---

## 18. Design Principles (product-specific) (5/9 — 2017, 2022–25)

General principles (Norman et al.):
- **Visibility** — what can be done is visible
- **Feedback** — every action has a response
- **Constraints** — limit what can be done to prevent errors
- **Consistency** — same actions behave the same
- **Affordance** — appearance suggests use (buttons look pressable)
- **Signifiers** — explicit cues about affordances
- **Mapping** — controls spatially match what they control

**Product-specific** questions: derive principles unique to the domain. E.g., for a running app: "data must be glanceable while moving", "one-tap controls", "audio feedback for eyes-off use".

---

## 19. App Design From Scratch ⭐ (4/9, increasing)

The meta-question. Given a scenario, produce:
1. **Requirements** (functional, non-functional, data)
2. **Stakeholders** (who uses it, CUSTOM if asked)
3. **Prototype sketch** (lo-fi, 2-3 screens, label everything)
4. **Justification** of design choices (invoke heuristics, Gestalt, memory/attention)
5. **Evaluation method** (CW or HE, and why that one)
6. **Iteration plan**

Tips:
- Always label controls and state transitions
- Note which heuristics/principles each choice serves
- Identify one trade-off and defend the choice
- Always mention a data-gathering method to validate

---

## 20. Usability vs Security/Privacy (1/9 — 2022)

Classic tension:
- Passwords: security ↑ but memorability ↓
- Two-factor: security ↑ but friction ↑
- Session timeouts: security ↑ but productivity ↓
- Permissions dialogs: transparency ↑ but "click fatigue" → users blindly accept

Resolutions: risk-based auth (only friction when risk high), biometrics (security + convenience), progressive disclosure of privacy settings, sensible defaults.

---

## Exam Answer Templates

**"Apply Heuristic Evaluation"** → Bullet list of: `Heuristic N (name) — violation (specific evidence) — severity — fix`. Aim for 6+ issues.

**"Conduct a Cognitive Walkthrough"** → For each step: "User wants X → Is action visible? → Does label match intent? → Is feedback adequate?" Number each step and map to task.

**"Gather requirements"** → Table: Functional / Non-functional / Data / Environmental. 2-3 each minimum.

**"Identify stakeholders"** → CUSTOM table: Primary / Secondary / Tertiary / Facilitating, with concrete role + goal for each.

**"Apply Gestalt"** → Annotated screenshot or list: principle + where it's visible + effect on perception.

**"Design an app"** → Requirements (table) → Sketch (2-3 labeled screens) → Justification (heuristics/Gestalt invoked) → Evaluation plan.

---

## Priority Order for Revision

**Must do**: Nielsen's 10, Cognitive Walkthrough, Requirements (4 types), CUSTOM, Gestalt (all 6), Design principles, App-from-scratch practice.

**Should do**: Prototyping types (+ trade-offs), Data gathering methods, HE vs CW comparison, Information architecture, Memory/attention.

**Can skim**: Fitts/Hick's (cram formulas), GOMS/KLM (cram timings), Winograd, User personas.
