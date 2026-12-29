// CHAPTER 3: CPU SCHEDULING
= Chapter 3: CPU Scheduling

#chapter-intro[
  How the operating system decides which ready thread receives a processor core next, balancing hardware throughput against fairness and interactive responsiveness across classic, multiprocessor, and modern Linux schedulers.
]

== 3.1 The CPU–I/O Burst Cycle and Scheduling Decisions

Programs rarely consume the processor in one uninterrupted stretch. Instead, process execution alternates between *CPU bursts* (active computation) and *I/O bursts* (waiting for disk reads, network packets, or terminal input). Empirical workload distributions are heavily skewed toward many brief CPU bursts punctuated by only a few long ones, which is why multiprogramming keeps hardware busy: whenever the running process blocks on I/O, the scheduler immediately hands the core to another ready process.

Every time the scheduler picks a new process, the *dispatcher* performs the actual handoff: it saves the outgoing context, loads the incoming context, switches the CPU back to user mode, and jumps to the restored program counter. The time lost during this handoff is the *dispatch latency*. On Linux, overall context-switch rates appear in `vmstat` (under `cs`), while per-process voluntary and involuntary switch counts are exposed in #box[`/proc/<pid>/status`].

Scheduling decisions arise at four state transitions:

1. A process switches from *Running to Waiting* (for example, issuing a blocking I/O request or calling `wait()`).
2. A process switches from *Running to Ready* (for example, when a hardware timer interrupt expires its time slice).
3. A process switches from *Waiting to Ready* (for example, when a pending I/O operation finishes).
4. A process *terminates*.

Under *non-preemptive* (cooperative) scheduling, the kernel only reassigns the CPU at points 1 and 4, because the current process cannot continue anyway; once a process holds a core, it keeps running until it voluntarily blocks or exits. Under *preemptive* scheduling, the kernel may also reclaim the processor at points 2 and 3 (or upon a newly arrived higher-priority task). All modern general-purpose operating systems use preemptive scheduling so that no single runaway computation can monopolize the machine.

== 3.2 Scheduling Criteria and Metrics

Evaluating a scheduler requires separating system-wide efficiency from individual user experience. From the system's perspective, we want to maximize *CPU utilization* (the fraction of time the processor performs useful work rather than idling) and *throughput* (the number of processes completed per unit of total makespan). From a single process's perspective, we want to minimize three distinct latency metrics.

#formula("Core CPU Scheduling Metrics")[
  $ "Turnaround Time (TAT)" &= T_"completion" - T_"arrival" \
    "Waiting Time (WT)" &= "TAT" - T_"burst" \
    "Response Time (RT)" &= T_"first CPU" - T_"arrival" $
  $ "CPU Utilization" = T_"busy" / T_"total" , quad "Throughput" = N_"completed" / T_"makespan" $
]

Turnaround time captures the entire interval from submission to completion, spanning ready-queue delays, execution, and I/O waits. Waiting time isolates only the time a process sits idle in the ready queue, which is the portion directly controlled by the CPU scheduler. Response time measures how quickly a process first reaches the processor; for interactive applications, fast response time often matters far more than total turnaround time.

== 3.3 Classic Scheduling Algorithms

Classic schedulers illuminate the fundamental tension between simplicity, average waiting time, fairness, and interactive responsiveness. Understanding why each policy breaks down explains how the next one evolved.

=== First-Come, First-Served (FCFS)

FCFS is the simplest non-preemptive policy: ready processes run strictly in arrival order via a FIFO queue. It never starves any job, yet its average waiting time can be strikingly poor. When one long CPU-bound process arrives just ahead of several short interactive jobs, every short job stalls behind it — a phenomenon known as the *convoy effect*.

=== Shortest-Job-First (SJF) and Preemptive SRTF

To eliminate the convoy effect, SJF always dispatches the ready process with the smallest next CPU burst. Its preemptive counterpart, *Shortest-Remaining-Time-First (SRTF)*, interrupts the currently running process whenever a newly arriving job has a strictly shorter remaining burst. Both policies are provably optimal for minimizing average waiting time.

Despite its optimality, SJF faces two practical hurdles. First, a steady stream of short jobs can perpetually postpone a long job, causing *starvation*. Second, the kernel cannot see the future length of an upcoming CPU burst. In practice, systems predict the next burst using *exponential averaging* over past observed bursts.

#formula("Exponential Averaging for Burst Prediction")[
  $ tau_(n+1) = alpha t_n + (1 - alpha) tau_n , quad 0 <= alpha <= 1 $
  Here $t_n$ is the actual length of the $n$-th observed CPU burst, $tau_n$ is the previous prediction, and $alpha$ controls memory decay: values of $alpha$ near $1$ weight recent behavior heavily, whereas values near $0$ smooth over long history.
]

=== Priority Scheduling, Aging, and Priority Inversion

Priority scheduling generalizes SJF by associating an integer priority with each process (conventionally, a smaller integer denotes a higher priority). It can operate preemptively or non-preemptively. Like SJF, strict priority ordering risks *starvation* (indefinite blocking) for low-priority tasks. The standard remedy is *aging*: gradually raising the priority of any process that waits in the ready queue for a long period so it eventually reaches the front.

Priority scheduling with shared locks also introduces *priority inversion*. Suppose a low-priority task $P$ holds a lock $S$ needed by a high-priority task $R$. While $R$ blocks on $S$, a medium-priority task $Q$ that does not need $S$ can preempt $P$, indirectly delaying $R$ indefinitely. The *priority inheritance protocol* resolves this by temporarily elevating $P$ to $R$'s priority until $P$ releases $S$.

In real-time settings, *Rate-Monotonic Scheduling (RMS)* is a static-priority scheme widely used for real-time systems requiring high responsiveness.

#example("Priority Aging to Prevent Starvation")[
  Suppose smaller integers mean higher priority. A background task $A$ arrives at $t = 0$ with priority $10$, while a steady stream of tasks with priority $2$ arrives every $5 "ms"$ and runs for $5 "ms"$ each. Without aging, $A$ never runs and starves indefinitely. If the scheduler applies aging — decreasing a waiting task's priority number by $1$ every $10 "ms"$ waited — then by #box[$t = 80 "ms"$] $A$ reaches priority $2$, and by #box[$t = 90 "ms"$] $A$ reaches priority $1$, running ahead of the next priority-$2$ arrival.
]

