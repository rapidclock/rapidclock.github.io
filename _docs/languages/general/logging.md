---
title: "Logging: Levels, Structure and Destinations"
description: Logging that helps at 3 a.m. in Python, Rust and Go. Levels and how they filter, structured fields instead of string soup, request IDs that tie lines together, and sending different levels to different places.
permalink: /languages/general/logging/
level: Intermediate
time: 30 min
prereqs:
  - /languages/file-io/
  - /languages/file-formats/
next:
  - /languages/general/detailed-concurrency/
requires:
  rust: [tracing, tracing-subscriber+json]
---

## Why it matters

When a program misbehaves in production, you can't attach a debugger or add a print statement. The logs are what you have. Good logs let you answer "what happened to order 17?" in one search. Bad logs are either silent about exactly the thing you need, or so noisy that the useful line is buried under a million useless ones.

Python, Rust and Go all have the same building blocks: **levels** to say how important a message is, **fields** to make it searchable, and **handlers** that decide where each message goes and what it looks like. This page builds them up in that order.

## The mental model

### Step 1: A log call creates a record, not a line of text

`log.info("order placed", id=17)` doesn't write anything by itself. It creates a **record**: a level, a message, a time, the name of the logger, and any fields you attached. What happens next (whether it's kept, how it's formatted, where it ends up) is decided by configuration, not by the code that logged it. That separation is why libraries can log freely while the application decides what to keep.

### Step 2: Levels say how much attention a message needs

| Level | Use it for | Example |
| --- | --- | --- |
| DEBUG | Detail you only want while investigating | "cache miss key=user:42" |
| INFO | Normal events worth a record | "order placed id=17" |
| WARNING | Something odd that the program handled | "payment retry attempt=2" |
| ERROR | An operation failed and someone may need to act | "payment failed id=17" |

A level setting is a **threshold**: "INFO" means INFO and everything above it. Production usually runs at INFO; you turn on DEBUG for one module when you're chasing a problem.

### Step 3: Levels are checked twice

The **logger** has a level, and every **handler** (console, file, network) has its own. A record must pass the logger's level first, then each handler's. So a file handler set to DEBUG still receives no DEBUG records if the logger in front of it is set to INFO. This is the most common "why isn't my debug output showing up?" puzzle, and the visual below lets you see it happen.

### Step 4: Put data in fields, not in the sentence

`"User ada placed order 17 for 59.90"` is easy to read and hard to search. Fields (`user=ada order_id=17 total=59.90`) let a log tool filter `order_id=17` across millions of lines, chart `total`, or count errors per `user`. Written as JSON, each line becomes a small record that any tool can parse. This is **structured logging**, and it's the default in Go's `slog` and Rust's `tracing`.

### Step 5: Context ties the lines of one request together

A busy server interleaves log lines from hundreds of requests. Attaching a **request ID** to every line logged while handling a request lets you pull out exactly that request's story. Each language has a way to attach fields once instead of passing them to every call: a context variable in Python, a span in Rust, a child logger in Go.

### Step 6: Configure once, at the edge

Libraries and modules should only *get* a logger and log to it. The application's `main` sets levels, formats and destinations, once, at startup. Modern deployments usually log to standard output and let the platform (systemd, Docker, Kubernetes) collect and ship it; writing your own log files is mostly for programs that run outside such a platform.

## Try it yourself

Set the logger's level and each handler's level, then send records of different levels and watch where each one stops. Try the default setup with **log.debug**: the file handler wants DEBUG, but never gets it. Then lower the logger's level to DEBUG and try again.

{% include viz.html type="log-levels" %}

## Log with levels and fields

The smallest useful setup: one logger per module, a level threshold, and messages with their data attached. Timestamps are switched off in these examples only so their output is reproducible; keep them on in real programs.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import logging
import sys

# One logger per module. In a real module: logging.getLogger(__name__)
log = logging.getLogger("shop.orders")


def place_order(order_id: int, total: float) -> None:
    log.debug("validating order id=%s", order_id)  # below INFO: skipped
    # Pass values as arguments, not with an f-string: they're only formatted
    # if the record is actually kept.
    log.info("order placed id=%s total=%.2f", order_id, total)
    if total > 50:
        log.warning("large order id=%s total=%.2f", order_id, total)


