// CHAPTER 1: OS INTRODUCTION, PROCESSES & IPC
= Chapter 1: OS Introduction, Processes & IPC

#chapter-intro[
  How an operating system mediates between software and hardware, turns static programs into isolated running processes, and lets those processes communicate safely.
]

== 1.1 Why an Operating System Exists

A raw computer provides a CPU, memory chips, and peripheral devices, but no convenient way for multiple programs to share them safely. An *operating system (OS)* sits as an intermediary between user software and physical hardware. The one program that runs continuously from boot until shutdown is the *kernel*; everything else on the machine is either a *system program* (such as shells, loaders, debuggers, and background daemons) or an *application program* (such as browsers, compilers, and databases).

Every design choice in an OS serves three fundamental goals:

- *Isolation:* Multiple programs execute on one machine without interfering with each other. If a user program crashes or enters an infinite loop, the fault remains contained to that program.
- *Convenience:* Applications interact with clean abstractions such as files, sockets, and virtual memory rather than raw disk sectors and hardware registers.
- *Efficiency:* Expensive hardware resources remain productively utilized instead of sitting idle while slow devices respond.

To meet these goals, the OS plays two complementary roles. As a *resource allocator*, it mediates competing demands for CPU time, RAM, storage, and network bandwidth so usage stays efficient and fair. As a *controller*, it supervises program execution to prevent accidental errors or deliberate misuse of the hardware.

=== Multiprogramming vs. Multitasking

Early batch computers ran one job from start to finish, leaving the CPU idle whenever that job waited for slow tape or disk I/O. *Multiprogramming* solved this waste by holding several jobs in main memory simultaneously: the instant the running job blocks on I/O, the OS switches the CPU to another ready job. Its primary objective is *CPU efficiency*.

*Multitasking* (also called *timeslicing*) extends multiprogramming for interactive use. Instead of waiting for a job to block voluntarily, the OS rapidly switches the CPU among ready jobs on short time slices via CPU scheduling. Each user perceives continuous, responsive progress even when many programs share a single processor.

== 1.2 Kernel Subsystems, I/O Services & Architecture

A general-purpose kernel coordinates five core areas: process management, memory management, storage and file systems, device control and I/O, and protection and security. Understanding where the boundaries lie between these subsystems clarifies how hardware requests flow through the machine.

=== Device Drivers, Controllers & Kernel I/O Services

Hardware devices vary enormously in speed, protocols, and electrical interfaces. The OS hides this complexity by splitting device handling across a software layer and a hardware layer:

- *Device driver (software):* Kernel code that presents a uniform interface to the rest of the OS and translates generic operations such as `read()` or `write()` into device-specific controller commands.
- *Device controller (hardware):* Electronic circuitry attached to the physical device that accepts commands from the driver, operates the hardware, and notifies the CPU of completion by raising an interrupt.

Above the drivers, the kernel I/O subsystem provides four core services: *I/O scheduling* (ordering requests, such as disk accesses, for better performance), *buffering and caching* (bridging speed mismatches between CPU, memory, and peripherals), *error handling* (recovering from or reporting device failures, buffer overflows, and faulty pages), and *I/O protection* (forcing all I/O through system calls while guarding memory-mapped device regions and I/O ports through memory management).

#note(title: "Kernel I/O Services vs. Process Management")[
  Context switching is *not* a kernel I/O service. Although an I/O wait often triggers a switch to another runnable process, saving and restoring CPU state belongs to process and CPU management rather than the I/O subsystem.
]

=== Kernel Architectures

Operating systems differ in how much functionality runs directly inside privileged kernel space versus unprivileged user space. Placing services in kernel space eliminates cross-boundary messaging overhead, whereas isolating services in user space limits the blast radius of a buggy driver.

#table(
  columns: (1.05fr, 1.9fr, 1.55fr, 1.4fr),
  table.header([Architecture], [What Runs in Kernel Space], [Primary Trade-off], [Examples]),
  [Monolithic], [Everything: scheduling, memory, file systems, drivers, networking], [Fast internal calls, but one bad driver can panic the entire system], [Linux, UNIX],
  [Microkernel], [Minimal core: address spaces, threads, and IPC; services run in user space], [Strong fault isolation, but every service request incurs IPC overhead], [Minix3, QNX],
  [Modular], [Core kernel plus loadable kernel modules (LKMs) inserted at runtime], [Extensible without rebooting, but *no fault isolation is gained*], [Linux LKMs, Solaris],
  [Hybrid], [Microkernel-style core wrapped in monolithic kernel layers], [Balances modularity with direct kernel performance], [macOS, Windows NT],
)

