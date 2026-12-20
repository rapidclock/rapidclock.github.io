---
title: "Syntax Side by Side: Python, Rust and Go"
description: The everyday building blocks of Python, Rust and Go next to each other. How each language runs your code, variables and types, strings, conditions and loops, functions, structs and classes, missing values, errors and modules.
level: Beginner
time: 40 min
next:
  - /languages/arrays/
  - /languages/language-features/python/
  - /languages/language-features/rust/
  - /languages/language-features/go/
---

## Why it matters

Most of this site shows every example in Python, Rust and Go. You don't need to know all three to follow along, but you do need to be able to **read** all three, and they look more different than they are. Every program needs the same handful of things: values with names, decisions, repetition, functions, a way to group data, a way to say "nothing here", and a way to report failure. This page puts those building blocks side by side, so that when you meet `Option<T>` or `if err != nil` later, you already know which familiar idea it is.

Each example is a complete program you can run. Pick a tab to see one language; the explanation above each block says what differs.

## The mental model

### Step 1: How your code runs

**Python** is interpreted. `python3 app.py` reads your source, compiles it to bytecode on the fly, and runs it. You find out about most mistakes when the line runs, not before. Start-up is instant; raw speed is modest.

**Rust** and **Go** are compiled. `cargo build` or `go build` turns the whole program into a native executable before anything runs, and the compiler rejects many mistakes (wrong types, missing cases, misuse of memory) up front. Go's compiler is famously fast and its rules are simple. Rust's compiler checks much more and takes longer, and in exchange catches whole classes of bugs.

### Step 2: Where types are checked

Python is **dynamically typed**: a variable can hold any kind of value, and types are checked when operations run. Type hints (`def f(x: int) -> str`) document intent and let tools like mypy check them, but Python itself ignores them.

Rust and Go are **statically typed**: every variable has one type, fixed at compile time. Both infer types for local variables (`let x = 5`, `x := 5`), so you write fewer of them than you might expect.

### Step 3: What a variable holds

This is the difference that causes the most confusion when you move between the languages.

- A **Python** variable is a name that **refers to** an object. `b = a` makes a second name for the same object.
- A **Rust** variable **owns** its value. `let b = a` **moves** the value into `b` (for types like `Vec` and `String`), and `a` can't be used any more. To share without moving, you **borrow** with `&a`.
- A **Go** variable **holds** its value. `b := a` **copies** it. Structs and arrays are copied whole; maps, slices and channels are small headers that point at shared data, so copying them shares the contents. Pointers (`&a`) share explicitly.

The visual below steps through each case.

### Step 4: How failure is reported

Python **raises exceptions**, which unwind the call stack until something catches them. Rust returns a **`Result`** value that is either `Ok(value)` or `Err(error)`, and the compiler makes you deal with it. Go returns an **`error`** as an extra return value, and you check it with `if err != nil`.

## Try it yourself

Pick an example and step through it. Variables are on the left, grouped by stack frame; objects that live on the heap are on the right. Watch which arrows move when a line runs.

{% include viz.html type="memory-model" %}

## A first program

Python runs the file top to bottom; the `if __name__ == "__main__":` guard marks the code to run when the file is executed directly (rather than imported). Rust and Go always start at a function called `main`. Go also needs a `package main` line and imports for anything it uses, including printing.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
# Run with: python3 hello.py
import sys


def greet(name: str) -> str:
    return f"Hello, {name}!"


if __name__ == "__main__":
    print(greet("world"))          # Hello, world!
    print("Python", sys.version_info.major)  # Python 3
    # A comment runs to the end of the line.
    """A string on its own line is often used as a block comment."""
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
// Run with: cargo run   (or: rustc hello.rs && ./hello)

/// Three slashes make a doc comment, shown by `cargo doc`.
fn greet(name: &str) -> String {
    format!("Hello, {name}!") // no semicolon: this is the return value
}

