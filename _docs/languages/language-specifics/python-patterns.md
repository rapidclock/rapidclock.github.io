---
title: "Python Patterns: Structuring Real Programs"
description: Patterns experienced Python developers use to keep programs testable and fast. Functional core and imperative shell, injecting dependencies, streaming pipelines, registries, settings objects, request context with contextvars, and bounded concurrency for IO and CPU work.
permalink: /languages/language-specifics/python-patterns/
level: Intermediate
time: 35 min
prereqs:
  - /languages/language-features/python/
next:
  - /languages/frameworks/python/testing-mocking/
  - /languages/general/async-io/
---

## Why it matters

The [Python features page](/languages/language-features/python/) covers the mechanisms: generators, decorators, context managers, protocols. This page is about putting them together. Small scripts can be one long function, but programs that grow (a service, a data pipeline, a CLI with ten commands) start to hurt in predictable ways: logic you can't test without a database, a 2 GB file that doesn't fit in memory, an `if/elif` chain that grows with every feature, configuration read from `os.environ` in forty places, and a batch job that's slow because it does one thing at a time.

Each pattern below is a well-worn answer to one of those problems. For each one you'll see the problem, the pattern in a runnable program, and when it isn't worth it.

## The mental model

Most of these patterns are versions of one idea: **separate the decisions from the effects**. Decisions (what to charge, which rows are valid, which handler runs) are plain functions of their inputs. Effects (reading files, calling APIs, writing to the database, reading the clock) happen at the edges, through objects you pass in. Code built that way is easy to test, because the decisions need no setup, and easy to change, because the effects are in a few known places.

The other recurring idea is **laziness and limits**: process data as a stream instead of loading it all, and run work concurrently but with a cap, so the program behaves the same with 10 items or 10 million.

## Functional core, imperative shell

**The problem.** Business logic tangled with input and output can only be tested by setting up the input and output: files, databases, mocks of everything.

**The pattern.** Put the logic in pure functions that take data and return data (the core). A thin outer layer (the shell) reads inputs, calls the core and writes the results. The core needs no mocks to test; the shell is so simple it barely needs testing.

```python
from dataclasses import dataclass
from datetime import date


# ---- core: pure functions, no I/O ----
@dataclass(frozen=True)
class Invoice:
    customer: str
    amount_cents: int
    due: date
    paid: bool


@dataclass(frozen=True)
class Reminder:
    customer: str
    days_late: int
    fee_cents: int


def reminders_for(invoices: list[Invoice], today: date) -> list[Reminder]:
    """Decide who gets a reminder and what fee applies. Easy to test."""
    out = []
    for inv in invoices:
        days_late = (today - inv.due).days
        if inv.paid or days_late <= 0:
            continue
        fee = 0 if days_late < 14 else min(inv.amount_cents // 20, 5000)
        out.append(Reminder(inv.customer, days_late, fee))
    return sorted(out, key=lambda r: -r.days_late)


# ---- shell: gather inputs, call the core, perform effects ----
def run(load_invoices, send_email, today: date) -> int:
    reminders = reminders_for(load_invoices(), today)
    for r in reminders:
        send_email(r.customer, f"{r.days_late} days late, fee {r.fee_cents / 100:.2f}")
    return len(reminders)


if __name__ == "__main__":
    today = date(2026, 3, 31)
    invoices = [
        Invoice("ada", 12000, date(2026, 3, 1), paid=False),
        Invoice("grace", 5000, date(2026, 3, 25), paid=False),
        Invoice("linus", 9000, date(2026, 2, 1), paid=True),
        Invoice("ken", 300000, date(2026, 1, 1), paid=False),
    ]
    # Testing the core: just data in, data out.
    assert reminders_for(invoices, today)[0] == Reminder("ken", 89, 5000)

    sent = run(lambda: invoices, lambda to, msg: print(f"  to {to}: {msg}"), today)
    print(sent, "reminders sent")
    #   to ken: 89 days late, fee 50.00
    #   to ada: 30 days late, fee 6.00
    #   to grace: 6 days late, fee 0.00
    # 3 reminders sent
```

Notice that even `today` is a parameter. Code that calls `date.today()` inside the logic gives different answers on different days, and tests for it break at midnight.

**Skip it when** the program is a short script that you run once. The split pays off once there's logic worth testing.

## Inject dependencies, don't import them

**The problem.** A class that creates its own database connection, HTTP client or clock inside its methods can't be tested without patching module internals, and can't be reused with a different backend.

**The pattern.** Pass collaborators in through the constructor, typed as a `Protocol` that names only the methods you use. Production code passes real implementations; tests pass simple fakes. No mocking library and no patching required.