=== Round Robin (RR)

Round Robin is built for time-sharing systems where responsiveness and fairness matter most. The ready queue acts as a circular buffer, and each process receives at most one fixed *time quantum* $q$ (typically $10$–$100 "ms"$) before being preempted and moved to the tail of the queue. With $n$ runnable processes, no process waits longer than $(n - 1) q$ between turns, completely preventing starvation.

Choosing $q$ involves a direct trade-off. If $q$ is very large, processes finish within a single slice and Round Robin degenerates into FCFS. If $q$ is very small, the CPU spends an excessive share of time performing context switches rather than executing user code. As a practical rule of thumb, $q$ should be large relative to context-switch time and longer than roughly $80"%"$ of typical CPU bursts.

=== Multilevel Queue and Multilevel Feedback Queue (MLFQ)

Real workloads mix short interactive bursts with long background computations. A *Multilevel Queue (MLQ)* partitions ready processes into separate priority queues — each running its own algorithm, such as short-quantum RR at the top, longer-quantum RR in the middle, and FCFS at the bottom. A *Multilevel Feedback Queue (MLFQ)* allows processes to move dynamically between queues based on observed behavior: a newly arrived job starts in the highest-priority queue; if it consumes its full quantum without blocking, it is demoted to a lower queue with a larger quantum; if it yields early for I/O, it stays responsive near the top; and aging periodically promotes long-waiting jobs upward to prevent starvation. By learning burst lengths empirically, MLFQ approximates SJF without requiring burst-time predictions.

#table(
  columns: (1.25fr, 1.0fr, 1.0fr, 2.15fr),
  table.header([Algorithm], [Preemptive], [Starvation], [Core Strength and Trade-off]),
  [FCFS], [No], [No], [Simplest implementation; suffers from the convoy effect.],
  [SJF / SRTF], [No / Yes], [Yes], [Provably minimum average waiting time; needs burst estimation.],
  [Priority], [Either], [Yes], [Honors task urgency; requires aging and inversion control.],
  [Round Robin], [Yes], [No], [Strong interactive response time; sensitive to quantum $q$.],
  [MLQ / MLFQ], [Yes], [No (with aging)], [Adapts dynamically to mixed workloads; most tuning knobs.],
)

#note(title: "Dynamic vs. Static Priority Naming")[
  Keep the distinction clear between *Priority Scheduling* (which assigns static priorities unless aging is added) and *Multilevel Feedback Queues* (often grouped under Multilevel Queue scheduling), where a process's queue — and therefore its effective priority — changes dynamically over time according to its CPU usage.
]

#block(sticky: true)[To see how these trade-offs translate into concrete numbers, let us trace both SRTF and Round Robin on the same four-process workload.]

#example("SRTF and Round Robin Trace", breakable: true)[
  Consider four processes with arrival times and CPU bursts: $P_1 (0, 8)$, $P_2 (1, 4)$, $P_3 (2, 9)$, and $P_4 (3, 5)$ (total burst $= 26$).

  #block(breakable: false)[
    *1. Preemptive SRTF.* At $t = 0$, $P_1$ starts. At $t = 1$, $P_2$ arrives with burst $4 < 7$ (remaining for $P_1$), preempting $P_1$. While $P_2$ runs, $P_3 (9)$ and $P_4 (5)$ arrive, neither shorter than $P_2$'s remaining time, so $P_2$ finishes at $t = 5$. Next runs $P_4 (5)$ over $[5, 10]$, then $P_1$'s remaining $7$ over $[10, 17]$, and finally $P_3 (9)$ over $[17, 26]$.

    #v(0.25em)
    #align(center)[#vec-gantt((("P1", 0, 1, true), ("P2", 1, 5, false), ("P4", 5, 10, true), ("P1", 10, 17, false), ("P3", 17, 26, true)), total: 26, width: 394pt)]
    #v(0.25em)

    - $P_1$: $"TAT" = 17 - 0 = 17$, $"WT" = 17 - 8 = 9$, $"RT" = 0 - 0 = 0$.
    - $P_2$: $"TAT" = 5 - 1 = 4$, $"WT" = 4 - 4 = 0$, $"RT" = 1 - 1 = 0$.
    - $P_3$: $"TAT" = 26 - 2 = 24$, $"WT" = 24 - 9 = 15$, $"RT" = 17 - 2 = 15$.
    - $P_4$: $"TAT" = 10 - 3 = 7$, $"WT" = 7 - 5 = 2$, $"RT" = 5 - 3 = 2$.
    - Averages: $"ATT" = 52 slash 4 = 13.0$, $"AWT" = 26 slash 4 = 6.5$, $"ART" = 17 slash 4 = 4.25$.
  ]

  #block(breakable: false)[
    *2. Round Robin ($q = 4$).* $P_1$ runs $[0, 4]$ while $P_2, P_3, P_4$ arrive at $t = 1, 2, 3$ and queue ahead of the re-enqueued $P_1$. Each process then takes up to $4$ units in cyclic order:

    #v(0.25em)
    #align(center)[#vec-gantt((("P1", 0, 4, true), ("P2", 4, 8, false), ("P3", 8, 12, true), ("P4", 12, 16, false), ("P1", 16, 20, true), ("P3", 20, 24, false), ("P4", 24, 25, true), ("P3", 25, 26, false)), total: 26, width: 394pt)]
    #v(0.25em)

    - $P_1$: $"TAT" = 20 - 0 = 20$, $"WT" = 20 - 8 = 12$, $"RT" = 0 - 0 = 0$.
    - $P_2$: $"TAT" = 8 - 1 = 7$, $"WT" = 7 - 4 = 3$, $"RT" = 4 - 1 = 3$.
    - $P_3$: $"TAT" = 26 - 2 = 24$, $"WT" = 24 - 9 = 15$, $"RT" = 8 - 2 = 6$.
    - $P_4$: $"TAT" = 25 - 3 = 22$, $"WT" = 22 - 5 = 17$, $"RT" = 12 - 3 = 9$.
    - Averages: $"ATT" = 73 slash 4 = 18.25$, $"AWT" = 47 slash 4 = 11.75$, $"ART" = 18 slash 4 = 4.5$.
  ]

  SRTF cuts average waiting time almost in half ($6.5$ vs. $11.75$), whereas Round Robin trims $P_3$'s worst-case response delay from $15$ down to $6$ without knowing any burst lengths in advance.
]