Linux is both *monolithic and modular*. Administrators can inspect loaded modules at runtime with `lsmod` and add or remove drivers without rebooting, yet once loaded, a kernel module executes in the same privileged address space as the rest of the kernel and enjoys no fault isolation.

=== Virtualization vs. Containers

Modern computing often decouples software environments from physical machines using two distinct layers of isolation. *Virtualization* follows a "one machine, many OSes" model: a *hypervisor* multiplexes physical hardware across multiple complete virtual machines, each booting its own independent guest OS kernel. Hardware extensions such as *Intel VT-x* and *AMD-V* make this trapping and multiplexing fast enough for cloud infrastructure.

*Containers* follow a "one OS, many isolated worlds" model. Rather than booting separate kernels, containerized processes share a *single host Linux kernel* while remaining isolated through two kernel primitives: *namespaces* control what a process can see (its own PID tree, file system mount points, and network interfaces), and *cgroups* (control groups) control what resources it may consume (CPU shares, memory caps, and I/O bandwidth). Because containers avoid duplicating entire kernels, they start in milliseconds with minimal memory overhead.

== 1.3 Dual-Mode Operation, System Calls & Hardware Transitions

If an arbitrary application could overwrite kernel memory or disable the timer, isolation would collapse immediately. Modern CPUs prevent this with *dual-mode operation*, enforced in hardware by a *mode bit*: user mode sets the mode bit to `1`, and kernel mode sets it to `0`. Privileged instructions — such as modifying page tables, halting the CPU, or configuring I/O controllers — are permitted only when the mode bit is `0`. User code can never clear the mode bit directly.

When a user program needs a kernel service (process control, file or device manipulation, information maintenance, communication, or protection), it invokes a *system call*. Most programmers do not invoke raw system calls directly; instead, they call a standard *API* such as the *POSIX API* (for example, `read()`, `open()`, or `printf()` in `libc`), which handles calling conventions and wraps the underlying system call. On Linux, the `strace` utility traces every system call a program makes at runtime.

Once a user program holds the CPU, there are exactly three hardware mechanisms through which the kernel regains control:

#table(
  columns: (1.05fr, 1.05fr, 2.9fr),
  table.header([Mechanism], [Timing], [Cause and Examples]),
  [Interrupt], [Asynchronous], [External hardware event independent of the current instruction: timer tick, disk I/O completion, keyboard press],
  [Trap], [Synchronous], [Intentional transfer into the kernel executed by the program itself, primarily the `syscall` instruction],
  [Fault], [Synchronous], [Unintentional error or exception triggered by the currently executing instruction: page fault, divide-by-zero, invalid memory access],
)

When a hardware interrupt arrives, the CPU finishes its current instruction, uses the interrupt number to index the *interrupt vector table*, flips the mode bit to `0` (kernel mode), and jumps to the registered kernel handler. Once the handler completes, the kernel restores the interrupted state and executes a privileged return instruction that resets the mode bit to `1` and resumes user code. System calls follow a parallel path initiated synchronously by the `syscall` instruction.

== 1.4 Processes, Memory Layout & Process States

A *program* is a passive executable file stored on disk. A *process* is an active entity in memory — a program in execution, complete with its current instruction pointer, register contents, open files, and memory mappings. Launching the same executable twice creates two separate processes with independent state.

=== Process Memory Layout

The OS organizes each process's virtual address space into four primary sections arranged from low memory addresses to high memory addresses:

#fig-process-memory()

#table(
  columns: (1.1fr, 1.0fr, 2.9fr),
  table.header([Section], [Position], [Contents & Growth]),
  [Text], [Low memory], [Compiled executable instructions, typically mapped read-only so a program cannot corrupt its own code],
  [Data], [Above Text], [Global and static variables: explicitly initialized values reside in the initialized data section, while uninitialized globals reside in the uninitialized data section],
  [Heap], [Above Data], [Dynamically allocated memory at runtime; grows upward (requested via `malloc()` and released via `free()`)],
  [Stack], [High memory], [Temporary data storage when invoking functions (local variables, parameters, return addresses); grows downward. Because the stack has a strict size limit (typically *8 MB* by default on Linux), excessive recursion or oversized local arrays quickly exhaust it and cause a *stack overflow* — allocate large data structures on the heap instead],
)

