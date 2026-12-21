---
title: "Memory Models: What Another Thread Can See"
description: Why a value written by one thread may not be visible to another, even after the write has finished. Store buffers, compiler reordering, sequential consistency, happens-before, and what a language's memory model promises.
kind: concept
level: Advanced
time: 28 min
as_of: 2026-12
prereqs:
  - /distributed-systems/concurrency/locks-and-deadlock/
next:
  - /distributed-systems/concurrency/atomics-and-cas/
  - /distributed-systems/replication/consistency-models/
papers:
  - lamport-1979
  - adve-1996
  - sewell-2010
---

## The problem

Two threads, two variables, both starting at 0.

```text
thread 0          thread 1
x = 1             y = 1
r0 = y            r1 = x
```

Each thread sets its own flag and then looks at the other's. Work through the interleavings from the [first page](/distributed-systems/concurrency/threads-and-races/) and you will find three possible results: `r0, r1` can be `0, 1` or `1, 0` or `1, 1`. They can never both be 0. Whichever write happens first, the other thread's later read must see it.

Run this in C on an ordinary laptop a million times, and a few hundred runs print `0, 0`.

No interleaving explains that result. The model used so far, in which threads take turns and every write is seen by everyone immediately, is not how computers work. This page replaces it with the real one.

## Building the idea

### Step 1: The model you have been using

The assumption so far has a name. A system is **sequentially consistent** if every run gives a result that could have come from executing all the threads' operations one at a time, in some single order, with each thread's operations in the order its program wrote them.

That is the interleaving model exactly. It is what programmers naturally assume. Processors and compilers both break it, on purpose, because honouring it would make every program several times slower.

### Step 2: The processor delays your writes

Main memory is slow compared with a processor. So a write does not go to memory directly. It goes into a small queue inside the processor core called a **store buffer**, and the core carries on with the next instruction. The buffered write drains to memory a little later.

A core's own reads check its own store buffer first, so a thread always sees its own writes. Other cores cannot see into it. For a short time after a write, the writing thread believes the new value and every other thread still sees the old one.

Now the puzzle resolves:

```text
core 0: x = 1        goes into core 0's store buffer
core 1: y = 1        goes into core 1's store buffer
core 0: r0 = y       memory still says 0
core 1: r1 = x       memory still says 0
        ...both buffers drain to memory, too late to matter
```

Each thread's write was still in transit when the other thread looked.

This is the behaviour of the x86 processors in most laptops and servers. ARM processors, in phones and in most newer laptops and cloud machines, take more liberties and may also carry out independent reads and writes in a different order from the program's.

### Step 3: The compiler rearranges your code

Compilers assume, unless told otherwise, that no other thread is changing the variables a piece of code uses. Under that assumption they move, merge and delete memory accesses freely.

```text
while not done:        the compiler sees that the loop
    work()             never changes `done`, reads it once,
                       and compiles: if not done: loop forever
```

If another thread sets `done`, the loop may never notice. The read that would have seen the change is no longer in the program.

This and the store buffer are both **visibility** problems. Nothing is corrupted. One thread simply cannot see what another has done, for a while or for ever.

### Step 4: A memory model is a contract

Since the simple model is false, each language defines what *is* guaranteed. That definition is its **memory model**. The details differ between Java, C++, Go and Rust, but the core is the same everywhere, and it is built on one relation.

Operation A **happens before** operation B if the language guarantees that B sees A's effects. Within one thread, each statement happens before the next. Across threads, nothing happens before anything else unless a synchronising action connects them:

- releasing a lock happens before the next acquire of that lock;
- a write to an atomic variable happens before later reads of it;
- starting a thread happens before anything that thread does, and everything it does happens before a `join` on it returns;
- sending on a channel or queue happens before the matching receive.

Chain these together and you get a partial order: some pairs of operations are ordered, and others are not ordered at all.

### Step 5: The rule that follows

If two threads access the same variable, at least one writes, and neither access happens before the other, that is a **data race**. The memory model then promises little or nothing. In C, C++ and Rust's unsafe code the behaviour is undefined. In Java and Go you may read stale values and see events in impossible orders.

Turn that round and you have the working rule for all shared data:

**Every access to shared, changing data must be ordered by a lock, an atomic or a message.** A program that follows the rule has no data races, and a program with no data races behaves as if it were sequentially consistent. You get the simple model back, at the price of using the tools.

This is why "it is only a read" is not an excuse for skipping the lock. The lock was never only keeping other threads out. It is also what makes their writes visible to you.

### Step 6: Fences

The tools work by placing a **memory barrier**, also called a **fence**, at the right moments. A fence is an instruction that makes the core wait until its store buffer has drained before going on. It also tells the compiler not to move memory accesses across that point.

Acquiring and releasing a lock include fences. So do operations on atomic variables. You almost never write one yourself.

