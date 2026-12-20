---
title: Rayon
description: Easy data parallelism in Rust. Turn iterators into parallel iterators, how work stealing splits the job across cores, map-reduce with fold and reduce, parallel sorting, and when parallelism doesn't pay.
permalink: /languages/frameworks/rust/rayon/
level: Intermediate
time: 20 min
prereqs:
  - /languages/general/detailed-concurrency/
  - /languages/functional-programming/
next:
  - /languages/frameworks/rust/parking-lot/
requires:
  rust: [rayon]
---

## What it's for

Rayon runs data-parallel work on all your CPU cores with almost no code change. If you have a `.iter()` chain that processes a big collection, changing it to `.par_iter()` usually makes it run in parallel, and the borrow checker guarantees you didn't introduce a data race in the process. It's the Rust answer to "I have a million items and eight cores".

It's for **CPU-bound** work: parsing, hashing, compressing, image processing, simulations, number crunching. For work that waits on the network, use async ([Tokio](/languages/frameworks/rust/tokio/)) instead.

## The mental model

**A parallel iterator is a splittable iterator.** Rayon keeps cutting the input in half until the pieces are small, and runs the pieces on a pool of worker threads (one per core by default). The same adapters you know from [iterators](/languages/functional-programming/) work: `map`, `filter`, `sum`, `collect`, `any`, `max_by_key`.

**Work stealing balances the load.** Each worker has its own queue of pieces. A worker that runs out steals half of another worker's remaining pieces. Uneven items (some fast, some slow) still finish close together, without you tuning anything.

**`join` is the primitive underneath.** `rayon::join(a, b)` says "these two closures may run in parallel". Parallel iterators are built from it, and you can use it directly for divide-and-conquer algorithms like merge sort or tree traversal.

**Closures must be safe to share.** The closures you pass run on several threads at once, so they can read shared data freely but can't mutate captured variables. The compiler rejects `let mut count = 0; v.par_iter().for_each(|_| count += 1)`. You return values and let rayon combine them instead (`map` + `sum`, or `fold` + `reduce`), or use an atomic.

**Order is kept where it matters.** `collect()` into a `Vec` keeps the input order, even though the items were processed out of order. `for_each`, by contrast, runs in no particular order.

## A complete example

Three common shapes of parallel work: a parallel count, a map-reduce word frequency over a large text, and a parallel sort, plus a pool of a fixed size.

```rust
// Cargo.toml: rayon = "1"
use std::collections::HashMap;
use rayon::prelude::*;

fn is_prime(n: u64) -> bool {
    n >= 2 && (2..).take_while(|d| d * d <= n).all(|d| n % d != 0)
}

fn main() {
    // 1. A parallel count: the only change from sequential code is into_par_iter().
    let primes = (0..2_000_000u64).into_par_iter().filter(|&n| is_prime(n)).count();
    println!("primes below 2,000,000: {primes}");

    // 2. Map-reduce: each worker builds its own map (fold), then the maps are merged (reduce).
    let words = ["tokio", "rayon", "serde", "rayon", "axum", "rayon", "serde"];
    let text: Vec<&str> = words.iter().cycle().take(700_000).copied().collect();
    let counts: HashMap<&str, usize> = text
        .par_iter()
        .fold(HashMap::new, |mut local, w| {
            *local.entry(*w).or_insert(0) += 1;
            local
        })
        .reduce(HashMap::new, |mut a, b| {
            for (w, n) in b {
                *a.entry(w).or_insert(0) += n;
            }
            a
        });
    let mut top: Vec<_> = counts.into_iter().collect();
    top.sort_by(|a, b| b.1.cmp(&a.1).then(a.0.cmp(b.0)));
    println!("word counts: {top:?}");

    // 3. Parallel sort, and collect() keeping the input order.
    let mut data: Vec<u64> = (0..1_000_000u64).map(|i| (i * 7_919) % 1_000_003).collect();
    data.par_sort_unstable();
    let squares: Vec<u64> = data[..5].par_iter().map(|x| x * x).collect();
    println!("smallest five squared: {squares:?}");

    // 4. A separate pool with a fixed number of threads, e.g. to leave cores free.
    let pool = rayon::ThreadPoolBuilder::new().num_threads(2).build().unwrap();
    let total: u64 = pool.install(|| (1..=1_000u64).into_par_iter().sum());
    println!("sum on a 2-thread pool: {total} (threads: {})", pool.current_num_threads());
}
// primes below 2,000,000: 148933
// word counts: [("rayon", 300000), ("serde", 200000), ("axum", 100000), ("tokio", 100000)]
// smallest five squared: [0, 1, 4, 9, 16]
// sum on a 2-thread pool: 500500 (threads: 2)
```

