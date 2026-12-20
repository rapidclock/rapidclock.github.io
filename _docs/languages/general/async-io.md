---
title: "Async IO: Many Tasks on One Thread"
description: How async/await works in Python and Rust, and why Go doesn't need it. Running requests concurrently instead of one by one, timeouts and cancellation, limiting how much runs at once, and the blocking call that freezes everything.
permalink: /languages/general/async-io/
level: Advanced
time: 40 min
prereqs:
  - /languages/general/detailed-concurrency/
  - /languages/http-client/
next:
  - /languages/frameworks/python/fastapi/
  - /languages/frameworks/rust/tokio/
requires:
  rust: [tokio+full]
---

## Why it matters

A typical web service spends almost all of its time waiting: for the database, for another API, for the client to send the rest of its request. A thread per request works, until you have ten thousand open connections and ten thousand threads, each with its own memory, mostly asleep.

Async IO handles that waiting differently. Thousands of tasks share a handful of threads, and a task costs a few hundred bytes instead of megabytes. Python's `asyncio`, Rust's `async`/`.await` with Tokio, and the way Go's runtime schedules goroutines are all built on the same idea. Knowing it explains the rules that otherwise feel arbitrary: why you mustn't call `time.sleep` in async code, why `await`ing in a loop is slow, and why a forgotten future in Rust does nothing at all.

## The mental model

### Step 1: Most of the time is spent waiting

Sending a request takes microseconds of CPU. Waiting for the answer takes milliseconds: a thousand times longer. While a program waits on the network, disk or a database, the CPU has nothing to do for it. Work like this is called **I/O-bound**, and it's what async is for. Work that keeps the CPU busy (resizing images, parsing huge files) is **CPU-bound**, and async doesn't make it any faster.

### Step 2: An event loop runs many tasks on one thread

Instead of one thread per job, an **event loop** keeps a list of **tasks**. It runs one until that task has to wait, then switches to another that's ready. Meanwhile it asks the operating system (through `epoll`, `kqueue` or IOCP) to tell it when any of the pending sockets has data. When one does, the task waiting on it becomes ready again. One thread, many conversations in progress.

### Step 3: `await` is where a task can pause

A task only gives up the thread at an `await`. Between two `await`s, it runs without interruption. That's why this is called **cooperative** multitasking, and it has two consequences:

- **The good:** code between `await`s can't be interrupted by other tasks on the same loop, so many of the races from the [concurrency page](/languages/general/detailed-concurrency/) disappear.
- **The bad:** a task that never awaits, because it's computing or calling a blocking function like `time.sleep` or `requests.get`, holds the thread hostage. Every other task freezes until it's done.

### Step 4: Awaiting in turn is not concurrency

`await fetch(a)` then `await fetch(b)` runs them one after another: b doesn't start until a is finished. To overlap the waiting, start them all first and then wait for all of them: `asyncio.gather`, `tokio::join!`, or spawning tasks. That's the difference between "async" and "concurrent".

### Step 5: Calling an async function doesn't run it

In Python, `fetch(a)` without `await` creates a coroutine object and does nothing. In Rust, an `async fn` returns a **future**, which is inert until something polls it, usually by `.await`ing it or handing it to `tokio::spawn`. Forget the `await`, and the work silently never happens.

### Step 6: Go hides the loop

Go has no `async` or `await`. Goroutines are so cheap (a few kilobytes each) that you write ordinary blocking code, one goroutine per job, and the Go runtime runs its own event loop underneath: when a goroutine blocks on the network, the runtime parks it and runs another on the same OS thread. You get the efficiency without colouring your functions async or not. The rules about cancellation and limits still apply, through `context.Context` and channels.

## Try it yourself

Each task makes one request: a little CPU work, a wait for the response, a little more CPU work. Compare **await one at a time** with **gather**, and watch the event loop row: it's idle most of the time either way, but with gather the waits overlap. Then try **one blocking call**, and see a task whose response arrived sit waiting because the loop is stuck.

{% include viz.html type="event-loop" %}

## Run things concurrently

Three fake requests take 0.3, 0.2 and 0.1 seconds (sleeping stands in for the network). Awaited one by one, they take 0.6 seconds. Started together, they take as long as the slowest.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import asyncio
import time


async def fetch(name: str, seconds: float) -> str:
    await asyncio.sleep(seconds)  # stands in for a network request
    return f"{name}: ok"