#note(title: "Stack vs. Heap Allocation Semantics")[
  Strictly speaking, the *Heap* is defined as dynamically allocated memory at runtime (explicitly requested and freed by the program), whereas the *Stack* is temporary data storage for function invocations. Because the runtime automatically pushes and pops stack frames as functions are called and return, discussions of memory sections that grow and shrink dynamically at runtime sometimes include the *Stack* alongside the *Heap*, in contrast to the fixed-size Text and Data sections.
]

Understanding the lifetime difference between the stack and the heap prevents a classic C programming defect. Each function call pushes a new *stack frame* onto the stack and pops that frame the instant the function returns. Returning the address of a local variable hands the caller a *dangling pointer* pointing into reclaimed stack memory that subsequent function calls will silently overwrite. Allocating the object on the heap with `malloc()` solves the problem because heap allocations persist across function returns until the program explicitly calls `free()`.

=== The Process Control Block (PCB)

To pause one process and seamlessly resume it later, the kernel maintains a *Process Control Block (PCB)* for every process. A PCB records the process state, program counter, saved CPU registers, PID, parent and child pointers, scheduling parameters, memory-management mappings, and open file descriptors.

In Linux, the PCB is implemented as `struct task_struct` (defined in `<include/linux/sched.h>`). The kernel links all active `task_struct` instances together in a *circular doubly linked list* called the *task list*, allowing the kernel to traverse, insert, and remove processes cleanly.

=== Five Process States and Transitions

#block(sticky: true)[As a process runs, it moves through five discrete lifecycle states:]

#fig-process-states()

1. *New:* The process is being created and its PCB and address space are being initialized.
2. *Ready:* The process has everything it needs to execute and is waiting in the ready queue to be assigned a CPU core by the scheduler.
3. *Running:* The process's instructions are actively executing on a CPU core.
4. *Waiting:* The process is blocked in a wait queue until an external event occurs, such as disk I/O completion or arrival of a signal.
5. *Terminated:* The process has finished execution and awaits resource cleanup.

The exact transitions link these states tightly: a *New* process is *admitted* to *Ready*; *scheduler dispatch* moves a process from *Ready* to *Running*; a timer *interrupt* preempts a *Running* process back to *Ready*; an *I/O or event wait* moves it from *Running* to *Waiting*; *I/O or event completion* wakes it from *Waiting* back to *Ready*; and calling *exit* moves it from *Running* to *Terminated*. Notice the crucial distinction between *Ready* and *Waiting*: a *Ready* process could run immediately if a CPU core became available, whereas a *Waiting* process cannot run even on an idle CPU until its blocking event completes.

== 1.5 Process Lifecycle & Context Switching

UNIX and Linux separate process creation from loading a new program, giving programs clean composability for shells, pipelines, and servers.

=== Creation, Replacement & Termination

Calling `fork()` creates a new child process with a unique PID (`getpid()` returns the caller's own PID; `getppid()` returns its parent's PID). Because `fork()` duplicates the calling execution context, it is *called once and returns twice*: it returns `0` inside the child, the child's positive PID inside the parent, and `-1` on error. Both processes resume execution at the instruction immediately following `fork()`, and their subsequent scheduling order is nondeterministic unless explicitly coordinated.

Copying every byte of a large parent's memory during `fork()` would be prohibitively slow — especially when the child immediately replaces itself with another program. Linux therefore uses *Copy-on-Write (CoW)*: `fork()` copies the parent's *page tables* upfront and marks shared pages read-only, while copying *zero physical data pages* initially. Only when either the parent or the child attempts to write to a shared page does the kernel trap the write, allocate a private physical copy of that single page, and update the writer's page table.

For finer control over what is shared between parent and child (such as sharing virtual memory or file tables when building threads or containers), Linux provides `clone()`, which uses a separate stack and begins child execution at a caller-specified function `fn`.

