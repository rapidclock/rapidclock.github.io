---
title: "Rust: Ownership, Types and Traits"
description: The ideas that make Rust different and how to work with them. Ownership and moves, borrowing and lifetimes, enums and pattern matching, traits and generics, Result and the ? operator, iterators, smart pointers and shared state, and macros.
permalink: /languages/language-features/rust/
level: Intermediate
time: 45 min
prereqs:
  - /languages/basic-syntax-cheatsheet/
next:
  - /languages/language-specifics/rust-patterns/
  - /languages/general/detailed-concurrency/
---

## Why it matters

Rust promises C-level speed without C's memory bugs: no use-after-free, no double free, no data races, no null pointer crashes, and no garbage collector pausing your program. It keeps that promise with rules the compiler checks before your program runs. The rules feel strict at first, and most frustration with Rust comes from fighting them without knowing why they exist. Once you understand the handful of ideas below, compiler errors turn from obstacles into precise explanations of a real bug, and you start designing code that fits the rules from the start.

## The mental model

### Step 1: Every value has one owner

When the owner goes out of scope, the value is dropped (its memory freed, its file closed, its lock released). Assigning or passing a value **moves** ownership; the old name can't be used again. Because there's always exactly one owner, there's exactly one place where cleanup happens, and Rust doesn't need a garbage collector.

### Step 2: Borrowing lends access without giving away ownership

`&value` is a shared borrow (read-only, as many as you like). `&mut value` is a mutable borrow (exclusive: while it exists, nothing else can touch the value). The compiler's **borrow checker** proves that no borrow outlives the value it points to. "Many readers or one writer" is also exactly the rule that prevents data races.

### Step 3: Types say what's possible

There's no null: a value that may be missing is `Option<T>`. There are no exceptions: an operation that may fail returns `Result<T, E>`. Both are ordinary **enums**, and `match` makes you handle every case. If the code compiles, the "what if it's missing?" question has been answered.

### Step 4: Traits describe shared behaviour

A **trait** is a set of methods a type can implement (`Display`, `Iterator`, `Clone`, your own `Shape`). Generic code is written against traits, and the compiler generates specialised machine code for each concrete type, so abstractions cost nothing at run time.

## Try it yourself

Step through a move, a clone and a drop. Then switch to the borrowing example to see shared and mutable borrows take turns.

{% include viz.html type="memory-model" scenario="rust-move" %}

## Ownership and moves

Types that own resources (`String`, `Vec`, `Box`, files) move. Small plain values (`i32`, `f64`, `bool`, `char`, and tuples of them) implement `Copy` and are simply copied. A function that takes a `String` by value takes ownership; to keep using it, either pass a borrow (`&str`) or get ownership back in the return value. `Drop` runs automatically when the owner's scope ends, in reverse order of creation.

```rust
struct Connection {
    name: String,
}

impl Drop for Connection {
    fn drop(&mut self) {
        println!("  closing {}", self.name);
    }
}

fn shout(text: String) -> String {
    // Takes ownership of text, then hands a new String back.
    text.to_uppercase()
}

fn length(text: &str) -> usize {
    // Only borrows: the caller keeps ownership.
    text.len()
}

fn main() {
    let a = String::from("hello");
    let b = a; // move: a can't be used after this
    // println!("{a}"); // error[E0382]: borrow of moved value: `a`
    println!("{}", length(&b)); // 5  (borrowed, b is still usable)
    let c = shout(b); // b moves into shout
    println!("{c}"); // HELLO

    let x = 5;
    let y = x; // i32 is Copy: both stay usable
    println!("{x} {y}"); // 5 5

    let d = c.clone(); // an explicit deep copy
    println!("{c} {d}"); // HELLO HELLO

    {
        let _db = Connection { name: "db".into() };
        let _cache = Connection { name: "cache".into() };
        println!("  using both");
    } // dropped here, in reverse order
    //   using both
    //   closing cache
    //   closing db
    println!("done"); // done
}
```

## Borrowing and lifetimes

Most of the time the compiler works out how long borrows live on its own. When a function returns a reference derived from its arguments, you sometimes have to say **which** argument it borrows from. That's a lifetime annotation: `'a` is a name for "as long as this input lives". Lifetimes don't change how long anything lives; they let the compiler check that you never use a reference after its value is gone.

```rust
// The result borrows from either a or b, so it may live only as long
// as both of them. 'a names that shared lifetime.
fn longest<'a>(a: &'a str, b: &'a str) -> &'a str {
    if a.len() >= b.len() { a } else { b }
}

// A struct that holds a borrow must say how long the borrow is valid.
struct Highlight<'t> {
    text: &'t str,
    start: usize,
    end: usize,
}