async def main() -> None:
    start = time.perf_counter()
    a = await fetch("users", 0.3)
    b = await fetch("orders", 0.2)  # doesn't start until users is done
    c = await fetch("prices", 0.1)
    print("one at a time:", [a, b, c], f"{time.perf_counter() - start:.1f}s")

    start = time.perf_counter()
    # gather starts all three, then waits for all of them. Results keep their order.
    results = await asyncio.gather(fetch("users", 0.3), fetch("orders", 0.2), fetch("prices", 0.1))
    print("together:     ", results, f"{time.perf_counter() - start:.1f}s")


if __name__ == "__main__":
    asyncio.run(main())  # creates the event loop, runs main, closes the loop
# one at a time: ['users: ok', 'orders: ok', 'prices: ok'] 0.6s
# together:      ['users: ok', 'orders: ok', 'prices: ok'] 0.3s
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
// Cargo.toml: tokio = { version = "1", features = ["full"] }
use std::time::{Duration, Instant};
use tokio::time::sleep;

async fn fetch(name: &str, ms: u64) -> String {
    sleep(Duration::from_millis(ms)).await; // stands in for a network request
    format!("{name}: ok")
}

#[tokio::main] // starts the Tokio runtime and runs main on it
async fn main() {
    let start = Instant::now();
    let a = fetch("users", 300).await;
    let b = fetch("orders", 200).await; // doesn't start until users is done
    let c = fetch("prices", 100).await;
    println!("one at a time: {:?} {:.1}s", [a, b, c], start.elapsed().as_secs_f64());

    let start = Instant::now();
    // join! polls all three futures together and waits for all of them.
    let (a, b, c) = tokio::join!(fetch("users", 300), fetch("orders", 200), fetch("prices", 100));
    println!("together:      {:?} {:.1}s", [a, b, c], start.elapsed().as_secs_f64());
}
// one at a time: ["users: ok", "orders: ok", "prices: ok"] 0.6s
// together:      ["users: ok", "orders: ok", "prices: ok"] 0.3s
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"sync"
	"time"
)

func fetch(name string, d time.Duration) string {
	time.Sleep(d) // stands in for a network request; blocks only this goroutine
	return name + ": ok"
}

type job struct {
	name string
	d    time.Duration
}

func main() {
	jobs := []job{
		{"users", 300 * time.Millisecond},
		{"orders", 200 * time.Millisecond},
		{"prices", 100 * time.Millisecond},
	}

	start := time.Now()
	var seq []string
	for _, j := range jobs {
		seq = append(seq, fetch(j.name, j.d))
	}
	fmt.Printf("one at a time: %q %.1fs\n", seq, time.Since(start).Seconds())

	start = time.Now()
	results := make([]string, len(jobs))
	var wg sync.WaitGroup
	for i, j := range jobs {
		wg.Add(1)
		go func() {
			defer wg.Done()
			results[i] = fetch(j.name, j.d) // each goroutine fills its own slot
		}()
	}
	wg.Wait()
	fmt.Printf("together:      %q %.1fs\n", results, time.Since(start).Seconds())
}

