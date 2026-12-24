## Day 39 — Memory Allocation

### 1. Memory Allocation

Memory allocation is the process of reserving memory for a program to store and work with data.

- **Allocation:** Reserving memory for objects and data.
- **Deallocation:** Releasing memory when it is no longer needed.

### 2. Stack vs Heap

| Stack | Heap |
|---|---|
| Manages function call frames | Stores dynamically allocated objects |
| Contains local variable references and execution information | Contains objects such as lists and dictionaries |
| Function frames are removed when functions return | Objects remain while they are still referenced |

Example:

```python
def process_data():
    numbers = [10, 20, 30]
    return numbers

result = process_data()
```

The function's stack frame disappears after it returns, but the list remains on the heap because `result` still references it.

### 3. Automatic Memory Management

Python manages memory automatically.

CPython primarily uses:

- **Reference counting:** Tracks how many references point to an object. When the count reaches zero, the object can be reclaimed.
- **Garbage collection:** Detects and reclaims unreachable reference cycles.

Example:

```python
numbers = [10, 20, 30]
del numbers
```

If no other references exist, the list becomes eligible for memory reclamation.

### 4. Memory Retention and Memory Leaks

Objects cannot be reclaimed while references to them remain.

Example:

```python
all_batches = []

for batch in batches:
    processed = transform(batch)
    all_batches.append(processed)
```

Every processed batch remains referenced by `all_batches`.

Consequences:
- Increasing RAM consumption.
- Potential performance degradation.
- Possible out-of-memory errors.

This is a common memory-retention problem in ETL pipelines.

### 5. Virtual Memory and MMU

Virtual memory gives each process its own virtual address space.

- Virtual addresses are translated into physical RAM addresses.
- The **Memory Management Unit (MMU)** performs address translation using page tables.
- Virtual pages can map to non-contiguous physical RAM frames.
- Less-active pages can be moved to storage through paging when memory pressure occurs.

### 6. Memory Fragmentation

**External fragmentation:**
- Free memory is scattered into separated blocks.
- A sufficiently large contiguous block may not be available.

**Internal fragmentation:**
- An allocated memory block is larger than the requested amount.
- Unused space remains inside the allocated block.

Paging helps reduce external fragmentation because virtual pages do not need contiguous physical RAM frames.

### 7. Practical Python Experiment — tracemalloc

Python's built-in `tracemalloc` module tracks Python memory allocations.

```python
import tracemalloc

tracemalloc.start()

numbers = [i for i in range(1_000_000)]

current, peak = tracemalloc.get_traced_memory()

print(f"Current: {current / 1024 / 1024:.2f} MB")
print(f"Peak: {peak / 1024 / 1024:.2f} MB")

del numbers

current, peak = tracemalloc.get_traced_memory()

print(f"After deletion: {current / 1024 / 1024:.2f} MB")
print(f"Peak: {peak / 1024 / 1024:.2f} MB")
```

Observed results:
- Before deletion: approximately 34.75 MiB.
- After deletion: approximately 0 MiB current traced memory.
- Peak remained approximately 34.75 MiB.

A second experiment showed that deleting one variable does not reclaim an object if another variable still references it.

```python
numbers = [i for i in range(1_000_000)]
backup = numbers

del numbers
```

The list remains allocated because `backup` still references it.

### 8. Relevance to Data Engineering

Memory management is important when processing large datasets.

Key practices:
- Process large datasets in chunks.
- Avoid retaining unnecessary references.
- Use generators and iterators where appropriate.
- Monitor memory consumption.
- Profile pipelines to identify excessive allocations.

**Key takeaway:** Efficient memory management helps ETL pipelines process large datasets without exhausting available RAM.
