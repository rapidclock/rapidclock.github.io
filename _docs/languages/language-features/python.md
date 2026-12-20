---
title: "Python: The Features That Make It Python"
description: The language mechanisms behind idiomatic Python. Names and objects, the data model and dunder methods, iterators and generators, comprehensions, decorators, context managers, pattern matching, type hints and dataclasses, and exceptions.
permalink: /languages/language-features/python/
level: Intermediate
time: 35 min
prereqs:
  - /languages/basic-syntax-cheatsheet/
next:
  - /languages/language-specifics/python-patterns/
  - /languages/functional-programming/
---

## Why it matters

You can write Python that looks like Java or C, and it will run. But Python code written by experienced people looks different: objects that work with `len()`, `for` and `with`; generators instead of lists built up in loops; decorators that add caching or retries in one line; dataclasses instead of hand-written constructors. Those aren't style quirks. They come from a small number of language mechanisms, and once you see them, the standard library and every popular framework (pytest, FastAPI, SQLAlchemy, Django) stop looking like magic. FastAPI's `@app.get`, pytest's fixtures and SQLAlchemy's `with Session(...)` are just decorators, functions and context managers.

This page explains those mechanisms one at a time, each with a program you can run.

## The mental model

### Step 1: Everything is an object, and names refer to objects

Numbers, strings, lists, functions, classes and modules are all objects. A variable is a name bound to an object; assignment binds a name, and passing an argument binds a parameter name to the same object. Nothing is copied unless you ask. The visual below shows what that means when you pass a list to a function.

### Step 2: Syntax calls methods with double underscores

`len(x)` calls `x.__len__()`. `a + b` calls `a.__add__(b)`. `for item in x` calls `x.__iter__()`. `with x:` calls `x.__enter__()` and `x.__exit__()`. These "dunder" (double underscore) methods are the **data model**. Implement the right ones and your own classes work with built-in syntax and functions, exactly like `list` and `dict` do.

### Step 3: Functions are values

A function can be stored, passed and returned like any other object. A decorator is just a function that takes a function and returns a replacement. A closure is a function that remembers variables from where it was created.

### Step 4: Checks happen at run time

Python checks types when an operation runs, not before. Type hints are notes for people and for tools such as mypy and your editor; the interpreter doesn't enforce them. This makes Python flexible (duck typing: "if it has a `read()` method, it's file-like enough") and makes tests and type checkers important.

## Try it yourself

Step through what happens to a list when you pass it to a function, then switch the example to see two names sharing one list.

{% include viz.html type="memory-model" scenario="python-call" %}

## The data model: make your objects feel built in

Here's a playlist class that supports `len()`, indexing, `in`, iteration, `==`, a readable `repr` and `+`, by implementing the matching dunder methods. Code that uses it never needs to know it isn't a list.

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Song:
    title: str
    seconds: int


class Playlist:
    def __init__(self, name: str, songs: list[Song] | None = None) -> None:
        self.name = name
        self._songs = list(songs or [])

    def __len__(self) -> int:                 # len(p)
        return len(self._songs)

    def __getitem__(self, index):             # p[0], p[1:3], and iteration
        return self._songs[index]

    def __contains__(self, title: str) -> bool:   # "Blue" in p
        return any(s.title == title for s in self._songs)

    def __add__(self, other: "Playlist") -> "Playlist":   # p + q
        return Playlist(f"{self.name}+{other.name}", self._songs + other._songs)

    def __eq__(self, other: object) -> bool:  # p == q
        return isinstance(other, Playlist) and self._songs == other._songs

    def __repr__(self) -> str:                # how it prints in the REPL and logs
        return f"Playlist({self.name!r}, {len(self)} songs)"


