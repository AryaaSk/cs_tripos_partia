# Question: Paging and virtual memory
**Paper**: P2
**Module**: Operating Systems
**Topic ID**: os_paging_virtual_memory
**Date**: 2026-04-02 12:25
**Score**: 0.5

## Question
A system uses a two-level page table with 32-bit virtual addresses, 4 KB pages, and 4-byte page table entries. (a) How many bits are used for the page offset? (b) How many bits remain for the page number, and how are they split between the two levels (assuming equal split)? (c) What is the total size of the outer (first-level) page table? (d) What is the maximum total memory consumed by page tables for a single process if the entire address space is mapped?

## Student Answer
1) 4kb page requires 12 bits to address so 12 bits are used for page offset

b) 20 bits remain for page number; 10 bits for first table and 10 bits for second table

How does a two-level page table work? what is the format of a page table entry? why only 4 bits for the page table entry - i thought it was 32 bits per page table entry?

c) 10 bits implies 2^10 = 1024 entries

d) 1024 * 1024 = 2^20; 2^20 * 4kb = 2^20 * 2^2 * 2^10 bytes = 2^32 bytes = 4 gigabytes.

## Model Answer
(a) 4 KB = 2^12 bytes, so **12 bits** for the page offset.

(b) 32 − 12 = **20 bits** for the page number. Split equally: **10 bits** for the first-level index and **10 bits** for the second-level index.

(c) The outer page table has 2^10 = 1024 entries, each 4 bytes, so **1024 × 4 = 4 KB**.

(d) There is 1 outer page table (4 KB) plus up to 2^10 = 1024 second-level page tables, each with 1024 entries × 4 bytes = 4 KB. Total = 4 KB + 1024 × 4 KB = **4 KB + 4 MB ≈ 4 MB**.

## Result: PARTIAL

**Score**: 0.5

## Feedback
**What was right:** Parts (a) and (b) are fully correct — you correctly identified 12 bits for the offset and the 10/10 split of the remaining 20 bits.

**What was wrong:**
- Part (c): You correctly calculated 1024 entries but didn't multiply by the entry size (4 bytes) to get the total size of 4 KB.
- Part (d): This is where the main error lies. You multiplied the total number of PTEs (2^20) by 4 KB (the page size), but you should have multiplied by 4 bytes (the PTE size). Each PTE is 4 bytes, not 4 KB. The correct total is 2^20 × 4 bytes = 4 MB (for second-level tables) + 4 KB (outer table) ≈ 4 MB. You got 4 GB, which is actually the size of the entire virtual address space, not the page tables.

**Key concept to review:** The distinction between page size (4 KB — the unit of memory being mapped) and page table entry size (4 bytes — the metadata storing the mapping). Page tables store PTEs, not pages.

## Student Questions
**"How does a two-level page table work?"** — A virtual address is split into three parts: the first-level index, the second-level index, and the offset. The first-level (outer) page table is always in memory. Its entries point to second-level page tables. You use the first-level index to find the right second-level table, then use the second-level index to find the PTE within that table, which gives you the physical frame number. Combined with the offset, this gives the physical address. The advantage is that second-level tables for unmapped regions don't need to exist, saving memory.

**"What is the format of a page table entry?"** — A PTE typically contains: a physical frame number (the high-order bits), a present/valid bit, read/write permission bits, a user/supervisor bit, accessed and dirty bits, and sometimes caching control bits. The exact format depends on the architecture.

**"Why only 4 bits for the page table entry?"** — The question says 4 **bytes** (32 bits), not 4 bits. Each PTE is 4 bytes = 32 bits, which is enough to store a 20-bit physical frame number plus 12 bits of flags (present, read/write, dirty, accessed, etc.).