impl<'t> Highlight<'t> {
    fn part(&self) -> &'t str {
        &self.text[self.start..self.end]
    }
}

fn add_bonus(scores: &mut Vec<u32>, bonus: u32) {
    for s in scores.iter_mut() {
        *s += bonus; // * reaches through the reference to the value
    }
}

fn main() {
    let first = String::from("borrow");
    let result;
    {
        let second = String::from("checker");
        result = longest(&first, &second);
        println!("{result}"); // checker
    }
    // Using result here would be an error: it may point into second,
    // which has been dropped.

    let article = String::from("Rust has no garbage collector");
    let h = Highlight { text: &article, start: 9, end: 29 };
    println!("{}", h.part()); // no garbage collector

    let mut scores = vec![70, 85];
    let total: u32 = scores.iter().sum(); // shared borrow, ends here
    add_bonus(&mut scores, 5); // exclusive borrow
    println!("{total} {:?}", scores); // 155 [75, 90]

    let first_score = &scores[0];
    // scores.push(100); // error[E0502]: scores is borrowed as immutable
    println!("{first_score}"); // 75
    scores.push(100); // fine: first_score is no longer used
    println!("{:?}", scores); // [75, 90, 100]
}
```

The commented-out `push` is the classic case. Pushing might move the vector's buffer to a bigger allocation, which would leave `first_score` pointing at freed memory. In C++ that's a crash or silent corruption that shows up in production. In Rust it doesn't compile.

## Enums and pattern matching

Rust's enums are much more than named numbers: each variant can carry its own data. Combined with `match`, which must handle every variant, they're the main way to model "one of these things" (a payment method, a parsed command, a state in a state machine). Adding a variant later makes the compiler point at every `match` that needs updating.

```rust
#[derive(Debug, Clone, PartialEq)]
enum Order {
    Pending { items: u32 },
    Paid { items: u32, amount_cents: u64 },
    Shipped { tracking: String },
    Cancelled(String),
}

impl Order {
    fn next(self) -> Order {
        match self {
            Order::Pending { items } => Order::Paid { items, amount_cents: items as u64 * 999 },
            Order::Paid { .. } => Order::Shipped { tracking: "TRK123".into() },
            other => other, // shipped and cancelled orders stay as they are
        }
    }

    fn describe(&self) -> String {
        match self {
            Order::Pending { items: 0 } => "empty cart".into(),
            Order::Pending { items } => format!("{items} items waiting for payment"),
            Order::Paid { amount_cents, .. } if *amount_cents > 5000 => "large order, paid".into(),
            Order::Paid { .. } => "paid".into(),
            Order::Shipped { tracking } => format!("shipped, tracking {tracking}"),
            Order::Cancelled(reason) => format!("cancelled: {reason}"),
        }
    }
}

fn parse_quantity(text: &str) -> Option<u32> {
    let n: u32 = text.trim().parse().ok()?; // ? on Option returns None early
    if n > 0 { Some(n) } else { None }
}

fn main() {
    let mut order = Order::Pending { items: 6 };
    for _ in 0..3 {
        println!("{}", order.describe());
        order = order.next();
    }
    // 6 items waiting for payment
    // large order, paid
    // shipped, tracking TRK123
    println!("{}", Order::Cancelled("out of stock".into()).describe()); // cancelled: out of stock

    // if let: when you only care about one variant.
    if let Order::Shipped { tracking } = &order {
        println!("track it at /track/{tracking}"); // track it at /track/TRK123
    }

    // let-else: unwrap or leave the function/loop early.
    for input in ["3", "zero", "0"] {
        let Some(qty) = parse_quantity(input) else {
            println!("{input:?} is not a valid quantity");
            continue;
        };
        println!("quantity {qty}");
    }
    // quantity 3
    // "zero" is not a valid quantity
    // "0" is not a valid quantity
}
```

## Traits and generics

A trait lists methods; types opt in with `impl Trait for Type`. Generic functions accept any type that implements the traits they need (`fn total_area<T: Shape>(shapes: &[T])`), and the compiler generates a specialised copy for each type used (static dispatch: as fast as hand-written code). When you need a collection of **different** types, use a trait object, `Box<dyn Shape>`, which calls methods through a table of function pointers (dynamic dispatch). `#[derive]` implements common traits for you.

