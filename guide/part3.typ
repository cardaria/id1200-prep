= Chapter 6: Synchronization

#chapter-intro[
  Concurrent threads share an address space so they can cooperate at low cost, yet uncontrolled sharing silently corrupts data. This chapter builds synchronization from first principles, moving from hardware memory ordering and atomic instructions up to mutexes, semaphores, condition variables, and classic concurrency patterns.
]

== 6.1 Race Conditions and Data Races

When multiple threads execute concurrently — either interleaved by a preemptive scheduler on one core or truly in parallel across multiple cores — their instructions can mix in any order. A *race condition* occurs whenever the correctness of a program depends on the relative timing or interleaving of those threads. Even a single line of C code that looks indivisible in source form is usually several separate machine instructions underneath.

Consider a producer and consumer sharing a circular buffer tracked by an integer `count`, where the producer runs `count++` and the consumer runs `count--`. At the machine level, `count++` compiles into three distinct steps: load `count` from memory into a CPU register, add one to that register, and store the register back to memory.

If the consumer loads the same original value before the producer writes its update back, whichever thread stores last overwrites the other's work, leaving `count` permanently off by one. The same failure can happen inside an operating system kernel itself — for example, when two processes call `fork()` concurrently on a multiprocessor and both read the same `next_available_pid` before either increments it.

To reason systematically about memory corruption, we isolate a sharper concept called a *data race*. A data race occurs if and only if three conditions hold simultaneously:

1. *Concurrent access to the same location:* two or more threads access the same memory address concurrently.
2. *At least one write:* at least one of those accesses modifies the memory location (pure concurrent reads never race).
3. *No ordering synchronization:* no synchronization operation establishes a happens-before order between the accesses.

Breaking any single condition eliminates the data race. Giving each thread a private local copy (privatization) breaks the first condition; making shared data immutable breaks the second; adding locks, atomic operations, or memory ordering breaks the third.

#example("Why Two Concurrent Increments Can Yield a Final Value of 2")[
  Suppose `count` is initially `0`, and two threads `A` and `B` each execute `count++` exactly $N$ times without synchronization, where $N >= 2$. Intuitively one expects a final value of $2N$, yet the theoretical minimum final value is `2`.

  1. Thread `A` begins its first iteration: it loads `count = 0`, computes `0 + 1 = 1` in a register, and is preempted before storing.
  2. Thread `B` executes $N - 1$ full iterations uninterrupted, raising `count` from `0` to $N - 1$.
  3. Thread `A` resumes and performs its delayed store, writing `1` to `count` and wiping out all $N - 1$ of `B`'s updates.
  4. Thread `B` begins its final ($N$-th) iteration: it loads `count = 1`, computes `1 + 1 = 2`, and is preempted before storing.
  5. Thread `A` runs its remaining $N - 1$ iterations uninterrupted, raising `count` from `1` to $N$.
  6. Thread `B` resumes and performs its final store, writing `2` to `count` and wiping out `A`'s work. Both threads finish with `count == 2`.

  A final value of `1` is impossible for $N >= 2$. Whichever thread performs the very last store in the entire execution writes $v + 1$, where $v$ is the value it loaded. To write `1`, it would have had to load $v = 0$, which means zero stores had completed before that load — possible only on a thread's first iteration. Since $N >= 2$, that thread must still complete at least one subsequent iteration after storing `1`, contradicting the assumption that storing `1` was the final store.
]

== 6.2 The Critical-Section Problem

To prevent race conditions without forbidding shared state, threads coordinate access to shared variables by placing every read-modify-write sequence inside a *critical section* — a region of code that at most one thread may execute at a time. Each cooperating thread follows a standard four-part structure:

```c
do {
    /* entry section: request permission to enter */
    /* critical section: access shared state */
    /* exit section: announce departure */
    /* remainder section: unrelated local work */
} while (true);
```

Designing the entry and exit protocols is the *critical-section problem*. Any correct solution must satisfy three exact requirements:

1. *Mutual Exclusion:* if thread $T_i$ is executing in its critical section, no other thread may execute in its critical section at the same time.
2. *Progress:* if no thread is currently in its critical section and some threads wish to enter, only threads not executing in their remainder sections may participate in deciding which thread enters next, and that selection cannot be postponed indefinitely.
3. *Bounded Waiting:* once a thread has requested entry into its critical section, there must exist a finite upper bound on the number of times other threads are allowed to enter their critical sections before that request is granted.

Together, progress and bounded waiting belong to a broader class of system properties called *liveness* — guarantees that threads eventually make forward progress rather than stalling forever through deadlock, livelock, or starvation.

#note(title: "Exact Critical-Section Criteria")[
  Only *mutual exclusion*, *progress*, and *bounded waiting* are the three formal requirements for a critical-section solution. Terms such as "deadlock freedom" or "constant-time entry" are not among the three named criteria: progress already prevents entry-selection deadlock, and entry cannot be constant-time because a waiting thread must wait for the finite duration of another thread's critical section.
]

== 6.3 Peterson's Algorithm and Modern Hardware Reordering

Before looking at hardware instructions, it is instructive to see how far pure software can go. *Peterson's algorithm* solves the critical-section problem for two threads ($T_0$ and $T_1$) assuming finite critical sections and a sequentially consistent memory view. The threads share a boolean array `flags[2]` (expressing intent to enter) and an integer `turn` (politely yielding priority to the other thread):

```c
int turn;
bool flags[2] = {false, false};

// For thread me (0 or 1), with other = 1 - me:
flags[me] = true;       // announce intent to enter
turn = other;           // defer to the other thread
while (flags[other] && turn == other)
    ;                   // wait while other wants in and holds turn
/* critical section */
flags[me] = false;      // exit section
```

Under sequential consistency, all three properties hold cleanly. Mutual exclusion holds because both threads entering simultaneously would require `flags[0]` and `flags[1]` to be `true`, forcing `turn` to equal both `0` and `1` at the same time — impossible since `turn` holds a single value written last by one of the two threads.

