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