```python
from dataclasses import dataclass, field
from typing import Protocol


class UserStore(Protocol):
    def get(self, user_id: int) -> dict | None: ...
    def save(self, user: dict) -> None: ...


class Mailer(Protocol):
    def send(self, to: str, subject: str) -> None: ...


class SignupService:
    def __init__(self, store: UserStore, mailer: Mailer) -> None:
        self.store = store
        self.mailer = mailer

    def register(self, user_id: int, email: str) -> str:
        if self.store.get(user_id) is not None:
            return "already registered"
        self.store.save({"id": user_id, "email": email.lower()})
        self.mailer.send(email, "Welcome!")
        return "registered"


# Fakes: tiny, real implementations kept in memory.
@dataclass
class MemoryStore:
    rows: dict[int, dict] = field(default_factory=dict)

    def get(self, user_id: int) -> dict | None:
        return self.rows.get(user_id)

    def save(self, user: dict) -> None:
        self.rows[user["id"]] = user


@dataclass
class OutboxMailer:
    sent: list[tuple[str, str]] = field(default_factory=list)

    def send(self, to: str, subject: str) -> None:
        self.sent.append((to, subject))


if __name__ == "__main__":
    store, mailer = MemoryStore(), OutboxMailer()
    service = SignupService(store, mailer)
    print(service.register(1, "Ada@Example.com"))   # registered
    print(service.register(1, "ada@example.com"))   # already registered
    print(store.rows[1]["email"], mailer.sent)      # ada@example.com [('Ada@Example.com', 'Welcome!')]
```

Fakes like `MemoryStore` are often better than mocks: they behave like the real thing (saving and then getting returns the user), so a test can check outcomes rather than which methods were called.

**Skip it when** a function only uses pure standard-library helpers. Injecting `json` or `math` adds ceremony for nothing.

## Streaming pipelines with generators

**The problem.** `lines = f.readlines()` and a list for each processing step means a 5 GB log needs several times 5 GB of memory, and nothing comes out until everything has been read.

**The pattern.** Write each step as a generator that takes an iterable and yields results. Chain them. Data flows through one item at a time, memory stays flat whatever the input size, and each step is a small function you can test on a list.

```python
import io
import json
from collections import Counter
from itertools import islice


def parse(lines):
    for n, line in enumerate(lines, 1):
        try:
            yield json.loads(line)
        except json.JSONDecodeError:
            print(f"  skipping bad line {n}")


def only(records, level):
    return (r for r in records if r.get("level") == level)


def field_of(records, name):
    for r in records:
        yield r.get(name, "?")


def batched(items, size):
    it = iter(items)
    while chunk := list(islice(it, size)):
        yield chunk


LOG = io.StringIO("""\
{"level": "error", "service": "api", "msg": "timeout"}
{"level": "info", "service": "api", "msg": "ok"}
not json at all
{"level": "error", "service": "db", "msg": "deadlock"}
{"level": "error", "service": "api", "msg": "timeout"}
""")  # in real code: open("app.log")

if __name__ == "__main__":
    services = field_of(only(parse(LOG), "error"), "service")
    print(Counter(services).most_common())
    #   skipping bad line 3
    # [('api', 2), ('db', 1)]

    for batch in batched(range(7), 3):   # e.g. insert rows 1,000 at a time
        print(batch)
    # [0, 1, 2]
    # [3, 4, 5]
    # [6]
```

The same shape works for database rows, API pages and CSV files. Python 3.12 added `itertools.batched`, which does what the `batched` helper here does.

**Skip it when** you need to look at the data more than once (sorting, several passes): then a list, or [pandas](/languages/frameworks/python/pandas/), is clearer.

## A registry instead of a growing if/elif

**The problem.** A dispatcher like `if cmd == "add": ... elif cmd == "list": ...` grows with every new command, and adding one means editing a central function.

**The pattern.** Keep a dictionary from name to handler, and fill it with a decorator. New handlers register themselves where they're defined. This is how web frameworks map routes, how CLIs map subcommands, and how plugin systems work.