def main() -> None:
    # Configure once, at program start. Library code never does this.
    logging.basicConfig(
        level=logging.INFO,
        stream=sys.stdout,
        format="%(levelname)s %(name)s: %(message)s",  # add %(asctime)s in real programs
    )
    place_order(17, 59.90)


if __name__ == "__main__":
    main()
# INFO shop.orders: order placed id=17 total=59.90
# WARNING shop.orders: large order id=17 total=59.90
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
// Cargo.toml: tracing = "0.1", tracing-subscriber = "0.3"
use tracing::{Level, debug, info, warn};

fn place_order(order_id: u64, total: f64) {
    debug!(order_id, "validating order"); // below INFO: skipped
    // Fields come first, the message last. They stay separate in the record.
    info!(order_id, total, "order placed");
    if total > 50.0 {
        warn!(order_id, total, "large order");
    }
}

fn main() {
    // Configure once, at program start. Library code only uses the macros.
    tracing_subscriber::fmt()
        .with_max_level(Level::INFO)
        .with_target(false)
        .without_time() // only so this example's output is reproducible
        .with_ansi(false)
        .init();
    place_order(17, 59.90);
}
//  INFO order placed order_id=17 total=59.9
//  WARN large order order_id=17 total=59.9
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"log/slog"
	"os"
)

func placeOrder(log *slog.Logger, orderID int, total float64) {
	log.Debug("validating order", "order_id", orderID) // below INFO: skipped
	// Key-value pairs after the message become fields.
	log.Info("order placed", "order_id", orderID, "total", total)
	if total > 50 {
		log.Warn("large order", "order_id", orderID, "total", total)
	}
}

func main() {
	opts := &slog.HandlerOptions{
		Level: slog.LevelInfo,
		// Drop the time, only so this example's output is reproducible.
		ReplaceAttr: func(groups []string, a slog.Attr) slog.Attr {
			if a.Key == slog.TimeKey && len(groups) == 0 {
				return slog.Attr{}
			}
			return a
		},
	}
	log := slog.New(slog.NewTextHandler(os.Stdout, opts))
	placeOrder(log, 17, 59.90)
}

