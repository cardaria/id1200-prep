// CHAPTER 8: I/O SUBSYSTEM & MASS STORAGE

= Chapter 8: I/O Subsystem & Mass Storage

#chapter-intro[
  How the operating system bridges the vast speed and diversity gap between the CPU and physical peripherals, schedules mechanical and flash storage media, and combines drives into resilient arrays.
]

== 8.1 I/O Hardware & Host–Device Transfer Mechanisms

A processor executes billions of instructions per second over uniform words of main memory, yet the peripheral devices attached to it vary by six orders of magnitude in speed and transfer granularity. To tame this diversity, operating systems group hardware into three broad categories: *character devices* transfer one byte at a time (such as keyboards, mice, and serial ports), *block devices* transfer fixed-size chunks (sectors on hard disks, pages on solid-state drives), and *network devices* exchange variable-length packets through a socket interface that separates network protocols from operations.

Physically, the CPU communicates with peripherals across shared wires called *buses* — a high-speed *PCIe bus* connects the memory subsystem to fast devices such as NVMe drives and network cards, while slower *expansion buses* serve legacy or low-bandwidth peripherals. At the end of each connection sits a *device controller*, a dedicated hardware processor that manages the physical device and exposes four registers to the host: a *status register* (busy and error flags), a *control register* (requested operation), a *data-in register*, and a *data-out register*. Inside the kernel, a *device driver* encapsulates all register-level quirks of a specific controller behind a uniform kernel interface.

The CPU addresses controller registers in one of two ways. In *port-mapped I/O*, each device register occupies a dedicated I/O port address accessed via specialized CPU instructions. In *memory-mapped I/O (MMIO)*, controller registers are mapped directly into the processor's physical memory address space, allowing standard load and store instructions to command hardware devices without separate I/O opcodes.

Over the history of computer architecture, host–device transfer mechanisms evolved to progressively remove the CPU from the low-level data path:

- *Polling (Programmed I/O):* The CPU repeatedly reads the controller's status register until the busy bit clears, writes commands or data into the controller registers, and spins again until the transfer completes. Polling avoids interrupt overhead and can be effective for extremely fast devices, yet on slow devices it wastes vast numbers of CPU cycles busy-waiting.
- *Interrupt-Driven I/O:* Instead of spinning, the CPU issues a command and switches to other runnable processes. When the device finishes, the controller asserts an interrupt line; the CPU checks for interrupts between instructions and jumps through an interrupt vector to the device's interrupt handler. Although the CPU stays productive while waiting, it still moves data word by word inside the handler, incurring one interrupt per event.
- *Direct Memory Access (DMA):* For bulk transfers such as reading a multi-megabyte disk block, interrupting the CPU on every byte or word would cripple throughput. Instead, the device driver programs a *DMA controller* with the target memory address and transfer length, then steps aside. The DMA controller moves the entire block directly between device and main memory across the bus, interrupting the CPU only *once* upon completion.

#table(
  columns: (1.15fr, 1.35fr, 1.35fr, 1.45fr),
  table.header([Mechanism], [CPU While Waiting], [Who Moves Data], [Best Suited For]),
  [Polling], [Busy-waits on status bit], [CPU], [Very fast devices where spin time is shorter than interrupt overhead],
  [Interrupt-Driven], [Free to run other tasks], [CPU (inside handler)], [Moderate-rate devices (keyboards, low-rate controllers)],
  [DMA], [Free to run other tasks], [DMA controller], [Bulk transfers (HDDs, SSDs, high-speed network cards)],
)

== 8.2 Application I/O Models & Kernel I/O Services

Above the device drivers, user applications invoke uniform system calls (`open()`, `read()`, `write()`, `close()`, and `socket()`) without knowing which hardware controller sits underneath. The choice of *I/O model* determines how an application thread waits while a slow transfer progresses in the kernel.

In *blocking I/O* (the default for `read()` and `write()`), the calling process is put to sleep by the kernel until the transfer finishes. Blocking calls are simple to write, yet a server looping sequentially over many network sockets will stall completely if the first socket is idle while later sockets already have data ready. In *non-blocking I/O*, a call returns immediately with whatever data is currently available rather than suspending the thread; to monitor multiple descriptors without busy-waiting, applications use `select()`, `poll()`, or `epoll()`, which let one thread wait until any descriptor in a large set becomes ready. Finally, in *asynchronous I/O*, the application submits a request and immediately continues executing; the kernel performs the entire data transfer in the background and delivers a completion notification once the buffer is filled. On Linux, `iostat` exposes how much CPU time is lost waiting on outstanding disk transfers through its `%iowait` column.

Between the application interface and the hardware drivers, the *kernel I/O subsystem* provides four core services that keep shared devices fast, fair, and safe:

1. *I/O Scheduling:* The kernel maintains a device-status table and per-device wait queues, reordering pending requests to improve throughput, ensure fairness, and meet timeliness goals.
2. *Buffering:* Stores data temporarily in main memory while it is in transit between devices or between a device and an application, absorbing device speed mismatches, handling transfer-size mismatches (fragmentation and reassembly), and preserving *copy semantics* (capturing the caller's buffer contents at the moment `write()` is invoked).
3. *Caching:* Retains copies of frequently accessed data in a faster storage tier — such as the Linux kernel page cache in RAM (inspectable via #box[`free -b`]) — so repeated reads bypass slow storage altogether (unlike buffering, which holds the only active copy in transit).
4. *Error Handling and I/O Protection:* For error handling, transient read, write, or device-unavailable errors are recovered automatically via retries, while persistent hardware faults are tracked, logged, and reported back to user space through standard error codes (`errno`) so failing devices can be taken offline. For I/O protection, user processes are forbidden from issuing raw I/O instructions directly — every hardware interaction must cross the system-call boundary into kernel mode — and both I/O port addresses and memory-mapped I/O (MMIO) regions are protected from user-space access so no buggy or malicious process can corrupt shared storage or another process's data.

Note that *context switching* is a CPU and process-management operation rather than a kernel I/O service: although waiting on a slow device frequently triggers a switch to another runnable process, saving and restoring processor state belongs to the CPU scheduler and process subsystem.

== 8.3 Hard Disk Drives & Disk Scheduling

Hard disk drives (HDDs) remain economical for bulk capacity because magnetic storage offers a high byte-per-dollar ratio. Physically, an HDD stacks spinning magnetic *platters* on a common spindle. Each platter surface is divided into concentric *tracks*, and every track is subdivided into fixed-size *sectors* (typically `512 B` or `4 KB`), which are the smallest units of physical transfer. All tracks sitting at the same radial distance across all platters form a *cylinder*, allowing all heads to read or write within a cylinder without moving the mechanical actuator arm.

Because moving physical metal is orders of magnitude slower than moving electrons, HDD latency is governed by mechanical positioning rather than electronic transfer speed.

#formula("HDD Access Time and Bandwidth")[
  $ t_"access" = t_"seek" + t_"rot" + t_"xfer" $
  $ "Disk Bandwidth" = frac("Total Bytes Transferred", "Total Time (first request to last completion)") $
]

*Seek time* ($t_"seek"$) is the time required to swing the actuator arm to the target cylinder and is typically the dominant mechanical cost. *Rotational latency* ($t_"rot"$) is the wait for the target sector to spin beneath the read/write head, averaging half a full rotation. *Transfer time* ($t_"xfer"$) is the time needed to stream the bytes off the platter once positioned.

When multiple processes submit disk requests concurrently, the OS disk scheduler reorders the pending cylinder queue to minimize total head movement:

- *FCFS (First-Come, First-Served):* Services requests strictly in arrival order. It is fair and free of starvation, yet frequently whips the disk arm back and forth across the platter.
- *SSTF (Shortest Seek Time First):* Greedily picks the pending request closest to the current head cylinder. SSTF cuts total seek distance dramatically and delivers fast response under light load, but continuous arrivals near the current head position can cause *starvation* for distant cylinders.
- *SCAN (Elevator Algorithm):* Moves the head steadily in one direction, servicing every request along the way until it reaches the *physical boundary cylinder* (`0` or `max`), then reverses direction and sweeps back. SCAN prevents starvation and performs well under heavy load, though cylinders near the reversal edge receive less uniform waiting times than those in the middle.
- *C-SCAN (Circular SCAN):* Sweeps in one direction to the physical boundary, immediately returns to cylinder `0` *without servicing any requests on the return trip*, and resumes sweeping in the same direction. This treats the disk as a circular list and delivers much more uniform waiting times than SCAN.
- *LOOK and C-LOOK:* Practical refinements of SCAN and C-SCAN in which the arm reverses (or jumps back) immediately at the *last pending request* in the current direction, avoiding wasted travel all the way to the empty physical boundaries.

#example("HDD Cylinder Scheduling (0–2999): SSTF vs. SCAN vs. LOOK")[
  A hard disk has cylinders numbered `0` through `2999`. The read/write head currently rests at cylinder `1200` and is moving toward `2999` (increasing cylinder numbers). The pending request queue is `{400, 1850, 950, 2600, 1300, 2100}`.

  First sort the pending cylinders for clarity: `400, 950, 1300, 1850, 2100, 2600`.

  *1. SSTF (nearest neighbor at each step):*
  - From `1200`, `1300` (distance `100`) is closer than `950` (distance `250`).
  - From `1300`, `950` (`350`) is closer than `1850` (`550`), then `400` (`550`).
  - From `400`, sweep through the remaining upper requests: `1850` (`1450`), `2100` (`250`), `2600` (`500`).
  - Order: `1200 -> 1300 -> 950 -> 400 -> 1850 -> 2100 -> 2600`.
  - Total movement = $100 + 350 + 550 + 1450 + 250 + 500 = bold("3,200")$ cylinders.

  *2. SCAN (moving toward `2999`, sweeps all the way to the boundary):*
  - Order: `1200 -> 1300 -> 1850 -> 2100 -> 2600 -> 2999 -> 950 -> 400`.
  - Upward sweep to boundary: $2999 - 1200 = 1799$.
  - Downward sweep to lowest request: $2999 - 400 = 2599$.
  - Total movement = $1799 + 2599 = bold("4,398")$ cylinders.

  *3. LOOK (moving toward `2999`, reverses at the last pending request):*
  - Order: `1200 -> 1300 -> 1850 -> 2100 -> 2600 -> 950 -> 400`.
  - Upward sweep stops at `2600`: $2600 - 1200 = 1400$.
  - Downward sweep from `2600` to `400`: $2600 - 400 = 2200$.
  - Total movement = $1400 + 2200 = bold("3,600")$ cylinders — saving exactly $2 times (2999 - 2600) = 798$ wasted boundary cylinders compared to SCAN.

  #fig-disk-scan-look()
]

== 8.4 Solid-State Drives (NAND Flash & NVM)

Non-volatile memory (NVM) devices — most commonly NAND flash solid-state drives (SSDs) — eliminate spinning platters and moving actuator arms altogether. Because there is no seek time or rotational latency, random reads are uniform and orders of magnitude faster than on HDDs (hundreds of thousands of IOPS versus hundreds on HDDs), making simple FCFS scheduling sufficient for reads. SSDs are also more resistant to mechanical shock and therefore more reliable physically than HDDs, though they cost more per byte and suffer finite endurance because flash cells wear out after repeated erase cycles.

The central design challenge of NAND flash stems from a fundamental *physical granularity asymmetry*. Flash chips read and write data at *page* granularity (typically `4–16 KB`), yet they can only erase data at much coarser *block* granularity (hundreds of pages, often several megabytes). Worse still, *a NAND flash page cannot be overwritten in place*: once programmed, its entire containing block must be erased before any page in that block can be written again.