To run a different program, a process invokes a member of the `exec()` family. Rather than creating a new process, `exec()` *replaces the current process's memory image* (text, data, heap, and stack) with the new executable while keeping the *exact same PID*. When a process finishes, it calls `exit()` to release its memory and open files and pass an exit status to its parent. The parent calls `wait()` to block until any child terminates and reap its exit status: when a parent has multiple children, `wait()` returns whichever child terminates *first* (completion order, not creation order), whereas `waitpid()` allows waiting for a specific child.

#note(title: "Zombie vs. Orphan Processes")[
  A *zombie* is a child process that has already terminated, but whose parent has not yet called `wait()`. Its memory and files are freed, yet it still occupies a single process-table entry so its PID and exit status remain readable until reaped. An *orphan* is a still-running child whose parent exited first without waiting. The kernel automatically re-parents every orphan to `init` / `systemd` (PID 1) — never to the grandparent — so PID 1 can eventually call `wait()` and prevent permanent zombies.
]

=== Context Switching & CPU Utilization

When the scheduler switches the CPU from one process to another, the kernel performs a *context switch*: it saves the outgoing process's CPU registers and state into its PCB, loads the incoming process's saved state from its PCB, and switches the active virtual memory address space.

Context switching carries two distinct costs. The *direct cost* — saving registers, running the scheduler, and loading new registers — takes only a few microseconds. The *indirect cost*, which is usually much larger, arises because the incoming process resumes with a *cold CPU cache* and a *cold TLB* (Translation Lookaside Buffer), triggering bursts of slow main-memory misses until its working set warms back up. Systems reduce this overhead through hardware support for state saving and by avoiding excessively short scheduling quanta.

#formula("CPU Utilization")[
  $ "CPU Utilization" = "Time CPU is busy" / "Total elapsed time" $
  Overlapping one process's I/O wait with another process's computation dramatically raises utilization. For example, running three processes (A, B, C) sequentially while waiting on I/O achieves #box[$15 slash 25 = 60"%"$], whereas multiprogramming interleaves them so the same 15 ms of CPU work finishes in 16 ms total, reaching #box[$15 slash 16 = 93.75"%"$].
]

#block(sticky: true)[Let us trace a classic `fork()` program to see return values, nondeterministic scheduling, Copy-on-Write, and exponential process growth in action.]

#example("Tracing fork(), Copy-on-Write, wait(), and Process Counts", breakable: true)[
  Consider the following C fragment running in a parent process with PID `100` (assuming the child receives PID `101`):

  ```c
  int x = 10;
  printf("A: pid=%d\n", getpid());
  pid_t pid = fork();
  if (pid == 0) {
      x = 20;
      printf("B: child=%d, ret=%d, x=%d\n", getpid(), pid, x);
  } else {
      printf("C: parent=%d, ret=%d, x=%d\n", getpid(), pid, x);
      wait(NULL);
  }
  printf("D: pid=%d\n", getpid());
  ```

  1. *Before `fork()`:* Only the parent exists, so `A: pid=100` is always printed first.
  2. *Copy-on-Write on `x = 20`:* After `fork()`, both processes initially share the physical page containing `x`. When the child writes `x = 20`, CoW copies that page privately for the child; the parent still sees `x = 10`.
  3. *Ordering:* Lines `B` and `C` have *nondeterministic* relative order because the scheduler may run either process first. However, because the parent blocks on `wait(NULL)` before reaching line `D`, #box[`D: pid=101`] is guaranteed to print *before* #box[`D: pid=100`].
  4. *Exponential process count:* If a program instead calls `fork()` unconditionally $n$ times in a row (with no `if` guards), each existing process doubles at every call. After $n$ calls, there are $2^n$ total processes running ($1$ original parent plus $2^n - 1$ newly created children). For $n = 3$ consecutive `fork()` calls, $2^3 = 8$ processes exist in total.
]

== 1.6 Inter-Process Communication (IPC)

Because processes live in isolated virtual address spaces, cooperating processes require explicit kernel mechanisms to exchange data. Every IPC facility falls under one of two foundational models: *shared memory* (processes map a common region of RAM into their address spaces) or *message passing* (processes ask the kernel to copy data between them via system calls).