== 3.4 Multiprocessor and NUMA-Aware Scheduling

Scheduling grows more intricate when multiple processor cores execute simultaneously. Early *asymmetric multiprocessing* assigned all scheduling and kernel decisions to one master processor. Modern systems use *Symmetric Multiprocessing (SMP)*, where every core is self-scheduling, typically drawing from its own private per-core ready queue to avoid lock contention on a single global queue.

For multithreaded programs, the OS also defines a *thread contention scope* determining which threads compete for processor time. Under *Process-Contention Scope (PCS, `PTHREAD_SCOPE_PROCESS`)* — used by Many-to-One and Many-to-Many thread libraries — user-level threads compete for CPU time among threads inside the same process. Under *System-Contention Scope (SCS, `PTHREAD_SCOPE_SYSTEM`)* — used by One-to-One systems — kernel-level threads compete globally across all CPUs on the machine; Linux supports only `SCS`. POSIX programs inspect or configure this scope via `pthread_attr_getscope()` and `pthread_attr_setscope()`.

Private per-core queues create a subtle tension between *processor affinity* and *load balancing*. As a thread runs on a core, its working data populates that core's private L1 and L2 caches. Keeping the thread on the same core preserves a *warm cache*; migrating it elsewhere forces expensive cache misses while data is re-fetched. *Soft affinity* means the OS prefers keeping a thread on its previous core but may migrate it if load becomes skewed, whereas *hard affinity* lets a program restrict itself to an explicit set of CPUs (for example, via `sched_setaffinity()` or `numactl`).

To prevent one core from sitting idle while another has a backlog, SMP schedulers perform *load balancing* across per-core ready queues, migrating waiting tasks from heavily loaded cores to idle or lightly loaded ones whenever the throughput gain outweighs the cost of repopulating a cold cache. On multi-socket *NUMA (Non-Uniform Memory Access)* machines, the scheduler must also be topology-aware, preferring to schedule a thread on the NUMA node that hosts its physical memory so it avoids slower remote accesses across the inter-socket interconnect.

== 3.5 Modern Linux Scheduling: From CFS to EEVDF

From 2007 through 2023, Linux relied on the *Completely Fair Scheduler (CFS)*, which models an ideal processor that gives every runnable task an equal share of CPU weighted by its `nice` value (ranging from `-20` for highest priority and largest CPU share to `+19` for lowest priority and smallest share). Programs inspect or adjust these values via `nice()`, `getpriority()`, and `setpriority()`, with the restriction that only `root` (privileged processes) may pass a negative increment to `nice()` to *raise* priority. CFS tracks each task's weighted execution time as its *virtual runtime* (`vruntime`) and stores runnable `sched_entity` nodes in a *red-black tree*. At every scheduling decision, CFS simply picks the leftmost node — the task with the smallest `vruntime` — charges weighted runtime when it runs, and reinserts it.

While CFS achieves strong long-term fairness, picking purely by smallest `vruntime` gives the scheduler no principled way to distinguish a latency-sensitive task needing a brief burst from a heavy task needing a long slice, forcing CFS to rely on ad-hoc wakeup heuristics. Starting in Linux kernel 6.6, the default scheduler became *EEVDF (Earliest Eligible Virtual Deadline First)*.

EEVDF retains nice-weighted `vruntime` and the red-black tree, but extends CFS to better satisfy requested latency through two conceptual rules:

- *Eligibility:* A task is *eligible* to run when its *lag* is non-negative (`lag >= 0`), meaning it has received no more than its fair share of CPU so far. Tasks that have temporarily run ahead of their share have negative lag and wait until they become eligible again.
- *Earliest Virtual Deadline:* Each task is assigned a *virtual deadline* reflecting its virtual runtime and requested latency. Among all *eligible* tasks, EEVDF selects the one with the *earliest virtual deadline*.

Because latency-sensitive tasks receive earlier virtual deadlines, EEVDF serves them with low latency naturally — without heuristic patches and without violating proportional fairness.

// CHAPTER 4: MAIN MEMORY, PAGING & NUMA
= Chapter 4: Main Memory, Paging & NUMA

#chapter-intro[
  How hardware and the operating system isolate process memory, translate logical addresses into physical frames without external fragmentation, accelerate lookups through multi-level TLBs, and manage modern tiered and NUMA memory hierarchies.
]

== 4.1 Address Binding, Protection, and Logical vs. Physical Memory

A program begins as symbolic variable names and function labels in source code, which must eventually resolve to concrete physical addresses in main memory (typically volatile DDR DRAM). This *address binding* can happen at three distinct stages:

- *Compile time:* If the final memory location is known in advance, the compiler emits absolute code with hardcoded addresses. Moving the program later requires recompilation.
- *Load time:* When the starting address is unknown at compile time, the compiler emits relocatable code; the loader resolves relative offsets to physical addresses when loading the binary into RAM. Moving the program requires reloading.
- *Execution time:* Binding is deferred until the moment each instruction executes, enabling a running process to move between physical memory regions dynamically. All modern general-purpose operating systems use execution-time binding, which requires dedicated translation hardware.

Closely related are linking and loading choices: *static linking* bundles library code directly into the executable binary, whereas *dynamic linking* attaches shared libraries (`.so`) at runtime; *dynamic loading* defers loading an individual routine into memory until it is actually called, saving RAM for unused code paths.

Execution-time binding separates two address spaces. A *logical (virtual) address* is generated by the CPU while executing user instructions; a *physical address* is the actual location presented to the memory controller. Hardware enforces two complementary responsibilities between them: *base (relocation) and limit registers* enforce *address protection* by checking that every user-mode access falls within the process's legal bounds ($"base" <= "addr" < "base" + "limit"$, trapping any out-of-bounds reference to the kernel), while the *Memory Management Unit (MMU)* performs runtime *logical-to-physical address translation*.

#note(title: "Address Protection vs. Address Translation")[
  Keep these two hardware roles cleanly separated. *Base and limit registers* verify legality and isolate processes from one another and from the kernel (*address protection*). The *MMU* maps each logical address produced by the CPU to its physical address in RAM at runtime (*address translation*).
]

== 4.2 Contiguous Allocation and Fragmentation

