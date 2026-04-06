# Question: Page fault handling (hardware and software steps)
**Paper**: P2
**Module**: Operating Systems
**Topic ID**: os_page_fault_handling
**Date**: 2026-04-05 14:45
**Score**: 0.65

## Question
A process accesses a virtual address and a page fault occurs. Walk through the full sequence of steps — both hardware and OS — from the moment the fault is triggered until the instruction is restarted. At what point does the dirty bit matter, and why?

## Student Answer
Address is part of an instruction which is executed on the CPU. The CPU tries to access memory at a given virtual address. A page fault is detected. The CPU throws a trap which causes it to enter kernel mode and use the trap execution handler to resolve the page fault. Now, to resolve the page fault, we need to load the required page from virtual memory into a frame in physical memory. We can use an algorithm to decide which page to swap out, such as least recently accessed. Obviously, we also need to detect if the dirty bit is one on this page that we're swapping out. If it is, that means it's been modified, and in that case, we need to write it to the disk as well. If it's not, then we can just override it with the new required page. Once this page is in place, the trap execution handler is complete, and the original instruction is re-executed.

## Model Answer
1. The MMU detects the page table entry has its present/valid bit = 0. The CPU raises a page fault exception, saves the PC (faulting instruction address) and switches to kernel mode.
2. The OS page fault handler runs. It determines the faulting virtual address (from a dedicated register, e.g., CR2 on x86) and validates it — is this a legal address for the process?
3. The OS consults the page table / backing store map to find where the required page lives on disk (swap space or file-backed).
4. The OS checks for a free physical frame. If none are free, it runs a page replacement algorithm (e.g., LRU, clock) to select a victim frame.
5. If the victim page's dirty bit is set (it was modified in memory), it must be written back to disk first. If clean, it can simply be discarded.
6. The OS issues a disk I/O to read the required page into the newly freed frame. The process is typically blocked during this I/O.
7. Update page table: set the new page's present bit = 1, record the frame number, reset the dirty bit. Invalidate any stale TLB entry.
8. Return from the trap handler, restoring the saved PC. The faulting instruction re-executes and now succeeds.

## Result: PARTIAL

**Score**: 0.65

## Feedback
The overall flow is solid — trap, kernel mode, replacement algorithm, dirty bit check on the victim, write-back if dirty, and instruction restart. Understanding of why the dirty bit matters is correct and clearly explained.

Needs work: Said "load the required page from virtual memory" — should be "from disk" (swap space / backing store). Virtual memory is the abstraction, not where data physically lives. Missed updating the page table after loading the new page (setting present bit, recording frame number, TLB invalidation). Didn't mention checking for a free frame before resorting to eviction.
