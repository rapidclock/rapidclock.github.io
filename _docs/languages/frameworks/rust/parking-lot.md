---
title: parking_lot
description: Smaller, faster locks for Rust. How parking_lot's Mutex and RwLock differ from the standard library's, no lock poisoning, upgradable reads for caches, and timed lock attempts.
permalink: /languages/frameworks/rust/parking-lot/
level: Advanced
time: 20 min
prereqs:
  - /languages/general/detailed-concurrency/
next:
  - /languages/frameworks/rust/rayon/
requires:
  rust: [parking_lot]
---

## What it's for

`parking_lot` provides drop-in alternatives to the standard library's `Mutex`, `RwLock`, `Condvar` and `Once`. They're smaller (a `Mutex<()>` is one byte), often faster when there's contention, and have a simpler API: `lock()` returns the guard directly instead of a `Result`, because these locks don't use **poisoning**. They also add things the standard locks lack: timed lock attempts, upgradable read locks, fair unlocking, and an optional deadlock detector.

The standard library's locks have improved a lot (on Linux they're now built on the same futex technique), so the speed gap is smaller than it once was. Today the API differences are often the main reason to choose `parking_lot`.

## The mental model

**"Parking" means sleeping without spinning forever.** When a lock is taken, a waiting thread spins briefly (the lock is usually released within nanoseconds), then **parks**: it goes to sleep in a global table keyed by the lock's address, and the thread that unlocks wakes it. Keeping the wait queues in that shared table instead of inside each lock is why the locks themselves can be a single byte.

**No poisoning.** With `std::sync::Mutex`, if a thread panics while holding the lock, the lock is marked poisoned and every later `lock()` returns an `Err`, on the theory that the data might be half-updated. `parking_lot` drops that idea: the lock is simply released during the panic. If your code can leave data inconsistent mid-update, protecting against that is your job.

**Upgradable reads.** An `RwLock` allows many readers or one writer. A third mode, `upgradable_read()`, coexists with ordinary readers but excludes other upgradable readers and writers, and can be turned into a write lock **without letting go**. That closes the gap in the classic "check under a read lock, then take a write lock" pattern, where another thread can sneak in between.

**Timed attempts.** `try_lock_for(duration)` waits up to a deadline and then gives up, returning `None`. That's useful for diagnostics ("this lock has been held for 5 seconds, something is wrong") and for work that's better skipped than delayed.

## A complete example

A compute-once cache shared by eight threads using an upgradable read, then two demonstrations of the API differences: a timed lock attempt, and what happens to each kind of mutex after a panic.

```rust
// Cargo.toml: parking_lot = "0.12"
use std::collections::HashMap;
use std::sync::atomic::{AtomicUsize, Ordering};
use std::thread;
use std::time::Duration;

use parking_lot::{Mutex, RwLock, RwLockUpgradableReadGuard};

fn expensive_square(n: u64) -> u64 {
    thread::sleep(Duration::from_millis(20)); // stands in for slow work
    n * n
}

fn get_or_compute(cache: &RwLock<HashMap<u64, u64>>, computed: &AtomicUsize, key: u64) -> u64 {
    // Fast path: many threads can read at once.
    if let Some(&v) = cache.read().get(&key) {
        return v;
    }
    // Slow path: one upgradable reader at a time; plain readers can still continue.
    let guard = cache.upgradable_read();
    if let Some(&v) = guard.get(&key) {
        return v; // another thread filled it while we waited
    }
    let v = expensive_square(key);
    computed.fetch_add(1, Ordering::Relaxed);
    // Become a writer without releasing the lock, so nobody else can compute it too.
    let mut writer = RwLockUpgradableReadGuard::upgrade(guard);
    writer.insert(key, v);
    v
}

fn main() {
    // 1. Eight threads ask for the same three keys, 50 times each.
    let cache = RwLock::new(HashMap::new());
    let computed = AtomicUsize::new(0);
    let total = AtomicUsize::new(0);
    thread::scope(|s| {
        for _ in 0..8 {
            s.spawn(|| {
                for i in 0..50 {
                    let v = get_or_compute(&cache, &computed, i % 3);
                    total.fetch_add(v as usize, Ordering::Relaxed);
                }
            });
        }
    });
    println!("400 lookups, {} computations, sum {}", computed.load(Ordering::Relaxed), total.load(Ordering::Relaxed));

    // 2. A timed attempt: give up instead of waiting forever.
    let config = Mutex::new("v1");
    let held = config.lock(); // no unwrap: lock() returns the guard
    thread::scope(|s| {
        s.spawn(|| match config.try_lock_for(Duration::from_millis(50)) {
            Some(guard) => println!("got the lock: {}", *guard),
            None => println!("gave up after 50 ms: someone else holds the lock"),
        });
    });
    drop(held);

    // 3. A panic while holding each kind of lock.
    std::panic::set_hook(Box::new(|_| {})); // keep the demo's panic message quiet
    let std_lock = std::sync::Mutex::new(0);
    let pl_lock = Mutex::new(0);
    thread::scope(|s| {
        let crashed = s.spawn(|| {
            let _a = std_lock.lock().unwrap();
            let _b = pl_lock.lock();
            panic!("crash while holding both locks");
        });
        let _ = crashed.join();
    });
    println!("std Mutex poisoned: {}", std_lock.lock().is_err());
    println!("parking_lot Mutex usable: {}", *pl_lock.lock() == 0);
}
// 400 lookups, 3 computations, sum 648
// gave up after 50 ms: someone else holds the lock
// std Mutex poisoned: true
// parking_lot Mutex usable: true
```