// level=INFO msg="order placed" order_id=17 total=59.9
// level=WARN msg="large order" order_id=17 total=59.9
```

</div>
</div>

Rust and Go keep the fields separate from the message from the start. Python's standard `logging` mostly formats them into the message text; the next example shows how to keep them structured.

## Structured JSON with a request ID

Now every line is a JSON object, and every line logged while handling a request carries that request's ID without anyone passing it around. Errors are logged with the exception or error attached as a field.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import contextvars
import json
import logging
import sys

# Set once per request; every log line in that request (and its asyncio tasks) sees it.
request_id: contextvars.ContextVar[str] = contextvars.ContextVar("request_id", default="-")

# Attributes every LogRecord has. Anything else came from extra={...}.
STANDARD_ATTRS = set(vars(logging.makeLogRecord({}))) | {"message", "asctime"}


class JSONFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        entry = {
            "level": record.levelname.lower(),
            "logger": record.name,
            "msg": record.getMessage(),
            "request_id": request_id.get(),
        }
        entry.update({k: v for k, v in vars(record).items() if k not in STANDARD_ATTRS})
        if record.exc_info:
            # The full traceback is in formatException(); keep just its last line here.
            entry["error"] = self.formatException(record.exc_info).splitlines()[-1]
        return json.dumps(entry)


log = logging.getLogger("shop.orders")


def charge(order_id: int) -> None:
    raise ConnectionError(f"card service unreachable for order {order_id}")


def handle_request(rid: str, order_id: int) -> None:
    request_id.set(rid)
    log.info("order placed", extra={"order_id": order_id, "total": 59.9})
    try:
        charge(order_id)
    except ConnectionError:
        log.exception("charge failed", extra={"order_id": order_id})  # ERROR + exception


def main() -> None:
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JSONFormatter())
    logging.basicConfig(level=logging.INFO, handlers=[handler])
    handle_request("r-7f3a", 17)


if __name__ == "__main__":
    main()
# {"level": "info", "logger": "shop.orders", "msg": "order placed", "request_id": "r-7f3a", "order_id": 17, "total": 59.9}
# {"level": "error", "logger": "shop.orders", "msg": "charge failed", "request_id": "r-7f3a", "order_id": 17, "error": "ConnectionError: card service unreachable for order 17"}
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
// Cargo.toml: tracing-subscriber = { version = "0.3", features = ["json"] }
use tracing::{error, info, info_span};

fn charge(order_id: u64) -> Result<(), String> {
    Err(format!("card service unreachable for order {order_id}"))
}

fn handle_request(request_id: &str, order_id: u64) {
    // Everything logged while this span is entered carries its fields.
    let span = info_span!("request", request_id);
    let _entered = span.enter();
    info!(order_id, total = 59.9, "order placed");
    if let Err(e) = charge(order_id) {
        // %e records the error using its Display text.
        error!(order_id, error = %e, "charge failed");
    }
}

fn main() {
    tracing_subscriber::fmt()
        .json()
        .flatten_event(true) // put fields at the top level of the object
        .with_target(false)
        .with_span_list(false)
        .without_time() // only so this example's output is reproducible
        .init();
    handle_request("r-7f3a", 17);
}
// {"level":"INFO","message":"order placed","order_id":17,"total":59.9,"span":{"request_id":"r-7f3a","name":"request"}}
// {"level":"ERROR","message":"charge failed","order_id":17,"error":"card service unreachable for order 17","span":{"request_id":"r-7f3a","name":"request"}}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"log/slog"
	"os"
)

func charge(orderID int) error {
	return fmt.Errorf("card service unreachable for order %d", orderID)
}

func handleRequest(base *slog.Logger, requestID string, orderID int) {
	// A child logger that adds request_id to every line it writes.
	log := base.With("request_id", requestID)
	log.Info("order placed", "order_id", orderID, "total", 59.9)
	if err := charge(orderID); err != nil {
		log.Error("charge failed", "order_id", orderID, "error", err)
	}
}

func main() {
	opts := &slog.HandlerOptions{
		// Drop the time, only so this example's output is reproducible.
		ReplaceAttr: func(groups []string, a slog.Attr) slog.Attr {
			if a.Key == slog.TimeKey && len(groups) == 0 {
				return slog.Attr{}
			}
			return a
		},
	}
	log := slog.New(slog.NewJSONHandler(os.Stdout, opts))
	handleRequest(log, "r-7f3a", 17)
}

// {"level":"INFO","msg":"order placed","request_id":"r-7f3a","order_id":17,"total":59.9}
// {"level":"ERROR","msg":"charge failed","request_id":"r-7f3a","order_id":17,"error":"card service unreachable for order 17"}
```

</div>
</div>

Python's standard library has no JSON formatter, so the example writes a small one; `python-json-logger` and `structlog` are the usual packages for this. Rust's spans are more than labels: they have a start and an end, so tracing tools can show how long each request (and each step inside it) took.

## Send different levels to different places

A common setup: warnings and errors on the console, where someone might be watching, and everything, including DEBUG, in a file for later. The logger's level must be the lowest of the handlers', or the file never sees DEBUG.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import logging
import sys
import tempfile
from pathlib import Path


def main() -> None:
    path = Path(tempfile.mkdtemp()) / "app.log"

    console = logging.StreamHandler(sys.stdout)
    console.setLevel(logging.WARNING)
    console.setFormatter(logging.Formatter("%(levelname)s: %(message)s"))

    # In production, RotatingFileHandler stops the file growing forever.
    file = logging.FileHandler(path, encoding="utf-8")
    file.setLevel(logging.DEBUG)
    file.setFormatter(logging.Formatter("%(levelname)s %(name)s %(message)s"))

    root = logging.getLogger()
    root.setLevel(logging.DEBUG)  # the lowest level any handler wants
    root.addHandler(console)
    root.addHandler(file)

    log = logging.getLogger("shop")
    log.debug("cache miss key=user:42")
    log.info("order placed id=17")
    log.warning("payment retry attempt=2")

    logging.shutdown()  # flush and close every handler
    print("--- app.log ---")
    print(path.read_text(encoding="utf-8"), end="")


if __name__ == "__main__":
    main()
