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