```rust
use std::fmt;

trait Shape {
    fn area(&self) -> f64;
    fn name(&self) -> String {
        "shape".to_string() // a default method; types may override it
    }
}

#[derive(Debug, Clone, Copy, PartialEq)]
struct Circle {
    r: f64,
}

#[derive(Debug, Clone, Copy, PartialEq)]
struct Rect {
    w: f64,
    h: f64,
}

impl Shape for Circle {
    fn area(&self) -> f64 {
        std::f64::consts::PI * self.r * self.r
    }
    fn name(&self) -> String {
        format!("circle r={}", self.r)
    }
}

impl Shape for Rect {
    fn area(&self) -> f64 {
        self.w * self.h
    }
}

impl fmt::Display for Rect {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "{}x{} rectangle", self.w, self.h)
    }
}

// Static dispatch: one compiled version per concrete T.
fn total_area<T: Shape>(shapes: &[T]) -> f64 {
    shapes.iter().map(|s| s.area()).sum()
}

// The same idea with impl Trait in argument position.
fn report(shape: &impl Shape) -> String {
    format!("{} has area {:.2}", shape.name(), shape.area())
}

// A generic with two bounds.
fn largest<T: PartialOrd + Copy>(items: &[T]) -> T {
    let mut best = items[0];
    for &item in items {
        if item > best {
            best = item;
        }
    }
    best
}

fn main() {
    let rects = [Rect { w: 2.0, h: 3.0 }, Rect { w: 1.0, h: 1.0 }];
    println!("{}", total_area(&rects)); // 7
    println!("{}", report(&Circle { r: 1.0 })); // circle r=1 has area 3.14
    println!("{}", report(&rects[0])); // shape has area 6.00
    println!("{}", rects[0]); // 2x3 rectangle
    println!("{:?}", rects[1]); // Rect { w: 1.0, h: 1.0 }

    // Different types in one Vec: trait objects.
    let mixed: Vec<Box<dyn Shape>> = vec![Box::new(Circle { r: 2.0 }), Box::new(Rect { w: 4.0, h: 5.0 })];
    let biggest = mixed.iter().max_by(|a, b| a.area().total_cmp(&b.area())).unwrap();
    println!("biggest: {}", biggest.name()); // biggest: shape

    println!("{} {} {}", largest(&[3, 9, 4]), largest(&[1.5, 0.2]), largest(&['x', 'b'])); // 9 1.5 x
}
```

## Errors with Result and ?

A function that can fail returns `Result<T, E>`. The `?` operator unwraps an `Ok` and, on `Err`, returns the error from the current function immediately, converting it with `From` if the types differ. That gives you the brevity of exceptions with errors that are visible in every signature. `unwrap()` and `expect()` turn an error into a panic (a crash); keep them for cases that really can't fail, and for tests and examples.

```rust
use std::collections::HashMap;
use std::fmt;
use std::num::ParseIntError;

#[derive(Debug)]
enum ConfigError {
    Missing(&'static str),
    BadNumber { key: &'static str, source: ParseIntError },
    TooLarge(u32),
}

impl fmt::Display for ConfigError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            ConfigError::Missing(key) => write!(f, "missing key {key}"),
            ConfigError::BadNumber { key, source } => write!(f, "{key}: {source}"),
            ConfigError::TooLarge(n) => write!(f, "workers = {n} is more than 64"),
        }
    }
}

impl std::error::Error for ConfigError {}

#[derive(Debug)]
struct Config {
    host: String,
    workers: u32,
}

fn get<'a>(map: &'a HashMap<&str, &str>, key: &'static str) -> Result<&'a str, ConfigError> {
    map.get(key).copied().ok_or(ConfigError::Missing(key))
}

fn parse(text: &str) -> Result<Config, ConfigError> {
    let map: HashMap<&str, &str> = text
        .lines()
        .filter_map(|line| line.split_once('='))
        .map(|(k, v)| (k.trim(), v.trim()))
        .collect();
    let host = get(&map, "host")?.to_string();
    let workers: u32 = get(&map, "workers")?
        .parse()
        .map_err(|source| ConfigError::BadNumber { key: "workers", source })?;
    if workers > 64 {
        return Err(ConfigError::TooLarge(workers));
    }
    Ok(Config { host, workers })
}

fn main() {
    let inputs = [
        "host = example.com\nworkers = 8",
        "workers = 8",
        "host = a\nworkers = eight",
        "host = a\nworkers = 500",
    ];
    for text in inputs {
        match parse(text) {
            Ok(cfg) => println!("ok: {} with {} workers", cfg.host, cfg.workers),
            Err(e) => println!("error: {e}"),
        }
    }
    // ok: example.com with 8 workers
    // error: missing key host
    // error: workers: invalid digit found in string
    // error: workers = 500 is more than 64

    // Option and Result have combinators for small transformations.
    let port = "8080".parse::<u16>().ok().filter(|p| *p >= 1024).unwrap_or(3000);
    println!("{port}"); // 8080
}
```

