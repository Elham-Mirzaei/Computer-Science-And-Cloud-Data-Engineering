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
| CPU Cache | Very fast memory that keeps copies of frequently or recently accessed data close to the CPU |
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

---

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

---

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

---

# Day 34 — CPU Registers & Cache Memory

## 1. CPU Registers

Registers are tiny, extremely fast storage locations inside the CPU.

They hold values, addresses, and instructions that the CPU needs immediately.

Common register types:

| Register | Purpose |
|---|---|
| Program Counter (PC) | Holds the address of the next instruction to fetch |
| Instruction Register (IR) | Holds the current instruction |
| General-purpose registers | Hold data and intermediate results |
| Stack Pointer (SP) | Points to the current top of the stack |

## 2. CPU Cache

CPU cache is fast memory located on or very close to the CPU. It stores copies of data from RAM that the CPU may need again.

Cache reduces the need to repeatedly access slower RAM.

### Cache Hits and Misses

- **Cache hit:** Requested data is found at the cache level being checked.
- **Cache miss:** Requested data is not found at that level, so the CPU checks another level.

In a simplified cache hierarchy:

1. CPU checks L1.
2. If there is a miss, it checks L2.
3. If there is another miss, it checks L3.
4. If all cache levels miss, the data must be retrieved from RAM.

An L1 miss does not necessarily mean RAM access. The data may still be found in L2 or L3.

## 3. Cache Hit Rate

Cache hit rate measures how often requested data is found in a particular cache level.

Example:

An L1 hit rate of 95% means that 95 out of 100 memory requests are found in L1.

The remaining requests are L1 misses and must be checked at lower levels.

Overall performance also depends on L2 and L3 hit rates and the latency of accessing RAM.

## 4. Registers vs. CPU Cache

| | Registers | CPU Cache |
|---|---|---|
| Location | Inside CPU core | On or close to CPU |
| Stores | Immediate values and CPU state | Copies of RAM data |
| Size | Extremely small | Larger |
| Speed | Fastest | Very fast, but slower than registers |
| Managed by | CPU instructions and compiler | Hardware automatically |

**Mental model:**

- Registers are like the values the CPU is holding in its hands.
- Cache is like a nearby shelf containing data the CPU may need again.

## 5. Key Takeaway

Registers hold the values the CPU is working with immediately, while cache helps avoid repeated access to slower RAM.

**Status:** Completed

---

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

---

**Next topic:** Day 36 — Operating System Fundamentals

# Day 36 — Operating System Fundamentals

## 1. What is an Operating System?

An Operating System (OS) is system software that manages computer hardware and provides services required by applications.

Examples:
- Windows
- Linux
- macOS

The OS acts as an intermediary between applications and hardware.

## 2. Application, OS and Hardware Interaction

A simplified architecture:

1. Applications request services from the OS.
2. The OS manages access to system resources.
3. The OS communicates with hardware through appropriate interfaces and drivers.

Example: When Python reads a file, it requests the operation through the OS instead of directly controlling the SSD.

## 3. Main Responsibilities of an OS

| Responsibility | Purpose |
|---|---|
| Process management | Creates, schedules and manages running processes |
| Memory management | Allocates and manages RAM and virtual memory |
| File system management | Organizes files and directories |
| Device management | Coordinates hardware through device drivers |
| Security and permissions | Controls access to files and system resources |

## 4. The Kernel

The kernel is the central component of an operating system.

Its responsibilities include:
- CPU scheduling.
- Memory management.
- Device and hardware management.
- Handling system calls.
- Managing access to system resources.

**Key distinction:** The OS is the complete system; the kernel is its core component.

## 5. User Mode vs. Kernel Mode

| User Mode | Kernel Mode |
|---|---|
| Applications usually execute here | Kernel code executes here |
| Restricted access to system resources | Privileged access to hardware and system resources |
| Application failures are generally isolated | Serious kernel failures can affect the entire system |

## 6. System Calls

A system call is an interface through which an application requests a service from the operating system.

Example: A Python program requests a file-reading operation. The OS interface invokes the necessary kernel functionality to perform the privileged operation.

## 7. Data Engineering Connection