### Step 7: You have just met three ideas from later in the track

- **Happens-before** is the idea Leslie Lamport introduced for distributed systems in 1978, where the synchronising action is a message between machines. The page on [Lamport clocks](/distributed-systems/time/lamport-clocks/) builds on it.
- **Sequential consistency** is one rung on a ladder of guarantees that replicated databases offer. The page on [consistency models](/distributed-systems/replication/consistency-models/) covers the ladder.
- **A store buffer is a replica that has not caught up.** A write accepted in one place and not yet visible in another is exactly the replication lag of the [leader and follower page](/distributed-systems/replication/leader-follower/). The outcome `0, 0` is a stale read. Inside one machine the delay is nanoseconds. Between data centres it is milliseconds, and the reasoning is the same.

<div class="callout callout-warn" markdown="1">
**Where Python stands.** You cannot observe a store buffer from Python code. With the GIL, handing the interpreter from one thread to another involves a lock, and that lock's fences make every earlier write visible. The free-threaded build, an official option since Python 3.14, keeps the interpreter itself safe by putting small locks inside built-in objects such as lists and dictionaries, so a data race cannot crash the interpreter or corrupt an object. Neither build protects *your* invariants, the rules your own data must always obey. A sequence of two operations on a shared dictionary can still be interleaved, exactly as on the first page. The program on this page simulates two processor cores, since the real ones are out of Python's reach.
</div>

## Try it yourself

{% include viz.html type="store-buffer" %}

Two cores, each with a store buffer and a register, and shared memory holding `x` and `y`. You choose which core takes its next step, and when each buffer drains.

1. In **No buffers** mode, try every order of the four instructions. You can get three results. Try to get `r0 = 0, r1 = 0`.
2. Switch to **Store buffers**. Run both writes, then both reads, then drain. Both registers hold 0.
3. Look at memory at the end. It says `x = 1, y = 1`, and both threads have just acted on the belief that the other's flag was 0.
4. Switch on **Fence after write**. A core now refuses to read while its buffer holds anything. Try again to produce `0, 0`.
5. Load the **Spin on a flag** preset to see a loop that reads `done` once and never again.

## Build it by hand

You will build a model of two processor cores with store buffers, and a search that finds every result the two-thread puzzle can produce. Real cores are out of reach from Python, and this is better for learning anyway: a simulation can show you every outcome, where real hardware shows you one at a time.

### Build 1: Write the two programs as data

```python
Instruction = tuple[str, str]  # ("write", variable) stores 1; ("read", variable) loads it into a register
PROGRAMS: list[list[Instruction]] = [
    [("write", "x"), ("read", "y")],  # CPU 0:  x = 1;  r0 = y
    [("write", "y"), ("read", "x")],  # CPU 1:  y = 1;  r1 = x
]
```

Each core's program is a list of instructions. A write always stores 1, which keeps the model small. `r0` and `r1` are the cores' private registers, the places a read puts its result.

### Build 2: A helper for copying state

The search will branch: from one state it tries several next steps. Each branch needs its own copy of the state, or they would trample each other. This helper returns a copy of a list with one position changed.

```python
def put(items: list, i: int, value: object) -> list:
    """A copy of `items` with position i replaced."""
    return [value if j == i else old for j, old in enumerate(items)]
```

### Build 3: The state, and the search around it

```python
def outcomes(store_buffers: bool, fence: bool = False) -> set[tuple[int, int]]:
    """Every (r0, r1) that some order of execution can produce."""
    results: set[tuple[int, int]] = set()

    def explore(memory: dict[str, int], buffers: list[list[str]], pc: list[int], regs: list[int]) -> None:
```

The state of the machine is four things: `memory`, the shared variables; `buffers`, one list of pending writes per core; `pc`, short for program counter, which says how far each core has got; and `regs`, the registers. `explore` is called with one state and tries every step that could happen next.

### Build 4: A buffered write may drain at any time

```python
        moved = False
        for cpu in (0, 1):
            if buffers[cpu]:  # the oldest buffered write may reach memory at any moment
                moved = True
                var, *rest = buffers[cpu]
                explore({**memory, var: 1}, put(buffers, cpu, rest), pc, regs)
```

If a core's buffer has anything in it, one possible next event is that its oldest entry reaches memory. Nothing in the program controls when. So the search treats draining as a move that is always available, and explores what follows.

### Build 5: Run an instruction

```python
            if pc[cpu] == len(PROGRAMS[cpu]):
                continue  # this CPU has run its whole program
            action, var = PROGRAMS[cpu][pc[cpu]]
            after = put(pc, cpu, pc[cpu] + 1)
            if action == "write" and store_buffers:
                moved = True
                explore(memory, put(buffers, cpu, [*buffers[cpu], var]), after, regs)
            elif action == "write":
                moved = True
                explore({**memory, var: 1}, buffers, after, regs)
            elif not (fence and buffers[cpu]):  # a fence: no read until my own buffer is empty
                moved = True
                value = 1 if var in buffers[cpu] else memory[var]  # a CPU sees its own buffered writes
                explore(memory, buffers, after, put(regs, cpu, value))
```