```python
from collections.abc import Callable

Handler = Callable[[list[str]], str]
COMMANDS: dict[str, Handler] = {}


def command(name: str):
    def register(func: Handler) -> Handler:
        if name in COMMANDS:
            raise ValueError(f"duplicate command {name!r}")
        COMMANDS[name] = func
        return func
    return register


TODO: list[str] = []


@command("add")
def add(args: list[str]) -> str:
    TODO.append(" ".join(args))
    return f"added #{len(TODO)}"


@command("list")
def list_items(args: list[str]) -> str:
    return "; ".join(f"{i}. {t}" for i, t in enumerate(TODO, 1)) or "nothing to do"


@command("help")
def show_help(args: list[str]) -> str:
    return "commands: " + ", ".join(sorted(COMMANDS))


def dispatch(line: str) -> str:
    name, *args = line.split()
    handler = COMMANDS.get(name)
    return handler(args) if handler else f"unknown command {name!r}, try help"


if __name__ == "__main__":
    for line in ["list", "add buy milk", "add call Ada", "list", "remove 1", "help"]:
        print(">", line, "->", dispatch(line))
    # > list -> nothing to do
    # > add buy milk -> added #1
    # > add call Ada -> added #2
    # > list -> 1. buy milk; 2. call Ada
    # > remove 1 -> unknown command 'remove', try help
    # > help -> commands: add, help, list
```

**Skip it when** there are three fixed cases that will never grow. A `match` statement is more direct.

## One settings object, read once

**The problem.** `os.environ["DB_URL"]` scattered through the code fails late (a `KeyError` in the middle of a request), turns every value into a string, and makes it impossible to see what configuration the program needs.

**The pattern.** Read configuration once at start-up into a frozen dataclass, converting and validating as you go. Fail immediately with a message that lists every problem. Pass the object (or the values it holds) to the code that needs it. For bigger apps, `pydantic-settings` does the same with less code.

```python
import os
from dataclasses import dataclass


class ConfigError(Exception):
    pass


@dataclass(frozen=True)
class Settings:
    db_url: str
    workers: int
    debug: bool
    allowed_hosts: tuple[str, ...]

    @classmethod
    def from_env(cls, env=os.environ) -> "Settings":
        problems = []

        def need(key):
            value = env.get(key)
            if not value:
                problems.append(f"{key} is required")
            return value or ""

        def as_int(key, default):
            raw = env.get(key, str(default))
            if not raw.isdigit():
                problems.append(f"{key} must be a whole number, got {raw!r}")
                return default
            return int(raw)

        settings = cls(
            db_url=need("DB_URL"),
            workers=as_int("WORKERS", 4),
            debug=env.get("DEBUG", "false").lower() in ("1", "true", "yes"),
            allowed_hosts=tuple(h.strip() for h in env.get("ALLOWED_HOSTS", "localhost").split(",")),
        )
        if problems:
            raise ConfigError("; ".join(problems))
        return settings


if __name__ == "__main__":
    good = {"DB_URL": "postgresql://db/app", "WORKERS": "8", "ALLOWED_HOSTS": "a.com, b.com"}
    print(Settings.from_env(good))
    # Settings(db_url='postgresql://db/app', workers=8, debug=False, allowed_hosts=('a.com', 'b.com'))
    try:
        Settings.from_env({"WORKERS": "lots"})
    except ConfigError as err:
        print("config error:", err)
    # config error: DB_URL is required; WORKERS must be a whole number, got 'lots'
```

Taking `env` as a parameter (defaulting to `os.environ`) makes the loader trivial to test, the same idea as the functional core.

## Request context with contextvars

**The problem.** You want every log line produced while handling a request to include that request's ID, but passing `request_id` through every function signature is noisy, and a global variable is wrong as soon as two requests run concurrently.

**The pattern.** A `contextvars.ContextVar` holds a value per task (each asyncio task gets its own copy of the context) and per thread. Set it at the edge where the request enters, read it wherever you need it, for example in a logging filter.

```python
import asyncio
import contextvars
import logging
import sys

request_id: contextvars.ContextVar[str] = contextvars.ContextVar("request_id", default="-")


class RequestIdFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        record.request_id = request_id.get()
        return True


handler = logging.StreamHandler(sys.stdout)
handler.addFilter(RequestIdFilter())
handler.setFormatter(logging.Formatter("[%(request_id)s] %(message)s"))
log = logging.getLogger("app")
log.addHandler(handler)
log.setLevel(logging.INFO)


async def load_user(name: str) -> None:
    log.info("loading %s", name)   # no request_id parameter needed
    await asyncio.sleep(0.01)
    log.info("loaded %s", name)


async def handle(rid: str, name: str, delay: float) -> None:
    request_id.set(rid)            # only affects this task's context
    await asyncio.sleep(delay)
    await load_user(name)


async def main() -> None:
    await asyncio.gather(handle("req-1", "ada", 0.0), handle("req-2", "grace", 0.005))
    log.info("all done")


if __name__ == "__main__":
    asyncio.run(main())
    # [req-1] loading ada
    # [req-2] loading grace
    # [req-1] loaded ada
    # [req-2] loaded grace
    # [-] all done
```

The two requests interleave, and each log line still carries the right ID. The final line, outside any request, gets the default.