fn main() {
    println!("{}", greet("world")); // Hello, world!
    /* Block comments
       look like this. */
    println!("Rust edition 2021"); // Rust edition 2021
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Run with: go run hello.go
package main

import "fmt"

// greet returns a greeting. Comments on exported names are their docs.
func greet(name string) string {
	return fmt.Sprintf("Hello, %s!", name)
}

func main() {
	fmt.Println(greet("world")) // Hello, world!
	/* Block comments
	   look like this. */
	fmt.Println("Go") // Go
}
```

</div>
</div>

## Variables, constants and types

Rust variables are immutable unless you write `mut`, which makes it obvious which values change. Go variables are always mutable, and every type has a **zero value** (`0`, `""`, `false`, `nil`) that a variable starts with if you don't assign one. Python has no constants; `UPPER_CASE` names are a convention that says "please don't change this".

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
MAX_USERS = 100          # a constant by convention only

if __name__ == "__main__":
    count = 3            # int, arbitrary precision
    price = 9.99         # float (64-bit)
    name = "Ada"         # str
    active = True        # bool
    count = count + 1    # rebinding is always allowed
    print(count, price, name, active)   # 4 9.99 Ada True
    print(type(count).__name__, type(price).__name__)  # int float

    big = 2 ** 100       # ints never overflow
    print(big)           # 1267650600228229401496703205376
    print(7 / 2, 7 // 2, 7 % 2)   # 3.5 3 1
    print(int("42") + 1, str(42) + "!", float("2.5"))  # 43 42! 2.5
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
const MAX_USERS: u32 = 100; // constants need a type

fn main() {
    let mut count = 3; // i32 by default; `mut` allows changes
    let price = 9.99; // f64
    let name = "Ada"; // &str, a borrowed string slice
    let active = true; // bool
    count += 1;
    println!("{count} {price} {name} {active}"); // 4 9.99 Ada true

    let small: u8 = 255; // explicit type: unsigned 8-bit
    println!("{:?}", small.checked_add(1)); // None (would overflow)
    println!("{} {} {}", 7 / 2, 7 % 2, 7.0 / 2.0); // 3 1 3.5

    let parsed: i32 = "42".parse().unwrap(); // parse can fail; unwrap panics if so
    println!("{} {}", parsed + 1, MAX_USERS); // 43 100

    let x = 5;
    let x = x * 2; // shadowing: a new variable with the same name
    println!("{x}"); // 10
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strconv"
)

const MaxUsers = 100 // untyped constant

func main() {
	count := 3 // int; := declares and infers
	price := 9.99
	name := "Ada"
	active := true
	count++
	fmt.Println(count, price, name, active) // 4 9.99 Ada true

	var total int                       // zero value: 0
	var label string                    // zero value: ""
	fmt.Printf("%d %q\n", total, label) // 0 ""

	var small uint8 = 255
	small++                        // wraps around silently
	fmt.Println(small)             // 0
	fmt.Println(7/2, 7%2, 7.0/2.0) // 3 1 3.5

	n, err := strconv.Atoi("42")    // conversions return an error too
	fmt.Println(n+1, err, MaxUsers) // 43 <nil> 100
}
```

</div>
</div>

## Strings and formatting

All three store text as UTF-8 under the hood, but they disagree on what `len` counts. Python counts **characters** (code points). Rust and Go count **bytes**, so `"héllo"` has length 6 there. Python strings are immutable, as are Go strings; Rust has two types, `&str` (a borrowed view) and `String` (an owned, growable buffer).

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
if __name__ == "__main__":
    word = "héllo"
    print(len(word), word.upper(), word[1], word[1:3])   # 5 HÉLLO é él
    print(len(word.encode("utf-8")))                     # 6 bytes

    name, score = "Ada", 93.456
    print(f"{name} scored {score:.1f}")         # Ada scored 93.5
    print(f"[{name:>6}] [{name:<6}] [{7:03d}]")  # [   Ada] [Ada   ] [007]

    csv = " a, b ,c "
    parts = [p.strip() for p in csv.split(",")]
    print(parts, "-".join(parts))               # ['a', 'b', 'c'] a-b-c
    print("llo" in word, word.startswith("hé"), word.replace("l", "L"))  # True True héLLo

    # Building a big string: collect pieces, join once.
    print(", ".join(str(n) for n in range(5)))  # 0, 1, 2, 3, 4
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn main() {
    let word = "héllo";
    println!("{} {}", word.len(), word.chars().count()); // 6 5
    println!("{}", word.to_uppercase()); // HÉLLO
    println!("{:?}", word.chars().nth(1)); // Some('é')
    // &word[1..3] is a byte range: it is "é" here, and slicing
    // through the middle of a character would panic.
    println!("{}", &word[1..3]); // é

    let (name, score) = ("Ada", 93.456);
    println!("{name} scored {score:.1}"); // Ada scored 93.5
    println!("[{name:>6}] [{name:<6}] [{:03}]", 7); // [   Ada] [Ada   ] [007]

    let parts: Vec<&str> = " a, b ,c ".split(',').map(|p| p.trim()).collect();
    println!("{:?} {}", parts, parts.join("-")); // ["a", "b", "c"] a-b-c
    println!("{} {}", word.contains("llo"), word.replace('l', "L")); // true héLLo

    let mut s = String::new(); // owned and growable
    for n in 0..5 {
        if !s.is_empty() {
            s.push_str(", ");
        }
        s.push_str(&n.to_string());
    }
    println!("{s}"); // 0, 1, 2, 3, 4
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strings"
	"unicode/utf8"
)

func main() {
	word := "héllo"
	fmt.Println(len(word), utf8.RuneCountInString(word)) // 6 5
	fmt.Println(strings.ToUpper(word))                   // HÉLLO
	fmt.Println(string([]rune(word)[1]))                 // é
	fmt.Println(word[1], word[1:3])                      // 195 é  (a byte, then a byte range)

	name, score := "Ada", 93.456
	fmt.Printf("%s scored %.1f\n", name, score)        // Ada scored 93.5
	fmt.Printf("[%6s] [%-6s] [%03d]\n", name, name, 7) // [   Ada] [Ada   ] [007]

	var parts []string
	for _, p := range strings.Split(" a, b ,c ", ",") {
		parts = append(parts, strings.TrimSpace(p))
	}
	fmt.Println(parts, strings.Join(parts, "-"))                                   // [a b c] a-b-c
	fmt.Println(strings.Contains(word, "llo"), strings.ReplaceAll(word, "l", "L")) // true héLLo

	var b strings.Builder // efficient for many appends
	for n := 0; n < 5; n++ {
		if n > 0 {
			b.WriteString(", ")
		}
		fmt.Fprintf(&b, "%d", n)
	}
	fmt.Println(b.String()) // 0, 1, 2, 3, 4
}
```

</div>
</div>

## Conditions and loops

Python uses indentation for blocks; Rust and Go use braces and don't need parentheses around conditions. In Rust, `if` and `match` are **expressions** that produce a value, and `match` must cover every case. Go has only one loop keyword, `for`, which also does the job of `while`.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def grade(score: int) -> str:
    if score >= 90:
        return "A"
    elif score >= 75:
        return "B"
    else:
        return "C"


def describe(command: str) -> str:
    match command.split():
        case ["go", direction]:
            return f"moving {direction}"
        case ["quit" | "exit"]:
            return "bye"
        case _:
            return "unknown"


if __name__ == "__main__":
    print([grade(s) for s in (95, 80, 40)])        # ['A', 'B', 'C']
    print(describe("go north"), describe("exit"))  # moving north bye
    label = "even" if 4 % 2 == 0 else "odd"        # conditional expression
    print(label)                                   # even

    for i in range(3):
        print(i, end=" ")                          # 0 1 2
    print()
    for i, fruit in enumerate(["fig", "kiwi"]):
        print(i, fruit, end="; ")                  # 0 fig; 1 kiwi;
    print()
    n = 10
    while n > 1:
        n //= 2
    print(n)                                       # 1
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn grade(score: u32) -> char {
    if score >= 90 {
        'A'
    } else if score >= 75 {
        'B'
    } else {
        'C'
    }
}

fn describe(command: &str) -> String {
    let words: Vec<&str> = command.split_whitespace().collect();
    match words.as_slice() {
        ["go", direction] => format!("moving {direction}"),
        ["quit"] | ["exit"] => "bye".to_string(),
        _ => "unknown".to_string(),
    }
}

fn main() {
    let grades: Vec<char> = [95, 80, 40].iter().map(|&s| grade(s)).collect();
    println!("{:?}", grades); // ['A', 'B', 'C']
    println!("{} {}", describe("go north"), describe("exit")); // moving north bye
    let label = if 4 % 2 == 0 { "even" } else { "odd" }; // if is an expression
    println!("{label}"); // even

    for i in 0..3 {
        print!("{i} "); // 0 1 2
    }
    println!();
    for (i, fruit) in ["fig", "kiwi"].iter().enumerate() {
        print!("{i} {fruit}; "); // 0 fig; 1 kiwi;
    }
    println!();
    let mut n = 10;
    while n > 1 {
        n /= 2;
    }
    println!("{n}"); // 1
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strings"
)

func grade(score int) string {
	switch {
	case score >= 90:
		return "A"
	case score >= 75:
		return "B"
	default:
		return "C"
	}
}

func describe(command string) string {
	words := strings.Fields(command)
	switch {
	case len(words) == 2 && words[0] == "go":
		return "moving " + words[1]
	case len(words) == 1 && (words[0] == "quit" || words[0] == "exit"):
		return "bye"
	}
	return "unknown"
}

func main() {
	fmt.Println(grade(95), grade(80), grade(40))        // A B C
	fmt.Println(describe("go north"), describe("exit")) // moving north bye

	label := "odd" // no conditional expression in Go
	if 4%2 == 0 {
		label = "even"
	}
	fmt.Println(label) // even

	for i := 0; i < 3; i++ {
		fmt.Print(i, " ") // 0 1 2
	}
	fmt.Println()
	for i, fruit := range []string{"fig", "kiwi"} {
		fmt.Print(i, " ", fruit, "; ") // 0 fig; 1 kiwi;
	}
	fmt.Println()
	n := 10
	for n > 1 { // Go's "while"
		n /= 2
	}
	fmt.Println(n) // 1
}
```

</div>
</div>

## Functions and closures

All three have first-class functions: you can store them in variables, pass them around and return them. A **closure** is a function that captures variables from where it was defined. Python has default and keyword arguments; Rust and Go don't, and use separate functions, option structs or builders instead. Go and Python can return several values; Rust returns a tuple.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Callable


def divide(a: int, b: int) -> tuple[int, int]:
    return a // b, a % b              # returns a tuple


def connect(host: str, port: int = 443, *, timeout: float = 5.0) -> str:
    return f"{host}:{port} (timeout {timeout}s)"


def make_counter() -> Callable[[], int]:
    count = 0

    def next_value() -> int:
        nonlocal count                # assign to the captured variable
        count += 1
        return count

    return next_value


if __name__ == "__main__":
    q, r = divide(17, 5)
    print(q, r)                                   # 3 2
    print(connect("example.com"))                 # example.com:443 (timeout 5.0s)
    print(connect("db", 5432, timeout=1))         # db:5432 (timeout 1s)
    counter = make_counter()
    print(counter(), counter(), counter())        # 1 2 3
    double = lambda x: x * 2
    print(list(map(double, [1, 2, 3])))           # [2, 4, 6]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn divide(a: i32, b: i32) -> (i32, i32) {
    (a / b, a % b)
}