// one at a time: ["users: ok" "orders: ok" "prices: ok"] 0.6s
// together:      ["users: ok" "orders: ok" "prices: ok"] 0.3s
```

</div>
</div>

Rust's `join!` runs the three futures concurrently **inside one task**. To run them as separate tasks that the runtime can spread across threads, use `tokio::spawn`, which is what the next examples do.

## Timeouts and cancellation

Two things every async program needs. A **deadline** on anything that might hang. And a way to **cancel** work nobody needs any more: when one of three parallel requests fails and the whole operation is going to fail anyway, the other two should stop rather than run to completion for nothing.

Each language cancels differently. Python raises `CancelledError` inside the task at its current `await`. Rust simply drops the future, so it never gets polled again. Go can't stop a goroutine from outside, so you pass a `context.Context` and the goroutine checks whether it's been cancelled.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import asyncio

cancelled: list[str] = []


async def slow_query() -> str:
    await asyncio.sleep(1)
    return "rows"


async def worker(name: str, seconds: float, fail: bool = False) -> str:
    try:
        await asyncio.sleep(seconds)
        if fail:
            raise ValueError(f"{name} failed")
        return name
    except asyncio.CancelledError:
        cancelled.append(name)
        raise  # always let cancellation continue upwards


async def main() -> None:
    # 1. A deadline for one operation.
    try:
        async with asyncio.timeout(0.2):
            await slow_query()
    except TimeoutError:
        print("query: gave up after 0.2s")

    # 2. A group of tasks that succeed or fail together. If one raises,
    #    the TaskGroup cancels the rest and waits for them to stop.
    try:
        async with asyncio.TaskGroup() as tg:
            tg.create_task(worker("a", 0.5))
            tg.create_task(worker("b", 0.1, fail=True))
            tg.create_task(worker("c", 0.5))
    except* ValueError as group:
        print("group failed:", group.exceptions[0])
    print("cancelled:", sorted(cancelled))


if __name__ == "__main__":
    asyncio.run(main())
# query: gave up after 0.2s
# group failed: b failed
# cancelled: ['a', 'c']
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;
use std::time::Duration;
use tokio::task::JoinSet;
use tokio::time::{sleep, timeout};

async fn slow_query() -> &'static str {
    sleep(Duration::from_secs(1)).await;
    "rows"
}

async fn worker(name: &'static str, ms: u64, fail: bool) -> Result<&'static str, String> {
    sleep(Duration::from_millis(ms)).await;
    if fail {
        return Err(format!("{name} failed"));
    }
    Ok(name)
}

#[tokio::main]
async fn main() {
    // 1. A deadline for one operation. On timeout, the future is dropped: cancelled.
    if timeout(Duration::from_millis(200), slow_query()).await.is_err() {
        println!("query: gave up after 0.2s");
    }

    // 2. A group of tasks. When one fails, abort the rest.
    let mut set = JoinSet::new();
    let mut names = HashMap::new();
    for (name, ms, fail) in [("a", 500, false), ("b", 100, true), ("c", 500, false)] {
        let handle = set.spawn(worker(name, ms, fail));
        names.insert(handle.id(), name);
    }
    let mut cancelled = Vec::new();
    while let Some(joined) = set.join_next().await {
        match joined {
            Ok(Err(e)) => {
                println!("group failed: {e}");
                set.abort_all(); // cancel everything still running
            }
            Ok(Ok(name)) => println!("{name} finished"),
            Err(e) if e.is_cancelled() => cancelled.push(names[&e.id()]),
            Err(e) => panic!("task panicked: {e}"),
        }
    }
    cancelled.sort();
    println!("cancelled: {cancelled:?}");
}
// query: gave up after 0.2s
// group failed: b failed
// cancelled: ["a", "c"]
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"context"
	"errors"
	"fmt"
	"slices"
	"sync"
	"time"
)

func slowQuery(ctx context.Context) (string, error) {
	select {
	case <-time.After(time.Second):
		return "rows", nil
	case <-ctx.Done(): // the deadline passed or someone cancelled
		return "", ctx.Err()
	}
}

func worker(ctx context.Context, name string, d time.Duration, fail bool) error {
	select {
	case <-time.After(d):
		if fail {
			return fmt.Errorf("%s failed", name)
		}
		return nil
	case <-ctx.Done():
		return ctx.Err()
	}
}

type work struct {
	name string
	d    time.Duration
	fail bool
}

func main() {
	// 1. A deadline for one operation.
	ctx, cancel := context.WithTimeout(context.Background(), 200*time.Millisecond)
	defer cancel()
	if _, err := slowQuery(ctx); errors.Is(err, context.DeadlineExceeded) {
		fmt.Println("query: gave up after 0.2s")
	}

	// 2. A group of goroutines sharing one context. The first error cancels it.
	group, cancelGroup := context.WithCancel(context.Background())
	defer cancelGroup()
	var (
		mu        sync.Mutex
		firstErr  error
		cancelled []string
		wg        sync.WaitGroup
	)
	jobs := []work{
		{"a", 500 * time.Millisecond, false},
		{"b", 100 * time.Millisecond, true},
		{"c", 500 * time.Millisecond, false},
	}
	for _, w := range jobs {
		wg.Add(1)
		go func() {
			defer wg.Done()
			err := worker(group, w.name, w.d, w.fail)
			mu.Lock()
			defer mu.Unlock()
			switch {
			case errors.Is(err, context.Canceled):
				cancelled = append(cancelled, w.name)
			case err != nil && firstErr == nil:
				firstErr = err
				cancelGroup() // tell the others to stop
			}
		}()
	}
	wg.Wait()
	slices.Sort(cancelled)
	fmt.Println("group failed:", firstErr)
	fmt.Printf("cancelled: %q\n", cancelled)
}

// query: gave up after 0.2s
// group failed: b failed
// cancelled: ["a" "c"]
```

</div>
</div>

Python's `TaskGroup` and Rust's `JoinSet` are **structured concurrency**: tasks belong to a scope, and the scope doesn't end until all of them have finished or been cancelled. No task outlives the code that started it, so nothing keeps running in the background after an error. In Go, the `golang.org/x/sync/errgroup` package packages the cancel-on-first-error pattern above into a few lines.

