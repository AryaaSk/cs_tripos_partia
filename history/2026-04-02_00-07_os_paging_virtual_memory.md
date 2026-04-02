# Question: Paging and virtual memory
**Paper**: P2
**Module**: Operating Systems
**Topic ID**: os_paging_virtual_memory
**Date**: 2026-04-02 00:07
**Score**: 0.5

## Question
A process has a virtual address space of 32 bits and the system uses a page size of 4KB.

1. How many bits are used for the page offset, and how many for the page number?
2. Explain what happens step-by-step when the CPU issues a virtual address and the corresponding page is not in physical memory (i.e. a page fault occurs).
3. What is the purpose of the dirty bit in a page table entry?

## Student Answer
1. A page size of 4 kilobytes means 12 bits to fully address. Therefore, 12 bits for the page offset and 20 bits for the page number.

2. The CPU goes through the page table and finds that the page is not present in physical memory. CPU finds the required page in secondary storage and swaps it out with an old or unused page in primary storage, then CPU remakes the request.

3. The dirty bit is simply to show that a page is in memory or not.

## Model Answer
1. Page offset = 12 bits (since 4KB = 2^12). Page number = 32 - 12 = 20 bits. The offset selects a byte within a page; the page number indexes into the page table to find the corresponding physical frame.

2. When a page fault occurs:
   - The CPU looks up the virtual page number in the page table and finds the present/valid bit is 0.
   - The CPU raises a page fault exception — a trap to the OS kernel.
   - The OS blocks the faulting process.
   - The OS locates the page on disk (swap space or the executable file).
   - If physical memory is full, the OS runs a page replacement algorithm (e.g. LRU, clock) to choose a victim frame. If the victim's dirty bit is set, it must be written back to disk first.
   - The OS loads the required page into the freed frame, updates the page table entry, and flushes the TLB entry if needed.
   - The faulting instruction is restarted.

3. The dirty bit indicates whether a page has been modified (written to) since it was loaded into memory. If dirty, the page must be written back to disk before its frame can be reclaimed. If clean, the frame can simply be discarded since the disk already has an identical copy.

## Result: PARTIAL

## Feedback
- Part 1: Spot on — clean and correct.
- Part 2: Right general idea (check page table, find on disk, swap in), but missing key details: the page fault is a trap to the OS (not the CPU doing the swap itself), the process is blocked, a page replacement algorithm selects the victim, and the faulting instruction is restarted.
- Part 3: Incorrect — described the present/valid bit, not the dirty bit. The dirty bit tracks whether the page has been written to. This distinction matters because it determines whether a page must be written back to disk on eviction or can just be discarded.