fn connect(host: &str, port: Option<u16>) -> String {
    format!("{host}:{}", port.unwrap_or(443)) // no default arguments
}

// Returns a closure that owns its counter (`move`).
fn make_counter() -> impl FnMut() -> u32 {
    let mut count = 0;
    move || {
        count += 1;
        count
    }
}

fn apply(f: impl Fn(i32) -> i32, values: &[i32]) -> Vec<i32> {
    values.iter().map(|&v| f(v)).collect()
}

fn main() {
    let (q, r) = divide(17, 5);
    println!("{q} {r}"); // 3 2
    println!("{}", connect("example.com", None)); // example.com:443
    println!("{}", connect("db", Some(5432))); // db:5432
    let mut counter = make_counter();
    println!("{} {} {}", counter(), counter(), counter()); // 1 2 3
    let double = |x| x * 2;
    println!("{:?}", apply(double, &[1, 2, 3])); // [2, 4, 6]
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func divide(a, b int) (int, int) {
	return a / b, a % b
}

// Variadic: any number of ints, received as a slice.
func sum(nums ...int) int {
	total := 0
	for _, n := range nums {
		total += n
	}
	return total
}

func makeCounter() func() int {
	count := 0
	return func() int {
		count++ // closures capture variables by reference
		return count
	}
}

func apply(f func(int) int, values []int) []int {
	out := make([]int, 0, len(values))
	for _, v := range values {
		out = append(out, f(v))
	}
	return out
}

func main() {
	q, r := divide(17, 5)
	fmt.Println(q, r)            // 3 2
	fmt.Println(sum(1, 2, 3, 4)) // 10
	counter := makeCounter()
	fmt.Println(counter(), counter(), counter()) // 1 2 3
	double := func(x int) int { return x * 2 }
	fmt.Println(apply(double, []int{1, 2, 3})) // [2 4 6]
}
```

</div>
</div>

## Structs, classes and methods

Python groups data and behaviour in **classes**; `@dataclass` writes the boring parts (constructor, printing, equality) for you. Rust and Go use **structs** for data and attach methods separately (`impl` blocks in Rust, receiver functions in Go). Neither has inheritance: shared behaviour comes from traits (Rust) and interfaces (Go), which the next section's pages cover in depth.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass, field


@dataclass
class Account:
    owner: str
    balance: int = 0
    history: list[int] = field(default_factory=list)

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self.balance += amount
        self.history.append(amount)

    @property
    def is_empty(self) -> bool:
        return self.balance == 0


if __name__ == "__main__":
    acct = Account("Ada")
    print(acct.is_empty)            # True
    acct.deposit(50)
    acct.deposit(25)
    print(acct)                     # Account(owner='Ada', balance=75, history=[50, 25])
    print(acct == Account("Ada", 75, [50, 25]))  # True
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Debug, PartialEq)]
struct Account {
    owner: String,
    balance: i64,
    history: Vec<i64>,
}

impl Account {
    // An associated function: called as Account::new, like a constructor.
    fn new(owner: &str) -> Self {
        Account { owner: owner.to_string(), balance: 0, history: Vec::new() }
    }

    // &mut self: this method changes the account.
    fn deposit(&mut self, amount: i64) -> Result<(), String> {
        if amount <= 0 {
            return Err("deposit must be positive".to_string());
        }
        self.balance += amount;
        self.history.push(amount);
        Ok(())
    }

    // &self: read-only access.
    fn is_empty(&self) -> bool {
        self.balance == 0
    }
}

fn main() {
    let mut acct = Account::new("Ada");
    println!("{}", acct.is_empty()); // true
    acct.deposit(50).unwrap();
    acct.deposit(25).unwrap();
    println!("{:?}", acct); // Account { owner: "Ada", balance: 75, history: [50, 25] }
    let same = Account { owner: "Ada".into(), balance: 75, history: vec![50, 25] };
    println!("{}", acct == same); // true
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"errors"
	"fmt"
)

type Account struct {
	Owner   string // capitalised fields are visible to other packages
	Balance int
	History []int
}

// NewAccount is the usual constructor convention.
func NewAccount(owner string) *Account {
	return &Account{Owner: owner}
}

// A pointer receiver: the method can change the account.
func (a *Account) Deposit(amount int) error {
	if amount <= 0 {
		return errors.New("deposit must be positive")
	}
	a.Balance += amount
	a.History = append(a.History, amount)
	return nil
}

// A value receiver: works on a copy, fine for reading.
func (a Account) IsEmpty() bool {
	return a.Balance == 0
}

func main() {
	acct := NewAccount("Ada")
	fmt.Println(acct.IsEmpty()) // true
	_ = acct.Deposit(50)
	_ = acct.Deposit(25)
	fmt.Printf("%+v\n", *acct) // {Owner:Ada Balance:75 History:[50 25]}
}
```

</div>
</div>

## Missing values

Every program needs to say "there's no value here". Python uses `None`, and any variable can hold it, so forgetting to check is a runtime `AttributeError` or `TypeError`. Rust has no null at all: a value that might be missing has the type `Option<T>`, which is either `Some(value)` or `None`, and the compiler won't let you use it as a plain `T` until you've handled both. Go uses `nil` for pointers, maps, slices, interfaces and channels, and the **comma-ok** idiom to ask whether a lookup found something.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
EMAILS = {"ada": "ada@example.com"}


def find_email(user: str) -> str | None:
    return EMAILS.get(user)             # None if missing


if __name__ == "__main__":
    for user in ("ada", "bob"):
        email = find_email(user)
        if email is None:               # compare to None with `is`
            print(user, "has no email")
        else:
            print(user, email.upper())
    # ada ADA@EXAMPLE.COM
    # bob has no email
    print(find_email("bob") or "n/a")   # n/a
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

fn find_email<'a>(emails: &'a HashMap<&str, &str>, user: &str) -> Option<&'a str> {
    emails.get(user).copied()
}