To hide these quirks from the operating system, every SSD runs a firmware layer called the *Flash Translation Layer (FTL)*. The FTL maintains a dynamic mapping table from logical block addresses (seen by the OS) to physical flash pages, tracking each physical page as *empty* (erased and ready), *valid* (holding current data), *invalid* (holding stale data), or *bad* (worn out). Whenever the OS overwrites an existing logical block, the FTL performs an *out-of-place write*: it programs the new data into an empty page, updates the logical-to-physical map, and marks the old physical page invalid.

Because flash blocks fail after a bounded number of erase cycles, the FTL also implements *wear leveling*, distributing writes and erases evenly across all physical blocks so no single hot region wears out prematurely. When free erased pages run low and no wholly invalid block is available, the controller invokes *garbage collection (GC)*: it selects a victim block containing a mix of valid and invalid pages, copies every remaining valid page out into reserved staging space, erases the entire victim block, and then writes valid and incoming pages back into clean flash blocks.

#formula("NAND Flash Write Latency Under Garbage Collection")[
  When a single logical write triggers garbage collection on a victim block holding $k$ surviving valid pages, the controller executes three costly stages:
  1. *Relocate valid pages to staging space:* $k$ internal page reads and $k$ internal page writes ($k times t_"copy"$).
  2. *Erase the full victim block:* one coarse block-level erase operation ($t_"erase"$).
  3. *Restore valid pages and write new data:* copy the $k$ valid pages back into clean pages ($k times t_"copy"$) and program the incoming page ($t_"write"$).
  $ t_"GC-write" = k times t_"copy" + t_"erase" + k times t_"copy" + t_"write" $
]

#note(title: "Garbage Collection Increases Write Amplification")[
  A frequent misconception is that garbage collection reduces write amplification. In reality, *garbage collection increases write amplification*: satisfying a single logical host write forces the SSD controller to perform extra internal page reads, extra internal page writes (copying surviving valid pages), and a slow block erase. Garbage collection is necessary to reclaim usable free space, yet the extra internal traffic makes SSD write latency slower, more energy-intensive, and far more variable than read latency.
]

== 8.5 Disk Attachment, Error Protection, RAID & LVM

Storage devices connect to computers through three primary attachment architectures. *Host-attached storage* connects drives directly to a single machine over local I/O ports and buses — most commonly *SATA* (typically up to 2 drives per bus, standard for desktop HDDs), *SCSI* (supporting up to 16 devices per bus), and *PCIe* for high-speed NVMe SSDs. *Network-Attached Storage (NAS)* provides remote storage over a standard network at the *file level*, accessed through network file protocols such as *NFS*, *SMB*, or *FTP*. By contrast, a *Storage-Area Network (SAN)* interconnects *multiple hosts* and *multiple storage arrays* across a dedicated high-speed private network at the *block level*, allowing large installations to pool and reassign storage capacity flexibly across servers.

At the bit and block level, storage hardware protects data integrity against physical noise and cell wear using redundant check bits. A *parity bit* appends 1 check bit per unit (such as per byte), allowing hardware to *detect* any single-bit flip (or odd number of bit errors), though it cannot detect an even number of flips and cannot repair corrupted bits. *Error-Correcting Code (ECC)* — such as *Hamming codes*, typically storing 8 ECC bits per 64 data bits per HDD sector or NAND flash page — both *detects and repairs* single-bit errors at a modest storage overhead. Crucially, parity bits and ECC provide *reliability and data integrity*, not I/O parallelism or higher bandwidth.

Combining many independent drives increases aggregate capacity, but without redundancy it dramatically lowers reliability. If a single drive has a Mean Time to Failure of $"MTTF"$, an array of $N$ non-redundant drives fails $N$ times as often, dropping system reliability to #box[$"MTTF" "/" N$] (for instance, 100 drives rated at `100,000` hours fail roughly every `1,000` hours, or every 42 days). *RAID (Redundant Array of Independent Disks)* solves this by combining two orthogonal building blocks: *striping* and *redundancy*.

*Striping* spreads consecutive bits or blocks of a file across multiple disks so read and write requests proceed simultaneously across drives — striping is what provides *I/O parallelism and higher bandwidth*. *Mirroring* duplicates every block onto a second disk, providing *redundancy and reliability* at the cost of 50% usable capacity (without scaling raw write bandwidth). Parity-based schemes recover lost blocks with far lower space overhead by storing bitwise XOR parity across each stripe; for example, if disk 3 fails in a 4-disk stripe, its block is reconstructed as $A_3 = A_p xor A_1 xor A_2$.

#[
#set table(inset: (x: 6pt, y: 4.5pt))
#table(
  columns: (0.8fr, 1.55fr, 0.8fr, 0.85fr, 1.6fr),
  table.header([Level], [Technique], [Usable ($N$)], [Survives], [Primary Trade-off]),
  [RAID 0], [Block striping, no redundancy], [$N$], [0 disks], [Max bandwidth; any failure loses all data],
  [RAID 1], [Full disk mirroring], [$N slash 2$], [1 per pair], [Fastest rebuild; 100% storage overhead],
  [RAID 5], [Block striping + distributed parity], [$N - 1$], [1 disk], [Balances capacity & safety; slow XOR rebuild],
  [RAID 0+1], [Mirror of stripes (stripe first)], [$N slash 2$], [1 disk (min)], [First failure disables its entire stripe],
  [RAID 1+0], [Stripe of mirrors (mirror first)], [$N slash 2$], [1 per pair], [Superior dual-failure tolerance over #box[RAID 0+1]],
)
]

