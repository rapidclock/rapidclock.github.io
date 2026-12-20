---
title: Functional Programming
description: The practical side of functional programming in Python, Rust and Go. Pure functions, values instead of mutation, closures, lazy pipelines, and modeling absence and failure as data, with honest notes on where a plain loop is better.
permalink: /languages/functional-programming/
level: Intermediate
time: 30 min
prereqs:
  - /languages/arrays/
  - /languages/dictionaries/
next:
  - /languages/language-specifics/
---

## Why it matters

Functional programming has a reputation for monads and academic vocabulary. You don't need any of that to benefit from it. Python, Rust and Go are not functional languages, but they all support a handful of functional habits that make ordinary code easier to test, easier to reason about, and harder to break:

- functions whose result depends only on their arguments,
- returning new values instead of changing existing ones,
- passing behavior around as functions,
- building data transformations as pipelines of small steps,
- representing "nothing here" and "this failed" as ordinary values.

This page covers each habit, what it buys you, how each language supports it, and the places where a plain loop is still the better tool.

## The mental model

### Step 1: Pure functions

A function is **pure** if it returns the same output for the same input and doesn't change anything outside itself: no writing files, no mutating its arguments, no reading the clock. `def area(w, h): return w * h` is pure. A function that appends to a global list or reads `datetime.now()` is not.

Pure functions are trivial to test (no setup, no mocks), safe to run in parallel (no shared state to fight over), and safe to cache (the same input always gives the same answer). A useful design is a **functional core with an imperative shell**: keep the decisions and calculations pure, and push I/O to a thin outer layer that calls them.

### Step 2: Values instead of mutation

If nobody can change a value after it's made, you never have to wonder who changed it. Rather than editing a record in place, produce a new record with the change applied. The three languages support this in different ways:

- **Python** objects are mutable by default. Tuples, `frozenset` and `@dataclass(frozen=True)` give you immutable ones, and `dataclasses.replace()` makes a modified copy.
- **Rust** variables are immutable unless declared `mut`, and the borrow checker ensures nobody else can change data while you hold a reference to it. Mutation is allowed, but always visible.
- **Go** copies structs on assignment and when passing by value, so a function that receives a struct can't change the caller's copy. Slices and maps inside it are still shared, though.

### Step 3: Functions are values

You can store a function in a variable, pass it as an argument, and return it from another function. Sorting by a key, retrying an operation, or registering a handler all take a function as a parameter.

A function created inside another function can use the outer function's variables. It **captures** them, and the result is called a **closure**. Closures are how you build configured behavior on the fly: `make_multiplier(3)` returns a function that multiplies by 3. How the capture works differs (Python and Go capture variables, Rust decides between borrowing and moving), and that's the source of the classic closure bugs.

### Step 4: Pipelines of small steps

Many data jobs are "take these items, transform each, keep some, combine the rest". Written as `map`, `filter` and `fold` (also called `reduce`), each step is small and named, and the shape of the computation is visible at a glance.

Pipelines can run **eagerly**, building a complete intermediate collection at each step, or **lazily**, passing one item at a time through all the steps on demand. Lazy pipelines use constant memory and can stop early, which makes infinite sources and huge files workable. Python generators, Rust iterators and Go's iterator functions are all lazy.

### Step 5: Absence and failure are values

Instead of a special "null" that can turn up anywhere, or an exception that can come from any line, functional style returns a value that says what happened: `Some(x)` or `None`, `Ok(x)` or `Err(e)`. The caller has to look at it to get the result out, so the unhappy path can't be forgotten. Rust builds this into the type system with `Option` and `Result`. Go returns `(value, error)` pairs. Python mostly uses `None` and exceptions, with type hints like `int | None` to make absence visible.

### Step 6: Recursion, in moderation

Functional languages loop by recursion and rely on the compiler to turn tail calls into jumps. None of these three languages guarantees that. Python stops at about 1,000 nested calls by default, and deep recursion in Rust or Go can overflow the stack. Use recursion where the data is recursive, such as trees, and loops or folds elsewhere.

## Try it yourself

{% include viz.html type="pipeline" %}

Worth trying:

1. Run the **lazy** pipeline with take 2. It stops after the fourth source item; the rest are never computed.
2. Switch to **eager**. The same answer costs 20 calls and two full intermediate lists.
3. Set take to 10 in both modes. Laziness doesn't save work when you need everything, but it still holds only one value at a time.

## Pure functions and immutable updates

The pricing rule is pure: it takes an order and returns a new one. Printing, the side effect, happens outside it.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Order:
    item: str
    price: float
    qty: int
    discount: float = 0.0


def apply_bulk_discount(order: Order) -> Order:
    """Pure: depends only on its input, returns a new Order."""
    if order.qty >= 10:
        return replace(order, discount=0.1)
    return order


def total(order: Order) -> float:
    return round(order.price * order.qty * (1 - order.discount), 2)


if __name__ == "__main__":
    original = Order("pen", 1.50, 12)
    discounted = apply_bulk_discount(original)
    print(total(original), total(discounted))   # 18.0 16.2
    print(original.discount)                    # 0.0: the original is unchanged
    try:
        original.qty = 1
    except Exception as err:
        print(type(err).__name__)               # FrozenInstanceError
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Debug, Clone, PartialEq)]
struct Order {
    item: String,
    price: f64,
    qty: u32,
    discount: f64,
}

/// Pure: takes the order by reference and returns a new one.
fn apply_bulk_discount(order: &Order) -> Order {
    if order.qty >= 10 {
        Order { discount: 0.1, ..order.clone() } // struct update syntax
    } else {
        order.clone()
    }
}

fn total(order: &Order) -> f64 {
    (order.price * order.qty as f64 * (1.0 - order.discount) * 100.0).round() / 100.0
}

fn main() {
    let original = Order { item: "pen".into(), price: 1.50, qty: 12, discount: 0.0 };
    let discounted = apply_bulk_discount(&original);
    println!("{} {}", total(&original), total(&discounted)); // 18 16.2
    println!("{}", original.discount); // 0: unchanged
    // original.qty = 1; // error: cannot assign, `original` is not declared `mut`
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
)

type Order struct {
	Item     string
	Price    float64
	Qty      int
	Discount float64
}

// ApplyBulkDiscount receives a copy of the order and returns a copy,
// so it cannot change the caller's value.
func ApplyBulkDiscount(o Order) Order {
	if o.Qty >= 10 {
		o.Discount = 0.1 // changes the local copy only
	}
	return o
}

func Total(o Order) float64 {
	return math.Round(o.Price*float64(o.Qty)*(1-o.Discount)*100) / 100
}

func main() {
	original := Order{Item: "pen", Price: 1.50, Qty: 12}
	discounted := ApplyBulkDiscount(original)
	fmt.Println(Total(original), Total(discounted)) // 18 16.2
	fmt.Println(original.Discount)                  // 0: unchanged
}
```

</div>
</div>

## Functions as values and closures

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def make_multiplier(factor):
    def multiply(x):
        return x * factor          # captures `factor`
    return multiply


def make_counter():
    count = 0
    def next_value():
        nonlocal count             # needed to rebind a captured variable
        count += 1
        return count
    return next_value


if __name__ == "__main__":
    triple = make_multiplier(3)
    print(triple(5), list(map(triple, [1, 2, 3])))   # 15 [3, 6, 9]

    counter = make_counter()
    counter(); counter()
    print(counter())                                   # 3

    words = ["kiwi", "fig", "banana"]
    print(sorted(words, key=len))                      # ['fig', 'kiwi', 'banana']

    # Trap: closures capture variables, not values.
    late = [lambda: i for i in range(3)]
    print([f() for f in late])                         # [2, 2, 2]
    fixed = [lambda i=i: i for i in range(3)]          # bind the current value
    print([f() for f in fixed])                        # [0, 1, 2]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn make_multiplier(factor: i32) -> impl Fn(i32) -> i32 {
    move |x| x * factor // `move` copies factor into the closure
}

fn make_counter() -> impl FnMut() -> u32 {
    let mut count = 0;
    move || {
        count += 1; // FnMut: the closure changes its own state
        count
    }
}

fn apply_twice<F: Fn(i32) -> i32>(f: F, x: i32) -> i32 {
    f(f(x))
}

fn main() {
    let triple = make_multiplier(3);
    let tripled: Vec<i32> = [1, 2, 3].iter().map(|&x| triple(x)).collect();
    println!("{} {:?}", triple(5), tripled); // 15 [3, 6, 9]

    let mut counter = make_counter();
    counter();
    counter();
    println!("{}", counter()); // 3

    let mut words = vec!["kiwi", "fig", "banana"];
    words.sort_by_key(|w| w.len());
    println!("{:?}", words); // ["fig", "kiwi", "banana"]

    println!("{}", apply_twice(|x| x + 10, 1)); // 21
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
)

func makeMultiplier(factor int) func(int) int {
	return func(x int) int { return x * factor }
}

func makeCounter() func() int {
	count := 0
	return func() int {
		count++ // the closure shares `count` with the enclosing call
		return count
	}
}

func main() {
	triple := makeMultiplier(3)
	fmt.Println(triple(5)) // 15

	counter := makeCounter()
	counter()
	counter()
	fmt.Println(counter()) // 3

	words := []string{"kiwi", "fig", "banana"}
	slices.SortFunc(words, func(a, b string) int { return len(a) - len(b) })
	fmt.Println(words) // [fig kiwi banana]

	// Since Go 1.22 each loop iteration has its own i, so this prints 0 1 2.
	var funcs []func() int
	for i := 0; i < 3; i++ {
		funcs = append(funcs, func() int { return i })
	}
	for _, f := range funcs {
		fmt.Print(f(), " ")
	}
	fmt.Println()
}
```