## Limit how much runs at once

Starting ten thousand requests at once is easy with async, and usually a mistake: you'll run out of sockets, hit the other service's rate limit, or simply overload it. A **semaphore** with N permits lets at most N tasks into a section at a time; the rest wait their turn. Here, ten jobs run with a limit of three.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import asyncio


async def main() -> None:
    limit = asyncio.Semaphore(3)
    in_flight = peak = 0

    async def fetch(i: int) -> int:
        nonlocal in_flight, peak
        async with limit:  # waits here while 3 others hold a permit
            # No lock needed: nothing else runs between these lines, as there's no await.
            in_flight += 1
            peak = max(peak, in_flight)
            await asyncio.sleep(0.05)
            in_flight -= 1
        return i * i

    results = await asyncio.gather(*(fetch(i) for i in range(10)))
    print(results)
    print("most at once:", peak)


if __name__ == "__main__":
    asyncio.run(main())
# [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
# most at once: 3
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::sync::Arc;
use std::sync::atomic::{AtomicUsize, Ordering::SeqCst};
use std::time::Duration;
use tokio::sync::Semaphore;
use tokio::time::sleep;

#[tokio::main]
async fn main() {
    let limit = Arc::new(Semaphore::new(3));
    // Spawned tasks may run on different threads, so the counters are atomics.
    let in_flight = Arc::new(AtomicUsize::new(0));
    let peak = Arc::new(AtomicUsize::new(0));

    let mut handles = Vec::new();
    for i in 0..10u64 {
        let (limit, in_flight, peak) = (limit.clone(), in_flight.clone(), peak.clone());
        handles.push(tokio::spawn(async move {
            // Waits here while 3 others hold a permit; released when _permit is dropped.
            let _permit = limit.acquire().await.unwrap();
            let now = in_flight.fetch_add(1, SeqCst) + 1;
            peak.fetch_max(now, SeqCst);
            sleep(Duration::from_millis(50)).await;
            in_flight.fetch_sub(1, SeqCst);
            i * i
        }));
    }
    let mut results = Vec::new();
    for handle in handles {
        results.push(handle.await.unwrap()); // awaiting in order keeps results in order
    }
    println!("{results:?}");
    println!("most at once: {}", peak.load(SeqCst));
}
// [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
// most at once: 3
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"sync"
	"time"
)

func main() {
	limit := make(chan struct{}, 3) // a buffered channel works as a semaphore
	var (
		mu       sync.Mutex
		inFlight int
		peak     int
		wg       sync.WaitGroup
	)
	results := make([]int, 10)
	for i := range 10 {
		wg.Add(1)
		go func() {
			defer wg.Done()
			limit <- struct{}{}        // blocks while 3 others hold a slot
			defer func() { <-limit }() // give the slot back

			mu.Lock()
			inFlight++
			peak = max(peak, inFlight)
			mu.Unlock()

			time.Sleep(50 * time.Millisecond)

			mu.Lock()
			inFlight--
			mu.Unlock()
			results[i] = i * i
		}()
	}
	wg.Wait()
	fmt.Println(results)
	fmt.Println("most at once:", peak)
}