The earliest memory-management scheme places each process inside a single contiguous region of physical RAM. Under *variable-partition allocation*, free regions form *holes* scattered among active processes; when a process terminates, any adjacent free holes *coalesce* into a single larger hole. When a new allocation request arrives, the OS selects a hole using one of three strategies:

- *First-Fit* allocates the first hole large enough to satisfy the request. Because it stops scanning immediately, it is the fastest strategy to decide.
- *Best-Fit* scans for the smallest hole that still fits the request, minimizing the immediate leftover sliver at the cost of extra search time and tiny unusable fragments.
- *Worst-Fit* allocates the largest available hole, aiming to leave a large reusable remainder; in practice it performs the poorest in storage utilization.

Contiguous variable allocation inevitably suffers from *external fragmentation*: total free memory across the machine is sufficient to satisfy a request, yet it is split into *non-contiguous* holes so no single hole is big enough. Moving all active processes together via *compaction* merges scattered holes into one block, but compaction is expensive and requires execution-time binding. Switching to fixed-size units (such as pages) eliminates external fragmentation completely, but introduces *internal fragmentation* — unused memory trapped *inside* an allocated block whenever a request is not an exact multiple of the unit size.

#table(
  columns: (1.25fr, 2.05fr, 2.05fr),
  table.header([Property], [External Fragmentation], [Internal Fragmentation]),
  [Location], [Free space *between* allocated blocks.], [Unused space *inside* an allocated block.],
  [Cause], [Variable-size contiguous allocation leaving scattered non-contiguous holes.], [Fixed-size allocation units (pages or fixed partitions) larger than needed.],
  [Remedy], [Compaction, or non-contiguous *paging*.], [Smaller unit sizes (unavoidable with paging; averages half a page on the last page).],
)

#formula("Internal Fragmentation Ratio")[
  $ "Internal Fragmentation Ratio" = ("Allocated" - "Requested") / "Allocated" $
  For example, requesting $100 "B"$ inside a fixed $128 "B"$ block wastes #box[$28 slash 128 approx 21.9"%"$] of the allocated memory. Under paging:
  $ "Allocated" = ceil("Requested" "/" "Page Size") times "Page Size" $
]

== 4.3 Paging Hardware and Address Translation

*Paging* solves external fragmentation by allowing a process's physical memory to be non-contiguous. Physical memory is divided into fixed-size blocks called *frames*, and each process's logical address space is divided into equal-size *pages* (typically $4 "KB" = 2^(12) "B"$ on x86-64, or $64 "KB"$ on many ARM servers). Any logical page can map to any free physical frame.

When the page size is $2^n$ bytes and logical addresses are $m$ bits wide, the MMU splits every logical address into two fields without performing arithmetic: the *page number* $p$ occupies the high $m - n$ bits, and the *page offset* $d$ occupies the low $n$ bits. The page number $p$ indexes the process's *page table* to fetch the corresponding *Page Table Entry (PTE)*, which supplies the physical frame number $f$. Concatenating $f$ with the unchanged offset $d$ yields the physical address $f times 2^n + d$.

Each PTE also stores control metadata alongside the frame number: a *valid-invalid (present) bit* indicating whether the page is legally mapped and resident in RAM, *protection bits* controlling read, write, and execute permissions, and reference/dirty tracking bits. Because separate page tables can map logical pages from different processes to the same physical frames, paging naturally supports *shared pages* — for example, shared libraries (`.so`) or shared mappings (`MAP_SHARED`).

Choosing the page size balances two opposing costs. Smaller pages reduce internal fragmentation (on average $0.5 times "page size"$ on a process's final page), but linearly increase the number of pages and therefore the memory consumed by page tables.

== 4.4 The TLB and Effective Access Time

Because page tables reside in main memory, naive paging doubles memory traffic: every instruction fetch or data load requires one memory read for the PTE and a second for the actual byte. To restore speed, CPUs include a *Translation Lookaside Buffer (TLB)* — a small, fast hardware associative cache storing recent #box[$(p arrow.r f)$] translations. On a TLB hit, the MMU obtains the frame number immediately without touching RAM for the page table.

#fig-tlb-paging()

Modern architectures pair TLB caching with selectable page granularities and rich per-entry control attributes. For example, ARMv8-64 supports three translation granularities — $4 "KB"$, $16 "KB"$, and $64 "KB"$ — and Linux exposes the active system page size via the `getpagesize()` system call or the `getconf PAGESIZE` command. Each ARMv8 TLB and page-table entry also carries key attribute bits: `nG` (non-global, tagging user-space mappings per process while marking shared kernel mappings global so context switches do not flush kernel entries), `AF` (Access Flag, recording whether the page has been accessed), `AP` (Access Permissions for read and write control), and `XN` / `PXN` (Execute-Never and Privileged Execute-Never, preventing instruction execution from data pages).

Contemporary processors organize the TLB into a hierarchy — typically a tiny, ultra-fast L1 TLB backed by a larger L2 TLB. Crucially, lookups across levels are *cumulative* (serial): the hardware always probes L1 first ($t_1$); only when L1 misses does it consult L2 (paying $t_1 + t_2$); and only when both L1 and L2 miss does the hardware walk the page table in main memory (paying $t_1 + t_2 + t_"mem"$).

#formula("Two-Level TLB Effective Access Time (Translation Only)")[
  $ "EAT" = h_1 t_1 + (1 - h_1) h_2 (t_1 + t_2) + (1 - h_1)(1 - h_2)(t_1 + t_2 + t_"mem") $
  This expression measures *address translation latency only* (excluding the subsequent data memory access). For rapid mental verification without a calculator, it simplifies algebraically to:
  $ "EAT" = t_1 + (1 - h_1) t_2 + (1 - h_1)(1 - h_2) t_"mem" $
]

Every term in the simplified cross-check has a direct physical reading: you always pay $t_1$, you pay $t_2$ whenever L1 misses, and you pay $t_"mem"$ whenever both L1 and L2 miss.