Progress holds because a thread blocked in the `while` loop is released as soon as the occupant exits and sets its flag to `false`, and a thread in its remainder section leaves its flag `false` and never interferes. Bounded waiting holds because once `me` sets `turn = other`, at most one critical section by `other` can complete before `other` resets `flags[other] = false` (and if `other` tries to re-enter, it sets `turn = me`).

=== Why Peterson's Algorithm Fails on Modern CPUs

Modern compilers and multicore processors break Peterson's core assumption that memory operations become visible to all cores in program order. Because `flags[me] = true` and `turn = other` touch independent memory addresses with no data dependency between them, an optimizing compiler may emit them in reverse order, or an out-of-order CPU with private caches may reorder memory operations so that `turn = other` becomes visible to the other core before `flags[me] = true`.

Trace what happens if `T0` executes `turn = 1` before `flags[0] = true` becomes visible:

1. `T0` makes `turn = 1` visible while `flags[0]` is still `false`.
2. `T1` sets `flags[1] = true`, sets `turn = 0`, and evaluates `flags[0] && turn == 0`. Seeing `flags[0] == false`, `T1` enters the critical section.
3. `T0` now writes `flags[0] = true` and evaluates `flags[1] && turn == 1`. Seeing `turn == 0`, `T0` also enters the critical section, violating mutual exclusion.

=== Memory Barriers and Fences

Reordering happens at two distinct layers, and each requires its own fence. A *compiler memory barrier* (such as `asm volatile("" ::: "memory")` in GCC) forbids the compiler from moving loads or stores across the barrier, though it emits no CPU instruction and cannot constrain hardware reordering.

A *hardware memory barrier* (or fence, such as x86 `MFENCE` / `_mm_mfence()`) forces the processor core to complete all prior loads and stores and make them globally visible across caches before executing subsequent memory operations. Architectures vary in how aggressively they reorder: x86 provides a strongly ordered memory model, whereas ARM uses a weakly ordered model that freely reorders independent memory accesses unless fenced.

Memory barriers appear everywhere in lock-free coordination, most canonically in the producer–consumer *flag-and-data* pattern. Without barriers, a writer running `data = 42; ready = 1;` may expose `ready = 1` to another core before `data = 42` arrives, causing a spinning reader to observe stale data. Placing a release barrier before `ready = 1` and a matching acquire barrier after `while (!ready);` guarantees that `data` is visible before `ready` is read:

```c
// Writer (release)                // Reader (acquire)
data = 42;                         while (!ready);
memory_barrier();                  memory_barrier();
ready = 1;                         x = data;  // guaranteed 42
```

Inserting full memory barriers after `flags[me] = true` and after `turn = other` in Peterson's algorithm similarly restores mutual exclusion across multicore hardware, though real systems rely on hardware atomic instructions instead.

== 6.4 Hardware Atomic Instructions

Modern instruction sets provide indivisible *read-modify-write* (RMW) instructions that read a memory location, compute a new value, and write it back as a single atomic step with no visible intermediate state. In C11 (`<stdatomic.h>`), programmers access these operations portably alongside explicit `memory_order` qualifiers (such as `relaxed`, `acquire`, `release`, and `seq_cst`), because atomicity alone guarantees indivisibility of one operation, not ordering with neighboring memory accesses.

Two fundamental RMW primitives underpin almost all locks and lock-free structures:

```c
// Conceptual semantics (executed atomically by hardware)
bool test_and_set(bool *target) {
    bool old = *target;
    *target = true;
    return old;
}

int compare_and_swap(int *val, int expected, int new_val) {
    int old = *val;
    if (old == expected)
        *val = new_val;
    return old;
}
```

With `test_and_set`, a minimal lock loops `while (test_and_set(&lock));` until it observes `false` (meaning it was the sole thread that flipped `lock` from `false` to `true`), and releases with `lock = false`. With value-returning `compare_and_swap` (CAS), a thread loops `while (compare_and_swap(&lock, 0, 1) != 0);` and releases with `lock = 0`. With GCC's boolean built-in `__sync_bool_compare_and_swap(&lock, 0, 1)` — which returns `true` when the swap succeeds and `false` otherwise~— a thread spins with `while (!__sync_bool_compare_and_swap(&lock, 0, 1));` until it atomically transitions `lock` from `0` to `1`. Notice why the negation `!` is essential: if `!` is omitted when `lock == 0`, Thread 1 atomically flips `lock` to `1` and receives `true` (so it loops once), then on iteration 2 sees `lock == 1 != 0`, receives `false`, and exits the loop into the critical section — while any competing thread immediately sees `lock == 1 != 0`, receives `false`, and enters the critical section concurrently, breaking mutual exclusion.

Compare-and-swap is the most general primitive for building lock-free data structures, because it updates memory only when the current value matches an expected value (unlike `test_and_set`, which unconditionally writes `true`), and many CPUs also provide a direct atomic fetch-and-add instruction for simple counters.

== 6.5 Mutex Locks and Spinlocks

Application programmers rarely call raw atomic instructions directly. Instead, operating systems and threading libraries wrap them in a *mutex lock* exposing `acquire()` and `release()` (in Pthreads: `pthread_mutex_lock()` and `pthread_mutex_unlock()`). A mutex protects a critical section by ensuring that if the lock is already held, any other caller waits until the current holder calls `release()`. Crucially, a mutex carries *ownership*: only the thread that locked it may unlock it, and attempting to lock a standard (non-recursive) mutex a second time on the same thread causes immediate self-deadlock.

The main implementation choice is what a waiting thread does while the mutex is unavailable. A *spinlock* uses *busy-waiting*: the waiting thread loops continuously on an atomic test until the lock frees. Busy-waiting wastes CPU cycles and is catastrophic on a single-core machine, because the spinning thread burns its entire time quantum while preventing the lock holder from running to release the lock.

On a multiprocessor, however, a spinlock avoids the cost of putting a thread to sleep and later waking it — an overhead of at least two context switches (running to waiting/ready and back to running). Spinlocks are therefore preferred only for very short critical sections on multicore systems, where the expected hold time is shorter than two context switches. For longer critical sections, a *blocking mutex* moves waiting threads onto a sleep queue so the scheduler can give the CPU to useful work.

