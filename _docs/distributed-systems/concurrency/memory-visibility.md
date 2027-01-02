---
title: "Memory Models: What Another Thread Can See"
description: Why a value written by one thread may not be visible to another, even after the write has finished. Store buffers, compiler reordering, sequential consistency, happens-before, and what a language's memory model promises.
kind: concept
level: Advanced
time: 65 min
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

Run this in C on an ordinary computer a million times, and some of the runs print `0, 0`. In one test it was 1,277 of them.

No interleaving explains that result. The model used so far, in which threads take turns and every write is seen by everyone immediately, is not how computers work. This page replaces it with the real one.

## Building the idea

### Step 1: The model you have been using

The assumption so far has a name. A system is **sequentially consistent** if every run gives a result that could have come from executing all the threads' operations one at a time, in some single order, with each thread's operations in the order its program wrote them.

That is the interleaving model exactly. It is what programmers naturally assume. Processors and compilers both break it, on purpose, because honouring it would make programs much slower.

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

This is the behaviour of x86 processors, the kind that Intel and AMD make. ARM processors, found in phones, in Apple's laptops and in many cloud machines, take more liberties. They may also carry out independent reads and writes in a different order from the program's.

### Step 3: The compiler rearranges your code

Compilers assume, unless told otherwise, that no other thread is changing the variables a piece of code uses. Under that assumption they move, merge and delete memory accesses freely.

```text
while not done:        the compiler sees that the loop
    work()             never changes `done`, reads it once,
                       and compiles: if not done: loop forever
```