Operating systems are essential for data engineering because they manage:
- CPU resources used by data-processing applications.
- RAM used to load and process datasets.
- File access and persistent storage.
- Network and hardware communication.
- Permissions and security.

**Status:** Completed

**Next topic:** Day 37 — Processes & Process Scheduling


## Day 37 — Processes & Process Scheduling

### 1. Program vs. Process
- **Program:** Instructions stored on disk.
- **Process:** A running instance of a program.
- Multiple executions of the same program create separate processes, each with its own PID.

### 2. Process Control Block (PCB)
The OS maintains information about each process, including:
- Process ID (PID)
- Process state
- CPU registers
- Program counter
- Memory and resource information

### 3. Process States
- **New:** Process is being created.
- **Ready:** Waiting for CPU time.
- **Running:** Currently executing on the CPU.
- **Waiting/Blocked:** Waiting for an event, such as I/O completion.
- **Terminated:** Finished execution.

### 4. Process Scheduling
The OS scheduler selects which ready process gets CPU time.

Common algorithms:
- **FCFS:** First Come, First Served.
- **SJF:** Shortest Job First.
- **Round Robin:** Each process receives a fixed time quantum. Unfinished processes return to the end of the queue.

### 5. Context Switching
A context switch occurs when the CPU switches from one process to another.

The OS:
1. Saves the current process's execution state.
2. Selects another process.
3. Restores that process's saved state.
4. Resumes execution.

Context switching creates overhead because the CPU spends time switching instead of executing application instructions.

### 6. Time Quantum Trade-off
- Small quantum: Better responsiveness, more context-switch overhead.
- Large quantum: Less switching overhead, potentially slower responsiveness.

### Data Engineering Connection
Process scheduling and CPU allocation affect how concurrent data-processing jobs execute. Understanding processes helps when working with parallel Python programs, Spark workers, and cloud compute resources.


## Day 38 — Context Switching & Multithreading

### 1. Context Switching
A context switch occurs when the CPU switches from one process or thread to another.

The OS saves the current execution state and restores the state of the next process/thread.

The saved context includes:
- CPU registers
- Program counter
- Stack pointer
- Other execution information

### 2. Context Switch vs. Mode Switch
- **Context switch:** Changes the executing process or thread.
- **Mode switch:** Changes CPU privilege level, e.g. user mode to kernel mode.

A mode switch does not necessarily cause a context switch.

### 3. Context-Switch Overhead
Context switching consumes time that could otherwise be used for application work.

Frequent switching can reduce performance. Switching can also affect CPU cache efficiency.

### 4. Processes vs. Threads
- A process has its own memory space and resources.
- Threads are execution units within a process.
- Threads share process memory and resources.
- Each thread has its own registers, stack, and program counter.

### 5. Race Conditions
A race condition occurs when multiple threads access shared data concurrently and the result depends on the timing/order of their operations.

A lost update can occur when two threads read the same value, calculate independently, and overwrite each other's updates.

### 6. Locks
A lock protects a critical section so only one thread at a time can execute it.

Python example:

```python
import threading

counter = 0
lock = threading.Lock()

def increment_counter():
    global counter
    with lock:
        counter += 1
```

### 7. Python Threading
- `threading.Thread()` creates a thread.
- `.start()` starts execution.
- `.join()` waits for completion.
- `threading.Lock()` protects shared data.

### 8. GIL vs. Locks
- **GIL:** Coordinates Python interpreter execution in conventional GIL-enabled CPython.
- **Thread lock:** Protects shared resources and critical sections.
- The GIL is not a replacement for explicit synchronization.

### 9. Multiprocessing vs. Multithreading
- **Multithreading:** Threads share process memory.
- **Multiprocessing:** Processes have separate memory spaces.
- Processes can communicate using queues, shared values, and other IPC mechanisms.

### Data Engineering Connection
Multithreading is useful for I/O-bound work, such as downloading files. Multiprocessing can help with CPU-bound Python tasks. Locks and synchronization are important when multiple workers access shared data.

### Practical Implementation
File: `threading_basics.py`

Implemented:
- Shared counter
- Two threads
- Thread synchronization using a lock
- Starting and joining threads
- Experiment comparing locked and unlocked increments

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