Two adjacent parity levels round out the taxonomy: *RAID 4* places all parity blocks on one dedicated disk (creating a write bottleneck that RAID 5 removes by distributing parity), while *RAID 6* stores two independent distributed parity blocks per stripe (requiring at least 4 disks and $N - 2$ usable capacity) so the array survives any *two* simultaneous disk failures.

#note(title: "Striping vs. Mirroring")[
  Keep the two goals strictly separate: *bit-level and block-level striping* achieve I/O parallelism and increase bandwidth, whereas *mirroring* achieves redundancy and reliability. Mirroring duplicates writes across drives rather than dividing a transfer across them.
]

Nested RAID combines striping and mirroring for both throughput and fast rebuilds. Although RAID 0+1 and RAID 1+0 use the same disk count and 50% usable capacity, layering order strongly affects survivability if a second disk fails during recovery.

#example("Dual-Disk Fault Tolerance: RAID 1+0 vs. RAID 0+1")[
  Compare 4-disk *RAID 0+1* vs. *RAID 1+0* after `D1` fails and a *second* random disk (`D2`, `D3`, or `D4`) fails before rebuild:

  - *RAID 0+1 (mirror of stripes):* Two mirrored stripes `S1 = {D1, D2}` and `S2 = {D3, D4}`. Losing `D1` breaks `S1`, so the array relies solely on `S2`; failing `D3` or `D4` loses data. Only failing `D2` is harmless, giving survival probability $1 slash 3$.
  - *RAID 1+0 (stripe of mirrors):* Two mirror pairs `M1 = {D1, D2}` and `M2 = {D3, D4}` striped together. Losing `D1` degrades only `M1` (`D2` keeps serving `M1` while `M2` stays redundant). Data is lost only if `D2` fails next; failing `D3` or `D4` leaves one healthy disk per pair, giving survival probability $2 slash 3$.

  Isolating each failure to a single mirror pair gives RAID 1+0 strictly higher reliability at the same disk count and capacity.
]

Above raw drives and RAID arrays, traditional disk partitioning (`MBR` or `GPT`, inspectable via `lsblk`) carves a disk into fixed, rigid slices that are painful to resize once data is written. Linux solves this inflexibility with *Logical Volume Management (LVM)*, which introduces three clean abstraction layers: raw partitions or drives are initialized as *Physical Volumes (`PV`)*, pooled together into one or more *Volume Groups (`VG`)*, and then carved dynamically into *Logical Volumes (`LV`)* that are formatted (`mkfs`) and mounted (`mount`, with boot-time mounts recorded in #box[`/etc/fstab`]). Because logical volumes are decoupled from contiguous physical extents, administrators can expand file systems online, span a single volume across multiple disks, and take point-in-time copies (snapshots) without repartitioning.

// CHAPTER 9: FILE SYSTEMS & IMPLEMENTATION

= Chapter 9: File Systems & Implementation

#chapter-intro[
  How the operating system transforms raw block storage into named hierarchies of files, unifies heterogeneous storage formats through the Virtual File System, maps logical offsets to physical disk blocks, and bridges files with virtual memory and swap space.
]

== 9.1 The File Concept, Permissions & Two-Level Open-File Tables

A physical disk presents nothing more than a flat array of numbered blocks. A *file* is the logical abstraction built atop those blocks: a named collection of persistent data — modeled in Unix simply as an unstructured stream of bytes — paired with metadata called *file attributes*. Core attributes (inspectable via `struct stat`) include the file's *name*, unique *identifier* (inode number), *type*, *location* on storage, byte *size*, *protection* bits, and *timestamps* alongside owner and group IDs.

Applications manipulate files either directly through POSIX system calls (`open()`, `read()`, `write()`, `close()`) or through the C `stdio` library (`fopen()`, `fclose()`, `putc()`, `fputs()`, `fprintf()`, `getc()`, `fgets()`, and `fscanf()` for formatted input), which buffers small transfers in user space to avoid issuing a costly kernel trap on every byte. Companion POSIX calls manage and traverse directories (`opendir()`, `readdir()`, and `closedir()` in `<dirent.h>`, alongside `getcwd()`, `chdir()`, `mkdir()`, and `rmdir()`).

Programs interact with file contents through two classical *access methods*. *Sequential access* processes bytes or records strictly in order (`read_next` and `write_next`, advancing the current file position), whereas *direct (random) access* jumps directly to any fixed-length logical block by its relative block number `n` — essential for databases and large indexed datasets. When multiple processes access the same file concurrently, the OS coordinates them through *file locks* analogous to the readers–writers model: a *shared lock* allows multiple concurrent readers, whereas an *exclusive lock* grants write access to only one process at a time.

Access control in Unix assigns three permission bits — read (`r = 4`), write (`w = 2`), and execute (`x = 1`) — to each of three user classes (*Owner*, *Group*, and *Others*), commonly written as a three-digit octal mode.

#example("Decoding ls -l Output and chmod Octal Modes")[
  Consider an #box[`ls -l`] listing showing a directory `drwxr-x--x` and a regular file `-rwxr-x--x`, followed by the command `chmod 713 file1`.

  *1. Decoding #box[`ls -l`] (`drwxr-x--x` vs. `-rwxr-x--x`):*
  - The leading character identifies the entry type: `d` denotes a *directory*, whereas `-` denotes a *regular file*.
  - The remaining nine characters split into three 3-bit triplets: *Owner* `rwx` ($4 + 2 + 1 = 7$), *Group* `r-x` ($4 + 0 + 1 = 5$), and *Others* `--x` ($0 + 0 + 1 = 1$), giving octal mode `751`.

  *2. Decoding `chmod 713 file1`:*
  - *Owner (`7` = `111`):* `rwx` (read, write, and execute).
  - *Group (`1` = `001`):* `--x` (execute only).
  - *Others (`3` = `011`):* `-wx` (write and execute).
  - Resulting permission string for the regular file `file1`: `-rwx--x-wx`.
]