The word count shows the most useful pattern in rayon. `fold` gives each worker its own private `HashMap`, so there's no lock and no contention while counting. `reduce` then merges the handful of per-worker maps. Sharing one map behind a `Mutex` would be correct, but every insert would fight over the lock and the parallel version could easily be slower than the sequential one.

## Mistakes that bite

- **Parallelising tiny work.** Splitting, scheduling and combining cost something. A `par_iter` over 100 cheap items is slower than `iter`. Parallelism pays when there's a lot of data or each item is expensive; measure with realistic sizes.
- **Locking inside the closure.** A `Mutex` that every item touches turns parallel code back into sequential code, with overhead. Return values and combine them (`map`/`sum`, `fold`/`reduce`, `collect`).
- **Blocking inside rayon.** Network calls or `sleep` inside a parallel iterator tie up rayon's worker threads, which are meant for computation. Use async or a separate thread pool for I/O.
- **Calling rayon from async code.** A big `par_iter` inside a Tokio task blocks that runtime worker until it's done. Wrap it in `tokio::task::spawn_blocking`, or hand it to rayon with `rayon::spawn` and a oneshot channel.
- **Expecting `for_each` to run in order.** It doesn't. If order matters, `collect` (which preserves it) or sort afterwards.
- **Floating-point sums that change between runs.** Parallel `sum` adds in a different grouping each time, and floating-point addition isn't associative, so the last digits can differ. Use integers, or accept small differences.
- **Nested pools by accident.** Building a new `ThreadPool` in a loop or per request creates threads each time. Build custom pools once, or use the global one.

## When to use it

Use rayon when you have CPU-heavy work over collections or recursive structures in Rust: batch data processing, building indexes, image and audio processing, simulations, compiling or checking many independent files. It's at its best when items are independent and the work per item is meaningful. For a few long-running, different tasks, plain `std::thread::scope` is often clearer.

## Alternatives

| Option | Choose it when |
| --- | --- |
| `std::thread::scope` | A few distinct jobs to run side by side; no extra dependency |
| Tokio, async | The work is mostly waiting on I/O, not computing |
| SIMD (`std::simd`, `wide`), or auto-vectorisation | The bottleneck is a tight numeric loop on one core |
| `crossbeam` channels and scoped threads | Pipeline stages (producer → workers → consumer) rather than "the same operation on every item" |
| Polars, ndarray with rayon | Data-frame or array workloads that already parallelise internally |

## Check yourself

<details class="check">
<summary>Why does let mut total = 0; v.par_iter().for_each(|x| total += x); fail to compile?</summary>
<p>The closure runs on several threads at once, and each call would mutate total at the same time: a data race. Rayon's closures must be Fn and Sync. Write v.par_iter().sum() instead, or use an atomic.</p>
</details>

<details class="check">
<summary>What do fold and reduce each do in the word-count example?</summary>
<p>fold builds one private HashMap per chunk of work, counting words without any sharing. reduce then merges those partial maps pairwise into one result.</p>
</details>

<details class="check">
<summary>Does collect() on a parallel iterator keep the original order?</summary>
<p>Yes, for indexed sources like vectors and ranges: results land in their original positions even though they were computed out of order. for_each makes no such promise.</p>
</details>