## Bounded concurrency: asyncio for waiting, processes for computing

**The problem.** A job that makes 500 API calls one after another spends almost all its time waiting. A job that resizes 500 images in one process uses one CPU core. In both cases, "do it all at once" without a limit overloads the other side, or your machine.

**The pattern.** For IO-bound work, run tasks concurrently with `asyncio.TaskGroup` (Python 3.11+) and cap them with a `Semaphore`. For CPU-bound work, use `ProcessPoolExecutor`, which runs code in separate processes, sidestepping the GIL (the lock that lets only one thread run Python bytecode at a time in the standard interpreter).

```python
import asyncio
import time
from concurrent.futures import ProcessPoolExecutor


async def fetch(i: int, limit: asyncio.Semaphore, active: list[int]) -> int:
    async with limit:                       # at most N inside at once
        active[0] += 1
        active[1] = max(active[1], active[0])
        await asyncio.sleep(0.05)           # stands in for a network call
        active[0] -= 1
        return i * 10


async def fetch_all(n: int, max_concurrent: int) -> tuple[list[int], int]:
    limit = asyncio.Semaphore(max_concurrent)
    active = [0, 0]                         # [now, peak]
    async with asyncio.TaskGroup() as tg:   # if one task fails, the rest are cancelled
        tasks = [tg.create_task(fetch(i, limit, active)) for i in range(n)]
    return [t.result() for t in tasks], active[1]


def count_primes(limit: int) -> int:        # CPU-bound: pure computation
    sieve = bytearray([1]) * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytes(len(range(i * i, limit + 1, i)))
    return sum(sieve)


if __name__ == "__main__":
    start = time.perf_counter()
    results, peak = asyncio.run(fetch_all(20, max_concurrent=5))
    took = time.perf_counter() - start
    print(results[:4], "peak concurrency", peak, "fast:", took < 0.5)
    # [0, 10, 20, 30] peak concurrency 5 fast: True

    with ProcessPoolExecutor(max_workers=2) as pool:   # the __main__ guard is required here
        counts = list(pool.map(count_primes, [100_000, 200_000, 300_000]))
    print(counts)   # [9592, 17984, 25997]
```

Twenty 50 ms calls, five at a time, finish in about 0.2 s instead of 1 s, and the other side never sees more than five at once. The `if __name__ == "__main__":` guard matters for the process pool: on macOS and Windows, worker processes import your module, and without the guard they'd start pools of their own.

## Mistakes that bite

- **Patterns before problems.** A three-function script doesn't need dependency injection, a registry and a settings class. Add a pattern when you feel the pain it solves.
- **Hidden effects in the "pure" core.** A core function that calls `datetime.now()`, `random`, or logs to a file isn't pure any more. Pass the time and the random generator in.
- **Mocking what you could fake.** Patching ten internals to test a service means the design is fighting you. Inject the collaborator and pass a small in-memory fake.
- **Materialising a stream by accident.** One `list(...)` or `sorted(...)` in the middle of a generator pipeline loads everything into memory again.
- **Import-time side effects in registries.** A handler only registers when its module is imported. If nothing imports it, the command silently doesn't exist. Import handler modules explicitly in one place.
- **Unbounded `gather`.** `asyncio.gather(*[fetch(u) for u in urls])` over 50,000 URLs opens 50,000 connections. Always add a limit.
- **Threads for CPU-bound Python.** Because of the GIL, threads don't speed up pure-Python computation in the standard interpreter. Use processes, or a library (NumPy, Polars) that does the work in native code.

## Check yourself

<details class="check">
<summary>reminders_for takes today as a parameter instead of calling date.today(). What does that buy you?</summary>
<p>The function is deterministic: the same inputs always give the same output. Tests can pick any date, including edge cases like exactly 14 days late, and they don't change behaviour depending on when they run.</p>
</details>

<details class="check">
<summary>A pipeline step is changed from a generator to return [transform(r) for r in records]. What changes for a 5 GB input?</summary>
<p>That step now builds a list of every record before anything moves on, so memory grows with the input and the first output appears only after the whole file is read.</p>
</details>

<details class="check">
<summary>Why does setting request_id in one task not change the value seen by another task running at the same time?</summary>
<p>Each asyncio task runs in its own copy of the context. ContextVar.set changes only the current context, so concurrent tasks each see their own value.</p>
</details>

<details class="check">
<summary>You need to compute hashes of 10,000 large files. Threads, asyncio or processes?</summary>
<p>Mostly processes, since hashing is CPU-bound. In practice hashlib releases the GIL for large inputs, so threads can also help, but processes are the safe default for CPU-heavy pure Python. asyncio helps only with waiting, not computing.</p>
</details>