# WARNING: payment retry attempt=2
# --- app.log ---
# DEBUG shop cache miss key=user:42
# INFO shop order placed id=17
# WARNING shop payment retry attempt=2
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::fs::{self, File};
use std::sync::Arc;
use tracing::level_filters::LevelFilter;
use tracing::{debug, info, warn};
use tracing_subscriber::{fmt, prelude::*};

fn main() -> std::io::Result<()> {
    let path = std::env::temp_dir().join("logging-example-app.log");
    let file = File::create(&path)?;

    // Each layer is one destination with its own format and its own filter.
    tracing_subscriber::registry()
        .with(fmt::layer().with_target(false).without_time().with_ansi(false).with_filter(LevelFilter::WARN))
        .with(
            fmt::layer()
                .with_writer(Arc::new(file))
                .with_target(false)
                .without_time()
                .with_ansi(false)
                .with_filter(LevelFilter::DEBUG),
        )
        .init();

    debug!(key = "user:42", "cache miss");
    info!(id = 17, "order placed");
    warn!(attempt = 2, "payment retry");

    println!("--- app.log ---");
    print!("{}", fs::read_to_string(&path)?);
    Ok(())
}
//  WARN payment retry attempt=2
// --- app.log ---
// DEBUG cache miss key="user:42"
//  INFO order placed id=17
//  WARN payment retry attempt=2
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"context"
	"errors"
	"fmt"
	"log/slog"
	"os"
	"path/filepath"
)

// fanout passes each record to every handler that wants it.
// (Go 1.26 and later have this built in: slog.NewMultiHandler.)
type fanout []slog.Handler

func (f fanout) Enabled(ctx context.Context, level slog.Level) bool {
	for _, h := range f {
		if h.Enabled(ctx, level) {
			return true
		}
	}
	return false
}

func (f fanout) Handle(ctx context.Context, r slog.Record) error {
	var errs []error
	for _, h := range f {
		if h.Enabled(ctx, r.Level) {
			errs = append(errs, h.Handle(ctx, r.Clone()))
		}
	}
	return errors.Join(errs...)
}

func (f fanout) WithAttrs(attrs []slog.Attr) slog.Handler {
	out := make(fanout, len(f))
	for i, h := range f {
		out[i] = h.WithAttrs(attrs)
	}
	return out
}

func (f fanout) WithGroup(name string) slog.Handler {
	out := make(fanout, len(f))
	for i, h := range f {
		out[i] = h.WithGroup(name)
	}
	return out
}

// noTime drops the time, only so this example's output is reproducible.
func noTime(groups []string, a slog.Attr) slog.Attr {
	if a.Key == slog.TimeKey && len(groups) == 0 {
		return slog.Attr{}
	}
	return a
}

func main() {
	path := filepath.Join(os.TempDir(), "logging-example-app.log")
	file, err := os.Create(path)
	if err != nil {
		panic(err)
	}

	console := slog.NewTextHandler(os.Stdout, &slog.HandlerOptions{Level: slog.LevelWarn, ReplaceAttr: noTime})
	toFile := slog.NewTextHandler(file, &slog.HandlerOptions{Level: slog.LevelDebug, ReplaceAttr: noTime})
	log := slog.New(fanout{console, toFile})

	log.Debug("cache miss", "key", "user:42")
	log.Info("order placed", "id", 17)
	log.Warn("payment retry", "attempt", 2)

	file.Close()
	data, _ := os.ReadFile(path)
	fmt.Println("--- app.log ---")
	fmt.Print(string(data))
}