For applications, the [anyhow and thiserror](/languages/frameworks/rust/anyhow-thiserror/) crates remove most of this boilerplate: `thiserror` derives the `Display` and `Error` impls, and `anyhow` gives you one error type with context for application code.

## Iterators and closures

Iterator adapters (`map`, `filter`, `take`, `zip`, `enumerate`, `flat_map`...) are lazy and compile down to the same machine code as a hand-written loop. Closures capture variables from their surroundings by borrow, by mutable borrow, or by value (`move`), and the compiler picks the least it needs. Implementing the `Iterator` trait (one method, `next`) gives your own type every adapter for free.

```rust
// Your own iterator: implement next(), get map/filter/sum/etc. for free.
struct Countdown {
    n: u32,
}

impl Iterator for Countdown {
    type Item = u32;
    fn next(&mut self) -> Option<u32> {
        if self.n == 0 {
            None
        } else {
            self.n -= 1;
            Some(self.n + 1)
        }
    }
}

fn main() {
    let words = ["apple", "bob", "kayak", "rust", "level"];
    let palindromes: Vec<&str> = words
        .iter()
        .filter(|w| w.chars().eq(w.chars().rev()))
        .copied()
        .collect();
    println!("{:?}", palindromes); // ["bob", "kayak", "level"]

    let total_len: usize = words.iter().map(|w| w.len()).sum();
    println!("{total_len}"); // 22

    let numbered: Vec<String> = words.iter().enumerate().skip(3).map(|(i, w)| format!("{i}:{w}")).collect();
    println!("{:?}", numbered); // ["3:rust", "4:level"]

    println!("{:?}", Countdown { n: 5 }.collect::<Vec<_>>()); // [5, 4, 3, 2, 1]
    println!("{}", Countdown { n: 5 }.filter(|n| n % 2 == 1).map(|n| n * 10).sum::<u32>()); // 90

    // Closures capture what they use.
    let threshold = 4;
    let long_words = words.iter().filter(|w| w.len() > threshold).count(); // borrows threshold
    println!("{long_words}"); // 3

    let mut seen = Vec::new();
    let mut record = |w: &str| seen.push(w.len()); // mutably borrows seen
    record("hi");
    record("there");
    println!("{:?}", seen); // [2, 5]

    let greeting = String::from("hello");
    let greet = move |name: &str| format!("{greeting}, {name}"); // owns greeting now
    println!("{}", greet("Ada")); // hello, Ada
}
```

## Smart pointers and shared state

Ownership has one owner, but some structures need more: a tree whose nodes are shared, a cache read by many threads. Rust provides pointer types that relax the rules in controlled ways. `Box<T>` puts a value on the heap with one owner (for recursive types and trait objects). `Rc<T>` counts owners within one thread; `Arc<T>` does the same with atomic counts, safe across threads. `RefCell<T>` and `Mutex<T>` allow mutation through a shared reference, checking the borrow rules at run time (`RefCell`) or with a lock (`Mutex`).

```rust
use std::cell::RefCell;
use std::rc::Rc;
use std::sync::{Arc, Mutex};
use std::thread;

// A recursive type needs Box: otherwise its size would be infinite.
#[derive(Debug)]
enum Expr {
    Num(i64),
    Add(Box<Expr>, Box<Expr>),
    Mul(Box<Expr>, Box<Expr>),
}

fn eval(e: &Expr) -> i64 {
    match e {
        Expr::Num(n) => *n,
        Expr::Add(a, b) => eval(a) + eval(b),
        Expr::Mul(a, b) => eval(a) * eval(b),
    }
}

fn main() {
    // (2 + 3) * 4
    let expr = Expr::Mul(Box::new(Expr::Add(Box::new(Expr::Num(2)), Box::new(Expr::Num(3)))), Box::new(Expr::Num(4)));
    println!("{}", eval(&expr)); // 20

    // Rc + RefCell: shared ownership and mutation in one thread.
    let log = Rc::new(RefCell::new(Vec::<String>::new()));
    let writer_a = Rc::clone(&log);
    let writer_b = Rc::clone(&log);
    writer_a.borrow_mut().push("from a".into());
    writer_b.borrow_mut().push("from b".into());
    println!("{:?} owners={}", log.borrow(), Rc::strong_count(&log)); // ["from a", "from b"] owners=3

    // Arc + Mutex: the same idea, across threads.
    let counter = Arc::new(Mutex::new(0));
    let handles: Vec<_> = (0..4)
        .map(|_| {
            let counter = Arc::clone(&counter);
            thread::spawn(move || {
                for _ in 0..1000 {
                    *counter.lock().unwrap() += 1;
                }
            })
        })
        .collect();
    for h in handles {
        h.join().unwrap();
    }
    println!("{}", *counter.lock().unwrap()); // 4000
}
```

