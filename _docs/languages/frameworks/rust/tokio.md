---
title: Tokio
description: Rust's most widely used async runtime. How it schedules tasks across threads, the channels and select! that tie tasks together, and a complete TCP server with graceful shutdown.
permalink: /languages/frameworks/rust/tokio/
level: Advanced
time: 30 min
prereqs:
  - /languages/general/async-io/
  - /languages/tcp-streams/
next:
  - /languages/frameworks/rust/tower-axum/
  - /languages/frameworks/rust/reqwest/
requires:
  rust: [tokio+full]
---

## What it's for

Rust's `async fn` and `.await` are part of the language, but the language doesn't come with anything that **runs** futures. Tokio is that missing piece: a scheduler that runs your tasks on a pool of threads, plus async versions of everything that waits: TCP and UDP sockets, timers, files, processes, signals, and the channels and locks tasks use to talk to each other.

Most of the Rust server ecosystem is built on it: Axum, Tonic (gRPC), Hyper, reqwest, SQLx. If you're writing a networked service in Rust, you're almost certainly using Tokio, directly or underneath. The [async IO guide](/languages/general/async-io/) covers the general ideas; this page is about Tokio itself.

## The mental model

**A task is a future the runtime owns.** `tokio::spawn(future)` hands a future to the runtime, which polls it until it finishes. Tasks are cheap (a few hundred bytes), so spawning one per connection or per request is normal. The `JoinHandle` you get back lets you await the result, or abort the task.

**Worker threads steal work.** The default (multi-threaded) runtime starts one worker thread per CPU core. Each has a queue of ready tasks; an idle worker steals from a busy one. A task can resume on a different thread from the one it started on, which is why spawned futures must be `Send` and `'static`.

**Tasks only switch at `.await`.** If a task runs a long computation or a blocking call, it holds its worker thread hostage. Tokio has a separate **blocking pool** for that: `tokio::task::spawn_blocking(|| ...)` runs a closure on a thread where blocking is fine.

**Channels connect tasks.** Each channel type fits one shape of communication:

| Channel | Shape | Typical use |
| --- | --- | --- |
| `mpsc` | Many senders, one receiver, bounded queue | Work queue, events into an actor |
| `oneshot` | One value, once | Reply to a single request |
| `broadcast` | Every receiver gets every message | Fan out events to subscribers |
| `watch` | Receivers see the latest value only | Config changes, a shutdown flag |