// level=WARN msg="payment retry" attempt=2
// --- app.log ---
// level=DEBUG msg="cache miss" key=user:42
// level=INFO msg="order placed" id=17
// level=WARN msg="payment retry" attempt=2
```

</div>
</div>

## How the three compare

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Standard tool | `logging` | None; `tracing` (or `log`) crates | `log/slog` |
| Get a logger | `logging.getLogger(__name__)` | Just use the macros: `info!(...)` | Pass a `*slog.Logger`, or use `slog.Default()` |
| Fields | `extra={...}`, or `structlog` | `info!(key = value, "msg")` | `log.Info("msg", "key", value)` |
| JSON output | Write a formatter, or `python-json-logger` | `fmt().json()` | `slog.NewJSONHandler` |
| Context for a request | `contextvars` plus a filter or formatter | Spans: `info_span!(...)` | `logger.With(...)` |
| Several destinations | Several handlers on one logger | Several layers on a registry | A fan-out handler (`slog.NewMultiHandler` in Go 1.26+) |
| Filter by module | Logger hierarchy: `getLogger("shop.db").setLevel(...)` | `EnvFilter`: `RUST_LOG=shop::db=debug` | Your own handler, or separate loggers |
| Log an error with its cause | `log.exception(...)` inside `except` | `error!(error = %e, ...)` | `log.Error("...", "error", err)` |

## Mistakes that bite

- **Formatting before checking the level.** `log.debug(f"state: {expensive()}")` calls `expensive()` and builds the string even when DEBUG is off. Use `log.debug("state: %s", value)` in Python; Rust's macros and Go's `slog` only format kept records, but arguments are still evaluated, so guard truly expensive work with `if log.isEnabledFor(DEBUG)` or `slog.Enabled`.
- **Configuring logging in a library.** A library that calls `basicConfig` or installs a global subscriber overrides the application's choices. Libraries get a logger and log; applications configure.
- **The logger level hides the handler level.** A DEBUG handler behind an INFO logger gets no DEBUG records. Set the logger to the lowest level any handler needs.
- **Logging an error and re-raising it.** Each layer that logs and re-throws adds another copy of the same failure. Log where you handle the error, not everywhere it passes through.
- **Logging secrets and personal data.** Passwords, tokens, full card numbers, and whole request bodies end up in log storage that many people can read, often for years. Log IDs, not contents, and redact known-sensitive fields in the formatter.
- **Putting values only in the message.** `"order 17 failed"` can only be found with a text search. `msg="order failed" order_id=17` can be filtered, counted and charted.
- **Huge volumes at INFO.** A line per loop iteration or per cache hit costs CPU, disk and money, and hides the important lines. Keep INFO for events a person would care about; sample or aggregate the rest.
- **Losing buffered log lines on exit.** File handlers and non-blocking writers buffer. Call `logging.shutdown()`, close the file, or keep the guard from `tracing-appender` alive until the end of `main`.
- **Writing logs with `print`.** No levels, no fields, no way to turn it down, and it goes to stdout mixed with program output. Even a script benefits from `logging.basicConfig` and a level.

## Choosing a setup

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Plain text logs are fine when

- It's a CLI tool or a script read by a person in a terminal.
- You're developing locally and want readable lines with colours.
- The volume is small and nobody searches it with tools.

</div>
<div class="verdict-no" markdown="1">
### Use structured JSON logs when

- The program runs as a service and its logs go to a log platform (Elasticsearch, Loki, CloudWatch, Datadog).
- You need to filter by request, user or order, or count errors by type.
- Several services handle one request: pass the request ID (or a trace ID) along and log it everywhere.
- You need timings across services too: that's tracing (OpenTelemetry), which Rust's `tracing` spans and Go's `context` connect to.

</div>
</div>

## Check yourself

<details class="check">
<summary>The logger is set to WARNING and the file handler to DEBUG. Which levels end up in the file?</summary>
<p>Only WARNING and ERROR. The logger checks first and drops DEBUG and INFO before any handler sees them. Set the logger to DEBUG for the file handler's level to matter.</p>
</details>

<details class="check">
<summary>Why is log.info("user %s logged in", name) better than log.info(f"user {name} logged in") in Python?</summary>
<p>With the %-style arguments, the string is only formatted if the record is kept. The f-string is built every time, even when INFO is switched off. Log aggregators can also group lines by the unformatted template.</p>
</details>

<details class="check">
<summary>What does a request ID on every log line let you do?</summary>
<p>Pull out every line belonging to one request from a log where hundreds of requests are interleaved, even across several services if the ID is passed along with the request.</p>
</details>

<details class="check">
<summary>A library you're writing wants to log. What should it do, and what shouldn't it?</summary>
<p>It should get a named logger (or use the tracing macros, or accept a *slog.Logger) and log through it. It shouldn't set levels, add handlers or install a global subscriber: that's the application's decision.</p>
</details>