</div>
</div>

## Map, filter and fold

The task: from a list of log lines, total the response times of the slow requests (over 100 ms), and find the slowest one.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from functools import reduce

LOGS = ["GET /a 120", "GET /b 40", "POST /c 300", "GET /d 95", "GET /e 101"]


def parse(line):
    method, path, ms = line.split()
    return path, int(ms)


if __name__ == "__main__":
    requests = [parse(line) for line in LOGS]                  # map
    slow = [(p, ms) for p, ms in requests if ms > 100]         # filter
    total = sum(ms for _, ms in slow)                          # fold, the readable way
    slowest = reduce(lambda a, b: a if a[1] >= b[1] else b, slow)
    print(slow)            # [('/a', 120), ('/c', 300), ('/e', 101)]
    print(total, slowest)  # 521 ('/c', 300)
    print(max(slow, key=lambda r: r[1]))   # same answer; prefer built-ins to reduce
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const LOGS: [&str; 5] = ["GET /a 120", "GET /b 40", "POST /c 300", "GET /d 95", "GET /e 101"];

fn parse(line: &str) -> (&str, u32) {
    let mut parts = line.split_whitespace().skip(1);
    let path = parts.next().unwrap();
    let ms = parts.next().unwrap().parse().unwrap();
    (path, ms)
}

fn main() {
    // Iterator adapters are lazy; nothing runs until collect/sum/fold.
    let slow: Vec<(&str, u32)> = LOGS.iter().map(|l| parse(l)).filter(|&(_, ms)| ms > 100).collect();
    let total: u32 = slow.iter().map(|&(_, ms)| ms).sum();
    let slowest = slow.iter().fold(slow[0], |best, &r| if r.1 > best.1 { r } else { best });
    println!("{:?}", slow); // [("/a", 120), ("/c", 300), ("/e", 101)]
    println!("{} {:?}", total, slowest); // 521 ("/c", 300)
    println!("{:?}", slow.iter().max_by_key(|r| r.1)); // Some(("/c", 300))
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strconv"
	"strings"
)

var logs = []string{"GET /a 120", "GET /b 40", "POST /c 300", "GET /d 95", "GET /e 101"}

type request struct {
	path string
	ms   int
}

func parse(line string) request {
	f := strings.Fields(line)
	ms, _ := strconv.Atoi(f[2])
	return request{f[1], ms}
}