Swap `Arc` for `Rc` in the thread example and it won't compile: `Rc`'s counter isn't thread-safe, so it doesn't implement `Send`. The type system carries thread-safety information, which is how Rust rules out data races at compile time. The [concurrency guide](/languages/general/detailed-concurrency/) goes further.

## Macros and unsafe, briefly

**Macros** generate code at compile time. You use them constantly: `println!`, `vec!`, `format!`, `#[derive(Debug)]`. They end in `!` (or are attributes) because they can do things functions can't, such as take a variable number of arguments or check a format string at compile time. Writing your own `macro_rules!` is occasionally useful for removing repetition:

```rust
// A tiny macro: build a HashMap from key => value pairs.
macro_rules! map {
    ($($k:expr => $v:expr),* $(,)?) => {
        {
            let mut m = std::collections::HashMap::new();
            $(m.insert($k, $v);)*
            m
        }
    };
}

fn main() {
    let ages = map! { "ada" => 36, "grace" => 45 };
    let mut keys: Vec<_> = ages.keys().collect();
    keys.sort();
    println!("{:?} {}", keys, ages["grace"]); // ["ada", "grace"] 45
}
```

**`unsafe`** blocks let you do the few things the compiler can't verify: dereference raw pointers, call C functions, implement low-level data structures. They don't turn off the borrow checker; they mark the small places where **you** promise the rules hold. Most applications never write `unsafe`; the standard library and well-reviewed crates contain it behind safe interfaces.

## Mistakes that bite

- **Cloning to silence the borrow checker.** `.clone()` everywhere compiles, but costs allocations and often hides a design problem. First ask whether a borrow (`&T`) would do, or whether the data should be owned somewhere else.
- **Storing references in structs too early.** A struct with a lifetime parameter (`struct Parser<'a>`) ties itself to borrowed data, and that spreads to everything that holds it. Start with owned fields (`String`, `Vec<T>`), and add borrowed versions only when profiling says the copies matter.
- **`unwrap()` in production paths.** Every `unwrap` is a possible crash. Propagate with `?`, provide a default (`unwrap_or`), or use `expect("why this can't fail")` so the panic message explains the assumption.
- **Fighting the borrow checker with indexes into a `Vec` and references at the same time.** Holding `&v[0]` and then pushing to `v` is rejected for a good reason. Copy the value out, store indexes instead of references, or restructure into two steps.
- **`RefCell` panics.** `RefCell` moves borrow checking to run time. Calling `borrow_mut()` while a `borrow()` is alive panics. Keep borrows short and don't hold them across calls that might borrow again.
- **`Rc` cycles.** Two `Rc`s that point at each other are never freed. Use `Weak` for back-references (child to parent).
- **Blocking inside async code.** `std::thread::sleep` or a heavy loop inside an async task stops the whole executor thread. Use `tokio::time::sleep` and `spawn_blocking`; see [Tokio](/languages/frameworks/rust/tokio/).
- **Integer overflow surprises.** Debug builds panic on overflow; release builds wrap around. Use `checked_add`, `saturating_add` or `wrapping_add` to say what you mean.

## Check yourself

<details class="check">
<summary>let s = String::from("hi"); let t = s; println!("{s}"); fails, but the same code with let s = 5 works. Why?</summary>
<p>String owns a heap buffer, so let t = s moves ownership and s becomes unusable. i32 implements Copy because it owns nothing, so the assignment copies it and both stay valid.</p>
</details>

<details class="check">
<summary>Why does Rust reject holding let first = &amp;v[0] while calling v.push(1)?</summary>
<p>push may reallocate the vector's buffer, which would leave first pointing at freed memory. A shared borrow is alive, so a mutable borrow (which push needs) is not allowed until first's last use.</p>
</details>

<details class="check">
<summary>You add a Refunded variant to the Order enum. What does the compiler do?</summary>
<p>It reports every match on Order that doesn't handle Refunded (unless it has a catch-all arm), so you can't forget to update the code that depends on the list of states.</p>
</details>

<details class="check">
<summary>When would you choose Vec&lt;Box&lt;dyn Shape&gt;&gt; over a generic function with T: Shape?</summary>
<p>When one collection must hold different concrete types at the same time. Generics need one concrete type per use and are resolved at compile time; trait objects allow mixing types at the cost of a dynamic call.</p>
</details>
