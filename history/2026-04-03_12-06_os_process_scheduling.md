# Question: Process scheduling algorithms
**Paper**: P2
**Module**: Operating Systems
**Topic ID**: os_process_scheduling
**Date**: 2026-04-03 12:06
**Score**: 0.45

## Question
Three processes arrive at a single-core CPU:

| Process | Arrival Time | Burst Time |
|---------|-------------|------------|
| P1      | 0           | 7          |
| P2      | 2           | 4          |
| P3      | 4           | 1          |

(a) Compute the average waiting time under FCFS (First Come First Served) and under SRTF (Shortest Remaining Time First).
(b) Explain what the "convoy effect" is and which of these two algorithms suffers from it.
(c) Round Robin with quantum q=2: give the Gantt chart and average turnaround time. When a new process arrives at the same time a quantum expires, assume the new process is added to the ready queue before the preempted process.

## Student Answer

a) On separate piece of paper (image referenced: /Users/aryaask/Desktop/P1 2020.png)

b) The convoy effect refers to processes being held up by previous processes executing on the processor. FCFS suffers from this, as later processes must wait until earlier processes have fully completed.

c) Gantt chart: 112231122111

Process: turnaround time
P1: 12
P2: 7
P3: 1

Average turnaround time = 20/3 quantum units

Wait time vs turnaround time?

## Model Answer

**(a)** Under **FCFS** the execution order is P1→P2→P3. Waiting times: P1=0, P2=7−2=5, P3=11−4=7. **Average waiting time = 4**.

Under **SRTF** the preemption schedule is: P1 runs 0–2, P2 preempts at t=2 (shorter remaining), P3 preempts at t=4, P3 finishes at 5, P2 resumes 5–7, P1 resumes 7–12. Waiting times: P1=12−7−0=5, P2=7−4−2=1, P3=5−1−4=0. **Average waiting time = 2**.

**(b)** The convoy effect is where many short processes pile up behind one long-running process in FCFS scheduling — they are forced to wait for the long job to finish before any of them can run, much like a convoy of cars stuck behind a slow truck. **FCFS** suffers from this; SRTF avoids it by always preempting in favour of the shortest remaining job.

**(c)** Applying RR with q=2 and the given tie-break rule (arriving process queued before preempted process):
- t=0–2: P1 runs. At t=2, P2 arrives → queue [P2, P1].
- t=2–4: P2 runs. At t=4, P3 arrives → queue [P3, P2, P1].
- t=4–5: P3 runs (only 1 unit), finishes. Queue [P2, P1].
- t=5–7: P2 runs (2 units), finishes. Queue [P1].
- t=7–12: P1 runs to completion.

Gantt: **1 1 2 2 3 2 2 1 1 1 1 1**

Turnaround times: P1=12−0=**12**, P2=7−2=**5**, P3=5−4=**1**. **Average turnaround = 18/3 = 6**.

## Result: PARTIAL

## Feedback

**What was right:**
- Part (a): Both Gantt charts (FCFS and SRTF) are correct on paper.
- Part (b): The general idea of the convoy effect is correct, and FCFS is correctly identified.
- Part (c): P1 and P3 turnaround times are correct.

**What was wrong:**
- Part (a) — critical error: The question asked for **waiting time**, but you computed **turnaround time** (and even labeled the column "Wait Time"). These are different: *turnaround = completion − arrival*, while *waiting = turnaround − burst = time spent in the ready queue*. Your answers of 8 and 6 are average turnaround times, not waiting times. Correct waiting times: FCFS=4, SRTF=2.
- Part (b): Missing the key nuance — the convoy effect is specifically about **short** processes being blocked by a **long** one. Your definition describes any sequential blocking, not the specific pathology.
- Part (c): The Gantt chart is wrong from t=5 onwards. After P3 finishes at t=5, the queue is [P2, P1] (P2 was queued before P1). You ran P1 before P2, giving 1,1,2,2,3,**1,1,2,2**,1,1,1 instead of 1,1,2,2,3,**2,2**,1,1,1,1,1. This also makes P2's turnaround 7 instead of 5, and average turnaround 20/3 instead of 6.

**What to review:**
- The distinction between **waiting time** and **turnaround time** — this is tested frequently.
- Round Robin queue ordering when arrivals coincide with quantum expiry — always apply the stated tie-break rule carefully.

## Student Questions

**"Wait time vs turnaround time?"**

- **Turnaround time** = time from arrival to completion = `completion_time − arrival_time`. It's the total time the process spends in the system (waiting + running).
- **Waiting time** = time spent sitting in the ready queue, not running = `turnaround_time − burst_time` = `completion_time − arrival_time − burst_time`.

Example for P2 under FCFS: arrives at 2, starts at 7, finishes at 11, burst=4.
- Turnaround = 11 − 2 = **9**
- Waiting = 9 − 4 = **5** (the 5 units it sat in the queue before being served)

The question in part (a) asked for **waiting time** — that's the more commonly tested metric and the one that directly measures scheduling fairness.