fn main() {
    let emails = HashMap::from([("ada", "ada@example.com")]);
    for user in ["ada", "bob"] {
        match find_email(&emails, user) {
            Some(email) => println!("{user} {}", email.to_uppercase()),
            None => println!("{user} has no email"),
        }
    }
    // ada ADA@EXAMPLE.COM
    // bob has no email
    println!("{}", find_email(&emails, "bob").unwrap_or("n/a")); // n/a
    if let Some(e) = find_email(&emails, "ada") {
        println!("{} characters", e.len()); // 15 characters
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strings"
)

var emails = map[string]string{"ada": "ada@example.com"}

func findEmail(user string) (string, bool) {
	email, ok := emails[user] // comma-ok: ok is false if missing
	return email, ok
}

func main() {
	for _, user := range []string{"ada", "bob"} {
		if email, ok := findEmail(user); ok {
			fmt.Println(user, strings.ToUpper(email))
		} else {
			fmt.Println(user, "has no email")
		}
	}
	// ada ADA@EXAMPLE.COM
	// bob has no email
	fmt.Printf("%q\n", emails["bob"]) // "" (missing keys give the zero value)

	var p *int // a nil pointer
	if p == nil {
		fmt.Println("no value") // no value
	}
}
```

</div>
</div>

## Errors

The three approaches look different but answer the same questions: how does a function say it failed, how does the caller pass the failure up, and how do you add context on the way. Python raises and catches exceptions. Rust returns `Result`, and the `?` operator returns early with the error. Go returns an `error` value, and `fmt.Errorf("...: %w", err)` wraps it with context.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class ConfigError(Exception):
    pass


def parse_port(text: str) -> int:
    try:
        port = int(text)
    except ValueError as err:
        raise ConfigError(f"port {text!r} is not a number") from err
    if not 0 < port < 65536:
        raise ConfigError(f"port {port} out of range")
    return port


if __name__ == "__main__":
    for text in ("8080", "http", "70000"):
        try:
            print("ok", parse_port(text))
        except ConfigError as err:
            print("error:", err)
        finally:
            pass                       # runs whether or not it failed
    # ok 8080
    # error: port 'http' is not a number
    # error: port 70000 out of range
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::fmt;

#[derive(Debug)]
enum ConfigError {
    NotANumber(String),
    OutOfRange(u32),
}

impl fmt::Display for ConfigError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            ConfigError::NotANumber(t) => write!(f, "port {t:?} is not a number"),
            ConfigError::OutOfRange(p) => write!(f, "port {p} out of range"),
        }
    }
}

fn parse_port(text: &str) -> Result<u16, ConfigError> {
    let port: u32 = text.parse().map_err(|_| ConfigError::NotANumber(text.to_string()))?;
    if port == 0 || port > 65535 {
        return Err(ConfigError::OutOfRange(port));
    }
    Ok(port as u16)
}

fn main() {
    for text in ["8080", "http", "70000"] {
        match parse_port(text) {
            Ok(port) => println!("ok {port}"),
            Err(err) => println!("error: {err}"),
        }
    }
    // ok 8080
    // error: port "http" is not a number
    // error: port 70000 out of range
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"errors"
	"fmt"
	"strconv"
)

var ErrOutOfRange = errors.New("out of range")

func parsePort(text string) (int, error) {
	port, err := strconv.Atoi(text)
	if err != nil {
		return 0, fmt.Errorf("port %q is not a number: %w", text, err)
	}
	if port <= 0 || port > 65535 {
		return 0, fmt.Errorf("port %d: %w", port, ErrOutOfRange)
	}
	return port, nil
}

func main() {
	for _, text := range []string{"8080", "http", "70000"} {
		port, err := parsePort(text)
		if err != nil {
			fmt.Println("error:", err, "| out of range?", errors.Is(err, ErrOutOfRange))
			continue
		}
		fmt.Println("ok", port)
	}
	// ok 8080
	// error: port "http" is not a number: strconv.Atoi: parsing "http": invalid syntax | out of range? false
	// error: port 70000: out of range | out of range? true
}
```

</div>
</div>

## Modules and packages

Code is split into files and grouped into units that can be imported. The rules for what's visible outside a unit differ: Python makes everything importable and uses a leading underscore as a "private" hint; Rust items are private unless marked `pub`; Go exports a name exactly when it starts with a capital letter.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```text
shop/
  pyproject.toml        # project metadata and dependencies
  shop/
    __init__.py         # makes the folder a package
    pricing.py          # def total(items): ...   def _round(x): ...
  app.py                # from shop.pricing import total
```

Install dependencies into a virtual environment (`python3 -m venv .venv`, then `pip install ...` or a tool like `uv`), and import with `import shop.pricing` or `from shop.pricing import total`.

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```text
shop/
  Cargo.toml            # crate name, edition, [dependencies]
  src/
    main.rs             # mod pricing;  use pricing::total;
    pricing.rs          # pub fn total(...) { ... }   fn round(...) { ... }
```

A **crate** is a library or binary; **modules** (`mod`) organise code inside it. Add dependencies with `cargo add serde`, and bring names into scope with `use`.

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```text
shop/
  go.mod                # module example.com/shop, go version, requirements
  main.go               # import "example.com/shop/pricing"; pricing.Total(...)
  pricing/
    pricing.go          # package pricing; func Total(...) ...; func round(...) ...
```

A **module** (`go.mod`) is a versioned set of **packages**; each folder is one package. Add dependencies with `go get`, and refer to imported names with the package prefix (`pricing.Total`).

</div>
</div>

## How the three compare

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Runs by | Interpreter (`python3 app.py`) | Compiled binary (`cargo run`) | Compiled binary (`go run .`) |
| Types | Dynamic, optional hints | Static, inferred | Static, inferred |
| `b = a` on a list | Same object, two names | Moves (`clone()` to copy) | Copies the header, shares the data |
| Mutability | Everything, by default | Immutable unless `mut` | Everything, by default |
| No value | `None` | `Option<T>` | `nil`, zero values, comma-ok |
| Errors | Exceptions | `Result<T, E>` and `?` | `error` return values |
| Memory | Garbage collected | Ownership, freed at end of scope | Garbage collected |
| Concurrency | Threads (GIL), `asyncio`, processes | Threads, async, compile-time race checks | Goroutines and channels |
| Formatting | `f"{x:.2f}"` | `format!("{x:.2}")` | `fmt.Sprintf("%.2f", x)` |
| Package tool | `pip` / `uv`, `pyproject.toml` | `cargo`, `Cargo.toml` | `go` command, `go.mod` |

## Mistakes that bite

- **Expecting `b = a` to copy (Python).** Two names for one list means a change through either is a change to both. Copy explicitly with `list(a)` or `a.copy()`, and `copy.deepcopy` for nested data.
- **Using a value after moving it (Rust).** `let b = a;` and then `a.len()` won't compile. Borrow (`&a`) if you only need to look, `clone()` if you really need two copies.
- **Ignoring Go's error returns.** `n, _ := strconv.Atoi(s)` throws the error away and gives you `0`. Handle it, or at least return it.
- **Counting characters with `len` in Rust and Go.** `len("héllo")` is 6 bytes. Use `.chars().count()` or `utf8.RuneCountInString` for characters, and remember that even those count code points, not what a reader sees as one letter (emoji and accents can be several).
- **Mutable default arguments (Python).** `def f(items=[])` shares one list between every call. Use `None` and create the list inside, or a dataclass with `default_factory`.
- **Integer overflow.** Python ints grow forever. Go ints wrap around silently. Rust panics on overflow in debug builds and wraps in release builds; use `checked_add` and friends when it matters.
- **Comparing with `==` versus `is` (Python).** `is` asks "same object?", `==` asks "equal value?". Use `is` only for `None` (and other singletons).
- **Go's loop variable in old code.** Before Go 1.22, closures in a loop all captured the same variable. Go 1.22 and later give each iteration its own copy, but you'll still see `v := v` workarounds in older code.

## Check yourself

<details class="check">
<summary>In Python, a = [1]; b = a; b.append(2). What is a? What would the same steps do in Go with a slice?</summary>
<p>a is [1, 2]: both names refer to one list. In Go, b := a copies the slice header, so both share the backing array; b = append(b, 2) may write into that shared array but a's length is still 1, so a still prints [1].</p>
</details>

<details class="check">
<summary>Why does Rust make let b = a; println!("{:?}", a) a compile error for a Vec, but not for an i32?</summary>
<p>A Vec owns a heap buffer, so copying it bit for bit would create two owners that both free the buffer. Rust moves it instead. An i32 owns nothing, implements Copy, and is simply copied.</p>
</details>

<details class="check">
<summary>A function might not find a user. How does each language express "no user" in its return type?</summary>
<p>Python: Optional[User] (User | None), checked at runtime. Rust: Option&lt;User&gt;, which must be matched before use. Go: (User, bool) with comma-ok, or a *User that may be nil, or an error such as ErrNotFound.</p>
</details>

<details class="check">
<summary>How do the three languages decide whether a function can be used from another module?</summary>
<p>Python: everything is importable; a leading underscore is a convention for private. Rust: private unless marked pub. Go: exported when the name starts with a capital letter.</p>
</details>
