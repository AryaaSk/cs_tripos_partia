# Question: Disk scheduling
**Paper**: P2
**Module**: Operating Systems
**Topic ID**: os_disk_scheduling
**Date**: 2026-04-06 13:00
**Score**: 0.85

## Question
A disk has requests pending at cylinders 98, 183, 37, 122, 14, 124, 65, 67, with the head currently at cylinder 53 moving toward higher-numbered cylinders. Compute the total head movement under FCFS, SSTF, and SCAN. What is the main drawback of SSTF compared to SCAN, and why does C-SCAN exist as a further refinement?

## Student Answer
[Image: handwritten working]
<extracted content>
**FCFS (First Come First Serve):**
Order: 53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67
Movements: 45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = 640
T = 640

**SSTF (Shortest Seek Time First):**
Order: 53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183
Movements: 12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = 236
T = 236

**SCAN (Elevator method):**
Order: 53 → 65 → 67 → 98 → 122 → 124 → 183 → 37 → 14
Movements: 12 + 2 + 31 + 24 + 2 + 59 + 146 + 23 = 299
T = 299

**SSTF drawback**: The drawback of SSTF is cylinder starvation — if a request is made for a location very far from the head's current position, it will likely be displaced in the queue by closer locations continuously. SCAN does not suffer from this issue as it continues increasing the head's position until all locations in the given direction have been reached, and then sweeps in the opposite direction.

Student asks (in red):
1. "What is a cylinder?"
2. "Shortest Scan Time First — correct?" (referring to SSTF meaning)

C-SCAN: not addressed.
</extracted content>

## Model Answer

**FCFS**: 53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67
|45| + |85| + |146| + |85| + |108| + |110| + |59| + |2| = **640**

**SSTF** (always pick nearest unvisited): 53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183
12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = **236**

**SCAN** (go up first, then reverse; LOOK variant stopping at last request): 53 → 65 → 67 → 98 → 122 → 124 → 183 → 37 → 14
12 + 2 + 31 + 24 + 2 + 59 + 146 + 23 = **299**
(Pure SCAN to the edge of a 200-cylinder disk: 53 → 199 → 14 = 146 + 185 = 331)

**SSTF drawback**: **Starvation**. A request for a cylinder far from the current head position may be indefinitely postponed if new nearby requests keep arriving. SCAN guarantees bounded wait time — every request is served in at most one full sweep.

**Why C-SCAN exists**: SCAN has non-uniform wait times — cylinders in the *middle* of the disk are visited roughly twice per sweep cycle (once going up, once going down), while cylinders at the *edges* are visited only once per cycle. C-SCAN (Circular SCAN) fixes this by only serving requests in one direction, then jumping straight back to the start without servicing anything on the return trip. This gives **uniform wait time** for all cylinders regardless of position.

## Result: CORRECT

**Score**: 0.85

## Feedback
All three calculations are correct with good workings shown. FCFS (640), SSTF (236), and SCAN (299 — using the LOOK variant that stops at the last request rather than going to the disk edge, which is reasonable since no disk size was given). The starvation explanation for SSTF is clear and correct, and your description of why SCAN avoids it is accurate.

One omission: you didn't address **why C-SCAN exists as a further refinement**. The answer is that plain SCAN has non-uniform wait times — middle cylinders get visited ~2× per cycle while edge cylinders get visited only once. C-SCAN equalises this by only serving requests in one direction and jumping back to the start without servicing on the return. Trade-off: higher average head movement, but more uniform (fair) wait times.

## Student Questions

> **What is a cylinder?**

A **cylinder** on a hard disk is the set of all tracks at the same radius across all platter surfaces. A disk has multiple stacked platters with read/write heads that all move together on the same arm. So if the head assembly is at position r from the spindle, every platter's head is simultaneously positioned at radius r, tracing out tracks that together form a cylindrical surface — hence "cylinder".

Why it matters for scheduling: moving the head assembly to a different radius (a **seek**) is the slow, mechanical operation — ~several ms. Once at a cylinder, switching between tracks on different platters (by activating a different head) is essentially free. So scheduling algorithms optimize for **seek distance**, measured in cylinder numbers, not track or platter.

Disk access time has three components:
1. **Seek time** — move head to the right cylinder (dominant)
2. **Rotational latency** — wait for the disk to rotate the target sector under the head (avg ≈ ½ rotation = ~4ms at 7200 RPM)
3. **Transfer time** — read/write the actual bytes (usually smallest)

> **SSTF = "Shortest Scan Time First"?**

Close, but the 'S' stands for **Seek**, not "Scan". SSTF = **Shortest Seek Time First**. "Seek" specifically refers to the physical movement of the disk head to a target cylinder. Since seek time is proportional to cylinder distance, SSTF picks the pending request closest to the current head position. "Scan" is the name of a *different* algorithm (the elevator method you also computed). Easy to confuse because both are about the same physical motion.