Three cases. With store buffers on, a write joins the end of the core's own buffer and memory is untouched. With them off, it goes straight to memory. A read looks in the core's own buffer first, and only then in memory, which is why a thread always sees its own writes.

The `fence` condition models a memory barrier: the core may not read while its own buffer holds anything. Its only possible move is then to drain, so the write is forced into memory before the read.

### Build 6: Record what is left when nothing can move

```python
        if not moved:
            results.add((regs[0], regs[1]))

    explore({"x": 0, "y": 0}, [[], []], [0, 0], [0, 0])
    return results
```

When both programs have finished and both buffers are empty, no move is possible, and the registers hold one complete outcome. Collecting them in a set removes duplicates: many different orders lead to the same result.

### Build 7: Three machines

```python
print("writes visible at once:            ", sorted(outcomes(store_buffers=False)))
print("a store buffer on each CPU:        ", sorted(outcomes(store_buffers=True)))
print("store buffers, fence after a write:", sorted(outcomes(store_buffers=True, fence=True)))
```

### Check it

- No buffers: `(0, 1)`, `(1, 0)` and `(1, 1)`. Buffers: those three and `(0, 0)`. Buffers with a fence: back to three.
- Whatever the settings, memory always ends with both variables at 1. The disagreement is only ever about what each thread *saw*.
- Break it on purpose: make a read ignore the core's own buffer and always read memory. Add a third instruction so that core 0 reads `x` after writing it, and find an outcome in which a thread fails to see its own write. No real processor allows that.

### Take it further

1. Count how many distinct execution orders lead to each outcome, not only which outcomes exist. `(0, 0)` needs both writes to be buffered across both reads, which is why it is rare on real hardware.
2. Add a third core that only reads `x` then `y`, and a fourth that reads `y` then `x`. Check that under this model two observers can never disagree about the order of the two writes. That property is what "total store order" means, and weaker processors do not have it.
3. Model the compiler from Step 3: write a program with a loop that reads `done` each time round, and a transformed version that reads it once. Show that the first always ends and the second may not.
4. Write the puzzle in C or Rust with real threads and no synchronisation, run it a million times, and count the `0, 0` results. Then make the variables atomic and count again.

## In code

The program models two cores with store buffers and explores every possible order of instructions and buffer drains, collecting every result that can occur.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a core's write:   put (variable, value) in my store buffer
a core's read:    if the variable is in my own buffer, use that
                  otherwise read memory
at any moment:    the oldest entry of any buffer may move to memory

explore(state):
    for each core:
        try: drain one buffered write, then explore
        try: run the core's next instruction, then explore
    if nothing could be done: record (r0, r1)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
Instruction = tuple[str, str]  # ("write", variable) stores 1; ("read", variable) loads it into a register
PROGRAMS: list[list[Instruction]] = [
    [("write", "x"), ("read", "y")],  # CPU 0:  x = 1;  r0 = y
    [("write", "y"), ("read", "x")],  # CPU 1:  y = 1;  r1 = x
]


def put(items: list, i: int, value: object) -> list:
    """A copy of `items` with position i replaced."""
    return [value if j == i else old for j, old in enumerate(items)]


def outcomes(store_buffers: bool, fence: bool = False) -> set[tuple[int, int]]:
    """Every (r0, r1) that some order of execution can produce."""
    results: set[tuple[int, int]] = set()

    def explore(memory: dict[str, int], buffers: list[list[str]], pc: list[int], regs: list[int]) -> None:
        moved = False
        for cpu in (0, 1):
            if buffers[cpu]:  # the oldest buffered write may reach memory at any moment
                moved = True
                var, *rest = buffers[cpu]
                explore({**memory, var: 1}, put(buffers, cpu, rest), pc, regs)
            if pc[cpu] == len(PROGRAMS[cpu]):
                continue  # this CPU has run its whole program
            action, var = PROGRAMS[cpu][pc[cpu]]
            after = put(pc, cpu, pc[cpu] + 1)
            if action == "write" and store_buffers:
                moved = True
                explore(memory, put(buffers, cpu, [*buffers[cpu], var]), after, regs)
            elif action == "write":
                moved = True
                explore({**memory, var: 1}, buffers, after, regs)
            elif not (fence and buffers[cpu]):  # a fence: no read until my own buffer is empty
                moved = True
                value = 1 if var in buffers[cpu] else memory[var]  # a CPU sees its own buffered writes
                explore(memory, buffers, after, put(regs, cpu, value))
        if not moved:
            results.add((regs[0], regs[1]))

    explore({"x": 0, "y": 0}, [[], []], [0, 0], [0, 0])
    return results