// [0 1 4 9 16 25 36 49 64 81]
// most at once: 3
```

</div>
</div>

Notice the comment in the Python version. In a single-threaded event loop, the three lines between `async with` and `await` can't be interrupted, so updating `in_flight` needs no lock. Rust's Tokio runs tasks on several threads, and Go's goroutines run in parallel, so both need atomics or a mutex for the same counters.

## How the three compare

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Model | `async`/`await` on an event loop | `async`/`.await` futures on a runtime | Blocking code in goroutines; the runtime multiplexes |
| Runtime | `asyncio` (built in) | Tokio (most common; not built in) | Built into the language |
| Threads used | One per event loop | Several (one per core by default) | Several (one per core by default) |
| Start a task | `asyncio.create_task(coro)` | `tokio::spawn(future)` | `go f()` |
| Wait for several | `asyncio.gather`, `TaskGroup` | `tokio::join!`, `JoinSet` | `sync.WaitGroup`, `errgroup` |
| Timeout | `asyncio.timeout(s)` | `tokio::time::timeout(d, fut)` | `context.WithTimeout` |
| Cancellation | `task.cancel()` raises `CancelledError` | Drop the future, or `handle.abort()` | Cancel a `context`; code must check it |
| Limit concurrency | `asyncio.Semaphore` | `tokio::sync::Semaphore` | Buffered channel |
| Run blocking code | `await asyncio.to_thread(f)` | `tokio::task::spawn_blocking(f)` | Just call it |
| Sleep | `await asyncio.sleep(s)` | `tokio::time::sleep(d).await` | `time.Sleep(d)` |

## Mistakes that bite

- **Blocking the event loop.** `time.sleep`, `requests.get`, a synchronous database driver or a long computation inside an `async def` freezes every task on the loop. Use the async version (`asyncio.sleep`, `httpx.AsyncClient`, an async driver), or push the blocking call to a thread with `asyncio.to_thread` / `spawn_blocking`. Python's debug mode (`PYTHONASYNCIODEBUG=1`) warns about slow callbacks.
- **Forgetting to await.** `fetch(url)` without `await` in Python returns a coroutine and runs nothing (you'll get a "never awaited" warning). In Rust, an un-awaited future does nothing at all, and the compiler only warns.
- **Awaiting in a loop when you meant to overlap.** `for url in urls: await fetch(url)` is sequential. Use `gather`, `TaskGroup`, `join!` or `JoinSet`.
- **Fire-and-forget tasks.** In Python, the loop keeps only a weak reference to a task created with `create_task`, so a task you don't store can be garbage-collected mid-flight. Exceptions in tasks nobody awaits are lost. Keep a reference, or use a `TaskGroup`.
- **Swallowing `CancelledError`.** A bare `except Exception` doesn't catch it in modern Python, but `except BaseException` or `except:` does, and then cancellation silently stops working. Always re-raise it.
- **Holding a lock across an `await`.** In Rust, holding a `std::sync::Mutex` guard across `.await` can deadlock the runtime thread (and makes the future non-`Send`). Release it first, or use `tokio::sync::Mutex` when you really must hold it.
- **No limit on concurrency.** `gather` over 50,000 URLs opens 50,000 connections. Use a semaphore or a fixed pool of worker tasks.
- **Expecting async to speed up computation.** An event loop runs one thing at a time. CPU-bound work needs threads (Rust, Go) or processes (Python), not `async`.
- **Ignoring the context in Go.** A goroutine that never checks `ctx.Done()` keeps running after its caller has given up. Pass the context into every blocking call that accepts one (`http.NewRequestWithContext`, database queries).

## Choosing async

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Use async when

- You handle many connections at once: web servers, proxies, chat, websockets, crawlers.
- One request fans out to several services and you want them in parallel.
- Your framework is already async: FastAPI, aiohttp, Axum, anything built on Tokio.
- You need fine-grained timeouts and cancellation across many concurrent operations.

</div>
<div class="verdict-no" markdown="1">
### Stick with plain code or threads when

- The program does one thing at a time: a script, a CLI tool, a batch job. Async adds complexity for nothing.
- The work is CPU-bound: use processes in Python, threads or [rayon](/languages/frameworks/rust/rayon/) in Rust, goroutines in Go.
- Your libraries are synchronous (many database drivers, SDKs): a thread pool around them is simpler than wrapping each call.
- You're in Go: goroutines already give you async efficiency with ordinary code.

</div>
</div>

## Check yourself

<details class="check">
<summary>Three requests take 1, 2 and 3 seconds. How long does awaiting them one after another take, and how long with gather?</summary>
<p>About 6 seconds one after another, since each starts after the previous one finishes. About 3 seconds with gather, since all three wait at the same time and you only wait for the slowest.</p>
</details>

<details class="check">
<summary>An async web server becomes unresponsive whenever one endpoint is called. That endpoint calls requests.get(). Why?</summary>
<p>requests.get() is blocking: it holds the event loop's only thread until the response arrives, so no other task can run. Use an async client (httpx.AsyncClient) or run it in a thread with asyncio.to_thread.</p>
</details>

<details class="check">
<summary>Why does the Python semaphore example update in_flight without a lock, while the Rust and Go versions need atomics or a mutex?</summary>
<p>asyncio runs all tasks on one thread and switches only at await, so the lines between two awaits run without interruption. Tokio and Go run tasks on several threads at once, so two can update the counter at the same instant.</p>
</details>

<details class="check">
<summary>In Rust, you write let f = fetch(url); and never use f. What happens?</summary>
<p>Nothing: async functions return a future that does no work until it's polled, by .await or tokio::spawn. The request is never sent. The compiler warns that the future is unused.</p>
</details>

<details class="check">
<summary>How does a Go goroutine find out it has been cancelled?</summary>
<p>It can't be stopped from outside. It receives a context.Context and checks it: by selecting on ctx.Done() while it waits, or by passing ctx to calls (HTTP requests, database queries) that check it for you.</p>
</details>
