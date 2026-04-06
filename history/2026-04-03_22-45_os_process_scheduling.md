# Question: Process scheduling algorithms
**Paper**: P2
**Module**: Operating Systems
**Topic ID**: os_process_scheduling
**Date**: 2026-04-03 22:45
**Score**: 0.6

## Question
Answer the following conceptual questions about CPU scheduling.

(a) Precisely define the following terms and explain how they differ:
    - **Turnaround time**
    - **Waiting time**
    - **Response time**

    Give the formula for each in terms of arrival time, completion time, and burst time.

(b) Consider Shortest Job First (SJF) scheduling (non-preemptive).
    - Explain why SJF minimises average waiting time among all non-preemptive scheduling algorithms.
    - Give one practical reason why SJF cannot be directly implemented in a general-purpose OS.

(c) The **convoy effect** is a known pathology of one scheduling algorithm.
    - Which algorithm suffers from the convoy effect?
    - Describe precisely what the convoy effect is (not just "slower processes block faster ones" — be specific about the type of jobs involved).
    - Which scheduling algorithm was designed to specifically address the convoy effect?

(d) Round Robin scheduling uses a time quantum q. Explain what happens to the system's behaviour as:
    - q → ∞ (very large quantum)
    - q → 0 (very small quantum)
    What is the practical trade-off when choosing q?

## Student Answer
a)
    - Turnaround time: Completion time - Arrival time
    - Waiting time: Turnaround time - Burst time
    - Response time: time for first unit of process's CPU burst time to execute - arrival time
    
b) i.e. Explain why SJF is optmial for reducing average waiting time
Waiting time = Completion time - Arrival time - Burst time

Once a job starts in SJF, it is executed on the CPU until it is completed.

Consider a new process entering the queue.
It's position in the SJF queue is solely dependent on its CPU burst time.
Therefore lower burst time processes are executed with lower response time, and hence have lower turnaronud times.
Longer-lived processes have greater response times and greater turnaround times, but also greater burst times.

By the waiting time formula, this shows that average waiting time is optimal for both short-lived and long-lived processes

How to prove rigoursly?

However, it is difficult to implement SJF in a general-purpose OS because it is difficult to predict in advance the precise CPU burst time of an unknown process. Without this information, SJF schedulers must estimate the burst time, which reduces the optimality of their process schedule.


c) First-come-first-served suffers from the convoy effect

The convoy effect refers to short-burst-time processes being 'starved' (made to wait) by much longer-burst-time processes, essentially piling up jobs for the CPU like a convoy and drastically increasing response time for the user.

Shortest job first and shortest time remaining are specifically made to address the convoy effect.

What about round robin?

d) As the time quantum increases very large, round robin starts to behave much more similar to FCFS (as processes can fit their entire burst time into a single quantum); responsiveness of the system tends to suffer.

As the time quantum decreases very low, small processes are completed in much lower time, making the system feel much more responsive. However, the CPU will need to allocate proportionally greater resources to context switching as the time quantum reduces, which can lead to CPU wastage.

## Model Answer
**(a)** Turnaround time = Completion time − Arrival time (total time a process spends in the system). Waiting time = Turnaround time − Burst time (time spent in the ready queue, not executing). Response time = First scheduled time − Arrival time (delay from arrival to first CPU allocation). They differ in scope: turnaround is end-to-end, waiting excludes execution, and response measures only initial responsiveness.

**(b)** SJF minimises average waiting time by an exchange argument: each job's waiting time equals the sum of burst times of all jobs scheduled before it. Placing shorter jobs first minimises this cumulative sum — swapping any longer job ahead of a shorter one strictly increases total waiting time. Practically, SJF cannot be implemented because CPU burst times are not known in advance; the OS must estimate them (e.g., via exponential averaging of past bursts).

**(c)** FCFS suffers from the convoy effect. It occurs specifically when many short I/O-bound processes queue behind a long CPU-bound process. While the CPU-bound job runs, I/O-bound jobs wait in the ready queue and I/O devices sit idle. When the CPU-bound job eventually blocks for I/O, all the short jobs run quickly then block on I/O, and the cycle repeats — forming a "convoy." Round Robin was specifically designed to address this by preempting long-running processes via a time quantum, ensuring I/O-bound jobs get regular CPU access.

**(d)** As q → ∞, RR degenerates to FCFS (each process completes within one quantum, no preemption). As q → 0, context-switch overhead dominates and useful CPU utilisation → 0. The trade-off: q must be large enough that context-switch cost is negligible, but small enough for acceptable interactive response time. Rule of thumb: ~80% of CPU bursts should complete within one quantum.

## Result: PARTIAL

**Score**: 0.6

## Feedback
**What was right:**
- Part (a): All three formulas are correct. Good.
- Part (b): The practical limitation (unknown burst times) is well explained.
- Part (c): Correctly identifies FCFS.
- Part (d): Both limits are correct and the context-switching trade-off is solid. This was your strongest part.

**What was wrong or missing:**
- Part (a): You gave formulas but didn't explain *how* the three metrics differ conceptually (the question asked this explicitly).
- Part (b): Your optimality argument is hand-wavy. The key insight is the **exchange argument**: each job's waiting time = sum of burst times of all preceding jobs, so placing shorter jobs first minimises this sum. Your argument about "lower burst time → lower response time → lower turnaround" doesn't actually prove optimality.
- Part (c): The convoy effect specifically involves **I/O-bound** processes waiting behind a **CPU-bound** process — not just "short" vs "long" burst times. The I/O-bound vs CPU-bound distinction is critical because it explains *why* it's pathological: I/O devices sit idle while I/O-bound processes wait. Also, **Round Robin** is the classic answer for which algorithm addresses the convoy effect (it preempts the CPU-bound process), not SJF/SRTF.

**To review:**
- Learn the exchange argument for SJF optimality — it's a common exam proof.
- Revise the convoy effect with the I/O-bound / CPU-bound framing.
- Round Robin as the convoy effect solution (not SJF).

## Student Questions
**"How to prove rigorously?"** (Part b) — Use an exchange argument. Suppose you have an optimal schedule S. If S is not in SJF order, there exist two adjacent jobs where a longer job j_i precedes a shorter job j_k. Swapping them: j_k's waiting time decreases by burst(j_i), j_i's waiting time increases by burst(j_k). Net change = burst(j_k) − burst(j_i) < 0, so total waiting time strictly decreases. Contradiction with S being optimal. Therefore the optimal schedule must be SJF order.

**"What about round robin?"** (Part c) — Yes! Round Robin is actually the primary answer here. RR was specifically designed to address the convoy effect by imposing a time quantum that preempts long-running CPU-bound processes, giving I/O-bound processes regular access to the CPU. SJF/SRTF also help (by prioritising shorter jobs), but RR is the classic textbook answer for this question.