== 6.6 Semaphores

A *semaphore* $S$ generalizes a mutex from a binary lock to an integer counter accessed exclusively through two atomic operations: `wait(S)` (POSIX `sem_wait`) and `signal(S)` (POSIX `sem_post`). Conceptually, `wait(S)` decrements $S$ (waiting if $S <= 0$), while `signal(S)` increments $S$. POSIX provides unnamed semaphores (`sem_init` / `sem_destroy`) for threads within a process or shared memory, and named semaphores (`sem_open` / `sem_unlink`) shared across unrelated processes.

Semaphores come in two flavors with distinct roles. A *counting semaphore* ranges over an unrestricted integer domain and manages a pool of $N$ identical resource instances (initialized to $N$; each `wait` claims one instance and each `signal` returns one).

A *binary semaphore* takes only the values `0` and `1`. Although a binary semaphore initialized to `1` can enforce mutual exclusion, it differs from a mutex in one vital respect: it has no ownership, so *any* thread may call `signal()`. Initializing a binary semaphore to `0` therefore enforces event ordering across threads: if `T1` runs `C1; signal(S);` and `T2` runs `wait(S); C2;`, then `C1` is guaranteed to finish before `C2` begins.

#note(title: "Mutex Ownership vs. Binary Semaphores")[
  A mutex is owned by the thread that locks it and must be unlocked by that same thread, enabling kernel features such as priority inheritance. A binary semaphore has no owner — one thread may call `wait()` while a different thread calls `signal()` — making semaphores well suited for cross-thread signaling as well as resource counting.
]

=== Avoiding Races and Busy-Waiting in Semaphore Implementations

A naive busy-waiting semaphore written as `while (S <= 0); S--;` is broken because testing `S <= 0` and decrementing `S` are not atomic together: when `S == 1`, two threads can both exit the loop and decrement `S` into negative territory simultaneously. A spinning implementation must combine the check and decrement in a CAS loop (`if (v > 0 && CAS(&S, v, v - 1)) break;`).

To eliminate busy-waiting altogether, operating systems pair the integer counter with a waiting queue of process/thread control blocks (`S->list`):

```c
typedef struct {
    int value;
    struct pcb *list;
} semaphore;

void wait(semaphore *S) {
    S->value--;
    if (S->value < 0) {
        enqueue(S->list, current_thread);
        sleep();          // move thread to waiting state
    }
}

void signal(semaphore *S) {
    S->value++;
    if (S->value <= 0) {
        struct pcb *P = dequeue(S->list);
        wakeup(P);        // move P to ready queue
    }
}
```

Both functions must execute atomically so that two threads cannot run `wait` and `signal` on the same semaphore simultaneously. Notice the asymmetric comparisons: `wait` blocks when `S->value < 0`, whereas `signal` wakes a sleeper when `S->value <= 0`. When a single thread is sleeping, `S->value` is `-1`; calling `signal` increments it from `-1` to `0`, which satisfies `<= 0` and wakes that waiting thread.

#formula("Wait-Queue Semaphore Invariant")[
  When `S->value` $>= 0$, its value equals the number of immediately available resource units and zero threads are blocked. When `S->value` $< 0$, its magnitude |`S->value`| equals the exact number of threads currently sleeping in `S->list`.
]

== 6.7 Condition Variables

When a thread must wait for a general shared-state predicate to become true (such as a buffer becoming non-empty or a variable matching a target value), Pthreads pairs a `pthread_mutex_t` with one or more `pthread_cond_t` *condition variables*. Rather than busy-waiting, a thread whose predicate is not yet satisfied sleeps on a condition queue until another thread updates the shared state and calls `pthread_cond_signal()` (waking one waiting thread) or `pthread_cond_broadcast()` (waking all waiting threads).

The Pthread call `pthread_cond_wait(&cond, &mutex)` obeys a precise three-part contract:

1. The caller *must already hold* `mutex` before calling `pthread_cond_wait`.
2. Inside the call, the runtime *atomically releases `mutex` and puts the thread to sleep* on `cond`. Atomicity is essential: if unlocking and sleeping were separate steps, another thread could signal the condition in between and the wakeup would be lost forever. Releasing `mutex` while asleep is equally essential so another thread can acquire `mutex`, update the shared state, and signal.
3. Before `pthread_cond_wait` returns, the thread *reacquires `mutex`*.

Crucially, callers must *always* wrap `pthread_cond_wait` in a `while (!condition)` loop — never an `if` statement. Because `pthread_cond_signal` moves a waiting thread to the ready queue without immediately handing it the CPU or the mutex, another thread can acquire `mutex` first and modify the shared state before the awakened thread reacquires `mutex`. Re-checking the predicate in a `while` loop guarantees that the condition genuinely holds when the thread proceeds.

#table(
  columns: (1.35fr, 1.05fr, 1.0fr, 1.8fr),
  table.header([Primitive], [State / Value], [Ownership], [Primary Use Case]),
  [Mutex], [Locked / unlocked], [Yes], [Protecting a critical section],
  [Binary semaphore], [`0` or `1`], [No], [Cross-thread event ordering or simple lock],
  [Counting semaphore], [Integer ($<= N$)], [No], [Managing a pool of $N$ identical resources],
  [Condition variable], [Wait queue + predicate], [Paired mutex], [Sleeping until a shared state predicate holds],
)

== 6.8 Three Classic Synchronization Problems

Three classical problems test whether synchronization primitives are combined correctly without introducing races, deadlock, or starvation.

=== Producer–Consumer (Circular Buffer)

A fixed-size circular array `buffer[BUFFER_SIZE]` and an integer `counter` (initially `0`) are shared between a producer inserting items and a consumer removing them. In the single-producer, single-consumer setup, `buffer[]`, `counter`, and `BUFFER_SIZE` are *shared*, whereas `in` and `next_produced` are *private* to the producer and `out` and `next_consumed` are *private* to the consumer. Both indices advance modulo capacity via #box[`in = (in + 1) % BUFFER_SIZE`] and #box[`out = (out + 1) % BUFFER_SIZE`]:

```c
// Shared: item buffer[BUFFER_SIZE]; int counter = 0;
// Producer private: int in = 0; item next_produced;
// Consumer private: int out = 0; item next_consumed;

// Producer                              // Consumer
while (true) {                           while (true) {
    /* produce next_produced */              while (counter == 0)
    while (counter == BUFFER_SIZE)               ; // wait while empty
        ; // wait while full                 next_consumed = buffer[out];
    buffer[in] = next_produced;              out = (out + 1) % BUFFER_SIZE;
    in = (in + 1) % BUFFER_SIZE;             counter--;
    counter++;                               /* consume next_consumed */
}                                        }
```

Although `in` and `out` are private to their respective threads, this unsynchronized circular buffer has two flaws: the `while` loops waste CPU cycles via busy-waiting, and concurrent `counter++` and `counter--` create a race condition because each compiles into three non-atomic machine steps (load, add or subtract, store), allowing interleaved updates to overwrite each other. Guarding shared state with a mutex and waiting on a condition variable eliminates both the race and the busy-waiting.

#example("Why Condition Variables Require while Instead of if")[
  Suppose shared variables `a` and `b` are guarded by `mutex`, and a waiting thread `T1` must pause until `a == b`. If `T1` mistakenly writes `if (a != b)` instead of `while (a != b)`:

  ```c
  pthread_mutex_lock(&mutex);
  if (a != b)                              // BUG: must be while (a != b)
      pthread_cond_wait(&cond, &mutex);
  /* proceeds assuming a == b */
  pthread_mutex_unlock(&mutex);
  ```

  Trace an interleaving with three threads (`T1`, `T2`, `T3`) starting from `a = 0, b = 1`:

  1. `T1` acquires `mutex`, sees `a != b`, calls `pthread_cond_wait(&cond, &mutex)`, atomically releases `mutex`, and sleeps on `cond`.
  2. `T2` acquires `mutex`, sets `a = 1` (making `a == b`), calls `pthread_cond_signal(&cond)` (marking `T1` runnable), and releases `mutex`.
  3. Before `T1` is scheduled to reacquire `mutex`, `T3` acquires `mutex`, alters the shared state (for example, updating `b = 2` so `a != b` again), and releases `mutex`.
  4. `T1` now reacquires `mutex` and returns from `pthread_cond_wait`. Because `T1` used `if`, it skips rechecking `a != b` and proceeds even though `a == 1 != b == 2`.

  Replacing `if (a != b)` with `while (a != b)` fixes the bug: upon returning from `pthread_cond_wait`, `T1` re-tests `a != b` while holding `mutex`, sees the condition no longer holds, and goes back to sleep until another thread restores `a == b` and signals `cond`.
]

=== Readers–Writers (First Problem)

When multiple threads share a database or lookup table, allowing many readers to read concurrently improves throughput, provided writers still receive exclusive access. The *first readers–writers problem* enforces a *readers-first* policy: no reader is kept waiting unless a writer currently holds exclusive access. It uses two binary semaphores (`read_mutex = 1` and `rw_mutex = 1`) and a shared integer `read_count = 0`:

```c
// Reader                                   // Writer
wait(read_mutex);                           wait(rw_mutex);
read_count++;                               /* write shared data */
if (read_count == 1)                        signal(rw_mutex);
    wait(rw_mutex);
signal(read_mutex);

/* read shared data */

wait(read_mutex);
read_count--;
if (read_count == 0)
    signal(rw_mutex);
signal(read_mutex);
```

Notice the exact contention scope of each semaphore: *all readers* contend on `read_mutex` (exclusively to protect updates to `read_count`), whereas *one reader* — specifically the *first* reader entering (`read_count == 1`) and the *last* reader leaving (`read_count == 0`) — *and all writers* contend on `rw_mutex`. Writers never touch `read_mutex`. Because newly arriving readers can continue entering while `read_count >= 1`, a steady stream of readers can starve waiting writers indefinitely. (A symmetrical *writers-first* policy blocks new readers once a writer arrives, shifting the starvation risk onto readers.)

#example("Tracing read_mutex vs. rw_mutex in First Readers–Writers")[
  Start with `read_mutex = 1`, `rw_mutex = 1`, and `read_count = 0`.

  1. *Reader 1 arrives:* acquires `read_mutex`, increments `read_count` to `1`, sees `read_count == 1` so acquires `rw_mutex` (blocking any future writers), releases `read_mutex`, and starts reading.
  2. *Reader 2 arrives:* acquires `read_mutex`, increments `read_count` to `2`, skips `wait(rw_mutex)` because `read_count != 1`, releases `read_mutex`, and reads concurrently with Reader 1.
  3. *Writer 1 arrives:* calls `wait(rw_mutex)` and blocks because Reader 1 locked `rw_mutex`. Notice `Writer 1` never touches `read_mutex`.
  4. *Reader 1 finishes:* acquires `read_mutex`, decrements `read_count` to `1`, leaves `rw_mutex` locked because Reader 2 is still reading, and releases `read_mutex`.
  5. *Reader 2 finishes:* acquires `read_mutex`, decrements `read_count` to `0`, calls `signal(rw_mutex)` to wake `Writer 1`, and releases `read_mutex`.

  If `read_mutex` were omitted, two readers entering together when `read_count == 0` could increment `read_count` to `1` and `2` before the first reader executes `wait(rw_mutex)`. The second reader would skip `wait(rw_mutex)` and begin reading while a writer still held `rw_mutex` and was modifying the data.
]

=== Dining Philosophers

Five philosophers sit around a circular table with one fork between each adjacent pair. Each philosopher thinks, picks up both neighboring forks to eat, and puts them down. The naive protocol — pick up left fork, then pick up right fork — deadlocks as soon as all five philosophers grab their left fork simultaneously, leaving everyone waiting forever for a right fork held by their neighbor.

Two clean designs eliminate this deadlock:

- *Total fork ordering (breaking Circular Wait):* number the forks `0` through `4` and require every philosopher to pick up their lower-numbered fork before their higher-numbered fork (so Philosopher `4` picks up fork `0` before fork `4`), making a wait cycle impossible.
- *Atomic pickup with mutex and condition variables (breaking Hold and Wait):* track each philosopher's state (`THINKING`, `HUNGRY`, `EATING`) in `state[5]` under a single `mutex`, with one condition variable `cond[5]` per philosopher:

```c
enum { THINKING, HUNGRY, EATING } state[5];
pthread_mutex_t mutex = PTHREAD_MUTEX_INITIALIZER;
pthread_cond_t cond[5];

#define LEFT(i)  (((i) + 4) % 5)
#define RIGHT(i) (((i) + 1) % 5)

void test(int i) {
    if (state[LEFT(i)] != EATING && state[i] == HUNGRY && state[RIGHT(i)] != EATING) {
        state[i] = EATING;
        pthread_cond_signal(&cond[i]);
    }
}

void pickup(int i) {                            void putdown(int i) {
    pthread_mutex_lock(&mutex);                     pthread_mutex_lock(&mutex);
    state[i] = HUNGRY;                              state[i] = THINKING;
    test(i);                                        test(LEFT(i));
    while (state[i] != EATING)                      test(RIGHT(i));
        pthread_cond_wait(&cond[i], &mutex);        pthread_mutex_unlock(&mutex);
    pthread_mutex_unlock(&mutex);               }
}
```

In `pickup(i)`, a hungry philosopher transitions to `EATING` — claiming both forks atomically — only when neither neighbor is eating; otherwise it sleeps on `cond[i]` without holding either fork until a departing neighbor calls `putdown` and wakes it via `test()`. This eliminates deadlock completely, though starvation remains theoretically possible if a philosopher's two neighbors alternate eating.

== 6.9 Priority Inversion and Priority Inheritance

Although priority inversion is introduced with CPU scheduling, it is routinely tested alongside mutex synchronization on final exams. Synchronization locks can interact badly with preemptive priority scheduling. Suppose a system has three threads with priorities $L < M < H$ (low, medium, and high):

1. Low-priority thread $L$ acquires a mutex `lock_A` and enters its critical section.
2. High-priority thread $H$ becomes ready, preempts $L$, attempts to acquire `lock_A`, and blocks because $L$ still holds it.
3. Before $L$ can finish its critical section and unlock `lock_A`, medium-priority thread $M$ (which does not use `lock_A` at all) becomes ready and preempts $L$.

Because $M$ outranks $L$, the scheduler runs $M$ for as long as $M$ wants the CPU, preventing $L$ from releasing `lock_A`. Effectively, a medium-priority thread delays a high-priority thread indefinitely — a liveness failure known as *priority inversion*.

The standard solution is the *priority inheritance protocol*. Whenever a high-priority thread $H$ blocks waiting for a mutex held by a lower-priority thread $L$, the kernel temporarily elevates $L$'s effective priority to match $H$'s priority. Medium-priority thread $M$ can no longer preempt $L$; $L$ swiftly completes its critical section, releases `lock_A`, and immediately reverts to its original low priority, allowing $H$ to acquire `lock_A` and run without unbounded delay.

= Chapter 7: Deadlocks

#chapter-intro[
  A system deadlocks when a group of threads wait forever for resources held by one another. This chapter establishes the exact conditions that make deadlock possible, explains how to analyze resource graphs, and presents the four engineering strategies — prevention, avoidance, detection, and recovery.
]

== 7.1 Deadlock, Livelock, and Starvation

A *deadlock* is a permanent standstill in which every thread in a set is blocked waiting for an event — typically the release of a lock or resource — that can only be triggered by another blocked thread in that same set. In its simplest form, thread `T0` locks `lock_X` and requests `lock_Y` while thread `T1` locks `lock_Y` and requests `lock_X`. Whether deadlock occurs on a given run is schedule-dependent: if `T0` finishes before `T1` starts, both complete cleanly, which makes deadlocks notoriously hard to catch through testing alone.

Deadlock is distinct from two other liveness failures. In *livelock*, threads are not blocked at all — they actively run and change state, yet make zero forward progress because they repeatedly undo each other's work (for example, two threads calling `pthread_mutex_trylock()`, releasing their first lock on failure, and immediately retrying in lockstep). Livelock is typically broken by inserting a *random backoff delay* before retrying. In *starvation* (indefinite blocking), one thread waits indefinitely because the scheduling or locking policy continuously favors other threads, even though the system as a whole continues making progress.

== 7.2 The Four Necessary Conditions for Deadlock

Deadlock cannot happen by accident under arbitrary circumstances; it arises *only* when four necessary conditions hold simultaneously:

1. *Mutual Exclusion:* at least one resource is held in a non-sharable mode, so only one thread may use it at a time.
2. *Hold and Wait:* a thread currently holds at least one resource while waiting to acquire additional resources held by other threads.
3. *No Preemption:* resources cannot be forcibly taken away from a thread; they are released only voluntarily after the thread finishes with them.
4. *Circular Wait:* there exists a closed chain of waiting threads $T_0, T_1, dots, T_(n-1)$ such that $T_0$ waits for a resource held by $T_1$, $T_1$ waits for a resource held by $T_2$, and $T_(n-1)$ waits for a resource held by $T_0$.

All four conditions are *necessary* — if a system design guarantees that even one of them can never hold, deadlock is mathematically impossible.

#table(
  columns: (1.2fr, 1.9fr, 1.9fr),
  table.header([Necessary Condition], [Meaning], [How Prevention Breaks It]),
  [Mutual Exclusion], [At least one non-sharable resource], [Make resources sharable (generally not practical)],
  [Hold and Wait], [Hold one resource while waiting], [Request all upfront, or hold none when requesting],
  [No Preemption], [Resources released only voluntarily], [Reclaim from waiting threads],
  [Circular Wait], [Closed cycle of waiting threads], [Enforce strict global resource ordering],
)

== 7.3 Resource-Allocation Graphs (RAG)

