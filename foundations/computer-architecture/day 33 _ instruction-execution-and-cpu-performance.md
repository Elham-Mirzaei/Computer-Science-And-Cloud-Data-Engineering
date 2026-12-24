# Day 33 — Instruction Execution & CPU Performance

## 1. CPU Instruction Cycle

A CPU executes instructions through three basic stages:

1. **Fetch:** Retrieves the next instruction from memory. The Program Counter (PC) tracks the address of the next instruction.
2. **Decode:** The Control Unit (CU) interprets the instruction.
3. **Execute:** The CPU performs the operation. The Arithmetic Logic Unit (ALU) handles arithmetic and logical operations.

## 2. Python Execution Model

- Python source code is compiled into Python bytecode by CPython.
- The Python interpreter executes the bytecode.
- The CPU executes machine instructions that implement the interpreter and its operations.

**Python bytecode is not the same as CPU machine code.**

## 3. CPU Performance

Execution time depends on three important factors:

\[
Execution\ Time = \frac{Instruction\ Count \times CPI}{Clock\ Rate}
\]

- **Instruction Count:** Number of instructions executed.
- **CPI (Cycles Per Instruction):** Average number of clock cycles required per instruction.
- **Clock Rate:** Number of CPU cycles per second.

Lower instruction count, lower CPI, or higher clock rate can reduce execution time, assuming other factors remain constant.

## 4. CPU and Memory Bottlenecks

A faster CPU does not automatically make every program faster.

Programs may spend time waiting for data from RAM. This is a memory bottleneck.

Performance can improve through:

- Efficient algorithms.
- Cache-friendly memory access.
- Data locality.
- Batching and reducing unnecessary memory access.

## 5. Temporal and Spatial Locality

**Temporal locality:** Recently accessed data is likely to be accessed again soon.

Example: Accessing the same variable repeatedly.

**Spatial locality:** Data near a recently accessed memory location is likely to be accessed soon.

Example: Iterating sequentially through an array.

CPU caches take advantage of these access patterns to reduce slower RAM accesses.

## 6. Practical Experiment — Cache Locality

File: `cache_locality.py`

Used NumPy to compare row-wise and column-wise traversal of a two-dimensional array.

NumPy arrays use row-major (C-style) storage by default.

| Traversal | Matrix size | Average time |
|---|---:|---:|
| Row-wise | 2000 × 2000 | 0.7650 s |
| Column-wise | 2000 × 2000 | 0.7499 s |
| Row-wise | 5000 × 5000 | 6.8403 s |
| Column-wise | 5000 × 5000 | 7.7323 s |

**Observation:**

- Row-wise traversal accesses adjacent memory locations.
- Column-wise traversal jumps between rows.
- The larger experiment showed row-wise traversal was approximately 11.5% faster.

This demonstrates how memory layout and spatial locality can influence performance.

*Note: Benchmark results depend on hardware, Python overhead, cache state, and system activity. They are experimental observations, not universal performance guarantees.*

**Status:** Completed
