---
title: "Concurrency: Threads, Locks and Channels"
description: Running work at the same time in Python, Rust and Go. Why shared data goes wrong, how locks, atomics and channels fix it, how deadlocks happen, and how to use every CPU core, including in Python despite the GIL.
permalink: /languages/general/detailed-concurrency/
level: Intermediate
time: 40 min
next:
  - /languages/general/async-io/
  - /languages/frameworks/rust/rayon/
---

## Why it matters

A web server handles many requests at once. A data job wants all eight CPU cores, not one. A desktop app has to stay responsive while it downloads a file. All of them need several things happening at the same time, and all of them can fail in ways that never show up in a quick test: a counter that's slightly off under load, a program that freezes once a week, a crash that disappears when you add a print statement.

These bugs come from a small number of causes, and there's a small set of tools for each. This page builds them up one at a time, with a visual you can use to cause the bugs yourself.

## The mental model

### Step 1: Concurrency is structure, parallelism is hardware

**Concurrency** means a program is organised as several tasks that make progress independently: one per connection, one per file, one per job. **Parallelism** means those tasks actually run at the same instant, on different CPU cores. A concurrent program on one core takes turns very quickly. The same program on eight cores runs in parallel. You design for concurrency; parallelism is what you may get from it.

### Step 2: Threads share memory

A **thread** is an independent line of execution inside your program. All threads in a process see the same memory: the same variables, the same objects. That makes passing data between them free, and it's also where every problem on this page comes from. Go's goroutines and async tasks are lighter-weight versions of the same idea. Separate **processes** don't share memory at all, which makes them safer and slower to communicate with.

### Step 3: Shared data plus a writer means a race

`counter += 1` looks like one step. It's three: read the counter, add one, write it back. If two threads both read 5 before either writes, both write 6, and one increment vanishes. That's a **race condition**: the result depends on the exact timing of the threads, which you don't control. The operating system can pause a thread between any two steps.

A race needs three ingredients: data that's **shared**, that's **mutable**, and that's accessed **without coordination**. Take away any one and the race is gone.

### Step 4: Three ways out

1. **Don't share.** Give each piece of data a single owner and send messages between threads through a channel or queue. Go's motto is "share memory by communicating".
2. **Don't mutate.** Data that never changes can be read from any number of threads safely.
3. **Coordinate.** A **mutex** (lock) lets only one thread at a time into the code that touches the data. An **atomic** does a small update, like adding one, as a single indivisible hardware instruction.

### Step 5: Locks bring their own bug: deadlock

If thread A holds lock `a` and waits for lock `b`, while thread B holds `b` and waits for `a`, neither will ever continue. That's a **deadlock**, and the program just stops. The cure is a rule: whenever code needs several locks, every thread takes them in the same order. Keeping the time you hold a lock short, and never calling unknown code while holding one, avoids most of the rest.

### Step 6: Each language helps differently