if __name__ == "__main__":
    a = Playlist("road", [Song("Blue", 200), Song("Red", 150)])
    b = Playlist("gym", [Song("Fast", 120)])
    both = a + b
    print(both, len(both))                 # Playlist('road+gym', 3 songs) 3
    print(both[0].title, "Red" in both)    # Blue True
    print([s.title for s in both])         # ['Blue', 'Red', 'Fast']
    print(sum(s.seconds for s in both))    # 470
    print(a == Playlist("copy", list(a)))  # True
```

Notice that `for s in both` works although there's no `__iter__`: when a class has `__getitem__` that accepts 0, 1, 2... Python falls back to indexing until `IndexError`. Implementing `__iter__` is the more usual choice, and it's what the next section is about.

## Iterators and generators

A `for` loop asks an object for an **iterator** (`iter(x)`) and then calls `next()` on it until it raises `StopIteration`. A **generator** is the easy way to write one: a function containing `yield`. Each `yield` hands one value to the loop and pauses the function until the next value is wanted. Nothing is computed until someone asks, so a generator can describe a huge, or even endless, sequence while using almost no memory.

```python
import itertools


def read_records(lines):
    """Parse 'name,score' lines lazily, skipping blanks and comments."""
    for line in lines:
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        name, score = line.split(",")
        yield name, int(score)


def running_total(values):
    total = 0
    for v in values:
        total += v
        yield total


def fibonacci():
    a, b = 0, 1
    while True:            # endless, which is fine: it's lazy
        yield a
        a, b = b, a + b


if __name__ == "__main__":
    raw = ["# scores", "ada,90", "", "grace,85", "linus,70"]
    records = read_records(raw)          # nothing has run yet
    print(type(records).__name__)        # generator
    print(next(records))                 # ('ada', 90)
    print(list(records))                 # [('grace', 85), ('linus', 70)]
    print(list(records))                 # []  (a generator can be used once)

    scores = (score for _, score in read_records(raw))   # generator expression
    print(list(running_total(scores)))   # [90, 175, 245]
    print(list(itertools.islice(fibonacci(), 10)))  # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    print(sum(x * x for x in range(1_000_000)))      # 333332833333500000
```

The last line sums a million squares without ever building a list of a million numbers: the generator expression produces one value at a time. For a file of a few gigabytes, `for line in open(path)` works the same way, one line at a time.

## Comprehensions

A comprehension builds a list, dict or set from an iterable in one expression: `[expression for item in iterable if condition]`. It's shorter than a loop with `append`, it's usually faster, and it says what you're building up front. Use round brackets instead of square ones and you get a lazy generator expression instead of a list.

```python
if __name__ == "__main__":
    words = ["apple", "Banana", "cherry", "apple", "date"]

    lengths = [len(w) for w in words]
    print(lengths)                                   # [5, 6, 6, 5, 4]
    print([w.lower() for w in words if len(w) > 4])  # ['apple', 'banana', 'cherry', 'apple']
    print({w.lower() for w in words} == {"apple", "banana", "cherry", "date"})  # True
    print({w: len(w) for w in sorted(set(words))})  # {'Banana': 6, 'apple': 5, 'cherry': 6, 'date': 4}

    grid = [[r * 3 + c for c in range(3)] for r in range(3)]
    print(grid)                                      # [[0, 1, 2], [3, 4, 5], [6, 7, 8]]
    print([x for row in grid for x in row if x % 2]) # [1, 3, 5, 7]  (nested: outer loop first)

    by_initial = {}
    for w in words:                                  # when it gets complicated, use a loop
        by_initial.setdefault(w[0].lower(), []).append(w)
    print(by_initial)  # {'a': ['apple', 'apple'], 'b': ['Banana'], 'c': ['cherry'], 'd': ['date']}
```

A good rule: if a comprehension needs more than one `for` and one `if`, or you have to read it twice, write the loop.

## Decorators

`@decorator` above a function means `func = decorator(func)`. The decorator receives your function and returns a new function (usually a wrapper that does something before and after calling the original). That's how one line adds timing, logging, retries, caching, permission checks or route registration. `functools.wraps` copies the original's name and docstring onto the wrapper so debugging and documentation still make sense.

```python
import functools
import time


