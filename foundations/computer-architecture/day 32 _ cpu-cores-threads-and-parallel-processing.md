# Day 32 — CPU Cores, Threads and Parallel Processing

## 1. CPU Cores and Threads

- A CPU core is a physical processing unit capable of executing instructions.
- Hardware threads allow a physical core to manage multiple execution contexts.
- More cores can enable more parallel execution, but do not automatically make every program faster.
- Clock speed measures CPU cycles per second (Hz).
- CPU performance depends on both clock speed and instructions per cycle (IPC).

## 2. Concurrency vs. Parallelism

- **Concurrency:** Multiple tasks make progress during overlapping periods.
- **Parallelism:** Multiple tasks execute simultaneously.

## 3. Python Threading and Multiprocessing

- Conventional GIL-enabled CPython allows only one thread at a time to execute Python bytecode within a process.
- Threading is useful for I/O-bound tasks, such as downloading files or querying APIs.
- Multiprocessing uses separate processes, each with its own interpreter and GIL.
- Multiprocessing can execute CPU-bound Python tasks in parallel across CPU cores.
- Multiprocessing introduces overhead from process creation and data communication.

## 4. Practical Implementation

Implemented in `parallel_processing.py`:

- Dividing a list into smaller chunks.
- Creating a process pool with `multiprocessing.Pool`.
- Distributing work using `pool.map()`.
- Collecting and combining partial results.
- Inspecting process IDs using `os.getpid()`.

## 5. Key Takeaway

Choose threading primarily for I/O-bound workloads and multiprocessing for CPU-bound workloads. The best approach depends on the actual bottleneck and overhead.

**Status:** Completed