- **Python** has the GIL (global interpreter lock): only one thread runs Python code at a time. It protects the interpreter's own data, **not** yours, so `counter += 1` can still race. It also means threads don't speed up CPU-heavy work; use processes for that. (Python 3.13 added an optional free-threaded build without the GIL; it isn't the default yet.)
- **Rust** checks at compile time that data shared between threads is either immutable or protected by a lock or atomic. A data race is a compile error, not a 3 a.m. page.
- **Go** makes goroutines and channels cheap and easy, but doesn't stop you sharing memory unsafely. Run tests with `go test -race`: the race detector catches unsynchronised access while the program runs.

## Try it yourself

You're the operating system's scheduler. Step thread A and thread B in whatever order you like, and try to make them lose an update: let both read the counter before either writes. Then switch to the mutex or the atomic version and try again. Finally, pick **two locks, opposite order** and see how quickly two bank transfers can freeze each other.

{% include viz.html type="race" %}

## Protect shared state with a lock

Four threads each add one to a shared counter 100,000 times. With a lock (or an atomic), the result is always exactly 400,000.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import threading

N_THREADS = 4
N_INCREMENTS = 100_000


class Counter:
    """Keeps the lock next to the data it protects."""

    def __init__(self) -> None:
        self.value = 0
        self._lock = threading.Lock()

    def increment(self) -> None:
        with self._lock:  # read, add and write happen as one unit
            self.value += 1


def main() -> None:
    counter = Counter()

    def work() -> None:
        for _ in range(N_INCREMENTS):
            counter.increment()

    threads = [threading.Thread(target=work) for _ in range(N_THREADS)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()  # wait for every thread to finish
    print("with a lock:", counter.value)


if __name__ == "__main__":
    main()
# with a lock: 400000
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::sync::Mutex;
use std::sync::atomic::{AtomicU64, Ordering};
use std::thread;

const N_THREADS: usize = 4;
const N_INCREMENTS: u64 = 100_000;

fn main() {
    // A Mutex owns the value it protects: there's no way to reach it without locking.
    let counter = Mutex::new(0u64);
    // thread::scope lets threads borrow local variables, and waits for them all at the end.
    thread::scope(|s| {
        for _ in 0..N_THREADS {
            s.spawn(|| {
                for _ in 0..N_INCREMENTS {
                    *counter.lock().unwrap() += 1;
                }
            });
        }
    });
    println!("with a lock: {}", counter.into_inner().unwrap());

    // For a plain counter, an atomic is simpler and faster than a lock.
    let atomic = AtomicU64::new(0);
    thread::scope(|s| {
        for _ in 0..N_THREADS {
            s.spawn(|| {
                for _ in 0..N_INCREMENTS {
                    atomic.fetch_add(1, Ordering::Relaxed);
                }
            });
        }
    });
    println!("atomic: {}", atomic.load(Ordering::Relaxed));

    // Incrementing a plain `let mut n = 0` from several threads doesn't compile:
    // error[E0499]: cannot borrow `n` as mutable more than once at a time
}
// with a lock: 400000
// atomic: 400000
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"sync"
	"sync/atomic"
)

const nThreads = 4
const nIncrements = 100_000

// Counter keeps its mutex next to the value it protects.
type Counter struct {
	mu    sync.Mutex
	value int
}

func (c *Counter) Increment() {
	c.mu.Lock()
	defer c.mu.Unlock()
	c.value++
}

func main() {
	var c Counter
	var wg sync.WaitGroup
	for range nThreads {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for range nIncrements {
				c.Increment()
			}
		}()
	}
	wg.Wait() // wait for every goroutine to finish
	fmt.Println("with a lock:", c.value)

	// For a plain counter, an atomic is simpler and faster than a lock.
	var n atomic.Int64
	for range nThreads {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for range nIncrements {
				n.Add(1)
			}
		}()
	}
	wg.Wait()
	fmt.Println("atomic:", n.Load())
}