func main() {
	// Go favors one plain loop over chained helpers: map, filter and fold in one pass.
	var slow []request
	total := 0
	var slowest request
	for _, line := range logs {
		r := parse(line)
		if r.ms <= 100 {
			continue
		}
		slow = append(slow, r)
		total += r.ms
		if r.ms > slowest.ms {
			slowest = r
		}
	}
	fmt.Println(slow)           // [{/a 120} {/c 300} {/e 101}]
	fmt.Println(total, slowest) // 521 {/c 300}
}
```

</div>
</div>

## Lazy sequences

Laziness lets you describe an endless sequence and take only what you need. Here: the first three square numbers over 50 that are even, from an infinite counter.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import count, islice


def squares():
    for n in count(1):          # 1, 2, 3, ... forever
        yield n * n


if __name__ == "__main__":
    wanted = (s for s in squares() if s > 50 and s % 2 == 0)
    print(list(islice(wanted, 3)))   # [64, 100, 144]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn main() {
    let wanted: Vec<u64> = (1..) // an endless range
        .map(|n: u64| n * n)
        .filter(|s| *s > 50 && s % 2 == 0)
        .take(3)
        .collect();
    println!("{:?}", wanted); // [64, 100, 144]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"iter"
)

// squares is a lazy, endless sequence (range-over-func, Go 1.23+).
func squares() iter.Seq[int] {
	return func(yield func(int) bool) {
		for n := 1; ; n++ {
			if !yield(n * n) { // the consumer said stop
				return
			}
		}
	}
}

func main() {
	var wanted []int
	for s := range squares() {
		if s > 50 && s%2 == 0 {
			wanted = append(wanted, s)
			if len(wanted) == 3 {
				break // ends the sequence
			}
		}
	}
	fmt.Println(wanted) // [64 100 144]
}
```

</div>
</div>

## Absence, failure and tagged data

Model "it might not be there" and "it might fail" as return values, and model "one of several shapes" as a type the compiler (or `match`) can check.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Circle:
    r: float


@dataclass(frozen=True)
class Rect:
    w: float
    h: float


Shape = Circle | Rect


def area(shape: Shape) -> float:
    match shape:                       # structural pattern matching (3.10+)
        case Circle(r=r):
            return math.pi * r * r
        case Rect(w=w, h=h):
            return w * h


def parse_port(text: str) -> int | None:
    """None when the text isn't a valid port. The type hint says so."""
    if text.isdigit() and 0 < int(text) < 65536:
        return int(text)
    return None


if __name__ == "__main__":
    print([round(area(s), 2) for s in (Circle(1), Rect(2, 3))])   # [3.14, 6]
    for text in ("8080", "http", "70000"):
        port = parse_port(text)
        print(text, "->", port if port is not None else "invalid")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::f64::consts::PI;

enum Shape {
    Circle { r: f64 },
    Rect { w: f64, h: f64 },
}

fn area(shape: &Shape) -> f64 {
    match shape {
        // The compiler checks that every variant is handled.
        Shape::Circle { r } => PI * r * r,
        Shape::Rect { w, h } => w * h,
    }
}

fn parse_port(text: &str) -> Result<u16, String> {
    let n: u16 = text.parse().map_err(|_| format!("{text:?} is not a number from 0 to 65535"))?;
    if n == 0 {
        return Err("port 0 is reserved".into());
    }
    Ok(n)
}