A *resource-allocation graph* $G = (V, E)$ models deadlocks visually. The vertex set $V$ splits into two kinds of nodes: *threads* (or processes) $T_1, dots, T_n$ drawn as circles, and *resource types* $R_1, dots, R_m$ drawn as rectangles containing one dot for each available instance of that resource. Two kinds of directed edges connect them:

- A *request edge* $T_i arrow.r R_j$ indicates that thread $T_i$ has requested an instance of resource type $R_j$ and is currently waiting for it.
- An *assignment edge* $R_j arrow.r T_i$ (drawn from a specific dot inside $R_j$) indicates that one instance of $R_j$ is currently allocated to thread $T_i$.

Analyzing whether a snapshot is deadlocked follows a sharp graph-theoretic rule that depends on whether resource types have one instance or multiple instances.

#formula("Resource-Allocation Graph Decision Rule")[
  - *No cycle* in the RAG $arrow.r.double$ *guaranteed no deadlock*.
  - *Cycle* and *every resource type has a single instance* $arrow.r.double$ *guaranteed deadlock* (cycle is both necessary and sufficient).
  - *Cycle* and *resource types have multiple instances* $arrow.r.double$ *deadlock is possible, not certain* (cycle is necessary, not sufficient). Check whether any thread outside the cycle holds an instance of a needed resource and can complete to break the cycle.
]

The multi-instance distinction is essential: a cycle merely shows that some threads are waiting in a loop, not that *every* instance of the needed resources is trapped inside that loop.

#example("Multi-Instance RAG: Breakable Cycle vs. True Deadlock", breakable: true)[
  #block(sticky: true)[Compare two systems whose resource-allocation graphs both contain directed cycles.]

  #block(breakable: false)[
    *Case A (Cycle without deadlock):* Suppose $R_1$ has 2 instances and $R_2$ has 2 instances, with assignments $R_1 arrow.r T_2$, $R_1 arrow.r T_3$, $R_2 arrow.r T_1$, $R_2 arrow.r T_4$ and requests $T_1 arrow.r R_1$, $T_3 arrow.r R_2$ (forming cycle $T_1 arrow.r R_1 arrow.r T_3 arrow.r R_2 arrow.r T_1$).

    #fig-rag-cycle()
    Although $T_1$ and $T_3$ form a cycle, $T_2$ holds the second instance of $R_1$ and has no outgoing request edge (and likewise $T_4$ holds the second instance of $R_2$ while waiting for nothing). When $T_2$ finishes and releases its instance of $R_1$, $T_1$ acquires $R_1$, completes, and releases $R_2$, allowing $T_3$ to finish. Because the cycle can be broken without preemption, the system is *not* deadlocked.
  ]

  #block(breakable: false)[
    *Case B (Cycles with true deadlock):* Suppose $R_1$ has 1 instance, $R_2$ has 2 instances, and $R_3$ has 1 instance, with assignments $R_1 arrow.r T_2$, $R_2 arrow.r T_1$, $R_2 arrow.r T_2$, $R_3 arrow.r T_3$ and requests $T_1 arrow.r R_1$, $T_2 arrow.r R_3$, $T_3 arrow.r R_2$.
    ```text
    Assignments:  R1 -> T2,  R2 -> T1,  R2 -> T2,  R3 -> T3
    Requests:     T1 -> R1,  T2 -> R3,  T3 -> R2
    Cycles:       T1 -> R1 -> T2 -> R3 -> T3 -> R2 -> T1
                  T2 -> R3 -> T3 -> R2 -> T2
    ```
    Check every thread holding an instance of $R_1$, $R_2$, or $R_3$: $T_1$ is blocked on $R_1$, $T_2$ is blocked on $R_3$, and $T_3$ is blocked on $R_2$. No unblocked thread holds any instance that could free the cycle, so $\{T_1, T_2, T_3\}$ are permanently *deadlocked*.
  ]
]

== 7.4 Deadlock Prevention

Operating systems handle deadlocks through four broad strategies: *prevention*, *avoidance*, *detection*, and *recovery*.

*Deadlock prevention* rules out deadlocks structurally at design time by breaking at least one of the four necessary conditions:

- *Breaking Mutual Exclusion:* make resources sharable wherever possible. This is generally not practical because many resources are intrinsically non-sharable.
- *Breaking Hold and Wait:* require every thread either to acquire all its resources atomically before starting, or to release every held resource before requesting any new one. The Dining Philosophers `pickup`/`putdown`/`test` solution in Section 6.8 applies this strategy directly: under a single mutex, a hungry philosopher either claims both forks atomically when neither neighbor is eating, or sleeps on `cond[i]` holding none, so no philosopher ever holds one fork while waiting for the other. In general, breaking Hold and Wait can suffer from low resource utilization (resources sit idle while reserved) and potential starvation if a thread needs several popular resources simultaneously.
- *Breaking No Preemption:* if a thread holding resources requests another resource that is currently unavailable, implicitly release all resources it already holds and make it reacquire the full set later. This strategy is practical mainly for simple resource allocations, where revoking and re-allocating resources is straightforward.
- *Breaking Circular Wait:* assign every resource type a unique number via a strict total ordering $f(R_i)$ and require all threads to acquire resources strictly in increasing order of $f$. Suppose for contradiction that a cycle $T_1 arrow.r R_1 arrow.r T_2 arrow.r dots arrow.r T_k arrow.r R_k arrow.r T_1$ existed. Following the chain of holdings and requests yields $f(R_1) < f(R_2) < dots < f(R_k) < f(R_1)$, which is impossible. Imposing a global lock-acquisition ordering is by far the most practical prevention technique in real operating system kernels and multithreaded software.

== 7.5 Deadlock Avoidance and Banker's Algorithm

Prevention can restrict concurrency more than necessary. *Deadlock avoidance* takes a dynamic approach: every process declares its *maximum resource needs* in advance, and before granting any resource request, the operating system checks whether the resulting allocation keeps the system in a *safe state*.

A state is *safe* if there exists at least one ordering of all processes — a *safe sequence* $chevron.l P_1, P_2, dots, P_n chevron.r$ — such that for every $P_i$, the remaining resources $P_i$ may still request can be satisfied by the currently available resources plus all resources held by the earlier processes $P_1, dots, P_(i-1)$. Even if every process subsequently demands its full maximum claim, the OS can still guide them all to completion in that order without deadlocking.