// with a lock: 400000
// atomic: 400000
```

</div>
</div>

Python has no atomic integer in the standard library, so a lock is the tool there. In all three languages the pattern is the same: keep the lock **next to** the data it protects (inside the same class or struct), and never touch that data without holding it. Rust enforces this by putting the data **inside** the `Mutex`.

## Pass messages instead of sharing

Most concurrent programs are really a pile of independent jobs. The simplest safe design is a **worker pool**: a queue of jobs, a few workers that each take one job at a time, and a second queue for results. No data is shared, so there's nothing to lock. Here, eight jobs that each take 50 ms run on three workers.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import queue
import threading
import time


def slow_square(n: int) -> int:
    time.sleep(0.05)  # stands in for a network call or a disk read
    return n * n


def worker(jobs: queue.Queue, results: queue.Queue) -> None:
    while (n := jobs.get()) is not None:  # None means "no more work"
        results.put((n, slow_square(n)))


def main() -> None:
    jobs: queue.Queue = queue.Queue()
    results: queue.Queue = queue.Queue()
    workers = [threading.Thread(target=worker, args=(jobs, results)) for _ in range(3)]
    for w in workers:
        w.start()

    start = time.perf_counter()
    for n in range(1, 9):
        jobs.put(n)
    for _ in workers:
        jobs.put(None)  # one stop signal per worker
    for w in workers:
        w.join()
    elapsed = time.perf_counter() - start

    # Results arrive in whatever order the workers finish, so sort them.
    pairs = sorted(results.get() for _ in range(8))
    print([square for _, square in pairs])
    print("faster than doing them one by one:", elapsed < 8 * 0.05)


if __name__ == "__main__":
    main()
# [1, 4, 9, 16, 25, 36, 49, 64]
# faster than doing them one by one: True
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::sync::{Mutex, mpsc};
use std::thread;
use std::time::{Duration, Instant};

fn slow_square(n: u64) -> u64 {
    thread::sleep(Duration::from_millis(50)); // stands in for a network call or a disk read
    n * n
}

fn main() {
    let (job_tx, job_rx) = mpsc::channel::<u64>();
    let (result_tx, result_rx) = mpsc::channel::<(u64, u64)>();
    // std's Receiver has a single owner; a Mutex lets the workers take turns at it.
    let job_rx = Mutex::new(job_rx);

    let start = Instant::now();
    thread::scope(|s| {
        for _ in 0..3 {
            let result_tx = result_tx.clone();
            let job_rx = &job_rx;
            s.spawn(move || loop {
                // The lock is released at the end of this statement: it's held
                // only while taking a job, not while working on it.
                let job = job_rx.lock().unwrap().recv();
                match job {
                    Ok(n) => result_tx.send((n, slow_square(n))).unwrap(),
                    Err(_) => break, // channel closed and empty: no more work
                }
            });
        }
        for n in 1..=8 {
            job_tx.send(n).unwrap();
        }
        drop(job_tx); // closing the channel tells the workers to stop
    });
    let elapsed = start.elapsed();
    drop(result_tx); // so that iterating over results ends

    // Results arrive in whatever order the workers finish, so sort them.
    let mut pairs: Vec<(u64, u64)> = result_rx.iter().collect();
    pairs.sort();
    let squares: Vec<u64> = pairs.into_iter().map(|(_, sq)| sq).collect();
    println!("{squares:?}");
    println!("faster than doing them one by one: {}", elapsed < Duration::from_millis(8 * 50));
}
// [1, 4, 9, 16, 25, 36, 49, 64]
// faster than doing them one by one: true
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"sort"
	"sync"
	"time"
)

func slowSquare(n int) int {
	time.Sleep(50 * time.Millisecond) // stands in for a network call or a disk read
	return n * n
}

type result struct{ n, square int }

func main() {
	jobs := make(chan int)
	results := make(chan result)

	var wg sync.WaitGroup
	for range 3 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			for n := range jobs { // ends when jobs is closed
				results <- result{n, slowSquare(n)}
			}
		}()
	}
	// Close results once every worker is done, so the loop below can end.
	go func() {
		wg.Wait()
		close(results)
	}()

	start := time.Now()
	go func() {
		for n := 1; n <= 8; n++ {
			jobs <- n
		}
		close(jobs) // no more work
	}()

	var all []result
	for r := range results {
		all = append(all, r)
	}
	elapsed := time.Since(start)

	// Results arrive in whatever order the workers finish, so sort them.
	sort.Slice(all, func(i, j int) bool { return all[i].n < all[j].n })
	squares := make([]int, len(all))
	for i, r := range all {
		squares[i] = r.square
	}
	fmt.Println(squares)
	fmt.Println("faster than doing them one by one:", elapsed < 8*50*time.Millisecond)
}

// [1 4 9 16 25 36 49 64]
// faster than doing them one by one: true
```

</div>
</div>

Two details matter in every version. **Telling the workers to stop**: Python sends one `None` per worker, Rust and Go close the jobs channel. Forget it and the workers wait forever, and so does your program. **Result order**: workers finish in an unpredictable order, so either sort the results or send the job's index along with each one.

In Python you'd usually let `concurrent.futures.ThreadPoolExecutor` build this pool for you: `list(pool.map(slow_square, range(1, 9)))` even returns results in input order.

## Use every core for CPU-heavy work

Sleeping and waiting on the network don't need a CPU, so threads help even in Python. Calculations are different. Here, counting the primes below 300,000 is split into four ranges and run in parallel.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from concurrent.futures import ProcessPoolExecutor


def count_primes(lo: int, hi: int) -> int:
    count = 0
    for n in range(max(lo, 2), hi):
        if all(n % d for d in range(2, int(n**0.5) + 1)):
            count += 1
    return count