#example("Cumulative Two-Level TLB Effective Access Time")[
  Suppose a two-level TLB has L1 hit rate $h_1 = 0.98$ with latency $t_1 = 10 "ns"$, L2 hit rate $h_2 = 0.90$ with latency $t_2 = 20 "ns"$, and main-memory page-table access latency $t_"mem" = 100 "ns"$. Compute the effective address-translation time.

  *Step 1 — Evaluate each cumulative outcome:*
  - L1 hit ($98"%"$): $0.98 times 10 = 9.80 "ns"$.
  - L1 miss, L2 hit ($0.02 times 0.90 = 0.018$): $0.018 times (10 + 20) = 0.018 times 30 = 0.54 "ns"$.
  - L1 miss, L2 miss ($0.02 times 0.10 = 0.002$): $0.002 times (10 + 20 + 100) = 0.002 times 130 = 0.26 "ns"$.

  *Step 2 — Sum the weighted latencies:*
  $ "EAT" = 9.80 + 0.54 + 0.26 = 10.60 "ns" $

  *Step 3 — No-calculator cross-check:*
  $ "EAT" = 10 + (0.02)(20) + (0.02)(0.10)(100) = 10 + 0.40 + 0.20 = 10.60 "ns" $
]

== 4.5 Page Table Structures for Large Address Spaces

A single flat (one-level) page table breaks down quickly on modern architectures. Even on a 32-bit machine with $4 "KB"$ ($2^(12) "B"$) pages and $4 "B"$ PTEs, a flat table holds $2^(20)$ entries requiring $4 "MB"$ of contiguous RAM per process; on a 64-bit machine, a flat table would exceed the capacity of any physical memory ever built. Three structural designs tame this growth.

*Hierarchical (multi-level) page tables* page the page table itself into a tree whose leaves fit inside individual physical frames. Any region of the virtual address space that a process does not use requires no lower-level tables at all. To split an $m$-bit virtual address with page size $2^n$ bytes and PTE size $2^e$ bytes, follow one exact rule:

1. Assign the low $n$ bits to the page offset $d$.
2. Each page table fits in one frame and therefore holds $2^n slash 2^e = 2^(n - e)$ entries, giving each *inner level* exactly $n - e$ index bits.
3. Assign any remaining high bits to the *outer (top) level*.

For example, ARMv8-64 with 48-bit virtual addresses, $4 "KB"$ ($2^(12) "B"$) pages, and 8-byte ($2^3 "B"$) PTEs assigns #box[$n = 12$] bits to the offset and $12 - 3 = 9$ bits to each of four levels (`9 + 9 + 9 + 9 + 12 = 48` bits).

*Hashed page tables* are well suited to sparse 64-bit address spaces: the virtual page number hashes into a bucket containing a linked list of `(VPN, PFN, next)` entries (or *clustered* entries covering several contiguous pages per node), avoiding deep multi-level page walks.

*Inverted page tables* flip the design entirely: the system maintains *one* global table containing one entry `<PID, VPN>` per *physical frame*. This reduces page-table memory so it scales only with physical RAM rather than the sum of all virtual address spaces, at the cost of having to search the table by `<PID, VPN>` on lookup.

#table(
  columns: (1.1fr, 0.95fr, 1.5fr, 1.8fr),
  table.header([Structure], [Scope], [Memory Footprint], [Trade-off]),
  [Hierarchical], [Per process], [Scales with *used* virtual space.], [Simple hardware walk; more memory accesses per TLB miss.],
  [Hashed], [Per process], [Scales with resident/used pages.], [Shorter lookups on sparse 64-bit spaces; collision chains.],
  [Inverted], [System-wide], [Fixed; scales only with *physical RAM*.], [Minimal table size; requires searching the table on lookup.],
)

#example("Multi-Level Bit Split and Physical Address Translation")[
  *Part A — Deriving address splits.*
  - *32-bit two-level paging* ($4 "KB"$ page $= 2^(12) "B"$, $4 "B"$ PTE $= 2^2 "B"$): offset width $n = 12$; entries per inner table $= 2^(12 - 2) = 2^(10)$ $arrow.r$ $p_2 = 10$ bits; remaining outer index $p_1 = 32 - 12 - 10 = 10$ bits (`10 | 10 | 12`).
  - *ARMv8 48-bit four-level paging* ($4 "KB"$ page $= 2^(12) "B"$, $8 "B"$ PTE $= 2^3 "B"$): offset width $n = 12$; entries per level $= 2^(12 - 3) = 2^9$ $arrow.r$ four levels of $9$ bits each (`9 | 9 | 9 | 9 | 12`).

  *Part B — Concrete 32-bit translation.* Translate logical address `0x0040301A` under the `10 | 10 | 12` split. Writing the address in binary and grouping into `10 | 10 | 12` bits:

  ```text
  0x0040301A = 0000000001 | 0000000011 | 000000011010
                 p1 = 1        p2 = 3      d = 0x01A
  ```

  1. Index entry $p_1 = 1$ in the outer page directory to locate the inner page table.
  2. Index entry $p_2 = 3$ in that inner page table; suppose it is valid and holds frame number #box[$f = "0x02F"$].
  3. Concatenate $f$ with the unchanged offset $d = "0x01A"$:
     $ "Physical Address" = "0x02F" times 2^(12) + "0x01A" = "0x02F01A" $
]

== 4.6 Tiered Memory, NUMA, and Memory Allocators

Modern server memory is no longer a single flat pool of uniform DRAM. Instead, operating systems manage both *vertical tiers* of differing hardware media and *horizontal NUMA domains* spread across processor sockets.

*Tiered memory* spans four major layers: *High-Bandwidth Memory (HBM)* stacks DRAM dies on-package for terabyte-per-second bandwidth at smaller capacities ($10$s of GB); standard *DRAM* provides balanced latency and hundreds of gigabytes of main capacity; *CXL memory* (`CXL.mem` over PCIe) enables cache-coherent memory expansion and pooling into the terabyte range at higher latency ($approx 200$–$400 "ns"$); and byte-addressable *Non-Volatile Memory (NVM)* offers terabytes of persistent storage directly accessible via load/store instructions, though with slower writes and higher latency. Operating systems manage these tiers by *promoting* hot pages up to faster tiers and *demoting* cold pages down to CXL or NVM rather than immediately swapping them out to disk.

#table(
  columns: (1.5fr, 1.1fr, 1.15fr, 0.95fr, 0.85fr),
  table.header([Memory Tier], [Latency], [Peak Bandwidth], [Capacity], [Persistent?]),
  [HBM], [$approx 80$–$100 "ns"$], [$> 1 "TB/s"$], [10s of GB], [No],
  [DRAM], [$approx 80$–$100 "ns"$], [$> 100 "GB/s"$], [100s of GB], [No],
  [CXL memory], [$approx 200$–$400 "ns"$], [Low], [TBs], [No],
  [Persistent Memory (NVM)], [$approx 300 "ns"$], [Medium], [TBs], [Yes],
)