*POSIX shared memory* yields the highest data throughput because once the kernel maps the shared region, reads and writes proceed at full RAM speed without kernel intervention. The creator allocates an object with `shm_open()`, sizes it with `ftruncate()`, and maps it via `mmap()` (cleaning up later with `shm_unlink()`). The shared segment resides in the creating process's address space and is attached by peers. Crucially, shared memory provides *no implicit synchronization*: processes must coordinate concurrent reads and writes themselves using locks or semaphores.

*Ordinary pipes* provide a simple unidirectional byte stream between a parent and child on the same machine. Calling `pipe(int fd[2])` returns two file descriptors: `fd[0]` is the *read end* and `fd[1]` is the *write end*. After `fork()`, both parent and child inherit both descriptors, so each side must close the end it does not use. A reader receives `EOF` (`read()` returning `0`) *only* after *every* open write descriptor pointing to that pipe has been closed.

*Named pipes (FIFOs)* remove the parent–child restriction by giving a pipe a path in the file system via `mkfifo()`. Unrelated processes open it using standard `open()`, `read()`, `write()`, and `close()` calls. Like an ordinary pipe, a single FIFO is one-way (bidirectional communication requires two FIFOs) and persists on disk until explicitly unlinked. A FIFO provides two forms of implicit synchronization: `open()` blocks until *both* a reader and a writer have opened the FIFO, and `write()` blocks when the kernel pipe buffer (64 KB by default on Linux) is full, just as `read()` blocks when it is empty.

*POSIX message queues* (`<mqueue.h>`) exchange discrete, *structured* messages rather than raw byte streams. Processes use `mq_open()`, `mq_send()`, `mq_receive()`, `mq_close()`, and `mq_unlink()`. Each message carries an integer *priority*, and messages remain queued in the kernel until a receiver retrieves them.

#table(
  columns: (1.2fr, 0.95fr, 1.35fr, 1.85fr),
  table.header([Mechanism], [Direction], [Data Model], [Synchronization & Throughput]),
  [Shared Memory], [Bidirectional], [Raw bytes, random access], [*No* implicit synchronization; *highest throughput*],
  [Ordinary Pipe], [One-way], [Byte stream (parent–child)], [Implicit: blocks when buffer full or empty; lower throughput],
  [Named Pipe (FIFO)], [One-way per FIFO], [Byte stream (any processes)], [Same as pipe, plus `open()` blocks until both ends open],
  [POSIX Msg Queue], [One-way per queue], [Structured, prioritized], [Implicit queuing and blocking; lower throughput],
)

#block(sticky: true)[The subtle rule about closing unused pipe descriptors is one of the most common sources of hangs in systems code.]

#example("Ordinary Pipe Bug: Missing close(fd[1]) Hang and Zombie", breakable: true)[
  #block(sticky: true)[Suppose a child writes a greeting into an ordinary pipe while the parent reads until `EOF`, but the parent forgets to close its inherited copy of the write end `fd[1]`:]

  ```c
  int fd[2];
  pipe(fd);
  if (fork() == 0) {
      close(fd[0]);                  /* child closes unused read end */
      write(fd[1], "hi\n", 3);
      close(fd[1]);                  /* child closes its write end */
      _exit(0);
  }
  /* BUG: parent omitted close(fd[1]); */
  char buf[64];
  ssize_t n;
  while ((n = read(fd[0], buf, sizeof buf)) > 0)
      write(STDOUT_FILENO, buf, n);
  close(fd[0]);
  wait(NULL);
  ```

  1. *What prints:* The child writes `"hi\n"`, closes its own `fd[1]`, and exits. The parent's first `read(fd[0], ...)` succeeds, returns `3`, and writes `"hi\n"` to standard output.
  2. *Why the parent hangs:* On the second iteration of the `while` loop, the pipe buffer is empty, so the kernel checks whether any process still holds an open write descriptor to the pipe. Because the *parent itself* never closed `fd[1]`, the kernel assumes more data might still be written, never delivers `EOF` (`read()` never returns `0`), and blocks the parent permanently.
  3. *Side effect on the child:* Because the parent is stuck inside `read()`, it never reaches `wait(NULL)`. The terminated child therefore remains a *zombie* in the process table until the parent is killed. Adding `close(fd[1]);` right after `fork()` in the parent fixes both bugs cleanly.
]

// CHAPTER 2: THREADS & CONCURRENCY
= Chapter 2: Threads & Concurrency