#fig-safe-unsafe()

#note(title: "Unsafe Does Not Mean Deadlocked")[
  Every safe state is guaranteed free of deadlock, and every deadlocked state is unsafe, so $"Deadlocked" subset "Unsafe"$. However, an *unsafe* state is not necessarily deadlocked: it merely means the OS can no longer guarantee that future requests will avoid deadlock (if processes happen to release resources before asking for their full maximums, the system may still finish). Deadlock avoidance simply refuses to cross from safe into unsafe.
]

=== Single-Instance Avoidance: RAG with Claim Edges

When every resource type has only a single instance, avoidance extends the RAG with dashed *claim edges* $P_i ⇢ R_k$ indicating that $P_i$ may request $R_k$ in the future. When $P_i$ actually requests $R_k$, the claim edge becomes a request edge; when $R_k$ is released, the assignment edge reverts to a claim edge.

Before granting a request (turning $P_i arrow.r R_k$ into $R_k arrow.r P_i$), the OS checks whether the resulting graph contains any cycle *including claim edges*. If no cycle forms, the state is safe and the allocation is granted; if a cycle forms, the state is unsafe and $P_i$ must wait.

=== Multi-Instance Avoidance: Banker's Algorithm

For $n$ processes and $m$ multi-instance resource types, *Banker's Algorithm* maintains four structures: `Available[m]` (currently free instances of each type), `Max[n][m]` (maximum demand declared by each process), `Allocation[n][m]` (instances currently held by each process), and `Need[n][m]` (remaining maximum demand).

#formula("Banker's Need Matrix and Safe Sequence Condition")[
  $ "Need"[i][k] = "Max"[i][k] - "Allocation"[i][k] $
  A sequence $chevron.l P_(i_1), P_(i_2), dots, P_(i_n) chevron.r$ is safe if, for each step $r = 1, dots, n$:
  $ "Need"[i_r] <= "Available" + sum_(j=1)^(r-1) "Allocation"[i_j] $
]

Vector inequality $X <= Y$ holds if and only if $X[k] <= Y[k]$ for *every* resource type $k$. Banker's Algorithm consists of two tightly coupled procedures:

1. *Safety Algorithm:* Initialize vector `Work = Available` and boolean array `Finish[0..n-1] = false`. Repeatedly search for an index $j$ such that `Finish[j] == false` and `Need[j] <= Work`. Whenever one is found, simulate its completion by setting `Work = Work + Allocation[j]` and `Finish[j] = true`, then repeat. When no more such processes exist, the state is *safe* if and only if `Finish[i] == true` for all $i$.
2. *Resource-Request Algorithm:* When process $P_i$ submits a request vector `Request[i]`:
   - *Step 1 (Claim check):* verify `Request[i] <= Need[i]`. If not, raise an error because $P_i$ exceeded its declared maximum claim.
   - *Step 2 (Availability check):* verify `Request[i] <= Available`. If not, $P_i$ must wait until enough instances are freed.
   - *Step 3 (Tentative allocation and safety check):* pretend to grant the request by computing `Available' = Available - Request[i]`, `Allocation'[i] = Allocation[i] + Request[i]`, and `Need'[i] = Need[i] - Request[i]`, then run the Safety Algorithm on this trial state. If the trial state is *safe*, commit the allocation; if *unsafe*, roll back the trial changes and make $P_i$ wait.

#example("Complete Banker's Algorithm Trace (Granted vs. Denied Request)", breakable: true)[
  #block(breakable: false)[
    Consider four processes `{P0, P1, P2, P3}` sharing three resource types with total instances #box[`A = 10`], #box[`B = 6`], #box[`C = 7`]. At time $t_0$:

    #table(
      columns: (0.9fr, 1.4fr, 1.4fr, 1.4fr),
      align: center,
      table.header([Process], [Allocation (A B C)], [Max (A B C)], [Need = Max $-$ Alloc]),
      [`P0`], [`1  0  2`], [`4  2  3`], [`3  2  1`],
      [`P1`], [`2  1  1`], [`5  3  2`], [`3  2  1`],
      [`P2`], [`3  2  1`], [`6  3  4`], [`3  1  3`],
      [`P3`], [`1  1  2`], [`2  3  3`], [`1  2  1`],
    )
  ]

  #block(breakable: false)[
    *Initial Available and Safety Check:* Summing the `Allocation` columns gives #box[`(7, 4, 6)`], so #box[`Available = (10, 6, 7) - (7, 4, 6) = (3, 2, 1)`]. Starting with #box[`Work = (3, 2, 1)`]:
    - `P3` has `Need (1, 2, 1) <= (3, 2, 1)` $arrow.r$ `Work = (3, 2, 1) + (1, 1, 2) = (4, 3, 3)`.
    - `P0` has `Need (3, 2, 1) <= (4, 3, 3)` $arrow.r$ `Work = (4, 3, 3) + (1, 0, 2) = (5, 3, 5)`.
    - `P1` has `Need (3, 2, 1) <= (5, 3, 5)` $arrow.r$ `Work = (5, 3, 5) + (2, 1, 1) = (7, 4, 6)`.
    - `P2` has `Need (3, 1, 3) <= (7, 4, 6)` $arrow.r$ `Work = (7, 4, 6) + (3, 2, 1) = (10, 6, 7)`.

    All processes finish along the safe sequence $chevron.l "P3", "P0", "P1", "P2" chevron.r$, confirming the initial state is safe.
  ]

  #block(breakable: false)[
    *Test 1 — `P0` requests `(2, 0, 1)` (Granted):* Both #box[`(2, 0, 1) <= Need[P0] = (3, 2, 1)`] and #box[`(2, 0, 1) <= Available = (3, 2, 1)`] hold. The trial state sets #box[`Available' = (1, 2, 0)`], #box[`Allocation'[P0] = (3, 0, 3)`], and #box[`Need'[P0] = (1, 2, 0)`]. Running the safety check from #box[`Work = (1, 2, 0)`]:
    - `P0` satisfies `(1, 2, 0) <= (1, 2, 0)` $arrow.r$ `Work = (4, 2, 3)`.
    - `P3` satisfies `(1, 2, 1) <= (4, 2, 3)` $arrow.r$ `Work = (5, 3, 5)`.
    - `P1` satisfies `(3, 2, 1) <= (5, 3, 5)` $arrow.r$ `Work = (7, 4, 6)`.
    - `P2` satisfies `(3, 1, 3) <= (7, 4, 6)` $arrow.r$ `Work = (10, 6, 7)`.

    A safe sequence $chevron.l "P0", "P3", "P1", "P2" chevron.r$ exists, so the OS *grants* `P0`'s request immediately.
  ]

  #block(breakable: false)[
    *Test 2 — Starting from original $t_0$, `P2` requests `(2, 0, 1)` (Denied):* Both #box[`(2, 0, 1) <= Need[P2] = (3, 1, 3)`] and #box[`(2, 0, 1) <= Available = (3, 2, 1)`] hold. The trial state sets #box[`Available' = (1, 2, 0)`], #box[`Allocation'[P2] = (5, 2, 2)`], and #box[`Need'[P2] = (1, 1, 2)`]. With #box[`Work = (1, 2, 0)`], every process still needs at least 1 unit of `C` (#box[`P0: 1`], #box[`P1: 1`], #box[`P2: 2`], #box[`P3: 1`]), while `Work` has `0` units of `C`. No process can finish, so the trial state is *unsafe*. The OS rolls back the trial allocation and forces `P2` to wait.
  ]
]