Across sockets, *NUMA* means a core accesses memory attached to its local node rapidly, while accessing a remote node crosses an interconnect at higher latency. Running #box[`numactl -H`] displays the machine's NUMA topology, where HBM or CXL/NVM memory expansion pools appear as *CPU-less NUMA nodes* (memory domains with no attached processor cores). Linux's default placement rule is the *First-Touch policy*: calling `malloc()` only reserves virtual addresses, and the physical frame is allocated lazily on the NUMA node of the thread that *first faults or writes* that page. Consequently, initializing a shared array on a single master thread places all of its pages on one node, even if worker threads across other nodes later process it. When workloads shift dynamically, *AutoNUMA balancing* (controlled via #box[`/proc/sys/kernel/numa_balancing`]) periodically unmaps pages to trigger lightweight NUMA hint page faults, observing which cores repeatedly touch remote memory and migrating pages closer to the computing node. Programmers can also override placement explicitly via #box[`numactl --membind`], #box[`numactl --interleave`] (which spreads pages across nodes for higher aggregate bandwidth), `mbind()`, or `set_mempolicy()`.

Inside the kernel itself, physical frames and small kernel data structures are managed by a two-layer allocator stack:

- *Buddy System:* Manages contiguous physical frames in power-of-two block sizes ($4 "KB", 8 "KB", 16 "KB", dots$). To satisfy a request, it repeatedly splits a larger block into two equal *buddies* until reaching the smallest power of two at least as large as the request. When blocks are freed, adjacent free buddies *coalesce* immediately back into larger regions. Its weakness is *internal fragmentation* — a $13 "KB"$ request consumes a $16 "KB"$ block.
- *SLAB Allocator:* Built on top of the Buddy System, SLAB eliminates internal fragmentation for frequent kernel objects (`task_struct`, inodes, file descriptors) by maintaining a dedicated *cache* of pre-initialized objects for each object type. Each cache holds slabs in three states: *Full* (all slots used), *Partial* (some free, some used), and *Empty* (all slots free). Allocation checks *Partial* slabs first, then *Empty* slabs, and requests a fresh slab from the Buddy System only when neither is available.

#example("Buddy System Splitting and Coalescing")[
  Start with a single free $64 "KB"$ block covering `[0, 64)`.

  1. *Request $A$ ($13 "KB"$):* Rounds up to $16 "KB"$. Split `[0, 64)` into `[0, 32)` and `[32, 64)`; split `[0, 32)` into `[0, 16)` and `[16, 32)`. Assign `[0, 16)` to $A$ ($3 "KB"$ internal fragmentation). Free list: `[16, 32)` ($16 "KB"$), `[32, 64)` ($32 "KB"$).
  2. *Request $B$ ($7 "KB"$):* Rounds up to $8 "KB"$. Split `[16, 32)` into `[16, 24)` and `[24, 32)`. Assign `[16, 24)` to $B$. Free list: `[24, 32)` ($8 "KB"$), `[32, 64)` ($32 "KB"$).
  3. *Release $A$ (`[0, 16)`):* Its $16 "KB"$ buddy `[16, 32)` is still split because $B$ occupies `[16, 24)`, so `[0, 16)` cannot coalesce yet.
  4. *Release $B$ (`[16, 24)`):* Its $8 "KB"$ buddy `[24, 32)` is free, so they coalesce into `[16, 32)` ($16 "KB"$). That block's $16 "KB"$ buddy `[0, 16)` is now free, coalescing into `[0, 32)` ($32 "KB"$). Finally, `[0, 32)` coalesces with `[32, 64)` to restore the full `[0, 64)` block.
]

=== User-Space `malloc` (`glibc ptmalloc`)

In user space, C's `malloc()` — implemented on Linux by `glibc ptmalloc` — mirrors the kernel's two-layer strategy. Small allocations are carved from the process heap grown via `brk()` and `sbrk()`, and freed chunks are recycled through size-segregated free-list *bins* distributed across per-thread *arenas* to minimize lock contention. Large allocations (above roughly $128 "KB"$) bypass the heap altogether and are mapped directly via `mmap()`, allowing the allocator to return their physical frames to the operating system immediately via `munmap()` when freed. For high-concurrency or fragmentation-sensitive workloads, modern drop-in alternatives such as `tcmalloc`, `jemalloc`, and `mimalloc` offer tighter per-thread caches and lower fragmentation.

// CHAPTER 5: VIRTUAL MEMORY & DEMAND PAGING
= Chapter 5: Virtual Memory & Demand Paging

#chapter-intro[
  How virtual memory runs programs larger than physical RAM through lazy demand paging, how page replacement policies choose victims under memory pressure, and how working sets, huge pages, and user-space memory APIs sustain high throughput.
]

== 5.1 Demand Paging, Page Faults, and Copy-on-Write

Virtual memory works because real programs exhibit strong *locality of reference*: at any stage of execution, a process actively touches only a small subset of its code and data pages, leaving error handlers, rarely used options, and oversized buffers untouched. Rather than loading an entire executable into RAM before starting, *demand paging* loads pages lazily — bringing a page from backing store into a physical frame only when an instruction first references it.

Each page table entry uses its *valid-invalid bit* (`v` or `i`) to mark whether the page is currently resident in physical memory. When a process touches a page marked invalid (`i`), the hardware triggers a *page fault*, and the operating system executes a six-step recovery sequence:

1. The memory access encounters an invalid PTE, raising a synchronous hardware fault (trap) into the kernel.
2. The kernel consults the process's internal memory map and permissions: if the address is illegal or violates access rights, the OS terminates the process (delivering `SIGSEGV`).
3. If the reference is valid, the OS allocates a free physical frame from the free-frame list (zero-filled on demand), or invokes page replacement if no free frames remain.
4. The kernel schedules a disk read to fetch the missing page from backing store into the allocated frame while the faulting process waits.
5. When disk I/O completes, the OS updates the page table entry with the physical frame number and sets the valid bit to `v`.
6. The OS restarts the interrupted instruction so the memory access succeeds transparently.

Because disk or SSD latency is orders of magnitude slower than DRAM, even a tiny page-fault rate $p$ dominates overall memory performance.

