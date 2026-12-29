# ID1200 / ID1206 Operating Systems: Question Bank

Total questions: **366** (synchronized with `index.html` and `id1200-anki-deck.apkg`).

## 01 OS Intro, Processes & IPC (48 questions)

### 1. [Formula & Concept] 01 OS Intro, Processes & IPC / *Core Concept*

**OS Fundamentals:**
(1) List the **3 goals** and **2 roles** of an Operating System.
(2) Distinguish **multiprogramming** from **multitasking (timeslicing)**.

**Answer:** (1) **3 Goals:** Isolation, Convenience, Efficiency. **2 Roles:** Resource allocator, Controller.
(2) **Multiprogramming** switches jobs on I/O waits for CPU efficiency; **Multitasking (timeslicing)** switches frequently so users interact with running jobs.

**Explanation:** An **Operating System** acts as an intermediary between users and hardware; the **kernel** is the one program always running (everything else is a system or application program).

- **3 Goals:** (1) Execute user programs with **isolation** (an error such as an infinite loop affects only that program), (2) make the computer **convenient** to use, and (3) use hardware **efficiently**.
- **2 Roles:** **Resource allocator** (manages CPU, memory, disk, network across conflicting requests) and **Controller** (controls program execution to prevent errors and improper use).
- **Multiprogramming vs. Multitasking:** *Multiprogramming* keeps multiple jobs in memory and switches on I/O waits so the CPU always has work (efficiency). *Multitasking (timeslicing)* switches the CPU among jobs rapidly enough for interactive computing, requiring CPU scheduling.

---

### 2. [Single Choice] 01 OS Intro, Processes & IPC / *2025-01, 2026-01, 2026-04*

When a process executes, it changes states. Which process state describes a process that is waiting to be assigned to a processor (waiting for the scheduler)?

- **[ ] A.** waiting
- **[✓] B.** ready
- **[ ] C.** running
- **[ ] D.** queued

**Answer:** `B`

**Explanation:** In the 5-state process model (`new`, `ready`, `running`, `waiting`, `terminated`), a process waiting in the ready queue for CPU assignment is in the **ready** state.

**Note:** 'waiting' refers to waiting for I/O or an event rather than the CPU, and 'queued' is not a standard process state.

---

### 3. [Single Choice] 01 OS Intro, Processes & IPC / *2025-04, Sec 1 Q1*

When a process executes, it changes states. Which process state describes a process right before I/O or event completion?

- **[ ] A.** new
- **[✓] B.** waiting
- **[ ] C.** ready
- **[ ] D.** running
- **[ ] E.** queued

**Answer:** `B`

**Explanation:** While an I/O request or event is still in progress (before completion), the process is in the **waiting** state. Upon *I/O or event completion*, it transitions from `waiting → ready`.

---

### 4. [Single Choice] 01 OS Intro, Processes & IPC / *2023-01, Q3*

(1) After a `fork()` system call, one of the two processes typically uses the `_____` system call to replace the process's memory space with a new program.
(2) If the parent has nothing else to do while the child runs, it can issue a `_____` system call to move itself off the ready queue until the child terminates.

- **[ ] A.** 1: `wait()`, 2: `exec()`
- **[ ] B.** 1: `exec()`, 2: `exec()`
- **[ ] C.** 1: `wait()`, 2: `fork()`
- **[✓] D.** 1: `exec()`, 2: `wait()`

**Answer:** `D`

**Explanation:** The `exec()` family replaces the current process memory image with a new program (preserving the PID). The parent calls `wait()` to block until **any** child terminates and reap its exit status — when a parent has multiple children, `wait()` returns whichever child terminates **first** (completion order, not creation order), whereas `waitpid(pid, ...)` waits for a specific child.

---

### 5. [Single Choice] 01 OS Intro, Processes & IPC / *2024-01, Q4*

A process terminates when it finishes executing its final statement and asks the operating system to delete it by using the `_____` system call.

- **[ ] A.** `wait()`
- **[✓] B.** `exit()`
- **[ ] C.** `fork()`
- **[ ] D.** `exec()`

**Answer:** `B`

**Explanation:** `exit()` terminates the calling process, passes its status value to its parent (retrievable via `wait()`), and triggers the OS to reclaim its allocated resources.

---

### 6. [Select ALL That Apply] 01 OS Intro, Processes & IPC / *2024-01, Q2*

For a single-processor system, which statement(s) are true?

- **[✓] A.** There will never be more than one running process.
- **[✓] B.** If there are more processes, the rest will have to wait until the CPU is free and can be rescheduled.
- **[ ] C.** A single-processor system always maximizes CPU utilization.
- **[ ] D.** There will be more than one running process.

**Answer:** `A,B`

**Explanation:** A single CPU core can execute instructions from **at most one** process at any instant (**A**); all other runnable processes wait in the ready queue until rescheduled (**B**).

---

### 7. [Select ALL That Apply] 01 OS Intro, Processes & IPC / *2024-01, Q3*

Once a process is allocated the CPU and is executing, which of the following events could occur?

- **[✓] A.** The process could issue an I/O request and then be placed in an I/O queue.
- **[✓] B.** The process could create a new child process and wait for the child's termination.
- **[✓] C.** The process could be removed forcibly from the CPU as a result of an interrupt and be put back in the ready queue.

**Answer:** `A,B,C`

**Explanation:** All three transitions occur in the OS process queueing model: a running process may block on I/O (**A**), call `fork()` and wait for child termination (**B**), or be preempted by a timer or hardware interrupt back to the ready queue (**C**).

---

### 8. [Single Choice] 01 OS Intro, Processes & IPC / *2024-01, Q1*

`_____` section is dynamically allocated memory to a process during its run time.

- **[✓] A.** Heap
- **[ ] B.** Text section
- **[ ] C.** Stack
- **[ ] D.** Data section

**Answer:** `A`

**Explanation:** The **heap section** provides dynamically allocated memory at run time (e.g., via `malloc()`). By contrast, the **stack section** holds temporary data storage when invoking functions, the **text section** holds executable code, and the **data section** holds global variables.

**Note:** In single-choice questions, 'dynamically allocated memory at run time' maps strictly to the Heap. Compare with multi-select questions asking which section(s) grow dynamically at runtime, where both Stack and Heap may apply.

---

### 9. [Select ALL That Apply] 01 OS Intro, Processes & IPC / *2026-01, 2026-04, Sec 2 Q10*

Which section(s) are dynamically allocated memory to a process at run time?

- **[ ] A.** Text section
- **[ ] B.** Data section
- **[✓] C.** Stack
- **[✓] D.** Heap

**Answer:** `C,D`

**Explanation:** Strictly, the course defines **Heap** verbatim as dynamically allocated memory at run time (and single-choice questions key only Heap), whereas multi-select questions on runtime growth also include **Stack** because call frames grow and shrink dynamically at run time. By contrast, **Text** (executable code) and **Data** (globals) have fixed sizes determined at compile and load time.

**Note:** Check singular vs. plural phrasing: single-choice questions asking for 'dynamically allocated memory at run time' key only Heap, while multi-select questions on runtime growth include both Stack and Heap.

---

### 10. [Single Choice] 01 OS Intro, Processes & IPC / *2023-01, Q4*

Message passing provides a mechanism to allow processes to communicate:

- **[ ] A.** by sharing the same address space
- **[ ] B.** by sharing the same process number and process identifier
- **[✓] C.** without sharing the same address space
- **[ ] D.** none of the above

**Answer:** `C`

**Explanation:** Unlike shared memory, **message passing** allows cooperating processes to exchange data via OS-managed channels (pipes, FIFOs, POSIX message queues) **without sharing the same address space**.

---

### 11. [Single Choice] 01 OS Intro, Processes & IPC / *2024-01, Quiz 1*

Which interprocess communication (IPC) mechanism provides the highest performance / data throughput between processes on the same computer?

- **[ ] A.** Pipes
- **[ ] B.** FIFO
- **[✓] C.** Shared memory
- **[ ] D.** Message queue

**Answer:** `C`

**Explanation:** **Shared memory** delivers the highest throughput because once attached via `mmap()`, processes read and write directly in RAM at memory speed without kernel intervention or extra data copies per transfer.

---

### 12. [Single Choice] 01 OS Intro, Processes & IPC / *Mock Exam, Sec 1 Q1*

For inter-process communication (IPC), which method below is **NOT** via message passing?

- **[ ] A.** POSIX `mqueue`
- **[ ] B.** Pipe
- **[ ] C.** FIFO
- **[✓] D.** Shared variables

**Answer:** `D`

**Explanation:** **Shared variables** use the **shared memory** model. Pipes, FIFOs (named pipes), and POSIX message queues (`mqueue`) are all **message-passing** mechanisms.

---

### 13. [Code Output] 01 OS Intro, Processes & IPC / *Mock Exam, Sec 2 Q1*

How many processes exist in total when running this code (including the original parent and all children)?

```c
int main() {
    fork();
    fork();
    fork();
}
```

**Answer:** **8 processes** (`2<sup>3</sup> = 8`: 1 parent + 7 children)

**Explanation:** Starting with 1 process, each sequential `fork()` duplicates every currently running process: 1 → 2 → 4 → **8 total processes** (`2<sup>n</sup>` for *n* sequential unconditional `fork()` calls).

---

### 14. [Code Output] 01 OS Intro, Processes & IPC / *2026-01, 2026-04, Sec 3 Q3*

Review the following C code and write the exact printout you expect to see:

```c
int global = 7;
int main() {
    int pid = fork();
    if (pid == 0) global++;   /* 2026-04 variant: global--; */
    else {
        global++;
        wait(NULL);
        printf("global = %d \n", global);
    }
    return 0;
}
```

**Answer:** `global = 8`

**Explanation:** `fork()` gives the child a separate address space (Copy-on-Write). When the child executes `global++` (or `global--` in 2026-04), it modifies only its own copy (to 8 or 6) and exits without printing. The parent increments its own copy from 7 to **8**, waits for the child, and prints `global = 8`.

**Note:** Whether the child executes global++ or global-- (as in the 2026-04 variant), parent and child maintain isolated copies of global, so the parent prints 'global = 8' in both cases.

---

### 15. [Short Answer] 01 OS Intro, Processes & IPC / *2026-01, 2026-04, Sec 3 Q4*

Recall the memory layout of a process. Review the code skeleton of `func_abc` below. Where should `c` be allocated?

```c
int *func_abc(int *a, int *b) {
    // allocate c here
    *c = *a + *b;
    return c;
}
```

**Answer:** **Heap** (e.g., `int *c = malloc(sizeof(int));`)

**Explanation:** Because `func_abc()` returns the pointer `c` to its caller, the integer pointed to by `c` must outlive the function's stack frame. Therefore it must be dynamically allocated on the **heap** (e.g., via `malloc(sizeof(int))`). Allocating it as a local stack variable would return a **dangling pointer**.

---

### 16. [Reasoning] 01 OS Intro, Processes & IPC / *2026-01, 2026-04, Sec 3 Q8*

Review the code below and describe the **most serious bug** in 1–2 sentences.

```c
#define BUFSIZE 128   /* 2026-04 variant: #define BUFSIZE 8 */
int *func_abc() {
    int buffer[BUFSIZE];
    buffer[0] = 0;
    buffer[1] = 1;
    for (int i = 2; i < BUFSIZE; i++) {
        buffer[i] = buffer[i-1] + buffer[i-2];
    }
    return buffer;
}
```

**Answer:** **Returning a dangling pointer to a local stack-allocated array** (`buffer` is destroyed when `func_abc()` returns → undefined behavior).

**Explanation:** `buffer` is a local array allocated on `func_abc()`'s **stack frame**. Once the function returns, that stack frame is deallocated/reclaimed, so returning `buffer` gives the caller a **dangling pointer** (dereferencing it causes undefined behavior). Fix: allocate `buffer` on the **heap** with `malloc()` (or let the caller pass a buffer in).

**Note:** With BUFSIZE 128, 32-bit signed int also overflows starting at Fibonacci(47); the 2026-04 variant uses BUFSIZE 8 to isolate the stack dangling-pointer bug.

---

### 17. [Select ALL That Apply] 01 OS Intro, Processes & IPC / *Midterm, Q1*

Dual-mode operation and system calls are introduced. Choose all correct description(s).

- **[✓] A.** A system call switches from user to kernel mode via a trap.
- **[ ] B.** User programs set the mode bit directly to gain kernel privileges.
- **[✓] C.** Privileged instructions (I/O, halt) execute only in kernel mode.
- **[✓] D.** `strace` reveals the system calls a process issues.

**Answer:** `A,C,D`

**Explanation:** **A ✓** System calls are synchronous **traps** switching the mode bit from 1 (user) to 0 (kernel).
**B ✗** User code cannot directly alter the hardware mode bit (otherwise dual-mode protection would be ineffective).
**C ✓** Privileged instructions trap as illegal in user mode.
**D ✓** `strace` traces all Linux system calls issued by a process.

---

### 18. [Select ALL That Apply] 01 OS Intro, Processes & IPC / *Midterm, Q2*

Process creation with `fork()`/`exec()` and process states are introduced. Choose all correct answer(s).

- **[✓] A.** `fork()` returns 0 to the child and the child's PID to the parent.
- **[ ] B.** After a successful `exec()`, the calling process's PID changes.
- **[✓] C.** A zombie is a terminated child not yet collected by its parent.
- **[ ] D.** An orphan process is re-parented to its parent process's parent in the tree structure.

**Answer:** `A,C`

**Explanation:** **A ✓** Standard `fork()` return values (0 in child, child PID > 0 in parent).
**B ✗** `exec()` replaces the memory image in-place and **keeps the same PID**.
**C ✓** A zombie has exited but awaits its parent's `wait()`.
**D ✗** An orphan is re-parented to **`init` / `systemd` (PID 1)**, not its grandparent.

**Note:** Pitfall on D: Because processes form a tree, it is common to guess 'grandparent'. In UNIX/Linux, orphans are adopted by PID 1 (init/systemd), not the grandparent.

---

### 19. [Code Output] 01 OS Intro, Processes & IPC / *Midterm, Q13*

Write what `LINE A` and `LINE B` will output:

```c
int value = 7;
int main() {
    pid_t pid = fork();
    if (pid == 0) {
        value += 10;
        printf("Value1 = %d", value); /* LINE A */
        return 0;
    } else if (pid > 0) {
        wait(NULL);
        printf("Value2 = %d", value); /* LINE B */
        return 0;
    }
}
```

**Answer:** **LINE A:** `Value1 = 17`  |  **LINE B:** `Value2 = 7`

**Explanation:** After `fork()`, parent and child have separate copies of `value` (initially 7). The child adds 10 to its own CoW copy and prints `Value1 = 17`. Because the parent blocks on `wait(NULL)`, LINE A always executes first; then the parent prints its unmodified copy `Value2 = 7`.

---

### 20. [Select ALL That Apply] 01 OS Intro, Processes & IPC / *Quiz 1, Q1*

On Linux, what does `fork()` do to the parent's address space?

- **[ ] A.** It shares all pages writable between parent and child with no copying ever
- **[ ] B.** It copies every page before the child runs
- **[✓] C.** A page is physically copied only when one process first writes to it
- **[✓] D.** It copies the page tables and marks the pages copy-on-write

**Answer:** `C,D`

**Explanation:** Under Linux **Copy-on-Write (CoW)**, `fork()` duplicates the **page tables** and marks shared physical pages read-only/CoW (**D**). A physical page is copied lazily only when either process attempts to **write** to it (**C**).

**Note:** Do not select B ('copies every page before the child runs'), which contradicts Copy-on-Write (C and D). Page tables are copied eagerly, whereas physical pages are copied lazily on the first write.

---

### 21. [Single Choice] 01 OS Intro, Processes & IPC / *Quiz 1, Q2*

A process has terminated, but its parent has not yet called `wait()`. What is it?

- **[ ] A.** A zombie, consuming its original memory and CPU share
- **[ ] B.** An orphan, consuming no resources
- **[✓] C.** A zombie, consuming only a process-table entry
- **[ ] D.** An orphan, re-parented to PID 1

**Answer:** `C`

**Explanation:** When a child exits before its parent calls `wait()`, the kernel frees its memory and CPU resources but keeps a minimal **process-table entry** (PID & exit status) so the parent can still reap it — this is a **zombie** process. (An *orphan* is the reverse: the parent exited while the child is still running.)

---

### 22. [Single Choice] 01 OS Intro, Processes & IPC / *Quiz 1, Q4*

In the context of processes, what is a **context switch**?

- **[ ] A.** Changing the process state from running to waiting
- **[✓] B.** Saving the state of one process and loading the state of another
- **[ ] C.** Creating a new process from an existing one
- **[ ] D.** Switching the program that a process is executing

**Answer:** `B`

**Explanation:** A **context switch** occurs when the kernel saves the state of the old process (into its PCB) and loads the saved state of the new process (from its PCB) to run on the CPU.

**Note:** Do not confuse context switching (B) with fork() (C, creating a new process) or exec() (D, replacing the program inside a process).

---

### 23. [Single Choice] 01 OS Intro, Processes & IPC / *Quiz 1, Q5*

What is the role of a Process Control Block (PCB)?

- **[ ] A.** It holds the executable code of the process.
- **[ ] B.** It links all processes in a queue.
- **[✓] C.** It contains information about each process, such as state and register values.
- **[ ] D.** It handles memory allocation for processes.

**Answer:** `C`

**Explanation:** A PCB (`struct task_struct` in Linux) is the kernel data structure storing per-process metadata: process state, PID, program counter, CPU registers, scheduling info, memory limits, and open files list.

---

### 24. [Single Choice] 01 OS Intro, Processes & IPC / *Quiz 1, Q6*

Which system call returns the process ID (PID) of the invoking process?

- **[ ] A.** `exec()`
- **[ ] B.** `sched()`
- **[✓] C.** `getpid()`
- **[ ] D.** `fork()`

**Answer:** `C`

**Explanation:** `getpid()` returns the calling process's own PID. (`getppid()` returns its parent's PID.)

---

### 25. [Select ALL That Apply] 01 OS Intro, Processes & IPC / *Quiz 1, Q7, Q8*

`fork()` is called once and succeeds. How many times does it return, and which return values are correct?

- **[✓] A.** It returns **2** times total (once in the parent, once in the child)
- **[✓] B.** The parent receives the child's PID
- **[ ] C.** The child receives the parent's PID
- **[✓] D.** The child receives `0`
- **[ ] E.** The parent receives `0`

**Answer:** `A,B,D`

**Explanation:** **"Called once, returns twice"**: on success, `fork()` returns **2 times** — returning `0` to the newly created **child** and returning the **child's PID (> 0)** to the **parent** (or `-1` in the parent only on error).

---

### 26. [Single Choice] 01 OS Intro, Processes & IPC / *Quiz 1, Q9*

What is the difference between a **program** and a **process**?

- **[ ] A.** A process may have multiple running programs.
- **[ ] B.** A program is an active entity, and a process is a passive entity.
- **[✓] C.** A program is stored on disk, while a process is in memory and actively running.
- **[ ] D.** A process can exist without a program.

**Answer:** `C`

**Explanation:** A **program** is a passive entity (executable file stored on disk). A **process** is an active entity (a program loaded into memory and in execution). One program can be launched into multiple independent processes.

---

### 27. [Single Choice] 01 OS Intro, Processes & IPC / *Quiz 1, Q11*

In shared memory IPC, where does the shared memory segment reside?

- **[ ] A.** On the hard disk
- **[ ] B.** In the operating system kernel
- **[✓] C.** In the address space of the process that created the shared memory
- **[ ] D.** In cloud storage

**Answer:** `C`

**Explanation:** A shared-memory region resides **in the address space of the process creating the shared memory segment**; other communicating processes must attach it to their own address spaces (requiring OS agreement to relax normal process isolation).

---

### 28. [Single Choice] 01 OS Intro, Processes & IPC / *Quiz 1, Q12*

Which of the following POSIX functions adds a message to a message queue?

- **[✓] A.** `mq_send()`
- **[ ] B.** `mq_receive()`
- **[ ] C.** `mq_open()`
- **[ ] D.** `mq_unlink()`

**Answer:** `A`

**Explanation:** In `<mqueue.h>`: `mq_open()` opens/creates a queue, `mq_send(mqdes, msg_ptr, msg_len, msg_prio)` enqueues a message with a priority level, `mq_receive()` dequeues a message, `mq_close()` closes the descriptor, and `mq_unlink()` deletes the queue.

---

### 29. [Single Choice] 01 OS Intro, Processes & IPC / *Quiz 1, Q13*

What are the two primary models of Inter-Process Communication (IPC)?

- **[ ] A.** Sockets and signals
- **[✓] B.** Shared memory and message passing
- **[ ] C.** Multithreading and multiprocessing
- **[ ] D.** Files and semaphores

**Answer:** `B`

**Explanation:** The two fundamental IPC models are **Shared Memory** and **Message Passing**.

---

### 30. [Single Choice] 01 OS Intro, Processes & IPC / *Quiz 1, Q14*

Which IPC facility is used for sending unstructured **data streams** (byte streams)?

- **[ ] A.** Socket
- **[✓] B.** Pipe and FIFO
- **[ ] C.** Message queue
- **[ ] D.** Shared Memory

**Answer:** `B`

**Explanation:** **Pipe and FIFO (named pipe)** implement byte-oriented **data streams**, whereas POSIX message queues carry structured whole messages and shared memory exposes raw random-access bytes.

---

### 31. [Single Choice] 01 OS Intro, Processes & IPC / *Practice*

Which statement about OS kernel structures is **correct**?

- **[ ] A.** A microkernel runs file systems and device drivers inside kernel space for higher speed.
- **[ ] B.** Loading a Linux Kernel Module (LKM) at runtime provides the same fault isolation as a microkernel.
- **[✓] C.** Linux uses a monolithic and modular kernel, allowing runtime extensibility via modules without gaining fault isolation.
- **[ ] D.** In a monolithic kernel, every system service call requires IPC between user-space servers.

**Answer:** `C`

**Explanation:** **Linux uses a monolithic and modular kernel**: Loadable Kernel Modules (`lsmod`) allow extending the kernel at runtime without rebooting, but **no fault isolation is gained** because modules still execute in kernel space (a buggy driver can panic the entire kernel). Microkernels (Minix3, QNX) achieve fault isolation at the cost of IPC overhead; hybrid kernels include macOS and Windows NT.

**Note:** Modularity does not provide fault isolation. Loadable kernel modules still execute inside kernel space.

---

### 32. [Single Choice] 01 OS Intro, Processes & IPC / *Practice*

How do Linux **containers** achieve isolation among applications running on the same physical host?

- **[ ] A.** By running a separate guest OS kernel per container on top of a hardware hypervisor (Intel VT-x / AMD-V).
- **[✓] B.** Inside a single shared OS kernel using Linux namespaces (for visibility) and cgroups (for resource limits).
- **[ ] C.** By dedicating a separate physical CPU core and RAM module to each container.
- **[ ] D.** By translating container system calls into microkernel IPC messages.

**Answer:** `B`

**Explanation:** **Virtualization** provides "one machine, many OSes" via a *hypervisor* (Intel VT-x / AMD-V, e.g., Amazon EC2). **Containers** (Docker, Kubernetes) provide "one OS, many isolated worlds" inside **one shared kernel** using **namespaces** (isolating what a process sees) and **cgroups** (limiting what it consumes).

---

### 33. [Single Choice] 01 OS Intro, Processes & IPC / *Practice*

In the Linux kernel, how are all active Process Control Blocks (PCBs) organized?

- **[ ] A.** As a red-black tree of `pcb_node` structs in `<unistd.h>`.
- **[ ] B.** As a fixed-size static array of `process_t` structs indexed by PID.
- **[✓] C.** As a circular doubly linked list of `task_struct` structures defined in `<include/linux/sched.h>`.
- **[ ] D.** As a singly linked FIFO queue of `sched_entity` structures.

**Answer:** `C`

**Explanation:** Linux represents every process with `struct task_struct` (defined in `<include/linux/sched.h>`) and links all active processes in a **circular doubly linked list** (the task list).

**Note:** Do not confuse the global task list (a circular doubly linked list of task_struct) with the CFS/EEVDF runqueue (a red-black tree of sched_entity nodes).

---

### 34. [Single Choice] 01 OS Intro, Processes & IPC / *Practice*

Which statement best explains why frequent context switching degrades performance, and how it can be monitored on Linux?

- **[ ] A.** The direct cost of saving CPU registers always dominates over cache effects; monitor with `lsmod`.
- **[✓] B.** The indirect cost—resuming with a cold cache and cold TLB—is usually larger than the direct register/scheduler cost; monitor with `vmstat` (`cs`) or `/proc/PID/status`.
- **[ ] C.** Decreasing the time quantum reduces context-switch overhead by keeping caches warm; monitor with `df`.
- **[ ] D.** Context switching changes only the program counter and leaves virtual memory mappings untouched.

**Answer:** `B`

**Explanation:** A context switch incurs a **direct cost** (saving and restoring registers plus running the scheduler, typically microseconds) and an **indirect cost (usually larger)**: the incoming process resumes with a **cold cache and cold TLB**. Context switches can be monitored system-wide via `vmstat` (`cs`) and per-process via `/proc/PID/status` (`voluntary_ctxt_switches` and `nonvoluntary_ctxt_switches`).

---

### 35. [Select ALL That Apply] 01 OS Intro, Processes & IPC / *Practice*

Select **all** correct statements about UNIX/Linux process creation and termination:

- **[✓] A.** On Linux, `fork()` copies the parent's page tables and marks pages Copy-on-Write (CoW), physically copying a page only on the first write.
- **[✓] B.** `clone()` offers finer control over what is shared between parent and child, uses a separate stack, and begins child execution at a specified function `fn`.
- **[✓] C.** A process that has terminated while its parent has not yet called `wait()` is a zombie.
- **[ ] D.** A process whose parent terminated before calling `wait()` is a zombie.

**Answer:** `A,B,C`

**Explanation:** **A ✓** Linux uses Copy-on-Write for `fork()`.
**B ✓** Linux `clone(fn, stack, flags, arg, ...)` provides granular sharing flags, uses a separate stack, and starts execution at `fn`.
**C ✓** A terminated child whose parent has not yet called `wait()` is a zombie.
**D ✗** A child whose parent died without calling `wait()` is an **orphan**, not a zombie.

---

### 36. [Select ALL That Apply] 01 OS Intro, Processes & IPC / *Practice*

Select **all** correct statements about POSIX/UNIX IPC mechanisms:

- **[✓] A.** Ordinary pipes are unidirectional and require a parent–child relationship between communicating processes.
- **[✓] B.** For a Named Pipe (FIFO), `open()` blocks until both ends are opened, and `write()` blocks when the buffer (64 KiB by default) is full.
- **[✓] C.** POSIX message queues (`<mqueue.h>`) transmit structured whole messages and support different priority levels.
- **[ ] D.** Shared memory provides implicit synchronization between producer and consumer processes.

**Answer:** `A,B,C`

**Explanation:** **A ✓** Ordinary pipes are unidirectional and require a parent–child relationship.
**B ✓** FIFOs provide two forms of implicit synchronization: `open()` waits for both ends, and `write()`/`read()` block on a full (64 KiB) or empty buffer.
**C ✓** POSIX message queues deliver structured messages with priority levels.
**D ✗** Shared memory has **no implicit synchronization**; communicating processes must synchronize explicitly.

---

### 37. [Code Output] 01 OS Intro, Processes & IPC / *Practice*

Assume `fork()` succeeds with parent PID = 100 and child PID = 101:

```c
printf("A: %d\n", getpid());
pid_t pid = fork();
if (pid == 0) {
    printf("B: %d\n", pid);
} else {
    printf("C: %d\n", pid);
    wait(NULL);
}
printf("D: %d\n", getpid());
```

(1) Which lines have **deterministic** order, and which two have **nondeterministic** relative order?
(2) Write one valid complete output.

**Answer:** **Deterministic:** `A: 100` is first; `D: 101` is always after `B: 0` and before `D: 100` (last).
**Nondeterministic:** relative order of `B: 0` and `C: 101`.

**Explanation:** 1. `A: 100` prints before `fork()`, so it is always first. After `fork()`, the scheduler may run parent or child first, so `B: 0` and `C: 101` can appear in either order. Because the parent blocks on `wait(NULL)` before reaching line `D`, the child always prints `D: 101` and exits before the parent prints `D: 100`.

2. Valid output example:

```c
A: 100
C: 101
B: 0
D: 101
D: 100
```

---

### 38. [Code Output] 01 OS Intro, Processes & IPC / *Practice*

Consider this ordinary pipe demo where the parent **forgot** `close(fd[1])`:

```c
int fd[2];
pipe(fd);
if (fork() == 0) {
    close(fd[0]);
    write(fd[1], "hi\n", 3);
    close(fd[1]);
    _exit(0);
}
// missing close(fd[1]); in parent
char buf[64]; ssize_t n;
while ((n = read(fd[0], buf, sizeof buf)) > 0)
    write(STDOUT_FILENO, buf, n);
close(fd[0]);
wait(NULL);
```

(1) Which descriptor is the read end vs. write end?
(2) What happens at runtime due to the missing `close(fd[1])`?

**Answer:** (1) **`fd[0]` = read end, `fd[1]` = write end**.
(2) Parent prints `hi` and then **blocks/hangs forever** on `read()` (never sees EOF; child stays a zombie).

**Explanation:** 1. `fd[0]` is always the **read** end and `fd[1]` is always the **write** end (think `0 = stdin`, `1 = stdout`).
2. A pipe reader receives `EOF` (`read() == 0`) **only after all write file descriptors** to the pipe are closed. Because the parent still holds `fd[1]` open, the kernel waits forever for more input, the `while` loop hangs, and `wait(NULL)` is never reached (leaving the exited child as a **zombie**).

---

### 39. [Formula & Concept] 01 OS Intro, Processes & IPC / *Core Concept*

**Linux Inspection Commands (Module 1):** State what each command or path inspects:

- `lsmod`
- `strace <cmd>`
- `top -H`, `ps -L`, and `/proc/<pid>/task/`

**Answer:** `lsmod` = loaded kernel modules (LKMs); `strace` = system calls issued by a process; `top -H` / `ps -L` / `/proc/<pid>/task/` = individual threads (TIDs) inside processes.

**Explanation:**

| Command / Path | What It Inspects |
| --- | --- |
| `lsmod` | Lists currently loaded Linux Kernel Modules (LKMs) |
| `strace ` | Traces every Linux system call issued by a process |
| `top -H`, `ps -L`, `/proc//task/` | Displays individual threads (TIDs) belonging to a process |

---

### 40. [Formula & Concept] 01 OS Intro, Processes & IPC / *Core Concept*

**Kernel Entry Mechanisms:** Compare **Interrupt**, **Trap**, and **Fault** (timing + examples), and state the hardware **mode bit** values in Dual-Mode Operation.

**Answer:** **Interrupt:** Asynchronous (timer, disk, keyboard). **Trap:** Synchronous (`syscall`). **Fault:** Synchronous (page fault, divide-by-zero). **Mode bit:** `1` = User, `0` = Kernel.

**Explanation:**

| Mechanism | Timing | Examples |
| --- | --- | --- |
| Interrupt | Asynchronous | Timer fired, disk I/O finished, keyboard pressed |
| Trap | Synchronous | `syscall` instruction (system call) |
| Fault | Synchronous | Page fault, divide-by-zero error |

**Dual-Mode Bit:** User mode = `mode bit = 1` → trap/interrupt sets `mode bit = 0` (Kernel mode) → return resets `mode bit = 1`. Hardware path on interrupt: finish current instruction → index **interrupt vector table** → switch to kernel mode → run handler → restore state & return.

---

### 41. [Formula & Concept] 01 OS Intro, Processes & IPC / *Core Concept*

**IPC Master Comparison Table:** Compare **Shared Memory**, **Ordinary Pipe**, **Named Pipe (FIFO)**, and **POSIX Message Queue** across direction, synchronization, data model, throughput, and key POSIX APIs.

**Answer:** **Shared Mem:** Bidirectional, *no sync*, raw bytes, **highest throughput**. **Pipe/FIFO:** 1-way, implicit sync, byte stream. **POSIX Msg Queue:** 1-way, implicit sync, structured + priority.

**Explanation:**

| IPC | Direction | Synchronization | Data Model | Key POSIX APIs |
| --- | --- | --- | --- | --- |
| Shared Memory | Bidirectional | None (explicit needed) | Raw bytes, random access (highest throughput) | `shm_open()`, `ftruncate()`, `mmap()`, `shm_unlink()` |
| Pipe | One-way (parent–child) | Implicit: blocks when full/empty | Byte stream | `pipe(fd)` (`fd[0]`=R, `fd[1]`=W), `read()`, `write()` |
| FIFO | One-way per FIFO (unrelated OK) | Implicit: `open()` waits for both ends + 64 KiB full/empty | Byte stream | `mkfifo()`, `open()`, `read()`, `write()`, `unlink()` |
| POSIX Msg Queue | One-way per queue | Implicit; messages queue up | Structured whole messages + priorities | `mq_open()`, `mq_send()`, `mq_receive()`, `mq_getattr()`, `mq_unlink()` |

---

### 42. [Formula & Concept] 01 OS Intro, Processes & IPC / *Core Concept*

**C Process Memory Layout:** Order the memory segments of a C process from **Low Memory → High Memory** and map each item to its segment: executable code (`main()`), initialized global `int y = 15;`, uninitialized global `int x;`, `malloc()`, local variables (`int i`), and `argc`/`argv`.

**Answer:** Low → High: **Text** (`main()`) → **Initialized Data** (`int y = 15`) → **Uninitialized Data** (`int x`) → **Heap ↑** (`malloc()`) → **Stack ↓** (locals `int i`) → **`argc, argv`**.

**Explanation:** **Memory Layout (Low → High):**

- **Text:** Executable machine code (`main()` instructions)
- **Initialized Data:** Initialized globals and statics (`int y = 15;`)
- **Uninitialized Data:** Uninitialized globals and statics (`int x;`)
- **Heap (grows upward ↑):** Runtime dynamic allocations (`malloc()`)
- **Stack (grows downward ↓):** Function call frames and local variables (`int i`, `int *values`); limited in size (typically **8 MB** by default on Linux), so deep recursion or oversized local arrays cause *stack overflow* — allocate large structures on the heap instead
- **`argc, argv`:** Command-line arguments at the top of high memory

---

### 43. [Formula & Concept] 01 OS Intro, Processes & IPC / *Core Concept*

**CPU Utilization & Multiprogramming Overlap:** State the **CPU Utilization** formula, and explain with a numeric example how multiprogramming increases utilization when processes wait for I/O.

**Answer:** `CPU Util (%) = (Time CPU was used) / (Total Time)`. Running 3 processes (A, B, C) sequentially while waiting on I/O yields `15/25 = 60%`; interleaving them via multiprogramming finishes the same 15 ms of CPU work in 16 ms (`15/16 = 93.75%`).

**Explanation:** **Formula:** `CPU Utilization (%) = (Time that CPU was used) / (Total Time)`.

- **Sequential execution (non-multiprogrammed):** Running 3 processes (A, B, C) one after another leaves the CPU idle during I/O waits (e.g., 15 ms busy out of 25 ms total → `15/25 = 60%`).
- **Multiprogramming (interleaved):** When one process blocks for I/O, the OS switches the CPU to another ready process, compressing idle gaps so the same 15 ms of CPU work finishes in 16 ms total (`15/16 = 93.75%`).

---

### 44. [Formula & Concept] 01 OS Intro, Processes & IPC / *Core Concept*

**I/O Subsystem — Device Driver vs. Device Controller:** Distinguish a **device driver** from a **device controller** (software vs. hardware and responsibilities), and list the **4 main kernel I/O services**.

**Answer:** **Device driver (software):** uniform OS–hardware interface translating OS calls (e.g., `read()`) into controller commands. **Device controller (hardware):** controls the device and sends **interrupts** to the CPU.
**4 Kernel I/O Services:** I/O scheduling, buffering & caching, error handling, I/O protection.

**Explanation:**

- **Device driver (software):** Kernel software providing a uniform interface between the OS and hardware; translates generic OS operations (e.g., `read()`) into device-specific controller commands.
- **Device controller (hardware):** Hardware unit that receives commands from the driver, operates the physical device, and raises **interrupts** to notify the CPU when operations complete.
- **4 Main Kernel I/O Services:** (1) **I/O scheduling** (e.g., disk requests), (2) **buffering & caching** (bridging speed differences), (3) **error handling** (buffer overflow, disk crash, faulty pages), and (4) **I/O protection** (all I/O via system calls; protected ports and memory-mapped I/O).

**Note:** Context switching is NOT one of the 4 kernel I/O services — it belongs to CPU scheduling / process management.

---

### 45. [Formula & Concept] 01 OS Intro, Processes & IPC / *Core Concept*

**Multitasking & Context-Switch Overhead:**
(1) Distinguish **preemptive** vs. **cooperative multitasking**.
(2) Give **2 ways** to reduce context-switch overhead.

**Answer:** (1) **Preemptive:** OS enforces a time limit (timer interrupt) to switch tasks. **Cooperative:** processes voluntarily relinquish the CPU.
(2) **Reduce overhead:** (a) hardware support for saving/restoring processor state, (b) increasing the interval between switches (larger scheduling quantum).

**Explanation:**

- **Preemptive multitasking:** Uses a hardware timer/time limit so the OS can forcibly switch the CPU away from a running process.
- **Cooperative multitasking:** Relies on running processes voluntarily yielding the CPU (a misbehaving process can monopolize the CPU).
- **2 Ways to Reduce Context-Switch Overhead:** (1) **Hardware support** for saving and restoring CPU registers/state (lowering direct cost), and (2) **increasing the interval between switches** (larger scheduling quantum, reducing switch frequency and cold-cache/TLB penalties).

---

### 46. [Single Choice] 01 OS Intro, Processes & IPC / *2024 Sample Exam (Set A)*

Among the four main sections of a process in memory, which section stores **temporary data** when invoking functions (local variables, function parameters, return addresses)?

- **[ ] A.** Text section
- **[ ] B.** Heap section
- **[✓] C.** Stack section
- **[ ] D.** Data section

**Answer:** `C`

**Explanation:** The **stack section** holds temporary per-call activation frames (function parameters, return addresses, and local variables). By contrast, the **text section** holds executable machine code, the **data section** holds global and static variables, and the **heap section** holds memory dynamically allocated at run time (e.g., via `malloc()`).

**Note:** Do not confuse heap (dynamically allocated at runtime) with stack (temporary function-call data).

---

### 47. [Select ALL That Apply] 01 OS Intro, Processes & IPC / *2024 Sample Exam (Set B)*

Which inter-process communication (IPC) model(s) listed below can **only** be used for processes running on the **same machine**?

- **[✓] A.** Pipe
- **[✓] B.** POSIX message queue
- **[✓] C.** Shared memory
- **[ ] D.** Socket

**Answer:** `A,B,C`

**Explanation:** **Pipes**, **POSIX message queues**, and **shared memory** all operate through local kernel structures or RAM on a single host and therefore only connect processes on the same machine. **Sockets** provide a network-capable endpoint abstraction that works both locally and across different machines over a network.

**Note:** Sockets can communicate across a network as well as locally, so socket is NOT limited to the same machine.

---

### 48. [Code Output] 01 OS Intro, Processes & IPC / *2024 Sample Exam (Set B)*

What are the outputs at **LINE A** and **LINE B**? Explain how you reach those values.

```c
int value = 100;
int main() {
    value += 10;
    pid_t pid = fork();
    if (pid == 0) {
        value += 10;
        printf("Value1 = %d", value); /* LINE A */
        return 0;
    } else if (pid > 0) {
        wait(NULL);
        printf("Value2 = %d", value); /* LINE B */
        return 0;
    }
}
```

**Answer:** **LINE A (child):** `Value1 = 120`
**LINE B (parent):** `Value2 = 110`

**Explanation:**

- Before `fork()`, the parent executes `value += 10`, raising `value` from `100` to `110`.
- `fork()` duplicates the process address space (logically copied via copy-on-write), so both parent and child start with `value = 110`.
- In the child (`pid == 0`), `value += 10` modifies only the child's private copy to `120`, printing `Value1 = 120` at LINE A and exiting.
- The parent (`pid > 0`) waits via `wait(NULL)` until the child finishes, then prints its own unmodified copy `Value2 = 110` at LINE B.

**Note:** Watch closely for mutations placed BEFORE fork(): the parent prints 110 (not 100), while the child's post-fork mutation does not affect the parent.

---

## 02 Threads & Concurrency (23 questions)

### 1. [Single Choice] 02 Threads & Concurrency / *2023-01, Quiz 2*

In which multithreading model: (1) the entire process will block if a single thread makes a blocking system call, and (2) multiple threads are allowed to run in parallel on multiprocessors?

- **[ ] A.** 1: one-to-one, 2: many-to-one
- **[ ] B.** 1: one-to-one, 2: many-to-many
- **[ ] C.** 1: one-to-many, 2: one-to-one
- **[✓] D.** 1: many-to-one, 2: one-to-one

**Answer:** `D`

**Explanation:** In **Many-to-One**, all user threads map to a single kernel thread, so one blocking syscall blocks the **entire process** and there is no multicore parallelism. In **One-to-One** (Linux, Windows), each user thread maps to its own kernel thread, allowing true multicore parallelism.

---

### 2. [Select ALL That Apply] 02 Threads & Concurrency / *2024-01, Q6*

Which of the following multithreading model(s) allow(s) multiple threads to run in parallel on multiprocessors?

- **[ ] A.** Many-to-One model
- **[ ] B.** One-to-Many model
- **[✓] C.** Many-to-Many model
- **[✓] D.** One-to-One model

**Answer:** `C,D`

**Explanation:** Both **Many-to-Many** (**C**) and **One-to-One** (**D**) map user threads onto multiple kernel threads, enabling simultaneous execution across multiple CPU cores. Many-to-One has only 1 kernel thread (no parallelism), and One-to-Many is not a valid model.

---

### 3. [Single Choice] 02 Threads & Concurrency / *Mock Exam, 2025-01, 2025-04, 2026-01, 2026-04*

Which multithreading model below is **NOT** commonly used for mapping user threads to kernel threads?

- **[ ] A.** one-to-one
- **[✓] B.** one-to-many
- **[ ] C.** many-to-one
- **[ ] D.** many-to-many

**Answer:** `B`

**Explanation:** The three standard multithreading models are **Many-to-One**, **One-to-One**, and **Many-to-Many**. **One-to-Many** does not exist as a standard mapping model.

**Note:** Option ordering varies across exams, so verify the model name ('one-to-many' is not a standard mapping model) rather than memorizing the letter.

---

### 4. [Select ALL That Apply] 02 Threads & Concurrency / *2025-04, 2026-01, 2026-04*

Threads inside one process share many resources. Select all option(s) below that threads **share** inside a process.

- **[✓] A.** Code section
- **[ ] B.** Stack
- **[ ] C.** Program Counter (PC)
- **[ ] D.** Registers

**Answer:** `A`

**Explanation:** Threads within the same process **share** the **code (text) section**, data section (globals), heap, open files, and PID. Each thread keeps its own private **stack**, **program counter (PC)**, **register set**, and **TID**.

**Note:** Even in a multi-select ('Select all') format, only one option here (Code section) is shared across threads.

---

### 5. [Select ALL That Apply] 02 Threads & Concurrency / *Midterm, Q3*

Which description(s) are correct about threads and the three multithreading models?

- **[✓] A.** Threads in a process share the heap, globals, and open files.
- **[✓] B.** Each thread has its own stack and register set.
- **[✓] C.** In the many-to-one model, one thread's blocking syscall can block the whole process.
- **[✓] D.** The one-to-one model enables true parallelism on multicore.

**Answer:** `A,B,C,D`

**Explanation:** **All four statements are correct**: threads share address-space resources (heap, globals, code, open files) while keeping private execution state (stack, PC, registers, TID); Many-to-One blocks the whole process on a blocking syscall; and One-to-One supports true multicore parallelism.

---

### 6. [Select ALL That Apply] 02 Threads & Concurrency / *Midterm, Q4, Quiz 2*

Amdahl's law and parallelism are introduced in modeling speedup in parallel applications. Choose all correct answer(s).

- **[✓] A.** Concurrency is possible on one core; parallelism needs at least 2 cores.
- **[✓] B.** If 20% of a program is serial, the maximum speedup is 5×.
- **[✓] C.** Data parallelism always applies the same operation across data partitions.
- **[ ] D.** Adding cores always yields speedup.

**Answer:** `A,B,C`

**Explanation:** **A ✓** Concurrency works on 1 core via time-sharing; parallelism requires ≥ 2 cores.
**B ✓** By Amdahl's Law, maximum speedup as *N* → ∞ is `1 / S = 1 / 0.20 = 5×`.
**C ✓** Data parallelism distributes subsets of the same data across cores with the same operation.
**D ✗** A 100% serial program (or one dominated by synchronization overhead) gains no speedup from extra cores.

---

### 7. [Code Output] 02 Threads & Concurrency / *Midterm, Q17*

Read the program (`__thread` indicates Thread-Local Storage):

```c
int g = 0;
__thread int t = 0;

void *work(void *arg) {
    int id = *(int *)arg;
    g += id;
    t += id;
    printf("id=%d g=%d t=%d\n", id, g, t);
    return NULL;
}

int main(void) {
    pthread_t th[3];
    int ids[3] = {1, 2, 3};
    for (int i = 0; i < 3; i++) {
        pthread_create(&th[i], NULL, work, &ids[i]);
        pthread_join(th[i], NULL);
    }
    t += 100;
    printf("main g=%d t=%d\n", g, t);
    return 0;
}
```

(a) Write the exact output.
(b) Suppose all three `pthread_join` calls are moved into a separate loop after all three `pthread_create` calls. Which parts of the output are no longer guaranteed, and which stay the same? Justify each.

**Answer:** **(a) Output:**
`id=1 g=1 t=1`
`id=2 g=3 t=2`
`id=3 g=6 t=3`
`main g=6 t=100`

**(b) No longer guaranteed:** line order of `id=1,2,3` & all printed values of `g` (data race/lost updates). **Stays the same:** each thread's `id` and `t` (`t=1,2,3` and `main t=100`), plus `main` always prints last (4 lines total).

**Explanation:** **(a)** Because `pthread_join()` is inside the loop, threads run strictly in order 1 → 2 → 3. Shared global `g` accumulates `0→1→3→6`. Each thread gets its own zero-initialized `__thread int t`, so workers print `t=1, 2, 3` and `main` prints `t=100`.
**(b)** Moving joins after creation lets the 3 workers run concurrently: (1) scheduler interleaving makes worker print order nondeterministic; (2) concurrent unsynchronized `g += id` is a **data race** (non-atomic load-add-store), so intermediate and even final `g` in `main` may be < 6 due to lost updates. Conversely, each thread reads its own immutable `ids[i]` and modifies its private TLS `t` (zero race), and `main` joins all workers before printing last.

---

### 8. [Code Output] 02 Threads & Concurrency / *Midterm, Q18*

Read this multithreaded + `fork()` program:

```c
int x = 10;
void *add(void *arg) {
    x += *(int *)arg;
    return NULL;
}
int main(void) {
    pthread_t t;
    int five = 5, seven = 7;
    pthread_create(&t, NULL, add, &five);
    pthread_join(t, NULL);
    pid_t pid = fork();
    if (pid == 0) {
        pthread_create(&t, NULL, add, &seven);
        pthread_join(t, NULL);
        printf("child: x=%d\n", x);
        exit(0);
    }
    waitpid(pid, NULL, 0);
    x *= 2;
    printf("parent: x=%d\n", x);
    return 0;
}
```

(a) Write the output.
(b) Over the whole run, how many total processes and total threads exist (including each process's main thread)?
(c) If the parent did **not** join its first thread before `fork()`, how many threads would the child start with?

**Answer:** (a) `child: x=22` then `parent: x=30`.
(b) **2 processes**, **4 threads** total.
(c) **1 thread** (only the thread calling `fork()`).

**Explanation:** **(a)** Parent runs and joins `add(&five)` → `x = 15`. Then `fork()` copies `x = 15` into the child's separate address space. Child runs and joins `add(&seven)` → `x = 22`, prints `child: x=22`, and exits. Parent returns from `waitpid()`, computes `x *= 2` (`15 × 2 = 30`), and prints `parent: x=30`.
**(b)** **2 processes** (parent + child) and **4 threads** (parent main + parent `add(&five)` + child main + child `add(&seven)`).
**(c)** Under **POSIX `fork()`** semantics, only the **calling thread** is duplicated in the child process → child starts with **1 thread**.

---

### 9. [Code Output] 02 Threads & Concurrency / *Quiz 2, Q1, Q4, Q5*

Given the C program below (shown with `N = 13`; also consider the variant `N = 8`):

```c
#define N 13
int value = 0;

void *thread_func(void *param) {
    value++;
    pthread_exit(0);
}

int main(int argc, char *argv[]) {
    pid_t pid;
    pthread_t tid;
    pthread_attr_t attr;

    pid = fork();
    if (pid == 0) {
        pthread_attr_init(&attr);
        for (int i = 0; i < N; i++) {
            pthread_create(&tid, &attr, thread_func, NULL);
            pthread_join(tid, NULL);
        }
        printf("CHILD: value = %d\n", value);
    } else if (pid > 0) {
        wait(NULL);
        printf("PARENT: value = %d\n", value);
    }
    return 0;
}
```

(1) What are the exact values printed for `CHILD: value = ?` and `PARENT: value = ?` (for `N = 13`, and for `N = 8`)?
(2) What happens if `pthread_join()` is moved into a **second loop** after creating all `N` threads?

**Answer:** (1) **`CHILD: value = 13`** (or **`8`** when `N = 8`); **`PARENT: value = 0`**.
(2) Moving `pthread_join()` after the loop makes `CHILD` **nondeterministic** (`1 ≤ value ≤ N`, data race / lost updates); `PARENT` is still **`0`**.

**Explanation:** **(1) Sequential (join inside loop):** Each iteration creates one thread and immediately blocks on `pthread_join()` before starting the next. With no concurrency, the result is deterministic: `value = N` (`13` for `N = 13`, or `8` for `N = 8`). Because `fork()` gives the parent an isolated address space (CoW), the parent's `value` stays **`0`**.
**(2) Concurrent (join in a second loop):** All `N` threads concurrently execute non-atomic `value++` (load → add 1 → store), creating a **data race** with possible lost updates (`1 ≤ value ≤ N`). The parent's copy still remains **`0`**.

---

### 10. [Single Choice] 02 Threads & Concurrency / *Quiz 2, Q3*

Which type of parallelism distributes subsets of the **same data** across multiple cores, performing the **same operation** on each subset?

- **[ ] A.** Process parallelism
- **[ ] B.** Task parallelism
- **[ ] C.** Model parallelism
- **[✓] D.** Data parallelism

**Answer:** `D`

**Explanation:** **Data parallelism** splits the same dataset across cores and runs the *same operation* on each chunk. **Task parallelism** distributes threads across cores where each performs a *unique operation* (e.g., `Max()`, `Min()`, `Avg()`, `Sum()`).

---

### 11. [Single Choice] 02 Threads & Concurrency / *Quiz 2, Q7*

What is the difference between **concurrency** and **parallelism**?

- **[ ] A.** Concurrency and parallelism are the same concepts.
- **[ ] B.** Concurrency is supported only on multi-core systems, while parallelism is supported on single-core systems.
- **[✓] C.** Concurrency allows tasks to make progress without simultaneous execution, while parallelism is performing multiple tasks simultaneously.
- **[ ] D.** Concurrency is performing multiple tasks simultaneously, while parallelism allows tasks to make progress without simultaneous execution.

**Answer:** `C`

**Explanation:** **Concurrency** supports more than one task making progress over an interval (possible on a single core via interleaving/time-sharing). **Parallelism** executes multiple tasks at the exact same instant (requires ≥ 2 cores).

---

### 12. [Single Choice] 02 Threads & Concurrency / *Quiz 2, Q8, Q9*

Which of the following is **NOT** a benefit of using threads?

- **[✓] A.** Resource isolation
- **[ ] B.** Lower overhead for context switching
- **[ ] C.** Reduced memory overhead
- **[ ] D.** Scalability

**Answer:** `A`

**Explanation:** Threads inside one process **share** memory (heap, globals, code, files), so they do **not** provide **resource isolation** (processes provide isolation). The four benefits of threads are: (1) **Responsiveness**, (2) **Resource sharing**, (3) **Economy** (lower creation, switching, and memory overhead), and (4) **Scalability** (improving concurrency and exploiting multiple cores).

---

### 13. [Single Choice] 02 Threads & Concurrency / *Practice*

If a parent thread creates short-lived worker threads with `pthread_create()` and does **not** need their return values, what should it do to ensure their thread resources are released promptly upon termination?

- **[ ] A.** Nothing; the OS automatically frees all thread resources as soon as `pthread_exit()` is called.
- **[ ] B.** Call `pthread_cancel()` immediately after `pthread_create()`.
- **[✓] C.** Call `pthread_detach()` (or `pthread_join()`) for each created thread.
- **[ ] D.** Call `wait(NULL)` in the main thread.

**Answer:** `C`

**Explanation:** The master thread **must** call either `pthread_join()` (if it wants the return value or synchronization) or `pthread_detach()` (so resources are freed automatically on exit) for every created thread; otherwise thread resources remain uncollected until the entire process terminates.

---

### 14. [Select ALL That Apply] 02 Threads & Concurrency / *Practice*

Select **all** correct statements about concurrency, parallelism, and Linux thread identity:

- **[✓] A.** Concurrency without parallelism is possible on a single-core CPU via time-sharing.
- **[ ] B.** Parallelism without concurrency is possible on a multi-core CPU.
- **[✓] C.** In a multithreaded Linux process, all threads share the same PID but each has a distinct kernel TID returned by `gettid()`.
- **[✓] D.** Task parallelism assigns threads on different cores to perform unique operations (e.g., `Max()`, `Min()`, `Avg()`, `Sum()`).

**Answer:** `A,C,D`

**Explanation:** **A ✓** Single-core time-sharing achieves concurrency without parallelism.
**B ✗** Parallelism implies simultaneous progress on multiple tasks, so parallelism without concurrency is not possible.
**C ✓** All threads in a Linux process share one PID but have unique kernel TIDs (`gettid()`, visible in `top -H` / `ps -L`).
**D ✓** Task parallelism assigns unique operations across cores.

---

### 15. [Select ALL That Apply] 02 Threads & Concurrency / *Practice*

Select **all** correct statements about threading issues in POSIX/Linux:

- **[✓] A.** Under POSIX, calling `fork()` in a multithreaded process duplicates only the calling thread in the child process.
- **[✓] B.** Calling `exec()` in a multithreaded process replaces the entire process, including all threads.
- **[✓] C.** Thread-Local Storage (`__thread` in C/C++, stored in `.tdata`/`.tbss`) gives each thread its own copy of a variable that persists across function invocations.
- **[ ] D.** Synchronous signals such as `SIGSEGV` are generated by external hardware events like pressing `Ctrl-C`.

**Answer:** `A,B,C`

**Explanation:** **A ✓** POSIX `fork()` clones only the calling thread.
**B ✓** `exec()` replaces the whole process including all threads.
**C ✓** TLS (`__thread`, placed in per-thread `.tdata`/`.tbss` sections) provides private per-thread variables that outlive single function calls (ideal for thread pools).
**D ✗** `SIGSEGV` (11) and `SIGILL` (4) are **synchronous** (caused by the process itself), whereas `SIGINT` (2, Ctrl-C) and `SIGKILL` (9) are **asynchronous** (external).

---

### 16. [Calculation] 02 Threads & Concurrency / *Quiz 2, Q10*

**Amdahl's Law:**

- A program is **10% serial**. What is the maximum speedup on infinitely many cores?
- A program has a **20% serial fraction** (*S* = 0.20). Compute the maximum speedup on **8 cores** and as *N* → ∞.

**Answer:** (1) **10×** (1 / 0.10).
(2) On 8 cores: **3.33×** (10/3); on ∞ cores: **5×** (1 / 0.20).

**Explanation:** Formula: `Speedup(N) ≤ 1 / (S + (1 − S) / N)`, where *S* is the serial fraction and *N* is the core count.

1. For *S* = 0.10, *N* → ∞: `1 / 0.10 = 10×`.
2. For *S* = 0.20, *N* = 8: `1 / (0.20 + 0.80 / 8) = 1 / (0.20 + 0.10) = 1 / 0.30 ≈ 3.33×`; as *N* → ∞: `1 / 0.20 = 5×`.
*Reference ceilings:* S = 5% → 20×; S = 25% → 4×; S = 50% → 2× (the serial fraction sets the asymptotic ceiling, not the core count).

---

### 17. [Code Output] 02 Threads & Concurrency / *Core Concept*

Assume Thread 1 and Thread 2 are scheduled on two separate CPUs and start at the exact same time. **At which timestamp will Thread 2 exit?**

```c
void *thread_func1(void *param) {
    int time_stamp = 0;
    while (1) {
        printf("Thread 1: timestamp %d \n", time_stamp);
        sleep(4);
        time_stamp += 4;
        if (time_stamp > 4) {
            pthread_cancel(target_thread);
            pthread_exit(NULL);
        }
    }
}

void *thread_func2(void *param) {
    int time_stamp = 0;
    target_thread = pthread_self();
    while (1) {
        printf("Thread 2: timestamp %d \n", time_stamp);
        sleep(1);
        time_stamp++;
    }
}
```

**Answer:** **`timestamp = 8`** (after Thread 1 completes two 4-second sleeps).

**Explanation:** **Trace:**

- At `t = 0`: Thread 1 prints `0` and calls `sleep(4)`; Thread 2 starts incrementing every 1 s.
- At `t = 4`: Thread 1 wakes up and sets `time_stamp = 4`. Because `4 > 4` is **false**, it does not cancel yet; it prints `4` and calls `sleep(4)` again.
- At `t = 8`: Thread 1 wakes up and sets `time_stamp = 8`. Now `8 > 4` is **true**, so it calls `pthread_cancel(target_thread)` and exits. Under **deferred cancellation** (`PTHREAD_CANCEL_DEFERRED`), Thread 2 periodically checks for cancellation and exits at **`timestamp = 8`**.

**Note:** Pay close attention to strict '>' versus '>='. At t = 4, 'time_stamp > 4' is still false, so cancellation fires at t = 8 rather than t = 4. Note the two cancellation modes: PTHREAD_CANCEL_ASYNCHRONOUS (immediate) and PTHREAD_CANCEL_DEFERRED (periodically checks whether it should be cancelled).

---

### 18. [Formula & Concept] 02 Threads & Concurrency / *Core Concept*

**Thread Pools:** How does a **thread pool** work, and what are its **two main benefits** compared to creating a new thread per request?

**Answer:** Pre-creates a pool of worker threads awaiting work: (1) **faster request servicing** (avoids creating a new thread each time) and (2) **bounds the maximum number of threads** in the application.

**Explanation:** A **thread pool** creates a number of worker threads at startup and places them in a pool waiting for work. When a request arrives, an available worker executes it and returns to the pool upon completion.

- **Slightly faster servicing:** Reusing an existing thread avoids per-request thread-creation latency.
- **Bounded thread count:** Caps the maximum number of threads so the application does not exhaust memory or CPU resources.
- **TLS synergy:** Thread-Local Storage (`__thread`) is especially useful in thread pools where the application does not control thread creation.

---

### 19. [Formula & Concept] 02 Threads & Concurrency / *Core Concept*

**POSIX/Linux Signals:**
(1) Distinguish **synchronous** vs. **asynchronous** signals and give two examples of each.
(2) Compare the process-level vs. thread-level calls for **sending** and **masking** signals.

**Answer:** (1) **Synchronous:** `SIGSEGV` (11), `SIGILL` (4). **Asynchronous:** `SIGINT` (2, Ctrl-C), `SIGKILL` (9).
(2) **Send:** `kill(pid, sig)` vs. `pthread_kill(thread, sig)`. **Mask:** `sigprocmask()` vs. `pthread_sigmask()`.

**Explanation:**

- **Synchronous signals:** Delivered to the same process/thread that caused the error — e.g., `SIGSEGV` (11, invalid memory reference) and `SIGILL` (4, illegal instruction).
- **Asynchronous signals:** Generated by events external to the running process — e.g., `SIGINT` (2, Ctrl-C) and `SIGKILL` (9, immediate termination).
- **Sending signals (`<signal.h>`):** `kill(pid_t pid, int sig)` targets a process; `pthread_kill(pthread_t thread, int sig)` targets a specific thread.
- **Masking signals:** `sigprocmask()` sets the signal mask at process level; `pthread_sigmask()` sets the per-thread signal mask.

---

### 20. [Formula & Concept] 02 Threads & Concurrency / *Core Concept*

**Multithreaded Signal Delivery & Thread Cancellation:**
(1) List the **4 options** for delivering a signal in a multithreaded process.
(2) Compare **deferred** (`PTHREAD_CANCEL_DEFERRED`) vs. **asynchronous** (`PTHREAD_CANCEL_ASYNCHRONOUS`) thread cancellation.

**Answer:** (1) Deliver to: (a) the thread to which the signal applies, (b) every thread, (c) certain threads, or (d) a dedicated signal-handling thread.
(2) **Deferred:** allows the target thread to periodically check whether it should be cancelled. **Asynchronous:** terminates the target thread immediately.

**Explanation:** **4 Multithreaded Signal Delivery Options:**

- Deliver the signal to the **thread to which the signal applies** (e.g., synchronous `SIGSEGV`).
- Deliver the signal to **every thread** in the process.
- Deliver the signal to **certain threads** in the process (respecting per-thread masks).
- Assign a **specific dedicated thread** to receive all signals for the process.

**Thread Cancellation (`pthread_setcanceltype()`):**

- `PTHREAD_CANCEL_DEFERRED`: Allows the target thread to periodically check whether it should be cancelled.
- `PTHREAD_CANCEL_ASYNCHRONOUS`: Terminates the target thread immediately.

---

### 21. [Single Choice] 02 Threads & Concurrency / *Practice Quiz, Q17*

What do threads within the same process share?

- **[ ] A.** Threads share only the code section.
- **[✓] B.** Threads share the code section, data section, and other OS resources such as open files.
- **[ ] C.** Each thread has its own code section and data section.
- **[ ] D.** Threads do not share any resources; each operates independently.

**Answer:** `B`

**Explanation:** Threads belonging to the same process share the **code (text) section**, **data section** (global and static variables), **heap**, and other OS resources such as **open files** and signals. Each thread keeps its own private **thread ID (TID)**, **program counter (PC)**, **register set**, and **stack**.

---

### 22. [Single Choice] 02 Threads & Concurrency / *Practice Quiz, Q18*

Which multithreading model allows each user-level thread to map to its own kernel thread?

- **[ ] A.** Many-to-One model
- **[ ] B.** One-to-Many model
- **[ ] C.** Many-to-Many model
- **[✓] D.** One-to-One model

**Answer:** `D`

**Explanation:** In the **One-to-One model** (used by Linux and Windows), each user-level thread maps directly to its own kernel thread. This enables true multicore parallelism and prevents a single blocking system call from blocking the entire process, at the cost of kernel-thread creation overhead per user thread.

---

### 23. [Single Choice] 02 Threads & Concurrency / *2024 Sample Exam (Set A)*

Which Pthreads API function is used for the parent (master) thread to **wait for a child thread to complete**?

- **[ ] A.** `pthread_detach()`
- **[ ] B.** `pthread_create()`
- **[ ] C.** `pthread_cancel()`
- **[✓] D.** `pthread_join()`

**Answer:** `D`

**Explanation:** `pthread_join()` blocks the calling thread until the specified target thread terminates and collects its exit status (analogous to `wait()` for processes). `pthread_create()` spawns a new thread, `pthread_detach()` marks a thread so its resources are reclaimed automatically on exit without joining, and `pthread_cancel()` requests thread cancellation.

**Note:** Forgetting to join (or detach) finished threads leaks thread resources; joining a detached thread is invalid.

---

## 03 CPU Scheduling (37 questions)

### 1. [Single Choice] 03 CPU Scheduling / *2023-01, Quiz 3*

Which scheduling algorithm associates each process with the length of its next CPU burst (and executes the process with the smallest burst time first)?

- **[ ] A.** First-Come, First-Served (FCFS) scheduling
- **[✓] B.** Shortest-Job-First (SJF) scheduling
- **[ ] C.** Priority scheduling
- **[ ] D.** Round-Robin (RR) scheduling

**Answer:** `B`

**Explanation:** **Shortest-Job-First (SJF)** schedules processes based on the length of their next CPU burst, selecting the smallest burst first.

---

### 2. [Single Choice] 03 CPU Scheduling / *2023-01, Q7*

Whenever the CPU becomes idle, the OS must select one of the processes in the `_____` to be executed.

- **[✓] A.** ready queue
- **[ ] B.** execution queue
- **[ ] C.** process queue
- **[ ] D.** waiting queue

**Answer:** `A`

**Explanation:** The CPU scheduler picks the next runnable process from the **ready queue** (processes resident in main memory in the `ready` state).

---

### 3. [Select ALL That Apply] 03 CPU Scheduling / *2024-01, Q11*

CPU-scheduling decisions may take place under which of the following circumstances?

- **[✓] A.** When a process switches from the running state to the waiting state.
- **[✓] B.** When a process switches from the running state to the ready state.
- **[✓] C.** When a process switches from the waiting state to the ready state.
- **[✓] D.** When a process terminates.

**Answer:** `A,B,C,D`

**Explanation:** All four transitions trigger scheduling decisions: **A & D** require no choice (a forced switch in **nonpreemptive** scheduling), whereas **B & C** involve preempting or selecting among runnable jobs (**preemptive** scheduling).

---

### 4. [Single Choice] 03 CPU Scheduling / *2024-01, Q12*

When designing a CPU scheduling algorithm, it is desirable to:

- **[ ] A.** minimize CPU utilization and throughput, and maximize turnaround time, waiting time, and response time.
- **[✓] B.** maximize CPU utilization and throughput, and minimize turnaround time, waiting time, and response time.
- **[ ] C.** maximize CPU utilization and turnaround time, and minimize throughput, waiting time, and response time.
- **[ ] D.** minimize waiting time and throughput, and maximize turnaround time, CPU utilization, and response time.

**Answer:** `B`

**Explanation:** **System metrics (maximize):** CPU utilization and throughput.
**Per-process metrics (minimize):** turnaround time, waiting time, and response time.

---

### 5. [Single Choice] 03 CPU Scheduling / *2024-01, Q13*

In which of the following scheduling algorithms is the average waiting time for processes to start execution often quite long?

- **[ ] A.** Shortest-Job-First
- **[ ] B.** Shortest-Remaining-Time-First
- **[✓] C.** First-Come, First-Served
- **[ ] D.** Priority

**Answer:** `C`

**Explanation:** **FCFS** suffers from the **convoy effect**: if one long CPU-bound process arrives first, all shorter processes wait behind it, causing very high average waiting time (for example, scheduling short jobs ahead of a long job can drop average waiting time from 17 to 3).

---

### 6. [Single Choice] 03 CPU Scheduling / *Mock Exam, Sec 1 Q3*

When evaluating CPU scheduling algorithms, which description below best matches **Turnaround Time**?

- **[ ] A.** The time spent in the waiting queue
- **[✓] B.** The time from arrival till completion
- **[ ] C.** The time from arrival till initial response
- **[ ] D.** The number of jobs during a period

**Answer:** `B`

**Explanation:** **Turnaround Time** = `T<sub>completion</sub> − T<sub>arrival</sub>` (**B**). Distractors: A = Waiting Time (in ready queue), C = Response Time, D = Throughput.

---

### 7. [Single Choice] 03 CPU Scheduling / *2025-01, 2025-04, 2026-01, 2026-04*

When evaluating CPU scheduling algorithms, which description below best matches the definition of **throughput**?

- **[ ] A.** The time spent in the waiting queue
- **[ ] B.** The time from arrival till completion
- **[ ] C.** The time from arrival till initial response
- **[✓] D.** The number of jobs during a period

**Answer:** `D`

**Explanation:** **Throughput** is the number of completed processes per unit time (`# completed jobs / makespan`).

---

### 8. [Select ALL That Apply] 03 CPU Scheduling / *2025-04, 2026-04*

Scheduling can be either *preemptive* or *nonpreemptive*. Which option(s) below are correct for **nonpreemptive** scheduling?

- **[✓] A.** When a CPU is allocated to a process, the process keeps the CPU until it terminates.
- **[✓] B.** When a CPU is allocated to a process, the process keeps the CPU until it switches from the running state to the waiting state.
- **[ ] C.** When a CPU is allocated to a process, the process may switch from the running state to the ready state.
- **[ ] D.** None

**Answer:** `A,B`

**Explanation:** Under **nonpreemptive** scheduling, a running process holds the CPU until it either **terminates** (**A**) or voluntarily blocks by switching **running → waiting** (**B**). Forcible preemption (`running → ready`, **C**) occurs only in *preemptive* scheduling.

---

### 9. [Single Choice] 03 CPU Scheduling / *2026-01, Sec 1 Q6*

Which scheduling algorithm most likely suffers from **starvation**?

- **[✓] A.** Shortest Job First (SJF)
- **[ ] B.** FCFS
- **[ ] C.** Round Robin
- **[ ] D.** Multilevel Queue Scheduling

**Answer:** `A`

**Explanation:** **SJF** (and SRTF) can starve long jobs indefinitely if shorter jobs continually arrive. FCFS and Round Robin are starvation-free, and multilevel queue/feedback scheduling avoids starvation when configured with appropriate inter-queue policies or aging.

---

### 10. [Single Choice] 03 CPU Scheduling / *2026-04, Sec 1 Q6*

Which scheduling algorithm most likely suffers from **starvation**?

- **[ ] A.** Multilevel Queue Scheduling
- **[ ] B.** FCFS
- **[ ] C.** Round Robin
- **[✓] D.** Priority Scheduling

**Answer:** `D`

**Explanation:** **Priority Scheduling** can starve low-priority processes indefinitely when higher-priority processes continually arrive. The standard solution is **aging** (gradually increasing the priority of long-waiting processes). Together with Priority Scheduling, **SJF** and **SRTF** are the classic starvation-prone algorithms.

---

### 11. [Calculation] 03 CPU Scheduling / *Mock Exam, Sec 4 Q1*

Using **Round-Robin (quantum = 2)**, draw the Gantt chart and calculate the average **turnaround time (TAT)** and **waiting time (WT)**:

| Process | Arrival Time | Burst Time | Priority |
| --- | --- | --- | --- |
| P1 | 0 | 8 | High |
| P2 | 2 | 3 | Medium |
| P3 | 2 | 2 | Medium |
| P4 | 4 | 1 | Low |

**Answer:** **Strict FIFO RR:** **Avg TAT = 7.75** (31/4), **Avg WT = 4.25** (17/4)
Gantt: `P1[0–2] → P2[2–4] → P3[4–6] → P1[6–8] → P4[8–9] → P2[9–10] → P1[10–14]`

**Explanation:** **Strict FIFO Queue Trace (new arrivals at `t` enqueued before preempted job):**

- `0–2`: P1 runs (rem 6); P2, P3 arrive at 2 → queue `[P2, P3, P1]`
- `2–4`: P2 runs (rem 1); P4 arrives at 4 → queue `[P3, P1, P4, P2]`
- `4–6`: P3 finishes (CT=6) → queue `[P1, P4, P2]`
- `6–8`: P1 runs (rem 4) → queue `[P4, P2, P1]`
- `8–9`: P4 finishes (CT=9); `9–10`: P2 finishes (CT=10); `10–14`: P1 finishes (CT=14).

TAT (`CT − AT`): P1=14, P2=8, P3=4, P4=5 → **Avg TAT = 31/4 = 7.75**.
WT (`TAT − BT`): P1=6, P2=5, P3=2, P4=4 → **Avg WT = 17/4 = 4.25**.

**Note:** Always maintain a strict FIFO ready queue when tracing Round Robin (yielding Avg TAT = 7.75 and Avg WT = 4.25 here). Enqueuing a newly arrived job out of order or mis-summing turnaround times is a common error.

---

### 12. [Calculation] 03 CPU Scheduling / *2025-01, 2025-04, Sec 4 Q1*

Given the following processes, construct the Gantt chart and compute **Avg TAT** and **Avg WT** for:
(1) **Preemptive Priority Scheduling** (FCFS tie-break)
(2) **Round-Robin (quantum = 2)**

| Process | Arrival Time | Burst Time | Priority |
| --- | --- | --- | --- |
| P1 | 0 | 8 | medium |
| P2 | 1 | 6 | high |
| P3 | 2 | 2 | medium |
| P4 | 4 | 5 | low |

**Answer:** (1) **Preempt Priority:** **Avg TAT = 12.75**, **Avg WT = 7.50**
(2) **RR (q=2):** **Avg TAT = 14.50**, **Avg WT = 9.25**

**Explanation:** **(1) Preemptive Priority (FCFS tie-break):**
Gantt: `P1[0–1] → P2[1–7] → P1[7–14] → P3[14–16] → P4[16–21]`.
CT: P1=14, P2=7, P3=16, P4=21 → TAT: 14, 6, 14, 17 → **Avg TAT = 51/4 = 12.75**.
WT: 6, 0, 12, 12 → **Avg WT = 30/4 = 7.50**.

**(2) Round-Robin (q = 2):**
Gantt (arrivals first): `P1[0–2] → P2[2–4] → P3[4–6] → P1[6–8] → P4[8–10] → P2[10–12] → P1[12–14] → P4[14–16] → P2[16–18] → P1[18–20] → P4[20–21]`.
CT: P1=20, P2=18, P3=6, P4=21 → TAT: 20, 17, 4, 17 → **Avg TAT = 58/4 = 14.50**.
WT: 12, 11, 2, 12 → **Avg WT = 37/4 = 9.25**.

**Note:** In (1), breaking the t = 7 medium-priority tie by running P3 before P1 yields Avg TAT = 11.50 and Avg WT = 6.25, so state the tie-breaking rule explicitly. In (2), both arrival-first and preempted-first tie-breaking yield Avg TAT = 14.50 and Avg WT = 9.25.

---

### 13. [Calculation] 03 CPU Scheduling / *2026-01, Sec 3 Q7*

Assume **Preemptive Shortest Remaining Time First (SRTF)** scheduling is used. Complete the Gantt chart and calculate the **average turnaround time**:

| Process | Arrival Time | Burst Time | Priority |
| --- | --- | --- | --- |
| P1 | 0 | 8 | medium |
| P2 | 1 | 6 | high |
| P3 | 2 | 2 | medium |
| P4 | 4 | 5 | low |

**Answer:** **Avg TAT = 10.25** (41/4; Avg WT = 5.0)
Gantt: `P1[0–1] → P2[1–2] → P3[2–4] → P2[4–9] → P4[9–14] → P1[14–21]`

**Explanation:**

- `t=0`: P1 starts (rem 8).
- `t=1`: P2 arrives (6 < P1's rem 7) → P2 preempts P1.
- `t=2`: P3 arrives (2 < P2's rem 5) → P3 preempts P2 and finishes at `t=4`.
- `t=4`: P4 arrives (5). Ready remaining times: P2=5, P4=5, P1=7 → P2 runs first (arrived earlier) `[4–9]`.
- `t=9`: P4 (5 < 7) runs `[9–14]`; finally P1 finishes `[14–21]`.

TAT (`CT − AT`): P1 = 21−0 = 21, P2 = 9−1 = 8, P3 = 4−2 = 2, P4 = 14−4 = 10 → **Avg TAT = (21 + 8 + 2 + 10)/4 = 41/4 = 10.25** (Avg WT = 20/4 = 5.0).

---

### 14. [Calculation] 03 CPU Scheduling / *2026-04, Sec 3 Q7*

Assume **Non-Preemptive Priority Scheduling** is used. Complete the Gantt chart and calculate the **average turnaround time**:

| Process | Arrival Time | Burst Time | Priority |
| --- | --- | --- | --- |
| P1 | 0 | 8 | medium |
| P2 | 1 | 6 | high |
| P3 | 2 | 2 | medium |
| P4 | 4 | 5 | low |

**Answer:** **Avg TAT = 13.0** (52/4; Avg WT = 7.75)
Gantt: `P1[0–8] → P2[8–14] → P3[14–16] → P4[16–21]`

**Explanation:** Because scheduling is **non-preemptive**, P1 arrives alone at `t=0` and runs uninterrupted for its full burst `[0–8]`, even though high-priority P2 arrives at `t=1`. At `t=8`, P2, P3, and P4 are all waiting, so they execute strictly by priority: P2 (high) `[8–14]` → P3 (medium) `[14–16]` → P4 (low) `[16–21]`.

TAT (`CT − AT`): P1 = 8, P2 = 14−1 = 13, P3 = 16−2 = 14, P4 = 21−4 = 17 → **Avg TAT = (8 + 13 + 14 + 17)/4 = 52/4 = 13.0** (Avg WT = 31/4 = 7.75).

---

### 15. [Select ALL That Apply] 03 CPU Scheduling / *Midterm, Q5*

In CPU scheduling, different algorithms are introduced. Choose all correct answer(s).

- **[✓] A.** FCFS can cause the convoy effect.
- **[✓] B.** SJF minimizes average waiting time for a set of ready jobs.
- **[✓] C.** SRTF is the preemptive version of SJF.
- **[ ] D.** A smaller RR time quantum reduces the number of context switches.

**Answer:** `A,B,C`

**Explanation:** **A ✓** A long head job delays short jobs behind it in FCFS.
**B ✓** SJF is provably optimal for minimum average waiting time.
**C ✓** SRTF is preemptive SJF.
**D ✗** A smaller RR quantum causes *more* frequent timer interrupts and **increases** the number of context switches.

---

### 16. [Calculation] 03 CPU Scheduling / *Midterm, Q11*

Four jobs arrive at a single-core CPU (times in ms, zero context-switch overhead):

| Process | Arrival (ms) | Burst (ms) |
| --- | --- | --- |
| P1 | 0 | 7 |
| P2 | 2 | 4 |
| P3 | 4 | 1 |
| P4 | 5 | 4 |

Calculate the **average waiting time** for: (a) **FCFS**, (b) **Preemptive SRTF**, and (c) **Round Robin (q = 3)**.

**Answer:** (a) **FCFS: 4.75 ms** (19/4)
(b) **SRTF: 3.0 ms** (12/4)
(c) **RR (q=3): 7.0 ms** (28/4)

**Explanation:** **(a) FCFS:** `P1[0–7] → P2[7–11] → P3[11–12] → P4[12–16]`.
WT: P1=0, P2=5, P3=7, P4=7 → **Avg WT = 19/4 = 4.75 ms** (Avg TAT = 8.75 ms).

**(b) Preemptive SRTF:** `P1[0–2] → P2[2–4] → P3[4–5] → P2[5–7] → P4[7–11] → P1[11–16]`.
CT: 16, 7, 5, 11 → TAT: 16, 5, 1, 6 → WT: 9, 1, 0, 2 → **Avg WT = 12/4 = 3.0 ms** (Avg TAT = 7.0 ms).

**(c) Round Robin (q = 3):** `P1[0–3] → P2[3–6] → P1[6–9] → P3[9–10] → P4[10–13] → P2[13–14] → P1[14–15] → P4[15–16]`.
CT: 15, 14, 10, 16 → TAT: 15, 12, 6, 11 → WT: 8, 8, 5, 7 → **Avg WT = 28/4 = 7.0 ms** (Avg TAT = 11.0 ms).

---

### 17. [Single Choice] 03 CPU Scheduling / *Quiz 1, Q10*

What is the main goal of process scheduling?

- **[ ] A.** Minimize memory usage
- **[ ] B.** Ensure all processes have the same priority
- **[✓] C.** Maximize CPU utilization
- **[ ] D.** Reduce the number of processes

**Answer:** `C`

**Explanation:** The primary objective of multiprogramming and process scheduling is to keep the CPU as busy as possible—that is, to **maximize CPU utilization**.

---

### 18. [Calculation] 03 CPU Scheduling / *Quiz 3, Q2*

Under **FCFS**, three processes arrive together at `t = 0` in the order `P1, P2, P3` with burst times **3, 6, and 3**. What is the **average waiting time**?

**Answer:** **4** (Waiting times: 0, 3, 9 → (0 + 3 + 9) / 3 = 4)

**Explanation:** Gantt: `P1[0–3] → P2[3–9] → P3[9–12]`.
Waiting times: `P1 = 0`, `P2 = 3`, `P3 = 9` → **Avg WT = (0 + 3 + 9) / 3 = 12 / 3 = 4**.

---

### 19. [Single Choice] 03 CPU Scheduling / *Quiz 3, Q3*

How is **aging** used in CPU scheduling?

- **[ ] A.** It decreases the priority of long-waiting processes.
- **[ ] B.** It increases the quantum time for older processes.
- **[✓] C.** It increases the priority of long-waiting processes to avoid starvation.
- **[ ] D.** It terminates old processes to free up resources.

**Answer:** `C`

**Explanation:** **Aging** prevents **starvation** in priority scheduling by gradually increasing the priority of processes that wait in the ready queue for a long time, guaranteeing they eventually execute.

---

### 20. [Select ALL That Apply] 03 CPU Scheduling / *Quiz 3, Q4*

Which statements about CPU scheduling criteria are true?

- **[ ] A.** Throughput is measured in seconds
- **[ ] B.** Waiting time includes the time spent executing on the CPU
- **[✓] C.** Turnaround time = completion time − arrival time
- **[✓] D.** Response time is the key criterion for interactive systems

**Answer:** `C,D`

**Explanation:** **A ✗** Throughput is a *rate* (processes completed per unit time), not seconds.
**B ✗** Waiting time counts only time spent waiting in the **ready queue** (excluding CPU execution).
**C ✓** `TAT = T<sub>completion</sub> − T<sub>arrival</sub>`.
**D ✓** Interactive systems prioritize minimizing **response time** (time until first response).

---

### 21. [Single Choice] 03 CPU Scheduling / *Quiz 3, Q7, Quiz 6, Q3*

In the Round Robin (RR) scheduling algorithm, performance is mostly dependent on what?

- **[ ] A.** Process Priority
- **[ ] B.** Process Arrival Time
- **[✓] C.** Time quantum
- **[ ] D.** Process Size

**Answer:** `C`

**Explanation:** RR performance depends heavily on the **time quantum *q***: if *q* is too large, RR degenerates into FCFS; if too small, context-switch overhead dominates. A standard rule of thumb is to choose *q* longer than **80% of CPU bursts**.

---

### 22. [Single Choice] 03 CPU Scheduling / *Quiz 3, Q8*

Which CPU scheduling algorithm uses **dynamic priorities that change over time**?

- **[✓] A.** Multilevel Queue
- **[ ] B.** FCFS
- **[ ] C.** Round Robin
- **[ ] D.** Priority Queue

**Answer:** `A`

**Explanation:** **Multilevel Queue / Multilevel Feedback Queue** scheduling (e.g., Q0 RR 8 ms → Q1 RR 16 ms → Q2 FCFS) dynamically adjusts priorities by moving processes across priority queues based on their CPU burst behavior.

**Note:** Do not select 'Priority Queue'. Standard Priority Scheduling assigns static priorities unless aging is added and is not called 'Priority Queue', whereas Multilevel Queue / Multilevel Feedback Queue scheduling dynamically moves processes across queues.

---

### 23. [Single Choice] 03 CPU Scheduling / *Quiz 3, Q9, Q10*

In **Round Robin** (which switches processes after a fixed time quantum *q*), if *q* is made **very large**, Round Robin degenerates into which algorithm?

- **[ ] A.** Round Robin
- **[ ] B.** Preemptive SJF (SRTF)
- **[ ] C.** SJF
- **[✓] D.** FCFS

**Answer:** `D`

**Explanation:** If the time quantum *q* exceeds every process's CPU burst, no process is ever preempted before completing, so RR behaves identically to **FCFS (FIFO)**.

---

### 24. [Single Choice] 03 CPU Scheduling / *Quiz 6, Q2*

Which scheduling algorithm is the most suitable for **real-time operating systems**?

- **[✓] A.** Rate Monotonic Scheduling
- **[ ] B.** Priority Scheduling
- **[ ] C.** Round Robin
- **[ ] D.** Shortest Job First (SJF)

**Answer:** `A`

**Explanation:** **Rate-Monotonic Scheduling (RMS)** is widely used in real-time operating systems requiring guaranteed responsiveness.

---

### 25. [Single Choice] 03 CPU Scheduling / *Practice*

Which contention scope is supported by Linux's Pthreads implementation when configuring `pthread_attr_setscope()`?

- **[ ] A.** Only `PTHREAD_SCOPE_PROCESS` (PCS), because Linux uses the Many-to-One model.
- **[✓] B.** Only `PTHREAD_SCOPE_SYSTEM` (SCS), because Linux uses the One-to-One model.
- **[ ] C.** Both `PTHREAD_SCOPE_PROCESS` and `PTHREAD_SCOPE_SYSTEM` equally.
- **[ ] D.** Neither; Linux threads do not have contention scopes.

**Answer:** `B`

**Explanation:** Process-contention scope (PCS, `PTHREAD_SCOPE_PROCESS`) applies to Many-to-One and Many-to-Many libraries, whereas system-contention scope (SCS, `PTHREAD_SCOPE_SYSTEM`) schedules kernel threads system-wide under the One-to-One model. **Linux supports only `PTHREAD_SCOPE_SYSTEM`**.

---

### 26. [Calculation] 03 CPU Scheduling / *Practice*

An OS predicts SJF CPU bursts via exponential averaging `τ<sub>n+1</sub> = α · t<sub>n</sub> + (1 − α) · τ<sub>n</sub>` with initial guess `τ<sub>0</sub> = 12 ms` and `α = 0.25`. Measured bursts are `t<sub>0</sub> = 8 ms`, `t<sub>1</sub> = 15 ms`, and `t<sub>2</sub> = 5 ms`.

(1) Compute `τ<sub>1</sub>`, `τ<sub>2</sub>`, and `τ<sub>3</sub>`.
(2) To react **more strongly to recent bursts**, should you increase or decrease `α`?

**Answer:** (1) **`τ<sub>1</sub> = 11 ms`**, **`τ<sub>2</sub> = 12 ms`**, **`τ<sub>3</sub> = 10.25 ms`**.
(2) **Increase `α`** (closer to 1).

**Explanation:**

- `τ<sub>1</sub> = 0.25(8) + 0.75(12) = 2 + 9 = 11 ms`
- `τ<sub>2</sub> = 0.25(15) + 0.75(11) = 3.75 + 8.25 = 12 ms`
- `τ<sub>3</sub> = 0.25(5) + 0.75(12) = 1.25 + 9.00 = 10.25 ms`

**Effect of `α` (`0 ≤ α ≤ 1`):** Higher `α` (→ 1) weights the *most recent* burst `t<sub>n</sub>` more heavily; lower `α` (→ 0) relies more on older history `τ<sub>n</sub>`.

---

### 27. [Calculation] 03 CPU Scheduling / *Practice*

Given the processes below under **Round Robin (q = 3)**:

| Process | Arrival Time | Burst Time |
| --- | --- | --- |
| P1 | 0 | 7 |
| P2 | 1 | 4 |
| P3 | 2 | 2 |
| P4 | 5 | 3 |

(1) Draw the Gantt chart and compute **Avg TAT**, **Avg WT**, and **Avg Response Time (RT)**.
(2) State the standard rule of thumb for choosing quantum *q*.

**Answer:** (1) **Avg TAT = 11.25**, **Avg WT = 7.25**, **Avg RT = 3.0**.
(2) Choose *q* **longer than 80% of CPU bursts** (and large relative to context-switch time).

**Explanation:** **Gantt Chart:** `P1[0–3] → P2[3–6] → P3[6–8] → P1[8–11] → P4[11–14] → P2[14–15] → P1[15–16]` (no arrival/preemption ties).

- CT: P1=16, P2=15, P3=8, P4=14 → TAT: 16, 14, 6, 9 → **Avg TAT = 45/4 = 11.25**.
- WT (`TAT − BT`): 9, 10, 4, 6 → **Avg WT = 29/4 = 7.25**.
- First starts: P1=0, P2=3, P3=6, P4=11 → RT (`Start − AT`): 0, 2, 4, 6 → **Avg RT = 12/4 = 3.0**.

**Rule of thumb:** *q* should be longer than **80% of CPU bursts** and large compared to context-switch latency.

---

### 28. [Reasoning] 03 CPU Scheduling / *Practice*

(1) Distinguish between the **convoy effect** and **starvation**, naming one algorithm that suffers from each and one fix for each.
(2) Explain how a **Multilevel Feedback Queue (MLQ/MLFQ)** (e.g., Q0: RR 8 ms → Q1: RR 16 ms → Q2: FCFS) approximates SJF without knowing future burst lengths.

**Answer:** (1) **Convoy effect** (waiting problem in FCFS → fix: RR/SJF) vs. **Starvation** (fairness problem in SJF/SRTF/Priority → fix: Aging/RR).
(2) **MLFQ** starts all jobs in high-priority short-quantum Q0 so short jobs finish quickly (like SJF), while long CPU-bound jobs exhaust quanta and demote to lower queues.

**Explanation:** **1. Convoy vs. Starvation:**

- **Convoy Effect:** A *waiting problem* in non-preemptive **FCFS** where one long CPU-bound job at the head blocks all short jobs behind it. *Fix:* preemption (RR) or short-job ordering (SJF).
- **Starvation:** A *fairness problem* in **SJF, SRTF, or Priority Scheduling** where long or low-priority jobs may wait indefinitely. *Fix:* **Aging** or fair rotation (RR).

**2. MLFQ Approximating SJF:** Every new job enters Q0 (RR, 8 ms). Short/interactive jobs finish within Q0's short slice, while longer CPU-bound jobs use up their quantum and are dynamically demoted to Q1 (RR, 16 ms) and then Q2 (FCFS). Thus MLFQ learns burst length from observed feedback without predicting future bursts. (Four defining parameters: # queues, per-queue policy, inter-queue policy, entry-queue method.)

---

### 29. [Reasoning] 03 CPU Scheduling / *Practice*

**Linux Scheduling — CFS vs. EEVDF:** Since Linux kernel **6.6**, the default scheduler switched from **CFS** (2007–2023) to **EEVDF**.

(1) What data structure, per-task metric, and weighting control (`nice`) do **both** share? Who can pass a negative `nice` increment?
(2) How does **EEVDF** differ from **CFS** when picking the next task, and what metric does this improve?

**Answer:** (1) Shared: **Red-black tree** of `sched_entity` nodes tracking nice-weighted **`vruntime`** (positive `nice` = lower share, negative = higher share; **only root** may pass negative `nice()`).
(2) **CFS** picks leftmost node (min `vruntime`); **EEVDF** picks the **earliest virtual deadline** among **eligible** tasks (`lag ≥ 0`) to improve **requested latency**.

**Explanation:**

- **Shared Core:** Red-black tree of `sched_entity` (pointing to `task_struct`) ordered by nice-weighted `vruntime`. Positive `nice` = "nicer" (smaller CPU share, finishes later); negative `nice` = higher priority/share. Syscalls: `nice(inc)` (**root only** for `inc < 0`) and `getpriority()`/`setpriority()`.
- **CFS (2007–2023):** Always dispatches the **leftmost leaf** (smallest `vruntime`), adds weighted slice *q* after execution, and reinserts.
- **EEVDF (Linux 6.6+):** *Earliest Eligible Virtual Deadline First*. A task is **eligible** iff **`lag ≥ 0`** (has not yet received its fair share). Among eligible tasks, EEVDF picks the one with the **earliest virtual deadline** — improving a task's **requested latency** while preserving weighted fairness.

---

### 30. [Reasoning] 03 CPU Scheduling / *Practice*

**Multiprocessor Scheduling, Affinity & NUMA:**

(1) Distinguish **Asymmetric MP** vs. **SMP**, and **soft** vs. **hard processor affinity**.
(2) Give **two architectural reasons** why migrating a thread from Core 0 (NUMA Node 0) to Core 4 (NUMA Node 1) degrades performance, and name one Linux command or syscall to pin CPU affinity.

**Answer:** (1) **Asymmetric:** 1 master CPU handles all kernel/scheduling; **SMP:** each core self-schedules. **Soft affinity:** OS tries to keep thread on same CPU; **Hard affinity:** process restricts itself to an explicit CPU subset.
(2) (i) **Cold cache / cache invalidation**; (ii) **Remote NUMA memory latency**. Tools: `numactl -C 0-3 -m 0 ./app` or `sched_setaffinity()`.

**Explanation:**

- **Asymmetric vs. SMP:** Asymmetric MP dedicates one CPU to kernel/scheduling/I/O while others run user code. In **SMP**, every core self-schedules (from a common ready queue or per-core private queues).
- **Soft vs. Hard Affinity:** *Soft* = OS attempts to preserve warm caches on the same core, but migration may still occur on load imbalance. *Hard* = process explicitly specifies its allowed CPUs via `sched_setaffinity()` / `sched_getaffinity()` (`<sched.h>`, `#define _GNU_SOURCE`).
- **Cross-NUMA Migration Costs:** (1) Invalidating warm data on Core 0's cache and warming up Core 4's cold cache; (2) Pages allocated on NUMA Node 0 must now be accessed remotely across the cache-coherent interconnect (e.g., QPI) at higher latency. Pin via `numactl -C 0-3 -m 0 ./app`.

---

### 31. [Formula & Concept] 03 CPU Scheduling / *Core Concept*

**Dispatcher & Round Robin Max-Wait Bound:**
(1) List the **3 jobs** of the OS **Dispatcher** and define *dispatch latency*.
(2) For Round Robin with *n* runnable processes and time quantum *q*, state each process's CPU share and **maximum waiting time** before its next turn.

**Answer:** (1) **Dispatcher:** switch context, switch to user mode, jump to the proper PC to resume the program (*dispatch latency* = time to stop one process and start another).
(2) **RR bound:** at most `1/n` CPU share and wait time at most **`(n − 1)q`** (prevents starvation).

**Explanation:** **Dispatcher Responsibilities:**

- Switch context (save old PCB, load new PCB).
- Switch from kernel mode back to **user mode**.
- Jump to the proper location (saved program counter) in the user program to resume execution.

**Dispatch latency** (the time to stop one process and start another) must be minimal because context switches occur frequently.

**Round Robin Fairness Bound:** With *n* processes in the circular ready queue and quantum *q* (typically 10–100 ms), each process gets at most `1/n` of the CPU in chunks of at most *q*, and no process waits longer than **`(n − 1)q`** time units — guaranteeing **no starvation**.

---

### 32. [Formula & Concept] 03 CPU Scheduling / *Core Concept*

**CPU Scheduling Metrics & Formulas:** State the formulas and optimization direction (maximize vs. minimize) for the **5 scheduling criteria**, plus the **SJF exponential averaging** burst-prediction formula.

**Answer:** **Maximize:** `CPU Util = Busy / Total`, `Throughput = #completed / makespan`.
**Minimize:** `TAT = CT − AT`, `WT = TAT − BT` (ready queue only), `RT = First Start − AT`.
**SJF Burst Prediction:** `τ<sub>n+1</sub> = α × t<sub>n</sub> + (1 − α) × τ<sub>n</sub>` (`0 ≤ α ≤ 1`).

**Explanation:**

| Criterion | Goal | Formula / Meaning |
| --- | --- | --- |
| CPU Utilization | Maximize | `Busy Time / Total Time` (0–100% single-core; can exceed 100% multicore) |
| Throughput | Maximize | `# completed processes / makespan` |
| Turnaround Time (TAT) | Minimize | `T_completion − T_arrival` (total time in ready + running + waiting) |
| Waiting Time (WT) | Minimize | `TAT − Burst Time` (time spent in the ready queue only) |
| Response Time (RT) | Minimize | `T_first response − T_arrival` (key for interactive systems) |

**SJF Exponential Averaging:** `τ<sub>n+1</sub> = α × t<sub>n</sub> + (1 − α) × τ<sub>n</sub>` (`t<sub>n</sub>` = actual current burst, `τ<sub>n</sub>` = prior prediction; higher `α` weights recent bursts more heavily).

---

### 33. [Formula & Concept] 03 CPU Scheduling / *Core Concept*

**CPU Scheduling Algorithm Comparison:** For **FCFS, SJF, SRTF, RR, Priority, and MLQ/MLFQ**, identify which are **preemptive**, which require **burst estimation**, which can cause **starvation**, and each algorithm's key strength or pitfall.

**Answer:** **Preemptive:** SRTF, RR, MLQ/MLFQ (Priority: either). **Burst Est.:** SJF, SRTF. **Starvation:** SJF, SRTF, Priority.

**Explanation:**

| Algorithm | Preemptive? | Burst Est.? | Starvation? | Key Trait / Pitfall |
| --- | --- | --- | --- | --- |
| FCFS | No | No | No | Simple; convoy effect |
| SJF | No | Yes | Yes | Optimal minimum avg WT |
| SRTF | Yes | Yes | Yes | Optimal min avg WT with dynamic arrivals |
| RR | Yes | No | No | Best response time; tune q > 80% of bursts |
| Priority | Either | No | Yes | Supports priorities/deadlines; needs aging |
| MLQ / MLFQ | Yes | No | No | Approximates SJF via feedback; most tuning parameters |

---

### 34. [Single Choice] 03 CPU Scheduling / *2024 Sample Exam (Set A)*

In **Round Robin** scheduling, after a fixed time quantum expires, a running process transitions to the _____ state.

- **[✓] A.** ready
- **[ ] B.** waiting
- **[ ] C.** running
- **[ ] D.** terminated

**Answer:** `A`

**Explanation:** When a process exhausts its time quantum in Round Robin, a timer interrupt preempts it from the CPU and places it at the tail of the ready queue (`running` → `ready`). It is still runnable and does not wait for I/O (which would be `waiting`).

**Note:** Preemption by a timer interrupt moves a process to ready, never to waiting.

---

### 35. [Single Choice] 03 CPU Scheduling / *2024 Sample Exam (Set A)*

Which of the following is **NOT** a standard metric used to compare CPU scheduling algorithms?

- **[ ] A.** Turnaround time
- **[ ] B.** Response time
- **[✓] C.** Idle time
- **[ ] D.** Throughput

**Answer:** `C`

**Explanation:** The 5 standard CPU scheduling criteria are **CPU utilization** and **throughput** (system-level, maximize), plus **turnaround time**, **waiting time**, and **response time** (per-process, minimize). **Idle time** is not listed as a separate scheduling metric because CPU utilization already measures the busy fraction of total time.

**Note:** Memorize the exact 5 standard criteria: CPU utilization, throughput, turnaround time, waiting time, and response time.

---

### 36. [Single Choice] 03 CPU Scheduling / *2024 Sample Exam (Set B)*

Which process state below is **NOT** associated with CPU scheduling decisions during an **I/O interrupt**?

- **[✓] A.** terminated
- **[ ] B.** waiting
- **[ ] C.** ready
- **[ ] D.** running

**Answer:** `A`

**Explanation:** When an I/O completion interrupt occurs, the process that was blocked on that I/O moves from `waiting` → `ready`, and under preemptive scheduling the scheduler may preempt the currently `running` process back to `ready` to dispatch the newly ready process. The `terminated` state is unrelated to an I/O interrupt.

**Note:** Process termination triggers a nonpreemptive scheduling decision on exit, not during an I/O interrupt.

---

### 37. [Single Choice] 03 CPU Scheduling / *2024 Sample Exam (Set B)*

In Linux scheduling, the *nicer* a process is (higher `nice` value), it _____.

- **[ ] A.** has higher priority in scheduling decisions
- **[✓] B.** is likely to finish later
- **[ ] C.** receives a larger share of CPU time
- **[ ] D.** has more child processes

**Answer:** `B`

**Explanation:** In Linux (`nice` range `-20` to `+19`), a **higher** `nice` value means the process is more polite to other tasks: it receives lower scheduling weight and a smaller proportion of CPU time, so **the nicer a task is, the later it is likely to finish**. Lower `nice` values grant higher CPU priority.

**Note:** Higher nice value = lower priority (nicer to other tasks). Only root can set negative nice values.

---

## 04 Main Memory & NUMA (28 questions)

### 1. [Single Choice] 04 Main Memory & NUMA / *2024-01, Q15*

**Contiguous memory allocation** is the classical memory allocation model in which _____.

- **[ ] A.** the same process is allocated across different non-adjacent areas in memory
- **[ ] B.** all processes together are allocated a single shared contiguous area in memory
- **[✓] C.** each process is allocated a single contiguous area in memory
- **[ ] D.** only the OS kernel occupies contiguous memory while user processes are paged

**Answer:** `C`

**Explanation:** Under contiguous memory allocation, **each process** occupies one single contiguous address range `[R, R + X]` in main memory (separate from the resident OS and other user processes).

**Note:** Read the quantifier carefully: **each process** gets its own single contiguous section — not 'all processes share one area' (B) and not 'split across different areas' (A, which is paging).

---

### 2. [Select ALL That Apply] 04 Main Memory & NUMA / *Mock Exam, 2025-04*

**Address protection** isolates and protects processes from one another in main memory. Which hardware unit(s) below are used to provide address protection?

- **[✓] A.** Base registers
- **[ ] B.** MMU
- **[✓] C.** Limit registers
- **[ ] D.** TLB

**Answer:** `A,C`

**Explanation:** Hardware address protection uses a pair of registers checked on every user-mode memory reference: the **base (relocation) register** holds the smallest legal physical address, and the **limit register** holds the legal logical address range. Any out-of-range access triggers a trap to the OS.

**Note:** **Key distinction:** In this course, **Base + Limit registers** provide *address protection*, whereas the **MMU** (with TLB and base register) performs *virtual-to-physical translation*. Do not select MMU or TLB for pure address-protection questions.

---

### 3. [Select ALL That Apply] 04 Main Memory & NUMA / *2025-01, 2025-04*

Address binding maps symbolic addresses in a source program to absolute addresses. Select ALL stages at which **address binding** can happen:

- **[✓] A.** Compile time
- **[✓] B.** Link / Load time
- **[✓] C.** Execution time
- **[ ] D.** Scheduling time

**Answer:** `A,B,C`

**Explanation:** Address binding happens at **3 stages**:
1. **Compile time:** produces absolute code if the memory location is known in advance.
2. **Load / Link time:** compiler produces relocatable code; final addresses are bound when linked/loaded.
3. **Execution time:** delayed until runtime using hardware MMU, allowing processes to move in memory during execution.
*Scheduling time* is CPU scheduling, not address binding.

**Note:** Some exams refer to the middle stage as `Link Time` rather than `Load Time`. Treat Link/Load time as the middle of the 3 stages, and always exclude `Scheduling time`.

---

### 4. [Select ALL That Apply] 04 Main Memory & NUMA / *2025-01, 2026-01*

Which hardware unit(s) may be used in **virtual-to-physical address translation** at runtime?

- **[✓] A.** Base registers
- **[✓] B.** MMU
- **[ ] C.** Limit registers
- **[✓] D.** TLB

**Answer:** `A,B,D`

**Explanation:**

- **MMU (B):** dedicated hardware unit performing runtime logical-to-physical mapping.
- **Base / relocation register (A):** adds the physical base address to each logical address in MMU relocation.
- **TLB (D):** hardware cache storing recent page-to-frame translations to accelerate MMU lookups.
- **Limit register (C):** only performs bounds checking (protection), not address translation.

**Note:** Contrast with address-protection questions: **Protection** uses `Base + Limit`; **Translation** uses `Base + MMU + TLB` (excluding `Limit`).

---

### 5. [Select ALL That Apply] 04 Main Memory & NUMA / *2025-04, 2026-01, 2026-04*

Memory fragmentation reduces resource utilization. Which option(s) below describe **External Fragmentation**?

- **[✓] A.** The total free memory can satisfy a request, but it is not contiguous.
- **[✓] B.** Compaction can be a solution.
- **[✓] C.** Paging can be a solution.
- **[ ] D.** Allocated memory is larger than the requested memory.

**Answer:** `A,B,C`

**Explanation:** External fragmentation occurs when enough total free RAM exists to satisfy a request, but it is split into **non-contiguous** holes (A). It can be solved by **compaction** (shuffling allocated blocks to coalesce free RAM, B) or **paging** (allowing non-contiguous physical frames, C). Option D defines *internal* fragmentation.

**Note:** Check whether the prompt asks to **select all matching** statements (`A,B,C`) or which description **does NOT match** external fragmentation (2026-01/2026-04 variant: `D`, which describes **Internal Fragmentation**), as both variants use the same four options.

---

### 6. [Select ALL That Apply] 04 Main Memory & NUMA / *2026-04*

Which option(s) describe **base registers and limit registers** correctly?

- **[✓] A.** They are used for virtual-to-physical address translation.
- **[✓] B.** They prevent one process from accessing another process's memory.
- **[ ] C.** They accelerate cache lookup.
- **[ ] D.** They improve data locality in memory.

**Answer:** `A,B`

**Explanation:** In hardware relocation and protection, the **limit register** verifies `logical_addr < limit` to isolate processes and prevent illegal memory accesses (B), while the **base (relocation) register** adds the physical base address to map logical addresses to physical addresses (A). They neither accelerate CPU cache lookup (C) nor improve locality (D).

**Note:** When asked about *both* base and limit registers together as a pair, both address translation/relocation (A) and memory protection (B) apply.

---

### 7. [Select ALL That Apply] 04 Main Memory & NUMA / *Midterm, Q6*

Main Memory uses address binding and memory fragmentation may exist. Choose ALL correct answer(s):

- **[✓] A.** Execution-time binding requires an MMU because a process may move at runtime.
- **[ ] B.** External fragmentation is free memory split into contiguous holes.
- **[✓] C.** Internal fragmentation is wasted space inside an allocation unit.
- **[ ] D.** Compile-time binding lets a program load at any address without recompiling.

**Answer:** `A,C`

**Explanation:**

- **A (True):** Execution-time binding delays address translation to runtime using hardware MMU support so processes can be relocated while running.
- **B (False):** External fragmentation is free memory split into **non-contiguous** (scattered) holes; contiguous free holes coalesce into one block.
- **C (True):** Internal fragmentation is unused memory inside an allocated fixed-size unit.
- **D (False):** Compile-time binding emits *absolute code*; changing the start address requires **recompiling**.

**Note:** **Careful reading (Option B):** Option B says *'contiguous holes'* instead of *'non-contiguous holes'*. That missing prefix makes the statement false, and under strict all-or-nothing grading any wrong option yields zero credit.

---

### 8. [Single Choice] 04 Main Memory & NUMA / *Quiz 4*

What is the main function of the **MMU (Memory Management Unit)**?

- **[✓] A.** Translate from logical address to physical address
- **[ ] B.** Accelerate memory access
- **[ ] C.** Address protection
- **[ ] D.** Translate from physical address to logical address

**Answer:** `A`

**Explanation:** The MMU's primary role is runtime **logical-to-physical address translation** (A). Accelerating translation is the TLB's role (B), and the reverse direction (D) is incorrect.

**Note:** **Key course distinction:** Even though hardware MMUs enforce page permissions in practice, this course associates the **MMU** specifically with **logical-to-physical address translation** (A only), and **Base + Limit registers** with **address protection**.

---

### 9. [Single Choice] 04 Main Memory & NUMA / *Quiz 4*

Which of the following is the **most common main memory technology** used in general-purpose computers?

- **[ ] A.** Non-volatile memory (NVM)
- **[ ] B.** High-Bandwidth Memory (HBM)
- **[ ] C.** Low-Power DDR (LPDDR)
- **[✓] D.** Double Data Rate (DDR) memory

**Answer:** `D`

**Explanation:** **Double Data Rate (DDR) memory** is the most common main memory technology in general-purpose computers because it is fast, cost-effective, and volatile. HBM and byte-addressable NVM are specialized or emerging data-center tiers.

**Note:** Standard main memory refers to **DDR DRAM**, rather than specialized tiers such as HBM or NVM.

---

### 10. [Select ALL That Apply] 04 Main Memory & NUMA / *Quiz 4*

Select ALL **memory management services** provided by the Operating System:

- **[✓] A.** Load program into memory
- **[✓] B.** Load accessed data into memory
- **[✓] C.** Orchestrate memory resources for multiple processes
- **[✓] D.** Swapping

**Answer:** `A,B,C,D`

**Explanation:** All four are core OS memory management services: loading programs (allocation), determining and loading accessed data (paging and protection), and orchestrating memory across multiple processes (including **swapping**).

**Note:** All four services belong to OS memory management; do not omit swapping or data loading.

---

### 11. [Single Choice] 04 Main Memory & NUMA / *Quiz 4*

Which dynamic memory allocation algorithm allocates the **largest available block** that is greater than or equal to the size of the request?

- **[✓] A.** Worst Fit
- **[ ] B.** First Fit
- **[ ] C.** Counting
- **[ ] D.** Best Fit

**Answer:** `A`

**Explanation:** **Worst Fit** scans for the *largest* hole ≥ request size, hoping the remaining leftover hole is still large enough to be useful. In practice, however, Worst Fit performs the **poorest** overall.

**Note:** Distinguish the three policies: **First Fit** = first hole ≥ request (fastest); **Best Fit** = smallest hole ≥ request (tightest fit); **Worst Fit** = largest hole ≥ request (poorest overall).

---

### 12. [Select ALL That Apply] 04 Main Memory & NUMA / *Quiz 4*

Which statement(s) about **memory fragmentation** are true?

- **[ ] A.** Compaction reduces internal fragmentation.
- **[✓] B.** External fragmentation is free memory that is not contiguous.
- **[ ] C.** Paging eliminates internal fragmentation.
- **[✓] D.** Internal fragmentation is waste inside an allocated block.

**Answer:** `B,D`

**Explanation:**

- **B (True):** External fragmentation = scattered, non-contiguous free memory between allocations.
- **D (True):** Internal fragmentation = unused space inside an allocated block/page.
- **A (False):** Compaction fixes *external* fragmentation, not internal.
- **C (False):** Paging eliminates *external* fragmentation, but **introduces** internal fragmentation (on the last page, ~0.5 × page size on average).

**Note:** Keep the paging rule straight: **paging eliminates external fragmentation** and **causes internal fragmentation**.

---

### 13. [Single Choice] 04 Main Memory & NUMA / *Quiz 4*

At which **address binding stage** can a process be relocated in physical memory while running?

- **[ ] A.** Load time
- **[✓] B.** Execution time
- **[ ] C.** Link time
- **[ ] D.** Compile time

**Answer:** `B`

**Explanation:** Only **execution-time binding** delays physical address resolution until each instruction executes via hardware MMU, allowing the OS to move a process between memory segments during execution. All modern OSes use execution-time binding.

**Note:** Compile time requires *recompiling* to move; Load time requires *reloading* to move; only **Execution time** allows moving *while running*.

---

### 14. [Single Choice] 04 Main Memory & NUMA / *Quiz 4*

Given free memory partitions of `{180, 100, 30} KB` and a request of `67 KB`, what remains in the updated partitions under **Best Fit**?

- **[ ] A.** {180, 63, 0} KB
- **[✓] B.** {180, 33, 30} KB
- **[ ] C.** Allocation fails
- **[ ] D.** {113, 100, 30} KB

**Answer:** `B`

**Explanation:** Qualifying holes ≥ 67 KB are `180 KB` and `100 KB`. **Best Fit** chooses the *smallest* qualifying hole (`100 KB`), leaving `100 − 67 = 33 KB` → **`{180, 33, 30} KB`**.
(For comparison, both First Fit and Worst Fit choose `180 KB`, giving `{113, 100, 30} KB`.)

**Note:** Do not pick D (`{113, 100, 30}`), which is the result of both **First Fit** and **Worst Fit** for these partitions.

---

### 15. [Single Choice] 04 Main Memory & NUMA / *Quiz 4*

Which of the following is a primary memory management technique that **minimizes external fragmentation** in operating systems?

- **[✓] A.** Paging
- **[ ] B.** Swapping
- **[ ] C.** Scheduling
- **[ ] D.** Garbage collection

**Answer:** `A`

**Explanation:** **Paging** divides physical memory into fixed-size frames and logical memory into same-size pages so any free frame can hold any logical page, completely eliminating external fragmentation without needing compaction.

**Note:** Swapping moves entire processes to/from disk (orchestration), and garbage collection reclaims unreachable objects/SSD blocks — **paging** (and compaction) solve external fragmentation in RAM.

---

### 16. [Single Choice] 04 Main Memory & NUMA / *Quiz 4*

Which contiguous dynamic allocation policy wins in **speed to decide**?

- **[ ] A.** Best Fit
- **[ ] B.** Clock algorithm
- **[✓] C.** First Fit
- **[ ] D.** Worst Fit

**Answer:** `C`

**Explanation:** **First Fit** stops scanning as soon as it finds the first hole large enough to satisfy the request, making it the **fastest to decide**. Best Fit and Worst Fit must scan the entire free list unless it is kept sorted by size.

**Note:** The Clock algorithm (B) is a *page replacement* policy, not a contiguous hole allocation policy.

---

### 17. [Single Choice] 04 Main Memory & NUMA / *Practice*

Which memory tier offers **terabytes of capacity**, **~200–400 ns latency**, attaches over a **cache-coherent PCIe-based interconnect** for memory pooling/disaggregation, and is **volatile (non-persistent)**?

- **[ ] A.** High-Bandwidth Memory (HBM)
- **[ ] B.** Local DDR DRAM
- **[✓] C.** CXL memory (CXL.mem)
- **[ ] D.** Byte-addressable Persistent Memory (NVM)

**Answer:** `C`

**Explanation:** **CXL memory (`CXL.mem`)** connects over a cache-coherent PCIe physical layer to expand or pool memory beyond DIMM slots (memory disaggregation): it is **volatile**, provides **TBs of capacity**, has **~200–400 ns latency**, and offers lower bandwidth than local DRAM. HBM provides 10s of GB (~80–100 ns, >TB/s); DRAM provides 100s of GB (~80–100 ns); NVM is **persistent** (~300 ns).

**Note:** Do not confuse **CXL.mem** (volatile, ~200–400 ns) with **Byte-addressable NVM** (persistent, ~300 ns, accessed via load/store).

---

### 18. [Single Choice] 04 Main Memory & NUMA / *Practice*

A multithreaded C program on a 2-socket Linux NUMA server allocates a large array with `malloc()` on Thread 0 (Node 0), does not initialize it, and then spawns Thread 1 on Node 1 which writes to every element of the array first. Under Linux's default memory placement policy, where are the physical pages allocated?

- **[ ] A.** On Node 0, because `malloc()` was called on Node 0.
- **[✓] B.** On Node 1, because Linux uses a first-touch policy and pages are lazily allocated on first write.
- **[ ] C.** Interleaved evenly across Node 0 and Node 1 by default.
- **[ ] D.** In swap space until `mbind()` is called.

**Answer:** `B`

**Explanation:** Under Linux's default **first-touch policy**, `malloc()` only reserves virtual address space; physical zero-filled frames are allocated lazily on the NUMA node of the CPU that **first writes (touches)** each page. Because Thread 1 on Node 1 touches the array first, the pages are placed on **Node 1**.

**Note:** **Common NUMA pitfall:** Calling `malloc()` does not determine NUMA placement; the thread that **first writes** (initializes) the pages does.

---

### 19. [Select ALL That Apply] 04 Main Memory & NUMA / *Practice*

Select ALL true statements about **Linux tiered memory and AutoNUMA balancing**:

- **[✓] A.** Demotion migrates cold pages down to slower tiers (e.g., CXL/NVM) instead of swapping to disk.
- **[✓] B.** In `numactl -H`, CXL memory or HBM can appear as a CPU-less NUMA node.
- **[✓] C.** AutoNUMA periodically unmaps pages so that subsequent accesses trigger a NUMA hint fault to detect remote access.
- **[ ] D.** AutoNUMA always improves performance even for short-lived, non-reused memory accesses.

**Answer:** `A,B,C`

**Explanation:**

- **A (True):** Tiered memory **promotes** hot pages up to DRAM/HBM and **demotes** cold pages down to CXL/NVM rather than swapping to disk.
- **B (True):** Linux models CXL/HBM tiers as CPU-less NUMA nodes ranked by abstract distance.
- **C (True):** AutoNUMA unmaps sampled pages → next access raises a **NUMA hint fault** → kernel migrates pages/threads if remote access persists.
- **D (False):** Page migration incurs overhead; AutoNUMA hurts short-lived or non-reused access patterns (toggle via `/proc/sys/kernel/numa_balancing`).

**Note:** Remember the direction terms: **Promotion** = cold/slow → hot/fast (up to DRAM/HBM); **Demotion** = hot/fast → cold/slow (down to CXL/NVM, avoiding disk swap).

---

### 20. [Select ALL That Apply] 04 Main Memory & NUMA / *Practice*

Select ALL true statements regarding **linking, loading, and the Unix loader**:

- **[✓] A.** With static linking, if a system library changes, the program must be recompiled.
- **[✓] B.** Dynamic linking postpones linking until execution time and is useful for shared libraries (`.so`).
- **[✓] C.** Dynamic loading improves memory utilization because unused routines are never loaded into memory.
- **[ ] D.** In the Unix loader, linking always occurs after loading the executable into RAM.

**Answer:** `A,B,C`

**Explanation:**

- **A (True):** Static linking (`-static`, `.a`) embeds library code inside the binary, so updating the library requires recompilation.
- **B (True):** Dynamic linking (`.so`) defers linking to execution time and lets processes share one library copy.
- **C (True):** Dynamic loading loads a routine only when called, saving memory for unused code paths.
- **D (False):** In the Unix toolchain, **loading occurs after linking**.

**Note:** Do not confuse **dynamic linking** (shared libraries resolved at execution time) with **dynamic loading** (routines loaded from disk only when first called) — and remember: *linking precedes loading*.

---

### 21. [Calculation] 04 Main Memory & NUMA / *Practice*

Memory currently has free holes in order: `{100 KB, 500 KB, 200 KB, 300 KB, 600 KB}`. Four processes arrive sequentially requesting `212 KB`, `417 KB`, `112 KB`, and `426 KB`. Show which hole each request receives (or if it fails) under **(a) First Fit**, **(b) Best Fit**, and **(c) Worst Fit**.

**Answer:** **(a) First Fit:** 212→500, 417→600, 112→288, **426→fails**.
**(b) Best Fit:** 212→300, 417→500, 112→200, 426→600 (**all 4 succeed**).
**(c) Worst Fit:** 212→600, 417→500, 112→388, **426→fails**.

**Explanation:** **(a) First Fit:**

- `212` → 500 (rem 288): `{100, 288, 200, 300, 600}`
- `417` → 600 (rem 183): `{100, 288, 200, 300, 183}`
- `112` → 288 (rem 176): `{100, 176, 200, 300, 183}`
- `426` → **fails** (max hole = 300 KB).

**(b) Best Fit:**

- `212` → 300 (rem 88)
- `417` → 500 (rem 83)
- `112` → 200 (rem 88)
- `426` → 600 (rem 174) — **all 4 succeed**.

**(c) Worst Fit:**

- `212` → 600 (rem 388)
- `417` → 500 (rem 83)
- `112` → 388 (rem 276)
- `426` → **fails** (max hole = 300 KB).

**Note:** Remember that leftover fragments remain as reusable holes (e.g., `112 KB` fits inside the `288 KB` leftover in First Fit and the `388 KB` leftover in Worst Fit).

---

### 22. [Reasoning] 04 Main Memory & NUMA / *Practice*

A multithreaded HPC application initializes a `64 GB` array on Thread 0 before launching 32 worker threads across 2 NUMA sockets. Why does this hurt performance under Linux's default policy, and what are **two** fixes using Linux NUMA policies or tools?

**Answer:** **Cause:** Under Linux's default **first-touch policy**, Thread 0's serial initialization places all 64 GB on Socket 0, forcing Socket 1 threads to pay remote-NUMA latency and saturating Socket 0's memory bandwidth.
**Fixes (any 2):** (1) Parallel first-touch initialization across worker threads; (2) Interleave pages via `numactl --interleave=all` (or `mbind()` / `set_mempolicy()`); (3) Enable AutoNUMA balancing (`/proc/sys/kernel/numa_balancing`).

**Explanation:** Because Linux backs heap allocations lazily on the NUMA node of the CPU that *first writes* each page (not at `malloc()`), serial initialization on Thread 0 allocates all 64 GB in Socket 0's local DRAM. Worker threads on Socket 1 must then cross the inter-socket interconnect for every access and contend on Socket 0's memory controllers.

- **Parallel first-touch:** Have each worker thread initialize the slice of the array it will process so pages land on local nodes.
- **Memory interleaving:** Run with `numactl --interleave=all` (or call `mbind()` / `set_mempolicy()`) to spread pages across both sockets for aggregate bandwidth.
- **AutoNUMA:** Enable `/proc/sys/kernel/numa_balancing` so the kernel detects remote accesses via NUMA hint faults and migrates pages locally.

**Note:** Calling malloc() on Thread 0 does not lock pages to Socket 0 by itself; it is Thread 0 writing (first-touching) the array that triggers physical page placement on Socket 0.

---

### 23. [Reasoning] 04 Main Memory & NUMA / *Practice*

A Linux server outputs the following from `vmstat 3` (memory columns are in **KiB**):

```
procs -----------memory---------- ---swap-- -----io---- -system-- ------cpu-----
 r  b   swpd    free   buff    cache   si   so    bi   bo   in   cs us sy id wa st
 0  0      0 4111564   3752 11718728    0    0     0    0    6    2  1  0 100 0  0
 1  0      0 4111564   3752 11718728    0    0     0    0  223  217  0  0 100 0  0
```

**Question:** Can a new memory allocation request of **5 GB** be supported?

**Answer:** **Yes.** Although raw `free` is only `4,111,564 KiB` (≈ 3.92 GiB / 4.21 GB), Linux holds `11,718,728 KiB` (≈ 11.18 GiB / 12.00 GB) in reclaimable **page cache**. Total immediately available RAM is `free + buff + cache ≈ 15.10 GiB (16.21 GB)`, easily supporting a 5 GB request without swapping.

**Explanation:** In Linux, unused RAM is put to work caching disk blocks and files (`buff` + `cache`). Looking only at `free = 4,111,564 KiB ≈ 3.92 GiB` is misleading:
• `free`: `4.11 × 10<sup>6</sup> KiB ≈ 3.92 GiB`
• `cache`: `11.72 × 10<sup>6</sup> KiB ≈ 11.18 GiB` (reclaimable on demand by the kernel)
• Combined available ≈ `15.1 GiB` (with `swpd = 0`, `si = so = 0`).
When a process allocates 5 GB, the kernel reclaims ~1.1 GB from clean page cache and satisfies the request cleanly in RAM.

**Note:** **Common Linux misconception:** Concluding 'No, because `free` is only ~3.92 GiB (4.21 GB) < 5 GB' is incorrect. Linux aggressively uses free RAM for reclaimable page `cache`; always include reclaimable `cache` and `buff` when judging whether an allocation fits.

---

### 24. [Formula & Concept] 04 Main Memory & NUMA / *Core Concept*

Compare the four tiers of the **Widening Memory Hierarchy** — **HBM**, **DDR DRAM**, **CXL.mem**, and **Byte-Addressable NVM** — across **latency**, **peak bandwidth**, **capacity**, and **persistence**.

**Answer:**

| Tier | Latency | Peak BW | Capacity | Persistent? |
| --- | --- | --- | --- | --- |
| HBM | ~80–100 ns | > TB/s | 10s of GB | No |
| DDR DRAM | ~80–100 ns | > 100 GB/s | 100s of GB | No |
| CXL.mem | ~200–400 ns | Low | TBs | No |
| Byte-Addressable NVM | ~300 ns | Medium | TBs | Yes |

**Explanation:** Each tier in the widening memory hierarchy trades off latency, bandwidth, capacity, and persistence:

- **HBM:** ~80–100 ns latency, > TB/s peak bandwidth, 10s of GB capacity, volatile (non-persistent).
- **DDR DRAM:** ~80–100 ns latency, > 100 GB/s peak bandwidth, 100s of GB capacity, volatile (non-persistent).
- **CXL.mem:** ~200–400 ns latency, low bandwidth, terabyte-scale capacity, volatile (non-persistent).
- **Byte-Addressable NVM:** ~300 ns latency, medium bandwidth, terabyte-scale capacity, and the only **persistent** tier.

**Note:** Note that HBM and DDR DRAM have *similar latency* (~80–100 ns) — HBM's advantage is **peak bandwidth (> TB/s)** at the cost of smaller capacity (10s of GB), while only Byte-Addressable NVM is persistent.

---

### 25. [Short Answer] 04 Main Memory & NUMA / *Practice*

What are the **5 tasks** performed by the **Unix loader** when loading a relocatable executable into main memory at load time?

**Answer:**

- Check permissions.
- Load the executable from disk into main memory via `mmap()`.
- Resolve relative addresses to absolute addresses using the start address (relocation).
- Initialize registers.
- Jump to the program's entry point.

**Explanation:** In the Unix toolchain, **loading happens after linking**. With load-time address binding, the compiler emits relocatable code and the Unix loader performs five steps in order: (1) verify file permissions, (2) map the executable image from disk into main memory using `mmap()`, (3) resolve relative addresses into absolute addresses using the chosen start address, (4) initialize CPU registers, and (5) jump to the program's entry point. If the starting address changes, the program only needs to be reloaded (not recompiled).

**Note:** Remember both the syscall used to load the executable (mmap()) and the stage order: linking always precedes loading.

---

### 26. [Short Answer] 04 Main Memory & NUMA / *Practice Quiz, Q10*

**Compaction** addresses which type of memory fragmentation?

**Answer:** **External fragmentation**

**Explanation:** **Compaction** shuffles allocated memory contents together so that scattered free holes merge into one large contiguous block, solving **external fragmentation**. It requires dynamic (**execution-time**) relocation and incurs significant copying overhead; it does *not* eliminate internal fragmentation.

---

### 27. [Single Choice] 04 Main Memory & NUMA / *2024 Sample Exam (Set A)*

In the compilation command `gcc -o test test.o -lm`, the executable is linked to the shared math library (`libm.so`). When does this dynamic linking occur?

- **[ ] A.** Compile time
- **[✓] B.** Execution time
- **[ ] C.** Load time
- **[ ] D.** None of the above

**Answer:** `B`

**Explanation:** Without the `-static` flag, `gcc` uses **dynamic linking** against the shared library (`libm.so`). Under dynamic linking, linking is postponed until **execution time**, allowing multiple processes to share one copy of the library in memory. Static linking (`gcc -static ... -lm` using `libm.a`) combines library code into the binary image before execution.

**Note:** Distinguish gcc -static (static linking into binary) from default gcc -lm (dynamic linking postponed until execution time).

---

### 28. [Single Choice] 04 Main Memory & NUMA / *2024 Sample Exam (Set B)*

In address binding and program loading, commonly used standard libraries are shared by many processes and linked _____.

- **[✓] A.** dynamically
- **[ ] B.** statically
- **[ ] C.** to absolute addresses
- **[ ] D.** to relative addresses

**Answer:** `A`

**Explanation:** Standard system libraries (such as `libc.so` and `libm.so`) are linked **dynamically** so that only a single read-only copy needs to reside in physical memory and be shared across processes, reducing disk/memory footprint and allowing library updates without recompiling executables.

**Note:** Static linking embeds a separate copy of the library inside every executable and requires recompilation when the library updates.

---

## 05 Virtual Memory & Demand Paging (60 questions)

### 1. [Calculation] 05 Virtual Memory & Demand Paging / *Practice*

A system has a **1 TB** (`2<sup>40</sup>` bytes) virtual address space, **4 KB** (`2<sup>12</sup>` bytes) pages, and **4-byte** page table entries (PTEs).
(1) What is the size of a **flat (single-level) page table** per process?
(2) How can you query the system's page size in Linux (system call and shell command)?

**Answer:** **(1) 1 GB per process** (`2<sup>28</sup>` entries × 4 B = `2<sup>30</sup>` B = 1 GB).
**(2)** System call `getpagesize()` or CLI command `getconf PAGESIZE`.

**Explanation:** **(1) Flat Page Table Size Calculation:**

- Number of virtual pages (PTEs) = `2<sup>40</sup> / 2<sup>12</sup> = 2<sup>28</sup>` entries.
- Page table size = `2<sup>28</sup> × 4 bytes = 2<sup>28</sup> × 2<sup>2</sup> = 2<sup>30</sup> bytes = <strong>1 GB</strong>` per process.

**(2) Page Size Trade-offs & Linux Queries:** Smaller pages reduce average internal fragmentation (`≈ 0.5 × page size`) but increase PTE count and page-table memory. Typical page sizes are **4 KB** on x86 and **64 KB** on ARM servers, queried via `getpagesize()` in C or `getconf PAGESIZE` in the shell.

**Note:** A flat 1-level page table requires contiguous RAM proportional to the entire virtual address space for every process (1 GB per process here), motivating multi-level, hashed, or inverted page tables.

---

### 2. [Short Answer] 05 Virtual Memory & Demand Paging / *Practice*

In a **Hashed Page Table** (used for >32-bit address spaces), each hash bucket points to a linked list (chain) to resolve collisions. What are the **3 fields** stored in each chain element, and how does translation proceed?

**Answer:** Each chain element stores **3 fields**: (1) **Virtual Page Number (VPN)**, (2) **mapped physical frame number**, and (3) **pointer to the next element** in the linked list.

**Explanation:** To translate a virtual address in a per-process hashed page table, the VPN is hashed into the hash table to locate a bucket's linked list. The lookup compares the requested VPN against field (1) of each element along the chain; on a match, field (2) yields the physical frame number, and otherwise traversal follows field (3) (the next pointer).

A **Clustered Page Table** modifies this design so each chain entry holds a cluster of PTEs for contiguous pages, improving efficiency for sparse address spaces.

**Note:** Do not confuse Hashed Page Table chain elements (VPN, frame number, next pointer — per process) with Inverted Page Table entries (<process-id, page-number> — one global table for the entire system).

---

### 3. [Calculation] 05 Virtual Memory & Demand Paging / *2023-01, Mock Exam*

Assuming a **1 KB (1024-byte)** page size, compute the **page number** and **offset** for the following decimal logical address references:
(1) `4315`
(2) `364316`

**Answer:** (1) **Page 4, Offset 219**
(2) **Page 355, Offset 796**

**Explanation:** With page size `S = 1024`:

- **(1) 4315:**
`p = ⌊4315 / 1024⌋ = 4` (since `4 × 1024 = 4096`)
`d = 4315 − 4096 = 219`
- **(2) 364316:**
`p = ⌊364316 / 1024⌋ = 355` (since `355 × 1024 = 363520`)
`d = 364316 − 363520 = 796`

**Note:** Always use **1024** (`2<sup>10</sup>`), never decimal 1000, for 1 KB, treating the 1 KB page size as 1024 addressable units.

---

### 4. [Single Choice] 05 Virtual Memory & Demand Paging / *2023-01, Q15*

Consider a logical address space of **128 pages** of **32 words** each, mapped onto a physical memory of **16 frames**.
(1) How many bits are in the **logical address**?
(2) How many bits are in the **physical address**?

- **[ ] A.** 1: 13 bits, 2: 9 bits
- **[ ] B.** 1: 13 bits, 2: 10 bits
- **[✓] C.** 1: 12 bits, 2: 9 bits
- **[ ] D.** 1: 12 bits, 2: 10 bits

**Answer:** `C`

**Explanation:**

- Words per page (frame) = `32 = 2<sup>5</sup>` → **offset = 5 bits**.
- Logical pages = `128 = 2<sup>7</sup>` → **logical address = 7 + 5 = 12 bits**.
- Physical frames = `16 = 2<sup>4</sup>` → **physical address = 4 + 5 = 9 bits**.

**Note:** Page size and frame size are always identical, so the **offset bit width (5 bits)** is shared by both logical and physical addresses.

---

### 5. [Single Choice] 05 Virtual Memory & Demand Paging / *2024-01, Q16*

Consider a process *P* of size *z* bytes. A page size of *s* bytes implies that the process requires *n* pages, where:

- **[✓] A.** n = ⌈z / s⌉
- **[ ] B.** n = ⌈s / z⌉
- **[ ] C.** n = ⌈z × s⌉
- **[ ] D.** n = ⌈z − s⌉

**Answer:** `A`

**Explanation:** Because paging allocates memory in whole fixed-size pages of *s* bytes, a process of size *z* needs **`n = ⌈z / s⌉`** pages (rounding up so any trailing partial bytes fit in the last page).

**Note:** Always round **up (ceiling)**, never down — even 1 extra byte beyond a page boundary requires an entire additional page (causing internal fragmentation).

---

### 6. [Single Choice] 05 Virtual Memory & Demand Paging / *Mock Exam*

When paging is used, if we **increase the page size**, which of the following best describes the impact on fragmentation?

- **[ ] A.** External fragmentation will be reduced.
- **[ ] B.** External fragmentation will be increased.
- **[ ] C.** Internal fragmentation will be reduced.
- **[✓] D.** Internal fragmentation will be increased.

**Answer:** `D`

**Explanation:** Paging already has zero external fragmentation. Average internal fragmentation is roughly `0.5 × page size` (wasted space in each process's last page), so increasing the page size **increases internal fragmentation** (while shrinking page table size and TLB misses).

**Note:** Remember the trade-off of **larger pages**: smaller page tables and fewer TLB misses, but **more internal fragmentation** (options A and B are irrelevant because paging has no external fragmentation).

---

### 7. [Calculation] 05 Virtual Memory & Demand Paging / *Mock Exam*

Paging avoids external fragmentation, but internal fragmentation still exists. If the page size is **1 KB (1024 bytes)** and the process size is **32,764 bytes**, what is the **internal fragmentation ratio**?

**Answer:** **4 / 32,768 ≈ 0.0122%** (4 bytes wasted out of 32,768 allocated bytes).

**Explanation:** 1. Pages needed: `⌈32,764 / 1,024⌉ = ⌈31.996⌉ = 32 pages`.
2. Allocated memory: `32 × 1,024 = 32,768 bytes`.
3. Internal fragmentation: `32,768 − 32,764 = 4 bytes`.
4. Fragmentation ratio: `4 / 32,768 = 1 / 8,192 ≈ 0.00012207 ≈ <b>0.0122%</b>`.

**Note:** Check the denominator carefully: use `(Allocated − Requested) / Allocated` (32,768), not `/ Requested`, and remember to multiply by 100 when reporting as a percentage.

---

### 8. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *Mock Exam, 2025-01, 2025-04, 2026-01, 2026-04*

Page replacement is important to support over-allocation of memory. Select ALL correct statement(s) for **page replacement**:

- **[✓] A.** A page fault occurs if the referenced page is not in physical memory.
- **[✓] B.** If there are no free frames on the free-frame list, a victim page must be evicted.
- **[✓] C.** It is important to replace a page that is unlikely to be referenced again in the immediate future.
- **[ ] D.** FIFO is the most optimal algorithm for finding a victim page.

**Answer:** `A,B,C`

**Explanation:**

- **A (True):** Referencing a non-resident page triggers a page fault trap to the OS.
- **B (True):** When the free-frame list is empty, page replacement selects and evicts a victim frame.
- **C (True):** Minimizing faults means evicting pages not needed soon.
- **D (False):** **Optimal (OPT)** is optimal; FIFO performs poorly and can even suffer from Belady's anomaly.

**Note:** This is a high-frequency exam question. Remember that **Optimal (OPT)** minimizes faults, whereas **FIFO** is suboptimal and false in option D.

---

### 9. [Calculation] 05 Virtual Memory & Demand Paging / *Mock Exam*

Assume we start with **5 free frames**. Given the reference string:
`7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 0, 3, 2, 1, 2, 0, 1, 7, 0, 1`
Run **(1) Optimal** and **(2) LRU**, listing the page numbers that cause page faults and the total fault count for each.

**Answer:** **(1) Optimal:** **7 faults** — `[7, 0, 1, 2, 3, 4, 7]`
**(2) LRU:** **7 faults** — `[7, 0, 1, 2, 3, 4, 7]`

**Explanation:** The first 5 distinct pages fill the 5 empty frames: **7, 0, 1, 2, 3** (5 faults; frames = `{7,0,1,2,3}`).
• At **4** (6th fault):
– **Optimal:** next uses are `2`(idx 8), `3`(9), `0`(10), `1`(15), `7`(19) → evict **7**. Frames become `{4,0,1,2,3}`.
– **LRU:** recency order (LRU→MRU) is `7, 1, 2, 3, 0` → evict **7**. Frames become `{4,0,1,2,3}`.
• Every access from `2, 3, 0, ..., 0, 1` hits inside `{0,1,2,3,4}`.
• At final **7** (7th fault): both evict a page no longer needed (OPT: 4/2/3; LRU: 4), then final `0, 1` hit → **7 faults** each.

**Note:** Although this is the standard benchmark reference string (where 3 frames yield FIFO = 15, LRU = 12, OPT = 9), here there are **5 frames**. Always trace for the specified frame count rather than reciting 3-frame totals from memory.

---

### 10. [Calculation] 05 Virtual Memory & Demand Paging / *Mock Exam*

In **three-level paging** (`| P1 | P2 | P3 | d |`), assume **128 KB** pages and **16-byte** page table entries on a **48-bit** virtual address machine. What are the bit widths of `P1`, `P2`, `P3`, and `d` so that every page table fits into one page?

**Answer:** **P1 = 5, P2 = 13, P3 = 13, d = 17**

**Explanation:** 1. Page size = `128 KB = 2<sup>17</sup> B` → **`d = 17` bits**.
2. Remaining VPN bits = `48 − 17 = 31` bits.
3. PTE size = `16 B = 2<sup>4</sup> B` → entries per page table = `2<sup>17</sup> / 2<sup>4</sup> = 2<sup>13</sup>` → max **13 bits** per level.
4. Fill inner levels first: **`P3 = 13`**, **`P2 = 13`**.
5. Remainder for outer level: **`P1 = 31 − 13 − 13 = 5`** (≤ 13, fits in 1 page).
Check: `5 + 13 + 13 + 17 = 48`.

**Note:** Always fill from the **innermost** level outward (`P3`, then `P2`, remainder to `P1`); putting the smaller bit count in `P3` leaves inner tables under-filled.

---

### 11. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *2025-01*

Different types of page tables can be implemented. Which page table implementation(s) below create a **page table per process**?

- **[✓] A.** Hashed page tables
- **[ ] B.** Inverted page tables
- **[✓] C.** Hierarchical page tables
- **[ ] D.** None

**Answer:** `A,C`

**Explanation:** Both **hierarchical (multi-level)** and **hashed (and clustered)** page tables are maintained **per process**. By contrast, an **inverted page table** keeps only **one global table for the entire system** with one entry `<pid, page#>` per physical frame.

**Note:** Students often forget whether **Hashed page tables** are global or per-process — they are **per-process**. Only **Inverted** page tables are system-wide (one table total).

---

### 12. [Calculation] 05 Virtual Memory & Demand Paging / *2025-01, 2025-04*

Given the following Page Table and Physical Memory (page size = **4**), what is the **physical address** for:
(1) **logical address 9**
(2) **logical address 7**

| Page Table |
| --- |
| Page | Frame |
| 0 | 6 |
| 1 | 3 |
| 2 | 0 |
| 3 | 1 |

| Physical Memory (Page Size = 4) |
| --- |
| Frame | Addresses |
| Frame 0 | 0, 1, 2, 3 |
| Frame 1 | 4, 5, 6, 7 |
| Frame 2 | 8, 9, 10, 11 |
| Frame 3 | 12, 13, 14, 15 |

**Answer:** (1) LA 9 → **PA 1** (page 2 → frame 0, offset 1 → `0 × 4 + 1 = 1`)
(2) LA 7 → **PA 15** (page 1 → frame 3, offset 3 → `3 × 4 + 3 = 15`)

**Explanation:** With page size `S = 4`, compute `p = ⌊LA / 4⌋`, `d = LA mod 4`, and `PA = PT[p] × 4 + d`:

- **(1) LA 9:** `p = ⌊9 / 4⌋ = 2`, `d = 9 mod 4 = 1` → Page 2 maps to Frame 0 → `PA = 0 × 4 + 1 = <strong>1</strong>`.
- **(2) LA 7:** `p = ⌊7 / 4⌋ = 1`, `d = 7 mod 4 = 3` → Page 1 maps to Frame 3 → `PA = 3 × 4 + 3 = <strong>15</strong>`.

*(For the Mock Exam variant LA 15: `p = 3, d = 3` → Frame 1 → `PA = 1 × 4 + 3 = 7`.)*

**Note:** Watch 0-based indexing: page 0 covers logical addresses 0..3, so LA 7 is offset 3 of page 1 (not page 2), and Frame 0 maps to physical addresses 0..3 (so 0 × 4 + 1 = 1).

---

### 13. [Calculation] 05 Virtual Memory & Demand Paging / *2025-01, 2025-04*

Assume we start with **5 free frames**. Given the reference string:
`{13, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 5, 0, 3, 2, 1, 2, 0, 1, 8, 0, 1}`
Run **(1) Optimal** and **(2) LRU**, listing the page numbers causing page faults and the total fault count for each.

**Answer:** **(1) Optimal:** **8 faults** — `[13, 0, 1, 2, 3, 4, 5, 8]`
**(2) LRU:** **9 faults** — `[13, 0, 1, 2, 3, 4, 5, 1, 8]`

**Explanation:** First 5 distinct pages fill frames: **13, 0, 1, 2, 3** (5 faults; frames `{13,0,1,2,3}`).
• At **4** (6th fault): both OPT (13 never used again) and LRU (13 oldest) evict **13** → `{4,0,1,2,3}`.
• Hits on `2, 3, 0`.
• At **5** (7th fault):
– **OPT:** `4` is never used again → evicts **4** → `{5,0,1,2,3}`. Then `0,3,2,1,2,0,1` all hit. Finally **8** faults (8th fault), `0,1` hit → **8 faults**.
– **LRU:** LRU→MRU before `5` is `1, 4, 2, 3, 0` → evicts **1** → `{5,0,4,2,3}`. Then `0,3,2` hit, but **1** faults (8th fault, evicts 4), `2,0,1` hit, **8** faults (9th fault, evicts 5), `0,1` hit → **9 faults**.

**Note:** Do not assume OPT and LRU match just because there are 5 frames. Here LRU makes a suboptimal eviction at `5` (evicting `1` instead of `4`), adding 1 extra fault.

---

### 14. [Calculation] 05 Virtual Memory & Demand Paging / *2025-01, 2025-04*

In **three-level paging** (`| P1 | P2 | P3 | d |`), assume **64 KB** pages and **16-byte** page table entries on a **48-bit** machine. What are the numbers of bits for `P1`, `P2`, `P3`, and `d` so that every page table fits into one page?

**Answer:** **P1 = 8, P2 = 12, P3 = 12, d = 16**

**Explanation:** 1. Page size = `64 KB = 2<sup>16</sup> B` → **`d = 16` bits**.
2. Remaining VPN bits = `48 − 16 = 32` bits.
3. PTE size = `16 B = 2<sup>4</sup> B` → entries per page table = `2<sup>16</sup> / 2<sup>4</sup> = 2<sup>12</sup>` → max **12 bits** per level.
4. Fill inner levels first: **`P3 = 12`**, **`P2 = 12`**.
5. Remainder for outer level: **`P1 = 32 − 12 − 12 = 8`** (≤ 12).
Check: `8 + 12 + 12 + 16 = 48`.

**Note:** Double-check powers of 2: `64 KB = 2<sup>16</sup>` (not `2<sup>17</sup>`, which is 128 KB).

---

### 15. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *2026-01*

When **context-switching** from one process to another process, which statement(s) are correct regarding the **TLB**?

- **[ ] A.** The TLB is reloaded from the process state (PCB).
- **[ ] B.** TLB misses will decrease.
- **[✓] C.** TLB misses will increase.
- **[ ] D.** There is no impact on TLB misses.

**Answer:** `C`

**Explanation:** The TLB is not saved/restored in the PCB (A is false). When switching to another process, cached virtual-to-physical mappings belong to the previous process and are flushed (or invalidated for non-global entries), so the new process starts with a cold TLB and **TLB misses will increase** (C) until the TLB warms up.

**Note:** Even on a select-all-that-apply question, only **one** option (**C**) is correct here. The OS restores the page-table base register (PTBR) from the PCB, not the TLB entries.

---

### 16. [Calculation] 05 Virtual Memory & Demand Paging / *2026-01, 2026-04*

In a **two-level TLB**, hit rate in L1 is **98%** with a `10 ns` hit latency; hit rate in L2 is **90%** with a `20 ns` hit latency; main memory access takes `100 ns`. Write the equation and compute the effective time for **translating an address** (excluding the time for accessing data).

**Answer:** **10.60 ns**
Equation: `0.98×10 + 0.02×0.90×(10+20) + 0.02×0.10×(10+20+100)`

**Explanation:** Under the course's **cumulative** 2-level TLB convention (address translation only, excluding data access):

`EAT = 0.98 × 10 + (1 − 0.98) × 0.90 × (10 + 20) + (1 − 0.98) × (1 − 0.90) × (10 + 20 + 100)`
`= 9.80 + 0.018 × 30 + 0.002 × 130 = 9.80 + 0.54 + 0.26 = <strong>10.60 ns</strong>`

*No-calculator shortcut:* `t₁ + (1 − h₁)t₂ + (1 − h₁)(1 − h₂)t_mem = 10 + 0.02(20) + 0.002(100) = 10.60 ns`.

**2026-04 variant (L2 hit rate = 96%):** `0.98×10 + 0.02×0.96×(10+20) + 0.02×0.04×(10+20+100) = 9.80 + 0.576 + 0.104 = <strong>10.48 ns</strong>` (shortcut: `10 + 0.02(20) + 0.0008(100) = 10.48 ns`).

**Note:** Cumulative latency warning: a non-cumulative formula wrongly gives 10.36 ns (or 10.264 ns for the 96% variant). Always write out the full cumulative equation and exclude final data access when requested.

---

### 17. [Calculation] 05 Virtual Memory & Demand Paging / *2026-01*

In Demand Paging, assume the system starts with **5 free frames**. Given the reference string:
`{9, 0, 1, 2, 0, 3, 0, 4, 4, 3, 0, 5, 0, 3, 9}`
Run the **LRU** page replacement algorithm. List the page references that cause page faults in order of occurrence, and the total number of page faults.

**Answer:** **8 page faults:** `[9, 0, 1, 2, 3, 4, 5, 9]`

**Explanation:** Step-by-step LRU trace (5 frames, order shown as LRU → MRU):

- `9, 0, 1, 2` → **4 faults**: `[9, 0, 1, 2]`
- `0` → hit: `[9, 1, 2, 0]`
- `3` → **fault (5)**: `[9, 1, 2, 0, 3]`
- `0` → hit: `[9, 1, 2, 3, 0]`
- `4` → **fault (6)**, evict `9`: `[1, 2, 3, 0, 4]`
- `4, 3, 0` → hit, hit, hit: `[1, 2, 4, 3, 0]`
- `5` → **fault (7)**, evict `1`: `[2, 4, 3, 0, 5]`
- `0, 3` → hit, hit: `[2, 4, 5, 0, 3]`
- `9` → **fault (8)**, evict `2`: `[4, 5, 0, 3, 9]`

Total: **8 page faults** → `[9, 0, 1, 2, 3, 4, 5, 9]`.

**Note:** Always update recency on a **hit** as well (for example, hitting `0` moves it to MRU, exposing `9` as LRU when `4` arrives).

---

### 18. [Calculation] 05 Virtual Memory & Demand Paging / *2026-01, 2026-04*

Given the following Page Table and Physical Memory (page size = **4**), write down the **content (value)** stored at:
(1) **logical address 15**
(2) **logical address 12**

| Page Table |
| --- |
| Page | Frame |
| 0 | 6 |
| 1 | 3 |
| 2 | 0 |
| 3 | 1 |

| Physical Memory (Page Size = 4) |
| --- |
| Frame (Base) | +0 | +1 | +2 | +3 |
| 0 (addr 0) | a | b | c | d |
| 1 (addr 4) | e | f | g | h |
| 2 (addr 8) | I | J | K | L |
| 3 (addr 12) | M | N | o | p |

**Answer:** (1) LA 15 → **`h`** (page 3 → frame 1, offset 3 → PA 7 → `h`)
(2) LA 12 → **`e`** (page 3 → frame 1, offset 0 → PA 4 → `e`)

**Explanation:** With page size `S = 4`, both addresses belong to Page 3, which maps to Frame 1 (base physical address 4):

- **(1) LA 15:** `p = ⌊15 / 4⌋ = 3`, `d = 15 mod 4 = 3` → Frame 1 → `PA = 1 × 4 + 3 = 7` → content is **`h`**.
- **(2) LA 12:** `p = ⌊12 / 4⌋ = 3`, `d = 12 mod 4 = 0` → Frame 1 → `PA = 1 × 4 + 0 = 4` → content is **`e`**.

**Note:** Check whether the prompt asks for the physical address (7 or 4) or the stored content (h or e), and watch for off-by-one errors: PA 4 is offset +0 of Frame 1 (e), not offset +3 of Frame 0 (d).

---

### 19. [Reasoning] 05 Virtual Memory & Demand Paging / *2026-01, 2026-04*

The **Clock (Second-Chance)** algorithm used in page replacement is described as an approximate algorithm.
(1) What algorithm is it approximating?
(2) Describe a scenario where it may not make the best decision because it misses key information.
(3) Propose one solution to this problem.

**Answer:** **(1)** Approximates **LRU**.
**(2)** With only a 1-bit reference bit, Clock cannot distinguish *when* or *how frequently* pages were accessed (nor whether they are dirty): a cold page accessed once just before the hand sweeps has `ref=1`, looking identical to a hot page used continuously — or if all pages have `ref=1`, Clock clears them all and degenerates to FIFO.
**(3)** Use **Linux's Active / Inactive two-list scheme** (promoting pages only on repeated access and reclaiming victims from the tail of the Inactive list), check the **dirty (modify) bit** to prefer evicting clean pages over dirty pages (avoiding disk writeback), or track multi-step recency / idle time via periodic scans or timestamps.

**Explanation:**

- **What it approximates:** **LRU (Least Recently Used)**, because exact LRU requires costly per-reference hardware timestamps or stack updates.
- **Failure scenario:** A 1-bit reference flag collapses all recent accesses into a binary `0/1`. Example: Page A was accessed 1,000 times recently, while Page B was accessed once just before the clock sweep; both have `ref = 1`, so on the next pass Clock may evict hot Page A before cold Page B. Similarly, if all frames have `ref = 1`, Clock wipes every bit in one full loop and degrades to FIFO, ignoring recency and ignoring whether evicting a dirty page costs an expensive disk write.
- **Solutions:** (a) **Linux's Active / Inactive two-list scheme** (promoting pages to Active only on repeated access and reclaiming victims from the tail of the Inactive list); (b) checking the **dirty (modify) bit** to prefer evicting clean pages over dirty pages to avoid disk writeback; or (c) tracking multi-step recency / idle time via periodic scans or timestamps.

**Note:** Some exam variants ask for all three parts (approximated algorithm, failure scenario, and solution), while shorter variants focus solely on the failure scenario. For Part (3), lead with **Linux's Active / Inactive two-list scheme**, checking the **dirty (modify) bit** to prefer clean victims, or periodic idle-time / timestamp recency tracking.

---

### 20. [Calculation] 05 Virtual Memory & Demand Paging / *2026-04*

In Demand Paging, assume the system starts with **6 free frames**. Given the reference string:
`{6, 9, 0, 1, 2, 0, 3, 0, 4, 4, 3, 0, 5, 0, 3, 7}`
Run the **LRU** page replacement algorithm. List the total number of page faults and the page references that cause page faults in order of occurrence.

**Answer:** **9 page faults:** `[6, 9, 0, 1, 2, 3, 4, 5, 7]`

**Explanation:** Step-by-step LRU trace (6 frames, LRU → MRU):

- `6, 9, 0, 1, 2` → **5 faults**: `[6, 9, 0, 1, 2]`
- `0` → hit: `[6, 9, 1, 2, 0]`
- `3` → **fault (6)**: `[6, 9, 1, 2, 0, 3]`
- `0` → hit: `[6, 9, 1, 2, 3, 0]`
- `4` → **fault (7)**, evict `6`: `[9, 1, 2, 3, 0, 4]`
- `4, 3, 0` → hit, hit, hit: `[9, 1, 2, 4, 3, 0]`
- `5` → **fault (8)**, evict `9`: `[1, 2, 4, 3, 0, 5]`
- `0, 3` → hit, hit: `[1, 2, 4, 5, 0, 3]`
- `7` → **fault (9)**, evict `1`: `[2, 4, 5, 0, 3, 7]`

Every single fault is a compulsory (first-time) miss on each of the 9 unique pages → **9 page faults**: `[6, 9, 0, 1, 2, 3, 4, 5, 7]`.

**Note:** With 6 frames and a final access to a brand-new page `7`, none of the evicted pages are referenced again, so only the 9 distinct pages cause compulsory faults.

---

### 21. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *Midterm, Q7*

Paging and TLB are important for Virtual Memory. Choose ALL correct answer(s):

- **[✓] A.** The TLB caches recent page-to-frame translations.
- **[✓] B.** On a TLB miss, the MMU walks the in-memory page table at extra cost.
- **[✓] C.** For a `2<sup>n</sup>`-byte page, the low *n* bits of a logical address are the offset.
- **[ ] D.** A TLB hit still needs one extra main-memory access to the page table.

**Answer:** `A,B,C`

**Explanation:**

- **A (True):** The TLB is a fast hardware cache holding recent `(page → frame)` mappings.
- **B (True):** On a TLB miss, the page table in main memory must be walked at main-memory latency cost.
- **C (True):** For a `2<sup>n</sup>`-byte page, the low `n` bits give the offset `d`, copied unchanged to the physical address.
- **D (False):** The purpose of a TLB hit is **eliminating** the in-memory page table access (leaving only the data access itself).

**Note:** Under strict all-or-nothing grading, verify option D carefully: a TLB hit requires **zero** page-table accesses in main memory.

---

### 22. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *Midterm, Q8*

Different page-table structures (hierarchical, hashed, inverted) can be used. Choose ALL correct answer(s):

- **[✓] A.** Multi-level page tables can avoid allocating entries for unused regions.
- **[✓] B.** Inverted tables save memory but need a search to look up.
- **[✓] C.** Hashed page tables suit sparse, large address spaces.
- **[ ] D.** A single-level page table is practical for 64-bit spaces with 4 KB pages.

**Answer:** `A,B,C`

**Explanation:**

- **A (True):** Hierarchical page tables only allocate inner sub-tables for active virtual regions.
- **B (True):** One global inverted page table (one entry per physical frame) saves substantial memory, at the cost of searching for `<pid, p>` on lookup.
- **C (True):** Hashed (and clustered) page tables handle large (>32-bit), sparse address spaces efficiently.
- **D (False):** A 64-bit space with 4 KB (`2<sup>12</sup>`) pages has `2<sup>52</sup>` entries — petabytes per process, which is impractical.

**Note:** Verify the numbers for D: `2<sup>64</sup> / 2<sup>12</sup> = 2<sup>52</sup>` PTEs per process — even with 4-byte PTEs that is `2<sup>54</sup> B = 16 PiB` per process.

---

### 23. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *Midterm, Q9*

Choose ALL correct answer(s) for **page-replacement algorithms**:

- **[✓] A.** OPT evicts the page not used for the longest time in the future.
- **[ ] B.** LRU, being a stack algorithm, can still suffer Belady's anomaly.
- **[✓] C.** FIFO can also exhibit Belady's anomaly.
- **[✓] D.** The clock algorithm approximates LRU via a reference bit.

**Answer:** `A,C,D`

**Explanation:**

- **A (True):** Definition of Belady's optimal algorithm.
- **B (False):** Because LRU is a **stack algorithm** (satisfying the inclusion property: pages in *N* frames ⊆ pages in *N+1* frames), LRU can **never** suffer from Belady's anomaly.
- **C (True):** FIFO is non-stack and exhibits Belady's anomaly (e.g., `1 2 3 4 1 2 5 1 2 3 4 5`: 3 frames = 9 faults, 4 frames = 10 faults).
- **D (True):** Clock / Second-Chance approximates LRU using a 1-bit hardware reference bit.

**Note:** Watch for the misleading phrasing in B (*'being a stack algorithm, can still suffer...'*): satisfying the stack (inclusion) property is precisely the mathematical reason that LRU and OPT can **never** suffer Belady's anomaly.

---

### 24. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *Midterm, Q10*

Which option(s) are correct about **demand paging and thrashing**?

- **[✓] A.** If the summed working sets exceed available frames, thrashing is likely.
- **[✓] B.** A fault on a valid non-resident page fetches it and restarts the instruction.
- **[ ] C.** Thrashing is high CPU utilization with low paging activity.
- **[✓] D.** The working-set model estimates active pages over a window Δ.

**Answer:** `A,B,D`

**Explanation:**

- **A (True):** When `Σ WSS<sub>i</sub> > available frames`, processes constantly steal and evict active pages, leading to thrashing.
- **B (True):** Page-fault handling reads the page from disk, updates the PTE, and restarts the interrupted instruction.
- **C (False):** Thrashing is the opposite — **low CPU utilization** with **high disk/paging activity**.
- **D (True):** Working set `W(t, Δ)` is the set of distinct pages referenced in the last `Δ` references.

**Note:** Thrashing is characterized by **low CPU utilization and high paging/disk I/O**. Never confuse heavy paging activity with high CPU utilization.

---

### 25. [Calculation] 05 Virtual Memory & Demand Paging / *Midterm, Q12*

A system uses **16 KB** pages and a single-level page table. The CPU issues the decimal logical address **`1,200,000`**. Determine the **page number `p`**, the **offset `d`**, and the **physical address formula** in terms of `PFN[p]`.

**Answer:** **p = 73**, **d = 3,968**
**PA = PFN[73] × 16,384 + 3,968**

**Explanation:** 1. Page size = `16 KB = 16 × 1,024 = 16,384 bytes (2<sup>14</sup> B)`.
2. Page number: `p = ⌊1,200,000 / 16,384⌋ = <b>73</b>`
Check: `73 × 16,384 = 1,196,032`.
3. Page offset: `d = 1,200,000 − 1,196,032 = <b>3,968</b>`.
4. Physical address: `PA = PFN[73] × 16,384 + 3,968`.

**Note:** Always convert binary kilobytes using `16 × 1,024 = 16,384` (not decimal `16,000`) when deriving `(p = 73, d = 3,968)`, then substitute the given `PFN[73]` from the page table.

---

### 26. [Calculation] 05 Virtual Memory & Demand Paging / *Midterm, Q14*

**EAT with a two-level TLB:** The L1 TLB has a **90%** hit rate and a `10 ns` lookup. The L2 TLB has an **85%** hit rate and a `30 ns` lookup. Reading from a single-level page table in memory adds `100 ns`. Compute the **Effective Access Time** without the data access.

**Answer:** **14.5 ns**

**Explanation:** Under the course's **cumulative** 2-level TLB convention (address translation only, excluding final data access):
`EAT = 0.90 × 10 + (1 − 0.90) × 0.85 × (10 + 30) + (1 − 0.90) × (1 − 0.85) × (10 + 30 + 100)`
`= 9.0 + 0.085 × 40 + 0.015 × 140`
`= 9.0 + 3.4 + 2.1 = <b>14.5 ns</b>`
*(Equivalent shortcut: `10 + 0.10(30) + 0.015(100) = 14.5 ns`.)*

**Note:** **Cumulative latency warning:** The phrasing *'adds 100 ns'* reflects serial, cumulative lookups. Dropping the prior L1/L2 lookup latencies yields an incorrect non-cumulative result of `13.05 ns`.

---

### 27. [Calculation] 05 Virtual Memory & Demand Paging / *Midterm, Q15*

**Cost of demand paging:** A memory access takes `100 ns`, while servicing a page fault takes `5 ms`.
(a) Compute the EAT at a fault rate of `p = 0.0002`.
(b) What is the largest `p` that keeps the EAT at or below `110 ns`?

**Answer:** **(a) 1,099.98 ns**
**(b) `p ≤ 10 / 4,999,900 = 1 / 499,990 ≈ 2.00 × 10<sup>−6</sup>`**

**Explanation:** Convert units: `T_mem = 100 ns`, `T_fault = 5 ms = 5,000,000 ns`.
**(a)** At `p = 0.0002`:
`EAT = (1 − 0.0002) × 100 + 0.0002 × 5,000,000`
`= 99.98 + 1,000 = <b>1,099.98 ns</b>` (~11× slowdown).
**(b)** Solve `(1 − p)·100 + p·5,000,000 ≤ 110`:
`100 + p·(4,999,900) ≤ 110`
`p ≤ 10 / 4,999,900 = 1 / 499,990 ≈ <b>2.00004 × 10<sup>−6</sup></b>` (at most ~1 fault per 500,000 accesses).

**Note:** **Unit conversion pitfall:** `1 ms = 10<sup>6</sup> ns` (not `10<sup>3</sup> ns`, which is one microsecond). Also keep the `(1 − p)` factor in part (a): `0.9998 × 100 = 99.98`, giving `1,099.98 ns` rather than `1,100 ns`.

---

### 28. [Calculation] 05 Virtual Memory & Demand Paging / *Midterm, Q16*

The page reference string is `1 2 3 4 1 2 5 1 2 3 4 5`. The system has **3 frames**, and all frames start empty. For **LRU**, write the **number of page faults** and the **references that cause page faults** (in order).

**Answer:** **10 page faults:** `1, 2, 3, 4, 1, 2, 5, 3, 4, 5`

**Explanation:** Step-by-step LRU trace (3 frames, shown as LRU → MRU):

- `1` → **fault** `[1]`
- `2` → **fault** `[1, 2]`
- `3` → **fault** `[1, 2, 3]`
- `4` → **fault** (evict 1) `[2, 3, 4]`
- `1` → **fault** (evict 2) `[3, 4, 1]`
- `2` → **fault** (evict 3) `[4, 1, 2]`
- `5` → **fault** (evict 4) `[1, 2, 5]`
- `1` → hit `[2, 5, 1]`
- `2` → hit `[5, 1, 2]`
- `3` → **fault** (evict 5) `[1, 2, 3]`
- `4` → **fault** (evict 1) `[2, 3, 4]`
- `5` → **fault** (evict 2) `[3, 4, 5]`

Total = **10 faults**: `1, 2, 3, 4, 1, 2, 5, 3, 4, 5`.

**Note:** **Belady string pitfall:** This is the classic Belady's anomaly string (`1 2 3 4 1 2 5 1 2 3 4 5`), where *FIFO* with 3 frames produces **9** faults. Do not write 9 by reflex: under **LRU** with 3 frames, steps 8 and 9 update recency so that `5` is evicted at step 10, producing **10 faults**.

---

### 29. [Single Choice] 05 Virtual Memory & Demand Paging / *Quiz 5*

What is the **primary purpose of the page table** in a virtual memory system?

- **[✓] A.** To map virtual addresses (pages) to physical addresses (frames)
- **[ ] B.** To allocate contiguous memory blocks
- **[ ] C.** To map physical addresses to virtual addresses
- **[ ] D.** To swap pages in and out of memory

**Answer:** `A`

**Explanation:** A page table maps each logical/virtual page number `p` to its corresponding physical frame number (PFN) in main memory, along with metadata bits (present/valid, dirty, permissions).

**Note:** Do not pick C — standard page tables map **virtual → physical** (even inverted page tables exist to serve virtual→physical lookups by searching `<pid, p>`).

---

### 30. [Single Choice] 05 Virtual Memory & Demand Paging / *Quiz 5*

Which Linux command is useful for checking **page faults, swap usage, and memory allocation** information?

- **[ ] A.** df
- **[ ] B.** ps
- **[✓] C.** vmstat
- **[ ] D.** du

**Answer:** `C`

**Explanation:** **`vmstat`** reports virtual memory statistics including free/buff/cache RAM, swap usage (`swpd`, `si`, `so`), I/O, and CPU stats. (`df` and `du` inspect disk/filesystem space; `ps` lists processes.)

**Note:** Distinguish Linux monitoring utilities: `vmstat` reports system-wide memory, swap, and paging statistics (alongside `perf` and `time` for measuring process page faults), whereas `df` and `du` inspect disk space and `ps` lists processes.

---

### 31. [Single Choice] 05 Virtual Memory & Demand Paging / *Quiz 5*

Which memory allocation algorithm is used by the **Linux kernel** as its **physical frame allocator**?

- **[✓] A.** Buddy system
- **[ ] B.** Best Fit
- **[ ] C.** First Fit
- **[ ] D.** Optimal

**Answer:** `A`

**Explanation:** The Linux kernel uses the **Buddy system** to manage physical page frames in power-of-2 sizes (`4 KB, 8 KB, 16 KB, ...`), supporting fast splitting and buddy coalescing. The SLAB allocator sits on top of Buddy for small kernel objects.

**Note:** Remember the Linux allocator stack: **Buddy system** (physical frames, powers of 2) → **SLAB allocator** (fixed-size kernel objects) vs. user-space **`ptmalloc`** (`brk`/`mmap`).

---

### 32. [Single Choice] 05 Virtual Memory & Demand Paging / *Quiz 5*

Memory access time is `100 ns`, page fault service time is `8 ms`, and the page fault probability is **`0.1%`**. What is the **Effective Access Time (EAT)**?

- **[ ] A.** 8 ms
- **[ ] B.** 800 ns
- **[✓] C.** 8099.9 ns
- **[ ] D.** 100 ns

**Answer:** `C`

**Explanation:** Convert units: `8 ms = 8,000,000 ns`; `p = 0.1% = 0.001`.
`EAT = (1 − 0.001) × 100 + 0.001 × 8,000,000 = 99.9 + 8,000 = <b>8,099.9 ns</b>` (~81× slowdown).

**Note:** **Two common arithmetic errors:** (1) `0.1% = 0.001`, not `0.1`; (2) `8 ms = 8 × 10<sup>6</sup> ns`, not `8,000 ns`.

---

### 33. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *Quiz 5*

Which statement(s) about the **page offset `d`** are true?

- **[ ] A.** The offset indexes the page table.
- **[✓] B.** For a `2<sup>n</sup>`-byte page, the offset is the low *n* bits.
- **[✓] C.** The offset is copied to the physical address unchanged.
- **[ ] D.** The offset selects the frame.

**Answer:** `B,C`

**Explanation:** In an *m*-bit virtual address with a `2<sup>n</sup>`-byte page, the **high `m − n` bits** form the page number `p` (which indexes the page table to select the frame), while the **low `n` bits** form the page offset `d` (B), which is copied unchanged into the physical address (C).

**Note:** Never confuse `p` (high bits → indexes page table → selects frame) with `d` (low bits → byte offset inside the frame, copied unchanged).

---

### 34. [Single Choice] 05 Virtual Memory & Demand Paging / *Quiz 5*

What is a **Translation Lookaside Buffer (TLB)** used for in memory management?

- **[✓] A.** To cache page table entries for faster memory address translation
- **[ ] B.** To store kernel logs for reference
- **[ ] C.** To allocate virtual memory dynamically
- **[ ] D.** To speed up access to disk storage

**Answer:** `A`

**Explanation:** The TLB is a small, fast associative hardware cache inside or beside the MMU that caches recent page table entries (`p → frame`) so address translation avoids an extra main-memory access on every TLB hit.

**Note:** Remember that the TLB caches **address translations (PTEs)** — not actual program data (which resides in the CPU L1/L2/L3 cache) and not disk blocks (which reside in the page cache).

---

### 35. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *Quiz 5*

On a **page fault to a valid but non-resident page**, which of the following occur?

- **[ ] A.** The process is terminated immediately.
- **[ ] B.** The reference is discarded and the program continues.
- **[✓] C.** The OS finds a free frame (or selects a victim frame).
- **[✓] D.** The page is read from disk and the faulting instruction is restarted.

**Answer:** `C,D`

**Explanation:** In demand paging, accessing a valid page whose present/valid bit is `i` (0) traps to the OS kernel (a normal **page fault**, not a crash or segmentation fault). Once the OS verifies the reference is valid, it locates a free frame or selects a victim frame (C), schedules a disk read to load the page from backing store, updates the PTE valid bit and frame number, and restarts the interrupted instruction transparently (D). Process termination (A) occurs only for an *invalid* memory reference or permission violation.

**Note:** Distinguish the two invalid-PTE cases: an illegal address or permission violation terminates the process (SIGSEGV), whereas a valid non-resident page is routine demand paging — the kernel fetches the page from backing store and restarts the instruction.

---

### 36. [Single Choice] 05 Virtual Memory & Demand Paging / *Quiz 5*

Which page-table bit avoids writing an **unmodified victim page** back to disk during page replacement?

- **[ ] A.** Reference bit
- **[✓] B.** Dirty (modify) bit
- **[ ] C.** Present bit
- **[ ] D.** Access bit

**Answer:** `B`

**Explanation:** The hardware sets the **dirty (modify) bit** whenever a page is written to. On eviction, only pages with `dirty = 1` need to be written back to backing store; clean pages (`dirty = 0`) still match disk and are simply discarded, cutting disk I/O in half on average.

**Note:** Don't confuse the 3 PTE bits: **Present/Valid bit** = in RAM?; **Reference/Access bit** = used recently (for Clock/LRU)?; **Dirty/Modify bit** = written to (must write back on eviction)?

---

### 37. [Single Choice] 05 Virtual Memory & Demand Paging / *Quiz 5*

In Linux, the **SLAB allocator** tracks each slab's status. Which of the following is **NOT** a valid slab status?

- **[ ] A.** Partial
- **[ ] B.** Empty
- **[✓] C.** Available
- **[ ] D.** Full

**Answer:** `C`

**Explanation:** A Linux slab exists in exactly one of three states: **Full** (all objects allocated), **Partial** (some allocated, some free), or **Empty** (all objects free). **`Available`** is not a valid slab status.

**Note:** Memorize both the 3 states (`Full`, `Partial`, `Empty`) and the allocation search order: **Partial → Empty → allocate new slab from Buddy**.

---

### 38. [Single Choice] 05 Virtual Memory & Demand Paging / *Practice*

When the Linux **SLAB allocator** receives a request for a new kernel object (e.g., an `inode`), in what order does it search for a free slot in the object's slab cache?

- **[ ] A.** Empty slab → Partial slab → Allocate new slab from Buddy
- **[✓] B.** Partial slab → Empty slab → Allocate new slab from Buddy
- **[ ] C.** Full slab → Partial slab → Empty slab
- **[ ] D.** Buddy system directly → Partial slab → Empty slab

**Answer:** `B`

**Explanation:** SLAB always tries a **Partial** slab first (to pack active slabs tightly and keep empty slabs reclaimable), falls back to an **Empty** slab if no partial slab exists, and only requests a **new slab** from the Buddy allocator if neither exists.

**Note:** Do not pick A (Empty first). Filling **Partial** slabs first avoids splitting unused Empty slabs so Empty slabs can be returned to the Buddy system under memory pressure.

---

### 39. [Single Choice] 05 Virtual Memory & Demand Paging / *Practice*

Which Linux virtual-memory system call reports whether pages of the calling process's virtual address space are currently **resident in physical RAM**?

- **[ ] A.** msync()
- **[ ] B.** mprotect()
- **[✓] C.** mincore()
- **[ ] D.** sbrk()

**Answer:** `C`

**Explanation:** • **`mincore(addr, len, vec)`:** fills `vec` indicating whether each page is resident in core (RAM).
• `msync()`: flushes dirty `mmap`-ed file pages to backing store.
• `mprotect()`: changes page protection flags (`PROT_*`).
• `sbrk()`: increments the heap breakpoint.

**Note:** Mnemonic: `m-in-core` stands for 'memory **in core** (physical RAM)'.

---

### 40. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *Practice*

Select ALL true statements about **Huge Pages** in Linux:

- **[✓] A.** Huge pages reduce TLB misses and page-table walks for large-footprint applications (e.g., databases, HPC, ML).
- **[✓] B.** Transparent Huge Pages (THP) allow the kernel to automatically promote or collapse pages and can be hinted with `madvise(MADV_HUGEPAGE)`.
- **[✓] C.** `hugetlbfs` requires explicit reservation of a huge-page pool and is requested via `mmap(..., MAP_HUGETLB, ...)`.
- **[ ] D.** Huge pages completely eliminate internal fragmentation.

**Answer:** `A,B,C`

**Explanation:**

- **A (True):** Fewer pages cover the same footprint, yielding dramatically higher TLB reach and fewer page walks.
- **B (True):** THP works transparently (configured via `/sys/.../transparent_hugepage` or `madvise(MADV_HUGEPAGE)`).
- **C (True):** Explicit `hugetlbfs` reserves a fixed pool (inspect `HugePages_Total` / `HugePages_Free` in `/proc/meminfo`) and allocates via `mmap(..., MAP_HUGETLB, ...)`.
- **D (False):** Larger pages **increase** internal fragmentation, memory bloat, and page-fault/zeroing cost.

**Note:** **`/proc/meminfo` diagnostic:** If `HugePages_Total: 0` and `HugePages_Free: 0`, explicit `mmap(..., MAP_HUGETLB)` requests will **fail** until an administrator pre-allocates huge pages.

---

### 41. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *Practice*

Select ALL true statements about **modern page table designs and ARMv8**:

- **[✓] A.** On ARMv8, a 4-level page table for 4 KiB pages uses a 12-bit offset and four 9-bit page-table indices (48-bit VA).
- **[✓] B.** In an ARMv8 TLB entry, `XN` stands for Execute Never and `nG` decides whether the entry is global or process-specific.
- **[✓] C.** Clustered page tables modify hashed page tables by storing a cluster of PTEs for contiguous pages per entry, suiting sparse address spaces.
- **[ ] D.** Inverted page tables allocate one page table per running process.

**Answer:** `A,B,C`

**Explanation:**

- **A (True):** A 4 KiB page has a 12-bit offset; with 8-byte (64-bit) PTEs, `4096/8 = 512 = 2<sup>9</sup>` entries per table, yielding `9|9|9|9|12 = 48 bits`.
- **B (True):** ARMv8 TLB entry attributes include upper flags `XN` (Execute Never) and `PXN` (Privileged XN), and lower flags `AF` (Access Flag), `AP` (Access Permissions), and `nG` (non-Global).
- **C (True):** Clustered page tables (Talluri et al.) pack multiple contiguous PTEs per hash-table entry for sparse address spaces.
- **D (False):** Inverted page tables use only **one system-wide page table**.

**Note:** ARMv8 TLB entry attributes: `XN` (Execute Never), `PXN` (Privileged Execute Never), `AF` (Access Flag), `AP` (Access Permissions), and `nG` (non-Global, distinguishing process-specific from global entries).

---

### 42. [Select ALL That Apply] 05 Virtual Memory & Demand Paging / *Practice*

Select ALL true statements about **Linux page reclamation, frame allocation, and user-space allocators**:

- **[✓] A.** In Linux's active/inactive list scheme, newly referenced pages have their access bit set to 1 and are placed at the rear of the active list.
- **[✓] B.** Global page replacement generally performs better and is more common than local replacement, though a process's performance depends on other processes.
- **[✓] C.** In user-space `malloc` (e.g., glibc `ptmalloc`), small requests come from the heap (`brk`/`sbrk`), while large requests (> ~128 KB) use a fresh `mmap` returned to the OS on `free`.
- **[ ] D.** Equal and proportional frame allocation automatically account for process priority and actual working-set usage.

**Answer:** `A,B,C`

**Explanation:**

- **A (True):** Under Linux's Active/Inactive lists, new or referenced pages get `access bit = 1` and join the rear of the active list; periodically access bits clear and pages at the front migrate to the inactive list for reclamation.
- **B (True):** Global replacement allows stealing frames across processes, yielding higher overall throughput.
- **C (True):** glibc `ptmalloc` serves small allocations from segregated heap bins (`brk`/`sbrk`, per-thread arenas) and large allocations (> ~128 KB) via `mmap`.
- **D (False):** Equal and proportional allocation ignore both **actual runtime usage** and **process priority**.

**Note:** Watch out for the direction in Linux's Active list (A): newly referenced pages enter at the **rear**, and aging pages exit from the **front** to the inactive list.

---

### 43. [Calculation] 05 Virtual Memory & Demand Paging / *Practice*

A Linux kernel **Buddy allocator** starts with a single free `256 KB` block and receives a `20 KB` allocation request. What block size is allocated, what is the **internal fragmentation** (in KB), and what **free buddy blocks** remain?

**Answer:** Allocated: **32 KB**; Internal fragmentation: **12 KB**; Remaining free buddies: **{32 KB, 64 KB, 128 KB}**.

**Explanation:** **Buddy System Splitting:**

`256 KB → (128, 128) → (64, 64, 128) → (32, 32, 64, 128)`

- Smallest power of 2 ≥ 20 KB is **`32 KB`** (since 16 KB < 20 KB).
- Internal fragmentation = `32 − 20 = <strong>12 KB</strong>`.
- Remaining free buddy blocks = **`{32 KB, 64 KB, 128 KB}`**.

Sanity check: `32 + 32 + 64 + 128 = 256 KB`.

**Note:** Always verify that the allocated block plus all remaining free buddy blocks sum to the original block size (32 + 32 + 64 + 128 = 256 KB).

---

### 44. [Reasoning] 05 Virtual Memory & Demand Paging / *Practice*

Explain how a user-space program on Linux can intercept memory accesses (exposing page faults to user space) using `mprotect()` and `sigaction()`. Give **two** distinct use cases for this mechanism.

**Answer:** Call **`mprotect()`** to remove read/write permissions on target pages so accesses trap with `SIGSEGV`, and register a custom handler via **`sigaction(SIGSEGV, ...)`** to catch the fault, service it, restore permissions, and resume.
**Common use cases (any 2 of 4):** (1) Object-oriented databases (demand-loading/dirty-tracking objects); (2) Snapshot processes (Copy-on-Write); (3) Tracing page usage; (4) Emulating new instructions.

**Explanation:**

- **Mechanism:** Use `mprotect(addr, len, PROT_NONE / PROT_READ)` to mark pages inaccessible (or read-only). When the program touches the region, the MMU triggers a protection fault, and the kernel delivers `SIGSEGV` to the handler installed via `sigaction()` (`<signal.h>`). The handler performs custom logic, adjusts protections via `mprotect()`, and returns to replay the faulting instruction.
- **Four canonical use cases:**
1. **Object-oriented databases:** fetch objects on demand, track dirty objects, use RAM as cache for larger DB.
2. **Snapshot processes (Copy-on-Write):** trap writes to snapshot pages before copying.
3. **Trace page usage:** profile memory access patterns.
4. **Emulate new instructions:** trap and emulate behavior in user space.

**Note:** Do not assume user space can never handle page faults: Linux exposes protection faults to user space through `mprotect()` combined with `sigaction(SIGSEGV)`.

---

### 45. [Reasoning] 05 Virtual Memory & Demand Paging / *Practice*

(a) Define **thrashing** and describe its symptoms on CPU and disk utilization.
(b) Explain how an OS can **approximate the working set** of a process using each page's hardware access bit and an **idle-time** counter.

**Answer:** **(a) Thrashing:** Combined active working sets exceed physical RAM → pages are evicted and immediately faulted back in → processes spend almost all time waiting on disk paging (**very low CPU utilization, very high disk utilization**).
**(b) Working-Set Approximation:** Maintain an `idle_time` per resident page and scan periodically:
• If `access_bit == 1` → clear access bit AND reset `idle_time = 0`.
• If `access_bit == 0` → add CPU time since last scan to `idle_time`.
• Working set = all pages with **`idle_time < T`**.

**Explanation:**

- **Causes of thrashing:** poor temporal locality, hot data larger than RAM, or degree of multiprogramming too high (`Σ WSS<sub>i</sub> > total frames`).
- **Working-set definition:** `W(t, Δ)` = distinct pages referenced in the last `Δ` memory references (changes across execution phases).
- **Approximation:** Tracking exact references on every instruction is too expensive, so the OS periodically scans resident pages, resetting `idle_time = 0` whenever `access_bit == 1` and accumulating elapsed CPU time whenever `access_bit == 0`. Pages with `idle_time < T` belong to the working set.
- **Prevention:** Allocate each active process enough frames for its working set, or suspend processes to **reduce the degree of multiprogramming**.

**Note:** On periodic working-set scans, remember both actions when `access_bit == 1`: clear the access bit **and** reset `idle_time = 0`. When `access_bit == 0`, add elapsed CPU time to `idle_time`; pages with `idle_time < T` remain in the working set.

---

### 46. [Formula & Concept] 05 Virtual Memory & Demand Paging / *Core Concept*

State the exact **1-level** and **2-level TLB Effective Access Time (EAT)** formulas (address translation only) under the cumulative convention, give the **no-calculator shortcut**, and verify the reference case (`h₁ = 90%, t₁ = 10 ns; h₂ = 80%, t₂ = 30 ns; t_mem = 100 ns`).

**Answer:** **1-level TLB:** `EAT = h₁·t₁ + (1 − h₁)·(t₁ + t_mem)`
**2-level TLB:** `EAT = h₁·t₁ + (1 − h₁)h₂·(t₁ + t₂) + (1 − h₁)(1 − h₂)·(t₁ + t₂ + t_mem)`
**No-calculator shortcut:** `t₁ + (1 − h₁)t₂ + (1 − h₁)(1 − h₂)t_mem`
**Reference check:** `10 + 0.10(30) + 0.02(100) = <strong>15.0 ns</strong>`.

**Explanation:** **Two Core Course Conventions:**

- **Address translation only:** Excludes the final data access in main memory (do not add an extra `+ t_mem`).
- **Cumulative serial lookup:** L2 hit pays `t₁ + t₂`; L2 miss pays `t₁ + t₂ + t_mem`.

**Worked 2-Level TLB Benchmarks (Cumulative Convention):**

- Reference case (`90%/10, 80%/30, 100`) → **15.0 ns**
- Midterm Q14 (`90%/10, 85%/30, 100`) → **14.5 ns**
- Mock Exam (`99%/10, 85%/20, 100`) → **10.35 ns**
- 2025-01 / 2025-04 (`90%/10, 90%/20, 100`) → **13.0 ns**
- 2026-01 (`98%/10, 90%/20, 100`) → **10.60 ns**
- 2026-04 (`98%/10, 96%/20, 100`) → **10.48 ns**

**Note:** **Two common pitfalls:** (1) Do not add an extra `+ t_mem` for data access when the question specifies address translation only (unlike some textbooks). (2) Do not use a non-cumulative formula; always include `t₁` on an L2 hit and `t₁+t₂` on an L2 miss.

---

### 47. [Formula & Concept] 05 Virtual Memory & Demand Paging / *Core Concept*

Give the 4-step recipe for computing a **3-level hierarchical page table bit split** (`| P1 | P2 | P3 | d |`) so every table fits in 1 page, plus the **4-level ARMv8 / x86-64** 4 KiB split.

**Answer:** **4-Step Recipe (m-bit VA, page = 2^(d) B, PTE = 2^(e) B):**
1. Offset bits = **`d`**; remaining VPN bits = `m − d`.
2. Entries/table = `2<sup>d</sup> / 2<sup>e</sup> = 2<sup>d−e</sup>` → max bits/level = **`d − e`**.
3. Fill inner levels first: **`P3 = d − e`**, **`P2 = d − e`**.
4. Outer level = remainder: **`P1 = (m − d) − 2(d − e)`** (verify `P1 ≤ d − e`).
**ARMv8 / x86-64 (48-bit VA, 4 KiB page, 8 B PTE):** `9 | 9 | 9 | 9 | 12`.

**Explanation:** **Worked Examples (48-bit VA):**

- 128 KB page, 4 B PTE: `d=17, e=2, max=15` → **`1 | 15 | 15 | 17`**
- 128 KB page, 16 B PTE (Mock Exam): `d=17, e=4, max=13` → **`5 | 13 | 13 | 17`**
- 64 KB page, 16 B PTE (2025-01/04): `d=16, e=4, max=12` → **`8 | 12 | 12 | 16`**
- 32 KB page, 8 B PTE (Practice): `d=15, e=3, max=12` → **`9 | 12 | 12 | 15`**

**Flat PT size formula:** `(2<sup>m</sup> / 2<sup>d</sup>) × PTE_size` (e.g., 1 TB RAM, 4 KB page, 4 B PTE → `2<sup>28</sup> × 4 B = 1 GB`).

**Note:** Quick powers-of-2 reference: `4 KB = 2<sup>12</sup>`, `16 KB = 2<sup>14</sup>`, `32 KB = 2<sup>15</sup>`, `64 KB = 2<sup>16</sup>`, `128 KB = 2<sup>17</sup>`; PTEs: `4 B = 2<sup>2</sup>`, `8 B = 2<sup>3</sup>`, `16 B = 2<sup>4</sup>`.

---

### 48. [Formula & Concept] 05 Virtual Memory & Demand Paging / *Core Concept*

State the **Demand Paging Effective Access Time (EAT)** formula and the formula for the **maximum page-fault rate `p`** that satisfies a slowdown cap (`EAT ≤ EAT_max`).

**Answer:** **EAT:** `EAT = (1 − p)·T_mem + p·T_fault`
**Max fault rate `p` for `EAT ≤ EAT_max`:** `p ≤ (EAT_max − T_mem) / (T_fault − T_mem)`

**Explanation:** Always convert milliseconds to nanoseconds first (`1 ms = 10<sup>6</sup> ns`) before plugging in values:

- **`100 ns` memory, `8 ms (8×10<sup>6</sup> ns)` fault:** at `p = 0.1% = 0.001` → `EAT = 0.999(100) + 0.001(8×10<sup>6</sup>) = <strong>8,099.9 ns</strong>` (~81× slowdown); for ≤ 10% slowdown (`EAT ≤ 110 ns`) → `p ≤ 10 / 7,999,900 ≈ <strong>1.25 × 10<sup>−6</sup></strong>` (< 1 fault per ~800k accesses).
- **`100 ns` memory, `5 ms (5×10<sup>6</sup> ns)` fault (Midterm Q15):** at `p = 0.0002` → `<strong>1,099.98 ns</strong>`; for ≤ 10% slowdown → `p ≤ 10 / 4,999,900 ≈ <strong>2.00 × 10<sup>−6</sup></strong>`.

**Note:** Do not confuse Demand Paging EAT (`(1 − p) × T_mem + p × T_fault`) with 2-Level TLB EAT (cumulative `t₁`, `t₁ + t₂`, `t₁ + t₂ + t_mem`), and keep the `(1 − p)` factor exact.

---

### 49. [Formula & Concept] 05 Virtual Memory & Demand Paging / *Core Concept*

Compare the two exact **LRU implementations** (Counter vs. Stack) and contrast **LFU** vs. **MFU** counting-based page replacement policies and their limitations.

**Answer:** **LRU Counter:** Copy logical clock into PTE counter on every access; evict smallest counter (requires linear page-table scan on eviction).
**LRU Stack:** Keep a stack of page numbers, move each referenced page to the top, and evict from the bottom (no eviction search, but requires special hardware and is still slow).
**LFU vs. MFU:** LFU evicts smallest reference count (retains stale formerly hot pages); MFU evicts largest count (assumes low-count pages just arrived). Both have high overhead and poorly approximate OPT.

**Explanation:** **Exact LRU Implementations:**

- **Counter implementation:** On each memory reference, copy a logical clock into the PTE's counter; on replacement, scan all entries to find the smallest counter. *Drawback:* linear search overhead on eviction plus memory writes on every access.
- **Stack implementation:** Keep a stack of page numbers; whenever a page is referenced, move it to the top of the stack and evict from the bottom. *Pro:* no search on eviction; *Con:* requires special hardware and is still slow on every memory reference.

**Counting-Based Policies:**

- **LFU (Least Frequently Used):** Evicts the page with the smallest access count; suffers when a page heavily used early remains stuck in memory after becoming cold.
- **MFU (Most Frequently Used):** Evicts the page with the largest count, based on the argument that a low-count page was probably just brought in and has yet to be used.
- Both incur high overhead and approximate OPT poorly. *(Classic 3-frame benchmark `7,0,1,2,0,3,0,4,2,3,0,3,0,3,2,1,2,0,1,7,0,1`: OPT = 9, LRU = 12, FIFO = 15.)*

**Note:** Because exact LRU (Counter or Stack) requires special hardware and remains costly, real OSes approximate LRU using Clock (Second-Chance) or Linux's Active/Inactive lists.

---

### 50. [Short Answer] 05 Virtual Memory & Demand Paging / *Practice*

Inspect the excerpt from `cat /proc/meminfo` below:

```c
MemTotal:       2012328 kB
MemFree:        1339388 kB
MemAvailable:   1785792 kB
HugePages_Total:      0
HugePages_Free:       0
Hugepagesize:      2048 kB
```

An application calls `mmap(..., MAP_HUGETLB, ...)` to allocate explicit huge pages. What problem will occur on this system, and why?

**Answer:** **Allocation fails (`MAP_FAILED` / `ENOMEM`)** because `HugePages_Total = 0` — no explicit huge-page pool has been reserved by root.

**Explanation:** Explicit huge pages via `hugetlbfs` / `MAP_HUGETLB` require root to explicitly pre-reserve the huge-page pool before `mmap(MAP_HUGETLB)` can succeed. Even though 1.7 GB of normal RAM is available, `HugePages_Total: 0` means zero 2 MB huge pages are reserved in the pool. By contrast, Transparent Huge Pages (THP) promote regular pages automatically without a pre-reserved pool.

**Note:** Do not confuse MemAvailable (regular 4 KB pages) with HugePages_Free (the reserved explicit huge-page pool).

---

### 51. [Formula & Concept] 05 Virtual Memory & Demand Paging / *Core Concept*

Define **Belady's Anomaly** and the **Inclusion (Stack) Property**. Which page replacement algorithms are stack algorithms, and what is the classic counterexample demonstrating Belady's anomaly?

**Answer:** **Belady's Anomaly:** Allocating *more* physical frames causes *more* page faults.
**Inclusion Property (Stack Algorithms):** Pages resident with *N* frames are always a subset of pages resident with *N+1* frames.
**Stack algorithms (immune):** **OPT** and **LRU**.
**Non-stack (vulnerable):** **FIFO** — on `1 2 3 4 1 2 5 1 2 3 4 5`, FIFO has **9 faults** (3 frames) vs. **10 faults** (4 frames).

**Explanation:** **Why Stack Algorithms Are Immune to Belady's Anomaly:**

- At every reference step *t*, a stack algorithm guarantees that the set of pages held in *N* frames is a subset of the set held in *N+1* frames.
- Consequently, every hit with *N* frames is also a hit with *N+1* frames, so adding frames can never increase total page faults.
- **OPT** and **LRU** satisfy the inclusion property; **FIFO** violates it.

**Classic Counterexample (`1 2 3 4 1 2 5 1 2 3 4 5`):**

- **FIFO (3 frames):** 9 faults → **FIFO (4 frames):** 10 faults (Belady's anomaly).
- **LRU (3 frames):** 10 faults → **LRU (4 frames):** 8 faults (monotonically non-increasing).

**Note:** On the Belady string 1 2 3 4 1 2 5 1 2 3 4 5 with 3 frames, FIFO gives 9 faults while LRU gives 10 faults — do not mix up the two numbers.

---

### 52. [Formula & Concept] 05 Virtual Memory & Demand Paging / *Core Concept*

How does user-space **`malloc()`** (e.g., glibc `ptmalloc`) satisfy **small** vs. **large (> ~128 KB)** allocations, and how does it manage free blocks and multithreaded contention?

**Answer:** **Small requests:** Carved from the process heap grown via `brk()` / `sbrk()`, managed via size-segregated **bins** (fast, small, large) and **per-thread arenas** to reduce lock contention.
**Large requests (> ~128 KB):** Served via a fresh anonymous **`mmap()`** region between heap and stack, returned directly to the OS via `munmap()` on `free()`.

**Explanation:**

- **Heap breakpoint (`brk` / `sbrk`):** The breakpoint marks the top of the heap; addresses between the breakpoint and the stack are invalid and fault on access. `brk(addr)` sets the breakpoint and `sbrk(incr)` increments it.
- **glibc `ptmalloc`:** Serves as the user-space counterpart to Buddy + SLAB, storing freed small blocks in size-segregated **bins** and using **multiple per-thread arenas** to avoid global heap lock contention.
- **Large allocations (> ~128 KB):** Handled via fresh anonymous `mmap()` mappings so calling `free()` releases the pages immediately back to the OS rather than fragmenting the heap.

**Note:** Freed small heap blocks are typically kept in malloc's bins for future reuse rather than shrinking brk immediately, whereas large mmap-backed allocations (> ~128 KB) are unmapped back to the OS on free.

---

### 53. [Formula & Concept] 05 Virtual Memory & Demand Paging / *Core Concept*

List the **6 steps of page-fault handling** in demand paging, and name the two Linux tools used to **measure page faults** for a program.

**Answer:**

- Trap to the OS on accessing a PTE marked invalid (`i`).
- Check the process's page table and permissions (if invalid reference → terminate process).
- Find a free physical frame (or evict a victim frame; write victim to disk only if dirty).
- Schedule a disk read to fetch the page from backing store into the allocated frame.
- Update the page table (set valid bit `v` and physical frame number).
- Restart the interrupted instruction.

**Linux measurement tools:** `perf` and `time`.

**Explanation:** When an instruction references a page with valid-invalid bit `i`, hardware traps to the OS kernel. For an illegal address, the kernel terminates the process; for a valid non-resident page, the kernel allocates a frame (writing back an evicted victim only if its dirty bit is 1), reads the page from disk, updates the PTE to valid, and transparently replays the interrupted instruction.

**Measuring page faults in Linux:** Use `perf` (e.g., `perf stat`) and the `time` utility to measure minor and major page faults for a command, alongside `vmstat` for system-wide memory and swap activity.

**Note:** After loading the page and updating the PTE, the OS restarts the exact faulting instruction rather than advancing to the next instruction.

---

### 54. [Reasoning] 05 Virtual Memory & Demand Paging / *Practice*

Why does the Linux kernel run the **SLAB allocator** on top of the **Buddy system** instead of using the Buddy allocator alone for all kernel memory allocations?

**Answer:** The Buddy system allocates power-of-2 physical frames (minimum 1 page = 4 KB), which causes severe **internal fragmentation** for small kernel structs (e.g., `task_struct`, inodes, file descriptors). SLAB carves Buddy pages into fixed-size per-type object caches, nearly eliminating internal fragmentation and speeding up reuse.

**Explanation:** Because Buddy manages contiguous physical frames in powers of 2 (`4 KB, 8 KB, 16 KB, ...`), allocating a small kernel object such as a 256-byte file descriptor directly from Buddy would waste over 93% of a 4 KB page (and non-power-of-2 multi-page requests waste up to ~50%).

The **SLAB allocator** sits on top of Buddy, creates dedicated slab caches for each frequently used kernel object type (`task_struct`, inodes, semaphores, file descriptors), packs objects tightly with minimal internal fragmentation, and keeps freed objects initialized and ready for fast reuse.

**Note:** Do not claim that the Buddy system eliminates internal fragmentation — Buddy causes internal fragmentation via power-of-2 rounding, which is why SLAB sits on top of it.

---

### 55. [Calculation] 05 Virtual Memory & Demand Paging / *Practice*

Suppose `N = 64` physical frames are distributed among 3 processes with virtual memory sizes `S₁ = 10`, `S₂ = 30`, and `S₃ = 120` pages. How many frames does each process receive under **proportional allocation**?

**Answer:** **`P₁ = 4`, `P₂ = 12`, `P₃ = 48`** frames.

**Explanation:** Under proportional frame allocation, each process *i* receives `aᵢ = N × (Sᵢ / S_total)` frames:

- Total virtual size: `S_total = 10 + 30 + 120 = 160` pages.
- `P₁`: `64 × (10 / 160) = <strong>4 frames</strong>`
- `P₂`: `64 × (30 / 160) = <strong>12 frames</strong>`
- `P₃`: `64 × (120 / 160) = <strong>48 frames</strong>`

Check: `4 + 12 + 48 = 64` frames. *(Note: Both equal and proportional allocation ignore actual runtime working-set usage and process priority.)*

**Note:** Do not confuse proportional allocation (`N × Sᵢ / S_total`) with equal allocation (`⌊N / M⌋ = 21` frames each), and remember both ignore process priority and runtime working-set usage.

---

### 56. [Short Answer] 05 Virtual Memory & Demand Paging / *Practice*

What is the OS **free-frame list**, what is **zero-fill-on-demand**, and what occurs during a page fault if the free-frame list is empty?

**Answer:** The **free-frame list** is a linked list of unused physical memory frames. **Zero-fill-on-demand** zeroes out a frame's previous contents before allocating it to a process (preventing data leaks). If the free-frame list is empty on a page fault, the OS invokes **page replacement** to evict a victim frame.

**Explanation:** The OS maintains a **free-frame list** (a linked list of free physical frames) so it can satisfy demand-paging faults and new allocations without scanning all of RAM. Before handing a frame to a process, the kernel applies **zero-fill-on-demand** — erasing any previous process's contents lazily when the frame is allocated.

Because demand paging permits memory over-allocation (e.g., 6 processes × 10 pages sharing 40 frames while each actively uses 5), if all free frames are eventually consumed and the free-frame list becomes empty, the next page fault triggers **page replacement**.

**Note:** Zero-fill-on-demand happens lazily when a page is first touched/faulted in rather than eagerly at malloc(), which also explains why Linux NUMA placement follows first-touch.

---

### 57. [Calculation] 05 Virtual Memory & Demand Paging / *Midterm Practice, Q12*

**Address translation:** A system uses **4 KB (4,096-byte)** pages and a single-level page table. The CPU issues the decimal logical address `61441`. Specify the **physical address** in decimal.

| Page # | Frame # |
| --- | --- |
| 10 | 0 |
| 15 | 2 |
| 20 | 4 |

**Answer:** **`8193`** (Page `15` → Frame `2`, offset `1` → `2 × 4,096 + 1 = 8,193`)

**Explanation:**

- **Page number:** `p = ⌊61,441 / 4,096⌋ = 15` (since `15 × 4,096 = 15 × 4,000 + 15 × 96 = 60,000 + 1,440 = 61,440`).
- **Page offset:** `d = 61,441 − 61,440 = 1`.
- **Page table lookup:** Page `15` maps to **Frame `2`**.
- **Physical address:** `PA = Frame × Page Size + d = 2 × 4,096 + 1 = 8,192 + 1 = <strong>8,193</strong>`.

---

### 58. [Single Choice] 05 Virtual Memory & Demand Paging / *2024-01, Q17*

Which page replacement algorithm makes replacement decisions such that the total number of page faults during execution of a process is the **minimum possible**?

- **[ ] A.** Least Recently Used (LRU) page replacement
- **[ ] B.** First-In, First-Out (FIFO) page replacement
- **[✓] C.** Optimal page replacement
- **[ ] D.** Not Recently Used (NRU) page replacement

**Answer:** `C`

**Explanation:** **Optimal (OPT) page replacement** evicts the page that will not be referenced for the longest time in the future, guaranteeing the lowest possible page-fault count for a fixed number of frames. Because future references cannot be known at runtime, OPT serves as an ideal theoretical benchmark for evaluating practical algorithms such as LRU and Clock.

**Note:** LRU performs well in practice, but only Optimal (OPT) is guaranteed to achieve the minimum possible number of page faults.

---

### 59. [Reasoning] 05 Virtual Memory & Demand Paging / *2024 Sample Exam (Set A)*

(1) What are common scenarios in which a **page fault** occurs?
(2) Describe the difference between a **major (hard)** page fault and a **minor (soft)** page fault.
(3) Summarize the actions taken by the OS when a valid page fault occurs.

**Answer:** (1) **Scenarios:** First access to a demand-paged code/data/heap/stack page, accessing a swapped-out page, writing to a copy-on-write (COW) page, or accessing an invalid/protected address (triggers `SIGSEGV`).
(2) **Major vs. Minor:** A **major (hard)** fault requires reading the page from secondary storage/swap (slow disk I/O, ms-scale); a **minor (soft)** fault is resolved purely in RAM without disk I/O (e.g., zero-fill-on-demand frame, page already in page cache/shared memory, or COW copy).
(3) **OS actions:** Trap to OS → verify validity/permissions → obtain free frame (evicting a victim if needed, writing back only if dirty) → load or zero the page → update PTE (frame + valid bit `v`) → restart the interrupted instruction.

**Explanation:**

- **Common page-fault scenarios:** Demand paging loads pages only when referenced, so faults occur on first access to executable/`mmap()`/heap/stack pages, when a previously evicted page is fetched back from swap, or on a write to a read-only copy-on-write (COW) page. (An illegal address or permission violation also traps as a fault and causes the OS to terminate the process.)
- **Major vs. Minor page faults:** A *major* page fault stalls the process for secondary-storage I/O (typically milliseconds) to read the page from disk or swap. A *minor* page fault requires no disk I/O because the OS can satisfy it immediately in memory (allocating a zeroed frame, mapping an already-resident shared/cached page, or duplicating a COW frame).
- **OS handling steps:** (1) Hardware traps on invalid PTE (`i`); (2) OS checks page table and permissions; (3) OS allocates a free frame from the free-frame list (or runs page replacement and writes out a dirty victim); (4) OS schedules disk read (for major fault) or zeroes/maps the frame; (5) OS updates the PTE with the physical frame number and sets valid bit `v`; (6) OS restarts the interrupted instruction.

**Note:** Remember that minor page faults do NOT hit disk; only major page faults trigger backing-store/swap I/O.

---

### 60. [Formula & Concept] 05 Virtual Memory & Demand Paging / *2024 Sample Exam (Set B)*

Illustrate the main **data structure** and **replacement actions** of the **Clock (Second-Chance)** page replacement algorithm in a pseudocode skeleton.

**Answer:** **Data structure:** Circular queue (ring) of resident frames, each with a hardware-set `ref` bit (0 or 1), plus a clock-hand pointer `hand`.
**Loop:** Inspect `ring[hand]`; if `ref == 0`, evict it, load new page, advance `hand`, and stop; if `ref == 1`, clear `ref = 0` (second chance), advance `hand = (hand + 1) % N`, and continue.

**Explanation:** **Data structures:**

- A **circular queue** (ring buffer) of `N` resident frames, where each frame stores a 1-bit hardware `ref` (reference) bit (initialized to `0` and set to `1` whenever the page is referenced).
- A **clock hand pointer** `hand` pointing to the next candidate frame to inspect.

**Pseudocode skeleton (select victim):**

```c
Frame* clock_select_victim(Frame ring[], int N, int *hand) {
    while (true) {
        Frame *f = &ring[*hand];
        if (f->ref == 0) {
            *hand = (*hand + 1) % N;   // advance hand past victim
            return f;                  // evict f (write back if dirty)
        } else {
            f->ref = 0;                // give second chance
            *hand = (*hand + 1) % N;
        }
    }
}
```

If all frames have `ref == 1`, the hand makes one full revolution clearing every bit to `0` and evicts the starting frame on the second pass (degenerating to FIFO).

**Note:** Always advance the clock hand modulo N both when clearing ref=1 AND after choosing the victim so the next scan starts at the following frame.

---

## 06 Synchronization (42 questions)

### 1. [Single Choice] 06 Synchronization / *2024-01*

A **race condition** refers to:

- **[✓] A.** A situation where several processes access and manipulate the same data concurrently.
- **[ ] B.** A situation where a single process accesses and manipulates the same data concurrently.
- **[ ] C.** A situation where no process accesses and manipulates the same data concurrently.
- **[ ] D.** None of the above.

**Answer:** `A`

**Explanation:** A **race condition** occurs when multiple processes or threads concurrently access and manipulate the same shared data without proper ordering, so the final outcome depends on the scheduling order of their instructions.

**Note:** A single thread accessing data alone cannot create a data race—all three data-race conditions require >1 concurrent thread, at least one write, and unordered accesses.

---

### 2. [Single Choice] 06 Synchronization / *2024-01*

Which of the following conditions stands true for **mutual exclusion**?

- **[ ] A.** No process accesses and manipulates the same data concurrently.
- **[✓] B.** If a process is executing in its critical section, then no other processes can be executing in their critical sections.
- **[ ] C.** Several processes access and manipulate the same data concurrently.
- **[ ] D.** None of the above.

**Answer:** `B`

**Explanation:** **Mutual exclusion** guarantees that at most **one** process or thread executes in its critical section (CS) at any instant: if process P_i is in its CS, no other process may enter its CS.

**Note:** Watch out for Option A: mutual exclusion is specifically defined in terms of exclusive execution inside a *critical section*; concurrent read-only access outside a CS is fine.

---

### 3. [Select ALL That Apply] 06 Synchronization / *2023-01, 2024-01*

Select the correct statement(s) regarding using a **mutex lock** to prevent a race condition:

- **[✓] A.** A process must acquire the lock before entering a critical section.
- **[ ] B.** A process need not acquire the lock before entering a critical section.
- **[ ] C.** A process must acquire the lock when it exits the critical section.
- **[✓] D.** A process releases the lock when it exits the critical section.

**Answer:** `A,D`

**Explanation:** Every critical section protected by a mutex follows the protocol: `acquire()` in the **entry section** before entering the CS, and `release()` in the **exit section** immediately after leaving the CS. Both calls must be executed atomically.

**Note:** Option order varies across exam variants—never memorize option letters; verify the semantics directly: acquire before entering the critical section, and release upon exiting.

---

### 4. [Single Choice] 06 Synchronization / *2026-01, 2026-04*

Which statement about `pthread_mutex_t` is correct?

- **[ ] A.** It can be locked multiple times from the same thread without unlocking it first.
- **[✓] B.** `pthread_mutex_lock()` will block the calling thread if the mutex is already locked.
- **[ ] C.** A thread can call `pthread_mutex_unlock()` before it has locked the mutex.
- **[ ] D.** `pthread_mutex_t` destroys itself when unlocked.

**Answer:** `B`

**Explanation:** A standard (non-recursive) Pthread mutex blocks any thread calling `pthread_mutex_lock()` while the lock is held by another thread.

- **A is false:** Re-locking a default mutex from the same thread causes self-deadlock.
- **C is false:** A mutex has ownership—only the thread that locked it may unlock it.
- **D is false:** You must explicitly call `pthread_mutex_destroy()`.

**Note:** Do not confuse a **mutex** (strict thread ownership; self-relocking deadlocks by default) with a **binary semaphore** (no ownership—any thread can call `sem_post()`).

---

### 5. [Single Choice] 06 Synchronization / *Mock Exam*

In the scalable Readers–Writers solution (using `read_mutex`, `rw_mutex`, and `read_count`), which processes contend on `read_mutex`?

- **[ ] A.** One reader
- **[ ] B.** One reader and all writers
- **[✓] C.** All readers
- **[ ] D.** All readers and one writer

**Answer:** `C`

**Explanation:** `read_mutex` protects only updates to the shared integer `read_count` (incrementing on reader entry and decrementing on reader exit). Writers never touch `read_count` or `read_mutex`, so **all readers** contend on `read_mutex`.

**Note:** Pay close attention to the exact lock name: `read_mutex` is contended by **all readers**, whereas `rw_mutex` is contended by **one reader (first/last) and all writers**.

---

### 6. [Select ALL That Apply] 06 Synchronization / *2025-01, 2026-01, 2026-04*

In the scalable solution for the Readers and Writers problem, what can the contention scope be on `rw_mutex`?

- **[ ] A.** One reader
- **[✓] B.** One reader and all writers
- **[ ] C.** All readers
- **[ ] D.** All readers and one writer

**Answer:** `B`

**Explanation:** In the Readers-First semaphore solution:

- Only the **first reader** (`read_count == 1`) calls `wait(rw_mutex)` and the **last reader** (`read_count == 0`) calls `signal(rw_mutex)`.
- **Every writer** calls `wait(rw_mutex)` before writing.

Therefore, contention on `rw_mutex` is between **one reader and all writers**.

**Note:** In multi-select questions, a single option may still be the only correct answer—here only option B holds, so avoid over-selecting.

---

### 7. [Short Answer] 06 Synchronization / *Mock Exam*

Write pseudocode for the **Readers-First** solution to the Readers–Writers problem that allows multiple readers concurrently while guaranteeing exclusive access for a single writer.

**Answer:** Shared: `Semaphore rw_mutex = 1, read_mutex = 1; int read_count = 0;`
Writer: `wait(rw_mutex); /* write */ signal(rw_mutex);`
Reader: lock `read_mutex`, `read_count++`, if `read_count == 1` call `wait(rw_mutex)`, unlock `read_mutex`; read; lock `read_mutex`, `read_count--`, if `read_count == 0` call `signal(rw_mutex)`, unlock `read_mutex`.

**Explanation:** Complete Readers-First semaphore implementation:

```c
Semaphore rw_mutex = 1;   // mutual exclusion for writers & first/last reader
Semaphore read_mutex = 1; // protects read_count
int read_count = 0;

// Writer
while (true) {
    wait(rw_mutex);
    /* perform reading and writing */
    signal(rw_mutex);
}

// Reader
while (true) {
    wait(read_mutex);
    read_count++;
    if (read_count == 1)
        wait(rw_mutex);
    signal(read_mutex);

    /* perform reading */

    wait(read_mutex);
    read_count--;
    if (read_count == 0)
        signal(rw_mutex);
    signal(read_mutex);
}
```

**Note:** Do not wrap the reading section itself inside `read_mutex`—that would serialize all readers and destroy concurrency. Also note that this readers-first policy can **starve writers**.

---

### 8. [Code Output] 06 Synchronization / *2026-01, 2026-04*

Review the Pthread code below (compiled and run). Describe the printout you expect to see and state the theoretical value range:

```c
int loop = 8; // (variant: loop = 3)
int count = 0;
void *thread_func(void *param) {
    for (int i = 0; i < loop; i++) count++;
    printf("count = %d\n", count);
}
int main(int argc, char *argv[]) {
    /* ... */
    pthread_create(&tid1, &attr1, thread_func, NULL);
    pthread_create(&tid2, &attr2, thread_func, NULL);
    pthread_join(tid1, NULL);
    pthread_join(tid2, NULL);
    /* ... */
}
```

**Answer:** **Non-deterministic output due to a data race on global `count`.** Final post-loop value has theoretical range **`2..16`** for `loop = 8` (**`2..6`** for `loop = 3`). Without clobbering, threads commonly print `8` & `16` (or `3` & `6`), or smaller values when lost updates occur.

**Explanation:** `count` is shared between `tid1` and `tid2` without synchronization, and `count++` compiles to three non-atomic instructions (`load → add 1 → store`).

- **No overlap (sequential):** prints `count = 8` then `count = 16` (for `loop = 3`: `3` and `6`).
- **Lost updates (theoretical minimum = 2):** T1 loads `0`, computes `1`, pauses before storing → T2 runs `loop − 1` iterations (`count = 7`) → T1 stores `1` (clobbering T2's work) → T2 starts its last iteration, loads `1`, computes `2`, pauses → T1 finishes its remaining `loop − 1` iterations → T2 stores `2`. Thus the final `count` can drop all the way to **`2`** (for any `loop ≥ 2`).
- **Fix:** Protect `count++` with a `pthread_mutex_t` or use C11 `atomic_fetch_add`.

**Note:** Do not assume the minimum final value is `loop` (8 or 3): non-atomic load–add–store clobbering allows lost updates to push the final value down to **`2`** (and an early `printf` can even observe `1` if overwritten mid-flight).

---

### 9. [Reasoning] 06 Synchronization / *2026-01, 2026-04*

When scheduling processes by priority while processes also acquire mutex locks, a high-priority process can be forced to wait indefinitely for a lower-priority process.

- Give a concrete 3-process example demonstrating this problem.
- What is the name of this problem?
- Demonstrate one solution using your example.

**Answer:** **Name:** **Priority Inversion**.
**Example:** `L` locks mutex `M` → `H` preempts `L` and blocks on `M` → `Mid` (no mutex needed) preempts `L` and runs indefinitely, starving `H`.
**Solution:** **Priority Inheritance Protocol** — `L` temporarily inherits `H`'s high priority while holding `M` so `Mid` cannot preempt `L`.

**Explanation:** **1. Concrete 3-Process Example (`L < Mid < H`):**

- Low-priority process `L` runs and acquires mutex `M`.
- High-priority process `H` becomes ready, preempts `L`, tries to lock `M`, and blocks waiting for `L`.
- Medium-priority process `Mid` (which does *not* need `M`) becomes ready. Because `Mid` has higher priority than `L`, `Mid` preempts `L` and runs indefinitely.
- Since `L` cannot obtain CPU time to finish its critical section and unlock `M`, high-priority `H` waits indefinitely behind lower-priority `Mid`.

**2. Name:** **Priority Inversion** (a classic liveness failure; famously occurred on Mars Pathfinder).
**3. Solution — Priority Inheritance:** While `H` is blocked on `M`, `L` temporarily **inherits `H`'s priority**. Now `Mid` cannot preempt `L`; `L` finishes its CS, unlocks `M`, reverts to its original low priority, and `H` immediately acquires `M` and executes.

**Note:** Always include all three processes (`L`, `Mid`, `H`)—with only `L` and `H`, the inversion is bounded by `L`'s critical section rather than indefinite.

---

### 10. [Single Choice] 06 Synchronization / *Quiz 6, Quiz 7*

In the **readers-first** solution for the readers–writers problem, which of the following can be true?

- **[✓] A.** Writers can starve.
- **[ ] B.** Readers can starve.
- **[ ] C.** Both readers and writers can starve.
- **[ ] D.** Starvation is impossible.

**Answer:** `A`

**Explanation:** In the **readers-first** policy, a reader only waits if a writer is *currently* inside the critical section. If a continuous stream of readers arrives while `read_count > 0`, `rw_mutex` is never released and waiting **writers can starve**.

**Note:** Conversely, in the **writers-first** policy, new readers must wait whenever any writer is waiting, so **readers** can starve.

---

### 11. [Select ALL That Apply] 06 Synchronization / *Quiz 6*

Which of the following are among the **three requirements** for a correct critical-section solution?

- **[✓] A.** Mutual exclusion
- **[ ] B.** Deadlock free
- **[ ] C.** Constant-time entry
- **[✓] D.** Bounded waiting

**Answer:** `A,D`

**Explanation:** The three standard critical-section requirements are:

- **Mutual exclusion** (Option A ✓)
- **Progress** (*omitted from the list*)
- **Bounded waiting** (Option D ✓)

**Why distractors fail:**

- **Deadlock free (B):** Not one of the three named requirements (even though Progress prevents entry-selection deadlock).
- **Constant-time entry (C):** False—a thread may have to wait for another thread's finite-duration CS to finish, which is bounded, not O(1) constant time.

**Note:** Seeing "three requirements" in the prompt can tempt you into selecting three options, even though only **two** of the three requirements appear here (`Progress` is intentionally omitted). Select only **A and D**.

---

### 12. [Single Choice] 06 Synchronization / *Quiz 6*

Select the system requirements for **liveness** in operating systems:

- **[ ] A.** A process waiting to enter the critical section will do so within a bounded time.
- **[ ] B.** Absence of starvation.
- **[ ] C.** All processes make progress during their execution.
- **[✓] D.** All of them.

**Answer:** `D`

**Explanation:** **Liveness** refers to the set of system properties ensuring that processes actually make progress rather than hanging forever—encompassing progress of all processes, absence of starvation, and bounded waiting to enter a critical section. Deadlock, livelock, starvation, and priority inversion are all **liveness failures**.

**Note:** Liveness is distinct from *safety* (mutual exclusion: 'nothing bad happens'). Liveness means 'something good eventually happens'—so all three statements belong to liveness.

---

### 13. [Select ALL That Apply] 06 Synchronization / *Quiz 6*

Which statements about **atomic instructions** are true?

- **[ ] A.** Test-and-set blocks the calling thread until the lock is free.
- **[✓] B.** CAS writes a new value only if the current value equals an expected value.
- **[✓] C.** A read-modify-write executes indivisibly, with no visible intermediate state.
- **[ ] D.** Atomics remove the need for a memory model.

**Answer:** `B,C`

**Explanation:**

- **B ✓:** `compare_and_swap(v, expected, v_new)` writes `v_new` if and only if `*v == expected`.
- **C ✓:** Hardware atomics execute read-modify-write indivisibly—either the whole operation completes or none of it is visible.
- **A ✗:** `test_and_set` returns immediately (non-blocking); the caller implements a busy-wait `while` loop around it.
- **D ✗:** Atomics still depend on the memory model (e.g., C11 `memory_order_relaxed` vs. `acquire`/`release`/`seq_cst`).

**Note:** Two common pitfalls: (1) hardware `test_and_set` never sleeps or blocks the thread—it returns the old boolean immediately; (2) atomics do not eliminate memory-ordering concerns.

---

### 14. [Single Choice] 06 Synchronization / *Quiz 6*

Which statement is true about **semaphores**?

- **[✓] A.** Semaphores can be used for both mutual exclusion and synchronization.
- **[ ] B.** Counting semaphores are only used in single-threaded programs.
- **[ ] C.** Semaphores always prevent deadlocks automatically.
- **[ ] D.** A binary semaphore can have values greater than 1.

**Answer:** `A`

**Explanation:** Semaphores serve both purposes:

- **Mutual exclusion:** Initialize a binary semaphore to `1` (or a counting semaphore to `N` for N resources).
- **Ordering synchronization:** Initialize to `0` so P1 runs `C1; signal(S);` and P2 runs `wait(S); C2;`.

**Note:** Semaphores do not prevent deadlocks—wrong ordering of `wait()` calls (e.g., two semaphores acquired in opposite orders) easily causes deadlock.

---

### 15. [Single Choice] 06 Synchronization / *Quiz 6*

Which of the following is true about **hardware-based synchronization**?

- **[✓] A.** It typically uses atomic CPU instructions to avoid race conditions.
- **[ ] B.** When a memory barrier is issued, only stores before it must be completed.
- **[ ] C.** It guarantees that no deadlocks can occur.
- **[ ] D.** It is slower than software-based busy-waiting implementations.

**Answer:** `A`

**Explanation:** Hardware synchronization relies on indivisible CPU atomic instructions (`fetch-and-add`, `test_and_set`, `CAS`) and memory barriers to prevent races cleanly and faster than pure software protocols like Peterson's.

**Note:** Watch out for Option B: a full memory barrier (like x86 `MFENCE`) orders **both loads and stores**, not stores alone. Atomics also never guarantee deadlock freedom.

---

### 16. [Single Choice] 06 Synchronization / *Quiz 7*

How does a **mutex** differ from a **binary semaphore**?

- **[ ] A.** They are identical.
- **[✓] B.** A mutex has an owner; a semaphore can be posted by any thread.
- **[ ] C.** A semaphore cannot block; a mutex can.
- **[ ] D.** A mutex can count above 1; a semaphore cannot.

**Answer:** `B`

**Explanation:** Although both are binary (0/1 or locked/unlocked), a **mutex enforces ownership**—only the thread that acquired it may unlock it—whereas a **binary semaphore has no ownership** and can be incremented (`signal()` / `sem_post()`) by any thread, making it ideal for cross-thread event signaling.

**Note:** Option D has it backwards: a *counting semaphore* counts from 0 to N (>1), whereas a mutex is strictly binary (locked/unlocked).

---

### 17. [Single Choice] 06 Synchronization / *Practice*

A multithreaded C program computes a global sum by having 8 threads update a shared `total` variable without locks. To eliminate the data race **without adding locks or atomics**, the programmer changes each thread to accumulate into its own local `private_sum` (and `main` sums them after `pthread_join`). Which necessary condition of a data race was broken?

- **[ ] A.** At least one access is a write.
- **[✓] B.** More than one thread accesses the same memory location concurrently.
- **[ ] C.** The accesses are unordered.
- **[ ] D.** Bounded waiting.

**Answer:** `B`

**Explanation:** Giving each thread its own private copy (**privatization**) breaks Data Race Condition 1: *>1 threads accessing the same memory location concurrently*. Each thread still writes (Condition 2 holds on its local variable), and no locks were added (Condition 3 not used during the loop).

**Note:** Know all three data-race breakers cold: **Privatization** breaks shared concurrent access; **Immutability** breaks ≥1 write; **Synchronization/ordering** breaks unordered accesses.

---

### 18. [Single Choice] 06 Synchronization / *Practice*

Why is a **spinlock** often preferred over a blocking (sleep-based) mutex for protecting a **very short** critical section on a **multicore** system?

- **[ ] A.** A spinlock guarantees bounded waiting and prevents starvation.
- **[✓] B.** A spinlock avoids the overhead of at least two context switches (blocking and waking up).
- **[ ] C.** A spinlock does not require hardware atomic instructions.
- **[ ] D.** A spinlock works efficiently on single-core systems without wasting CPU cycles.

**Answer:** `B`

**Explanation:** Putting a waiting thread to sleep and later rescheduling it incurs **at least two context switches** (running → waiting/ready → running). When a lock is held only briefly on another CPU core, spinning avoids this overhead.

**Note:** On a **single-core** CPU, spinning is counterproductive: the spinning thread burns its entire time quantum while preventing the lock holder from getting the CPU to release the lock.

---

### 19. [Single Choice] 06 Synchronization / *Practice*

In the queue-based (non-busy-waiting) semaphore implementation (`S->value--; if (S->value < 0) block();`), a counting semaphore `S` is initialized to `3`. Five threads call `wait(S)` and one thread calls `signal(S)`. What is the resulting value of `S->value` and how many threads are blocked in `S->list`?

- **[✓] A.** `S->value = −1`, 1 thread blocked
- **[ ] B.** `S->value = −2`, 2 threads blocked
- **[ ] C.** `S->value = 0`, 1 thread blocked
- **[ ] D.** `S->value = 1`, 0 threads blocked

**Answer:** `A`

**Explanation:** Step-by-step trace:

- Start: `S->value = 3` (0 blocked).
- 5 × `wait(S)`: `3 → 2 → 1 → 0 → −1` (block #1) `→ −2` (block #2).
- 1 × `signal(S)`: `−2 → −1`; since `−1 ≤ 0`, wake 1 thread from `S->list`.

Final state: **`S->value = −1`**, with `|−1| = 1` thread remaining blocked.

**Note:** Remember the invariant for queue-based semaphores: whenever `S->value < 0`, its magnitude `|S->value|` equals the exact number of blocked threads. Also note that `signal()` checks **`≤ 0`**, not `< 0`.

---

### 20. [Select ALL That Apply] 06 Synchronization / *Practice*

Which of the following statements about **memory models and memory barriers** are correct?

- **[ ] A.** A compiler memory barrier (`asm volatile("" ::: "memory")`) prevents the CPU from executing instructions out of order.
- **[✓] B.** A hardware memory barrier (such as x86 `MFENCE` / `_mm_mfence()`) forces the core to wait for memory accesses to complete so other cores see changes in order.
- **[✓] C.** In the `flag + data` pattern (`data = 42; ready = 1;`), pairing a release barrier on the writer with an acquire barrier on the reader prevents reading stale `data` when `ready == 1`.
- **[✓] D.** Memory models (strongly ordered vs. weakly ordered) are architecture-specific, e.g., x86 vs. ARM.

**Answer:** `B,C,D`

**Explanation:**

- **A ✗:** A compiler barrier only constrains *compiler* reordering (code order)—it emits zero CPU instructions and does not stop hardware out-of-order execution or cache reordering.
- **B ✓:** Hardware barriers (`MFENCE` / `_mm_mfence()`) enforce cross-core visibility order.
- **C ✓:** Writer release barrier + reader acquire barrier guarantees `data = 42` is visible before `ready = 1` is observed.
- **D ✓:** x86 is strongly ordered; ARM is weakly ordered.

**Note:** Distinguish the two reordering layers cleanly: **Compiler barrier** = stops compile-time code reordering only; **Hardware barrier** = stops runtime CPU/cache visibility reordering.

---

### 21. [Select ALL That Apply] 06 Synchronization / *Practice*

Which statements about **Peterson's solution** are true?

- **[✓] A.** Under sequential consistency on a single core with finite CS runtime, it satisfies mutual exclusion, progress, and bounded waiting.
- **[ ] B.** It supports an arbitrary number N of concurrent processes without modification.
- **[✓] C.** It can violate mutual exclusion on modern multicore CPUs if `turn = other` is reordered before `flags[me] = true`.
- **[✓] D.** Inserting memory barriers after `flags[me] = true` and after `turn = other` restores ordering across cores.

**Answer:** `A,C,D`

**Explanation:**

- **A ✓:** Satisfies all 3 CS requirements under its 3 assumptions (2 processes, 1 core / sequentially consistent memory, finite CS runtime).
- **B ✗:** Classic Peterson's solution works for **only two processes** (P_0 and P_1; `flags[2]`).
- **C ✓:** Reordering `turn = other` ahead of `flags[me] = true` lets both processes enter CS simultaneously.
- **D ✓:** Adding memory barriers after both writes fixes cross-core visibility.

**Note:** Always check the 3 assumptions of Peterson's solution: (1) **2 processes only**, (2) **1 core / sequentially consistent view**, (3) **finite CS runtime**.

---

### 22. [Select ALL That Apply] 06 Synchronization / *Practice*

Select **ALL** correct statements regarding POSIX/Pthread synchronization primitives:

- **[✓] A.** A thread must hold the associated mutex before calling `pthread_cond_wait(&cond, &mutex)`.
- **[ ] B.** `pthread_cond_wait()` keeps the mutex locked while the thread sleeps so no other thread can modify the condition.
- **[✓] C.** A binary semaphore can enforce event ordering (`C1` before `C2`) by initializing it to `0`.
- **[✓] D.** Calling `pthread_cond_broadcast()` wakes up all waiting threads, whereas `pthread_cond_signal()` wakes up one.

**Answer:** `A,C,D`

**Explanation:**

- **A ✓:** Caller must lock `mutex` before checking the predicate and calling `pthread_cond_wait`.
- **B ✗:** `pthread_cond_wait()` **atomically releases** the mutex when sleeping (otherwise no signaler could ever acquire the mutex to update the predicate) and re-acquires it before returning.
- **C ✓:** Init `S = 0`; P1 runs `C1; signal(S);`, P2 runs `wait(S); C2;`.
- **D ✓:** `signal` wakes one waiter; `broadcast` wakes all waiters.

**Note:** Option B is a frequent misconception: if `pthread_cond_wait` kept the mutex locked during sleep, no other thread could acquire it to signal, causing immediate deadlock.

---

### 23. [Code Output] 06 Synchronization / *Practice*

Examine the naive spinning semaphore `wait()` below (with `*S` initialized to `1`). Two threads T0 and T1 call `wait(S)` concurrently. Explain the bug in 1–2 sentences and write the corrected CAS-based loop.

```c
void wait(int *S) {
    while (*S <= 0) ; // busy wait
    (*S)--;
}
```

**Answer:** **Bug (TOCTOU race):** Checking `*S <= 0` and decrementing `(*S)--` are not atomic together—both T0 and T1 can pass the loop when `*S == 1` and both decrement `*S` (to `−1`), violating mutual exclusion.
**Fix:** Loop reading `v = atomic_load(S)` and break only if `v > 0 && compare_and_swap(S, v, v - 1) == v`.

**Explanation:** **Why it fails:** When `*S == 1`, T0 evaluates `*S <= 0` (false) and exits the `while` loop; before T0 runs `(*S)--`, T1 also sees `*S == 1` and exits the loop. Both decrement `*S` (potentially leaving `−1` or `0`) and enter the CS simultaneously.
**CAS-Fixed Version:**

```c
void wait(int *S) {
    for (;;) {
        int v = atomic_load(S);
        if (v > 0 && compare_and_swap(S, v, v - 1) == v)
            break; // atomically verified v > 0 AND decremented
    }
}
```

Note: `signal(S)` must also use an atomic increment (`atomic_fetch_add(S, 1)`), not bare `(*S)++`.

**Note:** Even if `(*S)--` were replaced with `atomic_fetch_sub(S, 1)` alone, checking `*S <= 0` separately beforehand still races. CAS is needed to make the **check and decrement** one indivisible step.

---

### 24. [Code Output] 06 Synchronization / *Practice*

A student implements a spinlock using GCC's atomic built-in `__sync_bool_compare_and_swap(&lock, expected, new_val)` (returns `true` on successful swap, `false` otherwise):

```c
int lock = 0; // 0 = unlocked, 1 = locked
void enter_cs() {
    while (__sync_bool_compare_and_swap(&lock, 0, 1)) ;
}
void exit_cs() {
    lock = 0;
}
```

What is the critical bug in `enter_cs()`, and what happens when Thread 1 calls `enter_cs()` while `lock == 0`?

**Answer:** **Bug:** Missing negation `!` before `__sync_bool_compare_and_swap` (should be `while (!__sync_bool_compare_and_swap(&lock, 0, 1)) ;`).
**Behavior:** When `lock == 0`, Thread 1 sets `lock = 1` and gets `true` (loops once), then on iteration 2 sees `lock == 1`, gets `false`, and enters CS; meanwhile **any other thread** seeing `lock == 1` gets `false` immediately and enters CS concurrently—breaking mutual exclusion.

**Explanation:** Step-by-step trace:

- **Thread 1 enters when `lock == 0`:**

- Iteration 1: CAS sees `lock == 0`, atomically sets `lock = 1`, returns **`true`** → stays in the `while` loop.
- Iteration 2: CAS sees `lock == 1 != 0`, fails, returns **`false`** → exits the loop and enters CS.

- **Thread 2 enters while `lock == 1`:**

- Iteration 1: CAS sees `lock == 1 != 0`, fails, returns **`false`** → **immediately exits the `while` loop and enters CS alongside Thread 1.**

**Result:** Every contending thread passes straight through whenever `lock == 1`, breaking mutual exclusion.

**Fix:**

```c
while (!__sync_bool_compare_and_swap(&lock, 0, 1)) ;
```

**Note:** Do not confuse `__sync_bool_compare_and_swap` (returns `true` on success, requiring `!`) with value-returning `compare_and_swap` (returns the old value `0` on success, requiring `while (CAS(&lock, 0, 1) != 0)`).

---

### 25. [Reasoning] 06 Synchronization / *Practice*

Review the consumer code below (assume `mutex` and `not_empty` are properly initialized, and `count` tracks items in a shared buffer). Identify **two distinct synchronization bugs**:

```c
void consume() {
    if (count == 0) {
        pthread_cond_wait(&not_empty, &mutex);
    }
    count--;
    pthread_mutex_unlock(&mutex);
}
```

**Answer:** **Bug 1:** Missing `pthread_mutex_lock(&mutex);` at the start (races on `count` and violates `pthread_cond_wait` precondition).
**Bug 2:** Using `if (count == 0)` instead of `while (count == 0)` (another thread may acquire `mutex` and alter the shared condition before the woken thread resumes, so the predicate must always be rechecked).

**Explanation:** **1. Missing `pthread_mutex_lock(&mutex);` before reading `count`:** Checking `count == 0` without the mutex creates a data race with producers/other consumers, and calling `pthread_cond_wait(&not_empty, &mutex)` without holding `mutex` is undefined behavior (and leads to lost wakeups).
**2. `if` instead of `while` around `pthread_cond_wait`:** Between a signal and this thread re-acquiring `mutex`, another thread may acquire `mutex` and alter the shared condition (e.g., another consumer takes the item), leaving `count == 0` again and causing `count--` to underflow to `−1`. Wrapping the wait in a `while` loop ensures the predicate is always rechecked before proceeding.
**Corrected code:**

```c
void consume() {
    pthread_mutex_lock(&mutex);
    while (count == 0) {
        pthread_cond_wait(&not_empty, &mutex);
    }
    count--;
    pthread_mutex_unlock(&mutex);
}
```

**Note:** Whenever analyzing `pthread_cond_wait`, verify the three-point checklist: (1) mutex locked before checking the predicate, (2) wait wrapped in `while` rather than `if` so the shared condition is always rechecked after re-acquiring `mutex`, and (3) mutex unlocked after the critical section.

---

### 26. [Reasoning] 06 Synchronization / *Practice*

In the Readers-First semaphore solution, suppose a programmer deletes `wait(read_mutex)` and `signal(read_mutex)` from the Reader code (leaving `read_count++`, `read_count--`, and `rw_mutex` untouched). Describe a concrete race scenario where **a reader and a writer access the shared data simultaneously**.

**Answer:** Suppose a Writer holds `rw_mutex` and `read_count == 0`: Reader 1 increments `read_count` to `1` and pauses before `wait(rw_mutex)` → Reader 2 increments `read_count` to `2`, sees `read_count != 1` (skipping `wait(rw_mutex)`), and immediately **reads** while the Writer is still **writing**.

**Explanation:** **Two concrete failure traces when `read_mutex` is removed:**

- **Entry race (classic):** A Writer currently holds `rw_mutex` and is modifying the buffer (`read_count == 0`). Reader 1 executes `read_count++` (now `1`) and gets preempted *before* calling `wait(rw_mutex)`. Reader 2 enters, executes `read_count++` (now `2`), checks `if (read_count == 1)` → **false**. Reader 2 skips `wait(rw_mutex)` and starts reading concurrently with the active Writer.
- **Exit race (lost update):** Two readers are active (`read_count == 2`). Both read `2` concurrently, decrement, and write back `1`—or on the next exit a lost update drops `read_count` to `0` prematurely and calls `signal(rw_mutex)` while a reader is still reading, letting a Writer enter.

**Note:** `read_mutex` performs two essential roles: (1) preventing lost updates on `read_count++`/`--`, and (2) holding subsequent readers back while the first reader is blocked inside `wait(rw_mutex)` waiting for an active writer.

---

### 27. [Reasoning] 06 Synchronization / *Practice*

Explain why **Peterson's solution** violates mutual exclusion on modern multicore CPUs. Give a step-by-step execution trace where both P_0 and P_1 enter the critical section simultaneously, and show exactly where **memory barriers** must be placed to fix it.

**Answer:** Compilers and out-of-order CPUs with private caches can reorder `turn = other` before `flags[me] = true`.
**Trace:** P0 runs `turn=1` first → P1 runs `turn=0`, `flags[1]=true`, sees `flags[0]==false` → **P1 enters CS** → P0 runs `flags[0]=true`, sees `turn==0` → **P0 enters CS**.
**Fix:** Insert `memory_barriers()` right after `flags[me] = true` and right after `turn = other`.

**Explanation:** **Why it fails:** `flags[me] = true` and `turn = other` write to unrelated variables with no data dependency, so the compiler or out-of-order CPU / weakly ordered memory model may reorder them or delay cache visibility across cores.
**Failure Trace:**

- P_0 reorders and executes `turn = 1;` before `flags[0] = true;` becomes visible.
- P_1 executes `turn = 0;`, `flags[1] = true;`, then checks `while (flags[0] && turn == 0)` → sees `flags[0] == false` → **P_1 enters CS**.
- P_0 now executes `flags[0] = true;` and checks `while (flags[1] && turn == 1)` → sees `turn == 0` → **P_0 also enters CS**. Mutual exclusion is broken.

**Barrier Fix:**

```c
flags[me] = true;
memory_barriers();
turn = other;
memory_barriers();
while (flags[other] && turn == other) ;
/* critical section */
flags[me] = false;
```

**Note:** A single barrier only between `flags[me] = true` and `turn = other` is not enough: the compiler or CPU can still reorder the `while` loop's load of `flags[other]` ahead of `turn = other` unless `memory_barriers()` is placed both after `flags[me] = true` and after `turn = other`.

---

### 28. [Code Output] 06 Synchronization / *Core Concept*

In the unsynchronized Producer–Consumer circular buffer with initial `counter = 5`, show a 6-step machine-instruction interleaving of `counter++` (producer) and `counter--` (consumer) that produces a wrong final value.

**Answer:** Producer loads `5` → computes `6`; Consumer loads `5` → computes `4`; Producer stores `6`; Consumer stores **`4`** (or **`6`** if the two stores swap) instead of the correct value **`5`**.

**Explanation:** Neither `counter++` nor `counter--` is atomic—each compiles into three machine instructions (load, add/sub, store). Starting from `counter = 5`:

- `S0` (Producer): `register1 = counter` (`5`)
- `S1` (Producer): `register1 = register1 + 1` (`6`)
- `S2` (Consumer): `register2 = counter` (`5`)
- `S3` (Consumer): `register2 = register2 − 1` (`4`)
- `S4` (Producer): `counter = register1` (`counter = 6`)
- `S5` (Consumer): `counter = register2` (`counter = 4`)

Final result is **`4`** (or **`6`** if `S4` and `S5` execute in reverse order) instead of **`5`**, because the second store overwrites the first update.

**Note:** A single C statement like `counter++` is not atomic at the hardware level unless implemented with an atomic fetch-and-add instruction or protected by a lock.

---

### 29. [Code Output] 06 Synchronization / *Core Concept*

Two Pthreads run `thread_func` concurrently (`counter` starts at `0`). Give two distinct valid outputs and explain why the job numbers can mismatch between start and finish:

```c
int counter = 0;
void* thread_func(void *arg) {
    counter++;
    printf("Job %d started.\n", counter);
    sleep(2);
    printf("Job %d finished.\n", counter);
    return NULL;
}
```

**Answer:** **Sequential:** `Job 1 started / Job 1 finished / Job 2 started / Job 2 finished`.
**Interleaved:** `Job 1 started / Job 2 started / Job 2 finished / Job 2 finished` (both threads read shared `counter == 2` after waking from `sleep(2)`).

**Explanation:** Two separate concurrency issues appear in this code:

- **Interleaved shared read across `sleep(2)`:** Thread 1 increments `counter` to `1`, prints `Job 1 started.`, and sleeps for 2 seconds. While Thread 1 sleeps, Thread 2 runs, increments `counter` to `2`, prints `Job 2 started.`, and sleeps. When both wake up, both read the shared `counter == 2` and print `Job 2 finished.`
- **Data race on `counter++`:** If both threads execute `counter++` simultaneously without a lock, lost updates can even cause both threads to observe `1`, or both can increment before either prints (printing `Job 2 started.` twice).

**Fix:** Protect the increment with a mutex and copy `counter` into a thread-private local variable (`int my_id = counter;`) before unlocking and calling `sleep(2)`.

**Note:** Because shared `counter` is read again after `sleep(2)`, making `counter++` atomic alone still allows `Job 2 finished.` to print twice—each thread must also snapshot its own ID into a private local variable.

---

### 30. [Short Answer] 06 Synchronization / *Core Concept*

Why are **preemptive kernels** (and SMP multicore systems) prone to kernel-mode race conditions? Give the classic `fork()` PID-allocation example.

**Answer:** Preemptive kernels allow a kernel-mode process to be preempted mid-update (and SMP runs two kernel threads simultaneously on separate cores). When P0 and P1 both call `fork()` concurrently, both can read `next_available_pid = 2615` before it is incremented, assigning **two child processes the exact same PID (2615)**.

**Explanation:** **Kernel Race Mechanics:**

- A **nonpreemptive kernel** is essentially free from race conditions on a uniprocessor because only one process is active in the kernel at a time.
- A **preemptive kernel** can preempt a process while executing inside kernel mode—and on **SMP multicore** hardware, two processes execute kernel code simultaneously on different cores.
- **PID-Allocation Race:** Both `P0` and `P1` invoke `pid_t child = fork();`. Without synchronization around the kernel's global `next_available_pid`, both read `2615` before either increments it, assigning duplicate PID `2615` to two distinct child processes.

**Note:** Do not assume race conditions occur only in user-space Pthreads—kernel data structures (open-file tables, memory lists, ready queues, `next_available_pid`) also require kernel locks.

---

### 31. [Code Output] 06 Synchronization / *Core Concept*

Write the atomic semantics and spinlock acquisition/release code for:
1. `test_and_set(bool *v)`
2. `compare_and_swap(int *v, int expected, int v_new)`
Which one is considered the **most general primitive for lock-free data structures**?

**Answer:** **1. `test_and_set`:** returns old `*v` and unconditionally sets `*v = true`; spinlock: `while (test_and_set(&lock)) ; /* CS */ lock = false;`
**2. `CAS`:** sets `*v = v_new` only if `*v == expected`, returns old value; spinlock: `while (compare_and_swap(&lock, 0, 1) != 0) ; /* CS */ lock = 0;`
**Most general lock-free primitive:** **Compare-and-Swap (CAS)**.

**Explanation:** **1. Atomic `test_and_set`:**

```c
bool test_and_set(bool *v) {
    bool v_old = *v;
    *v = true;
    return v_old;
}
// Spinlock (lock initialized to false):
while (test_and_set(&lock)) ;  // spins while old value was true
/* critical section */
lock = false;
```

**2. Atomic `compare_and_swap` / CAS:**

```c
int compare_and_swap(int *v, int expected, int v_new) {
    int v_now = *v;
    if (v_now == expected)
        *v = v_new;
    return v_now;
}
// Spinlock (lock initialized to 0):
while (compare_and_swap(&lock, 0, 1) != 0) ; // spins until old == 0
/* critical section */
lock = 0;
```

**Note:** Note the key difference: `test_and_set` unconditionally writes `true` on every call, whereas CAS updates `*v` only when `*v == expected` and generalizes to arbitrary lock-free data structures.

---

### 32. [Code Output] 06 Synchronization / *Core Concept*

Examine the **`flag + data`** producer–consumer snippet below (initially `data = 0; ready = 0;`):

```c
// Writer (Core 0)            // Reader (Core 1)
data = 42;                    while (!ready) ;
ready = 1;                    x = data;
```

Why can `x` end up equal to **`0`** (stale data) on a weakly ordered CPU, and how do **release/acquire barriers** fix it?

**Answer:** Without barriers, the writer's stores may reorder (`ready = 1` visible before `data = 42`) or the reader may speculatively load `data` before observing `ready == 1`, yielding `x == 0`.
**Fix:** Place a **release barrier** between `data = 42` and `ready = 1` on the writer, paired with an **acquire barrier** between `while (!ready)` and `x = data` on the reader.

**Explanation:** **Fixed Release/Acquire Pairing:**

```c
// Writer (Release)           // Reader (Acquire)
data = 42;                    while (!ready) ;
barrier(); // data → flag     barrier(); // flag → data
ready = 1;                    x = data;  // guaranteed 42
```

- **Writer release barrier:** Ensures all prior writes (`data = 42`) are globally visible *before* publishing `ready = 1`.
- **Reader acquire barrier:** Ensures the load of `ready == 1` completes *before* any subsequent read (`x = data`) executes.

**Note:** A barrier on only one side is insufficient on weakly ordered architectures (such as ARM): you must pair **release on the writer** with **acquire on the reader**.

---

### 33. [Reasoning] 06 Synchronization / *Core Concept*

In the bounded circular-buffer **Producer–Consumer** model using `buffer[BUFFER_SIZE]`, `counter`, `in`, and `out`:

- Which variables are **shared** vs. **private** (in the single-producer, single-consumer design)?
- How do `in` and `out` advance around the circular buffer, and why do `counter++` and `counter--` create a race condition?

**Answer:** **1. Shared:** `buffer[]`, `counter`, `BUFFER_SIZE`. **Private:** Producer's `in`, `next_produced`; Consumer's `out`, `next_consumed`.
**2. Wrap-around & race:** `in = (in + 1) % BUFFER_SIZE` and `out = (out + 1) % BUFFER_SIZE`. Concurrent `counter++` and `counter--` create a race condition because each compiles into three non-atomic steps (load → add/subtract → store) whose interleaving can overwrite one update.

**Explanation:** **1. Shared vs. Private Variables (single producer, single consumer):**

- **Shared (global):** `buffer[BUFFER_SIZE]`, `counter` (initially `0`), and constant `BUFFER_SIZE`.
- **Private:** Producer's write index `in` and item `next_produced`; Consumer's read index `out` and item `next_consumed`.

**2. Circular Index Wrap-Around & Race on `counter`:**

```c
// Producer                            // Consumer
while (counter == BUFFER_SIZE) ;       while (counter == 0) ;
buffer[in] = next_produced;            next_consumed = buffer[out];
in = (in + 1) % BUFFER_SIZE;           out = (out + 1) % BUFFER_SIZE;
counter++;                             counter--;
```

Both indices wrap modulo capacity via `in = (in + 1) % BUFFER_SIZE` and `out = (out + 1) % BUFFER_SIZE`. Although `in` and `out` are private to their respective threads, `counter` is updated concurrently by both: each of `counter++` and `counter--` compiles into three non-atomic steps (load → add/subtract → store), so interleaving them lets the later store overwrite the earlier update and corrupt `counter`.

**Note:** In the single-producer, single-consumer design, `in` and `out` are thread-private (each accessed by only one thread), whereas `buffer[]` and `counter` are shared—so the race condition occurs specifically on concurrent unsynchronized `counter++` and `counter--`.

---

### 34. [Formula & Concept] 06 Synchronization / *Core Concept*

What are the **three necessary conditions for a Data Race**, and how do you break each one?

**Answer:** 1. **>1 threads access the same memory location concurrently** → break via **Privatization**.
2. **At least one access is a write** → break via **Immutability** (read-only).
3. **Accesses are unordered** → break via **Synchronization / imposing order**.

**Explanation:** **Data Race Necessary Conditions & Breakers:**

| # | Necessary Condition | How to Break It |
| --- | --- | --- |
| 1 | >1 threads access the same memory location concurrently | Privatization: give each thread its own private copy |
| 2 | At least one access is a write | Immutability: make the shared data read-only |
| 3 | The accesses are unordered | Synchronization: impose order (mutex, atomic, barrier, join) |

**Note:** Do not confuse the **three data-race conditions** (concurrent shared location, ≥1 write, unordered) with the **three critical-section requirements** (mutual exclusion, progress, bounded waiting).

---

### 35. [Formula & Concept] 06 Synchronization / *Core Concept*

State the **three requirements** for a correct Critical-Section (CS) solution with their exact definitions (including the two parts of Progress).

**Answer:** 1. **Mutual Exclusion:** At most one process in its CS at a time.
2. **Progress:** If no process is in its CS, only processes *not in their remainder sections* decide who enters next, and selection cannot be postponed indefinitely.
3. **Bounded Waiting:** A bound exists on how many times other processes may enter their CSs after a process has requested entry.

**Explanation:**

- **Mutual Exclusion:** If process P_i is executing in its CS, then no other processes can be executing in their CSs.
- **Progress:** If no process is executing in its CS and some processes wish to enter their CSs, then: (a) only processes **not executing in their remainder sections** can participate in deciding which enters next, and (b) this selection cannot be postponed indefinitely.
- **Bounded Waiting:** There exists a bound on the number of times other processes are allowed to enter their CSs after a process has made a request to enter its CS and before that request is granted.

**Note:** Note that "deadlock-free" and "constant-time entry" are not among the three named critical-section requirements.

---

### 36. [Formula & Concept] 06 Synchronization / *Core Concept*

State the code and **three assumptions** of **Peterson's Algorithm**, and prove how shared variables `flags[2]` and `turn` guarantee **Mutual Exclusion**, **Progress**, and **Bounded Waiting** under sequential consistency.

**Answer:** **Assumptions:** 2 processes (P_0, P_1), single core / sequential consistency, finite CS runtime.
**Entry/Exit:** `flags[me] = true; turn = other; while (flags[other] && turn == other); /* CS */ flags[me] = false;`
**Mutual Exclusion:** Both in CS requires `flags[0] == flags[1] == true` and both `turn == 0` and `turn == 1` simultaneously—impossible.
**Progress:** A process in remainder has `flags == false`; if both contend, `turn` picks one immediately and its finite CS clears its flag.
**Bounded Waiting:** After P_i sets `flags[i] = true; turn = other;`, P_other enters at most **once** before setting `flags[other] = false` (or setting `turn = i` if it retries).

**Explanation:** **Assumptions:** (1) Exactly **2 processes** (P_0, P_1), (2) **1 core / sequentially consistent memory view**, and (3) **finite critical-section runtime**.

```c
// Shared: int turn; boolean flags[2] = {false, false};
// Private: me = mypid, other = 1 - mypid
while (true) {
    flags[me] = true;                  // express intent to enter
    turn = other;                      // politely yield turn
    while (flags[other] && turn == other) ;
    /* critical section */
    flags[me] = false;
    /* remainder section */
}
```

**Formal Proof of the 3 Critical-Section Requirements:**

- **Mutual Exclusion:** P_0 enters its CS only when `flags[1] == false || turn == 0` (with `flags[0] == true`), and P_1 enters only when `flags[0] == false || turn == 1` (with `flags[1] == true`). If both executed in CS simultaneously, both flags would be `true`, forcing `turn == 0` and `turn == 1` at the same time—a contradiction (whichever process wrote `turn = other` last overwrote `turn` and blocked itself).
- **Progress:** A process in its remainder section has `flags[other] == false`, so it cannot prevent the requesting process from entering. If both request simultaneously, `turn` takes a single value (`0` or `1`), so one process enters immediately, executes its finite CS, and clears `flags[me] = false`—selection is never postponed indefinitely.
- **Bounded Waiting:** Once P_i sets `flags[i] = true` and `turn = other`, P_other can enter its CS at most **once**: upon exiting CS, P_other sets `flags[other] = false` (letting P_i pass). Even if P_other immediately loops back to re-enter, it executes `turn = i`, which breaks P_i's spin condition and grants P_i entry before P_other can enter a second time.

**Note:** This proof holds strictly under sequential consistency: on modern multicore hardware, compiler or CPU reordering of `turn = other` ahead of `flags[me] = true` breaks the mutual-exclusion proof unless memory barriers are added.

---

### 37. [Formula & Concept] 06 Synchronization / *Core Concept*

Summarize the **5-layer Synchronization Abstraction Stack** (Approach, Level, Guarantee, Weakness).

**Answer:** Peterson's (software; fails on reordering) → Memory barriers (compiler+HW; ordering) → Atomics (HW; indivisible RMW) → Spinlock (built on atomics; busy-waiting) → Mutex/Semaphore (OS service; context-switch cost).

**Explanation:**

| Approach | Level | Guarantee | Main Weakness |
| --- | --- | --- | --- |
| Peterson's | Software | Mutual exclusion, progress, bounded wait | Fails on memory reordering |
| Memory barriers | Compiler + hardware | Memory access ordering | Low-level; ordering only |
| Atomics | Hardware | Indivisible RMW instruction sequence | Needs memory model / loop |
| Spinlock | Built on atomics | Mutual exclusion | Busy-waiting (wastes CPU) |
| Mutex / Semaphore | OS service | Mutual exclusion (+ sync/counting) | Context-switch cost (≥2) |

**Note:** Remember the trade-off boundary: **Spinlocks** waste CPU via busy-waiting (good for very short CS on multicore); **OS Mutexes/Semaphores** sleep to free the CPU (cost ≥2 context switches, better for longer waits or single-core).

---

### 38. [Formula & Concept] 06 Synchronization / *Core Concept*

Compare **Mutex**, **Binary Semaphore**, **Counting Semaphore**, and **Condition Variable** across: Value, Ownership, Typical Use, Overhead, and Pthread/POSIX API.

**Answer:** **Mutex:** locked/unlocked, has owner, protect CS.
**Binary Sem:** 0 or 1, no owner, cross-thread signaling/CS.
**Counting Sem:** 0..N, no owner, manage N identical resources.
**CondVar:** sleep until predicate holds (paired with mutex + `while` loop).

**Explanation:**

| Primitive | Value | Owner? | Typical Use | Overhead / API |
| --- | --- | --- | --- | --- |
| Mutex | locked / unlocked | Yes (locker unlocks) | Protect critical section | Spin or sleep (≥2 CSW); `pthread_mutex_lock/unlock` |
| Binary Sem | 0 or 1 | No (any thread posts) | Signaling / event ordering (init 0) or CS (init 1) | Atomic + context switch; `sem_wait/post` |
| Counting Sem | 0…N | No | Manage N identical resource instances | Atomic + context switch; `sem_init(..., N)` |
| CondVar | Predicate (external state) | Paired w/ mutex | Sleep until a shared predicate holds | Context switch; `pthread_cond_wait/signal/broadcast` |

**Note:** The defining semantic difference between a **mutex** and a **binary semaphore** is **ownership**.

---

### 39. [Formula & Concept] 06 Synchronization / *Core Concept*

Write the **non-busy-waiting (queue-based) semaphore** `wait()` and `signal()` implementations and state the key invariant relating `S->value` to `S->list`.

**Answer:** `wait`: `S->value--; if (S->value < 0) { enqueue; block(); }`
`signal`: `S->value++; if (S->value <= 0) { dequeue P; wakeup(P); }`
**Invariant:** When `S->value < 0`, `|S->value|` equals the exact number of blocked processes waiting in `S->list`.

**Explanation:**

```c
typedef struct {
    int value;
    struct process *list;
} semaphore;

void wait(semaphore *S) {
    S->value--;
    if (S->value < 0) {
        /* add this process to S->list */
        block(); // running -> waiting queue
    }
}

void signal(semaphore *S) {
    S->value++;
    if (S->value <= 0) {
        /* remove a process P from S->list */
        wakeup(P); // waiting -> ready queue
    }
}
```

**Why `<= 0` in `signal()`?** If 1 process is waiting, `S->value == −1`. Incrementing brings `S->value` to `0`—and that waiting process must still be woken up.

**Note:** Keep the inequalities distinct: `wait()` uses strict **`< 0`** (0 means the last resource was just taken, no block yet), whereas `signal()` uses **`<= 0`** (reaching 0 means 1 waiter still needs wakeup).

---

### 40. [Short Answer] 06 Synchronization / *Core Concept*

Contrast POSIX **named** vs. **unnamed** semaphores (`<semaphore.h>`, type `sem_t`): how is each created and destroyed, when is each used, and how do `sem_wait()` and `sem_post()` behave?

**Answer:** **Unnamed:** `sem_init(&sem, pshared, value)` / `sem_destroy(&sem)` — shared among threads in one process (`pshared = 0`) or processes sharing memory (`pshared != 0`).
**Named:** `sem_open(name, oflag, ...)` / `sem_unlink(name)` — identified by a filesystem-like name, usable across unrelated processes.
**Ops:** `sem_wait(&sem)` blocks while value is `0` then decrements; `sem_post(&sem)` increments and wakes a waiter (never blocks).

**Explanation:** POSIX defines two semaphore varieties under `<semaphore.h>` (type `sem_t`):

- **Unnamed semaphores:** Initialized in memory with `sem_init(sem_t *sem, int pshared, unsigned int value)` and cleaned up with `sem_destroy(sem_t *sem)`.

- `pshared == 0`: shared between threads of a single process (stored in global or heap memory).
- `pshared != 0`: shared between processes that have mapped a common shared-memory region.

- **Named semaphores:** Created or opened by string name via `sem_open(const char *name, int oflag, ...)` (also needs `<fcntl.h>`, `<sys/stat.h>`) and removed via `sem_unlink(const char *name)`. Because they are looked up by name, unrelated processes can synchronize without setting up shared memory first.
- **Shared operations:** `sem_wait(&sem)` decrements the value (blocking if the value is currently `0`); `sem_post(&sem)` increments the value and wakes a waiting thread or process if any is blocked.

**Note:** Only `sem_wait()` blocks (when the semaphore value is `0`); `sem_post()` increments the semaphore and returns immediately without blocking.

---

### 41. [Single Choice] 06 Synchronization / *2024-01, Q10*

The readers-writers problem and its solutions have been generalized to provide **reader-writer locks** on some systems. A process wishing to **modify** the shared data must request the lock in _____.

- **[ ] A.** only read mode
- **[✓] B.** only write mode
- **[ ] C.** read and write mode

**Answer:** `B`

**Explanation:** A reader-writer lock provides two acquisition modes: **read mode** (shared; multiple readers may hold the lock concurrently) and **write mode** (exclusive; only one writer may hold the lock, blocking all other readers and writers). Any process wishing to modify shared data must request the lock in **write mode** only.

**Note:** Do not pick 'read and write mode'; requesting write mode alone grants exclusive access to both read and modify the shared data.

---

### 42. [Single Choice] 06 Synchronization / *2024 Sample Exam (Set B)*

Which option below acts at the **hardware level** to enforce that memory loads and stores have completed in order?

- **[ ] A.** `asm volatile("" ::: "memory")`
- **[✓] B.** Intel's `MFENCE` instruction
- **[ ] C.** `__sync_bool_compare_and_swap()`
- **[ ] D.** `pthread_mutex_lock()`

**Answer:** `B`

**Explanation:** **Intel's `MFENCE` instruction** (also exposed via the `_mm_mfence()` intrinsic) is a **hardware memory barrier** that forces the CPU core to wait until preceding loads and stores complete in order across cores. `asm volatile("" ::: "memory")` is only a **compiler barrier** (it does not stop hardware out-of-order execution), `__sync_bool_compare_and_swap()` is an atomic CAS primitive, and `pthread_mutex_lock()` is a software/OS synchronization library call.

**Note:** Compiler barrier (asm volatile memory) prevents compiler reordering only; hardware reordering across cores requires a CPU fence instruction such as MFENCE.

---

## 07 Deadlocks (31 questions)

### 1. [Single Choice] 07 Deadlocks / *2023-01*

*"A process must be holding at least one resource and waiting to acquire additional resources that are currently being held by other processes."*
This necessary condition for deadlock is referred to as:

- **[ ] A.** Mutual exclusion
- **[ ] B.** No preemption
- **[✓] C.** Hold and wait
- **[ ] D.** Circular wait

**Answer:** `C`

**Explanation:** **Hold and wait** means a process holds at least one allocated resource while simultaneously waiting to acquire additional resources held by other processes.

**Note:** Distinguish **Hold and wait** (one process holding ≥1 resource while waiting for another) from **Circular wait** (a closed cycle T_0 → T_1 → … → T_0 of waiting processes).

---

### 2. [Single Choice] 07 Deadlocks / *2023-01*

A system has **12 tape drives** and 3 processes at time t_0 (leaving **3 free** drives):

| Process | Max Need | Current Allocation |
| --- | --- | --- |
| P0 | 10 | 5 |
| P1 | 4 | 2 |
| P2 | 9 | 2 |

Which of the following sequences is **safe** at time t_0?

- **[ ] A.** ⟨P0, P1, P2⟩
- **[✓] B.** ⟨P1, P0, P2⟩
- **[ ] C.** ⟨P2, P0, P1⟩
- **[ ] D.** ⟨P1, P2, P0⟩

**Answer:** `B`

**Explanation:** Compute `Need = Max − Allocation`: `P0 = 5`, `P1 = 2`, `P2 = 7`; `Work = Available = 3`.

- Only **P1** has `Need 2 ≤ 3` → runs, releases 2 → `Work = 3 + 2 = 5`.
- Now **P0** has `Need 5 ≤ 5` → runs, releases 5 → `Work = 5 + 5 = 10`.
- Finally **P2** has `Need 7 ≤ 10` → runs, releases 2 → `Work = 12`.

Unique safe sequence: **⟨P1, P0, P2⟩**.

**Note:** Classic follow-up: if P2 were granted 1 more tape drive (`Alloc = 3`, `Avail = 2`), P1 would finish (`Work = 4`), and then neither P0 (Need 5) nor P2 (Need 6) could run, leaving the state **unsafe**.

---

### 3. [Select ALL That Apply] 07 Deadlocks / *Mock Exam, 2025-01, 2025-04*

When detecting deadlocks using the Resource-Allocation Graph below, select **ALL** correct statements:

*[Diagram omitted in Markdown export]*

- **[ ] A.** There is a deadlock.
- **[ ] B.** There is no cycle in the graph, thus there is no deadlock.
- **[✓] C.** T2 will eventually release R1 and can break the cycle.
- **[✓] D.** T4 will eventually release R2 and can break the cycle.

**Answer:** `C,D`

**Explanation:** The graph **does** contain a cycle (`T1 → R1 → T3 → R2 → T1`), so (B) is false. However, both `R1` and `R2` have **2 instances** each:

- **T2** holds an instance of `R1` and waits for nothing → will finish and release `R1` to `T1`, breaking the cycle (**C**).
- **T4** holds an instance of `R2` and waits for nothing → will finish and release `R2` to `T3`, breaking the cycle (**D**).

Therefore there is **no deadlock** (A is false).

**Note:** Do not assume that a cycle implies deadlock. With multi-instance resources, a cycle is necessary but not sufficient—always check whether any non-blocked thread holds an instance of a resource in the cycle.

---

### 4. [Reasoning] 07 Deadlocks / *2026-01, 2026-04*

Given the following Resource-Allocation Graph, will deadlock(s) occur? Explain briefly.

*[Diagram omitted in Markdown export]*

**Answer:** **No deadlock will occur.** Although there is a cycle `T1 → R1 → T3 → R2 → T1`, both `R1` and `R2` have 2 instances: `T2` can finish and release `R1` (and `T4` can finish and release `R2`), breaking the cycle.

**Explanation:** **Step-by-step RAG analysis:**

- **Cycle exists:** `T1 → R1 → T3 → R2 → T1`.
- **Check instance counts:** Both `R1` and `R2` have **multiple (2) instances**, so a cycle alone only means deadlock is *possible*, not guaranteed.
- **Check if breakable:** Thread `T2` holds an instance of `R1` and has no outgoing request edges, so `T2` will eventually finish and release `R1` (which can be allocated to `T1`). Likewise, `T4` holds `R2` with no outgoing request edges and will release `R2` (for `T3`).
- **Conclusion:** The cycle is breakable → **no deadlock**.

**Note:** Be sure to state both (1) that a cycle exists and (2) why it is breakable via `T2` releasing `R1` or `T4` releasing `R2`. Claiming there is no cycle is incorrect.

---

### 5. [Calculation] 07 Deadlocks / *2026-01, 2026-04*

Consider the following system snapshot with 5 processes and 4 resource types (A, B, C, D). Is the system in a **safe state**? If so, identify a safe sequence of processes; if not, explain.

| Process | Allocation (A B C D) | Max (A B C D) | Available (A B C D) |
| --- | --- | --- | --- |
| P1 | 0 0 1 3 | 0 0 1 3 | 1 6 2 0 |
| P2 | 1 1 0 0 | 1 8 5 0 |  |
| P3 | 1 3 5 3 | 2 3 5 5 |  |
| P4 | 0 6 3 2 | 0 6 5 2 |  |
| P5 | 0 0 1 4 | 0 6 5 6 |  |

**Answer:** **Yes, safe.** `Need`: P1=(0,0,0,0), P2=(0,7,5,0), P3=(1,0,0,2), P4=(0,0,2,0), P5=(0,6,4,2). Valid safe sequence: **⟨P1, P3, P4, P5, P2⟩** (or ⟨P1, P3, P2, P4, P5⟩; 36 valid sequences exist).

**Explanation:** **Step 1 — Compute `Need = Max − Allocation`:**

| Process | Need (A B C D) |
| --- | --- |
| P1 | 0 0 0 0 |
| P2 | 0 7 5 0 |
| P3 | 1 0 0 2 |
| P4 | 0 0 2 0 |
| P5 | 0 6 4 2 |

**Step 2 — Safety Trace (`Work = (1, 6, 2, 0)`):**

- **P1:** `(0,0,0,0) ≤ (1,6,2,0)` ✓ → `Work = (1,6,2,0) + (0,0,1,3) = (1, 6, 3, 3)`
- **P3:** `(1,0,0,2) ≤ (1,6,3,3)` ✓ → `Work = (1,6,3,3) + (1,3,5,3) = (2, 9, 8, 6)`
- **P4:** `(0,0,2,0) ≤ (2,9,8,6)` ✓ → `Work = (2,9,8,6) + (0,6,3,2) = (2, 15, 11, 8)`
- **P5:** `(0,6,4,2) ≤ (2,15,11,8)` ✓ → `Work = (2,15,11,8) + (0,0,1,4) = (2, 15, 12, 12)`
- **P2:** `(0,7,5,0) ≤ (2,15,12,12)` ✓ → `Work = (2,15,12,12) + (1,1,0,0) = (3, 16, 12, 12)`

All 5 processes finish → **Safe State**.

**Note:** Always add a finished process's **`Allocation`** (not `Max` and not `Need`) back to `Work`. Also note that P4 can run before P3 since `(0,0,2,0) ≤ (1,6,2,0)`.

---

### 6. [Select ALL That Apply] 07 Deadlocks / *Quiz 6, Quiz 7*

Which of the following are among the **four necessary conditions for deadlock**?

- **[ ] A.** Priority inversion
- **[✓] B.** Hold and wait
- **[✓] C.** Circular wait
- **[ ] D.** Busy waiting

**Answer:** `B,C`

**Explanation:** The four necessary conditions for deadlock are **Mutual exclusion**, **Hold and wait** (B), **No preemption**, and **Circular wait** (C). Neither *priority inversion* nor *busy waiting* is a necessary deadlock condition.

**Note:** Don't mix up general synchronization issues (priority inversion, busy waiting, starvation) with the exact four Coffman deadlock conditions.

---

### 7. [Select ALL That Apply] 07 Deadlocks / *Quiz 7*

Which statements about **safe** and **unsafe** states are true?

- **[✓] A.** Every deadlocked state is unsafe.
- **[✓] B.** A safe state cannot lead to deadlock.
- **[ ] C.** An unsafe state is always deadlocked.
- **[ ] D.** Avoidance deliberately allows the system to enter unsafe states.

**Answer:** `A,B`

**Explanation:**

- **A ✓:** Deadlocked states are a strict subset of unsafe states (`Deadlocked ⊂ Unsafe`).
- **B ✓:** In a safe state, a safe completion sequence exists, so deadlock is impossible (assuming avoidance keeps the system safe).
- **C ✗:** Unsafe ≠ deadlocked—unsafe only means deadlock is *possible*, not guaranteed.
- **D ✗:** Deadlock avoidance explicitly refuses requests that would move the system into an unsafe state.

**Note:** Keep the direction of implication clear: **Deadlocked ⇒ Unsafe**, but **Unsafe ⇏ Deadlocked**.

---

### 8. [Select ALL That Apply] 07 Deadlocks / *Quiz 7*

Which statements about the **four deadlock-handling strategies** are true?

- **[ ] A.** Detection prevents deadlocks from ever occurring.
- **[✓] B.** Prevention works by breaking one of the four necessary conditions.
- **[ ] C.** Recovery guarantees that no work is lost.
- **[✓] D.** Avoidance requires processes to declare their maximum resource needs in advance.

**Answer:** `B,D`

**Explanation:**

- **B ✓:** Prevention breaks at least one of the four Coffman conditions at design time.
- **D ✓:** Avoidance (RAG claim edges / Banker's) requires a priori knowledge of each process's maximum resource claims.
- **A ✗:** Detection allows deadlocks to occur and finds them after the fact.
- **C ✗:** Recovery (process termination or resource preemption with rollback) explicitly discards or rolls back work.

**Note:** Notice the key runtime distinction: **Prevention** = static design rule; **Avoidance** = dynamic per-request check needing a priori `Max`; **Detection** = periodic cycle/request check without `Max`.

---

### 9. [Select ALL That Apply] 07 Deadlocks / *Quiz 7*

Which of the four necessary conditions for deadlock is broken by imposing a **total ordering** on the order in which locks/resources are acquired?

- **[ ] A.** Bounded waiting
- **[✓] B.** Circular wait
- **[ ] C.** No preemption
- **[ ] D.** Mutual exclusion

**Answer:** `B`

**Explanation:** Assigning a numerical order `f(R<sub>i</sub>)` to every resource type and requiring processes to request resources in strictly increasing order makes a wait cycle mathematically impossible—breaking **Circular wait**.

**Note:** "Bounded waiting" (A) is a critical-section requirement, not a deadlock condition. In multi-select questions, a single correct option (B) is completely valid.

---

### 10. [Single Choice] 07 Deadlocks / *Quiz 7*

A Resource-Allocation Graph (RAG) contains a **cycle**. What can you conclude?

- **[ ] A.** The system is definitely not deadlocked.
- **[ ] B.** Cycles are impossible in a valid resource-allocation graph.
- **[ ] C.** The system is definitely deadlocked.
- **[✓] D.** If every resource type has a single instance, it is deadlocked.

**Answer:** `D`

**Explanation:** RAG cycle theorem:

- **No cycle** ⇒ definitely no deadlock.
- **Cycle + single instance per resource type** ⇒ definitely deadlock (necessary and sufficient).
- **Cycle + multiple instances** ⇒ deadlock is only *possible* (necessary, not sufficient).

**Note:** Never select C ("definitely deadlocked") without confirming single-instance resources—a multi-instance RAG can contain a cycle without being deadlocked if an unblocked thread can release an instance.

---

### 11. [Select ALL That Apply] 07 Deadlocks / *Quiz 7*

In Banker's Algorithm, the matrix entry `need[i][k]` is computed as:

- **[ ] A.** `available[k] − request[i][k]`
- **[ ] B.** `allocation[i][k] − max[i][k]`
- **[ ] C.** `max[i][k] + allocation[i][k]`
- **[✓] D.** `max[i][k] − allocation[i][k]`

**Answer:** `D`

**Explanation:** `need[i][k] = max[i][k] − allocation[i][k]` represents how many more instances of resource type `k` process `P<sub>i</sub>` may still request to complete its task.

**Note:** Option B swaps the sign (yielding a negative number since `allocation ≤ max`), and Option A computes the trial `available` vector during a resource request—not `need`.

---

### 12. [Single Choice] 07 Deadlocks / *Practice*

Two threads repeatedly call `pthread_mutex_trylock()` to acquire two locks. Whenever the second lock fails, each thread releases its first lock and immediately retries in lockstep, so neither ever enters its critical section despite both actively burning CPU cycles. What is this called, and what is the standard fix?

- **[ ] A.** Deadlock; impose a total ordering on locks.
- **[ ] B.** Starvation; apply aging to thread priorities.
- **[✓] C.** Livelock; delay each thread by a random backoff time before retrying.
- **[ ] D.** Priority inversion; apply priority inheritance.

**Answer:** `C`

**Explanation:** **Livelock** occurs when threads are not blocked (they keep executing and changing state), yet continuously attempt an action that fails in lockstep (e.g., `pthread_mutex_trylock()` retry loops) and make zero forward progress. The standard fix is **random backoff**—delaying each thread by a random time before retrying.

**Note:** Deadlock = threads are **blocked/sleeping** waiting on each other; Livelock = threads are **actively running** and retrying, yet making no progress.

---

### 13. [Single Choice] 07 Deadlocks / *Practice*

Which of the four deadlock-prevention strategies is considered the **most practical (easiest to implement)** in real operating systems and multithreaded programs?

- **[ ] A.** Eliminating Mutual Exclusion by making all resources shareable.
- **[ ] B.** Eliminating Hold-and-Wait by forcing every process to acquire all resources at startup.
- **[ ] C.** Eliminating No Preemption by forcibly revoking mutexes from waiting threads.
- **[✓] D.** Eliminating Circular Wait by imposing a total ordering on all resource types.

**Answer:** `D`

**Explanation:** Breaking **Circular Wait** via a total ordering `f(R<sub>i</sub>) < f(R<sub>j</sub>)` is the most practical prevention strategy. Mutual exclusion is unavoidable for intrinsically non-shareable resources; hold-and-wait prevention causes low utilization and starvation; preemption is hard for non-restorable state like locks or printers.

**Note:** Remember the practical verdict for all 4 prevention strategies—especially Hold-and-Wait's two drawbacks: **low resource utilization** and **starvation**.

---

### 14. [Select ALL That Apply] 07 Deadlocks / *Practice*

Select **ALL** correct statements about graph-based deadlock analysis:

- **[✓] A.** If a Resource-Allocation Graph contains no cycle, the system is guaranteed not to be deadlocked.
- **[ ] B.** If a Resource-Allocation Graph contains a cycle and all resource types have multiple instances, the system is definitely deadlocked.
- **[✓] C.** In the RAG Deadlock Avoidance algorithm, claim edges must be included when checking whether granting a request creates a cycle.
- **[✓] D.** A Wait-for Graph can be used for deadlock detection only when every resource type has a single instance.

**Answer:** `A,C,D`

**Explanation:**

- **A ✓:** Acyclic RAG ⇒ no deadlock.
- **B ✗:** With multi-instance resources, a cycle is necessary but not sufficient—another unblocked thread may release an instance and break the cycle.
- **C ✓:** Avoidance converts request → assignment only if no cycle forms *including dashed claim edges*.
- **D ✓:** Collapsing resource nodes into `P<sub>i</sub> → P<sub>j</sub>` loses instance counts, so Wait-for Graphs apply only to single-instance resource types.

**Note:** Pair the algorithms cleanly by instance count: **Single-instance** → RAG Claim-Edge (Avoidance) & Wait-for Graph (Detection); **Multi-instance** → Banker's (Avoidance) & Request-Matrix Detection.

---

### 15. [Select ALL That Apply] 07 Deadlocks / *Practice*

Which statements accurately distinguish the multi-instance **Deadlock Detection Algorithm** from **Banker's Avoidance Algorithm**?

- **[ ] A.** Deadlock Detection requires processes to declare their `Max` resource needs in advance, whereas Banker's does not.
- **[✓] B.** Deadlock Detection compares `Request[j] ≤ Work`, whereas Banker's compares `Need[j] ≤ Work`.
- **[✓] C.** In Deadlock Detection, a process with `Allocation[i] == 0` (holds no resources) has `finish[i]` initialized to `true`.
- **[✓] D.** If `finish[i] == false` at the end of Deadlock Detection, process P_i is deadlocked.

**Answer:** `B,C,D`

**Explanation:**

- **A ✗ (Reversed):** **Banker's** requires a priori `Max`; Detection uses only current `Allocation` and `Request`.
- **B ✓:** Detection optimistically checks current `Request[j] ≤ Work`; Banker's checks worst-case remaining `Need[j] ≤ Work`.
- **C ✓:** A process holding zero resources cannot block anyone, so Detection initializes `finish[i] = true` when `Allocation[i] == 0`.
- **D ✓:** Any process still having `finish[i] == false` at termination is in the deadlocked set.

**Note:** Do not overlook the `finish[i]` initialization difference: Banker's starts all `finish[i] = false`, whereas Deadlock Detection sets `finish[i] = true` for any process with `Allocation[i] == 0`.

---

### 16. [Reasoning] 07 Deadlocks / *Practice*

Examine the two Pthread functions below:

```c
// Thread A                              // Thread B
void *fn_a(void *arg) {                  void *fn_b(void *arg) {
    pthread_mutex_lock(&lock_X);             pthread_mutex_lock(&lock_Y);
    pthread_mutex_lock(&lock_Y);             pthread_mutex_lock(&lock_X);
    /* update X and Y */                     /* update X and Y */
    pthread_mutex_unlock(&lock_Y);           pthread_mutex_unlock(&lock_X);
    pthread_mutex_unlock(&lock_X);           pthread_mutex_unlock(&lock_Y);
    return NULL;                             return NULL;
}
```

(a) Give one concrete execution interleaving that causes a deadlock.
(b) Fix the code by breaking the **Circular Wait** condition.

**Answer:** (a) Thread A locks `lock_X` → context switch → Thread B locks `lock_Y` → A blocks waiting for `lock_Y` and B blocks waiting for `lock_X`.
(b) Impose total ordering `f(lock_X) < f(lock_Y)`: make Thread B lock `&lock_X` first, then `&lock_Y`.

**Explanation:** **(a) Deadlock interleaving:**

- Thread A calls `pthread_mutex_lock(&lock_X)` and succeeds.
- Scheduler switches to Thread B (or B runs in parallel on another core).
- Thread B calls `pthread_mutex_lock(&lock_Y)` and succeeds.
- Thread A calls `pthread_mutex_lock(&lock_Y)` → blocks (held by B).
- Thread B calls `pthread_mutex_lock(&lock_X)` → blocks (held by A). Deadlock.

**(b) Breaking Circular Wait:** Enforce global order `lock_X < lock_Y` so **both** Thread A and Thread B acquire `&lock_X` first, then `&lock_Y`.

**Note:** Deadlock here is **schedule-dependent**: if Thread A finishes before Thread B runs, no deadlock occurs, so naive testing alone may miss it.

---

### 17. [Calculation] 07 Deadlocks / *Practice*

A system has 4 processes and 3 resource types with total instances **A = 10, B = 6, C = 7** at time t_0:

| Process | Allocation (A B C) | Max (A B C) |
| --- | --- | --- |
| P0 | 1 0 2 | 4 2 3 |
| P1 | 2 1 1 | 5 3 2 |
| P2 | 3 2 1 | 6 3 4 |
| P3 | 1 1 2 | 2 3 3 |

- Compute `Available` and the `Need` matrix.
- Suppose `P0` requests `(2, 0, 1)`. Grant immediately? Show all 3 Banker's Request steps and a safe sequence.
- Instead (from original t_0), suppose `P2` requests `(2, 0, 1)`. Grant immediately? Explain.

**Answer:** **1.** `Available = (3, 2, 1)`; `Need`: P0=(3,2,1), P1=(3,2,1), P2=(3,1,3), P3=(1,2,1).
**2. P0 req (2,0,1): Yes, grant.** Trial `Avail'=(1,2,0)`, `Need'[P0]=(1,2,0)` → safe sequence **⟨P0, P3, P1, P2⟩** (or ⟨P0, P1, P2, P3⟩).
**3. P2 req (2,0,1): No, deny (wait).** Trial `Avail'=(1,2,0)` leaves `C = 0` while every process needs `C ≥ 1` → **unsafe**.

**Explanation:** **1. Initial `Available` & `Need`:**
Total allocated = `(1+2+3+1, 0+1+2+1, 2+1+1+2) = (7, 4, 6)` ⇒ `Available = (10,6,7) − (7,4,6) = <b>(3, 2, 1)</b>`.
`Need = Max − Alloc`: `P0=(3,2,1)`, `P1=(3,2,1)`, `P2=(3,1,3)`, `P3=(1,2,1)`.

**2. `P0` requests `(2, 0, 1)`:**

- Step 1: `(2,0,1) ≤ Need[P0]=(3,2,1)` ✓
- Step 2: `(2,0,1) ≤ Avail=(3,2,1)` ✓
- Step 3 (Trial): `Avail'=(1,2,0)`, `Alloc'[P0]=(3,0,3)`, `Need'[P0]=(1,2,0)`.
- Safety check (`Work=(1,2,0)`): `P0` `(1,2,0)≤(1,2,0)` → `Work=(4,2,3)` → `P3` `(1,2,1)≤(4,2,3)` → `Work=(5,3,5)` → `P1` `(3,2,1)≤(5,3,5)` → `Work=(7,4,6)` → `P2` `(3,1,3)≤(7,4,6)` → `Work=(10,6,7)`.

**Safe → Grant.**

**3. `P2` requests `(2, 0, 1)` (from original t_0):**

- Step 1: `(2,0,1) ≤ Need[P2]=(3,1,3)` ✓; Step 2: `(2,0,1) ≤ Avail=(3,2,1)` ✓.
- Step 3 (Trial): `Avail'=(1,2,0)`, `Alloc'[P2]=(5,2,2)`, `Need'[P2]=(1,1,2)`.
- Safety check: `Work=(1,2,0)` has `C = 0`, but `Need.C` is `P0:1, P1:1, P2:2, P3:1` → no process can run.

**Unsafe → Roll back and make P2 wait.**

**Note:** Update **all three** trial values (`Available'`, `Allocation'[i]`, and `Need'[i]`)—and if the trial state is unsafe, roll back the tentative allocation.

---

### 18. [Calculation] 07 Deadlocks / *Practice*

Consider a system with 4 processes and 3 resource types with `Available = (0, 1, 0)`:

| Process | Allocation (A B C) | Request (A B C) |
| --- | --- | --- |
| P0 | 0 0 0 | 0 0 0 |
| P1 | 2 0 1 | 0 1 0 |
| P2 | 1 1 0 | 1 0 2 |
| P3 | 0 0 2 | 2 1 1 |

- Run the **Deadlock Detection Algorithm**. Show the initial `finish` vector and each step of `work`. Is it deadlocked?
- Now suppose `P1`'s request changes to `(0, 1, 1)`. Is it deadlocked? If so, list the exact deadlocked set.

**Answer:** **1. Not deadlocked.** Init `finish = {true, false, false, false}`; sequence **⟨P1, P3, P2⟩** (`work`: `(0,1,0) → (2,1,1) → (2,1,3) → (3,2,3)`).
**2. Deadlocked.** Deadlocked processes: **`{P1, P2, P3}`** (P0 is not deadlocked).

**Explanation:** **Part 1:**

- `work = (0, 1, 0)`; `finish = {<b>true</b>, false, false, false}` because `Allocation[P0] = (0,0,0)`.
- **P1:** `Request(0,1,0) ≤ (0,1,0)` ✓ → `work = (0,1,0)+(2,0,1) = (2, 1, 1)`, `finish[1] = true`.
- **P3:** `Request(2,1,1) ≤ (2,1,1)` ✓ → `work = (2,1,1)+(0,0,2) = (2, 1, 3)`, `finish[3] = true`.
- **P2:** `Request(1,0,2) ≤ (2,1,3)` ✓ → `work = (2,1,3)+(1,1,0) = (3, 2, 3)`, `finish[2] = true`.

All `finish[i] == true` → **No deadlock**.

**Part 2 (`P1` requests `(0, 1, 1)`):**

- `work = (0, 1, 0)`, `finish = {true, false, false, false}`.
- Check all unfinished processes: `P1=(0,1,1)`, `P2=(1,0,2)`, `P3=(2,1,1)` — all require `C ≥ 1`, but `work.C = 0`. None can run.

**Deadlocked set:** all processes with `finish[i] == false` → **`{P1, P2, P3}`**.

**Note:** Watch out for **P0**: because `Allocation[P0] == (0,0,0)`, `finish[0]` starts as `true`, so P0 is never included in the deadlocked set in Part 2.

---

### 19. [Reasoning] 07 Deadlocks / *Practice*

Consider the single-instance Resource-Allocation Graph with **claim edges** below. Currently: `R1 → P0` (assigned), `P1 → R1` (request), `P0 ⇢ R2` (claim), `P1 ⇢ R2` (claim). Now `P1` requests `R2`. Using the **RAG Deadlock Avoidance algorithm**, should the OS grant `R2` to `P1`? Justify using the graph cycle.

*[Diagram omitted in Markdown export]*

**Answer:** **No, do not grant `R2` to `P1`.** Assigning `R2 → P1` forms the directed cycle `P0 ⇢ R2 → P1 → R1 → P0` (including claim edge `P0 ⇢ R2`), putting the system in an **unsafe** state.

**Explanation:** **RAG Avoidance Edge Lifecycle:**
Claim edge (`P<sub>i</sub> ⇢ R<sub>k</sub>`) → Request edge (`P<sub>i</sub> → R<sub>k</sub>`) → Assignment edge (`R<sub>k</sub> → P<sub>i</sub>`) → back to Claim edge on release.

**Safety Check:** If we grant `R2` to `P1` (reversing `P1 ⇢ R2` into assignment edge `R2 → P1`), we obtain the directed cycle:
`P0 ⇢ R2 → P1 → R1 → P0`.
Although not yet deadlocked (`P0` has not requested `R2` yet), if `P0` subsequently requests `R2`, deadlock occurs immediately. Therefore the state is **unsafe** and the request must be denied (`P1` waits).

**Note:** Do not ignore dashed claim edges during cycle detection. Including claim edges is precisely what separates **avoidance** (detecting unsafe states early) from **detection** (finding existing deadlocks).

---

### 20. [Reasoning] 07 Deadlocks / *Practice*

Convert the single-instance Resource-Allocation Graph below into its **Wait-for Graph** (list all directed edges) and state exactly which processes are deadlocked.

*[Diagram omitted in Markdown export]*

**Answer:** **Wait-for Graph edges:** `P1 → P2`, `P2 → P3`, `P3 → P1`, `P2 → P4`.
**Deadlocked processes:** **`{P1, P2, P3}`** (cycle `P1 → P2 → P3 → P1`; `P4` is not deadlocked).

**Explanation:** **Conversion rule:** Delete all resource nodes; draw edge `P<sub>i</sub> → P<sub>j</sub>` whenever `P<sub>i</sub> → R<sub>q</sub> → P<sub>j</sub>` exists in the RAG:

- `P1 → R1 → P2` ⇒ `P1 → P2`
- `P2 → R2 → P3` ⇒ `P2 → P3`
- `P3 → R3 → P1` ⇒ `P3 → P1`
- `P2 → R4 → P4` ⇒ `P2 → P4`

**Cycle check:** `P1 → P2 → P3 → P1` is a directed cycle in a single-instance system ⇒ **`{P1, P2, P3}`** are deadlocked. `P4` holds `R4` and has no outgoing edges, so `P4` will finish normally.

**Note:** Keep the Wait-for Graph edge direction consistent: **`P<sub>i</sub> → P<sub>j</sub>`** means "P_i waits for P_j" (`waiter → holder`), never the reverse.

---

### 21. [Reasoning] 07 Deadlocks / *Practice*

Explain two **different** deadlock-prevention solutions to the **Dining Philosophers** problem: one breaking **Hold-and-Wait** and one breaking **Circular Wait**. State how each works and name one drawback of each.

**Answer:** **1. Break Hold-and-Wait (Mutex + CondVar):** Acquire both forks atomically by transitioning `HUNGRY → EATING` only when neither neighbor is eating; otherwise sleep on `pthread_cond_wait`. *Drawback:* possible starvation + serialized global mutex.
**2. Break Circular Wait (Total Ordering):** Number forks 0..4 and always pick up the lower-numbered fork first (Philosopher 4 picks up fork 0 before fork 4). *Drawback:* asymmetric discipline required; still no starvation guarantee.

**Explanation:** **1. Breaking Hold-and-Wait (Mutex + Condition Variables):** A philosopher never holds one fork while waiting for the other. Under a single `mutex`, track `state[i] ∈ {THINKING, HUNGRY, EATING}`:

```c
void test(int i) {
    if (state[LEFT(i)] != EATING && state[i] == HUNGRY && state[RIGHT(i)] != EATING) {
        state[i] = EATING;
        pthread_cond_signal(&self[i]);
    }
}
void pickup(int i) {
    pthread_mutex_lock(&mutex);
    state[i] = HUNGRY; test(i);
    while (state[i] != EATING) pthread_cond_wait(&self[i], &mutex);
    pthread_mutex_unlock(&mutex);
}
```

*Drawback:* A hungry philosopher can still starve if its two neighbors alternate eating continuously.

**2. Breaking Circular Wait:** Number forks 0..4 and require every philosopher to pick up `min(left, right)` first, then `max(left, right)`. So Philosopher 4 grabs fork 0 before fork 4, preventing a wait cycle by contradiction. *Drawback:* Requires global lock-ordering discipline and still does not prevent starvation.

**Note:** Deadlock-free ≠ starvation-free. Both prevention solutions eliminate deadlock, yet neither guarantees starvation freedom without an additional fairness mechanism.

---

### 22. [Reasoning] 07 Deadlocks / *Practice*

Analyze the multi-instance Resource-Allocation Graph below. List all directed cycles and determine whether the system is **deadlocked**. Explain clearly.

*[Diagram omitted in Markdown export]*

**Answer:** **Yes, deadlocked.** Two cycles exist: `T1 → R1 → T2 → R3 → T3 → R2 → T1` and `T2 → R3 → T3 → R2 → T2`. Every thread holding instances of `R1, R2, R3` (`T1, T2, T3`) is blocked waiting for another resource in the cycle.

**Explanation:** **Graph Analysis:**

- **Cycle 1:** `T1 → R1 → T2 → R3 → T3 → R2 → T1`
- **Cycle 2:** `T2 → R3 → T3 → R2 → T2`
- **Why multi-instance `R2` does not save the system:** Although `R2` has 2 instances, one is held by blocked `T1` (waiting on `R1`) and the other is held by blocked `T2` (waiting on `R3`). Neither can finish without preemption.
- **Note on `R4`:** Its 3 free instances are irrelevant because none of `T1, T2, T3` is waiting for `R4`.

**Conclusion:** Unbreakable cycles → **Deadlock** involving `{T1, T2, T3}`.

**Note:** Compare this with a multi-instance cycle containing an unblocked holder: having 2 instances of `R2` prevents deadlock only if at least one instance is held by an **unblocked** thread—here both holders (`T1` and `T2`) are blocked.

---

### 23. [Reasoning] 07 Deadlocks / *Core Concept*

How does breaking the **No Preemption** condition resolve the deadlocked multi-instance RAG (`T1→R1→T2→R3→T3→R2→T1` and `R2→T2`)? What execution sequence results, and when is this prevention strategy practical?

**Answer:** `T1` and `T2` (both blocked waiting for `R1`/`R3`) release their held instances of `R2` (edges flip to requests `T1→R2`, `T2→R2`) → `R2` is assigned to `T3` → execution order **`T3 → T2 → T1`**. Practical mainly for **simple resource allocations**.

**Explanation:** **Step-by-step Preemption Resolution:**

- **Rule:** If a process holding resources requests another resource that cannot be immediately allocated, all resources it currently holds are preempted (implicitly released) and added to the list of resources it waits for.
- `T1` (waiting on `R1`) and `T2` (waiting on `R3`) release `R2`; assignment edges `R2 → T1` and `R2 → T2` become request edges `T1 → R2` and `T2 → R2`.
- Now `R2` is allocated to `T3` → `T3` finishes and releases `R3` and `R2`.
- `T2` acquires `R3` and `R2` → finishes and releases `R1` and `R2`.
- `T1` acquires `R1` and `R2` → finishes. Sequence: **`T3 → T2 → T1`**.

**Practicality:** Breaking No Preemption is practical mainly for **simple resource allocations**, where revoking and later re-allocating a resource is straightforward.

**Note:** The key limitation of breaking No Preemption is its narrow scope: it is practical mainly for **simple resource allocations**.

---

### 24. [Calculation] 07 Deadlocks / *Practice*

Run the Multi-Instance **Deadlock Detection Algorithm** on the state below (`A=7, B=2, C=6`, `Available = (0, 0, 0)`):

| Process | Allocation (A B C) | Request (A B C) |
| --- | --- | --- |
| P1 | 0 1 0 | 0 0 0 |
| P2 | 2 0 0 | 2 0 2 |
| P3 | 3 0 3 | 0 0 0 |
| P4 | 2 1 1 | 1 0 0 |
| P5 | 0 0 2 | 0 0 2 |

(a) Is the system deadlocked?
(b) What happens if **P3** makes one additional request so `Request[P3] = (0, 0, 1)`?

**Answer:** (a) **No deadlock:** completion sequence **⟨P1, P3, P4, P2, P5⟩** (or ⟨P1, P3, P2, P4, P5⟩).
(b) **Deadlocked.** Only `P1` finishes (`work = (0,1,0)`); deadlocked set = **`{P2, P3, P4, P5}`**.

**Explanation:** **(a) Original state (`work = (0,0,0)`, all `finish = false`):**

- **P1:** `Req(0,0,0) ≤ (0,0,0)` → `work = (0, 1, 0)`
- **P3:** `Req(0,0,0) ≤ (0,1,0)` → `work = (3, 1, 3)`
- **P2:** `Req(2,0,2) ≤ (3,1,3)` → `work = (5, 1, 3)`
- **P4:** `Req(1,0,0) ≤ (5,1,3)` → `work = (7, 2, 4)`
- **P5:** `Req(0,0,2) ≤ (7,2,4)` → `work = (7, 2, 6)`

All `finish[i] = true` → **No deadlock**.

**(b) With `Request[P3] = (0, 0, 1)`:**

- Only **P1** satisfies `Req(0,0,0) ≤ (0,0,0)` → `work = (0, 1, 0)`, `finish = {T, F, F, F, F}`.
- Remaining requests: `P2(2,0,2)`, `P3(0,0,1)`, `P4(1,0,0)`, `P5(0,0,2)` — none satisfy `Request ≤ (0, 1, 0)`.

**Deadlocked processes:** **`{P2, P3, P4, P5}`**.

**Note:** Even when `Available = (0, 0, 0)`, the system is not necessarily deadlocked—any process with `Request == (0, 0, 0)` can still finish and donate its `Allocation` to `Work`.

---

### 25. [Reasoning] 07 Deadlocks / *Core Concept*

Once a deadlock is detected, what are the **two Deadlock Recovery methods**? For each method, list its options/selection criteria and the **three key issues** specific to resource preemption.

**Answer:** **1. Process Termination:** Abort *all* deadlocked processes, or abort *one at a time* until the cycle is broken (pick victim by lowest priority, most unavailable resources held, longest remaining time, etc.).
**2. Resource Preemption:** Revoke resources from a victim. **3 key issues:** (1) **Selecting a victim**, (2) **Rollback cost** (restore safe state/restart), (3) **Starvation** (prevent preempting the same victim repeatedly).

**Explanation:** **Method 1 — Process Termination:**

- **Option 1:** Abort **all** deadlocked processes (fast, breaks deadlock immediately, but high wasted computation).
- **Option 2:** Abort **one process at a time** and re-run detection until the deadlock cycle disappears (lower wasted work, higher detection overhead).
- **Victim criteria:** Lowest priority; holds the most unavailable resources; longest remaining time to finish; least progress computed so far.

**Method 2 — Resource Preemption:**

- **Selecting a victim:** Minimize cost (resources held, execution time consumed).
- **Rollback:** A preempted process cannot continue normally; it must be rolled back to a safe checkpoint or totally restarted.
- **Starvation:** If cost factors never change, the same process may be picked as victim repeatedly—include *number of rollbacks* in the cost factor to ensure bounded preemption.

**Note:** Recovery never guarantees that no work is lost: both process termination and rollback discard computation.

---

### 26. [Formula & Concept] 07 Deadlocks / *Core Concept*

List all **four necessary conditions for deadlock**, how **Deadlock Prevention** breaks each condition, its practicality/trade-offs, and the proof by contradiction for total resource ordering.

**Answer:** 1. **Mutual Exclusion** → sharable resources (generally not practical).
2. **Hold & Wait** → request all at once or hold none (low utilization, starvation).
3. **No Preemption** → release held resources when waiting (practical mainly for simple resource allocations).
4. **Circular Wait** → total order `f(R<sub>i</sub>)` (most practical; cycle implies `N < 1` contradiction).

**Explanation:**

| Condition | How Prevention Breaks It | Practicality / Drawbacks |
| --- | --- | --- |
| Mutual Exclusion | Make resources sharable | Generally not practical — many resources are inherently non-sharable |
| Hold and Wait | Acquire all resources upfront, or hold none when requesting | Low resource utilization & starvation |
| No Preemption | Preempt/release held resources if a new request blocks | Practical mainly for simple resource allocations |
| Circular Wait | Impose total ordering `f(R_i)`; request in strictly increasing order | Most practical / easiest to implement |

**Proof by Contradiction:** Suppose a cycle `P<sub>1</sub>→R<sub>1</sub>→P<sub>2</sub>→R<sub>2</sub>→…→P<sub>N</sub>→R<sub>N</sub>→P<sub>1</sub>` exists with `f(R<sub>k</sub>) = k`. Since P_1 holds R_N and requests R_1, strict ordering requires `f(R<sub>N</sub>) < f(R<sub>1</sub>)`, i.e., `N < 1` — a contradiction.

**Note:** Among the four deadlock-prevention strategies, the most practical in real systems is **breaking Circular Wait via total resource ordering**.

---

### 27. [Formula & Concept] 07 Deadlocks / *Core Concept*

Explain the exact set relationship between **Safe**, **Unsafe**, and **Deadlocked** states, and write the exact mathematical condition for a sequence ⟨P_1, P_2, …, P_N⟩ to be **safe**.

**Answer:** **Set logic:** `Deadlocked ⊂ Unsafe`, disjoint from `Safe` (Safe ⇒ no deadlock; Unsafe ⇒ deadlock possible, not certain).
**Safe-sequence condition:** For each i, `Need(P<sub>i</sub>) ≤ Available + Σ<sub>j=1..i−1</sub> Allocation(P<sub>j</sub>)`.

**Explanation:**

*[Diagram omitted in Markdown export]*

**Mathematical Safe-Sequence Condition:**
A sequence ⟨P_1, P_2, …, P_N⟩ is **safe** iff for every i = 1, …, N:

`Need(P<sub>i</sub>) ≤ Available + Σ<sub>j=1</sub><sup>i−1</sup> Allocation(P<sub>j</sub>)`

Intuition: Each process P_i can satisfy its maximum remaining needs using currently free resources *plus* all resources freed when preceding processes P_1…P_i−1 finish.

**Note:** Always place `Σ Allocation(P<sub>j</sub>)` on the **right** side added to `Available`—never on the left side added to `Need`.

---

### 28. [Formula & Concept] 07 Deadlocks / *Core Concept*

State the exact steps of **Banker's Safety Algorithm** and **Banker's Resource-Request Algorithm**, including all required data structures and what happens when each check fails.

**Answer:** **Data:** `Available[M]`, `Max[N][M]`, `Allocation[N][M]`, `Need = Max − Allocation`.
**Safety:** Init `Work = Available`, all `Finish[i] = false` → repeatedly pick `Finish[j] == false` with `Need[j] ≤ Work`, set `Work += Allocation[j]` and `Finish[j] = true` → safe iff all `Finish == true`.
**Request (for P_i):** (1) `Req ≤ Need[i]` else **error**; (2) `Req ≤ Available` else **wait**; (3) trial update (`Avail−=Req`, `Alloc[i]+=Req`, `Need[i]−=Req`) + run Safety → commit if safe, else **roll back** and wait.

**Explanation:** **Data Structures** (`N` processes, `M` multi-instance resource types, a priori `Max` required):

- `Available[M]`, `Max[N][M]`, `Allocation[N][M]`, and `Need[i][k] = Max[i][k] − Allocation[i][k]`.

**Banker's Safety Algorithm** (checks if the current state is safe):

- Initialize `Work = Available` and `Finish[i] = false` for all `i`.
- Find an index `j` such that `Finish[j] == false` and `Need[j][k] ≤ Work[k]` for all `k`. If none exists, go to Step 4.
- Update `Work = Work + Allocation[j]`, set `Finish[j] = true`, and repeat Step 2.
- The state is **safe** if and only if `Finish[i] == true` for all `i`.

**Banker's Resource-Request Algorithm** (when `P<sub>i</sub>` requests vector `Request[i]`):

- If `Request[i] ≤ Need[i]`, go to Step 2; otherwise raise an **error** (exceeded declared maximum claim).
- If `Request[i] ≤ Available`, go to Step 3; otherwise `P<sub>i</sub>` must **wait** (insufficient free resources).
- **Trial allocation:** `Available' = Available − Request[i]`, `Allocation'[i] = Allocation[i] + Request[i]`, `Need'[i] = Need[i] − Request[i]`. Run the Safety Algorithm on the trial state: if safe, **commit**; if unsafe, **roll back** the trial state and make `P<sub>i</sub>` wait.

**Note:** Distinguish Step 1 from Step 2 of Resource-Request: `Request > Need` is a protocol **error**, whereas `Request > Available` simply makes the process **wait**. Also remember to update all three trial vectors (`Available'`, `Allocation'`, `Need'`).

---

### 29. [Formula & Concept] 07 Deadlocks / *Core Concept*

State the steps of the **Multi-Instance Deadlock Detection Algorithm**, explain the **`Allocation[i] == 0` initialization rule**, and contrast its inputs and output with Banker's Algorithm.

**Answer:** **Inputs:** `Available`, `Allocation`, and current `Request` (no `Max` needed).
**Init:** `Work = Available`; `Finish[i] = true` if `Allocation[i] == 0`, else `false`.
**Loop:** Pick `Finish[j] == false` with `Request[j] ≤ Work` → `Work += Allocation[j]`, `Finish[j] = true`.
**Output:** Every process still having `Finish[i] == false` is **deadlocked**.

**Explanation:** **Multi-Instance Deadlock Detection Algorithm:**

- **Initialize:** Set `Work = Available`. For each process `i`, set `Finish[i] = true` if `Allocation[i] == 0` (zero vector), and `Finish[i] = false` otherwise.
- **Find runnable process:** Find `j` such that `Finish[j] == false` and `Request[j] ≤ Work`. If no such `j` exists, go to Step 4.
- **Optimistic completion:** Assume `P<sub>j</sub>` will finish without making further requests, releasing its resources: set `Work = Work + Allocation[j]` and `Finish[j] = true`; return to Step 2.
- **Identify deadlock:** If `Finish[i] == false` for any `i`, the system is deadlocked, and the exact deadlocked set is `{P<sub>i</sub> | Finish[i] == false}`.

**Why `Allocation[i] == 0 ⇒ Finish[i] = true`:** A process holding no resources cannot block any other process from acquiring resources, so it is never part of a deadlock cycle.

**Key Contrasts with Banker's Algorithm:**

- Requires no a priori `Max` matrix—checks current `Request[j] ≤ Work` instead of worst-case remaining `Need[j] ≤ Work`.
- Initializes `Finish[i] = true` for zero-allocation processes (Banker's initializes all `Finish[i] = false`).
- Single-instance counterpart is the **Wait-for Graph** (whereas Banker's single-instance counterpart is the Claim-Edge RAG).

**Note:** Do not include a process with `Allocation[i] == (0, 0, …)` in the deadlocked set—its `Finish[i]` starts as `true`.

---

### 30. [Formula & Concept] 07 Deadlocks / *Core Concept*

Give the complete **RAG & Graph Decision Matrix**: how do you interpret cycles in (1) standard RAG with single instances, (2) standard RAG with multiple instances, (3) Avoidance RAG with claim edges, and (4) Wait-for Graph?

**Answer:** 1. **Single-instance RAG:** Cycle ⇔ Deadlock.
2. **Multi-instance RAG:** No cycle ⇒ No deadlock; Cycle ⇒ Possible deadlock (deadlock only if unbreakable).
3. **Avoidance RAG (single-inst + dashed claim edges):** Cycle (including claim edges) ⇒ Unsafe (deny request).
4. **Wait-for Graph (single-inst only):** Cycle ⇔ Deadlock.

**Explanation:**

| Graph Type | Instances | Edges | No Cycle | Cycle Present |
| --- | --- | --- | --- | --- |
| RAG (Detection) | Single per type | `T→R` req, `R→T` alloc | No deadlock | Definitely Deadlock |
| RAG (Detection) | Multiple | `T→R` req, `R→T` alloc | No deadlock | Possible Deadlock (check unblocked holders) |
| RAG (Avoidance) | Single per type | Req, alloc, + `P⇢R` claim | Safe (grant) | Unsafe (deny / wait) |
| Wait-for Graph | Single per type | `P_i→P_j` (P_i waits for P_j) | No deadlock | Definitely Deadlock |

**Note:** Never apply the Wait-for Graph or the Claim-Edge RAG Avoidance algorithm when resource types have **multiple instances**—use Multi-Instance Detection or Banker's Algorithm instead.

---

### 31. [Single Choice] 07 Deadlocks / *Practice Quiz, Q6*

In the **Dining Philosophers** problem, if each philosopher executes *"pick up left fork, then right fork"*, which of the following fixes prevents deadlock?

- **[✓] A.** Allow a philosopher to pick up forks only if both are available.
- **[ ] B.** Remove all the forks.
- **[ ] C.** Give every philosopher a third fork.
- **[ ] D.** There is no deadlock with this protocol.

**Answer:** `A`

**Explanation:** When all philosophers simultaneously pick up their left fork and wait for their right fork, all four deadlock conditions hold and the system deadlocks. **Allowing a philosopher to pick up forks only if both are available** (checked atomically inside a critical section) breaks the **Hold and Wait** condition and prevents deadlock. (Another valid fix is asymmetric fork ordering to break *Circular Wait*.)

---

## 08 I/O Subsystem & Mass Storage (41 questions)

### 1. [Select ALL That Apply] 08 I/O Subsystem & Mass Storage / *2023-01, Q20*

Which of the following statement(s) is/are correct about host-device interaction?

- **[ ] A.** Using interrupts is not efficient in host-device interaction
- **[✓] B.** Polling has a busy-waiting problem
- **[ ] C.** We cannot transfer big data using polling
- **[✓] D.** DMA bypasses the CPU to transfer data

**Answer:** `B,D`

**Explanation:** **B is correct:** In polling (programmed I/O), the host repeatedly spins on the Status Register's Busy/Ready bit until it clears, wasting CPU cycles.

**D is correct:** Direct Memory Access (DMA) transfers bulk data directly between the I/O device and main memory via the DMA controller, bypassing the CPU data path and sending only one interrupt on completion.

**A is false:** Interrupts are efficient for moderate-rate devices because the CPU executes other work instead of busy-waiting. **C is false:** Polling *can* transfer large data — it is simply CPU-inefficient on slow devices.

**Note:** Do not confuse **inefficient** with **impossible**: polling *can* transfer big data, it simply wastes CPU cycles doing so.

---

### 2. [Single Choice] 08 I/O Subsystem & Mass Storage / *Mock Exam, 2025-01, 2025-04, 2026-01, 2026-04*

Which one is **NOT** a main kernel service for I/O management?

- **[ ] A.** Scheduling
- **[ ] B.** Buffering
- **[ ] C.** Error Handling
- **[✓] D.** Context switching

**Answer:** `D`

**Explanation:** The four main services provided by the kernel I/O subsystem are:

- **Scheduling** (ordering requests in per-device queues)
- **Buffering** (bridging speed and transfer-size mismatches and enforcing copy semantics)
- **Caching** (holding copies in a faster storage tier, such as the page cache)
- **Error handling & I/O protection**

**Context switching** belongs to CPU/process scheduling, not the I/O subsystem.

**Note:** This question has appeared on five consecutive exams (Mock Exam, 2025-01, 2025-04, 2026-01, 2026-04). Keep the four kernel I/O services distinct from CPU scheduling: **Scheduling, Buffering, Caching, and Error Handling (& Protection)**.

---

### 3. [Single Choice] 08 I/O Subsystem & Mass Storage / *2024-01, Q18*

There are 200 tracks on a disk platter (`0–199`) and pending requests arrive in the order: `36, 69, 167, 76, 42, 51, 126, 12, 199`.

Assume the disk arm is at track `100` and moving toward track `200`. If the service sequence is `126, 167, 199, 12, 36, 42, 51, 69, 76`, which disk scheduling policy is used?

- **[ ] A.** SCAN
- **[ ] B.** Shortest Seek Time First (SSTF)
- **[✓] C.** C-SCAN
- **[ ] D.** First-Come, First-Served (FCFS)

**Answer:** `C`

**Explanation:** Starting at `100` moving upward, the head serves `126 → 167 → 199`, then immediately jumps back to the lowest end and continues sweeping upward: `12 → 36 → 42 → 51 → 69 → 76`.

Servicing in **only one direction** and jumping back to the start without servicing on the return trip is the defining behavior of **C-SCAN** (Circular SCAN).

**Note:** Distinguish **SCAN** vs. **C-SCAN** by the order after hitting `199`: **SCAN** reverses and serves downward (`76, 69, 51, 42, 36, 12`); **C-SCAN** jumps to `0` and serves upward again (`12, 36, 42, 51, 69, 76`).

---

### 4. [Select ALL That Apply] 08 I/O Subsystem & Mass Storage / *Mock Exam, Sec 1 Q7*

What are the priority considerations when scheduling for **NVM (SSD)** devices, which differ from scheduling an HDD?

- **[ ] A.** Reduce the total seek time
- **[ ] B.** Reduce the total rotation time
- **[✓] C.** Improve lifespan via wear leveling
- **[✓] D.** Improve write performance

**Answer:** `C,D`

**Explanation:** NVM/NAND flash devices have **no mechanical moving parts**, so seek time (A) and rotational latency (B) do not exist.

Because reads are fast and uniform while erases wear out flash blocks and trigger slow garbage collection, NVM scheduling and controller optimization prioritize **write performance (D)** and **lifespan via wear leveling (C)**.

**Note:** For NVM reads, FCFS is often sufficient because read latency is uniform. Major NVM scheduling optimizations focus on **writes** and **wear leveling**, and most occur inside the **device controller**.

---

### 5. [Single Choice] 08 I/O Subsystem & Mass Storage / *2025-01, Sec 1 Q7*

Comparing Hard Disk Drives (HDD) with Non-volatile Memory (NVM) devices, which of the following is **NOT** true?

- **[ ] A.** HDD scheduling prioritizes reducing seek time
- **[ ] B.** NVM is more expensive in terms of byte/$
- **[✓] C.** HDD often has smaller capacity than NVM
- **[ ] D.** NVM is faster than HDD

**Answer:** `C`

**Explanation:** Compared to HDDs, NVM devices are **faster** (D), **more expensive per byte** (B), **more reliable** (no moving parts), have a **shorter lifespan** (limited erase cycles), and offer **smaller capacity**.

Therefore, **C is false**: HDDs typically offer *larger* capacity (at lower cost per byte) than NVM/SSDs.

**Note:** Pay close attention to the **NOT** negation and comparison direction. Past assessments test both capacity (HDDs typically have larger capacity than NVM) and reliability (NVM is more reliable than HDDs due to having no moving parts).

---

### 6. [Select ALL That Apply] 08 I/O Subsystem & Mass Storage / *2025-01, Sec 2 Q1*

RAID improves disk reliability via redundancy. I/O performance can be improved if multiple disks can be accessed in parallel. Select all options below that can achieve **I/O parallelism**.

- **[✓] A.** Data striping
- **[ ] B.** Data mirroring
- **[✓] C.** RAID Level 4
- **[✓] D.** RAID Level 0

**Answer:** `A,C,D`

**Explanation:**

- **A (Data striping):** Improves disk performance via **I/O parallelism** by splitting bits or blocks across multiple disks.
- **C (RAID Level 4):** Uses **block-level striping** (with a dedicated parity disk).
- **D (RAID Level 0):** Uses **block-level striping** (without redundancy).
- **B (Data mirroring) is excluded:** Mirroring is classified strictly under **redundancy and reliability**, not I/O parallelism.

**Note:** Do not select `Data mirroring` for I/O parallelism questions. Although some real RAID 1 controllers serve concurrent reads, in this course **striping** achieves I/O parallelism whereas **mirroring** provides redundancy and reliability.

---

### 7. [Calculation] 08 I/O Subsystem & Mass Storage / *2025-01, 2025-04, 2026-01, 2026-04*

A hard disk drive has **3000 cylinders (`0–2999`)**. The disk arm is currently serving a request at cylinder **`1000`**, and immediately before that it served cylinder **`800`**.

Given the pending request queue: `{1900, 300, 400, 200, 2200, 2800, 2900, 1400}`

Illustrate the head movement order and calculate the **total head movement** (in cylinders) for:
**(a) SCAN**
**(b) Shortest Seek Time First (SSTF)**

**Answer:** **(a) SCAN:** **`4798` cylinders** (hits endpoint `2999`)
**(b) SSTF:** **`4600` cylinders** (reverses at `2900`)

**Explanation:** **Direction:** Previous head = `800`, current head = `1000` → moving **upward toward `2999`**.

**(a) SCAN (Elevator):**
Order: `1000 → 1400 → 1900 → 2200 → 2800 → 2900 → 2999 → 400 → 300 → 200`
Total movement = `(2999 − 1000) + (2999 − 200) = 1999 + 2799 = <b>4798 cylinders</b>`.

**(b) SSTF:**
At `1000`, closest is `1400` (400 < |1000−400|=600), then `1900` (500), `2200` (300), `2800` (600), `2900` (100), then turns directly back to `400` (2500), `300` (100), `200` (100).
Order: `1000 → 1400 → 1900 → 2200 → 2800 → 2900 → 400 → 300 → 200`
Total movement = `(2900 − 1000) + (2900 − 200) = 1900 + 2700 = <b>4600 cylinders</b>`.

*2026-01 & 2026-04 Sec 3 Q10 variant:* Same `0–2999` disk, head at `1000` (previous `800` or `990`, still moving up) with queue `{300, 400, 200, 2200, 2800, 1400}`. Removing intermediate requests `1900` and `2900` does **not** change SCAN's total: it still sweeps to endpoint `2999` and reverses to `200`, yielding the exact same **`4798` cylinders** (whereas LOOK would reverse at `2800` for `4400` cylinders).

**Note:** Two common pitfalls: (1) forgetting that **SCAN must travel all the way to cylinder `2999`** before reversing (reversing at the highest request is **LOOK**), and (2) using `3000` instead of `2999` — 3000 cylinders are indexed `0–2999`.

---

### 8. [Single Choice] 08 I/O Subsystem & Mass Storage / *2026-01, Sec 1 Q8, Quiz 8*

Which description is **NOT** true about NVM garbage collection?

- **[ ] A.** It tries to improve the life span of NVM
- **[ ] B.** It may result in more page reads
- **[✓] C.** It aims to minimize write amplification
- **[ ] D.** It is more energy consuming than read

**Answer:** `C`

**Explanation:** **C is false:** Garbage collection (GC) does *not* minimize write amplification; rather, GC **causes and increases write amplification** because reclaiming a partially valid block forces the controller to read valid pages, copy them to staging space, erase the block, and copy them back before performing the new write.

**A, B, and D are true:** GC enables block reclamation and wear leveling to improve lifespan (A), triggers extra internal page reads and writes (B), and consumes significantly more time and energy than reads (D).

**Note:** Keep the causal direction clear: **garbage collection causes and increases write amplification**; it does not minimize it.

---

### 9. [Single Choice] 08 I/O Subsystem & Mass Storage / *2026-01, 2026-04, Sec 1 Q9*

Which description is **true** about RAID?

- **[ ] A.** It uses more disks to increase mean time to failure
- **[ ] B.** Data striping is the fastest option for reconstruction
- **[✓] C.** It leverages disk redundancy to improve reliability
- **[ ] D.** Data mirroring improves I/O parallelism

**Answer:** `C`

**Explanation:** **C is true:** RAID (Redundant Array of Independent Disks) stores redundant data (mirroring or parity) across multiple drives to tolerate disk failures and improve reliability and effective MTTF.

**A is false:** Adding more disks *without* redundancy reduces MTTF (`MTTF / N`); it is *redundancy*, not merely adding disks, that increases MTTF.

**B is false:** **RAID 1 (mirroring)** is the fastest option for reconstruction via simple copy; pure striping (RAID 0) has no redundancy to reconstruct.

**D is false (and the 2026-04 variant distractor):** In this course, **striping** achieves I/O parallelism, whereas **mirroring** provides redundancy and reliability. On 2026-04, option D instead read *"Using more disks reduces the mean time to failure"* — that applies only to a *non-redundant* array (such as RAID 0), not redundant RAID overall.

**Note:** Watch both exam distractors for this question: (1) *"data mirroring improves I/O parallelism"* is false here (striping provides parallelism; mirroring provides redundancy), and (2) *"using more disks reduces MTTF"* applies only to non-redundant arrays (`MTTF / N`), not redundant RAID overall.

---

### 10. [Select ALL That Apply] 08 I/O Subsystem & Mass Storage / *2026-01, Sec 2 Q8*

Select all options below that can improve **I/O parallelism**.

- **[✓] A.** Block-level striping
- **[ ] B.** Data mirroring
- **[✓] C.** Bit-level striping
- **[ ] D.** ECC encoding

**Answer:** `A,C`

**Explanation:** Data striping improves disk performance via **I/O parallelism** in two forms: **bit-level striping (C)** and **block-level striping (A)**.

**B (Data mirroring) is excluded:** Mirroring is classified strictly under redundancy and reliability rather than I/O parallelism.

**D (ECC encoding) is excluded:** ECC detects and corrects bit errors (reliability), not parallelism.

**Note:** Do not select `Data mirroring` here: in this course, **striping (bit-level or block-level) achieves I/O parallelism**, whereas **mirroring provides redundancy and reliability**.

---

### 11. [Select ALL That Apply] 08 I/O Subsystem & Mass Storage / *2026-04, Sec 2 Q8*

Select all option(s) below that can improve **I/O bandwidth**.

- **[✓] A.** Block-level striping
- **[ ] B.** ECC encoding
- **[✓] C.** Bit-level striping
- **[ ] D.** Buffering

**Answer:** `A,C`

**Explanation:** **A & C are correct:** Both **block-level striping** and **bit-level striping** spread data across multiple disks accessed in parallel, directly increasing aggregate I/O bandwidth.

**B (ECC encoding) is false:** ECC is for error detection and correction.

**D (Buffering) is excluded:** Buffering stores data in RAM during transfers to handle (1) device speed mismatch, (2) transfer size mismatch, and (3) copy semantics; it does **not** increase raw device I/O bandwidth.

**Note:** Do not select `Buffering` as a bandwidth multiplier. Keep **Buffering** (handles speed/size mismatches and copy semantics), **Caching** (speeds access via a faster storage tier), and **Striping** (increases parallel I/O bandwidth) clearly separated.

---

### 12. [Reasoning] 08 I/O Subsystem & Mass Storage / *2026-04, Sec 4 Q5*

SSDs based on **NAND flash memory** have fundamentally different physical characteristics compared to traditional hard disk drives (HDD). Explain what the **FTL (Flash Translation Layer)** is and describe its **main functions**.

**Answer:** **FTL** is a controller/firmware layer (device-side or host-side) that hides NAND flash physical limits and exposes the SSD as a standard block device. Main functions: **(1) Logical-to-physical (L2P) mapping**, **(2) Garbage Collection** (using staging space), **(3) Wear Leveling**, and **(4) Bad-block management**.

**Explanation:** **Why FTL Is Needed (NAND Flash Physical Constraints):**

- **Asymmetric granularity:** Reads and writes occur at **page** granularity (e.g., `4–16 KB`), whereas erases occur at much coarser **block** granularity (e.g., `512` pages/block).
- **No in-place overwrite:** A page cannot be overwritten directly — its containing block must be erased first.
- **Limited endurance:** Each erase wears out the block until it can no longer retain data.

**What FTL Tracks — 4 Page States:**

- **Empty (erased):** Ready to be written immediately.
- **Valid:** Contains the current version of data.
- **Invalid:** Out-of-date data (old page marked invalid when updated data is written to a new empty page).
- **Bad:** Worn-out or defective block excluded from use.

**Main Functions of FTL:**

- **Logical-to-Physical (L2P) Address Mapping:** Maps logical block addresses seen by the OS to physical flash pages/blocks; updates redirect writes to empty pages and mark old pages invalid.
- **Garbage Collection (GC):** When free pages run out, merges partially valid/invalid blocks by copying valid pages to a reserved **staging space**, erasing the freed block, and copying valid pages back. *Note:* GC causes **Write Amplification** (1 logical write triggers multiple internal reads/writes plus an erase).
- **Wear Leveling:** Spreads writes and erases evenly across physical blocks so no single block wears out prematurely, extending SSD lifespan.
- **Bad-Block Management:** Detects worn-out or failing blocks (with per-page ECC) and marks them `bad` so they are retired from allocation.

**Note:** A complete FTL answer should cover: (a) page read/write versus block erase granularity, (b) the four page states (`empty, valid, invalid, bad`), (c) the role of the **staging space** during garbage collection, and (d) that the FTL can be implemented either **host-side or device-side**.

---

### 13. [Single Choice] 08 I/O Subsystem & Mass Storage / *Quiz 8, Q1*

How does a **character device** differ from a **block device**?

- **[ ] A.** They are identical; the names are interchangeable
- **[✓] B.** A character device transfers one byte at a time; a block device transfers fixed-size blocks
- **[ ] C.** A character device is always faster than a block device
- **[ ] D.** A block device transfers one byte at a time; a character device transfers blocks

**Answer:** `B`

**Explanation:** A **character device** transfers data one byte at a time (e.g., keyboard, mouse, serial port), whereas a **block device** transfers data in fixed-size blocks (e.g., HDD in sectors, NVM in pages). The third category is **network devices** (sockets).

**Note:** Keep the three standard I/O device categories clear: **Character** (byte-at-a-time), **Block** (fixed-size blocks: HDD sectors or NVM pages), and **Network** (sockets).

---

### 14. [Single Choice] 08 I/O Subsystem & Mass Storage / *Quiz 8, Q2*

Which kernel I/O service keeps a copy of data in a faster tier to speed up slow disks?

- **[ ] A.** Polling
- **[ ] B.** Eviction
- **[✓] C.** Caching
- **[ ] D.** Swap

**Answer:** `C`

**Explanation:** **Caching** holds a copy of data in a faster storage tier (such as the Linux **page cache** in RAM, viewable via `free -b`) and is key to bringing high performance to slow disks.

**Note:** Do not confuse **Caching** (holds a *copy* in a faster tier for performance) with **Buffering** (holds data temporarily during transfer for speed mismatch, transfer size mismatch, and copy semantics).

---

### 15. [Single Choice] 08 I/O Subsystem & Mass Storage / *Quiz 8, Q3*

Which host-device interaction method is most appropriate for a **bulk disk transfer**, to keep the CPU free for computation?

- **[✓] A.** DMA
- **[ ] B.** Polling
- **[ ] C.** Busy-waiting
- **[ ] D.** Interrupt-per-byte

**Answer:** `A`

**Explanation:** **DMA (Direct Memory Access)** offloads bulk data movement directly to the DMA controller between the device and RAM, keeping the CPU free for computation and interrupting it only once upon completion.

**Note:** Match device profile to interaction mechanism: **very fast devices → Polling**; **moderate-rate devices → Interrupts**; **bulk transfers (disk, network) → DMA**.

---

### 16. [Select ALL That Apply] 08 I/O Subsystem & Mass Storage / *Quiz 8, Q4*

Which components make up an **HDD's access time**?

- **[✓] A.** Rotational latency
- **[ ] B.** Garbage-collection time
- **[✓] C.** Seek time
- **[ ] D.** TLB misses

**Answer:** `A,C`

**Explanation:** HDD access time is determined by **seek time** (moving the read/write head to the target cylinder) and **rotational latency** (rotating the target sector under the head), plus data transfer time.

Garbage-collection time applies to NAND flash SSDs rather than HDDs; TLB misses belong to virtual memory address translation.

**Note:** Contrast access components: an HDD requires **seek time + rotational latency + transfer time**, whereas NVM has no moving parts (**data transfer only** for reads).

---

### 17. [Select ALL That Apply] 08 I/O Subsystem & Mass Storage / *Quiz 8, Q5*

Which statements about **NAND flash (NVM)** are true?

- **[ ] A.** Erase happens at page granularity
- **[ ] B.** Read and write latencies are the same
- **[✓] C.** A page cannot be overwritten in place
- **[✓] D.** Garbage collection can make one logical write cause several page reads/writes

**Answer:** `C,D`

**Explanation:** **C is true:** NAND flash cannot overwrite a page in place; its containing block must be erased first.

**D is true:** This is **Write Amplification** — garbage collection copies valid pages out, erases the block, and copies them back.

**A is false:** Reads and writes occur at **page** granularity (`4–16 KB`), whereas erases occur at coarser **block** granularity (e.g., `512` pages).

**B is false:** Write latency is slower and far more variable than read latency, depending on drive fullness and wear.

**Note:** Never mix up NAND granularities: **Read / Write = Page**, **Erase = Block**.

---

### 18. [Single Choice] 08 I/O Subsystem & Mass Storage / *Quiz 8, Q7*

Which is **NOT** true about NVM when compared with HDD?

- **[ ] A.** It is more expensive
- **[ ] B.** It is faster
- **[ ] C.** It is often smaller
- **[✓] D.** It is less reliable

**Answer:** `D`

**Explanation:** NVM is **more reliable** than an HDD because it has no moving or rotating mechanical parts. Thus **D is false**.

A, B, and C are all true: NVM is more expensive (higher cost per byte), faster, and typically smaller in capacity than HDDs, while having a shorter lifespan due to erase wear.

**Note:** Distinguish reliability from lifespan: NVM is **more reliable** (no mechanical moving parts), yet has a **shorter lifespan** (limited erase cycles).

---

### 19. [Single Choice] 08 I/O Subsystem & Mass Storage / *Quiz 8, Q8*

Which HDD scheduling algorithm is most suitable for **fast response on a system with light load**?

- **[✓] A.** SSTF
- **[ ] B.** C-SCAN
- **[ ] C.** C-LOOK
- **[ ] D.** SCAN

**Answer:** `A`

**Explanation:** **SSTF (Shortest Seek Time First)** minimizes seek time and is well suited for fast response under light load, where the risk of starvation is low.

By contrast, **SCAN** and **C-SCAN** perform better under **heavy disk load** because they prevent starvation and provide greater fairness.

**Note:** Match algorithm to workload: **light load / minimize seek time → SSTF**; **heavy load / bounded wait and fairness → SCAN or C-SCAN**.

---

### 20. [Select ALL That Apply] 08 I/O Subsystem & Mass Storage / *Quiz 8, Q9*

Which of the following are services provided by the **kernel I/O subsystem**?

- **[✓] A.** Buffering
- **[ ] B.** Assigning IP addresses
- **[✓] C.** Caching
- **[ ] D.** Compiling device drivers

**Answer:** `A,C`

**Explanation:** The kernel I/O subsystem provides four core services: **Scheduling**, **Buffering (A)**, **Caching (C)**, and **Error handling & I/O protection**.

Assigning IP addresses is network configuration (DHCP), and compiling drivers is a build-time user-space task.

**Note:** Know all four kernel I/O services so you can handle both positive ("which are services?") and negative ("which is not a service?") exam questions.

---

### 21. [Select ALL That Apply] 08 I/O Subsystem & Mass Storage / *Quiz 8, Q10*

Which RAID levels use **block-level striping with parity distributed across all disks**?

- **[ ] A.** RAID 0
- **[ ] B.** RAID 1
- **[✓] C.** RAID 6
- **[✓] D.** RAID 5

**Answer:** `C,D`

**Explanation:**

- **RAID 5 (D):** Block-level striping with **1 distributed parity block** per stripe across all disks (minimum 3 disks; tolerates 1 failure).
- **RAID 6 (C):** Block-level striping with **2 distributed parity blocks** per stripe across all disks (minimum 4 disks; tolerates 2 simultaneous failures).

**RAID 0** has no parity or redundancy; **RAID 1** uses mirroring; **RAID 4** stores parity on a *single dedicated* disk rather than distributing it.

**Note:** Watch for **RAID 4** as a distractor: RAID 4 uses a **single dedicated parity disk** (creating a write bottleneck), whereas **RAID 5** and **RAID 6** **distribute** parity across all disks.

---

### 22. [Single Choice] 08 I/O Subsystem & Mass Storage / *Practice*

Which host-device interaction mechanism frees the CPU while waiting for a moderate-rate device, yet still relies on the CPU to copy each word of data inside a handler?

- **[ ] A.** Polling
- **[✓] B.** Interrupt-driven I/O
- **[ ] C.** Direct Memory Access (DMA)
- **[ ] D.** Memory-mapped I/O

**Answer:** `B`

**Explanation:** Progressively removing the CPU from the I/O data path:

- **Polling:** CPU busy-waits and moves data.
- **Interrupt-driven I/O (B):** CPU is free while waiting, but **still copies data in the interrupt handler** (one interrupt per event; best for moderate-rate devices).
- **DMA:** CPU is free and the **DMA controller** moves data (one interrupt at completion; best for bulk transfers).

**Note:** Do not confuse **Memory-mapped I/O (MMIO)** with an interaction protocol: MMIO is an addressing method for controller registers (using standard memory instructions rather than dedicated I/O port instructions).

---

### 23. [Single Choice] 08 I/O Subsystem & Mass Storage / *Practice*

Consider a 4-disk **RAID 0+1** (stripe then mirror) array versus a 4-disk **RAID 1+0** (mirror then stripe) array. Suppose 1 disk has already failed. If a **second** random disk among the 3 remaining disks fails, which statement is true?

- **[ ] A.** Both RAID 0+1 and RAID 1+0 have the exact same probability of surviving the second failure
- **[✓] B.** RAID 1+0 has a higher probability of surviving (2/3) than RAID 0+1 (1/3)
- **[ ] C.** RAID 0+1 has a higher probability of surviving (2/3) than RAID 1+0 (1/3)
- **[ ] D.** Neither array can survive a second disk failure

**Answer:** `B`

**Explanation:**

- **RAID 0+1 (stripe first, then mirror):** The first failed disk disables its entire 2-disk stripe. Among the 3 surviving disks, losing either of the 2 disks in the healthy mirror causes total data loss — only the 1 remaining disk in the already-failed stripe can fail safely, giving a survival probability of **1/3**.
- **RAID 1+0 (mirror first, then stripe):** The first failed disk degrades only its own mirror pair. Among the 3 surviving disks, only losing its exact mirror partner causes data loss; either of the 2 disks in the other mirror pair can fail safely, giving a survival probability of **2/3**.

**Note:** When one disk fails and a second random disk fails, **RAID 1+0 (mirror first, then stripe)** survives with probability `2/3` versus `1/3` for RAID 0+1, making RAID 1+0 strictly more resilient and practical.

---

### 24. [Select ALL That Apply] 08 I/O Subsystem & Mass Storage / *Practice*

Which statements correctly distinguish **blocking**, **nonblocking**, and **asynchronous I/O**?

- **[✓] A.** In blocking I/O (e.g., standard `read()`), the calling process suspends until the I/O operation finishes
- **[✓] B.** In nonblocking I/O, system calls like `select()`, `poll()`, or `epoll()` are used to test whether data is ready across multiple descriptors
- **[✓] C.** In asynchronous I/O, the process continues executing while the OS completes the I/O in the background and notifies the process at completion
- **[ ] D.** Nonblocking I/O and asynchronous I/O are identical because neither requires the application to issue a `read()` call

**Answer:** `A,B,C`

**Explanation:**

- **A (Blocking):** The calling process suspends until the I/O operation completes.
- **B (Nonblocking):** The process does not block waiting, but must test readiness (`select`/`poll`/`epoll`) and then invoke `read()` to transfer data.
- **C (Asynchronous):** The process continues running while the OS executes the entire transfer in the background and notifies the process upon completion.
- **D is false:** Nonblocking I/O still requires the application to check readiness and perform the transfer itself, unlike asynchronous I/O.

**Note:** Key distinction between nonblocking and asynchronous I/O: in **asynchronous I/O**, the OS completes the data transfer in the background and notifies the caller upon completion.

---

### 25. [Calculation] 08 I/O Subsystem & Mass Storage / *Practice*

A hard disk has **200 cylinders (`0–199`)**. The disk head is currently at cylinder **`60`**, having just served cylinder **`40`** (moving toward `199`).

Pending request queue: `{15, 180, 45, 110, 85, 190, 25}`

Calculate the service order and total head movement (in cylinders) for:
**1. SCAN**
**2. C-SCAN**
**3. C-LOOK**

**Answer:** **1. SCAN:** `323` cylinders
**2. C-SCAN:** `383` cylinders (including `199→0` return sweep; `184` excluding return)
**3. C-LOOK:** `335` cylinders (including `190→15` return jump; `160` excluding return)

**Explanation:** Sorted requests: `15, 25, 45, 85, 110, 180, 190`; starting at `60` moving upward (`40 → 60`):

- **SCAN:** `60 → 85 → 110 → 180 → 190 → 199 → 45 → 25 → 15`
Total = `(199 − 60) + (199 − 15) = 139 + 184 = <b>323</b>` cylinders.
- **C-SCAN:** `60 → 85 → 110 → 180 → 190 → 199 → 0 → 15 → 25 → 45`
Total (standard textbook convention, counting return sweep `199 → 0`) = `(199 − 60) + (199 − 0) + (45 − 0) = 139 + 199 + 45 = <b>383</b>` cylinders.
*(If return jump is excluded: `139 + 45 = 184`.)*
- **C-LOOK:** `60 → 85 → 110 → 180 → 190 → 15 → 25 → 45`
Total (counting return jump `190 → 15`) = `(190 − 60) + (190 − 15) + (45 − 15) = 130 + 175 + 30 = <b>335</b>` cylinders.
*(If return jump is excluded: `130 + 30 = 160`.)*

**Note:** Always show your exact formula on the exam and state whether the C-SCAN/C-LOOK return sweep is included (the standard textbook convention counts it; showing both lines guarantees full credit).

---

### 26. [Calculation] 08 I/O Subsystem & Mass Storage / *Practice*

You have **6 identical 4 TB disks**, each with a single-disk MTTF of **200,000 hours**.

**1.** Find the **usable storage capacity (TB)** and **guaranteed simultaneous disk failures tolerated** for **RAID 0**, **RAID 5**, **RAID 6**, and **RAID 1+0**.
**2.** If **50** of these disks are combined with **no redundancy**, what is the array's MTTF in hours?

**Answer:** **1.** RAID 0: `24 TB` (0 failures) | RAID 5: `20 TB` (1 failure) | RAID 6: `16 TB` (2 failures) | RAID 1+0: `12 TB` (1 guaranteed, up to 3 across distinct mirror pairs).
**2.** `200,000 / 50 = <b>4,000 hours</b>` (≈ 166.7 days).

**Explanation:**

| RAID Level | Usable Formula | Usable Capacity (6 × 4 TB) | Guaranteed Fault Tolerance |
| --- | --- | --- | --- |
| RAID 0 | N × cap | 6 × 4 = 24 TB | 0 disks |
| RAID 5 | (N − 1) × cap | 5 × 4 = 20 TB | 1 disk |
| RAID 6 | (N − 2) × cap | 4 × 4 = 16 TB | 2 disks |
| RAID 1+0 | (N / 2) × cap | 3 × 4 = 12 TB | 1 guaranteed (up to 3 if ≤1 per mirror pair) |

**Part 2 (Non-Redundant MTTF):**
`MTTF<sub>array</sub> = 200,000 / 50 = <b>4,000 hours</b>` (≈ 166.7 days).

**Note:** Be careful with RAID 1+0 fault tolerance wording: it **guarantees** surviving only **1** arbitrary failure (since a 2nd failure in the *same* mirror pair loses data), even though it can survive up to `N/2` failures if at most one disk dies per pair.

---

### 27. [Code Output] 08 I/O Subsystem & Mass Storage / *Practice*

Examine this blocking socket loop:

```c
for (int i = 0; i < num_sockets; i++) {
    read(sockets[i], buffer, sizeof(buffer));
}
```

What performance problem occurs if `sockets[0]` receives data last while `sockets[1..N-1]` already have data ready? How does replacing this with `select()` fix it?

**Answer:** Blocking `read()` stalls on `sockets[0]` even while other sockets have ready data (head-of-line blocking); `select()` monitors all descriptors and returns only ready ones so they are read immediately.

**Explanation:** Because standard `read()` is **blocking**, the loop stalls indefinitely waiting for data on `sockets[0]` even though `sockets[1..N-1]` already have data available (head-of-line blocking).

Replacing the loop with **`select()`** (or `poll()` / `epoll()`) monitors all sockets concurrently and returns only the subset of descriptors currently ready for I/O, allowing the process to read ready sockets immediately without stalling on idle ones.

**Note:** Note that `select()` / `poll()` / `epoll()` belong to **nonblocking I/O** (the application tests readiness and still executes `read()` itself), rather than asynchronous I/O.

---

### 28. [Reasoning] 08 I/O Subsystem & Mass Storage / *Practice*

**1.** Trace the **5 steps** of a **DMA (Direct Memory Access)** transfer from the device driver to completion.

**2.** Explain why operating systems enforce **I/O Protection** and how it applies to both I/O instructions and **memory-mapped I/O (MMIO)**.

**Answer:** **1. 5 DMA Steps:** Driver instructed → Driver commands controller → Controller initiates DMA → DMA transfers directly to/from RAM → DMA interrupts CPU once.
**2. I/O Protection:** Users cannot execute I/O instructions directly (must use syscalls); kernel protects both I/O port addresses and MMIO memory pages from user-space access.

**Explanation:** **1. Five-Step DMA Workflow:**

- Device driver is instructed to transfer data to memory address `x`.
- Device driver instructs the device controller.
- Device controller initiates the DMA transfer.
- DMA controller transfers data directly between the device and main memory (bypassing the CPU data path).
- DMA controller **interrupts the CPU once** to signal transfer completion.

**2. I/O Protection:** User processes could accidentally or maliciously corrupt devices or other processes' data via direct I/O. Therefore, users **cannot issue I/O instructions directly** (all I/O must go through **system calls**), and the kernel protects both **I/O port addresses** and **memory-mapped I/O (MMIO)** regions from user-space access.

**Note:** Because **MMIO** uses ordinary load and store CPU instructions rather than special privileged I/O instructions, hardware memory/page-table protection is required to prevent user processes from accessing MMIO regions directly.

---

### 29. [Formula & Concept] 08 I/O Subsystem & Mass Storage / *Core Concept*

**Comparison Table:** Compare **Polling**, **Interrupt**, and **DMA** (*"Gradually removing the CPU from the data path"*) across four dimensions:
(1) CPU while waiting, (2) Who moves data, (3) Cost, and (4) Best for.

**Answer:** **Polling:** busy-waits / CPU / wastes CPU / very fast devices.
**Interrupt:** free / CPU in handler / 1 interrupt per event + handler / moderate-rate.
**DMA:** free / DMA controller / setup + 1 interrupt at end / bulk transfers (disk, network).

**Explanation:**

| Feature | Polling | Interrupt | DMA |
| --- | --- | --- | --- |
| CPU while waiting | Busy-waits (spins on SR Busy bit) | Free | Free |
| Who moves data | CPU | CPU (in interrupt handler) | DMA controller |
| Cost | Wastes CPU cycles | 1 interrupt/event + handler overhead | Setup cost + 1 interrupt at end |
| Best for | Very fast devices | Moderate-rate devices | Bulk transfers (disk, network) |

**Polling Handshake:** Host polls SR Busy bit until `0` → sets CR Command bit (+ writes Data-out Reg on write) → sets Command Ready bit → Controller sets Busy bit = `1` and executes → clears Busy & Command Ready bits when done.

**Note:** In **interrupt-driven I/O**, the CPU checks for interrupts **between instructions** and dispatches through the interrupt vector, but the **CPU still copies the data** inside the handler.

---

### 30. [Formula & Concept] 08 I/O Subsystem & Mass Storage / *Core Concept*

Compare **Blocking I/O**, **Nonblocking I/O**, and **Asynchronous I/O**. Also state which kernel table tracks pending asynchronous I/O requests and what `%iowait` in `iostat` measures.

**Answer:** **Blocking:** stalls until done (`read/write`). **Nonblocking:** tests readiness (`select/poll/epoll`) then transfers. **Async:** OS finishes in background & signals caller.
**Kernel table:** Device-status table + per-device wait queue. **`%iowait`:** % time CPUs idle with an outstanding disk I/O request.

**Explanation:**

- **Blocking I/O:** Process suspends until the operation finishes (e.g., standard `read()`, `write()`).
- **Nonblocking I/O:** Process does not block waiting for completion, but must check readiness (`select()`, `poll()`, `epoll()`) and issue the transfer itself.
- **Asynchronous I/O:** Process continues running while the OS executes the entire I/O in the background and notifies/signals the process when done.
- **Kernel Async Scheduling:** The OS maintains a **device-status table** (one entry per device recording active request type and parameters) with an attached **wait queue** of pending requests when the device is busy.
- **`iostat` → `%iowait`:** Percentage of time CPUs are idle while there is an outstanding disk I/O request.

**Note:** Do not misread `%iowait` as "disk utilization" — it specifically measures **CPU idle time** while waiting on an outstanding disk I/O request.

---

### 31. [Formula & Concept] 08 I/O Subsystem & Mass Storage / *Core Concept*

Summarize the **I/O Hardware components**: the **4 I/O port registers**, the **2 ways the CPU communicates with controller registers**, the **2 main bus types**, and the role of **device drivers**.

**Answer:** **4 Port Registers:** Status (SR), Control (CR), Data-in, Data-out.
**2 Register Methods:** Specific I/O port address (special CPU I/O instructions) vs. Memory-mapped I/O (normal memory load/store instructions).
**2 Buses:** PCIe (fast devices) vs. Expansion bus (slow devices).
**Device drivers:** Hide controller differences behind a uniform kernel interface.

**Explanation:**

- **I/O Port (4 registers):** Connection point for a device with **Status Register (SR)**, **Control Register (CR)**, **Data-in**, and **Data-out** registers.
- **CPU ↔ Controller Communication:** (1) **Specific I/O port address** using special CPU I/O instructions, or (2) **Memory-mapped I/O (MMIO)** mapping controller registers into the memory address space so standard memory load/store instructions access them.
- **Buses:** **PCIe** (Peripheral Component Interconnect Express) connects the memory subsystem to **fast devices**; the **Expansion bus** connects **relatively slow devices**.
- **Controllers & Device Drivers:** Host-side and device-side controllers manage ports/buses/drives; kernel **device drivers** encapsulate hardware-specific details and present a uniform interface to the kernel.

**Note:** Do not confuse **MMIO** (an addressing method for controller registers) with host-device interaction protocols (**Polling, Interrupts, DMA**).

---

### 32. [Formula & Concept] 08 I/O Subsystem & Mass Storage / *Core Concept*

List the **4 main Kernel I/O Subsystem services**, including the **3 specific reasons for Buffering** and how Buffering differs from **Caching**.

**Answer:** **1. Scheduling:** order per-device queues.
**2. Buffering:** handle (a) speed mismatch, (b) transfer size mismatch, (c) copy semantics.
**3. Caching:** hold a copy in a faster tier (e.g., Linux page cache, `free -b`).
**4. Error Handling & I/O Protection:** retry, track error rates, UNIX `errno`, logs; enforce syscalls & protect ports/MMIO.

**Explanation:**

- **Scheduling:** Orders I/O requests via per-device queues for timeliness and fairness.
- **Buffering:** Stores data in RAM while transferring between devices to handle (a) **device speed mismatch**, (b) **device transfer size mismatch** (fragmentation/reassembly), and (c) **copy semantics** (snapshotting a user buffer at `write()` time).
- **Caching:** Holds a *copy* of data in a faster storage tier (such as the Linux **page cache** in RAM, viewable via `free -b`) to accelerate slow disks.
- **Error Handling & I/O Protection:** Recovers from transient failures via retry, tracks error frequency to retire failing devices, returns error codes (UNIX `errno`), logs errors, and restricts all I/O to kernel system calls.

**Note:** Buffering handles speed/size mismatches and copy semantics — it does **not** multiply raw device bandwidth. Also remember **Context switching** is a CPU scheduling function, not a kernel I/O service.

---

### 33. [Formula & Concept] 08 I/O Subsystem & Mass Storage / *Core Concept*

**Comparison Table:** Compare **HDD** vs. **NVM (NAND Flash SSD)** across addressing unit, access time components, IOPS, cost (`byte/$`), capacity, reliability, lifespan, and typical connection bus.

**Answer:** Both are **Block-Addressable**. **HDD:** sectors (512 B/4 KB), seek + rotation + transfer, 100s IOPS, cheaper/larger, less reliable (moving parts), longer lifespan, SATA.
**NVM/SSD:** pages (4–16 KB) & blocks (erase), uniform reads / dynamic slow writes, 100,000s IOPS, costlier/smaller, more reliable, shorter lifespan (erase wear), PCIe (NVMe).

**Explanation:**

| Dimension | HDD (Hard Disk Drive) | NVM / NAND Flash SSD |
| --- | --- | --- |
| Hierarchy tier | Block-addressable secondary storage | Block-addressable secondary storage (Persistent Memory / byte-addressable NVM: 3D-Xpoint, MRAM, emerging ReRAM, PCM) |
| Transfer unit | Sector (`512 B` or `4 KB`) | Page R/W (`4–16 KB`); Block erase (e.g., `512` pages) |
| Access time | Seek time + Rotational latency (+ transfer); depends on RPM | No moving parts: uniform reads; dynamic, slower writes (GC/wear) |
| Random IOPS | `100s` IOPS | `100,000s` IOPS (FCFS sufficient for reads) |
| Capacity & `$/byte` | Larger capacity (TB), lower cost per byte (higher `byte/$`) | Less capacity, higher cost per byte (lower `byte/$`) |
| Reliability vs. Lifespan | Less reliable (mechanical parts); longer write lifespan | More reliable (no moving parts); shorter lifespan (erase wear) |
| Typical Bus | SATA | PCIe (NVMe SSD) |

**Note:** Keep the memory–storage hierarchy boundary clear: **byte-addressable** storage covers CPU registers, caches, **DRAM (volatile memory)**, and **Persistent Memory / byte-addressable NVM** (`3D-Xpoint, MRAM`, emerging `ReRAM, PCM`), whereas **block-addressable** storage covers **SSDs (NAND flash)**, **HDDs**, and **Tape**. Do not lump all NVM under block-addressable.

---

### 34. [Formula & Concept] 08 I/O Subsystem & Mass Storage / *Core Concept*

**Comparison Table:** Compare all **6 HDD scheduling algorithms** (**FCFS, SSTF, SCAN, C-SCAN, LOOK, C-LOOK**) by behavior, pros/cons, and best workload, and state the **Disk Bandwidth** formula.

**Answer:** **FCFS:** fair, poor seek. **SSTF:** min seek, best for **light load**, can starve. **SCAN:** sweeps to disk end, good for **heavy load**. **C-SCAN:** one-way sweep + jump, **more uniform wait**. **LOOK / C-LOOK:** practical variants reversing/jumping at **last pending request**.
**Disk Bandwidth** = `Total Bytes Transferred / Total Time`.

**Explanation:**

| Algorithm | Behavior | Trade-offs & Best Use |
| --- | --- | --- |
| FCFS | Serves in arrival order | Fair, no starvation; poor total seek time |
| SSTF | Always picks closest track (SJF) | Minimizes seek, best for light load; may cause starvation |
| SCAN | Sweeps to disk end (`0` or max), reverses | Good under heavy load (no starvation); non-uniform wait after reversal |
| C-SCAN | Sweeps one direction to end, jumps back without servicing | More uniform wait time than SCAN; good for heavy load |
| LOOK | Like SCAN, reverses at last pending request | Practical — avoids wasted movement to empty disk ends |
| C-LOOK | Like C-SCAN, jumps from highest req to lowest req | Practical C-SCAN — uniform wait without hitting disk ends |

**Disk Bandwidth Formula:** `Disk Bandwidth = Total Bytes Transferred / Total Time` (interval from the first request to completion of the last transfer).

**Note:** Match workload to policy cleanly: **light load / fast response → SSTF**; **heavy load / bounded wait → SCAN or C-SCAN**; **practical variants avoiding disk ends → LOOK / C-LOOK**.

---

### 35. [Calculation] 08 I/O Subsystem & Mass Storage / *Practice*

Consider a disk with **200 cylinders (`0–199`)**, head initially at **`53`**, and pending queue `{98, 183, 37, 122, 14, 124, 65, 67}`.

Calculate total head movement (in cylinders) for:
**1. FCFS**
**2. SSTF**
**3. SCAN moving toward `0`** vs. **SCAN moving toward `199`**

**Answer:** **1. FCFS:** `640` | **2. SSTF:** `236` | **3. SCAN (→0):** `236` | **SCAN (→199):** `331` cylinders.

**Explanation:**

- **FCFS:** `53 → 98 → 183 → 37 → 122 → 14 → 124 → 65 → 67`
Movement = `45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = <b>640 cylinders</b>`.
- **SSTF:** `53 → 65 → 67 → 37 → 14 → 98 → 122 → 124 → 183`
Movement = `(67 − 53) + (67 − 14) + (183 − 14) = 14 + 53 + 169 = <b>236 cylinders</b>`.
- **SCAN moving toward `0`:** `53 → 37 → 14 → 0 → 65 → 67 → 98 → 122 → 124 → 183`
Movement = `(53 − 0) + (183 − 0) = 53 + 183 = <b>236 cylinders</b>`.
- **SCAN moving toward `199`:** `53 → 65 → 67 → 98 → 122 → 124 → 183 → 199 → 37 → 14`
Movement = `(199 − 53) + (199 − 14) = 146 + 185 = <b>331 cylinders</b>`.

**Note:** Initial direction strongly affects SCAN total movement: on this queue, sweeping toward `0` yields `236` cylinders whereas sweeping toward `199` yields `331` cylinders.

---

### 36. [Calculation] 08 I/O Subsystem & Mass Storage / *Practice*

**NAND Flash GC Worked Latency Formula:**
An SSD processes the sequence `{Read, Read, Write, Write, Read, Write} + Write`. On the final **Write**, the drive is full with no empty pages or all-invalid blocks, so Garbage Collection triggers on **Block 2** (which contains **6 valid pages** and 6 invalid pages). Assuming an infinite staging buffer, write the exact latency breakdown for that final **Write**, and list the **4 FTL page states**.

**Answer:** **Final Write Latency:** `6 × copy_latency` (to staging) + `erasure_latency` + `6 × copy_latency` (back to Block 2) + `write_latency`.
**4 FTL Page States:** `empty`, `valid`, `invalid`, `bad`.

**Explanation:** **Latency of the first 6 operations:** `3 × Read + 3 × Write` (served directly using remaining empty pages).

**Latency of the 7th operation (triggering GC on Block 2 with 6 valid pages):**

- **Copy 6 valid pages** from Block 2 into staging space: `6 × copy_latency`
- **Erase Block 2** (now all remaining data is invalid/relocated): `erasure_latency`
- **Copy 6 valid pages back** from staging space into Block 2: `6 × copy_latency`
- **Write the new page** into an erased page in Block 2: `write_latency`

**Total GC Write Latency** = `12 × copy_latency + erasure_latency + write_latency`, illustrating **Write Amplification**.

**4 FTL Page States:** **Empty** (erased, writable), **Valid** (current data), **Invalid** (stale/out-of-date), and **Bad** (worn-out/defective).

**Note:** A block can only be erased cleanly once **all pages in the block are invalid** (or all valid pages have been copied out first). Notice that copying valid pages happens **twice** in the staging-buffer GC model (out to staging, then back into Block 2).

---

### 37. [Formula & Concept] 08 I/O Subsystem & Mass Storage / *Core Concept*

Summarize (1) the **3 Disk Attachment methods** (`SATA`/`SCSI`, `NAS`, `SAN`) and (2) **Parity Bit vs. ECC (Hamming codes)** for error detection and correction.

**Answer:** **1. Disk Attachment:** Host-attached (SATA ≤2, SCSI ≤16), NAS (network FS: FTP/NFS/SMB), SAN (multiple hosts ↔ multiple storage arrays).
**2. Parity vs. ECC:** Parity detects odd/single-bit flips only (cannot detect even flips or correct); ECC (Hamming, ~8 bits per 64 data bits) detects *and corrects* (per-sector HDD, per-page Flash).

**Explanation:** **1. Three Disk Attachment Methods:**

- **Host-attached:** Local I/O ports/buses — **SATA** (max `2` drives/bus), **SCSI** (up to `16` devices/cable).
- **NAS (Network-Attached Storage):** Storage shared over a network and remotely attached to file systems; protocols: **FTP, NFS, SMB**.
- **SAN (Storage-Area Network):** Large storage network connecting **multiple hosts to multiple storage arrays**.

**2. Error Detection & Correction:**

- **Parity Bit:** 1 bit per byte; detects any **single-bit (odd) error**, **cannot detect an even number of bit flips**, and cannot correct errors.
- **ECC (Error-Correction Code):** Detects **and repairs** errors (e.g., **Hamming codes**, typically `8` ECC bits per `64` data bits). HDDs use **per-sector ECC**; Flash uses **per-page ECC**. Both require extra storage space.

**Note:** Distinguish **NAS** (file-system level over a network via FTP/NFS/SMB) from **SAN** (dedicated storage network connecting multiple hosts to multiple storage arrays).

---

### 38. [Formula & Concept] 08 I/O Subsystem & Mass Storage / *Core Concept*

Compare **RAID 4** (dedicated parity) versus **RAID 5** (distributed parity), and show how a failed data block `A<sub>3</sub>` is reconstructed using **XOR parity**.

**Answer:** **RAID 4:** block striping + 1 **dedicated** parity disk (write bottleneck). **RAID 5:** block striping + parity **distributed** across all disks (eliminates bottleneck; both use min 3 disks, `N−1` usable, tolerate 1 failure).
**XOR Reconstruction:** `A<sub>3</sub> = A<sub>p</sub> ⊕ A<sub>1</sub> ⊕ A<sub>2</sub>`.

**Explanation:**

- **RAID 4 (Dedicated Parity):** Block-level striping across data disks with all parity blocks stored on a **single dedicated parity disk**. Every write must update that parity disk, creating a severe **write bottleneck**.
- **RAID 5 (Distributed Parity):** Block-level striping with 1 parity block per stripe **rotated across all disks**, eliminating the single-disk parity bottleneck while keeping the same capacity (`N − 1` usable disks, min 3 disks, tolerates 1 disk failure).
- **XOR Reconstruction:** If parity is stored as `A<sub>p</sub> = A<sub>1</sub> ⊕ A<sub>2</sub> ⊕ A<sub>3</sub>` and disk 3 fails, the lost block is recovered by XORing parity with the surviving blocks: `A<sub>3</sub> = A<sub>p</sub> ⊕ A<sub>1</sub> ⊕ A<sub>2</sub>`. (Rebuild is slower than RAID 1 simple copy because every surviving disk must be read and XORed.)

**Note:** RAID parity can **correct** a failed disk whereas a memory parity bit can only **detect** a bit flip because the storage controller knows *which physical disk failed* (an erasure at a known position).

---

### 39. [Formula & Concept] 08 I/O Subsystem & Mass Storage / *Core Concept*

**Comparison Table:** Compare **RAID 0, 1, 4, 5, 6, 0+1, and 1+0** by technique, minimum disks, usable capacity (of *N* disks), fault tolerance, and rebuild speed.

**Answer:** **RAID 0:** stripe, min 2, *N*, 0 fail. **RAID 1:** mirror, min 2, *N/2*, 1/pair, fastest rebuild. **RAID 4:** stripe + 1 dedicated parity, min 3, *N−1*, 1 fail. **RAID 5:** stripe + 1 distributed parity, min 3, *N−1*, 1 fail, slow rebuild. **RAID 6:** stripe + 2 distributed parities, min 4, *N−2*, 2 fails. **RAID 01/10:** min 4, *N/2*, RAID 10 more resilient.

**Explanation:**

| Level | Technique | Min Disks | Usable (N disks) | Fault Tolerance | Key Trade-off |
| --- | --- | --- | --- | --- | --- |
| RAID 0 | Block striping, no redundancy | 2 | N (0% ovh) | 0 disks | Best speed, zero safety |
| RAID 1 | Mirroring | 2 | N/2 (100% ovh) | 1 per mirror pair | Fastest rebuild (simple copy); expensive |
| RAID 4 | Block striping + 1 dedicated parity | 3 | N−1 (1/N ovh) | 1 disk | Dedicated parity disk bottleneck |
| RAID 5 | Block striping + 1 distributed parity | 3 | N−1 (1/N ovh) | 1 disk | No parity bottleneck; slow rebuild (XOR) |
| RAID 6 | Block striping + 2 distributed parities | 4 | N−2 (2/N ovh) | 2 disks | Guards against simultaneous dual failures |
| RAID 0+1 | Stripe first, then mirror | 4 | N/2 (100% ovh) | 1 disk (1/3 survive 2nd) | 1 failure kills whole stripe |
| RAID 1+0 | Mirror first, then stripe | 4 | N/2 (100% ovh) | 1/pair (2/3 survive 2nd) | More practical & resilient than 0+1 |

**Note:** RAID 2 and RAID 3 are rarely used in practice (and definitions of bit-level vs. byte-level parity/ECC vary across references). Focus primarily on **RAID 0, 1, 4, 5, 6, 0+1, and 1+0**.

---

### 40. [Single Choice] 08 I/O Subsystem & Mass Storage / *2024 Sample Exam (Set B)*

Which timing component is the **main optimization objective** for Hard Disk Drive (HDD) scheduling algorithms (such as SSTF, SCAN, and C-SCAN)?

- **[ ] A.** Rotation latency
- **[✓] B.** Seek time
- **[ ] C.** Read time
- **[ ] D.** Write time

**Answer:** `B`

**Explanation:** HDD scheduling algorithms reorder pending cylinder requests primarily to minimize **seek time** (the mechanical time to move the disk arm across tracks/cylinders), because cylinder movement dominates positioning overhead and is directly controlled by request ordering.

**Note:** While total HDD access time is seek + rotational latency + transfer time, cylinder-ordering schedulers optimize seek time.

---

### 41. [Reasoning] 08 I/O Subsystem & Mass Storage / *2024 Sample Exam (Set A)*

(1) List **two common system calls** used for **blocking I/O** and **two common system calls** used to manage **nonblocking I/O**.
(2) Describe scenarios where **blocking I/O** is more suitable than **nonblocking I/O**.

**Answer:** (1) **Blocking I/O:** `read()`, `write()` (also `accept()`). **Nonblocking I/O management:** `select()`, `poll()`, or `epoll()` (paired with `O_NONBLOCK`).
(2) **When blocking is better:** When the task has no other work until the I/O finishes, handles a single/small number of streams (e.g., sequential file processing, simple CLI utilities, or low-concurrency servers), or when code simplicity and zero polling overhead matter more than multiplexing thousands of descriptors.

**Explanation:**

- **Blocking I/O syscalls:** `read()` and `write()` (default blocking mode) suspend the calling process/thread in the waiting queue until the operation completes.
- **Nonblocking I/O syscalls:** `select()`, `poll()`, and `epoll()` test readiness across multiple descriptors without stalling the whole process on one slow channel, letting a loop transfer data only from ready descriptors.
- **Why choose blocking I/O:** It is simpler to write and debug, avoids readiness-loop complexity and busy-polling overhead, and frees the CPU (the OS schedules another runnable process while the thread sleeps) whenever the current thread cannot meaningfully proceed without the I/O result anyway.

**Note:** Nonblocking I/O is NOT asynchronous I/O: nonblocking still requires the application to check readiness and issue the read/write transfer itself.

---

## 09 File Systems & Implementation (56 questions)

### 1. [Select ALL That Apply] 09 File Systems & Implementation / *2023-01, Q19*

Which statement(s) about file system allocation methods is/are correct?

- **[✓] A.** Contiguous allocation provides the best performance in reading files
- **[ ] B.** The problem of indexed allocation is storing large files
- **[✓] C.** Linked allocation does not have external fragmentation
- **[ ] D.** Contiguous allocation does not need the file size for allocation

**Answer:** `A,C`

**Explanation:** **A is correct:** Contiguous allocation places all blocks sequentially on disk, yielding minimal head movement and the best read performance for both sequential and direct access.

**C is correct:** Linked allocation can place each block anywhere on disk, eliminating external fragmentation and the need for compaction.

**B is false:** Indexed allocation is *well-suited for large files* (via linked, multi-level, or combined indirect blocks); its main drawback is index-block overhead for tiny files (up to 100% for a 1-block file).

**D is false:** Contiguous allocation *must* know file size a priori and makes file growth difficult.

**Note:** Do not confuse small-file overhead with large-file support: indexed allocation's weakness is **small-file overhead** (a 1-block file wastes an entire index block unless using Unix's combined direct pointers), not storing large files.

---

### 2. [Single Choice] 09 File Systems & Implementation / *2024-01, Q20*

A file is made up of fixed-length logical records that allow programs to read and write records rapidly in no particular order. Which file access method is this?

- **[✓] A.** Direct access methods
- **[ ] B.** Sequential access methods
- **[ ] C.** Logical access methods
- **[ ] D.** All of the above

**Answer:** `A`

**Explanation:** **Direct Access** (random access) treats a file as fixed-length logical records or blocks accessed via `read(n)` / `write(n)` using a relative block number `n` in arbitrary order (widely used by databases).

By contrast, **Sequential Access** follows a tape model: `read_next()` and `write_next()` advance linearly through the file.

**Note:** Keyword trigger: **"fixed-length logical records" + "in no particular order" + "databases" → Direct Access**; **"tape model" + `read_next()` → Sequential Access**.

---

### 3. [Select ALL That Apply] 09 File Systems & Implementation / *Mock Exam, 2025-01, Sec 1 Q8*

Which of the following are commonly used for **swap space** to extend main memory?

- **[ ] A.** A large external memory
- **[ ] B.** A flash drive
- **[✓] C.** A large file
- **[✓] D.** A raw partition on storage

**Answer:** `C,D`

**Explanation:** There are two standard types of swap space:

- **A raw partition on storage (D):** Dedicated disk partition exclusively for swapping — faster, but **inflexible (fixed size)**.
- **A large file in a normal file system (C):** More flexible because it **can grow** dynamically.

**Note:** Keep the swap trade-off in mind: a **raw partition is faster but fixed in size**, whereas a **swap file is flexible and can grow**. Note also that Linux swap stores only **anonymous memory**.

---

### 4. [Select ALL That Apply] 09 File Systems & Implementation / *Mock Exam, 2025-01, 2025-04*

When implementing a file system, what are the main tasks that a file system needs to perform efficiently?

- **[✓] A.** Allocate disk space
- **[✓] B.** Track free space
- **[✓] C.** Track file data blocks
- **[✓] D.** Organize files

**Answer:** `A,B,C,D`

**Explanation:** **All four are correct.** A file system's five core tasks are: (1) organize files, (2) allocate disk space, (3) recover and track free space, (4) track the locations of file data blocks, and (5) interface other parts of the OS to secondary storage.

**Note:** Multi-select questions can have all four options correct — do not hesitate to select **A, B, C, and D** when every option describes a core file system responsibility.

---

### 5. [Select ALL That Apply] 09 File Systems & Implementation / *Mock Exam, 2025-01*

Select all options that are **NOT on-disk structures** in file system implementation:

- **[ ] A.** Inode list
- **[ ] B.** Boot block
- **[ ] C.** Super block
- **[✓] D.** System-wide open-file table

**Answer:** `D`

**Explanation:** **D (System-wide open-file table)** is an **in-memory** structure in RAM holding cached FCB copies and open/reference counts for currently open files.

**Note on 2025-01 Sec 3 Q1:** The 2025-01 exam asked the same stem with **Per-process open-file table** in place of System-wide open-file table. **Both** levels of the open-file table (system-wide and per-process) reside strictly in **main memory (RAM)**.

**Inode list** (FCB table), **boot block** (boot control block), and **super block** (volume control block) are all persistent **on-disk** structures.

**Note:** A "Select all that apply" question can legitimately have only **one** correct answer. Remember that **both** the **system-wide** and **per-process** open-file tables are in-memory structures, never stored on disk.

---

### 6. [Select ALL That Apply] 09 File Systems & Implementation / *2025-04, Sec 3 Q1*

Select all option(s) below that can be an **in-memory** file system structure:

- **[✓] A.** Directory Structure cache
- **[✓] B.** Per-process open-file table
- **[✓] C.** System-wide open-file table
- **[ ] D.** None

**Answer:** `A,B,C`

**Explanation:** The **in-memory** file system structures are:

- **Mount table**
- **Directory-structure cache (A)**
- **Per-process open-file table (B)**
- **System-wide open-file table (C)**
- **Buffers / page cache**

**Note:** Watch for the qualifier **"cache"**: the *directory structure* itself is **on-disk**, whereas the *directory-structure **cache*** is **in-memory**.

---

### 7. [Single Choice] 09 File Systems & Implementation / *Mock Exam, Sec 3 Q4*

In the Linux File System, which directory below stores essential maintenance programs and files **executable only by root**?

- **[ ] A.** `/proc`
- **[ ] B.** `/bin`
- **[✓] C.** `/sbin`
- **[ ] D.** `/usr`

**Answer:** `C`

**Explanation:** **`/sbin`** holds essential system and maintenance binaries (`fsck`, `fdisk`, `mkfs`, `shutdown`, `init`) that are **executable only by root**.

**`/bin`** holds common user executables; **`/proc`** is a kernel virtual filesystem for kernel and process information; **`/usr`** holds user programs and libraries.

**Note:** Pair contrast: `/bin` = regular user binaries; **`/sbin` = root-only system binaries** ("s" for superuser/system).

---

### 8. [Single Choice] 09 File Systems & Implementation / *2025-01, 2025-04, 2026-01, 2026-04*

In the Linux File System, which directory below stores **special files representing hardware**?

- **[ ] A.** `/proc`
- **[ ] B.** `/bin`
- **[ ] C.** `/sbin`
- **[✓] D.** `/dev`

**Answer:** `D`

**Explanation:** **`/dev`** contains special device files representing hardware devices (e.g., `/dev/hda1`, `/dev/ttyS0`, `/dev/mouse`, `/dev/fd0`, `/dev/loop2`).

**Note:** Frequently tested across exams (2025-01, 2025-04, 2026-01, 2026-04). Do not confuse `/dev` (hardware device files) with `/proc` (kernel and process virtual information).

---

### 9. [Short Answer] 09 File Systems & Implementation / *Mock Exam, 2025-01, 2025-04, Sec 4 Q4*

File sharing is desirable on multi-user systems. On Linux systems, several classes of users are maintained for each file.

**1.** List these user classes.
**2.** What modes of access will be given to each class by running `chmod 713 file1`?

**Answer:** **Classes:** Owner, Group, Others (Universe/Public).
**`chmod 713 file1`:** **`rwx--x-wx`** (Owner: `rwx`, Group: `--x`, Others: `-wx`).

**Explanation:** **Three User Classes:**

- **Owner** (user who owns the file)
- **Group** (subset of users sharing access)
- **Others / Universe / Public** (all other users)

**Octal Breakdown of `713` (`r=4, w=2, x=1`):**

- **Owner = `7`** = `4+2+1` (`111<sub>2</sub>`) → **`rwx`** (read, write, execute)
- **Group = `1`** = `0+0+1` (`001<sub>2</sub>`) → **`--x`** (execute only)
- **Others = `3`** = `0+2+1` (`011<sub>2</sub>`) → **`-wx`** (write and execute)

Combined mode string: **`rwx--x-wx`**.

*Mock Exam variant (`chmod 731 file1`):* Transposes Group and Others to **`rwx-wx--x`** (Owner: `rwx`, Group: `-wx`, Others: `--x`).

**Note:** Decode each octal digit independently rather than relying on pattern memory: `3 = 2+1 = -wx` (not `rw-` = `6` and not `r-x` = `5`), and note how 2025-01/2025-04 used `713` while the Mock Exam used `731`.

---

### 10. [Single Choice] 09 File Systems & Implementation / *2025-01, 2025-04, 2026-01, 2026-04, Quiz 9*

File directory organization determines how files are organized. Which file directory structure supports **shared files** (and frequent updates visible to all sharing users)?

- **[ ] A.** Single-level Directory
- **[ ] B.** Two-level Directory
- **[ ] C.** Tree-structured Directory
- **[✓] D.** Acyclic-Graph Directory

**Answer:** `D`

**Explanation:** An **Acyclic-Graph Directory** supports shared files and subdirectories via **links** (hard or symbolic). Only **one actual file** exists on disk, so updates by one user are immediately visible to others without duplicating data.

Linux uses an acyclic-graph directory structure rooted at `/`.

**Note:** Tree-structured directories allow subdirectories and hierarchical paths, but do **not** support shared files or directories; sharing requires an **acyclic-graph** directory.

---

### 11. [Select ALL That Apply] 09 File Systems & Implementation / *2025-01, 2025-04, 2026-01, 2026-04*

Which option(s) below describe the **Open-file Table** correctly?

- **[✓] A.** The Open-file Table reduces file search time
- **[✓] B.** The per-process table tracks information such as current file pointer
- **[✓] C.** The system-level table tracks metadata of each open file, such as size
- **[ ] D.** Open-file tables are often kept on disk

**Answer:** `A,B,C`

**Explanation:**

- **A is true:** Repeated directory searches on every read or write are expensive; `open()` searches the directory once and caches the entry in the Open-file Table so subsequent operations use the file descriptor directly. *(On 2025-01 & 2025-04, option A instead stated "OS often uses two-level tables to track open files" — also true.)*
- **B is true:** The **per-process** table tracks process-specific state: **current file pointer (offset)**, **access rights**, and a pointer to the system-wide entry.
- **C is true:** The **system-wide** table tracks process-independent metadata: **disk location**, **size**, and **open/reference count**.
- **D is false:** Open-file tables reside strictly in **main memory (RAM)**, never on disk.

**Note:** Keep both the structure and purpose of the open-file table clear: it is a **two-level in-memory** design (per-process = offset + access rights; system-wide = location + size + open count) that **reduces file search time**.

---

### 12. [Single Choice] 09 File Systems & Implementation / *2025-04, Sec 1 Q7*

In the C `stdio` library, which function below can be used for **reading formatted data** from a file?

- **[ ] A.** `getc`
- **[ ] B.** `fgets`
- **[✓] C.** `fscanf`
- **[ ] D.** `read`

**Answer:** `C`

**Explanation:** The C `stdio` read/write families are:

- **Character:** `getc` (read) / `putc` (write)
- **String:** `fgets` (read) / `fputs` (write)
- **Formatted data:** **`fscanf`** (read) / `fprintf` (write)

`read()` is a low-level POSIX syscall, not a `stdio` library function.

**Note:** Watch out for the symmetric write question: writing formatted data = `fprintf`, string = `fputs`, single character = `putc`.

---

### 13. [Single Choice] 09 File Systems & Implementation / *2025-04, 2026-04, Sec 1 Q8*

When using `mmap` to memory-map a file into two processes' virtual address spaces so they share the same physical pages and see each other's updates, which flag shall be passed in?

- **[✓] A.** `MAP_SHARED`
- **[ ] B.** `MAP_PRIVATE`
- **[ ] C.** `MAP_ANONYMOUS`
- **[ ] D.** `msync`

**Answer:** `A`

**Explanation:** Passing **`MAP_SHARED`** maps the same physical pages into multiple processes' address spaces so modifications are visible across processes and propagated back to the underlying file.

**`MAP_PRIVATE`** creates a copy-on-write private mapping (changes are not visible to other processes or written back to the file). **`MAP_ANONYMOUS`** is not file-backed. **`msync`** is a separate syscall, not an `mmap` flag.

**Note:** `MAP_SHARED` does not guarantee *when* dirty pages are flushed to disk; call `msync(..., MS_SYNC)` if immediate disk durability is required.

---

### 14. [Single Choice] 09 File Systems & Implementation / *2026-01, 2026-04, Sec 1 Q10, Quiz 9*

Which file allocation method most likely uses **compaction** to remove external fragmentation?

- **[ ] A.** Only multi-level allocation schemes
- **[ ] B.** Linked allocation
- **[✓] C.** Contiguous allocation
- **[ ] D.** All indexed allocation schemes

**Answer:** `C`

**Explanation:** **Contiguous allocation** suffers from **external fragmentation** (analogous to contiguous RAM allocation) and resolves it via **compaction** — copying an entire file system onto another device and copying it back contiguously.

Neither **linked allocation** nor **indexed allocation** suffers from external fragmentation, because any free disk block can be allocated anywhere.

**Note:** Among the three core allocation schemes, **external fragmentation and compaction apply exclusively to contiguous allocation**.

---

### 15. [Short Answer] 09 File Systems & Implementation / *2026-01, 2026-04, Sec 3 Q1*

**1.** Write down **two file system structures** kept in **main memory (RAM)**.
**2.** Write down **two on-disk file system structures** (include their Unix/UFS names).

**Answer:** **In-Memory (any two):** Mount table, Directory-structure cache, System-wide open-file table, Per-process open-file table, Buffers / Page cache.
**On-Disk (any two):** Boot control block (*boot block*), Volume control block (*superblock*), Directory structure, FCB (*inode* / Inode table), Data block list.

**Explanation:**

| On-Disk Structures (Persistent) | In-Memory Structures (Volatile RAM) |
| --- | --- |
| Boot control block (UFS: boot block; per volume, first block(s), boots OS) | Mount table (metadata on each mounted volume) |
| Volume control block (UFS: superblock; per volume: # blocks, block size, free blocks) | Directory-structure cache (recently accessed directory entries) |
| Directory structure (per FS; UFS: file names + inode numbers) | System-wide open-file table (cached FCB copy + open/ref count) |
| File Control Block / FCB (UFS: inode in Inode Table; metadata + block ptrs) | Per-process open-file table (current offset, access rights, ptr to system-wide) |
| Block list (actual file data blocks) | Buffers / Page cache (FS blocks being read/written) |

**Note:** Always include the word **"cache"** when naming the in-memory `Directory-structure cache`: the bare *directory structure* is **on-disk**. Also do not forget that the **boot control block** is an **on-disk** structure.

---

### 16. [Calculation] 09 File Systems & Implementation / *Quiz 9, Q1, Q5*

With **4 KB (4096-byte) blocks** and **4-byte pointers**:

**1.** How many pointers fit in one index block (*k*)?
**2.** How many data blocks can a **single-indirect block** address?
**3.** How many data blocks and what maximum file size can a **two-level index** support?

**Answer:** **1.** `1,024` pointers/block
**2.** `1,024` data blocks (= `4 MB`)
**3.** `1,024<sup>2</sup> = 1,048,576` data blocks → **`4 GB`** max file size.

**Explanation:** **Step 1 — Pointers per index block (*k*):**
`k = 4 KB / 4 B = 4096 / 4 = <b>1,024</b>` (`2<sup>10</sup>`) pointers per index block.

**Step 2 — Single-indirect block:**
Points directly to `k = <b>1,024</b>` data blocks → `1,024 × 4 KB = <b>4 MB</b>`.

**Step 3 — Two-level index:**
The first-level index points to `1,024` second-level index blocks, each pointing to `1,024` data blocks:
Data blocks = `1,024 × 1,024 = <b>1,048,576</b>` (`2<sup>20</sup>`)
Max file size = `2<sup>20</sup> × 4 KB = 2<sup>20</sup> × 2<sup>12</sup> B = 2<sup>32</sup> B = <b>4 GB</b>`.

**Note:** Check whether the question asks for the **number of data blocks** (`1,024` or `1,048,576`) versus the **file size in bytes/MB/GB** (which requires multiplying by `block_size`).

---

### 17. [Single Choice] 09 File Systems & Implementation / *Quiz 9, Q2*

Which option below is the **most efficient** for writing a single character `'c'` into a file?

- **[ ] A.** `read()`
- **[ ] B.** `write()`
- **[✓] C.** `putc()`
- **[ ] D.** `fputs()`

**Answer:** `C`

**Explanation:** **`putc()`** is the `stdio` library function specifically designed for writing a single character to a buffered `FILE *` stream.

**`write()`** incurs an unbuffered OS system call for 1 byte; **`fputs()`** writes null-terminated strings (extra overhead for a single character); **`read()`** reads rather than writes.

**Note:** Remember why `stdio` (`putc`, `fputs`, `fprintf`) beats raw POSIX `write()` for small writes: `stdio` performs **user-space buffering** to amortize syscall overhead.

---

### 18. [Single Choice] 09 File Systems & Implementation / *Quiz 9, Q3*

Which file directory organization **cannot support fast file search for multiple users**?

- **[ ] A.** Tree directory
- **[ ] B.** Three-level directory
- **[ ] C.** Acyclic-graph directory
- **[✓] D.** Single-level directory

**Answer:** `D`

**Explanation:** In a **single-level directory**, all files from all users reside in one flat directory: it is **not scalable** as file count grows (slow linear search) and causes **naming collisions** between users.

Starting with **two-level directories** (MFD → per-user UFD), search is confined to a specific user's directory and becomes much faster.

**Note:** Compare the first two directory organizations: **single-level** suffers from name collisions and poor multi-user search, whereas **two-level (MFD + UFD)** isolates users and speeds up search, though it still lacks subdirectories and sharing.

---

### 19. [Select ALL That Apply] 09 File Systems & Implementation / *Quiz 9, Q6*

Which of the following are **on-disk** file-system structures?

- **[✓] A.** Inode (file control block)
- **[ ] B.** Directory-structure cache
- **[ ] C.** Mount table
- **[✓] D.** Boot control block

**Answer:** `A,D`

**Explanation:**

- **A — Inode (FCB):** **On-disk** (per-file metadata and block pointers in the Inode Table).
- **D — Boot control block (boot block):** **On-disk** (per-volume first block(s) containing OS boot information).
- **B — Directory-structure cache:** **In-memory** (RAM cache of recently accessed directories).
- **C — Mount table:** **In-memory** (RAM table tracking mounted volumes).

**Note:** Do not overlook `Boot control block` as an on-disk structure. Keep all four persistent metadata structures together: **boot control block, volume control block (superblock), directory structure, and FCB/inode** (plus data blocks).

---

### 20. [Single Choice] 09 File Systems & Implementation / *Quiz 9, Q7*

How does a file keep track of its **data location** on storage devices?

- **[ ] A.** Ask the device controller to find file mapping
- **[ ] B.** The open-file table on system level
- **[✓] C.** The location information in the file metadata
- **[ ] D.** Each process keeps the information

**Answer:** `C`

**Explanation:** **Location** (block pointers to data blocks on disk) is stored in the **file's metadata** (its FCB / inode on disk).

The system-wide open-file table only *caches* a copy of the FCB while the file is open; persistent location tracking resides in the file metadata itself.

**Note:** Recall the seven core file attributes: Name (the only human-readable attribute), Identifier, Type, **Location**, Size, Protection, and Time/Date/User ID.

---

### 21. [Select ALL That Apply] 09 File Systems & Implementation / *Quiz 9, Q8*

What are the main advantages of using **memory-mapped I/O (`mmap`)** instead of conventional file I/O system calls?

- **[✓] A.** Support random access in files
- **[ ] B.** It does not need to interact with the file system at all
- **[✓] C.** Kernel-managed page cache for improved performance
- **[ ] D.** It is always faster as it is accessing memory instead of disk

**Answer:** `A,C`

**Explanation:**

- **A is true:** `mmap()` exposes file bytes as a virtual address array (like `malloc()`), making it well suited for **repeated random accesses in a large file**.
- **C is true:** Multiple processes share the same kernel-managed page cache directly, eliminating the extra copy from kernel buffer to user buffer.
- **B is false:** The application still must `open()` the file through the file system, and the kernel handles page faults and writebacks through the file system.
- **D is false:** It is **not always faster** — data still originates on disk (via page faults), and for single-pass sequential reads, page-fault and TLB overhead can outweigh the benefits.

**Note:** Be skeptical of absolute qualifiers such as *"at all"* (B) and *"always faster"* (D). `mmap` is specifically advantageous for **repeated random accesses in a large file**.

---

### 22. [Single Choice] 09 File Systems & Implementation / *Quiz 9, Q9*

`open()` returns a small integer that indexes the per-process open-file table. What is this integer called in Unix terminology?

- **[ ] A.** File inode
- **[ ] B.** File header
- **[ ] C.** File metadata
- **[✓] D.** File descriptor

**Answer:** `D`

**Explanation:** `open()` creates an entry in the per-process open-file table and returns a small non-negative integer — the **file descriptor (`fd`)** — which subsequent `read()`, `write()`, and `close()` calls pass to reference that open file.

**Note:** Distinguish the integer IDs: **`fd` (file descriptor)** indexes the *per-process open-file table* (in RAM); **`st_ino` (inode number)** identifies the file's *inode/FCB* on disk.

---

### 23. [Single Choice] 09 File Systems & Implementation / *Practice*

In the Linux **Virtual File System (VFS)**, which core in-kernel object represents a file's metadata and block map **without** storing the file's name?

- **[ ] A.** `superblock`
- **[✓] B.** `inode`
- **[ ] C.** `dentry`
- **[ ] D.** `file`

**Answer:** `B`

**Explanation:**

- **`inode` (B):** File's identity — metadata and block map, with **no filename** (one per file object; has an on-disk counterpart).
- **`dentry`:** Supplies the `name → inode` link (hard link) and builds the path tree (in-memory only).
- **`file`:** One process's open file handle with its own offset and mode (one per `open()`; in-memory only).
- **`superblock`:** Mounted filesystem's global metadata (one per mount; has an on-disk counterpart).

**Note:** Separating the filename (`dentry`) from the file identity (`inode`) is the architectural mechanism that makes **hard links** possible.

---

### 24. [Single Choice] 09 File Systems & Implementation / *Practice*

In Linux **Logical Volume Management (LVM)**, which sequence correctly orders the creation of storage layers from raw disk partitions to a mountable filesystem?

- **[ ] A.** Logical Volume → Volume Group → Physical Volume → `mkfs`
- **[ ] B.** Volume Group → Physical Volume → Logical Volume → `mkfs`
- **[✓] C.** Physical Volume (PV) → Volume Group (VG) → Logical Volume (LV) → `mkfs` + `mount`
- **[ ] D.** Physical Volume (PV) → `mkfs` → Logical Volume (LV) → Volume Group (VG)

**Answer:** `C`

**Explanation:** LVM builds bottom-up in three layers before formatting:

- **PV (Physical Volume):** Raw partition or disk handed to LVM (`pvcreate`).
- **VG (Volume Group):** Pool of PVs combined into one space (`vgcreate`).
- **LV (Logical Volume):** Virtual partition carved from the VG (`lvcreate`).
- Format with **`mkfs`** and attach to the directory tree with **`mount`**.

**Note:** Three key advantages of LVM: (1) **resizing filesystems without repartitioning**, (2) **spanning multiple disks** as a single volume, and (3) **snapshots** (point-in-time copies).

---

### 25. [Single Choice] 09 File Systems & Implementation / *Practice*

Linux uses a **unified page cache** (typically managed with LRU) to cache both process memory pages and file-system data blocks. What is the main performance risk when a system performs heavy, continuous file I/O?

- **[ ] A.** File data will be cached twice, wasting half of RAM
- **[ ] B.** `mmap()` will stop working because it bypasses the unified page cache
- **[✓] C.** Cached file pages consume most free RAM and LRU reclamation evicts active process pages, degrading process performance
- **[ ] D.** The file system will automatically switch from indexed allocation to linked allocation

**Answer:** `C`

**Explanation:** Because process pages and file page-cache data compete for the same physical RAM pool under LRU, heavy continuous file reads and writes fill available memory; when free memory runs low, page reclamation **evicts process pages**, triggering page faults and degrading application performance.

**A is false:** The unified buffer cache specifically *eliminates* double caching between `read/write` and `mmap`.

**Note:** When process pages and the page cache share physical memory in a unified buffer under heavy I/O, **running processes** suffer most because LRU reclamation evicts their working-set pages.

---

### 26. [Select ALL That Apply] 09 File Systems & Implementation / *Practice*

Which of the following statements about **Linux VFS objects** and dispatch are **true**?

- **[✓] A.** `superblock` and `inode` have on-disk counterparts
- **[✓] B.** `dentry` and `file` exist in memory only
- **[✓] C.** VFS dispatches `read(fd, ...)` to concrete filesystems via function pointers in `struct file_operations`
- **[ ] D.** Each open `file` object is shared globally with a single file offset across independent `open()` calls by unrelated processes

**Answer:** `A,B,C`

**Explanation:**

- **A & B are true:** `superblock` and `inode` have on-disk counterparts; `dentry` and `file` are **in-memory only**.
- **C is true:** On `read(fd, ...)`, VFS resolves `file = fdtable[fd]` and invokes `file->f_op->read(file, ...)`, dispatching to `ext4_file_read`, `nfs_file_read`, `proc_read`, etc.
- **D is false:** Each independent `open()` call creates its own **`file`** object with its own independent offset and mode.

**Note:** Easy mnemonic for VFS persistence: **S-I = Stored/In-disk** (`superblock`, `inode`); **D-F = Dynamic/RAM-only** (`dentry`, `file`).

---

### 27. [Select ALL That Apply] 09 File Systems & Implementation / *Practice*

In an acyclic-graph directory structure supporting shared files, which statements about **file links and deletion** are **true**?

- **[✓] A.** With a shared file, only one actual file exists on disk, so updates by one user are immediately visible to others
- **[✓] B.** Deleting the original file leaves any remaining soft (symbolic) links as dangling pointers
- **[✓] C.** With hard links, the underlying file and its data blocks are removed only when its reference count (`st_nlink`) reaches 0
- **[ ] D.** Deleting a symbolic link always deletes the target file's data blocks

**Answer:** `A,B,C`

**Explanation:**

- **A is true:** Sharing avoids duplication — one underlying file means changes are immediately visible through all links.
- **B is true:** A **soft (symbolic) link** stores a pathname pointer; deleting the target leaves a **dangling pointer** (detected only upon resolution).
- **C is true:** A **hard (nonsymbolic) link** points directly to the inode and increments its reference count (`st_nlink`); the file is deleted only when the count reaches `0`.
- **D is false:** Deleting a symbolic link only removes the link entry itself, leaving the target file untouched.

**Note:** Contrast deletion: Delete target → **Soft link = dangling pointer**; **Hard link = data stays alive until `st_nlink == 0`**.

---

### 28. [Select ALL That Apply] 09 File Systems & Implementation / *Practice*

Which of the following statements about memory-mapped files (`mmap` and `msync`) are **true**?

- **[✓] A.** A file must be opened with `open()` to obtain a valid file descriptor before calling `mmap()` for file-backed mapping
- **[✓] B.** `MAP_PRIVATE` modifications are not written back to the underlying file and this mode is commonly used by program loaders and dynamic linkers
- **[✓] C.** `msync()` with `MS_SYNC` blocks until all modified pages have been written to disk
- **[✓] D.** `mmap()` eliminates the extra copy between the kernel buffer cache and a user-space buffer that occurs in `read()`/`write()`

**Answer:** `A,B,C,D`

**Explanation:** **All four statements are true:**

- **A:** File-backed `mmap()` requires a valid `fd` from `open()` first.
- **B:** `MAP_PRIVATE` isolates writes via copy-on-write; it is used by program loaders and shared-library dynamic linkers.
- **C:** `MS_SYNC` is synchronous (blocks until disk writes finish), whereas `MS_ASYNC` schedules disk writes for later.
- **D:** Conventional `read/write` requires two transfers (`Disk → Kernel Buffer → User Buffer`); `mmap()` maps the kernel buffer directly, eliminating the second transfer.

**Note:** Two standard uses of `MAP_PRIVATE` are the **program loader** and the **dynamic linker** (shared libraries).

---

### 29. [Calculation] 09 File Systems & Implementation / *Practice*

A Unix-like file system uses a **combined indexed allocation** scheme where each inode contains **12 direct pointers**, **1 single-indirect pointer**, **1 double-indirect pointer**, and **1 triple-indirect pointer**.

Assume a **block size of 2 KB (2048 bytes)** and a **pointer size of 4 bytes**.

**1.** How many pointers fit in one index block (*k*)?
**2.** What is the **maximum file size** supported by this file system? (Show breakdown by pointer level.)

**Answer:** **1.** *k* = **`512`** pointers/block.
**2.** Direct: `24 KB` + Single: `1 MB` + Double: `512 MB` + Triple: `256 GB` = **`256 GB + 512 MB + 1 MB + 24 KB` (≈ `256.5 GB`)**.

**Explanation:** **1. Pointers per index block (*k*):**
`k = 2048 B / 4 B = <b>512</b> = 2<sup>9</sup>` pointers/block. Block size = `2 KB = 2<sup>11</sup> B`.

**2. Level-by-Level Breakdown:**

- **Direct:** `12` blocks × `2 KB` = **`24 KB`**
- **Single indirect:** `512` (`2<sup>9</sup>`) blocks × `2 KB` = `2<sup>20</sup> B` = **`1 MB`**
- **Double indirect:** `512<sup>2</sup> = 262,144` (`2<sup>18</sup>`) blocks × `2 KB` = `2<sup>29</sup> B` = **`512 MB`**
- **Triple indirect:** `512<sup>3</sup> = 134,217,728` (`2<sup>27</sup>`) blocks × `2 KB` = `2<sup>38</sup> B` = **`256 GB`**

**Total max blocks** = `12 + 512 + 262,144 + 134,217,728 = <b>134,480,396</b>` blocks.
**Max file size** = **`256 GB + 512 MB + 1 MB + 24 KB ≈ 256.5 GB`**.

**Note:** Compute with powers of 2 to avoid arithmetic errors. Halving the block size from `4 KB` to `2 KB` halves *k* (`1024 → 512`) and reduces the triple-indirect term by a factor of **16** (`2<sup>3</sup> × 2 = 16`: `4 TB → 256 GB`).

---

### 30. [Calculation] 09 File Systems & Implementation / *Practice*

A **1 TB (`2<sup>40</sup>` bytes)** disk uses **4 KB (`2<sup>12</sup>` bytes)** blocks and tracks free space with a **bit vector (bitmap)**. How many **MB** does the bit vector occupy?

**Answer:** **`32 MB`** (`2<sup>28</sup>` blocks → `2<sup>25</sup>` bytes).

**Explanation:** **Step 1 — Total Disk Blocks:**
`num_blocks = 2<sup>40</sup> B / 2<sup>12</sup> B = 2<sup>28</sup>` blocks.

**Step 2 — Bit Vector Size (1 bit per block):**
`2<sup>28</sup> bits / 8 bits/byte = 2<sup>28</sup> / 2<sup>3</sup> = 2<sup>25</sup> bytes = 2<sup>5</sup> × 2<sup>20</sup> bytes = <b>32 MB</b>`.

**Note:** Do not forget the bit-to-byte division by `8`: omitting it yields `256 MB` instead of `32 MB`.

---

### 31. [Calculation] 09 File Systems & Implementation / *Practice*

A file system uses **linked allocation** with **1 KB (`1024 B`)** blocks and **4-byte** block pointers, allocated in **clusters of 4 blocks**.

**1.** What is the pointer space overhead ratio (and percentage)?
**2.** What is the main downside of allocating multi-block clusters?

**Answer:** **1.** Pointer overhead = **`4 / 4096 = 1/1024 ≈ 0.0977%`**.
**2.** Main downside: **increases internal fragmentation**.

**Explanation:** **1. Cluster Pointer Overhead:**
Cluster size = `4 × 1024 B = 4096 B`. Storing 1 next-cluster pointer (`4 B`) per cluster gives:
`4 / 4096 = 1 / 1024 ≈ <b>0.0977%</b>` (4× lower than single-block linked allocation at `4 / 1024 ≈ 0.39%`).

**2. Trade-off:** Larger allocation units mean more unused bytes remain in the final cluster of each file, which **increases internal fragmentation**.

**Note:** Linked allocation has **no external fragmentation**, but grouping blocks into clusters to shrink pointer overhead directly **increases internal fragmentation**.

---

### 32. [Short Answer] 09 File Systems & Implementation / *Practice*

Consider the following `ls -l` output:

```c
drwxr-x--x 2 alice dev 4096 Oct 12 10:00 project
-rwx--x--- 1 alice dev  512 Oct 12 10:01 run.sh
```

**1.** Which entry is a directory, and how can you tell?
**2.** What are the equivalent 3-digit octal `chmod` values for `project` and `run.sh`?
**3.** Can user `bob` (in group `dev`, not `alice`) execute `run.sh`? Can `bob` read `run.sh`?

**Answer:** **1.** `project` (starts with `d`).
**2.** `project = 751`; `run.sh = 710`.
**3.** `bob` gets group permissions (`--x`): **Yes** execute, **No** read.

**Explanation:**

- **`project`** is a directory because its leading file-type character is `'d'` (`'-'` denotes a regular file).
- **Octal permissions:**
• `project`: `rwx` (4+2+1=7), `r-x` (4+0+1=5), `--x` (0+0+1=1) → **`751`**.
• `run.sh`: `rwx` (7), `--x` (1), `---` (0) → **`710`**.
- `bob` is not the owner (`alice`) but belongs to group `dev`, so group permissions (`--x`) apply: **Yes**, `bob` can execute `run.sh`; **No**, `bob` cannot read it.

**Note:** When parsing `ls -l` output, always separate the leading file-type character (`d` or `-`) before grouping the remaining nine permission bits into three triples (owner, group, others).

---

### 33. [Code Output] 09 File Systems & Implementation / *Practice*

Examine the C snippet below:

```c
int fd1 = open("log.txt", O_RDWR | O_CREAT, 0640);
int fd2 = open("log.txt", O_RDONLY);
write(fd1, "OS", 2);
close(fd1);
```

**1.** What Unix permission string (`rwx...`) does mode `0640` request?
**2.** After line 2 executes (assuming no other process has `log.txt` open), how many entries exist for `log.txt` in the **per-process open-file table** vs. the **system-wide open-file table**, and what is the system-wide **open/reference count**?
**3.** After `close(fd1)` on line 4, is the system-wide open-file table entry removed? Why or why not?

**Answer:** **1.** `rw-r-----`.
**2.** Per-process: **2 entries** (`fd1`, `fd2`); System-wide: **1 entry** with **ref count = 2**.
**3.** **No** — ref count drops from `2` to `1`; the system-wide entry is flushed & removed only when ref count reaches `0`.

**Explanation:**

- **Mode `0640`:** Owner `6 = rw-`, Group `4 = r--`, Others `0 = ---` → **`rw-r-----`** (leading `0` marks an octal literal in C).
- **After two `open()` calls:**
• **Per-process open-file table:** **2 entries** (`fd1` with `O_RDWR` and its own offset; `fd2` with `O_RDONLY` and its own offset).
• **System-wide open-file table:** **1 entry** (holding `log.txt`'s cached FCB/inode) with **reference/open count = 2**.
- **After `close(fd1)`:** **No.** Closing `fd1` removes `fd1` from the per-process table and decrements the system-wide open count from `2` to `1`. Metadata is flushed to disk and the system-wide entry is removed **only when the open count reaches `0`** (after `close(fd2)`).

**Note:** Even within the **same process**, calling `open()` twice on the same path creates **two** separate per-process table entries (with independent offsets and access modes) pointing to **one** system-wide entry with `ref_count = 2`.

---

### 34. [Code Output] 09 File Systems & Implementation / *Practice*

Consider the following C snippet operating on an existing 4 KB file `data.bin` initially filled with `'A'`:

```c
int fd = open("data.bin", O_RDWR);
char *p = mmap(NULL, 4096, PROT_READ | PROT_WRITE, MAP_PRIVATE, fd, 0);
p[0] = 'Z';
```

**1.** After `p[0] = 'Z'`, will another process reading `data.bin` see `'Z'` or `'A'`? Will `'Z'` be written back to disk?
**2.** What flag must replace `MAP_PRIVATE` so two processes share the same physical pages and propagate updates to the file?
**3.** Even with that flag, why might a program call `msync(p, 4096, MS_SYNC)` instead of `MS_ASYNC`?

**Answer:** **1.** Another process sees **`'A'`**; `'Z'` is **not** written to disk (copy-on-write private mapping).
**2.** **`MAP_SHARED`**.
**3.** `MAP_SHARED` does not guarantee *when* writes reach disk; `MS_SYNC` **blocks** until all dirty pages are written to disk, whereas `MS_ASYNC` defers disk writes.

**Explanation:**

- **With `MAP_PRIVATE`:** Another process still sees **`'A'`**, and **`'Z'` is never propagated back to `data.bin` on disk**. The write triggers a private copy-on-write page visible only to the modifying process.
- **Shared Mapping:** Replace `MAP_PRIVATE` with **`MAP_SHARED`** so processes share the same physical memory pages and modifications propagate through to the file.
- **`MS_SYNC` vs. `MS_ASYNC`:** `MAP_SHARED` makes no guarantee about *when* modified pages are flushed to disk. Calling `msync(p, 4096, MS_SYNC)` **blocks until all modified pages are written to disk** (ensuring durability), whereas `MS_ASYNC` merely makes changes visible to other processes and schedules the disk write for a later time.

**Note:** Even when `open()` uses `O_RDWR` and `mmap()` passes `PROT_WRITE`, specifying `MAP_PRIVATE` still prevents modifications from ever reaching the underlying file.

---

### 35. [Reasoning] 09 File Systems & Implementation / *Practice*

Trace the exact kernel steps and table updates performed during file **`open()`**, **`read()`**, and **`close()`** across the **per-process open-file table**, **system-wide open-file table**, and **on-disk structures**.

Specifically state **when** updated file metadata is flushed back to disk.

**Answer:** **`open()`:** Check system-wide table; on miss, search directory & copy on-disk FCB in; add per-process entry, increment open count, return `fd`.
**`read(fd)`:** Index per-process table → follow pointer to cached FCB in system-wide table.
**`close(fd)`:** Remove per-process entry, decrement open count; **at count `0`**, flush updated metadata to disk & remove system-wide entry.

**Explanation:**

- **`open(filename, ...)`:** The logical file system searches the in-memory **system-wide open-file table**. If already open by another process, it simply increments the open/reference count; otherwise, it searches the directory structure (cache or on-disk) and copies the file's on-disk **FCB/inode** into the system-wide table. It then creates a **per-process open-file table** entry (recording initial offset, access rights, and pointer to the system-wide entry) and returns the integer **file descriptor (`fd`)**.
- **`read(fd, ...)`:** Uses `fd` to index the per-process table, obtains the current offset and pointer to the cached FCB in the system-wide table, and locates data blocks without repeating a directory search.
- **`close(fd)`:** Removes the entry from the per-process table and **decrements** the open count in the system-wide table. **When the open count reaches `0`**, any updated file metadata is **flushed back to disk** and the system-wide table entry is removed.

**Note:** Metadata is flushed back to disk and the system-wide open-file table entry is removed **only when the system-wide open count drops to `0`**, not necessarily on the first `close()` if another descriptor or process still holds the file open.

---

### 36. [Formula & Concept] 09 File Systems & Implementation / *Core Concept*

**Linux FHS — Core System Directories:** State the exact role and key examples for each of the 5 most tested Linux directories:
`/bin`, `/sbin`, `/dev`, `/etc`, and `/proc`.

**Answer:** `/bin`: essential user binaries | `/sbin`: root-only maintenance binaries | `/dev`: hardware device special files | `/etc`: system-wide configs (`fstab, passwd`) | `/proc`: kernel & process virtual FS.

**Explanation:**

| Directory | Purpose | Examples |
| --- | --- | --- |
| `/bin` | Essential user executables | `login, bash, cp, mv, rm, ln, tar, vi, dd, df, mount` |
| `/sbin` | Essential maintenance programs executable only by root | `fsck, fdisk, mkfs, shutdown, init` |
| `/dev` | Special files representing hardware devices | `/dev/hda1, /dev/ttyS0, /dev/mouse, /dev/loop2` |
| `/etc` | System-wide configuration files | `passwd, shadow, fstab, hosts` |
| `/proc` | Virtual file system provided by kernel exposing kernel & process info | `/proc/cpuinfo, /proc/` |

**Note:** Do not mix up **`/dev`** (special files representing hardware devices) with **`/proc`** (kernel/process virtual filesystem), or **`/bin`** (user binaries) with **`/sbin`** (root-only binaries).

---

### 37. [Formula & Concept] 09 File Systems & Implementation / *Core Concept*

**Linux FHS — User & Variable Directories:** State the exact role of `/home`, `/root`, `/usr`, `/tmp`, and `/var`.

**Answer:** `/home`: regular user home dirs | `/root`: root user's home dir | `/usr`: user programs & files (mini `/`) | `/tmp`: brief temporary files (deletable anytime) | `/var`: more structured varying data (logs, spools).

**Explanation:**

| Directory | Purpose | Examples |
| --- | --- | --- |
| `/home` | Home directories for regular users | `/home/alice` |
| `/root` | Home directory for the root (superuser) account | `/root` |
| `/usr` | User programs & files — structured as a mini version of `/` | `/usr/bin, /usr/sbin` |
| `/tmp` | Brief temporary files that can be deleted anytime | Temporary scratch files |
| `/var` | Constantly varying but more structured data | System logs, print/mail spools |

**Note:** Root's home directory is **`/root`** (not `/home/root`), and **`/tmp`** holds short-lived deletable files whereas **`/var`** holds more structured varying data.

---

### 38. [Formula & Concept] 09 File Systems & Implementation / *Core Concept*

**Linux VFS Reference:** Name the **4 core VFS objects** (what each represents, cardinality, and on-disk vs. in-memory persistence) and trace how **`struct file_operations`** dispatches `read(fd, ...)`.

**Answer:** **On-disk counterparts:** `superblock` (1/mount), `inode` (1/file object, no filename).
**In-memory only:** `dentry` (`name→inode`, 1/path component), `file` (open handle w/ offset & mode, 1/`open()`).
**Dispatch:** `read(fd, ...) → file = fdtable[fd] → file->f_op->read(file, ...)`.

**Explanation:**

| VFS Object | Represents | Cardinality | Persistence |
| --- | --- | --- | --- |
| `superblock` | Mounted filesystem (global metadata) | One per mount | Has on-disk counterpart |
| `inode` | File metadata + block map (no filename) | One per file object | Has on-disk counterpart |
| `dentry` | `name → inode` link (hard link); builds path tree | One per path component | In-memory only |
| `file` | Open file handle held by process (offset, mode) | One per `open()` call | In-memory only |

**VFS Dispatch:** Each concrete filesystem registers a `file_system_type` and populates **`struct file_operations`** (`.read`, `.write`, `.open`, `.llseek`) — e.g., `ext4_file_read`, `nfs_file_read`, `proc_read`. Calling `read(fd, ...)` looks up `file = fdtable[fd]` and calls `file->f_op->read(file, ...)`, enabling *"everything is a file"* (ext4, NFS, `/proc`, `/dev`, pipes, sockets).

**Note:** Do not conflate `inode` with `dentry` or `file`: `inode` and `superblock` have on-disk counterparts, whereas `dentry` (pathname mapping) and `file` (per-`open()` handle and offset) exist strictly in memory.

---

### 39. [Formula & Concept] 09 File Systems & Implementation / *Core Concept*

**Unix Combined Inode Formula:** State the exact formula for pointers per index block (*k*), maximum data blocks, and maximum file size in a Unix inode (12 direct + single + double + triple indirect), and fill in the standard **4 KB block / 4 B pointer** table.

**Answer:** `k = block_size / pointer_size`; `Max blocks = 12 + k + k<sup>2</sup> + k<sup>3</sup>`; `Max size = Max blocks × block_size`.
For **4 KB / 4 B** (`k = 1024`): Direct = **`48 KB`**, Single = **`4 MB`**, Double = **`4 GB`**, Triple ≈ **`4 TB`** → Total ≈ **`4 TB`**.

**Explanation:** **Core Formulas:**

- Pointers per index block: `k = block_size / pointer_size`
- Max data blocks: `12 + k + k<sup>2</sup> + k<sup>3</sup>`
- Max file size: `(12 + k + k<sup>2</sup> + k<sup>3</sup>) × block_size`

| Pointer Class | Blocks Reached | Size (4 KB block, 4 B ptr → `k = 1024`) |
| --- | --- | --- |
| 12 Direct | `12` | `12 × 4 KB = 48 KB` (no index block needed) |
| 1 Single Indirect | `k = 1,024` (`2^(10)`) | `2^(10) × 2^(12) B = 4 MB` |
| 1 Double Indirect | `k^(2) = 1,048,576` (`2^(20)`) | `2^(20) × 2^(12) B = 4 GB` |
| 1 Triple Indirect | `k^(3) = 1,073,741,824` (`2^(30)`) | `2^(30) × 2^(12) B = 4 TB` |

**Total Max File Size** = `4 TB + 4 GB + 4 MB + 48 KB ≈ <b>4 TB</b>`.

**Note:** Unix uses this combined scheme so that **small files (≤ 48 KB)** use only direct pointers inside the inode — avoiding the 100% index-block waste of pure indexed allocation — while triple-indirect pointers still scale to terabytes.

---

### 40. [Formula & Concept] 09 File Systems & Implementation / *Core Concept*

List the **6 layers of the Layered File System Structure** from top to bottom and state the responsibility of each layer.

**Answer:** **1. Application Programs** → **2. Logical FS** (metadata, dir, FCB) → **3. File-Organization Module** (logical→physical + free-space manager) → **4. Basic FS** (generic driver cmds, buffers/caches, I/O sched) → **5. I/O Control** (device drivers + interrupt handlers) → **6. Devices**.

**Explanation:**

- **Application Programs:** Issue file-level operations (`open`, `read`, `write`).
- **Logical File System:** Manages metadata — directory structure and File Control Blocks (FCB: ownership, permissions, location).
- **File-Organization Module:** Translates logical block addresses to physical disk blocks and includes the **free-space manager**.
- **Basic File System:** Issues generic commands to device drivers, manages **memory buffers and caches**, and performs **I/O scheduling**.
- **I/O Control:** Contains **device drivers** (translate high-level commands to controller instructions) and **interrupt handlers**.
- **Devices:** Physical storage hardware.

**Note:** Do not transpose the middle two layers: the **File-Organization Module** handles logical-to-physical mapping and free-space tracking, whereas the **Basic File System** manages buffers/caches and I/O scheduling.

---

### 41. [Formula & Concept] 09 File Systems & Implementation / *Core Concept*

Describe the **3 steps of Disk Logical Formatting & Mounting** (including `MBR`/`GPT` tools, **LVM layers `PV → VG → LV`**, `mkfs`, `mount`, and `/etc/fstab`).

**Answer:** **1. Partitioning:** MBR/GPT table (`lsblk`, `fdisk`/`parted`).
**2. Volume Creation & LVM:** **PV** (`pvcreate`) → **VG** (`vgcreate`) → **LV** (`lvcreate`) for resizing, spanning disks, snapshots.
**3. Logical Formatting & Mounting:** `mkfs` creates FS; `mount` attaches to a mount point (boot config in `/etc/fstab`).

**Explanation:**

- **Disk Partitioning:** Divides one physical disk into independent regions recorded in an **MBR** or **GPT** partition table at the start of the disk (inspect with `lsblk`; edit with `fdisk`, `parted`, or `gdisk`). Separates OS/data/swap or supports dual-boot.
- **Volume Creation & LVM (Logical Volume Manager):** Decouples volumes from fixed partitions so filesystems can be **resized without repartitioning**, **span multiple physical disks**, and take **snapshots**. Built bottom-up in three layers: **PV (Physical Volume)** via `pvcreate` → **VG (Volume Group)** via `vgcreate` → **LV (Logical Volume)** via `lvcreate`.
- **Logical Formatting & Mounting:** `mkfs` writes initial filesystem structures onto a volume; `mount` logically attaches it to a **mount point** in the root directory tree (configured at boot in **`/etc/fstab`**; extends to network filesystems such as **NFS**).

**Note:** Remember the bottom-up LVM build order (**PV → VG → LV**) and that `mkfs` formats the **LV** before `mount` attaches it.

---

### 42. [Formula & Concept] 09 File Systems & Implementation / *Core Concept*

**Comparison Table:** Compare the **3 File Allocation Methods** (**Contiguous, Linked, Indexed**) across access support, external fragmentation, file growth, and key drawbacks.

**Answer:** **Contiguous:** seq + direct (fastest reads), **external frag (needs compaction)**, fixed size.
**Linked:** **seq-only**, no external frag, grows, pointer overhead (clusters increase internal frag), fragile.
**Indexed:** **random/direct**, no external frag, grows, index-block overhead (Unix combined avoids small-file waste).

**Explanation:**

| Allocation Method | Access | External Frag? | Can Grow? | Key Drawbacks |
| --- | --- | --- | --- | --- |
| Contiguous (`start, len`) | Seq & Direct (fastest reads) | Yes (needs compaction; First/Best/Worst Fit) | Hard (size needed a priori) | External fragmentation & hard to grow |
| Linked (`first, last`) | Sequential only (O(N) seeks for direct) | No | Yes | Pointer overhead (clusters increase internal frag); fragile if 1 pointer corrupts |
| Indexed (per-file index block) | Random / Direct | No | Yes (linked, multi-level, or Unix combined) | Index-block overhead (100% for a 1-block file unless combined direct ptrs) |

**Note:** Keep fragmentation causes sharp: **Contiguous → external fragmentation (compaction)**; **Linked with clusters → internal fragmentation**; **Pure Indexed → small-file index-block overhead**.

---

### 43. [Formula & Concept] 09 File Systems & Implementation / *Core Concept*

Compare the **3 Free-Space Management methods** (**Bitmap / Bit Vector**, **Linked List**, and **Counting**) and state which free-space structure is used by **`ext4`**, **`XFS`**, and **`ZFS`**.

**Answer:** **Bitmap:** 1 bit/block (`1`=free, `0`=allocated), fast contiguous search, `num_blocks / 8` B.
**Linked List:** chains all free blocks; efficient when OS only needs 1 free block.
**Counting:** stores `(first_free_addr, contiguous_count)` pairs.
**Real FS:** `ext2/3/4` = Bitmap | `XFS` = B+ tree | `ZFS` = Log structure.

**Explanation:**

- **Bitmap / Bit Vector:** 1 bit per disk block (**`1` = free, `0` = allocated**). Simple and fast for finding the first free block or contiguous runs of free blocks; size = `num_blocks / 8` bytes.
- **Linked List:** Links all free blocks together; efficient when the OS only needs to allocate a single free block at a time (no contiguous search needed).
- **Counting:** Exploits the fact that contiguous blocks are often allocated or freed together by storing `(first_free_block_addr, count)` pairs — compact for contiguous free runs.
- **Real-World File Systems:** **`ext2 / ext3 / ext4`** → Bitmap; **`XFS`** → B+ tree; **`ZFS`** → Log structure.

**Note:** Verify the bit-vector polarity carefully: in this course's convention, **`1` means free** and **`0` means allocated**.

---

### 44. [Formula & Concept] 09 File Systems & Implementation / *Core Concept*

Summarize (1) the **UNIX file model**, (2) **C `stdio` functions vs. POSIX file syscalls**, and (3) **File Locks (Shared vs. Exclusive)**.

**Answer:** **1. UNIX model:** all files are **streams of bytes**.
**2. `stdio` vs. POSIX:** `stdio` (`fopen/fclose`, `putc/getc`, `fputs/fgets`, `fprintf/fscanf`) adds user-space buffering atop POSIX syscalls (`open/close/read/write`).
**3. File Locks:** **Shared lock** (multiple concurrent readers) vs. **Exclusive lock** (1 writer at a time).

**Explanation:**

- **UNIX Byte-Stream Model:** UNIX defines every file simply as an unstructured **stream of bytes** (though executables still carry a recognized format so the OS can locate the first instruction).
- **`stdio` vs. POSIX I/O:** `stdio` wraps POSIX syscalls (`open`, `close`, `read`, `write`) with user-space buffering via `FILE *` streams: `fopen/fclose`, character (`getc/putc`), string (`fgets/fputs`), and formatted (`fscanf/fprintf`).
- **File Locks (Readers–Writers analogy):** A **shared lock** allows multiple processes to hold the lock concurrently (readers); an **exclusive lock** permits only one process to hold the lock at a time (writer).

**Note:** Keep `stdio` read/write pairs straight: character = `getc/putc`, string = `fgets/fputs`, formatted = `fscanf/fprintf`; raw POSIX syscalls are `open/read/write/close`.

---

### 45. [Formula & Concept] 09 File Systems & Implementation / *Core Concept*

Compare the **4 Directory Organizations** (**Single-Level, Two-Level, Tree-Structured, Acyclic-Graph**), and give the **relative path** from `/spell/mail/prog` to `/spell/mail/exp`.

**Answer:** **1. Single-Level:** flat, collisions, poor search.
**2. Two-Level:** MFD → per-user UFD, isolates users, no grouping/sharing.
**3. Tree-Structured:** subdirectories, 1 bit marks dir (`d`) vs. file (`-`), absolute/relative paths; `/spell/mail/prog → /spell/mail/exp` = **`../exp`**.
**4. Acyclic-Graph:** supports **shared files/dirs** via hard or symbolic links (used by Linux).

**Explanation:**

- **Single-Level Directory:** All files for all users sit in one directory — simple, but **not scalable**, slow multi-user search, and causes **name collisions**.
- **Two-Level Directory:** A **Master File Directory (MFD)** points to per-user **User File Directories (UFD)** (e.g., `/usr1/file0`, `/usr2/file0`). Isolates users and speeds up search, but lacks grouping and sharing.
- **Tree-Structured Directory:** Supports arbitrary subdirectories, a current working directory (`cd`), and a **1-bit flag** distinguishing directories (`d`) from files (`-`). Supports absolute paths (from `/`) and relative paths (from cwd): moving from `/spell/mail/prog` to `/spell/mail/exp` goes up one parent level (`..`) to `/spell/mail` then into `exp` → **`../exp`**.
- **Acyclic-Graph Directory:** Supports **shared files and subdirectories** via hard links (inode reference count) or symbolic links (pathname pointer). Only one actual file exists on disk, so updates are immediately visible to all sharing users.

**Note:** Tree-structured directories allow subdirectories and relative paths, but **only Acyclic-Graph directories support file sharing**.

---

### 46. [Formula & Concept] 09 File Systems & Implementation / *Core Concept*

Identify the key fields of **`struct stat`** (`<sys/stat.h>`) and distinguish **`df` vs. `du`** (plus key Linux directory syscalls).

**Answer:** **`struct stat`:** `st_dev` (device), `st_ino` (inode #), `st_mode` (perms), `st_nlink` (hard-link count), `st_uid/st_gid`, `st_size` (logical bytes), `st_blocks` (allocated 512 B units), `st_atime/st_mtime/st_ctime`.
**`df` vs. `du`:** `df` = mounted **File System** usage; `du` = individual **file/directory** space usage.

**Explanation:**

- **Key `struct stat` Fields (`<sys/stat.h>`):** `st_dev` (device ID), `st_ino` (inode number), `st_mode` (file type + permissions), `st_nlink` (hard-link reference count), `st_uid` / `st_gid` (owner/group IDs), `st_size` (logical size in bytes), `st_blksize` (preferred I/O block size), `st_blocks` (allocated `512 B` units), and `st_atime` / `st_mtime` / `st_ctime` (access, modification, status-change timestamps).
- **`df` vs. `du` (and CLI):** **`df`** reports mounted **file system** disk space usage; **`du`** estimates individual **file or directory** disk usage; `ln` creates links; `rmdir` removes an empty directory.
- **Directory Syscalls:** `getcwd()`, `chdir()`, `mkdir()`, `rmdir()` (`<unistd.h>`); `opendir()`, `readdir()`, `closedir()` (`<dirent.h>`).

**Note:** In `struct stat`, `st_size` is the file's **logical byte count**, whereas `st_blocks × 512` gives its **allocated disk usage** (including internal fragmentation).

---

### 47. [Calculation] 09 File Systems & Implementation / *Practice*

Inspect the Linux `stat` output below:

```c
File: mmap_huge
Size: 9176           Blocks: 24           IO Block: 4096   regular file
Inode: 3932743       Links: 1
Access: (0775/-rwxrwxr-x)
```

**1.** What is the file's **actual data size** in bytes?
**2.** What is its **allocated disk usage** in bytes, and how many bytes of internal fragmentation occur?

**Answer:** Actual size = **`9,176 B`**; Disk usage = **`12,288 B`** (`24 × 512 B = 3 × 4 KB` blocks); Internal fragmentation = **`3,112 B`**.

**Explanation:**

- **Actual size (`st_size`):** `9,176` bytes.
- **Disk usage:** Linux `stat` always reports `Blocks` (`st_blocks`) in **512-byte units**, regardless of filesystem block size: `24 × 512 = 12,288 bytes` (which equals `⌈9176 / 4096⌉ = 3` filesystem blocks of `4,096 B` each).
- **Internal fragmentation:** `12,288 − 9,176 = 3,112 bytes` wasted in the last `4 KB` block.

**Note:** Do not multiply `Blocks` (`24`) by `IO Block` (`4096`). Unix `st_blocks` is always measured in `512`-byte units (`24 × 512 = 12,288 B = 3 × 4,096 B`).

---

### 48. [Short Answer] 09 File Systems & Implementation / *Core Concept*

Trace the **4 steps** the Logical File System performs to **create a new file** (`create()`), from allocating metadata to persisting the new entry on disk.

**Answer:** **1.** Allocate a new **FCB (inode)** → **2.** Read the target **directory structure** into memory → **3.** Update the directory with the new **file name and FCB/inode** → **4.** Write the updated **directory structure back to disk**.

**Explanation:**

- **Allocate a new FCB (inode):** The logical file system allocates a fresh File Control Block to store the new file's metadata and future block pointers.
- **Read directory into memory:** The appropriate parent directory structure is read from secondary storage into main memory.
- **Update directory entry:** The new file's human-readable **name** and its **FCB/inode reference** are inserted into the in-memory directory.
- **Write directory back to disk:** The modified directory structure is written back to secondary storage so the new file persists.

**Note:** Contrast `create()` with `open()`: `create()` allocates a new FCB and **modifies and writes back the on-disk directory**, whereas `open()` copies an existing FCB into the in-memory **system-wide open-file table** and returns a file descriptor.

---

### 49. [Calculation] 09 File Systems & Implementation / *Practice*

A file system uses **indexed allocation** on a 32-block disk (blocks `0–31`). The directory entry for file `jeep` points to **index block `19`**, whose entries (in order) are:

```c
Index block 19: [ 9, 16, 1, 10, 25, -1, -1, -1 ]
```

**1.** Which **physical disk block** must be retrieved for the **4th logical block** of file `jeep`?
**2.** How many **data blocks** and how many **total disk blocks** (including metadata) are currently allocated to `jeep`?

**Answer:** **1.** Physical block **`10`** (4th entry / 0-based index `3`).
**2.** **`5` data blocks** (`9, 16, 1, 10, 25`) + `1` index block (`19`) = **`6` total disk blocks**.

**Explanation:** **1. Random-Access Block Lookup:**

| Logical Block (1-based) | Index Offset (0-based) | Physical Block |
| --- | --- | --- |
| 1st block | 0 | `9` |
| 2nd block | 1 | `16` |
| 3rd block | 2 | `1` |
| 4th block | 3 | `10` |
| 5th block | 4 | `25` |
| 6th–8th | 5–7 | `-1` (unused) |

Because the index block is directly indexed by logical block offset, the **4th block** is located in *O*(1) time at **physical block `10`** (no sequential traversal needed).

**2. Block Count:** Five valid pointers (`9, 16, 1, 10, 25`) represent **5 data blocks**, plus **index block `19`** itself = **6 total disk blocks**.

**Note:** Watch 1-based vs. 0-based indexing: the **4th block** corresponds to index offset `3` (physical block `10`), not offset `4` (block `25`). Also count the index block itself when computing total allocated disk blocks.

---

### 50. [Short Answer] 09 File Systems & Implementation / *Practice*

A file system tracks free blocks with a **bit vector (bitmap)** where **`1` = free** and **`0` = allocated** (0-based block indexing).

Given the 16-bit prefix `0011110011111100` (blocks `0–15`), list all **free blocks** and all **allocated blocks**.

**Answer:** Free blocks: **`2, 3, 4, 5, 8, 9, 10, 11, 12, 13`**; Allocated blocks: **`0, 1, 6, 7, 14, 15`**.

**Explanation:** **Bit-by-Bit Decoding (`0011110011111100`):**

```c
Index:  0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15
Bit:    0  0  1  1  1  1  0  0  1  1  1  1  1  1  0  0
```

- **Free blocks (`bit = 1`):** **`2, 3, 4, 5, 8, 9, 10, 11, 12, 13`** (10 free blocks).
- **Allocated blocks (`bit = 0`):** **`0, 1, 6, 7, 14, 15`** (6 allocated blocks).

**Note:** Always verify both the bit convention (here **`1 = free, 0 = allocated`**) and **0-based indexing**: in `0011...`, the first free block is block `2` (not `3`).

---

### 51. [Single Choice] 09 File Systems & Implementation / *Practice Quiz, Q7*

In a C program on Linux/POSIX, if you need to temporarily work in a different directory, which command should be used?

- **[✓] A.** `chdir()`
- **[ ] B.** `rmdir()`
- **[ ] C.** `mkdir()`
- **[ ] D.** `move()`

**Answer:** `A`

**Explanation:** `chdir(const char *path)` (declared in `<unistd.h>`) changes the calling process's **current working directory** to `path`. By contrast, `mkdir()` creates a directory, `rmdir()` removes an empty directory, and `move()` is not a standard POSIX system call (renaming/moving uses `rename()`).

---

### 52. [Single Choice] 09 File Systems & Implementation / *2024-01, Q19*

Which of the following statements is true for **reading a file**?

- **[ ] A.** Given the file name, the system searches the directory to find its location and keeps a write pointer updated whenever a write occurs.
- **[ ] B.** The system searches the directory for the named file, releases all file space for reuse, and erases the directory entry.
- **[ ] C.** Space in the file system is found for the file and an entry for the new file is created in the directory.
- **[✓] D.** A system call specifies the file name and memory location for the next block; the system locates the entry and maintains a read pointer to the location of the next read.

**Answer:** `D`

**Explanation:** **D** describes **reading a file** (specifying the file and destination memory buffer while advancing the read/current-position pointer). Option **A** describes writing a file, **B** describes deleting a file, and **C** describes creating a file. (In practice, an open-file entry usually keeps a single current-file-position pointer shared by reads and writes.)

**Note:** Read carefully for the operation keyword: write pointer = writing, release space & erase entry = deleting, allocate space & add entry = creating, read pointer = reading.

---

### 53. [Single Choice] 09 File Systems & Implementation / *2024 Sample Exam (Set B)*

In the C `stdio` library, which function reads a **single character** from a file?

- **[✓] A.** `getc`
- **[ ] B.** `fgets`
- **[ ] C.** `fscanf`
- **[ ] D.** `read`

**Answer:** `A`

**Explanation:** In C `stdio`, `getc(FILE *fd)` reads a single character (and `putc` writes one). `fgets()` reads a string/line, `fscanf()` reads formatted data, and `read()` is a lower-level unbuffered POSIX system call rather than a `stdio` function.

**Note:** Match each stdio pair: putc/getc (character), fputs/fgets (string), fprintf/fscanf (formatted data). read()/write() are POSIX syscalls.

---

### 54. [Single Choice] 09 File Systems & Implementation / *2024 Sample Exam (Set B)*

Which file access method is typically used by **database workloads** (reading and writing fixed-length blocks rapidly in any order via relative block number `n`)?

- **[ ] A.** Sequential access
- **[ ] B.** Random access
- **[✓] C.** Direct access
- **[ ] D.** Non-sequential access

**Answer:** `C`

**Explanation:** **Direct access** treats a file as a sequence of fixed-length logical blocks addressed by block number (`read(n)` / `write(n)` rather than `read_next()` / `write_next()`), allowing rapid access in no particular order. Databases are the classic workload for direct access.

**Note:** The course terminology defines two main file access methods: Sequential Access and Direct Access (prefer 'Direct access' over informal 'random access').

---

### 55. [Single Choice] 09 File Systems & Implementation / *2024 Sample Exam (Set B)*

In an **acyclic-graph directory** structure, which shared-file implementation strategy needs to maintain a **file-reference list (or reference count)** to decide when to delete the file?

- **[ ] A.** Symbolic link
- **[ ] B.** Direct link
- **[✓] C.** Hard link
- **[ ] D.** Soft link

**Answer:** `C`

**Explanation:** A **hard (nonsymbolic) link** points directly to the underlying file/inode and maintains a file-reference list (or link count); the file and its data blocks are removed only when the reference count drops to `0`. A **soft (symbolic) link** stores a pathname pointer and does not keep a reference count, so deleting the original leaves dangling links.

**Note:** Symbolic link and soft link are synonyms; neither maintains a reference list/count, only hard links do.

---

### 56. [Single Choice] 09 File Systems & Implementation / *2024 Sample Exam (Set B)*

In the Linux File System Hierarchy, which directory stores most programs and files **directly relating to users** of the system?

- **[ ] A.** `/proc`
- **[ ] B.** `/sbin`
- **[ ] C.** `/etc`
- **[✓] D.** `/usr`

**Answer:** `D`

**Explanation:** `/usr` stores most programs and files directly relating to users of the system and acts as a mini version of `/` (containing `/usr/bin`, `/usr/sbin`, `/usr/spool`, etc.). By contrast, `/proc` is a virtual filesystem for kernel/process info, `/sbin` holds root-only maintenance programs, and `/etc` holds system configuration files.

**Note:** Do not confuse /usr (user programs and files, mini /) with /home (individual user home directories) or /sbin (root maintenance binaries).

---
