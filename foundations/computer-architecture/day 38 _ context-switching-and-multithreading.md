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