Locating a file by walking directories on disk is expensive, so the OS avoids repeating directory lookups on every `read()` or `write()`. Instead, `open()` resolves the path once and returns a small integer *file descriptor (`fd`)* indexing a *two-level open-file table* in kernel memory:

- *Per-process open-file table:* Tracks process-specific state for each open descriptor — the current *file offset* (read/write position), access rights (`O_RDONLY`, `O_RDWR`), and a pointer into the system-wide table.
- *System-wide open-file table:* Holds process-independent metadata copied from disk (file size, disk location or in-memory inode pointer) together with a global *open count* (reference count) tracking how many active descriptors point to the file.

When a process calls `open()`, the kernel checks whether the file is already present in the system-wide table (on a miss, it searches the directory structure and copies the file's on-disk control block into memory), increments the system-wide open count, inserts a per-process entry, and returns `fd`. When `close(fd)` runs, the kernel removes the per-process entry and decrements the system-wide open count; only when that count drops to `0` are updated metadata changes flushed back to disk and the system-wide entry freed.

== 9.2 Directory Structures & File Links

To organize millions of files cleanly, file systems arrange names inside *directories*, which map human-readable filenames to file identifiers. Directory designs evolved across four levels of generality:

1. *Single-level directory:* All files reside in one flat directory. It is trivial to implement, yet causes name collisions and scales poorly once multiple users share a system.
2. *Two-level directory:* A Master File Directory (MFD) points to a separate User File Directory (UFD) per user. Users can reuse filenames without collision, yet cannot group files into subdirectories or share files directly.
3. *Tree-structured directory:* Directories may contain subdirectories of arbitrary depth, introducing a *current working directory*, *absolute paths* (starting at `/`), and *relative paths* (such as `../exp`). Trees organize files cleanly, yet still forbid sharing a single file across two locations without duplicating its data.
4. *Acyclic-graph directory:* Allows multiple directory entries to reference the *same* underlying file or subdirectory without forming cycles. Only one physical copy of the data exists on disk, so edits made through one path are immediately visible through all others.

Modern Unix and Linux systems use an *acyclic-graph* directory structure implemented through two distinct link mechanisms. A *hard link* creates an additional directory entry pointing directly to the exact same inode as the original file; the inode maintains a link reference count (`st_nlink`), and the kernel reclaims the file's data blocks only when both the link count and open-file count reach zero. A *symbolic (soft) link*, by contrast, is a small special file containing a *pathname string* to the target; if the target file is deleted or moved, the link becomes a *dangling pointer* that fails when resolved.

== 9.3 Linux Virtual File System (VFS) & FHS

A single Linux machine routinely accesses an `ext4` root partition, a `FAT` USB drive, a remote `NFS` share, and virtual kernel files under #box[`/proc`] all within the same directory tree. The *Virtual File System (VFS)* makes this seamless by inserting an object-oriented abstraction layer inside the kernel. Every concrete file system registers a `file_system_type` and populates a function-pointer table called `struct file_operations` (binding `.open`, `.read`, `.write`, and `.llseek` to concrete routines such as `ext4_file_read` or `nfs_file_read`). When user space invokes `read(fd, ...)`, the kernel looks up `file = fdtable[fd]` and dispatches polymorphically via `file->f_op->read(file, ...)`.

VFS models every file system uniformly using four core kernel objects:

#table(
  columns: (1.0fr, 2.25fr, 1.05fr, 1.05fr),
  table.header([VFS Object], [Role in Kernel], [Cardinality], [Persistence]),
  [`superblock`], [Global metadata for a mounted file system], [1 per mount], [On-disk copy],
  [`inode`], [File metadata and block map (*stores no filename*)], [1 per file], [On-disk copy],
  [`dentry`], [Directory entry mapping `filename -> inode` (cached in the directory structure cache)], [1 per path component], [In-memory only],
  [`file`], [Open file instance with offset, mode, and `f_op` table], [1 per `open()` call], [In-memory only],
)

Separating identity (`inode`) from path name (`dentry`) is what makes hard links effortless: multiple `dentry` entries simply point to the same `inode`, while the *directory structure cache* keeps recently resolved `dentry` objects in RAM so repeated path lookups avoid disk reads.

Across this unified namespace, Linux organizes system files according to the *File System Hierarchy Standard (FHS)* rooted at `/`:

#table(
  columns: (0.78fr, 4.22fr),
  table.header([Directory], [Standard Purpose & Representative Contents]),
  [`/dev`], [Special device files representing hardware and pseudo-devices (#box[`/dev/sda1`], #box[`/dev/ttyS0`], #box[`/dev/null`])],
  [`/sbin`], [Essential system administration binaries for root (`fdisk`, `mkfs`, `shutdown`, `init`)],
  [`/bin`], [Essential user command binaries needed in single-user mode (`bash`, `cp`, `mv`, `rm`, `ls`, `df`, `mount`)],
  [`/etc`], [Host-specific system configuration files (`fstab`, `passwd`, `shadow`, `hosts`)],
  [`/proc`], [Virtual kernel file system exposing live process and kernel statistics from RAM],
  [`/var`], [Variable runtime data that grows during normal operation (logs, mail spools, print queues)],
  [`/home`, `/root`], [Home directories for regular user accounts (`/home`) and the root superuser (`/root`)],
  [`/tmp`], [Brief temporary files that may be cleared between reboots],
  [`/usr`], [Secondary hierarchy holding user applications, libraries, and utilities (`/usr/bin`, `/usr/sbin`)],
)

Administrators inspect live I/O, storage, and file system state with a compact set of standard Linux utilities: `iostat` reports CPU and device activity including `%iowait` (the fraction of time CPUs idle waiting on outstanding disk I/O); #box[`free -b`] displays RAM usage and the size of the kernel page cache (`buff/cache`) in bytes; `lsblk` lists physical block devices, partitions, and LVM volumes; `df` summarizes space usage across mounted file systems whereas `du` totals disk usage for individual files and directories; and `stat` prints a file's `struct stat` metadata, distinguishing its logical byte size (`st_size`) from its allocated disk storage (`st_blocks`, counted in 512-byte sectors).

== 9.4 Layered Architecture & On-Disk vs. In-Memory Structures

To separate user-facing semantics from hardware block transfers cleanly, operating systems organize file system software into a *six-layer stack*, from top to bottom (`Application Programs -> Logical File System -> File-Organization Module -> Basic File System -> I/O Control -> Devices`):

1. *Application Programs:* Invoke file and directory operations through POSIX system calls or `stdio`.
2. *Logical File System:* Manages metadata — directory structures and File Control Blocks (FCBs / inodes) recording ownership, permissions, timestamps, and file locations.
3. *File-Organization Module:* Translates logical file block numbers into physical disk addresses and manages free disk space.
4. *Basic File System:* Issues generic block-level read and write commands to device drivers, manages memory buffers and caches, and schedules I/O requests.
5. *I/O Control:* Contains device drivers and interrupt handlers that translate generic block requests into hardware controller instructions.
6. *Devices:* The physical storage media (HDDs and SSDs).

Across these layers, implementing a file system cleanly requires separating persistent metadata stored on disk from volatile structures maintained in RAM for speed and concurrency control.

#table(
  columns: (2.5fr, 2.5fr),
  table.header([On-Disk Structures (Persistent)], [In-Memory Structures (Volatile RAM)]),
  [*Boot control block* (boot block): code to boot an OS from that volume], [*Mount table*: metadata describing every currently mounted file system],
  [*Volume control block* (superblock): total blocks, block size, free-block counts], [*Directory structure cache*: recently accessed directory entries],
  [*Directory structure*: maps filenames to inode numbers per file system], [*System-wide open-file table*: cached inodes and global open counts],
  [*File Control Block (FCB / inode)*: permissions, size, timestamps, block pointers], [*Per-process open-file table*: current offsets, access modes, pointers to shared entries],
  [*Data blocks*: actual user file contents], [*Block buffers / page cache*: file blocks currently being read or written],
)

#note(title: "On-Disk Persistence vs. Volatile In-Memory State")[
  Notice that *both* the boot control block and per-file inodes (FCBs) reside persistently *on disk*, whereas the mount table, directory cache, and both levels of open-file tables exist purely *in memory* and are rebuilt dynamically after a reboot.
]

== 9.5 Disk-Block Allocation, Unix Combined Inode & Free Space

Once the logical file system locates an inode, the file-organization module must map logical file offsets to physical disk blocks. Three classical allocation strategies illustrate the core trade-off between random-access speed, file growth, and fragmentation:

#table(
  columns: (1.05fr, 1.55fr, 1.35fr, 1.45fr),
  table.header([Method], [Layout], [Strengths], [Weaknesses]),
  [Contiguous], [Consecutive blocks `(start, length)`], [Fastest sequential and direct random access], [Hard to grow; *external fragmentation* requiring *compaction*],
  [Linked], [Chain of next-block pointers embedded in each block], [No external fragmentation; grows easily], [$O(N)$ random access (sequential-only); pointer overhead; fragile chain],
  [Indexed], [Per-file index block listing all data block addresses], [Fast direct random access; no external fragmentation], [Wasted space on tiny files; single index block caps max file size],
)

Grouping linked blocks into multi-block *clusters* reduces pointer overhead, yet increases *internal fragmentation* inside the final cluster. Pure indexed allocation avoids external fragmentation while supporting direct access, but a naive single index block wastes an entire block on tiny files while still capping maximum file size.

Unix resolves both extremes with the *combined inode scheme*. Each inode embeds *12 direct block pointers* directly inside its metadata so small files require zero extra index blocks, followed by *1 single-indirect*, *1 double-indirect*, and *1 triple-indirect* pointer, which branch out into trees of index blocks only when a file grows large.

#fig-unix-inode()

#formula("Unix Combined Inode Maximum File Size")[
  $ k = frac("BlockSize", "PtrSize"), wide "MaxDataBlocks" = 12 + k + k^2 + k^3 $
  $ "MaxFileSize" = (12 + k + k^2 + k^3) times "BlockSize" $
]

To assign blocks to growing files, the file system tracks unused blocks through *free-space management*. A *bitmap (bit vector)* uses 1 bit per disk block (`NumBlocks` / 8 bytes total), making it compact and fast to scan with CPU bit instructions when searching for contiguous free runs. A *linked free list* chains all free blocks together, consuming negligible RAM and returning a single free block in $O(1)$ time, though locating contiguous blocks requires traversing the chain. *Counting* stores `(first_free_block, count)` pairs representing contiguous runs of free blocks, keeping the free-space list compact whenever storage is allocated and released in contiguous chunks. Modern file systems tailor this choice to their design: `ext4` tracks free space with a *bitmap*, `XFS` uses a *B+ tree*, and `ZFS` relies on a *log-based space map*.

#example("Maximum File Size for a Unix Combined Inode")[
  A Unix-like file system uses *4 KB* blocks ($2^(12) "B"$) and *4-byte* block pointers ($2^2 "B"$). Each inode holds 12 direct pointers plus 1 single-, 1 double-, and 1 triple-indirect pointer. Compute the exact maximum file size using powers of two.

  *Step 1 — Pointers per index block ($k$):*
  $ k = frac(4096 "B", 4 "B") = frac(2^(12), 2^2) = 2^(10) = 1024 "pointers per index block." $

  *Step 2 — Maximum bytes addressable at each pointer level:*
  - *Direct (12 blocks):* $12 times 2^(12) "B" = 48 "KB"$.
  - *Single indirect ($k$ blocks):* $2^(10) times 2^(12) "B" = 2^(22) "B" = 4 "MB"$.
  - *Double indirect ($k^2$ blocks):* $\(2^(10)\)^2 times 2^(12) "B" = 2^(32) "B" = 4 "GB"$.
  - *Triple indirect ($k^3$ blocks):* $\(2^(10)\)^3 times 2^(12) "B" = 2^(42) "B" = 4 "TB"$.

  *Step 3 — Total maximum file size:*
  $ "MaxFileSize" = 4 "TB" + 4 "GB" + 4 "MB" + 48 "KB" approx bold(4 "TB"). $
]

