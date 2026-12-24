# Day 35 — RAM & Virtual Memory

## 1. RAM (Random Access Memory)

RAM is the computer's main working memory.

- Holds active program instructions and data.
- Allows the CPU to access working data much faster than persistent storage.
- Is volatile memory: its contents are lost when power is turned off.
- Has limited physical capacity.

## 2. SSD vs. HDD

Both SSDs and HDDs provide persistent storage.

| Component | Characteristics |
|---|---|
| HDD | Uses spinning magnetic disks to store data |
| SSD | Uses flash memory and is generally much faster than an HDD |

An SSD is persistent storage, not a replacement for RAM.

## 3. Virtual Memory

Virtual memory is a memory-management mechanism that gives each process its own virtual address space.

The operating system and hardware translate virtual addresses into physical memory addresses.

Virtual memory allows processes to use an address space that is independent of the actual physical RAM layout.

When RAM is under pressure, the operating system may move less-active memory pages to storage.

Examples:

- Windows: Page file
- Linux: Swap space

## 4. Pages and Page Faults

Memory is managed in fixed-size blocks called **pages**.

- A page table helps map virtual addresses to physical memory.
- A **page fault** occurs when a process accesses a virtual memory page that is not currently mapped as present in physical RAM.
- The operating system handles the fault and makes the required page available.

Not every page fault requires SSD access. Some can be resolved without reading data from storage.

## 5. Swapping and Thrashing

When the operating system moves memory pages between RAM and storage, paging or swapping is involved.

Storage access is much slower than RAM access.

If the system constantly moves pages between RAM and storage because of insufficient physical memory, it can experience **thrashing**.

Thrashing can severely reduce system performance.

## 6. Memory Efficiency in Data Engineering

When processing a dataset larger than the available RAM, loading the entire dataset into memory may be inefficient or impossible.

A better approach is often **batch processing**:

1. Read a portion of the dataset.
2. Process the portion.
3. Write the result.
4. Release memory when it is no longer needed.
5. Continue with the next portion.

Batch processing helps control memory usage and reduces the likelihood of excessive paging.

## 7. Key Takeaways

- RAM holds active program data and instructions.
- Virtual memory provides processes with virtual address spaces and supports memory management.
- The OS can use storage-backed paging when RAM is insufficient.
- Accessing data from an SSD is slower than accessing data from RAM.
- Efficient data processing uses memory carefully, for example through batching.

**Status:** Completed