def main() -> None:
    limit, chunks = 300_000, 4
    step = limit // chunks
    los = [i * step for i in range(chunks)]
    his = [lo + step for lo in los]
    # Threads wouldn't help: the GIL lets only one of them run Python code at a time.
    # Each process has its own interpreter and its own GIL, so they run in parallel.
    with ProcessPoolExecutor(max_workers=chunks) as pool:
        counts = list(pool.map(count_primes, los, his))
    print(counts)
    print(f"{sum(counts)} primes below {limit}")


if __name__ == "__main__":
    main()
# [7393, 6455, 6172, 5977]
# 25997 primes below 300000
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::thread;

fn count_primes(lo: u64, hi: u64) -> u64 {
    let is_prime = |n: u64| (2u64..).take_while(|d| d * d <= n).all(|d| n % d != 0);
    (lo.max(2)..hi).filter(|&n| is_prime(n)).count() as u64
}

fn main() {
    let (limit, chunks) = (300_000u64, 4u64);
    let step = limit / chunks;
    let counts: Vec<u64> = thread::scope(|s| {
        let handles: Vec<_> = (0..chunks)
            .map(|i| s.spawn(move || count_primes(i * step, (i + 1) * step)))
            .collect();
        // join() waits for a thread and returns what it returned.
        handles.into_iter().map(|h| h.join().unwrap()).collect()
    });
    println!("{counts:?}");
    println!("{} primes below {limit}", counts.iter().sum::<u64>());
}
// [7393, 6455, 6172, 5977]
// 25997 primes below 300000
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"sync"
)

func countPrimes(lo, hi int) int {
	count := 0
	for n := max(lo, 2); n < hi; n++ {
		prime := true
		for d := 2; d*d <= n; d++ {
			if n%d == 0 {
				prime = false
				break
			}
		}
		if prime {
			count++
		}
	}
	return count
}

func main() {
	limit, chunks := 300_000, 4
	step := limit / chunks
	counts := make([]int, chunks)
	var wg sync.WaitGroup
	for i := range chunks {
		wg.Add(1)
		go func() {
			defer wg.Done()
			// Each goroutine writes only its own slot, so no lock is needed.
			counts[i] = countPrimes(i*step, (i+1)*step)
		}()
	}
	wg.Wait()
	total := 0
	for _, c := range counts {
		total += c
	}
	fmt.Println(counts)
	fmt.Println(total, "primes below", limit)
}