fn main() {
    let shapes = [Shape::Circle { r: 1.0 }, Shape::Rect { w: 2.0, h: 3.0 }];
    let areas: Vec<f64> = shapes.iter().map(|s| (area(s) * 100.0).round() / 100.0).collect();
    println!("{:?}", areas); // [3.14, 6.0]
    for text in ["8080", "http", "70000"] {
        match parse_port(text) {
            Ok(port) => println!("{text} -> {port}"),
            Err(e) => println!("{text} -> invalid: {e}"),
        }
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"errors"
	"fmt"
	"math"
	"strconv"
)

type Shape interface{ isShape() }
type Circle struct{ R float64 }
type Rect struct{ W, H float64 }

func (Circle) isShape() {}
func (Rect) isShape()   {}

func area(s Shape) float64 {
	switch v := s.(type) { // a type switch; nothing checks it's exhaustive
	case Circle:
		return math.Pi * v.R * v.R
	case Rect:
		return v.W * v.H
	}
	panic("unknown shape")
}

func parsePort(text string) (int, error) {
	n, err := strconv.Atoi(text)
	if err != nil || n <= 0 || n > 65535 {
		return 0, errors.New("not a port number")
	}
	return n, nil
}

func main() {
	for _, s := range []Shape{Circle{1}, Rect{2, 3}} {
		fmt.Printf("%.2f ", area(s))
	}
	fmt.Println() // 3.14 6.00
	for _, text := range []string{"8080", "http", "70000"} {
		if port, err := parsePort(text); err != nil {
			fmt.Println(text, "-> invalid:", err)
		} else {
			fmt.Println(text, "->", port)
		}
	}
}
```

</div>
</div>

## How the three compare

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Immutable data | Opt in: tuples, `frozen=True` | Default; `mut` opts in | Structs copy by value; slices and maps share |
| Closures capture | Variables (late binding) | Borrow or move, checked | Variables (per-iteration loop vars since 1.22) |
| Map / filter | Comprehensions, `map`, `filter` | Iterator adapters | Plain loops; `iter.Seq` for custom sequences |
| Laziness | Generators, `itertools` | Iterators are lazy by default | Iterator functions, channels |
| Absence | `None`, <code>X &#124; None</code> hints | `Option<T>` | Zero values, `(v, ok)` |
| Failure | Exceptions | `Result<T, E>` and `?` | `(v, error)` |
| Tagged unions | Dataclasses + `match` | `enum` + exhaustive `match` | Interfaces + type switch |
| Tail calls | Not optimized | Not guaranteed | Not optimized |

## Mistakes that bite

- **Late-binding closures in Python.** `[lambda: i for i in range(3)]` all return 2, because they share one `i`. Bind it as a default argument or use `functools.partial`.
- **Reusing an exhausted generator.** A Python generator can be consumed once. The second `for` over it silently does nothing. Rebuild it, or `list()` it if you need two passes.
- **Lazy pipelines with side effects.** If a `map` prints or writes, it runs when the pipeline is *consumed*, not when it's built. In Rust, `iter.map(...)` with no `collect` or `for` does nothing at all (and the compiler warns you).
- **`reduce` for everything.** `sum`, `max`, `any`, `all`, `min_by_key`, `join` say what you mean. Save `fold` for the cases they don't cover.
- **Deep recursion.** A recursive function over a 10,000-element linked list will hit Python's recursion limit or blow a goroutine's stack budget. Use a loop.
- **Copying big values to stay "pure".** Rebuilding a large list on every small change is `O(n)` each time. Mutating a local value inside a function that's pure from the outside is fine.
- **Forcing chains in Go.** Hand-written `Map`/`Filter` helpers with generics work, but most Go reviewers will ask for a loop. Write the idiomatic thing for each language.

## Choosing a style

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Functional style helps when

- The logic is a calculation: pricing, validation, parsing, transforming records. Pure functions make it easy to test.
- Data flows through clear stages. A pipeline shows the stages.
- Several threads touch the same data. Immutable values remove a whole class of races.
- The input is large or endless. Lazy pipelines keep memory flat.

</div>
<div class="verdict-no" markdown="1">
### A loop or mutation is better when

- One pass does several things at once, as in the Go example: one loop is clearer than three chained passes.
- You're updating a big structure in place for performance.
- The control flow is irregular: early exits, retries, several accumulators.
- The language's idiom says so, as in Go.

</div>
</div>

## Check yourself

<details class="check">
<summary>Is a function that appends to its list argument and returns it pure?</summary>
<p>No. It changes its input, so the caller's list is different afterwards. A pure version returns a new list, such as <code>items + [x]</code>.</p>
</details>

<details class="check">
<summary>In the lazy pipeline (map, then filter, then take 2), how many times does map run on the input 1 to 10?</summary>
<p>4. Items 1 to 4 are pulled; 4 and 16 pass the filter, and take stops asking after the second.</p>
</details>

<details class="check">
<summary>Why does Rust have three closure traits, Fn, FnMut and FnOnce?</summary>
<p>They say what the closure does with what it captured: only reads it (Fn), changes it (FnMut), or consumes it so it can only be called once (FnOnce). That tells the caller how the closure may be called and shared.</p>
</details>

<details class="check">
<summary>What's the advantage of returning Result or (value, error) over throwing an exception?</summary>
<p>The possibility of failure is part of the function's signature, and the caller has to handle it to get the value out. With exceptions, nothing at the call site shows that a line can fail.</p>
</details>