#chapter-intro[
  How multiple threads of execution share one process's resources to achieve responsiveness and multicore speedups, along with the subtle behaviors of POSIX threads, signals, and thread-local storage.
]

== 2.1 Why Threads Exist & Shared vs. Private State

Creating a full process with `fork()` requires setting up a new PCB, copying page tables, and duplicating kernel resource descriptors; exchanging data afterward requires explicit IPC. Many applications — such as a web server handling thousands of concurrent connections or a graphical editor redrawing the screen while saving a file — need multiple independent flows of control operating closely on the same data.

A *thread* separates execution from resource ownership. Within a multithreaded application, the *process* remains the unit of resource ownership (holding virtual memory mappings, open files, and a PID), while each *thread* is the basic unit of CPU utilization and scheduling. Threads deliver four key benefits:

- *Economy:* Creating and context-switching between threads in the same process is far cheaper than creating or switching full processes because the virtual address space does not change.
- *Responsiveness:* If one thread blocks on a slow network or disk operation, other threads in the same process keep executing smoothly.
- *Resource sharing:* Threads share their process's memory and open files automatically, avoiding the overhead and complexity of IPC.
- *Scalability:* On multicore hardware, separate threads from a single process can execute simultaneously across different CPU cores.

#note(title: "Why Threads Do Not Provide Isolation")[
  Resource *isolation* is explicitly *not* a benefit of threads. Because every thread inside a process shares the same heap, global variables, and file descriptors, a memory corruption bug or stray pointer write in one thread can immediately corrupt data used by every other thread and crash the entire process.
]

Keeping track of what is shared across a process versus what belongs privately to each thread is the single most important mental model for reasoning about concurrent code.

#table(
  columns: (1.5fr, 3.5fr),
  table.header([Scope], [Components]),
  [Shared across the process], [Text (code) section, initialized and uninitialized data (globals), heap, open files and OS resources, process ID (PID)],
  [Private to each thread], [Thread ID (TID), program counter (PC), CPU register set, private execution stack],
)

Because each thread has its own program counter, register set, and stack, it can execute a different function call chain at its own pace without clobbering another thread's local variables, while still communicating effortlessly through shared heap objects or global variables.

== 2.2 Multithreading Models

Threads can be managed either by a user-space library (*user threads*, invisible to the kernel) or directly by the operating system (*kernel threads*, scheduled directly onto CPU cores). Every threading runtime maps user threads onto kernel threads using one of three architectures:

#table(
  columns: (1.15fr, 1.55fr, 2.3fr),
  table.header([Model], [Mapping], [Key Behavior & Examples]),
  [Many-to-One], [Many user threads $arrow.r$ 1 kernel thread], [Fast user-space switching, but *one blocking system call blocks the entire process* and *no multicore parallelism* is possible (Solaris green threads, GNU portable threads)],
  [One-to-One], [1 user thread $arrow.r$ 1 kernel thread], [True multicore parallelism and non-blocking peers, at the cost of kernel thread overhead (Linux, Windows)],
  [Many-to-Many], [Many user threads $arrow.r$ many kernel threads], [Multiplexes user threads across a bounded pool of kernel threads without blocking the entire process (Windows ThreadFiber)],
)

#note(title: "Why One-to-Many Is Not a Model")[
  Only Many-to-One, One-to-One, and Many-to-Many are valid multithreading models. A "One-to-Many" mapping does not exist: a single sequential user thread represents one stream of instructions and cannot be meaningfully driven simultaneously by multiple independent kernel threads.
]

== 2.3 Concurrency, Parallelism & Amdahl's Law

As single-core clock speeds plateaued, hardware designers turned to packing multiple cores onto each processor chip. Exploiting these cores cleanly requires distinguishing *concurrency* from *parallelism*:

- *Concurrency* means multiple tasks make progress over overlapping time intervals. It is *possible on a single-core CPU* through rapid time-sharing, where the scheduler interleaves tasks so all of them advance.
- *Parallelism* means multiple tasks execute *literally at the same instant*. It strictly requires $N >= 2$ CPU cores.

The logical relationship runs in one direction only: *parallelism implies concurrency, but concurrency does not imply parallelism*. Concurrency without parallelism occurs every day on single-core systems, whereas parallelism without concurrency is impossible.