// [7393 6455 6172 5977]
// 25997 primes below 300000
```

</div>
</div>

Notice that the work is split so that **nothing is shared while it runs**: each worker gets its own range and returns its own count, and the results are combined once at the end. That's the easiest kind of parallelism to get right. Rust's [rayon](/languages/frameworks/rust/rayon/) turns it into one line: `(2..limit).into_par_iter().filter(|&n| is_prime(n)).count()`.

## How the three compare

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Unit of concurrency | `threading.Thread`, or a process | `std::thread`, or an async task | Goroutine (`go f()`) |
| Wait for them all | `t.join()` for each | `thread::scope`, or `handle.join()` | `sync.WaitGroup` |
| Mutex | `threading.Lock` | `Mutex<T>` (owns the data) | `sync.Mutex` |
| Many readers, one writer | No standard lock | `RwLock<T>` | `sync.RWMutex` |
| Atomic counter | None (use a lock) | `AtomicU64` and friends | `atomic.Int64` and friends |
| Channel or queue | `queue.Queue` | `mpsc::channel` (or `crossbeam`) | `chan T` |
| Wait for a condition | `threading.Condition` | `Condvar` | `sync.Cond`, or a channel |
| Limit how many run at once | `Semaphore`, or a pool's `max_workers` | A fixed number of worker threads | A buffered channel used as a semaphore |
| Ready-made pool | `concurrent.futures` | `rayon` | A few goroutines reading one channel |
| CPU parallelism | Processes (`ProcessPoolExecutor`) | Threads | Goroutines |
| Catching data races | Testing and care | The compiler | `go test -race` |

## Mistakes that bite

- **Locking the writes but not the reads.** A reader without the lock can see a half-updated value, like a balance after the debit but before the credit. Every access to shared data needs the lock, reads included.
- **Check, then act.** `if key not in cache: cache[key] = load(key)` races even if each step is safe on its own: two threads can both see the key missing. The check and the action must happen under one lock (or use an atomic "insert if absent" operation).
- **Holding a lock while doing slow work.** Network calls, disk reads or long computations inside a lock make every other thread queue up. Copy what you need, release the lock, then do the slow part.
- **Taking locks in different orders.** That's the deadlock in the visual. Pick an order (by account number, by address) and always follow it.
- **Threads for CPU-heavy Python.** Because of the GIL, four threads computing in Python run no faster than one. Use `ProcessPoolExecutor`, or a library like NumPy that does its work outside the GIL.
- **Forgetting to stop workers.** A worker waiting on a queue nobody will ever close keeps the program alive (or leaks a goroutine forever). Every pool needs a clear "no more work" signal.
- **Copying a mutex in Go.** Passing a struct that contains a `sync.Mutex` by value copies the lock, and the copy protects nothing. Use pointer receivers; `go vet` warns about this.
- **Unwrapping a poisoned mutex in Rust.** If a thread panics while holding a lock, the `Mutex` is marked poisoned and `lock().unwrap()` panics in every other thread too. That's usually what you want, but know where the second panic came from.
- **Using `sleep` to wait for another thread.** It works on your machine and fails on a busy one. Wait for the actual event: `join`, a channel receive, a `WaitGroup`.
- **One thread per item.** Spawning a million threads for a million jobs exhausts memory. Use a fixed-size pool. (Goroutines are cheap enough that thousands are fine, but a million still deserve a pool.)

## Choosing a model

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Use threads (or goroutines) when

- The work is a set of independent jobs: give them to a worker pool and pass results back through a channel.
- You need a few long-running background tasks next to the main program: a cache refresher, a log shipper.
- You need CPU parallelism in Rust or Go.
- Some state really must be shared: protect it with a lock kept next to the data, or an atomic for a simple counter or flag.

</div>
<div class="verdict-no" markdown="1">
### Reach for something else when

- You're waiting on thousands of network connections at once: [async IO](/languages/general/async-io/) handles them on a few threads with far less memory.
- You need CPU parallelism in Python: use processes, or push the work into NumPy or a compiled extension.
- The task is "apply this function to every item": a parallel iterator (rayon) or `pool.map` is simpler and harder to get wrong than hand-built threads.
- The work must survive a crash or be spread over several machines: use a job queue (Celery, Sidekiq-style queues, or a message broker), not in-process threads.

</div>
</div>

## Check yourself

<details class="check">
<summary>Two threads each run counter += 1 once, starting from 0, without a lock. What values can the counter end with?</summary>
<p>1 or 2. If one thread finishes its read, add and write before the other reads, the result is 2. If both read 0 before either writes, both write 1, and one increment is lost.</p>
</details>

<details class="check">
<summary>Python has a global interpreter lock. Why can counter += 1 still race in Python threads?</summary>
<p>The GIL makes each bytecode instruction atomic, but counter += 1 is several instructions: load, add, store. A thread switch can happen between them, exactly as in the visual.</p>
</details>

<details class="check">
<summary>Thread A locks the accounts in the order (from, to). It transfers from X to Y while thread B transfers from Y to X. What can happen, and how do you fix it?</summary>
<p>A deadlock: A holds X and waits for Y, B holds Y and waits for X. Fix it by locking in a fixed global order, for example the account with the lower ID first, whichever direction the money moves.</p>
</details>

<details class="check">
<summary>Why does the Go prime-counting example need no mutex even though four goroutines write to the same slice?</summary>
<p>Each goroutine writes a different element, and nothing reads the slice until wg.Wait() has returned. Distinct elements are distinct memory locations, and the WaitGroup makes the writes visible to the main goroutine afterwards.</p>
</details>

<details class="check">
<summary>You need to fetch 10,000 URLs as fast as possible. Why is "one thread per URL" a bad plan, and what's better?</summary>
<p>10,000 threads cost a lot of memory and would open 10,000 connections at once, which can overwhelm both your machine and the servers. Use a pool of, say, 20 to 100 workers (or async IO with a concurrency limit) so a bounded number of requests are in flight at any time.</p>
</details>