== 9.6 Memory-Mapped Files (`mmap`), Unified Cache & Swap Space

Traditional `read()` and `write()` system calls copy data twice: once from disk into the kernel's buffer cache, and a second time from the kernel buffer into a user-space array. *Memory-mapped I/O (`mmap()`)* eliminates that second copy by mapping an opened file directly into a process's virtual address space. Accessing bytes through the returned pointer simply triggers ordinary *demand paging*, loading file blocks straight into the shared kernel page cache and making `mmap()` particularly effective for repeated random access over large files.

Two mapping flags govern visibility and persistence:

- *`MAP_PRIVATE`:* Creates a private *Copy-on-Write (CoW)* view of the file. Modifications stay private to the writing process, remain invisible to other processes, and are *never written back* to the underlying file — the exact semantics needed by program loaders and shared libraries.
- *`MAP_SHARED`:* Maps the shared physical page-cache frames directly. Modifications are immediately visible to all other processes mapping the file and are eventually flushed back to disk. Because the kernel does not guarantee *when* dirty pages reach storage, calling `msync(addr, len, MS_SYNC)` blocks until all modified pages are durably written to disk (whereas `MS_ASYNC` merely schedules the writeback).

#example("Tracing mmap() with MAP_PRIVATE vs. MAP_SHARED Across fork()")[
  Assume `data.bin` is a 4 KB file initially filled with `'A'` (so both byte `0` and byte `1` hold `'A'`). Trace what the parent prints and what remains on disk when the child modifies two distinct bytes (`p[0]` and `s[1]`):

  ```c
  int fd = open("data.bin", O_RDWR);
  char *p = mmap(NULL, 4096, PROT_READ | PROT_WRITE, MAP_PRIVATE, fd, 0);
  char *s = mmap(NULL, 4096, PROT_READ | PROT_WRITE, MAP_SHARED,  fd, 0);
  if (fork() == 0) {
      p[0] = 'X';
      s[1] = 'Y';
      msync(s, 4096, MS_SYNC);
      exit(0);
  }
  wait(NULL);
  printf("p[0]=%c, s[1]=%c\n", p[0], s[1]);
  ```

  - *`p[0] = 'X'` (`MAP_PRIVATE`):* Writing triggers a Copy-on-Write page fault in the child, giving the child a private physical frame containing `'X'`. Neither the parent's mapping `p` nor byte `0` of `data.bin` on disk is modified, so the parent deterministically prints `p[0]=A`.
  - *`s[1] = 'Y'` (`MAP_SHARED`):* Both parent and child map the *same* underlying page-cache frame. The child's store overwrites byte `1` in place, and `msync(s, 4096, MS_SYNC)` blocks until `'Y'` is flushed to `data.bin` on disk. Once `wait(NULL)` returns, the parent deterministically prints `s[1]=Y`, and `data.bin` on disk begins with `"AY"`.
]

To keep `read()`/`write()` automatically coherent with `mmap()` and avoid storing two duplicate copies of the same disk block in RAM (*double caching*), modern operating systems such as Linux implement a *unified buffer cache* (a single page cache shared by both virtual memory and file I/O). While this eliminates double caching, it introduces a memory-management trade-off: sustained heavy file I/O can fill most of RAM with cached file pages, causing LRU page reclamation to evict active anonymous process pages and trigger extra page faults.

=== Swap Space

While file-backed pages already have a home on disk, *anonymous memory* — such as a process's heap and stack — has no underlying file. When physical RAM runs low, virtual memory relies on *swap space* on secondary storage to hold evicted anonymous pages (paging out individual victim pages rather than whole processes). Because secondary storage is roughly three orders of magnitude slower than DRAM, swap acts as an overflow safety net rather than a substitute for RAM. Operating systems configure swap space in one of two ways:

- *Raw disk partition:* A dedicated partition reserved exclusively for swap. Because it bypasses file system metadata and block-mapping overhead, it delivers faster paging performance, yet its capacity is fixed and difficult to resize after partitioning.
- *Swap file:* A large file created inside a normal file system. It incurs slight file system lookup overhead, yet is far more flexible because administrators can create, grow, or shrink it dynamically without repartitioning.

// APPENDIX: C TRACING PATTERNS & FORMULA REFERENCE

= Appendix: C Tracing Patterns & Formula Reference

#chapter-intro[
  A compact reference of the six recurring C concurrency and memory tracing patterns alongside every essential quantitative formula from Chapters 1 through 9.
]

== A.1 Six Recurring C Tracing Patterns

=== 1. `fork()` Copy-on-Write Isolation & `wait()` Ordering

```c
int x = 7;
if (fork() == 0) {
    x += 10;
    printf("Child: %d\n", x);   // prints 17
} else {
    wait(NULL);
    printf("Parent: %d\n", x);  // prints 7
}
```

A forked child receives an independent virtual address space via Copy-on-Write, so modifying ordinary variables in the child never alters the parent's copy. Calling `wait(NULL)` in the parent forces the child's output to precede the parent's; omitting `wait(NULL)` allows both outputs to interleave in either order.

=== 2. `pthread_join()` Inside vs. Outside the Creation Loop