**`select!` waits for whichever comes first.** It polls several futures and runs the branch of the first one to finish, **dropping the others**. Dropping a future cancels it, so the futures you put in `select!` need to be **cancel-safe**: losing them halfway mustn't lose data. Tokio's docs say which methods are (`accept`, `recv`, `next_line` are; `read_exact` isn't).

## A complete example

A line-based TCP server that shouts back what it receives, with **graceful shutdown**: when told to stop, it stops accepting new connections, tells each open connection, waits for them to finish, and reports how much work it did. A client in the same program talks to it. This is the skeleton of most Tokio services.

```rust
// Cargo.toml: tokio = { version = "1", features = ["full"] }
use std::time::Duration;
use tokio::io::{AsyncBufReadExt, AsyncWriteExt, BufReader};
use tokio::net::{TcpListener, TcpStream};
use tokio::sync::watch;
use tokio::task::JoinSet;

/// Serve one connection until the client leaves or shutdown is signalled.
async fn handle(stream: TcpStream, mut shutdown: watch::Receiver<bool>) -> std::io::Result<u32> {
    let (reader, mut writer) = stream.into_split();
    let mut lines = BufReader::new(reader).lines();
    let mut handled = 0;
    loop {
        tokio::select! {
            // next_line is cancel-safe: if shutdown wins, no partial line is lost.
            line = lines.next_line() => {
                let Some(line) = line? else { break }; // client closed the connection
                writer.write_all(format!("{}\n", line.to_uppercase()).as_bytes()).await?;
                handled += 1;
            }
            _ = shutdown.changed() => {
                writer.write_all(b"server shutting down\n").await?;
                break;
            }
        }
    }
    Ok(handled)
}

/// Accept connections until shutdown, then wait for the open ones to finish.
async fn serve(listener: TcpListener, mut shutdown: watch::Receiver<bool>) -> u32 {
    let mut connections = JoinSet::new();
    loop {
        tokio::select! {
            accepted = listener.accept() => {
                let Ok((stream, _addr)) = accepted else { continue };
                // One task per connection; each gets its own view of the shutdown flag.
                connections.spawn(handle(stream, shutdown.clone()));
            }
            _ = shutdown.changed() => break, // stop accepting
        }
    }
    let mut total = 0;
    while let Some(finished) = connections.join_next().await {
        if let Ok(Ok(n)) = finished {
            total += n;
        }
    }
    total
}

#[tokio::main]
async fn main() -> std::io::Result<()> {
    let listener = TcpListener::bind("127.0.0.1:0").await?;
    let addr = listener.local_addr()?;
    let (stop, stop_rx) = watch::channel(false);
    let server = tokio::spawn(serve(listener, stop_rx));

    // A client, in the same program for the demo.
    let stream = TcpStream::connect(addr).await?;
    let (reader, mut writer) = stream.into_split();
    let mut replies = BufReader::new(reader).lines();
    for word in ["hello", "tokio"] {
        writer.write_all(format!("{word}\n").as_bytes()).await?;
        println!("{}", replies.next_line().await?.unwrap_or_default());
    }

    // In a real server this would follow tokio::signal::ctrl_c().await.
    stop.send(true).expect("server is still running");
    println!("{}", replies.next_line().await?.unwrap_or_default());

    // Never wait forever for a shutdown: give it a deadline.
    let handled = tokio::time::timeout(Duration::from_secs(5), server)
        .await
        .expect("shutdown took too long")
        .expect("server task panicked");
    println!("server stopped after handling {handled} lines");
    Ok(())
}
// HELLO
// TOKIO
// server shutting down
// server stopped after handling 2 lines
```

The pieces to notice:

- **`#[tokio::main]`** builds a multi-threaded runtime and runs `main` on it. Use `#[tokio::main(flavor = "current_thread")]` for a single-threaded runtime (useful for small tools and tests).
- **`into_split`** gives an independent reader and writer for one socket, so one half can wait for input while the other writes.
- **A `watch` channel** holds the shutdown flag. Every task gets a clone of the receiver and finds out with `changed()`. The `CancellationToken` in `tokio-util` does the same job with a nicer API.
- **`JoinSet`** keeps track of the connection tasks, so the server can wait for all of them before it reports.

## Mistakes that bite

- **Blocking inside a task.** `std::thread::sleep`, `std::fs`, a synchronous database driver or a big computation freezes one worker thread and every task queued on it. Use `tokio::time::sleep`, `tokio::fs`, an async driver, or `spawn_blocking`.
- **Holding a `std::sync::Mutex` guard across `.await`.** The future becomes non-`Send` (so it won't spawn), and if it did, another task on the same thread could deadlock waiting for the lock. Release the guard before awaiting, or use `tokio::sync::Mutex` when you really must hold a lock across an await.
- **Unbounded channels everywhere.** `mpsc::unbounded_channel` never pushes back, so a fast producer and a slow consumer grow memory until the process dies. Use bounded `mpsc::channel(n)`: when it's full, `send().await` waits, which slows the producer down. That's **backpressure**.
- **Forgetting that `select!` cancels the losers.** A branch future that was halfway through `read_exact` loses the bytes it had read. Check each method's cancel-safety note, or keep long operations outside `select!` and select on a channel instead.
- **Spawning and forgetting.** A detached task's panic is only visible if someone awaits its `JoinHandle`. Keep handles (or a `JoinSet`) and check the results.
- **Creating a runtime inside async code.** Calling `Runtime::new()` or `block_on` from within a Tokio task panics. Use `.await`, or `spawn_blocking` if you're bridging to sync code that itself needs a runtime.
- **Enabling every feature in libraries.** `features = ["full"]` is fine in an application. A library should enable only what it uses (`rt`, `net`, `time`, `sync`, `macros`) so it doesn't bloat its users' builds.

## When to use it

Use Tokio for anything in Rust that juggles many connections or many waiting operations at once: web servers and API clients, proxies, chat and websocket servers, database-heavy services, network tools that talk to many hosts. It's also the default choice whenever a library you need (Axum, reqwest, SQLx, Tonic) is built on it, since mixing runtimes is painful.

Don't reach for it for a CLI that makes one or two requests (a blocking client like `ureq` or `reqwest::blocking` is simpler), or for CPU-bound work, where [rayon](/languages/frameworks/rust/rayon/) or plain threads are the right tool. Async adds compile-time cost and complexity; it pays off when there's a lot of waiting to overlap.

## Alternatives

| Option | Choose it when |
| --- | --- |
| Plain `std::thread` | A handful of concurrent jobs; no need for thousands of connections |
| `smol` | You want a small, simple runtime and your dependencies don't require Tokio |
| `glommio`, `monoio` | Thread-per-core designs with io_uring on Linux, for very high-throughput storage or network services |
| `embassy` | Async on microcontrollers, without an operating system |
| `async-std` | Older code only: it's discontinued, and its authors point to `smol` |

## Check yourself

<details class="check">
<summary>Why must a future passed to tokio::spawn be Send and 'static?</summary>
<p>The multi-threaded runtime may move a task between worker threads at any .await, so everything it holds must be safe to send to another thread. And the task can outlive the function that spawned it, so it can't borrow that function's local variables.</p>
</details>

<details class="check">
<summary>A handler calls std::thread::sleep(Duration::from_secs(1)). What happens to other requests?</summary>
<p>That worker thread is blocked for a second, so every task scheduled on it stalls too, even though they have work to do. Use tokio::time::sleep(...).await, which lets the worker run other tasks meanwhile.</p>
</details>

<details class="check">
<summary>Which channel would you use to tell 100 connection tasks that the server is shutting down?</summary>
<p>A watch channel (or tokio-util's CancellationToken): every receiver sees the latest value, and changed() wakes them all. A broadcast channel also works. An mpsc channel doesn't, because each message goes to only one receiver.</p>
</details>

<details class="check">
<summary>What does "cancel-safe" mean for a future used in select!?</summary>
<p>That dropping it before it completes loses nothing. If another branch wins, select! drops the unfinished futures, so a future that had already consumed some input (like read_exact) would lose it.</p>
</details>