#formula("Demand Paging Effective Access Time")[
  $ "EAT" = (1 - p) times t_"mem" + p times t_"fault" $
  For instance, with $t_"mem" = 100 "ns"$ and $t_"fault" = 8 "ms" = 8 times 10^6 "ns"$, a fault rate of just $p = 0.001$ ($0.1"%"$) raises EAT to $0.999(100) + 0.001\(8 times 10^6\) = 8099.9 "ns"$ — an $81"×"$ slowdown. Keeping overhead under $10"%"$ ($"EAT" <= 110 "ns"$) requires #box[$p <= 10 "/" "7,999,900" approx 1.25 times 10^(-6)$], or fewer than one fault per 800,000 accesses.
]

On Linux, `vmstat` provides a live system-wide summary of memory usage, page faults, and swap activity, while `perf` and the `time` utility report per-command minor and major page-fault counts.

Page-protection faults also enable *Copy-on-Write (CoW)*, where shared pages stay read-only until a write triggers a private page copy (covered for `fork()` in Chapter 1, Section 1.5). The same mechanism supports user-level CoW process snapshots by pairing `mprotect()` with a `sigaction()` `SIGSEGV` handler (see Section 5.4).

== 5.2 Page Replacement Algorithms

Once physical memory fills completely, servicing a page fault requires evicting an existing *victim frame*. To minimize expensive disk I/O, hardware maintains a *dirty (modify) bit* `M` in each PTE: if `M = 0`, the frame matches its copy on backing store and can simply be overwritten; only when `M = 1` must the OS write the victim back to disk before reusing the frame.

Selecting the right victim is the core problem of page replacement. Classic and modern policies illustrate the progression from naive to practical designs:

- *FIFO (First-In, First-Out)* evicts whichever page has resided in memory the longest. It is effortless to maintain in a queue, yet it ignores whether an old page is still heavily used. Worse, FIFO suffers from *Belady's anomaly*: giving a process *more* physical frames can paradoxically cause *more* page faults (on `1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5`, FIFO produces $9$ faults with $3$ frames but $10$ faults with $4$ frames).
- *Optimal (Belady's Algorithm)* evicts the page that will not be used for the longest time in the future. It achieves the theoretical minimum fault count, but requires future knowledge and therefore serves only as an offline benchmark.
- *LRU (Least Recently Used)* approximates Optimal by using recent history to predict the near future, evicting the page unused for the longest time. Both Optimal and LRU are *stack algorithms* satisfying the *inclusion property* (the set of pages held in $N$ frames is always a subset of those held in $N + 1$ frames), so they can *never* suffer Belady's anomaly. Unfortunately, exact LRU requires updating timestamps or a linked stack on every single memory access, making it too slow to implement directly in general-purpose hardware.
- *Second-Chance (Clock)* approximates LRU cheaply using a single hardware *reference bit* `R` per frame (set to `1` on every access). Resident frames sit in a circular buffer scanned by a clock hand. On eviction, the kernel inspects the frame under the hand: if `R = 1`, it clears `R` to `0` and advances (giving the page a second chance); if `R = 0`, it evicts that frame and advances the hand.
- *Linux Active and Inactive Lists* adapt this LRU-approximation idea globally across the kernel. Newly loaded or referenced pages receive `access = 1` and enter the rear of the *active list*; periodic kernel scans clear reference bits and migrate unreferenced pages reaching the front of the active list into the *inactive list*, from which the kernel reclaims victim frames under memory pressure.
- *Counting-Based Replacement (LFU and MFU)* maintains a reference count for each page. *Least Frequently Used (LFU)* evicts the page with the smallest count (risking keeping stale pages that accumulated high counts earlier), whereas *Most Frequently Used (MFU)* evicts the largest count under the heuristic that a page with the smallest count just arrived and has yet to be used. Both incur high tracking overhead and poorly approximate Optimal in general workloads.

#table(
  columns: (1.3fr, 1.85fr, 0.85fr, 1.45fr),
  table.header([Algorithm], [Victim Selection Rule], [Belady's?], [Practical Role]),
  [FIFO], [Oldest loaded page in memory.], [Yes], [Simple baseline; poor locality.],
  [Optimal], [Page unused longest in the future.], [No], [Theoretical lower bound.],
  [LRU], [Page unused longest in the past.], [No], [Strong accuracy; costly exact hardware.],
  [Clock], [First page with `R = 0` (clear `1` to `0`).], [Yes], [Cheap, effective LRU approximation.],
  [Active / Inactive], [Unreferenced pages migrated to inactive list.], [—], [Linux global LRU approximation.],
  [LFU / MFU], [Lowest (LFU) or highest (MFU) reference count.], [—], [Counting heuristics; high overhead.],
)

The two worked traces below demonstrate why backward-looking LRU diverges from Optimal and how the Clock hand spares recently referenced pages.

#example("LRU vs. Optimal Page Replacement (3 Frames)")[
  Trace the reference string `7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3` on $3$ initially empty frames.

  *Optimal (7 faults):*

  #table(
    columns: (0.7fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr),
    align: center,
    table.header([Ref], [7], [0], [1], [2], [0], [3], [0], [4], [2], [3], [0], [3]),
    [F0], [7], [7], [7], [2], [2], [2], [2], [2], [2], [2], [2], [2],
    [F1], [–], [0], [0], [0], [0], [0], [0], [4], [4], [4], [0], [0],
    [F2], [–], [–], [1], [1], [1], [3], [3], [3], [3], [3], [3], [3],
    [Status], [F], [F], [F], [F], [H], [F], [H], [F], [H], [H], [F], [H],
  )

  *LRU (9 faults):*

  #table(
    columns: (0.7fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr, 0.6fr),
    align: center,
    table.header([Ref], [7], [0], [1], [2], [0], [3], [0], [4], [2], [3], [0], [3]),
    [F0], [7], [7], [7], [2], [2], [2], [2], [4], [4], [4], [0], [0],
    [F1], [–], [0], [0], [0], [0], [0], [0], [0], [0], [3], [3], [3],
    [F2], [–], [–], [1], [1], [1], [3], [3], [3], [2], [2], [2], [2],
    [Status], [F], [F], [F], [F], [H], [F], [H], [F], [F], [F], [F], [H],
  )

  The divergence occurs on reference `4`: Optimal sees that `2` and `3` will be needed immediately and evicts `0` (next needed latest), whereas LRU looks backward and evicts `2`, triggering two extra faults on `2` and `3` (both algorithms fault when `0` returns in column 11).
]