If another thread sets `done`, the loop may never notice. The read that would have seen the change is no longer in the program. (Standard Python has no such compiler. It reads `done` on every turn, so this loop ends. The danger is real in C, C++, Go, Java and C#.)

This and the store buffer are both **visibility** problems. Nothing is corrupted. One thread simply cannot see what another has done, for a while or for ever.

### Step 4: A memory model is a contract

Since the simple model is false, each language defines what *is* guaranteed. That definition is its **memory model**. The details differ between Java, C++, Go and Rust, but the core is the same everywhere, and it is built on one relation.

Operation A **happens before** operation B if the language guarantees that B sees A's effects. Within one thread, each statement happens before the next. Across threads, nothing happens before anything else unless a synchronising action connects them:

- releasing a lock happens before the next acquire of that lock;
- a write to an atomic variable happens before a read that sees the written value (an atomic variable is one that the language promises to keep safe for several threads, and the next page is about them; C++ and Rust also offer a weak kind of access, called `relaxed`, for which this is not true);
- starting a thread happens before anything that thread does, and everything it does happens before a `join` on it returns;
- sending on a channel or queue happens before the matching receive.

Links like these form chains. Here is the chain you will use most often. Thread A fills in some settings and then sets a flag. Thread B waits for the flag and then reads the settings.

```text
thread A                          thread B
1  settings["limit"] = 20
2  ready.set()        -------->   3  ready.wait() returns
                                  4  reads settings["limit"]
```

Step 1 happens before 2, because they stand in the same thread. Step 2 happens before 3, because setting a flag and seeing it set is a synchronising pair. Step 3 happens before 4, again in one thread. So 1 happens before 4, and B sees 20.

Notice what does *not* need protection. The settings are an ordinary dictionary. Only the flag is special, and it carries along everything that was written before it was set. That is why "fill it in first, then publish it" works, and why the other order does not.

Some pairs of operations are connected by such a chain, and others are not ordered at all. (A relation of this kind is called a partial order.)

### Step 5: The rule that follows

If two threads access the same ordinary variable, at least one writes, and neither access happens before the other, that is a **data race**. (Atomic variables are made for this, and don't count.) The memory model then promises little or nothing. In C, C++ and Rust's unsafe code the behaviour is undefined. In Java and Go you may read stale values and see events in impossible orders. In Go it can get worse: a race on a map can end the whole program, and one on a slice, a string or an interface can corrupt memory.

Turn that round and you have the working rule for all shared data:

**Every access to shared, changing data must be ordered by a lock, an atomic or a message.** A program that follows the rule has no data races, and a program with no data races behaves as if it were sequentially consistent. You get the simple model back, at the price of using the tools. (One condition: its atomics use the strict ordering of [Step 6](#step-6-fences). C++ and Rust let you choose weaker ones. With those, the `0, 0` from the top of the page comes back without any data race.)

This is why "it is only a read" is not an excuse for skipping the lock. The lock was never only keeping other threads out. It is also what makes their writes visible to you.

### Step 6: Fences

The tools work by placing a **memory barrier**, also called a **fence**, at the right moments. A fence is an instruction that makes the core wait until its store buffer has drained before going on. It also tells the compiler not to move memory accesses across that point.

Acquiring and releasing a lock include fences. So do operations on atomic variables. They connect two threads only if both take the *same* lock, or use the same atomic variable. You almost never write a fence yourself.

So what do you write for the puzzle from the top of the page? One of two things. Do the write and the read of each thread under one lock. Or declare both variables atomic with the strict ordering, which is the default for `std::atomic` in C++, what you ask for with `SeqCst` in Rust, and what `volatile` means in Java. Then (0, 0) can't come out.

### Step 7: You have just met three ideas from later in the track

- **Happens-before** is the idea Leslie Lamport introduced for distributed systems in 1978, where the synchronising action is a message between machines. The page on [Lamport clocks](/distributed-systems/time/lamport-clocks/) builds on it.
- **Sequential consistency** is one rung on a ladder of guarantees that replicated databases offer. The page on [consistency models](/distributed-systems/replication/consistency-models/) covers the ladder.
- **A store buffer is a replica that has not caught up.** A write accepted in one place and not yet visible in another is exactly the replication lag of the [leader and follower page](/distributed-systems/replication/leader-follower/). The outcome `0, 0` is a stale read. Inside one machine the delay is nanoseconds. Between data centres it is milliseconds, and the reasoning is the same.

<div class="callout callout-warn" markdown="1">
**Where Python stands.** In the standard build, two Python threads will not show you a store buffer. Handing the interpreter from one thread to another involves a lock, and that lock's fences make every earlier write visible. The free-threaded build, an official option since Python 3.14, keeps the interpreter itself safe by putting small locks inside built-in objects such as lists and dictionaries, so a data race cannot crash the interpreter or corrupt an object. But where no such lock is involved, as with the shared bytes of exercise 5, two threads of this build do show a store buffer. Neither build protects *your* invariants, the rules your own data must always obey. A sequence of two operations on a shared dictionary can still be interleaved, exactly as on the first page. Two Python *processes* that share a piece of memory have no such lock between them, and there the store buffers of your own processor do show. Exercise 5 catches them.
</div>

## What people get wrong

- **"Memory is one array that all threads see the same way."** Each core has its own buffer of writes that have not reached memory yet. For a short time, two cores can each see their own write and not the other's.
- **"Statements run in the order I wrote them."** They appear to, to the thread running them. The compiler and the processor may reorder anything that a single thread could not notice, and a second thread can notice.
- **"A flag is too simple to need a lock."** A plain variable that another thread changes may be read once and cached for ever by an optimising compiler. Simplicity of the data has nothing to do with it.
- **"Reading cannot do any harm."** An unsynchronised read has no guarantee of seeing the latest write, or any particular one. The lock around a read is what makes the earlier write visible.
- **"It works on my laptop, so the code is right."** x86 processors reorder very little. The same program on a processor with a weaker memory model, which now includes most phones and many servers, can fail where the laptop never does.
- **"This is hardware trivia."** A write accepted in one place and not yet visible in another, and a reader that sees stale data unless it synchronises, is replication lag. The memory model of a processor is the first consistency model you meet.

## Try it yourself

{% include viz.html type="store-buffer" %}

Two cores, each with a store buffer and a register, and shared memory holding `x` and `y`. You choose which core takes its next step, and when each buffer drains.

1. In **No buffers** mode, try every order of the four instructions. You can get three results. Try to get `r0 = 0, r1 = 0`.
2. Switch to **Store buffers**. Run both writes, then both reads, then drain. Both registers hold 0.
3. Look at memory at the end. It says `x = 1, y = 1`, and both threads have just acted on the belief that the other's flag was 0.
4. Switch on **Fence after write**. A core now refuses to read while its buffer holds anything. Try again to produce `0, 0`.
5. Set **Preset** to **Spin on a flag**, and then **Hoist the read** to On (to hoist is to lift something out of the loop, as the compiler does). The loop now reads `done` once and never again.

## Build it by hand

You will build a model of two processor cores with store buffers, and a search that finds every result the two-thread puzzle can produce. Real cores are hard to watch from Python (exercise 5 does it), and this is better for learning anyway: a simulation can show you every outcome, where real hardware shows you one at a time.

### Build 1: Write the two programs as data

```python
from collections import Counter
from typing import NamedTuple

FENCE = ("fence", "")
PUZZLE = [
    [("write", "x"), ("read", "y")],  # core 0:  x = 1;  r0 = y
    [("write", "y"), ("read", "x")],  # core 1:  y = 1;  r1 = x
]
FENCED = [
    [("write", "x"), FENCE, ("read", "y")],
    [("write", "y"), FENCE, ("read", "x")],
]
```

Each core's program is a list of instructions. A write always stores 1, which keeps the model small. The `fence` of Step 6 is an instruction too, and `FENCED` is the same puzzle with a fence after each write.

### Build 2: The state of the machine

```python
class State(NamedTuple):
    memory: dict[str, int]  # what every core can see
    buffers: list[list[str]]  # per core: its writes that have not reached memory yet
    done: list[int]  # per core: how many of its instructions it has run
    seen: list[list[int]]  # per core: what its reads returned
```

Four things describe the machine at any moment. A `NamedTuple` is a tuple whose parts have names, and `s._replace(done=...)` returns a copy with one part changed.

The search will branch: from one state it tries several next steps. Each branch needs its own copy, or the branches would trample each other. This helper copies a list with one position changed.

```python
def put(items: list, i: int, value: object) -> list:
    """A copy of `items` with position i replaced."""
    return [value if j == i else old for j, old in enumerate(items)]
```

### Build 3: A buffered write reaches memory

```python
def drain(s: State, core: int) -> State:
    """The oldest write in this core's buffer reaches memory."""
    oldest, *rest = s.buffers[core]
    return s._replace(memory=s.memory | {oldest: 1}, buffers=put(s.buffers, core, rest))
```

`oldest, *rest` splits a list into its first element and all the others. `memory | {oldest: 1}` is a copy of the dictionary with one entry changed.

Nothing in the program controls when a buffer drains. So this is a move of its own, and it can happen at any moment while the buffer holds something.

### Build 4: Run an instruction

```python
def step(s: State, core: int, instruction: tuple[str, str], buffered: bool) -> State | None:
    """Run one instruction of this core. None: it has to wait."""
    action, var = instruction
    after = s._replace(done=put(s.done, core, s.done[core] + 1))
    mine = s.buffers[core]
    if action == "fence":
        return after if not mine else None  # go on only when my buffer is empty
    if action == "read":
        value = 1 if var in mine else s.memory[var]  # my own writes are visible to me
        return after._replace(seen=put(s.seen, core, s.seen[core] + [value]))
    if buffered:
        return after._replace(buffers=put(s.buffers, core, mine + [var]))
    return after._replace(memory=s.memory | {var: 1})
```

There are three kinds of instruction.

- A **fence** lets the core go on only when its own buffer is empty. Until then the only thing that can happen to this core is a drain. That is how a fence forces a write into memory.
- A **read** looks into the core's own buffer first, and only then into memory. This is why a thread always sees its own writes.
- A **write** joins the end of the core's own buffer, and memory is untouched. On the machine without buffers it goes straight to memory.

Try the pieces before you go on. After core 0 has written `x`, it sees the new value, and core 1 does not:

```text
s = State({"x": 0}, [[], []], [0, 0], [[], []])
s = step(s, 0, ("write", "x"), buffered=True)
step(s, 0, ("read", "x"), True).seen     [[1], []]
step(s, 1, ("read", "x"), True).seen     [[], [0]]
```

### Build 5: Every order

```python
def outcomes(programs: list, buffered: bool = True) -> Counter:
    """Everything the cores can have seen at the end, and in how many orders."""

    def explore(s: State) -> Counter:
        following = []
        for core, program in enumerate(programs):
            if s.buffers[core]:
                following.append(drain(s, core))  # may happen at any moment
            if s.done[core] < len(program):
                following.append(step(s, core, program[s.done[core]], buffered))
        following = [t for t in following if t is not None]
        if not following:  # every program has ended, and every buffer is empty
            return Counter([tuple(value for seen in s.seen for value in seen)])
        return sum((explore(t) for t in following), Counter())

    variables = {var for program in programs for _, var in program}
    n = len(programs)
    return explore(State(dict.fromkeys(variables, 0), [[]] * n, [0] * n, [[]] * n))
```

`explore` takes one state and collects every state that can come next: for each core, a drain if its buffer holds something, and its next instruction if it has one left. Then it does the same from each of those, as the search on the [locks page](/distributed-systems/concurrency/locks-and-deadlock/) did. When nothing more can happen, it notes what the cores have seen. The result counts in how many orders each outcome came up.

### Build 6: Three machines

```python
print("writes visible at once:            ", sorted(outcomes(PUZZLE, buffered=False)))
print("a store buffer on each core:       ", sorted(outcomes(PUZZLE)))
print("store buffers, fence after a write:", sorted(outcomes(FENCED)))
```

### Check it

- No buffers: `(0, 1)`, `(1, 0)` and `(1, 1)`. Buffers: those three and `(0, 0)`. Buffers with a fence: back to three.
- Print `s.memory` where `explore` notes a result. Whatever the settings, it ends with both variables at 1. (With fences, there is also an entry without a name. That is the fence itself, and it means nothing.) The disagreement is only ever about what each core *saw*.
- Break it on purpose: let a read ignore the core's own buffer, `value = s.memory[var]`. Then give core 0 a third instruction, `("read", "x")`. The outcomes now include some whose middle number is 0, such as `(1, 0, 1)`: core 0 has written `x` and does not see it. No real processor allows that. With the correct line, the middle number is 1 in every outcome.

### Take it further

Each exercise has its result in brackets. A hint for the last one and the solutions are below.

1. **Rare or common?** Print how many orders lead to each outcome of the puzzle, without and with buffers. On real hardware `(0, 0)` is rare. Do your numbers explain that? (Without: 1, 1 and 4 of 6 orders. With: `(0, 0)` 18, `(0, 1)` 22, `(1, 0)` 22 and `(1, 1)` 18 of 80. So no)
2. **Two observers.** Take four cores. Core 0 writes `x`, core 1 writes `y`, core 2 reads `x` and then `y`, core 3 reads `y` and then `x`. Can the two observers disagree about which write came first? That would be the outcome `(1, 0, 1, 0)`. (2,520 orders, and 15 of the 16 combinations come up. This one does not)
3. **Fill in, then publish.** Core 0 writes `data` and then `ready`. Core 1 reads `ready` and then `data`. The accident is `(1, 0)`: ready, and still the old data. It cannot happen on the machine you built. Now let *any* buffered write drain, not only the oldest, as ARM processors may. Then repair it. (The accident appears, and a fence between the two writes removes it. On a real ARM processor the reading side needs its half as well, because two reads may be reordered too. That is why both sides use the atomic flag, and not only the writer)
4. **The compiler.** Go back to the generators of the [first page](/distributed-systems/concurrency/threads-and-races/). Write a loop that reads `done` on every turn, and one that reads it once at the start, as the compiler of Step 3 would have it. A second thread sets `done` after three turns. Run 300 random schedules of at most 10,000 turns. (The first loop ends in all 300, and the second is still looping in about 280)
5. **Catch the real thing.** Start two processes that share a few bytes through `multiprocessing.shared_memory`. Give them a common start signal, let each write its own flag and read the other's, and count how often both read 0. Then take a lock between the write and the read, the same one in both processes. (It comes up a few hundred times in two million turns, and never with the lock)

<details class="check" markdown="1">
<summary>Hint for 5: how two processes share memory</summary>

A process is a program with a memory of its own. You start one almost like a thread, and a `SharedMemory` is a row of bytes that both can open by its name:

```python
from multiprocessing import Process
from multiprocessing.shared_memory import SharedMemory


def child(name: str) -> None:
    shared = SharedMemory(name=name)  # the same bytes, opened by name
    shared.buf[0] = 1
    shared.close()


if __name__ == "__main__":
    shared = SharedMemory(create=True, size=16)
    process = Process(target=child, args=(shared.name,))
    process.start()
    process.join()
    print("the child has written:", shared.buf[0])
    shared.close()
    shared.unlink()  # throw it away
```

Now give each of two children a loop. Wait until byte 0 has changed, which is the start signal. Write your own flag. Read the other's flag, and write down what you saw. Say that you are ready. The parent sets everything back to 0, gives the signal, waits for both, and counts. Put the bytes 256 places apart. Neighbours travel together between the cores, and that would disturb the experiment. For the second half, `multiprocessing.Lock()` makes a lock that several processes can share. Make one, and hand it to both.

</details>

<details class="check" markdown="1">
<summary>Solutions 1 and 2: how many orders, and four cores</summary>

```python
# Goes below the program from "In code".
OBSERVED = [
    [("write", "x")],
    [("write", "y")],
    [("read", "x"), ("read", "y")],  # sees x first, then y
    [("read", "y"), ("read", "x")],  # sees y first, then x
]

if __name__ == "__main__":
    print("no buffers:", sorted(outcomes(PUZZLE, buffered=False).items()))
    print("buffers:   ", sorted(outcomes(PUZZLE).items()))
    seen = outcomes(OBSERVED)
    print(f"four cores: {seen.total()} orders, {len(seen)} of 16 outcomes")
    print("(1, 0, 1, 0) among them:", (1, 0, 1, 0) in seen)
```

```text
no buffers: [((0, 1), 1), ((1, 0), 1), ((1, 1), 4)]
buffers:    [((0, 0), 18), ((0, 1), 22), ((1, 0), 22), ((1, 1), 18)]
four cores: 2520 orders, 15 of 16 outcomes
(1, 0, 1, 0) among them: False
```

The outcome `(0, 0)` comes up in 18 of 80 orders, as often as `(1, 1)`. So it is not rare because few orders lead to it. It is rare on a real computer because a store buffer empties within a few nanoseconds, and the other core has to read exactly then. The search treats every order alike. The hardware does not.

With four cores, 15 of the 16 combinations come up. The one that is missing would mean that core 2 saw `x` change before `y`, and core 3 saw `y` change before `x`. On this machine a write reaches everybody at the same moment, when it leaves its buffer, so all the observers agree on one order. That is what "total store order" means. On some processors, such as IBM's POWER, a write can reach one core earlier than another, and then two observers really can disagree.

</details>

<details class="check" markdown="1">
<summary>Solution 3: a buffer that drains in any order</summary>

```python
# Goes below the program from "In code".
def drain_any(s: State, core: int, i: int) -> State:
    """Any buffered write may reach memory, not only the oldest."""
    waiting = s.buffers[core]
    rest = waiting[:i] + waiting[i + 1:]
    memory = s.memory | {waiting[i]: 1}
    return s._replace(memory=memory, buffers=put(s.buffers, core, rest))


def outcomes_weak(programs: list) -> Counter:
    def explore(s: State) -> Counter:
        following = []
        for core, program in enumerate(programs):
            for i in range(len(s.buffers[core])):  # the changed line
                following.append(drain_any(s, core, i))
            if s.done[core] < len(program):
                after = step(s, core, program[s.done[core]], True)
                following.append(after)
        following = [t for t in following if t is not None]
        if not following:
            return Counter([tuple(v for seen in s.seen for v in seen)])
        return sum((explore(t) for t in following), Counter())

    variables = {var for program in programs for _, var in program}
    n = len(programs)
    start = State(dict.fromkeys(variables, 0), [[]] * n, [0] * n, [[]] * n)
    return explore(start)


READER = [("read", "ready"), ("read", "data")]
PUBLISH = [[("write", "data"), ("write", "ready")], READER]
PUBLISH_FENCED = [[("write", "data"), FENCE, ("write", "ready")], READER]

if __name__ == "__main__":
    print("oldest first:  ", sorted(outcomes(PUBLISH)))
    print("any order:     ", sorted(outcomes_weak(PUBLISH)))
    print("with the fence:", sorted(outcomes_weak(PUBLISH_FENCED)))
```

```text
oldest first:   [(0, 0), (0, 1), (1, 1)]
any order:      [(0, 0), (0, 1), (1, 0), (1, 1)]
with the fence: [(0, 0), (0, 1), (1, 1)]
```

`(1, 0)` is the accident: the flag says "ready", and the data is still the old one. A buffer that drains oldest first cannot produce it. A processor that may reorder writes can, and so can a compiler. This is the reason why code with a data race may run for years on one kind of processor and fail on another.

An atomic flag, a lock or an `Event` contains exactly this fence. That is what "the flag carries along everything written before it" comes from.

</details>

<details class="check" markdown="1">
<summary>Solution 4: the loop before and after the compiler</summary>

```python
import random
from collections import Counter
from collections.abc import Iterator


class Shared:
    done = False


def reads_every_time(s: Shared) -> Iterator[None]:
    while not s.done:
        yield


def reads_once(s: Shared) -> Iterator[None]:
    done = s.done
    while not done:
        yield


def setter(s: Shared) -> Iterator[None]:
    for _ in range(3):
        yield
    s.done = True


def run(loop, seed: int) -> str:
    rng, s = random.Random(seed), Shared()
    threads = [loop(s), setter(s)]
    for _ in range(10_000):
        if not threads:
            return "ended"
        thread = rng.choice(threads)
        if next(thread, "end") == "end":
            threads.remove(thread)
    return "still looping"


if __name__ == "__main__":
    for loop in (reads_every_time, reads_once):
        results = Counter(run(loop, seed) for seed in range(300))
        print(f"{loop.__name__:17}", dict(results))
```

```text
reads_every_time  {'ended': 300}
reads_once        {'still looping': 280, 'ended': 20}
```

The loop that reads once ends only if the flag was set before its first turn. The other one ends in every run here, because the random scheduler lets the setter have its turns sooner or later. (A scheduler that never ran the setter would keep even the correct loop going. Then the fault lies with the scheduler, and that is starvation.)

</details>

<details class="check" markdown="1">
<summary>Solution 5: catch the store buffer of your own processor</summary>

```python
import multiprocessing
import time
from multiprocessing.shared_memory import SharedMemory

GO, X, Y, SAW_0, SAW_1, READY_0, READY_1 = range(0, 7 * 256, 256)


def core(name: str, mine: int, other: int, saw: int, ready: int, lock) -> None:
    shared = SharedMemory(name=name)
    b, last = shared.buf, 0
    while True:
        while b[GO] == last:
            pass  # wait for the common start signal
        last = b[GO]
        if last == 255:
            break
        b[mine] = 1
        if lock:
            with lock:  # both processes take the same one
                pass
        b[saw] = b[other]
        b[ready] = last
    del b
    shared.close()


def count_zeros(seconds: float, locked: bool) -> int:
    shared = SharedMemory(create=True, size=2048)
    b, zeros, turn = shared.buf, 0, 0
    b[GO] = 0
    ways = ((X, Y, SAW_0, READY_0), (Y, X, SAW_1, READY_1))
    lock = multiprocessing.Lock() if locked else None  # one, for both
    cores = []
    for way in ways:
        args = (shared.name, *way, lock)
        cores.append(multiprocessing.Process(target=core, args=args))
    for process in cores:
        process.start()
    end = time.monotonic() + seconds
    while time.monotonic() < end:
        b[X] = b[Y] = 0
        turn = turn % 200 + 1
        b[GO] = turn
        while b[READY_0] != turn or b[READY_1] != turn:
            pass
        zeros += b[SAW_0] == 0 and b[SAW_1] == 0
    b[GO] = 255  # the signal to stop
    for process in cores:
        process.join()
    del b
    shared.close()
    shared.unlink()
    return zeros


if __name__ == "__main__":
    plain = count_zeros(4, locked=False)
    print("write, then read:         0, 0 came up:", plain > 0)
    print("a lock between the two:   0, 0 came up:", count_zeros(4, True) > 0)
```

```text
write, then read:         0, 0 came up: True
a lock between the two:   0, 0 came up: False
```

On the computer that checked this page, which has an x86 processor, `0, 0` came up 344 times in 2,000,000 turns without the lock, and never with it. Each of these is a moment in which two cores held different views of memory, seen from ordinary Python.

Why one lock for both, and not one for each? Whoever takes it second comes after the release of the first, and so it sees what the first one wrote. That is the chain of [Step 4](#step-4-a-memory-model-is-a-contract), and it holds on every processor. If each process has a lock of its own, nothing connects the two. On an x86 processor `0, 0` stays away even then, because taking any lock empties the store buffer there. ARM does not promise that.

Keep the lock in a variable, as the program does. On a Mac, and on Linux since Python 3.14, a new process first has to look its lock up. If nobody in the old process holds on to the lock any more, it has been thrown away by then, and the new process ends with a `FileNotFoundError`.

The two processes, and the one that gives the signal, each need a core of their own for the few seconds that this takes. On a machine with fewer cores it can come out as False.

</details>

## In code

The program models two cores with store buffers and explores every possible order of instructions and buffer drains, collecting every result that can occur.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a core's write:   put the variable into my store buffer
a core's read:    if the variable is in my own buffer, use that
                  otherwise read memory
a core's fence:   wait until my own buffer is empty
at any moment:    the oldest entry of any buffer may move to memory

explore(state):
    for each core:
        if its buffer is not empty: drain one write, and explore
        if it has instructions left: run the next one, and explore
    if nothing could be done: count what the cores have seen
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter
from typing import NamedTuple

FENCE = ("fence", "")
PUZZLE = [
    [("write", "x"), ("read", "y")],  # core 0:  x = 1;  r0 = y
    [("write", "y"), ("read", "x")],  # core 1:  y = 1;  r1 = x
]
FENCED = [
    [("write", "x"), FENCE, ("read", "y")],
    [("write", "y"), FENCE, ("read", "x")],
]


class State(NamedTuple):
    memory: dict[str, int]  # what every core can see
    buffers: list[list[str]]  # per core: its writes that have not reached memory yet
    done: list[int]  # per core: how many of its instructions it has run
    seen: list[list[int]]  # per core: what its reads returned


def put(items: list, i: int, value: object) -> list:
    """A copy of `items` with position i replaced."""
    return [value if j == i else old for j, old in enumerate(items)]


def drain(s: State, core: int) -> State:
    """The oldest write in this core's buffer reaches memory."""
    oldest, *rest = s.buffers[core]
    return s._replace(memory=s.memory | {oldest: 1}, buffers=put(s.buffers, core, rest))


def step(s: State, core: int, instruction: tuple[str, str], buffered: bool) -> State | None:
    """Run one instruction of this core. None: it has to wait."""
    action, var = instruction
    after = s._replace(done=put(s.done, core, s.done[core] + 1))
    mine = s.buffers[core]
    if action == "fence":
        return after if not mine else None  # go on only when my buffer is empty
    if action == "read":
        value = 1 if var in mine else s.memory[var]  # my own writes are visible to me
        return after._replace(seen=put(s.seen, core, s.seen[core] + [value]))
    if buffered:
        return after._replace(buffers=put(s.buffers, core, mine + [var]))
    return after._replace(memory=s.memory | {var: 1})


def outcomes(programs: list, buffered: bool = True) -> Counter:
    """Everything the cores can have seen at the end, and in how many orders."""

    def explore(s: State) -> Counter:
        following = []
        for core, program in enumerate(programs):
            if s.buffers[core]:
                following.append(drain(s, core))  # may happen at any moment
            if s.done[core] < len(program):
                following.append(step(s, core, program[s.done[core]], buffered))
        following = [t for t in following if t is not None]
        if not following:  # every program has ended, and every buffer is empty
            return Counter([tuple(value for seen in s.seen for value in seen)])
        return sum((explore(t) for t in following), Counter())

    variables = {var for program in programs for _, var in program}
    n = len(programs)
    return explore(State(dict.fromkeys(variables, 0), [[]] * n, [0] * n, [[]] * n))


if __name__ == "__main__":
    print("writes visible at once:            ", sorted(outcomes(PUZZLE, buffered=False)))
    print("a store buffer on each core:       ", sorted(outcomes(PUZZLE)))
    print("store buffers, fence after a write:", sorted(outcomes(FENCED)))
```

</div>
</div>

Output:

```text
writes visible at once:             [(0, 1), (1, 0), (1, 1)]
a store buffer on each core:        [(0, 0), (0, 1), (1, 0), (1, 1)]
store buffers, fence after a write: [(0, 1), (1, 0), (1, 1)]
```

Each pair is what core 0 read and what core 1 read. Without buffers, exactly the three results that interleaving predicts. With them, a fourth appears. A fence after each write removes it again.

## At work: a stop flag, and settings that change

Two situations come up in nearly every service with threads. A background thread has to be told to stop. And settings change while other threads are reading them.

```python
import threading
import time
from dataclasses import dataclass


@dataclass(frozen=True)  # frozen: nobody can change it after it was made
class Settings:
    low: int
    high: int  # must always be low + 10


class Service:
    def __init__(self) -> None:
        self.low, self.high = 0, 10  # two variables, changed one after the other
        self.settings = Settings(0, 10)  # one finished object
        self.stop = threading.Event()
        self.wrong_pairs = self.wrong_objects = 0

    def work(self) -> None:
        while not self.stop.is_set():
            low, high = self.low, self.high
            self.wrong_pairs += high != low + 10
            now = self.settings  # take it once, and use only this one
            self.wrong_objects += now.high != now.low + 10

    def reload(self, n: int) -> None:
        self.low = n
        time.sleep(0.001)  # a pause can come anywhere
        self.high = n + 10
        self.settings = Settings(n, n + 10)  # build it completely, then publish it


if __name__ == "__main__":
    service = Service()
    worker = threading.Thread(target=service.work)
    worker.start()
    for n in range(200):
        service.reload(n)
    service.stop.set()
    worker.join()
    print("two variables: the worker saw a wrong pair:", service.wrong_pairs > 0)
    print("one object:    wrong pairs seen:", service.wrong_objects)
```

```text
two variables: the worker saw a wrong pair: True
one object:    wrong pairs seen: 0
```

**Stopping.** `threading.Event` is a flag with everything built in: `set()`, `is_set()`, and `wait()`, which sleeps until somebody sets it. A worker that does something every ten seconds should write `while not stop.wait(10):` and not `time.sleep(10)`. Then it stops at once when it is told to.

**Changing settings.** Do not change several fields in place. Build a complete new object, and replace the old one with a single assignment. A reader takes the object once, at the start of its work, and keeps to it. It gets all of the old settings or all of the new ones. No lock is needed, however many readers there are. It has three prices. For a moment, both versions are in memory. Whoever has begun with the old one finishes with the old one. And every change costs a whole new copy.

The third price decides when changes come often. Say that 50 changes a second come in, and building a new table takes 300 ms. Then you can't build one for each change. Gather them: put the changes into a queue, and let one thread take everything that is waiting, build once, and publish. With a new table every half second, a change waits for up to half a second until its turn comes, and then 300 ms until the table is built. So a reader is at most 0.8 seconds behind. If that is too old for you, give up the trick, and change in place under a lock that the readers take as well.

And "take it once" has to be meant literally. `if key in table: return table[key]` reads the name `table` twice. Between the two, another thread can publish a new table that no longer has the key, and once a week you get a `KeyError`. Write `t = table` first and use only `t`, or ask once with `table.get(key)`.

But look out if *two* threads may change the settings. Both copy, both change their copy, both publish, and one change is gone. It is the lost update again. Then put a lock around copy, change and publish. The readers still need none.

The same trick, "copy, change, publish", appears inside databases as [snapshots](/distributed-systems/transactions/isolation/).

In other languages the rule from Step 5 applies in full, and an ordinary variable will not do. This is the right tool for the flag and for the published object:

| Language | A stop flag | A published object |
| --- | --- | --- |
| Python | `threading.Event` | an ordinary assignment |
| Java | `volatile boolean` | a `volatile` field that points to the object |
| Go | a `context`, or a channel that is closed | `atomic.Pointer` |
| Rust | `AtomicBool` | `Arc` inside a lock, or the crate arc-swap |
| C++ | `std::atomic<bool>` | `std::atomic<std::shared_ptr<T>>` |

## Pitfalls at work

The steps above show the rule while it is kept. This section is about the days when it isn't. Each heading is a question that somebody with experience asks when they read code in which threads share data. Ask it of your own program first. Then read what it finds.

### Is there a way to the data that skips the lock?

**It shows itself like this.** A table of countries is loaded at the first use, because loading takes a second and not every run needs it. A lock makes sure that it is loaded once. And still, on a busy morning, one request in a million answers "unknown country: fr".

The code has a quick look in front of the lock, so that later calls don't pay for it. It has a name, *double-checked locking*, and it is the best-known mistake of this page.

```python
# This one stands alone.
import threading

lock = threading.Lock()
table = None  # loaded at the first use


def load() -> dict[str, str]:
    return {"de": "Berlin", "fr": "Paris"}


def capital_v1(country: str, pause=lambda: None) -> str | None:
    global table
    if table is None:  # the quick look, without the lock
        with lock:
            if table is None:  # the careful look
                table = {}  # published, and still empty
                pause()
                table.update(load())
    return table.get(country)


def capital_v2(country: str, pause=lambda: None) -> str | None:
    global table
    if table is None:
        with lock:
            if table is None:
                fresh = load()  # fill it where nobody can see it
                pause()
                table = fresh  # publish it finished, in one assignment
    return table.get(country)


if __name__ == "__main__":
    for capital in (capital_v1, capital_v2):
        table = None
        in_the_middle, go_on = threading.Event(), threading.Event()
        answers: list = []

        def first_pause() -> None:
            in_the_middle.set()
            go_on.wait()

        first = threading.Thread(target=capital, args=("de", first_pause))
        second = threading.Thread(
            target=lambda: answers.append(capital("fr")), daemon=True
        )
        first.start()
        in_the_middle.wait()  # the first caller is half-way through
        second.start()
        second.join(timeout=0.5)
        waited = second.is_alive()
        go_on.set()
        first.join()
        second.join()
        how = "waited for the lock" if waited else "did not wait"
        print(f"{capital.__name__}: the second caller {how}, got {answers[0]}")
```

```text
capital_v1: the second caller did not wait, got None
capital_v2: the second caller waited for the lock, got Paris
```

In `capital_v1`, the second caller took the quick look, found a table, and read from it while it was still empty. **Why didn't the lock help?** Because the second caller never took it. A lock puts two threads in an order only if *both* of them take it. The quick look is a way to the data that goes around the lock, and whatever you publish on that way has to be finished.

`capital_v2` fills the table where nobody can see it, and publishes it with one assignment. In Python, that is enough. In Java or C++, it is not: there, the plain assignment of the pointer may become visible to another core *before* the writes that filled the object. That is the accident of [exercise 3](#take-it-further). The field also has to be `volatile` or atomic, as in the table above. That missing word is why this pattern was broken in so many programs for so many years. (Before Java 5, not even the word helped. The memory model itself had to be repaired first.)

**What to do,** from the simplest on:

1. Load it when the program starts. Then no thread ever sees it unfinished, and there is nothing to check. Most tables can be loaded at the start.
2. Take the lock every time, and measure what it costs before you call it slow. The last program of this section does that.
3. Keep the quick look only if a measurement asks for it, and then with both halves: fill first and publish last, and in other languages a field that is made for publishing.

**The question:** for every shared name, list the lines that read it. Does each of them take the lock? If one doesn't, what is the least finished thing that it can find?

### Does one piece of work look more than once?

**It shows itself like this.** A shop publishes a new price list at noon, as one finished object, exactly as this page taught. Every day, a few customers complain: the screen said 10 euros, and the bill says 12.

"Take it once and keep to it" was the rule for one function. But this piece of work is *two requests*, one that shows the price and one that buys. Nothing carries the first look over to the second.

```python
# This one stands alone.
from dataclasses import dataclass


@dataclass(frozen=True)
class Prices:
    version: int
    lamp: int


class Shop:
    def __init__(self) -> None:
        self.prices = Prices(version=1, lamp=10)

    def show(self) -> tuple[int, int]:
        now = self.prices
        return now.version, now.lamp

    def buy_v1(self) -> str:
        return f"charged {self.prices.lamp}"

    def buy_v2(self, based_on: int) -> str:
        now = self.prices  # one look
        if based_on != now.version:
            return f"not charged: the price is {now.lamp} now"
        return f"charged {now.lamp}"


if __name__ == "__main__":
    shop = Shop()
    version, price = shop.show()
    print("the screen says", price)
    shop.prices = Prices(version=2, lamp=12)  # noon
    print("buy_v1:", shop.buy_v1())
    print("buy_v2:", shop.buy_v2(based_on=version))
```

```text
the screen says 10
buy_v1: charged 12
buy_v2: not charged: the price is 12 now
```

**What to do.** Let the first answer say which version it came from, and let the second request send that number along. Then the server can choose. It can refuse and show the new price, as here. Or it can keep the old object for ten minutes and honor it. A finished object that never changes costs only its memory. This is the version check of the [next page](/distributed-systems/concurrency/atomics-and-cas/#step-8-compare-a-version-not-the-value), carried from a write over to a read.

**The question:** where does this piece of work begin and end? If a person, a second request or a second service stands between two looks, the version has to travel with the work.

### What does the lock really cost?

**It shows itself like this.** Somebody removes a lock around a read "because locks are slow", or builds the quick look from above "for speed". Nobody measured anything, and a month later the first strange answer arrives.

So measure. This takes a lock that nobody else wants a million times:

```python
# This one stands alone.
import threading
import time

lock = threading.Lock()
table = {"fr": "Paris"}
LOOKS = 1_000_000


def plain() -> None:
    for _ in range(LOOKS):
        table.get("fr")


def locked() -> None:
    for _ in range(LOOKS):
        with lock:
            table.get("fr")


def nanoseconds(job) -> float:
    start = time.perf_counter()
    job()
    return (time.perf_counter() - start) / LOOKS * 1e9


if __name__ == "__main__":
    without, with_lock = nanoseconds(plain), nanoseconds(locked)
    print(f"a look without the lock: {without:4.0f} ns")
    print(f"a look with the lock:    {with_lock:4.0f} ns")
    per_ms = 1e6 / (with_lock - without)
    print(f"locks that fit into one millisecond: {per_ms:,.0f}")
```

```text
a look without the lock:   33 ns
a look with the lock:     139 ns
locks that fit into one millisecond: 9,467
```

Your numbers will differ, and the size will not. A lock that nobody else wants cost about a tenth of a microsecond here, and most of that is Python's `with`. A request that takes five milliseconds could take it a hundred times, and that would add less than one part in 400. What makes a lock slow is *waiting* for it, and that depends on how long the others hold it, which the [page about locks](/distributed-systems/concurrency/locks-and-deadlock/#step-5-when-the-slow-part-is-in-the-middle) is about.

**It works on my laptop** is the other half of this question. Your laptop is one processor, one compiler and one build of Python. An x86 processor reorders very little, and the standard build of Python hides the rest. The same code on an ARM server, or in the free-threaded build, has never been tested by you. Where the language has a race detector, let it run with your tests (`go test -race`, or ThreadSanitizer for C, C++ and Rust). It reports two accesses without an order even in a run in which nothing went wrong.

**The question:** before a lock is taken out for speed, ask for the number. And ask on which machines the version without the lock has run.

### Find it yourself

Three complaints. For each, say which question finds it and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A Java service keeps its settings in a field <code>config</code>. <code>get()</code> says: if <code>config</code> is null, take the lock, look again, and create it. It ran for three years. Since the move to new ARM servers, about once a week a request finds a settings object whose fields are all zero.</summary>

*Is there a way to the data that skips the lock?* The first look at `config` is outside the lock. On the old servers the pointer and the contents of the object happened to arrive together. The new processors reorder more, and a thread on the quick way can see the pointer before the fields. Nothing in the code changed, only the machine. The simplest repair is to create the object when the class is loaded (`static final`), which Java makes safe. If it has to stay lazy, the field must be `volatile`.

</details>

<details class="check" markdown="1">
<summary>A worker thread sends a report every ten minutes: <code>while running: send_report(); time.sleep(600)</code>. Every deployment of this service takes ten minutes longer than the others, and sometimes a report arrives cut off in the middle.</summary>

This is the stop flag of [At work](#at-work-a-stop-flag-and-settings-that-change), with a worker that can't hear it. It sleeps for ten minutes without looking at `running`. The deployment waits, loses patience, and kills the process, sometimes in the middle of a report. Use `stop = threading.Event()` and `while not stop.wait(600): send_report()`. `wait(600)` sleeps for ten minutes *or* until somebody calls `stop.set()`, whichever comes first. Then the worker ends within the time of one report.

</details>

<details class="check" markdown="1">
<summary>A travel site shows "3 seats left at 80 euros". The customer fills in the names of three travelers, which takes four minutes, and presses "book". Sometimes the booking costs 95 euros a seat, and nobody was told.</summary>

*Does one piece of work look more than once?* Showing and booking are two requests with four minutes between them, and each takes the price list of its own moment. Send the version of the list with the offer, and let "book" say which version it is based on. If the list has changed, the server either says so before any money moves, or it keeps the old list for a few minutes and honors it. Which of the two is right is a question for the business, and the version makes it possible to ask it.

</details>

## Where it shows up

- **`volatile` in Java and C#**, and **atomics in C++, Rust and Go**, exist because of what this page describes.
- **Double-checked locking**, a once-popular way to create an object lazily without always taking a lock, was broken for years in Java and C++ for exactly these reasons.
- **Race detectors.** Go's `-race` flag and ThreadSanitizer for C, C++ and Rust watch a running program and report any two accesses that are not ordered by happens-before. They find data races even on runs where nothing visibly went wrong.
- **Lock-free data structures** must reason about this directly. In the stack of the [next page](/distributed-systems/concurrency/atomics-and-cas/), for example, a new node has to be filled in before the others can see it.
- **Replicated databases.** Swap "core" for "replica" and "store buffer" for "replication stream", and you have the stale reads of the distributed stages.

## The papers

{% include paper.html id="lamport-1979" %}

{% include paper.html id="adve-1996" %}

{% include paper.html id="sewell-2010" %}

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