Parallel workloads typically decompose work in one of two ways. *Data parallelism* partitions subsets of the *same dataset* across cores and runs the *same operation* on every slice (for instance, summing four quarters of a large array simultaneously). *Task parallelism* assigns *distinct operations* to different threads running across cores (for instance, computing `Min()`, `Max()`, `Avg()`, and `Sum()` concurrently on shared input data).

Adding more cores rarely speeds up a program linearly because almost every real application contains a strictly sequential portion — such as initialization, file parsing, or critical sections — that cannot be parallelized. *Amdahl's Law* quantifies this ceiling.

#formula("Amdahl's Law")[
  For an application with serial fraction $S$ ($0 <= S <= 1$), parallelizable fraction $1 - S$, and $N$ processor cores:
  $ "Speedup"(N) <= 1 / (S + (1 - S) / N) $
  Taking the limit as $N arrow.r infinity$, the parallel term $(1 - S) slash N$ vanishes, leaving an absolute ceiling determined solely by the serial fraction:
  $ lim_(N arrow.r infinity) "Speedup"(N) = 1 / S $
]

The practical takeaway is profound: once the parallel portion has been divided across enough cores, further hardware investment yields sharply diminishing returns unless you reduce $S$ itself.

#example("Applying Amdahl's Law")[
  Suppose a multithreaded program spends 20% of its runtime in strictly serial code ($S = 0.20$) and the remaining 80% in fully parallelizable work ($1 - S = 0.80$).

  1. *Maximum speedup on 8 cores:* Substitute $S = 0.20$ and $N = 8$:
     $ "Speedup"(8) <= 1 / (0.20 + 0.80 / 8) = 1 / (0.20 + 0.10) = 1 / 0.30 = 10 / 3 approx 3.33"×" $
  2. *Maximum speedup with infinitely many cores ($N arrow.r infinity$):*
     $ lim_(N arrow.r infinity) "Speedup"(N) = 1 / 0.20 = 5"×" $

  Even with 8 cores, speedup reaches only $3.33"×"$, and no amount of additional hardware can ever push speedup past $5"×"$ unless the 20% serial bottleneck is shrunk.
]

== 2.4 Pthreads & Linux Thread Management

*POSIX Threads (Pthreads)* is a portable *specification* rather than a single library implementation; on Linux it is implemented inside standard `libc` (NPTL) using the One-to-One kernel model and linked with #box[`gcc file.c -pthread`]. Every thread within a Linux process shares the same *PID*, while the kernel assigns each thread a unique *Thread ID (TID)* retrievable via `gettid()`. You can inspect individual threads on a running Linux machine using #box[`top -H`], #box[`ps -L`], or by listing #box[`/proc/<pid>/task/`].

=== Core Lifecycle Operations & Resource Cleanup

Four Pthreads primitives govern a thread's lifecycle:

- `pthread_create()` launches a new thread starting at a specified function and stores its opaque handle in a `pthread_t` variable.
- `pthread_exit()` terminates the calling thread and optionally passes back a return pointer.
- `pthread_join()` blocks the caller until the target thread finishes, retrieves its return value, and reclaims its thread resources.
- `pthread_detach()` marks a thread as detached so the runtime automatically reclaims its resources upon termination when no return value is needed.

Every created thread must be either joined via `pthread_join()` or detached via `pthread_detach()`. Neglecting both leaks the thread's metadata structures and stack until the entire parent process exits.

Where you place `pthread_join()` dramatically alters program execution. Calling `pthread_join()` *inside* the creation loop forces the master thread to wait for thread `i` to finish before spawning thread `i + 1`; threads run *strictly sequentially* with zero concurrency. Moving `pthread_join()` into a second loop *after* all threads have been created allows all threads to run *concurrently*. If those concurrent threads update a shared variable such as `value++` (a non-atomic load, add, and store sequence) without mutual exclusion, a *data race* occurs and updates are silently lost.

=== Thread Cancellation & Thread Pools

One thread can request the termination of another with `pthread_cancel()`. The target controls *how* it responds via `pthread_setcanceltype()`:

- *Deferred cancellation (`PTHREAD_CANCEL_DEFERRED`):* Allows the target thread to periodically check whether it should be canceled before terminating.
- *Asynchronous cancellation (`PTHREAD_CANCEL_ASYNCHRONOUS`):* Terminates the target thread immediately upon receiving the cancellation request.