def retry(times: int, exceptions=(Exception,)):
    """A decorator factory: retry(3) returns the actual decorator."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as err:
                    print(f"  {func.__name__} attempt {attempt} failed: {err}")
                    if attempt == times:
                        raise
        return wrapper
    return decorator


def timed(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            wrapper.last_ms = (time.perf_counter() - start) * 1000
    return wrapper


calls = {"n": 0}


@retry(times=3, exceptions=(ConnectionError,))
def fetch_price(symbol: str) -> float:
    """Pretend network call that fails twice."""
    calls["n"] += 1
    if calls["n"] < 3:
        raise ConnectionError("server busy")
    return 101.5


@functools.lru_cache(maxsize=None)
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


@timed
def slow_sum(n: int) -> int:
    return sum(range(n))


if __name__ == "__main__":
    print(fetch_price("ACME"))
    # fetch_price attempt 1 failed: server busy
    # fetch_price attempt 2 failed: server busy
    # 101.5
    print(fetch_price.__name__, "-", fetch_price.__doc__)  # fetch_price - Pretend network call that fails twice.
    print(fib(90), fib.cache_info().hits)                  # 2880067194370816120 88
    slow_sum(100_000)
    print(slow_sum.last_ms < 1000)                         # True
```

`fib(90)` with plain recursion would make about 9 quintillion calls, thousands of years of computing. `lru_cache` remembers each result, so it computes each of the 91 values once and answers the other 88 calls from the cache.

## Context managers

`with resource as r:` guarantees that cleanup runs when the block ends, whether it finishes normally, returns early or raises. Files close, locks release, transactions commit or roll back. You can write one as a class with `__enter__`/`__exit__`, or, more simply, as a generator with `@contextmanager`: the code before `yield` is setup, the code after is cleanup.

```python
import os
import tempfile
import time
from contextlib import contextmanager, suppress
from pathlib import Path


@contextmanager
def timer(label: str):
    start = time.perf_counter()
    try:
        yield                                  # the body of the with block runs here
    finally:
        ms = (time.perf_counter() - start) * 1000
        print(f"{label}: done ({'fast' if ms < 1000 else 'slow'})")


@contextmanager
def atomic_write(path: Path):
    """Write to a temp file, then rename over the target only on success."""
    tmp = path.with_suffix(".tmp")
    with open(tmp, "w") as f:
        try:
            yield f
        except BaseException:
            f.close()
            tmp.unlink()                       # failure: leave the old file alone
            raise
    os.replace(tmp, path)                      # success: swap in one step


if __name__ == "__main__":
    with timer("sum"):
        total = sum(range(100_000))
    # sum: done (fast)

    folder = Path(tempfile.mkdtemp())
    target = folder / "config.txt"
    target.write_text("version=1\n")

    with atomic_write(target) as f:
        f.write("version=2\n")
    print(target.read_text().strip())          # version=2

    with suppress(ValueError):                 # a context manager that swallows one error type
        with atomic_write(target) as f:
            f.write("version=3 (half written)")
            raise ValueError("crashed midway")
    print(target.read_text().strip())          # version=2
    print(sorted(p.name for p in folder.iterdir()))  # ['config.txt']
```

The second write crashed halfway, and the file still says `version=2` with no stray temp file. That guarantee lives in one reusable function instead of a `try/finally` repeated at every call site.

## Pattern matching

`match` (Python 3.10+) compares a value against **shapes**, not just values: a list of a certain length, a dict with certain keys, an instance of a class with certain attributes. Matching also pulls the parts out into variables. It's at its best for messages, commands and parsed data with a handful of forms.

```python
from dataclasses import dataclass


@dataclass
class Click:
    x: int
    y: int


@dataclass
class Key:
    name: str
    shift: bool = False


def handle(event) -> str:
    match event:
        case Click(x=0, y=0):
            return "click in the corner"
        case Click(x=x, y=y) if x > 100:
            return f"click on the right at {x},{y}"
        case Click():
            return "click somewhere else"
        case Key(name="q") | Key(name="escape"):
            return "quit"
        case Key(name=name, shift=True):
            return f"shift+{name}"
        case {"type": "scroll", "delta": int(delta)}:
            return f"scroll by {delta}"
        case [first, *rest]:
            return f"batch of {1 + len(rest)} starting with {handle(first)}"
        case _:
            return "unknown event"


if __name__ == "__main__":
    for event in [Click(0, 0), Click(150, 20), Click(5, 5), Key("escape"),
                  Key("a", shift=True), {"type": "scroll", "delta": -3},
                  [Key("q"), Click(0, 0)], "???"]:
        print(handle(event))
    # click in the corner
    # click on the right at 150,20
    # click somewhere else
    # quit
    # shift+a
    # scroll by -3
    # batch of 2 starting with quit
    # unknown event
```

Cases are tried in order and the first match wins, so put specific cases before general ones. A bare name in a pattern (`case x:`) **captures** anything; it doesn't compare against a variable called `x`. Compare against constants with dotted names (`case Color.RED:`) or a guard (`if x == expected`).

## Type hints and dataclasses

Type hints describe what a function expects and returns. Python ignores them at run time, but your editor uses them for completion and mypy or pyright use them to catch mistakes before the code runs. `Protocol` describes "anything with these methods" (duck typing that a checker understands). `@dataclass` turns annotated class attributes into a constructor, `repr`, equality and, optionally, immutability and ordering.

```python
from dataclasses import dataclass, field, replace
from typing import Protocol


class Notifier(Protocol):
    def send(self, to: str, text: str) -> bool: ...


class EmailNotifier:                       # no inheritance needed: it just matches
    def send(self, to: str, text: str) -> bool:
        print(f"  email to {to}: {text}")
        return True


@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int = 0
    patch: int = 0

    def __str__(self) -> str:
        return f"{self.major}.{self.minor}.{self.patch}"


@dataclass
class Release:
    version: Version
    notes: list[str] = field(default_factory=list)   # each Release gets its own list


def announce(release: Release, notifier: Notifier, to: str) -> bool:
    return notifier.send(to, f"released {release.version}")


if __name__ == "__main__":
    versions = [Version(1, 10), Version(1, 2, 5), Version(2)]
    print([str(v) for v in sorted(versions)])     # ['1.2.5', '1.10.0', '2.0.0']
    v = Version(1, 2)
    print(replace(v, patch=1), v)                 # 1.2.1 1.2.0  (frozen: make a modified copy)
    try:
        v.major = 9
    except AttributeError as err:
        print(type(err).__name__)                 # FrozenInstanceError

    r = Release(Version(2))
    r.notes.append("faster startup")
    print(r)  # Release(version=Version(major=2, minor=0, patch=0), notes=['faster startup'])
    print(announce(r, EmailNotifier(), "team@example.com"))
    #   email to team@example.com: released 2.0.0
    # True

    def double(n: int) -> int:
        return n * 2
    print(double("ab"))   # abab  (hints aren't enforced; mypy would flag this call)
```

Note the sorting: `order=True` compares fields in order like a tuple, so `1.10.0` correctly sorts after `1.2.5`. Comparing the strings would put `"1.10.0"` first.

## Exceptions

Python reports errors by raising exceptions. They travel up the call stack until an `except` clause that matches their type catches them. A few habits make them work for you: catch the narrowest type you can handle, define your own exception classes for your domain, chain with `raise ... from err` to keep the original cause, and use `finally` (or `with`) for cleanup.

```python
class PaymentError(Exception):
    """Base class for everything that can go wrong in payments."""


class CardDeclined(PaymentError):
    def __init__(self, reason: str) -> None:
        super().__init__(f"card declined: {reason}")
        self.reason = reason


def charge(card: str, cents: int) -> str:
    if cents <= 0:
        raise ValueError("amount must be positive")      # a programming error
    if card == "0002":                                    # a test card that always declines
        raise CardDeclined("insufficient funds")
    try:
        return f"ch_{int(card[-4:]) * cents}"
    except ValueError as err:
        raise PaymentError(f"bad card number {card!r}") from err


if __name__ == "__main__":
    for card, cents in [("4242", 100), ("0002", 100), ("42x2", 100), ("4242", 0)]:
        try:
            print("ok", charge(card, cents))
        except CardDeclined as err:                 # most specific first
            print("declined:", err.reason)
        except PaymentError as err:
            print("payment error:", err, "| cause:", type(err.__cause__).__name__)
        except ValueError as err:
            print("bug in caller:", err)
    # ok ch_424200
    # declined: insufficient funds
    # payment error: bad card number '42x2' | cause: ValueError
    # bug in caller: amount must be positive

    # EAFP ("easier to ask forgiveness than permission") is idiomatic:
    prices = {"apple": 3}
    try:
        price = prices["pear"]
    except KeyError:
        price = None
    print(price)                                      # None
```

The order of `except` clauses matters: Python uses the first one that matches, and `CardDeclined` is also a `PaymentError`, so the specific one must come first.

## Mistakes that bite

- **Mutable default arguments.** `def add(item, items=[])` creates one list when the function is defined, and every call that uses the default shares it. Use `items=None` and create the list inside, or `field(default_factory=list)` in a dataclass.
- **Reusing an exhausted generator.** A generator yields its values once. A second `for` over it, or `list()` after you've already consumed it, silently gives nothing. Convert to a list if you need to go over the data twice.
- **Decorators without `functools.wraps`.** The wrapper's name becomes `wrapper`, the docstring disappears, and tools that use the function's name (pytest, FastAPI, logging) see the wrong thing.
- **Catching `Exception` (or bare `except:`) everywhere.** It hides bugs such as typos (`NameError`) along with the errors you meant to handle. Catch specific types, and let unexpected ones crash loudly in development.
- **Capture patterns that look like comparisons.** In `match`, `case expected:` assigns to a new variable `expected`; it doesn't compare. Use a dotted name or a guard.
- **Late binding in closures.** `[lambda: i for i in range(3)]` gives three functions that all return 2, because they look up `i` when called. Bind the value with a default argument: `lambda i=i: i`.
- **Trusting type hints at run time.** `def f(n: int)` happily accepts a string. Validate data from outside (with [Pydantic](/languages/frameworks/python/pydantic/), for example) and run a type checker in CI.
- **Comparing with `is` instead of `==`.** `is` checks identity. It happens to work for small integers and some strings in CPython, which makes the bug intermittent. Use `is` only for `None`, `True` and `False`.

## Check yourself

<details class="check">
<summary>len(obj) raises TypeError: object of type 'Inventory' has no len(). What do you add to the class?</summary>
<p>A __len__ method that returns a non-negative int. len() calls it. Similarly, __iter__ makes for loops work and __contains__ makes the in operator work.</p>
</details>

<details class="check">
<summary>A function returns (x * 2 for x in data). The caller does print(sum(result)) and then print(max(result)). What happens on the second line?</summary>
<p>It raises ValueError: max() arg is an empty sequence. The generator was used up by sum. Return a list if callers need to go over the values more than once.</p>
</details>

<details class="check">
<summary>What does @retry(times=3) actually do to the function below it?</summary>
<p>retry(times=3) is called first and returns a decorator. Python then calls that decorator with the function and binds the function's name to whatever it returns: the wrapper that loops and retries.</p>
</details>

<details class="check">
<summary>Why is atomic_write a context manager rather than a pair of functions start_write() and finish_write()?</summary>
<p>The with statement guarantees the cleanup code runs on every exit path, including exceptions. With two separate functions, any caller that forgets finish_write, or crashes between the calls, leaves a temp file and a half-done write.</p>
</details>