```c
// Sequential (broken parallelism): join inside creation loop
for (int i = 0; i < N; i++) {
    pthread_create(&tid[i], NULL, worker, NULL);
    pthread_join(tid[i], NULL);   // blocks before thread i+1 starts
}
// Concurrent: create all threads first, then join in a second loop
```

Placing `pthread_join()` inside the same loop as `pthread_create()` forces each thread to terminate before the next is even spawned, collapsing execution into sequential order. To run all `N` threads concurrently while still waiting for every thread to finish, issue all `pthread_create()` calls in one loop and all `pthread_join()` calls in a separate loop afterward.

=== 3. `__thread` Thread-Local Storage vs. Global vs. Stack Local

```c
int shared = 0;           // one shared copy across all threads
__thread int tls = 0;     // independent persistent copy per thread
void *worker(void *arg) {
    int local = 0;        // private per-invocation stack variable
    shared++; tls++; local++;
}
```

Every thread shares a single instance of an ordinary global or static variable, whereas stack locals are private to each function invocation and disappear on return. Qualifying a global or static variable with `__thread` grants each thread its own isolated copy that persists across function calls for the lifetime of that thread.

=== 4. Returning a Local Stack Pointer vs. Heap `malloc()`

```c
int *bad(void)  { int x = 42; return &x; }           // dangling pointer (UB)
int *good(void) { int *p = malloc(sizeof(int)); *p = 42; return p; }
```

Returning the address of a local variable produces a *dangling pointer* because that function's stack frame is reclaimed the instant it returns, leading to undefined behavior when dereferenced. Allocating on the heap with `malloc()` preserves the object across function returns until the caller explicitly calls `free()`.

=== 5. Ordinary Pipe Missing `close(fd[1])` Hang

```c
int fd[2];
char c;
pipe(fd);
if (fork() == 0) {
    close(fd[1]);                      // critical: close unused write end
    while (read(fd[0], &c, 1) > 0) {}  // returns 0 (EOF) only when all writers close
    close(fd[0]);
    _exit(0);
} else {
    close(fd[0]);                      // close unused read end
    write(fd[1], "hi", 2);
    close(fd[1]);                      // signals EOF to reader
    wait(NULL);                        // reap child cleanly
}
```

Reading from an ordinary pipe returns `0` (end-of-file) only after *every* open descriptor referencing the write end (`fd[1]`) has been closed across both parent and child. If the child reader forgets to close its own inherited copy of `fd[1]` — or if the parent writer fails to close `fd[1]` after writing — `read()` blocks indefinitely waiting for more bytes, preventing the child from exiting and causing the parent's `wait(NULL)` to hang as well.

=== 6. Unsynchronized `count++` Minimum Value of 2

```c
// Two threads each execute: for (int i = 0; i < N; i++) count++;
// Without a mutex, for any N >= 2, final count lies in [2, 2N].
```

Because `count++` compiles into three separate machine operations (load, increment, store), overlapping threads clobber each other's updates down to a theoretical minimum of `2` (for any $N >= 2$). Thread A loads `0` and stalls while Thread B finishes $N - 1$ iterations, then Thread A stores `1`; Thread B loads `1` and stalls while Thread A finishes its remaining $N - 1$ iterations, and Thread B's final store overwrites `count` with `2`.

#pagebreak()

== A.2 Essential Formula Reference

#table(
  columns: (1.2fr, 2.55fr, 1.55fr),
  table.header([Concept], [Formula], [Key Variables & Notes]),
  [CPU Utilization], [$U = "Busy Time" "/" "Total Time"$], [Fraction of elapsed time CPU performs useful work],
  [Amdahl's Law], [$"Speedup"(N) <= 1 slash (S + (1 - S) slash N)$], [$S$: serial fraction; ceiling $1 slash S$ as $N arrow.r infinity$],
  [CPU Scheduling Metrics], [$"TAT" = t_"comp" - t_"arr"$, $quad W = "TAT" - t_"burst"$\ $R = t_"first" - t_"arr"$], [Turnaround, waiting, and response time],
  [Internal Fragmentation], [$("Allocated" - "Requested") "/" "Allocated"$], [Wasted fraction inside fixed-size pages or blocks],
  [Cumulative 2-Level TLB EAT], [$"EAT" = h_1 t_1 + (1 - h_1) h_2 (t_1 + t_2)$\ $"" + (1 - h_1)(1 - h_2)(t_1 + t_2 + t_"mem")$], [Translation only (no data);\ check: $t_1 + (1 - h_1) t_2$\ $"" + (1 - h_1)(1 - h_2) t_"mem"$],
  [Multi-Level Paging Bit-Split], [$n = log_2("PageSize")$\ $b_"lvl" = n - log_2("PTESize")$], [Split $m - n$ VPN bits ($m$-bit VA); fill inner levels ($b_"lvl"$) first],
  [Demand-Paging EAT], [$"EAT" = (1 - p) times t_"mem" + p times t_"fault"$], [$p$: page-fault rate; convert $1 "ms" = 10^6 "ns"$],
  [Banker's Need Matrix], [$"Need"[i][k] = "Max"[i][k] - "Allocation"[i][k]$], [Safe if a sequence satisfies $"Need"[i] <= "Work"$],
  [HDD Access & Reliability], [$t_"access" = t_"seek" + t_"rot" + t_"xfer"$\ $"MTTF"_"array" = "MTTF" "/" N$], [Mechanical latency; $N$ non-redundant drives],
  [NAND GC Write Latency], [$t_"GC-write" = 2k times t_"copy" + t_"erase" + t_"write"$], [$k$ surviving valid pages relocated and restored],
  [Unix Combined Inode], [$k = "BlockSize" "/" "PtrSize"$\ $"MaxFileSize" = \(12 + k + k^2 + k^3\) times "BlockSize"$], [12 direct + single + double + triple indirect],
)
