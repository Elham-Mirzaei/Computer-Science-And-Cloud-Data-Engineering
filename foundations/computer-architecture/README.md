# Day 31 — Introduction to Computer Architecture

## 1. Main Computer Components

| Component | Purpose |
|---|---|
| CPU | Executes program instructions |
| RAM | Temporarily holds active programs and data |
| SSD / HDD | Stores data persistently |
| Input / Output | Enables communication with external devices |

## 2. Memory Hierarchy

| Component | Characteristics |
|---|---|
| CPU Registers | Extremely fast, very small storage inside the CPU |
| CPU Cache | Very fast memory that keeps frequently or recently accessed data close to the CPU |
| RAM | Fast, temporary working memory |
| SSD / HDD | Persistent storage with larger capacity |

### CPU Cache Levels
- **L1:** Smallest and fastest cache.
- **L2:** Larger but slower than L1.
- **L3:** Larger and generally slower than L1 and L2; often shared between CPU cores.

### Locality of Reference
- **Temporal locality:** Recently accessed data is likely to be accessed again.
- **Spatial locality:** Nearby memory locations are likely to be accessed soon.

## 3. CPU Components

| Component | Responsibility |
|---|---|
| Control Unit (CU) | Coordinates instruction execution |
| Arithmetic Logic Unit (ALU) | Performs arithmetic and logical operations |
| Registers | Temporarily hold values needed by the CPU |

## 4. Simplified Instruction Execution

1. The Control Unit coordinates instruction execution.
2. Required data is made available in registers.
3. The ALU performs calculations or logical operations.
4. Results can be stored in registers.
5. Results may subsequently be written to RAM or persistent storage.

## 5. Data Engineering Connection

- RAM capacity affects how much data can be processed in memory.
- Batch processing helps process datasets in smaller portions.
- CPU resources influence processing performance.
- Cache helps reduce repeated access to slower memory.

**Status:** Completed

**Next topic:** CPU Cores, Threads, and Clock Speed.


## CPU Cores, Threads and Parallel Processing

### CPU Cores and Threads
- A CPU core is a physical processing unit capable of executing instructions.
- Hardware threads allow a physical core to manage multiple execution contexts.
- More cores can enable more parallel execution, but do not automatically make every program faster.
- Clock speed measures CPU cycles per second (Hz).
- CPU performance depends on both clock speed and instructions per cycle (IPC).

### Concurrency vs. Parallelism
- **Concurrency:** Multiple tasks make progress during overlapping periods.
- **Parallelism:** Multiple tasks execute simultaneously.

### Python Threading and Multiprocessing
- Conventional GIL-enabled CPython allows only one thread at a time to execute Python bytecode within a process.
- Threading is useful for I/O-bound tasks, such as downloading files or querying APIs.
- Multiprocessing uses separate processes, each with its own interpreter and GIL.
- Multiprocessing can execute CPU-bound Python tasks in parallel across CPU cores.
- Multiprocessing introduces overhead from process creation and data communication.

### Practical Implementation
Implemented in `parallel_processing.py`:
- Dividing a list into smaller chunks.
- Creating a process pool with `multiprocessing.Pool`.
- Distributing work using `pool.map()`.
- Collecting and combining partial results.
- Inspecting process IDs using `os.getpid()`.

### Key Takeaway
Choose threading primarily for I/O-bound workloads and multiprocessing for CPU-bound workloads. The best approach depends on the actual bottleneck and overhead.