if __name__ == "__main__":
    print("writes visible at once:            ", sorted(outcomes(store_buffers=False)))
    print("a store buffer on each CPU:        ", sorted(outcomes(store_buffers=True)))
    print("store buffers, fence after a write:", sorted(outcomes(store_buffers=True, fence=True)))
```

</div>
</div>

Output:

```text
writes visible at once:             [(0, 1), (1, 0), (1, 1)]
a store buffer on each CPU:         [(0, 0), (0, 1), (1, 0), (1, 1)]
store buffers, fence after a write: [(0, 1), (1, 0), (1, 1)]
```

Without buffers, exactly the three results that interleaving predicts. With them, a fourth appears. A fence after each write removes it again.

## The papers

{% include paper.html id="lamport-1979" %}

Two pages that defined sequential consistency. Lamport's point was a warning to hardware designers: making each processor behave correctly on its own is not enough to make a multiprocessor correct. He states the condition a machine must meet for programs to behave as programmers expect, the definition quoted in Step 1, and shows two simple hardware rules that achieve it. Processors since have deliberately not met the condition, for speed, which is why everything else on this page is needed. The definition itself became one of the standard consistency models for distributed storage.

{% include paper.html id="adve-1996" %}

The best single explanation of this subject, written for programmers and not for hardware specialists. It starts from the sequentially consistent model, shows with small examples like the one at the top of this page how each hardware optimisation breaks it, and then lays out the relaxed models as a family: which orderings each one gives up, and what the programmer must do to get them back. Read sections 1 to 4. The store-buffer example here is the paper's Figure 5 in spirit.

{% include paper.html id="sewell-2010" %}

For years the manuals from Intel and AMD described the memory behaviour of their processors in prose that was ambiguous and, in places, wrong. This paper gives a precise model of what x86 actually does, checks it against real processors with thousands of small test programs, and shows that it comes down to something simple: each core has a store buffer, and that is all. The model is called TSO, for total store order. The program on this page is a small version of it.

## Where it shows up

- **`volatile` in Java and C#**, **atomics in C++, Rust and Go**, and Go's rule that "you should not have a data race" all exist because of this page.
- **Double-checked locking**, a once-popular way to create an object lazily without always taking a lock, was broken for years in Java and C++ for exactly these reasons.
- **Race detectors.** Go's `-race` flag and ThreadSanitizer for C, C++ and Rust watch a running program and report any two accesses that are not ordered by happens-before. They find data races even on runs where nothing visibly went wrong.
- **Lock-free data structures** must reason about this directly, as the [next page](/distributed-systems/concurrency/atomics-and-cas/) does.
- **Replicated databases.** Swap "core" for "replica" and "store buffer" for "replication stream", and you have the stale reads of the distributed stages.

## Limits

- **You cannot test your way out.** The bad result may need a particular processor, compiler version and optimisation level. Code that is wrong can run correctly for years and break after an upgrade.
- **It differs by hardware.** Code with a data race that happens to work on x86 often fails on ARM, which reorders more. Much software met this when laptops and cloud servers moved to ARM.
- **The models are hard.** The exact rules of the C++ and Java memory models have had errors that took experts years to find. The practical answer is not to learn them in detail but to follow the rule in Step 5 and stay inside the simple model.
- **Fences cost time.** A fence stalls the core. Locks and atomics are not free, which is the reason the hardware does not behave sequentially in the first place.

## Check yourself

<details class="check">
<summary>In the opening example, how can both threads read 0 when each read comes after a write in its own thread?</summary>
<p>Each write went into its own core's store buffer and had not reached memory when the other core read. Each thread sees its own write and not the other's.</p>
</details>

<details class="check">
<summary>A thread sets <code>done = True</code>. Another thread loops on <code>while not done</code> and never stops, in a language with a compiler. Nothing is wrong with the logic. What happened?</summary>
<p>The variable is not atomic and no lock is used, so the compiler assumed no other thread changes it, read it once before the loop and removed the read from inside the loop. The fix is to make it an atomic variable or guard it with a lock, which forces a real read each time.</p>
</details>

<details class="check">
<summary>Why does taking a lock to <em>read</em> a shared variable matter, if reading cannot corrupt anything?</summary>
<p>Without a synchronising action, nothing guarantees that the reader sees the latest write at all. Acquiring the lock creates the happens-before link from the last writer's release, which is what makes the write visible.</p>
</details>

<details class="check">
<summary>How is a store buffer like a database replica that is behind its leader?</summary>
<p>In both, a write has been accepted in one place and is not yet visible in another. A read from the place that is behind returns an old value. The remedies are the same in kind: wait for the write to arrive before reading, or accept that reads may be stale.</p>
</details>