Three computations for 400 lookups: the upgradable read guarantees each key is computed exactly once, however the threads are scheduled. With separate read and write locks, two threads could both see the key missing, both compute it, and both write.

## Mistakes that bite

- **Assuming no poisoning means no risk.** If a thread panics halfway through updating two related fields, `parking_lot` lets the next thread see the half-updated state. Keep critical sections small, update in a way that can't be left halfway (build the new value, then assign it), or catch the problem with `std`'s poisoning instead.
- **Holding a guard across `.await`.** Like `std`'s locks, these block the thread. In async code, a guard held across an await can block a runtime worker or deadlock; release it first or use `tokio::sync::Mutex`.
- **Recursive locking.** Locking a `Mutex` you already hold deadlocks immediately. `ReentrantMutex` exists, but needing it usually signals a design that should be restructured.
- **Upgrading from an ordinary read guard.** Only an `upgradable_read()` guard can upgrade. Two threads that each hold a normal read lock and both try to "upgrade" by taking a write lock would deadlock; `parking_lot` prevents that by design, but you must use the right guard.
- **Writer starvation assumptions.** `parking_lot`'s `RwLock` is task-fair: a waiting writer blocks new readers. A thread that takes a read lock while already holding one can therefore deadlock if a writer queues in between. Don't take recursive read locks (or use `read_recursive()` deliberately).
- **Switching only for speed.** Measure first. With the standard library's modern futex-based locks, the difference is often small; the API is usually the better reason.

## When to use it

Choose `parking_lot` when you want lock guards without `unwrap()` noise, need timed lock attempts or upgradable reads, care about memory (many small locks, e.g. one per cache shard), or have measured contention on `std` locks. Many large crates use it internally for those reasons. If none of that applies, the standard library's locks are perfectly good and save a dependency.

## Alternatives

| Option | Choose it when |
| --- | --- |
| `std::sync::Mutex` / `RwLock` | The default; you want poisoning and no extra dependency |
| Atomics (`AtomicU64`, `AtomicBool`) | The shared state is a single counter or flag |
| `dashmap` | A concurrent `HashMap` with sharded locks, instead of one lock around a map |
| `arc-swap` | Read-mostly data (config) that's replaced wholesale: readers never block |
| `tokio::sync::Mutex` | The lock must be held across `.await` in async code |
| Channels | Ownership can move between threads instead of being shared |

## Check yourself

<details class="check">
<summary>Why does parking_lot's lock() return a guard directly while std's returns a Result?</summary>
<p>std's Mutex reports poisoning (a thread panicked while holding the lock) through that Result. parking_lot doesn't poison locks, so there's no error case to report.</p>
</details>

<details class="check">
<summary>Two threads both find a key missing under a read lock, then each takes a write lock and inserts it. What goes wrong, and how does an upgradable read fix it?</summary>
<p>Both compute the value, and one overwrites the other: wasted work, or worse if the computation has side effects. Only one thread can hold the upgradable read at a time, and it re-checks the key before computing, so the second thread finds the value already there.</p>
</details>

<details class="check">
<summary>When would you prefer try_lock_for over lock?</summary>
<p>When waiting indefinitely is worse than skipping or reporting: a health check that shouldn't hang, a periodic job that can try again next time, or a diagnostic that logs which lock has been held too long.</p>
</details>