In high-throughput servers, spawning and destroying a fresh thread for every incoming request wastes CPU cycles and risks exhausting system memory under sudden traffic spikes. A *thread pool* solves both problems by pre-creating a fixed number of worker threads that sleep until tasks arrive in a shared queue. Servicing a request becomes faster (reusing an existing thread), and the maximum number of concurrent threads stays strictly bounded.

== 2.5 Multithreading Edge Cases: `fork()`, Signals & TLS

Mixing threads with traditional UNIX process primitives introduces three important subtleties that every systems programmer must anticipate.

=== `fork()` and `exec()` in a Multithreaded Process

Under POSIX, calling `fork()` inside a multithreaded process duplicates *only the thread that called `fork()`*. The newly created child process starts with a single thread, while all other threads vanish from the child's copy of the process (which can leave any mutexes they held permanently locked in the child unless handled carefully). Calling `exec()` works straightforwardly: it replaces the entire process image, terminating *all* threads in the process and starting the new program's single `main()` thread.

=== Synchronous vs. Asynchronous Signals

A *signal* notifies a process that a specific event has occurred and invokes a registered signal handler. Signals fall into two categories:

- *Synchronous signals* are generated directly by a thread's own erroneous execution — for example, `SIGSEGV` (invalid memory reference) or `SIGILL` (illegal instruction) — and are delivered directly to the offending thread.
- *Asynchronous signals* originate from external events — for example, `SIGINT` (pressing #box[`Ctrl-C`]) or `SIGKILL` (unconditional termination).

When an asynchronous signal targets a multithreaded process via `kill(pid, sig)`, the OS may deliver it using one of four policies: to the thread to which the signal applies, to every thread in the process, to certain threads that have not masked it, or to a dedicated signal-handling thread. Threads control which signals they block with `pthread_sigmask()` (the multithreaded counterpart to process-level `sigprocmask()`), and a thread can target a signal at one specific peer using `pthread_kill(thread, sig)`.

=== Thread-Local Storage (TLS)

Sometimes a thread needs data that is *private to that thread* yet *persists across multiple function calls* — something neither global variables (shared by all threads) nor local stack variables (destroyed on function return) can provide. *Thread-Local Storage (TLS)* fills this gap, proving especially valuable inside thread pools where application code does not directly manage thread creation.

In C and C++, declaring a variable with the `__thread` storage specifier instructs the compiler to place it in per-thread `.tdata` (initialized) or `.tbss` (zero-initialized) memory sections. Every thread automatically receives its own independent instance of the variable for its entire lifetime.

#example("Tracing Global Variables, TLS, and pthread_join() Placement", breakable: true)[
  Consider a child process spawned via `fork()` that runs $N = 8$ worker threads sharing a global counter while also keeping a thread-local counter:

  ```c
  int global_cnt = 0;          /* shared across threads in one process */
  __thread int tls_cnt = 0;    /* private per thread; persists across calls */

  void helper(void) { tls_cnt += 5; }

  void *worker(void *arg) {
      global_cnt++;            /* load, add 1, store (not atomic) */
      helper();
      printf("tls=%d\n", tls_cnt);
      pthread_exit(NULL);
  }
  ```

  1. *Thread-Local Storage behavior:* Each worker begins with its own private `tls_cnt = 0`. When `helper()` adds `5`, the updated value persists back in `worker()`, so every thread deterministically prints `tls=5` without interfering with any other thread's `tls_cnt`.
  2. *`pthread_join()` inside the creation loop:* If the child creates thread `i` and immediately calls `pthread_join(tid[i], NULL)` inside the same `for` loop, the 8 threads execute strictly sequentially. No overlap occurs, so `global_cnt` is deterministically `8` in the child.
  3. *`pthread_join()` outside the creation loop:* If the child spawns all 8 threads in one loop and joins them in a second loop, all 8 threads execute `global_cnt++` concurrently without synchronization. Interleaved load–add–store steps cause a *data race* (lost updates), leaving the child's final `global_cnt` nondeterministically between `1` and `8`.
  4. *Parent process value:* In both loop versions, after the parent finishes `wait(NULL)`, the parent's own `global_cnt` remains `0`. Because `fork()` isolated the parent's and child's address spaces via Copy-on-Write, mutations by the child's threads never affect the parent.
]