== 7.6 Deadlock Detection and Recovery

When declaring maximum resource claims upfront is unrealistic, a system can allow deadlocks to form, periodically run a *detection algorithm* to discover them, and then invoke a *recovery* mechanism.

=== Detection Algorithms

For *single-instance resources*, the OS collapses resource nodes out of the RAG to construct a *wait-for graph*: a directed edge $P_i arrow.r P_j$ exists if and only if $P_i$ is waiting for a resource currently held by $P_j$ (i.e., $P_i arrow.r R_q arrow.r P_j$ in the RAG). A deadlock exists if and only if the wait-for graph contains a cycle.

For *multi-instance resources*, the OS runs a Banker-like matrix algorithm that requires no advance `Max` claims — only `Available`, `Allocation`, and each process's current outstanding `Request` matrix:

1. Initialize `Work = Available`. For each process $i$, set `Finish[i] = false` if `Allocation[i] != 0` (the process holds resources that others might need), and set `Finish[i] = true` if `Allocation[i] == 0`.
2. Find an index $j$ with `Finish[j] == false` and `Request[j] <= Work`.
3. Optimistically assume $P_j$ completes without making further requests: set `Work = Work + Allocation[j]` and `Finish[j] = true`, then repeat Step 2.
4. When no more processes qualify, every process $P_i$ with `Finish[i] == false` is *deadlocked*.

#example("Multi-Instance Deadlock Detection (Deadlock-Free vs. Deadlocked)")[
  Consider four processes `{P0, P1, P2, P3}` sharing three resource types `A`, `B`, `C` with #box[`Available = (0, 1, 0)`]:

  #table(
    columns: (0.9fr, 1.8fr, 1.8fr),
    align: center,
    table.header([Process], [Allocation (A B C)], [Request (A B C)]),
    [`P0`], [`0  0  0`], [`0  0  0`],
    [`P1`], [`2  0  1`], [`0  1  0`],
    [`P2`], [`1  1  0`], [`1  0  2`],
    [`P3`], [`0  0  2`], [`2  1  1`],
  )

  *Case 1 (Deadlock-free):* Initialize `Work = (0, 1, 0)` and `Finish = {true, false, false, false}` (`Finish[P0] = true` immediately because `Allocation[P0] = (0, 0, 0)`).
  - `P1`: `Request (0, 1, 0) <= (0, 1, 0)` $arrow.r$ `Work = (2, 1, 1)`, `Finish[P1] = true`.
  - `P3`: `Request (2, 1, 1) <= (2, 1, 1)` $arrow.r$ `Work = (2, 1, 3)`, `Finish[P3] = true`.
  - `P2`: `Request (1, 0, 2) <= (2, 1, 3)` $arrow.r$ `Work = (3, 2, 3)`, `Finish[P2] = true`.

  Every process finishes (`Finish[i] = true` for all $i$, completion order $chevron.l "P1", "P3", "P2" chevron.r$ with `P0` already finished), so the system is *not deadlocked*.

  *Case 2 (Deadlock after changing one `Request` row):* Now change `P1`'s `Request` from #box[`(0, 1, 0)`] to #box[`(0, 1, 1)`]. Starting again with #box[`Work = (0, 1, 0)`] and `Finish = {true, false, false, false}`, every unfinished process requires at least 1 unit of `C` (#box[`P1: (0, 1, 1)`], #box[`P2: (1, 0, 2)`], #box[`P3: (2, 1, 1)`]), while `Work` holds `0` units of `C`. No process satisfies `Request[j] <= Work`, so the algorithm stops with #box[`Finish = {true, false, false, false}`]: `{P1, P2, P3}` are *deadlocked*, while `P0` is not.
]

=== Recovery from Deadlock

Once detection identifies a deadlocked set of processes, the system breaks the cycle by either terminating processes or preempting resources:

- *Process Termination:* The OS can either *abort all* deadlocked processes at once (fast, but discards all partial progress) or *abort one process at a time*, re-running the detection algorithm after each termination until the deadlock disappears. When aborting selectively, victim choice weighs factors such as process priority, how much work has already been computed, how many resources the process holds, and how many more it needs to finish.
- *Resource Preemption:* Rather than killing a process outright, the OS forcibly reclaims resources from a chosen victim and hands them to other processes until the cycle breaks. Practical preemption must address three design challenges: *selecting a victim* that minimizes disruption, *rollback cost* (rolling back or restarting the victim because it cannot continue safely without the taken resource), and *starvation* (preventing the same process from being chosen as a victim repeatedly).