Now observe how the Clock algorithm tracks a circular pointer and reference bit to approximate recency without sorting timestamps.

#example("Second-Chance (Clock) Replacement Trace")[
  Trace `1, 2, 3, 4, 2, 5, 3` on $3$ circular frames (`F0, F1, F2`), with the clock hand starting at `F0`. Each entry is written `page(R)`.

  1. *Ref `1` (Fault):* Load `1(1)` into `F0`; hand $arrow.r$ `F1`. Frames: `[1(1), –, –]`.
  2. *Ref `2` (Fault):* Load `2(1)` into `F1`; hand $arrow.r$ `F2`. Frames: `[1(1), 2(1), –]`.
  3. *Ref `3` (Fault):* Load `3(1)` into `F2`; hand wraps $arrow.r$ `F0`. Frames: `[1(1), 2(1), 3(1)]`.
  4. *Ref `4` (Fault):* Hand scans `F0:1(1)` (clear to `0`), `F1:2(1)` (clear to `0`), `F2:3(1)` (clear to `0`), then returns to `F0:1(0)` and evicts `1`. Load `4(1)` into `F0`; hand $arrow.r$ `F1`. Frames: `[4(1), 2(0), 3(0)]`.
  5. *Ref `2` (Hit):* `2` is in `F1`; set `R = 1`. Hand stays at `F1`. Frames: `[4(1), 2(1), 3(0)]`.
  6. *Ref `5` (Fault):* Hand checks `F1:2(1)` — grants a second chance by clearing `R` to `0` and advancing to `F2`. `F2:3(0)` has `R = 0`, so evict `3` and load `5(1)` into `F2`; hand $arrow.r$ `F0`. Frames: `[4(1), 2(0), 5(1)]`.
  7. *Ref `3` (Fault):* Hand clears `F0:4(1)` to `0`, advances to `F1:2(0)`, evicts `2`, and loads `3(1)` into `F1`; #box[hand $arrow.r$ `F2`]. Frames: `[4(0), 3(1), 5(1)]`.

  Total: $6$ faults, $1$ hit, with eviction order `1`, then `3`, then `2` — showing step 6 sparing page `2` because step 5 refreshed its reference bit.
]

== 5.3 Frame Allocation and Thrashing

When multiple processes share physical memory, the kernel must decide both how to partition frames and where victims come from. Under *equal allocation*, $N$ frames are split evenly among $M$ processes ($N slash M$ each); under *proportional allocation*, each process receives $N times S_i slash S_"total"$ frames according to its virtual size $S_i$. Both static rules ignore active runtime behavior and process priority. Regarding victim selection, *local replacement* restricts a faulting process to evict only from its own frame set (isolating its performance), whereas *global replacement* allows stealing a frame from any process in the system (generally yielding higher overall throughput and therefore used by most modern kernels).

If the OS admits too many concurrent processes — so that the sum of their actively used pages exceeds available physical frames — the system enters *thrashing*. Every time a process faults, it evicts a page that another process (or itself) needs almost immediately. Processes spend nearly all their time blocked on disk paging, disk I/O saturates, and CPU utilization collapses toward zero (a signature immediately visible in `vmstat` as surging swap activity alongside near-zero useful CPU work).

#fig-thrashing()

The *Working-Set Model* detects and prevents thrashing by matching frame allocation to actual locality. A process's *working set* $W(t, Delta)$ is the set of distinct pages referenced during its most recent $Delta$ memory accesses, with working-set size $"WSS"_i = |W_(i)(t, Delta)|$. Let $m$ be the total number of available physical frames. Whenever total demand $D = sum "WSS"_i > m$, thrashing is imminent, so the OS suspends one or more processes — reducing the degree of multiprogramming — until every remaining active process holds its full working set.

Because tracking exact sliding reference windows of length $Delta$ is impractical in hardware, operating systems approximate the working set using a periodic *idle-time scan*. Each resident page maintains an `idle` counter alongside its hardware access bit; on each periodic scan:

- If `access = 1`, reset the access bit to `0` and set `idle = 0`.
- If `access = 0`, add the CPU time elapsed since the previous scan to `idle`.

Pages with `idle` $< T$ (for a chosen threshold $T$) belong to the current working set, while pages whose idle time reaches or exceeds $T$ become candidates for eviction.

== 5.4 Huge Pages and User-Space Memory APIs

Large-memory applications such as databases, virtual machines, and machine-learning workloads frequently touch gigabytes of RAM, overwhelming a standard TLB built around $4 "KB"$ pages. *Huge pages* ($2 "MB"$ or $1 "GB"$ on x86-64; comparable block sizes on ARMv8) allow a single TLB entry to cover hundreds or thousands of times more memory, cutting TLB misses and eliminating bottom levels of the page-table walk. The trade-offs are higher internal fragmentation, larger page-zeroing and migration costs, and stricter contiguous-memory requirements.

Linux exposes huge pages through two complementary interfaces:

- *Transparent Huge Pages (THP):* The kernel automatically promotes contiguous $4 "KB"$ regions into $2 "MB"$ huge pages (and splits them when needed), guided by hints such as `madvise(addr, len, MADV_HUGEPAGE)`. THP requires no application rewrite, though background compaction can occasionally introduce allocation latency spikes.
- *Explicit `hugetlbfs`:* An administrator pre-reserves a dedicated pool of huge pages that applications map explicitly via `mmap(..., MAP_HUGETLB, ...)`. It guarantees deterministic huge-page availability for latency-sensitive databases and hypervisors at the cost of manual capacity management.

Finally, Linux gives user-space programs direct visibility and control over virtual memory mappings beyond basic `brk()`/`sbrk()` heap growth and `mmap()`/`munmap()`:

- `mincore(addr, len, vec)` inspects a virtual address range and populates a byte vector reporting which pages are currently resident in physical RAM.
- `mprotect(addr, len, prot)` dynamically alters page permissions (`PROT_NONE`, `PROT_READ`, `PROT_WRITE`, `PROT_EXEC`). Paired with a custom `SIGSEGV` handler registered via `sigaction()`, user programs can intercept page faults safely in user space — enabling lazy object-oriented databases, user-level Copy-on-Write snapshots, memory access profiling, and instruction emulation.
