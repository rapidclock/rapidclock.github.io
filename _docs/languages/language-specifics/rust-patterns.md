---
title: "Rust Patterns: Let the Compiler Do the Checking"
description: Patterns that turn runtime bugs into compile errors in Rust. Newtypes, parse don't validate with TryFrom, builders, typestate, borrowed inputs with owned outputs and Cow, RAII guards, extension traits, and returning iterators.
permalink: /languages/language-specifics/rust-patterns/
level: Advanced
time: 40 min
prereqs:
  - /languages/language-features/rust/
next:
  - /languages/frameworks/rust/anyhow-thiserror/
  - /languages/frameworks/rust/serde-serde-json/
---

## Why it matters

Rust's type system can do much more than stop memory bugs. Used well, it can make whole categories of **logic** bugs impossible: mixing up a user ID with an order ID, using an email address nobody validated, sending a request before setting the URL, forgetting to release a lock. The patterns on this page are how experienced Rust developers do that. Each one moves a check from "remember to do it at run time" to "the code doesn't compile if you forget".

They also answer the everyday API design questions: should this function take `String` or `&str`? How do I construct a struct with twelve optional fields? How do I return "a bunch of items" without allocating a `Vec`?

## The mental model

The guiding idea is **make invalid states unrepresentable**. If a value of a type exists, it should already be valid; if an operation isn't allowed in some state, the method shouldn't exist in that state. Then the compiler enforces your rules everywhere the type is used, including in code written by someone who never read your documentation.

The second idea is **be generous in what you accept and precise in what you return**: take borrowed, general inputs (`&str`, `impl AsRef<Path>`, `impl IntoIterator`) and return owned, concrete or clearly bounded outputs. Callers then pass whatever they have without converting, and know exactly what they get back.

## Newtypes: distinct types for distinct meanings

**The problem.** `fn transfer(from: u64, to: u64, amount: u64)` compiles happily when someone passes the arguments in the wrong order. Every ID, amount and timestamp is "just a number".

**The pattern.** Wrap each meaning in its own single-field struct. It costs nothing at run time (the wrapper compiles away), but the compiler now refuses to mix them. You control which operations exist: an `Amount` can be added to another `Amount`, but not to a `UserId`.

```rust
use std::fmt;
use std::ops::Add;

#[derive(Debug, Clone, Copy, PartialEq, Eq, Hash)]
struct UserId(u64);

#[derive(Debug, Clone, Copy, PartialEq, Eq, PartialOrd, Ord)]
struct Cents(u64);

impl Add for Cents {
    type Output = Cents;
    fn add(self, other: Cents) -> Cents {
        Cents(self.0 + other.0)
    }
}

impl fmt::Display for Cents {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        write!(f, "${}.{:02}", self.0 / 100, self.0 % 100)
    }
}

fn transfer(from: UserId, to: UserId, amount: Cents) -> String {
    format!("move {amount} from user {} to user {}", from.0, to.0)
}

fn main() {
    let ada = UserId(7);
    let grace = UserId(42);
    let total = Cents(1999) + Cents(501);
    println!("{}", transfer(ada, grace, total)); // move $25.00 from user 7 to user 42
    // transfer(total, ada, grace);   // error[E0308]: mismatched types
    // let nonsense = ada + total;    // error[E0369]: cannot add `Cents` to `UserId`
    println!("{}", Cents(5) < Cents(10)); // true
}
```

## Parse, don't validate

**The problem.** A function checks that a string is a valid email, returns `true`, and the caller passes the raw `String` on. Twenty functions later, nobody knows whether that string was ever checked, so it gets checked again, or not at all.

**The pattern.** Turn the check into a conversion that produces a new type. `Email::try_from(raw)` either fails or returns an `Email`, and the only way to get an `Email` is through that check. Every function that takes `Email` can rely on it being valid with no further checks. Implement `TryFrom` (or `FromStr` for `.parse()`) so it fits the standard conversion traits.

```rust
use std::fmt;
use std::str::FromStr;

#[derive(Debug, Clone, PartialEq)]
pub struct Email(String); // the field is private: no way around the check

#[derive(Debug, PartialEq)]
pub enum EmailError {
    Empty,
    MissingAt,
    BadDomain(String),
}

impl fmt::Display for EmailError {
    fn fmt(&self, f: &mut fmt::Formatter) -> fmt::Result {
        match self {
            EmailError::Empty => write!(f, "email is empty"),
            EmailError::MissingAt => write!(f, "email needs exactly one @"),
            EmailError::BadDomain(d) => write!(f, "domain {d:?} has no dot"),
        }
    }
}

impl TryFrom<&str> for Email {
    type Error = EmailError;
    fn try_from(raw: &str) -> Result<Self, Self::Error> {
        let raw = raw.trim();
        if raw.is_empty() {
            return Err(EmailError::Empty);
        }
        let (user, domain) = raw.split_once('@').ok_or(EmailError::MissingAt)?;
        if user.is_empty() || domain.contains('@') {
            return Err(EmailError::MissingAt);
        }
        if !domain.contains('.') {
            return Err(EmailError::BadDomain(domain.to_string()));
        }
        Ok(Email(raw.to_lowercase()))
    }
}

impl FromStr for Email {
    type Err = EmailError;
    fn from_str(s: &str) -> Result<Self, Self::Err> {
        Email::try_from(s)
    }
}

impl Email {
    pub fn domain(&self) -> &str {
        self.0.split_once('@').map(|(_, d)| d).unwrap() // safe: checked on creation
    }
}

// No validation needed here: the type guarantees it.
fn send_welcome(to: &Email) -> String {
    format!("welcome mail to {} (via {})", to.0, to.domain())
}

fn main() {
    for raw in ["  Ada@Example.COM ", "", "no-at-sign", "a@b@c.com", "ada@localhost"] {
        match Email::try_from(raw) {
            Ok(email) => println!("{}", send_welcome(&email)),
            Err(e) => println!("rejected {raw:?}: {e}"),
        }
    }
    // welcome mail to ada@example.com (via example.com)
    // rejected "": email is empty
    // rejected "no-at-sign": email needs exactly one @
    // rejected "a@b@c.com": email needs exactly one @
    // rejected "ada@localhost": domain "localhost" has no dot
    let parsed: Result<Email, _> = "grace@navy.mil".parse();
    println!("{:?}", parsed.map(|e| e.domain().to_string())); // Ok("navy.mil")
}
```

[Serde](/languages/frameworks/rust/serde-serde-json/) can use the same type when deserialising (`#[serde(try_from = "String")]`), so invalid emails are rejected at the moment JSON is parsed.

## Builders for many optional settings

**The problem.** A struct with a few required fields and many optional ones. Rust has no default or keyword arguments, so a constructor with eight parameters is unreadable, and `None, None, Some(30), None` at the call site is worse.

**The pattern.** A builder: a separate struct with a method per setting, each taking and returning `self` so calls chain, and a final `build()` that checks the combination and returns the finished value (or an error). Required values go in the builder's constructor so they can't be forgotten.

```rust
use std::time::Duration;

#[derive(Debug)]
pub struct HttpClient {
    base_url: String,
    timeout: Duration,
    retries: u32,
    user_agent: String,
    headers: Vec<(String, String)>,
}

pub struct HttpClientBuilder {
    base_url: String,
    timeout: Duration,
    retries: u32,
    user_agent: Option<String>,
    headers: Vec<(String, String)>,
}

impl HttpClient {
    pub fn builder(base_url: impl Into<String>) -> HttpClientBuilder {
        HttpClientBuilder {
            base_url: base_url.into(),
            timeout: Duration::from_secs(10),
            retries: 0,
            user_agent: None,
            headers: Vec::new(),
        }
    }
}

impl HttpClientBuilder {
    pub fn timeout(mut self, t: Duration) -> Self {
        self.timeout = t;
        self
    }
    pub fn retries(mut self, n: u32) -> Self {
        self.retries = n;
        self
    }
    pub fn user_agent(mut self, ua: impl Into<String>) -> Self {
        self.user_agent = Some(ua.into());
        self
    }
    pub fn header(mut self, k: &str, v: &str) -> Self {
        self.headers.push((k.into(), v.into()));
        self
    }
    pub fn build(self) -> Result<HttpClient, String> {
        if !self.base_url.starts_with("https://") {
            return Err(format!("base URL must use https: {}", self.base_url));
        }
        if self.retries > 0 && self.timeout > Duration::from_secs(30) {
            return Err("long timeouts with retries can stall callers for minutes".into());
        }
        Ok(HttpClient {
            base_url: self.base_url,
            timeout: self.timeout,
            retries: self.retries,
            user_agent: self.user_agent.unwrap_or_else(|| "my-app/1.0".into()),
            headers: self.headers,
        })
    }
}

fn main() {
    let client = HttpClient::builder("https://api.example.com")
        .timeout(Duration::from_secs(5))
        .retries(2)
        .header("Accept", "application/json")
        .build()
        .unwrap();
    println!("{} {:?} {} {} {:?}", client.base_url, client.timeout, client.retries, client.user_agent, client.headers);
    // https://api.example.com 5s 2 my-app/1.0 [("Accept", "application/json")]

    println!("{:?}", HttpClient::builder("http://insecure").build().unwrap_err());
    // "base URL must use https: http://insecure"
}
```

You've already used this pattern: `reqwest::Client::builder()`, `std::process::Command`, `std::thread::Builder` and `tokio::runtime::Builder` all work this way. Crates such as `bon` or `typed-builder` generate builders from a struct definition.

## Typestate: only the valid next step compiles

**The problem.** An object goes through stages (a draft post is reviewed, then published; a connection is opened, authenticated, then used). Calling a method in the wrong stage is a runtime error: `publish()` on an unreviewed draft, `query()` before `login()`.

**The pattern.** Make each stage a different type. Methods exist only on the stage where they're valid, and each transition consumes the old value and returns the new one. Calling `publish()` on a draft isn't an error you handle; it doesn't compile. A zero-sized marker type parameter keeps the shared fields in one struct.

```rust
use std::marker::PhantomData;

// Marker types: no data, they only name the stage.
struct Draft;
struct InReview;
struct Published;

struct Post<State> {
    title: String,
    body: String,
    approvals: u32,
    _state: PhantomData<State>,
}

impl Post<Draft> {
    fn new(title: &str) -> Self {
        Post { title: title.into(), body: String::new(), approvals: 0, _state: PhantomData }
    }
    fn write(mut self, text: &str) -> Self {
        self.body.push_str(text);
        self
    }
    fn submit(self) -> Post<InReview> {
        Post { title: self.title, body: self.body, approvals: 0, _state: PhantomData }
    }
}

impl Post<InReview> {
    fn approve(mut self) -> Self {
        self.approvals += 1;
        self
    }
    fn reject(self) -> Post<Draft> {
        Post { title: self.title, body: self.body, approvals: 0, _state: PhantomData }
    }
    // Two approvals required: a runtime rule, so this one returns a Result.
    fn publish(self) -> Result<Post<Published>, Post<InReview>> {
        if self.approvals >= 2 {
            Ok(Post { title: self.title, body: self.body, approvals: self.approvals, _state: PhantomData })
        } else {
            Err(self)
        }
    }
}

impl Post<Published> {
    fn url(&self) -> String {
        format!("/posts/{}", self.title.to_lowercase().replace(' ', "-"))
    }
}

fn main() {
    let draft = Post::new("Typestate in Rust").write("Make invalid states unrepresentable.");
    // draft.publish();   // error[E0599]: no method named `publish` found for `Post<Draft>`
    let review = draft.submit().approve();
    let review = match review.publish() {
        Ok(_) => unreachable!(),
        Err(still_in_review) => {
            println!("needs another approval"); // needs another approval
            still_in_review
        }
    };
    let post = review.approve().publish().ok().unwrap();
    println!("{} ({} chars)", post.url(), post.body.len()); // /posts/typestate-in-rust (36 chars)
    // post.write("edit");  // error: no method named `write` found for `Post<Published>`
    let _back_to_draft: Post<Draft> = Post::new("x").submit().reject();
}
```

**Skip it when** states change based on runtime data you only learn later (an order loaded from the database could be in any state). Then an enum with a `match` is the right tool; typestate fits values whose stage is known from the code's structure.

## Borrow in, own out, and Cow when it depends

**The problem.** Should a function take `String` or `&str`? `Vec<T>` or `&[T]`? Take owned values and every caller has to clone; return borrowed values and you tie the result's lifetime to the inputs.

**The pattern.** Accept the most general borrowed form that works: `&str` (accepts `&String` and string literals), `&[T]` (accepts `&Vec<T>` and arrays), `impl AsRef<Path>`. Take ownership only when you store the value; then `impl Into<String>` lets callers pass either kind. Return owned values. When a function **usually** returns its input unchanged but sometimes must modify it, return `Cow<str>` (clone-on-write): borrowed when nothing changed, owned when it did, so the common case allocates nothing.

```rust
use std::borrow::Cow;
use std::path::Path;

// Borrowed input: works with String, &String and &'static str.
fn word_count(text: &str) -> usize {
    text.split_whitespace().count()
}

// Generic borrowed input: &str, String, PathBuf, &Path all work.
fn extension(path: impl AsRef<Path>) -> Option<String> {
    path.as_ref().extension().map(|e| e.to_string_lossy().into_owned())
}

struct Tag {
    name: String, // stored, so owned
}

impl Tag {
    fn new(name: impl Into<String>) -> Self {
        Tag { name: name.into() } // no extra copy if the caller already had a String
    }
}

// Allocates only when there's something to escape.
fn escape_html(input: &str) -> Cow<'_, str> {
    if !input.contains(['<', '>', '&']) {
        return Cow::Borrowed(input);
    }
    let mut out = String::with_capacity(input.len() + 8);
    for c in input.chars() {
        match c {
            '<' => out.push_str("&lt;"),
            '>' => out.push_str("&gt;"),
            '&' => out.push_str("&amp;"),
            _ => out.push(c),
        }
    }
    Cow::Owned(out)
}

fn main() {
    let owned = String::from("borrow in own out");
    println!("{} {}", word_count(&owned), word_count("two words")); // 4 2
    println!("{:?} {:?}", extension("notes.md"), extension(std::path::PathBuf::from("a/b.tar.gz"))); // Some("md") Some("gz")
    let t1 = Tag::new("rust");
    let t2 = Tag::new(String::from("patterns"));
    println!("{} {}", t1.name, t2.name); // rust patterns

    for s in ["plain text", "a < b & c"] {
        match escape_html(s) {
            Cow::Borrowed(b) => println!("borrowed: {b}"),
            Cow::Owned(o) => println!("allocated: {o}"),
        }
    }
    // borrowed: plain text
    // allocated: a &lt; b &amp; c
}
```

## RAII guards: cleanup you can't forget

**The problem.** Code that must undo something on every exit path (restore a setting, release a slot, record a metric, roll back a transaction) is easy to get wrong when there are early returns, `?` and panics.

**The pattern.** Return a guard value whose `Drop` does the cleanup. The guard lives as long as the work, and Rust runs `Drop` when it goes out of scope, however that happens. `MutexGuard` (unlock), `File` (close) and database transactions in sqlx (roll back unless committed) all work this way. A guard can also offer an explicit "success" method that disarms the cleanup.

```rust
use std::cell::RefCell;

struct Inventory {
    reserved: RefCell<Vec<String>>,
}

// Reserves an item; un-reserves it on drop unless commit() was called.
struct Reservation<'a> {
    inv: &'a Inventory,
    item: String,
    committed: bool,
}

impl Inventory {
    fn reserve(&self, item: &str) -> Reservation<'_> {
        self.reserved.borrow_mut().push(item.to_string());
        Reservation { inv: self, item: item.to_string(), committed: false }
    }
}

impl Reservation<'_> {
    fn commit(mut self) {
        self.committed = true; // Drop still runs, but now does nothing
    }
}

impl Drop for Reservation<'_> {
    fn drop(&mut self) {
        if !self.committed {
            self.inv.reserved.borrow_mut().retain(|i| i != &self.item);
            println!("  released {}", self.item);
        }
    }
}

fn checkout(inv: &Inventory, item: &str, card_ok: bool) -> Result<(), String> {
    let r = inv.reserve(item);
    if !card_ok {
        return Err(format!("payment failed for {item}")); // r dropped here: released
    }
    r.commit();
    Ok(())
}

fn main() {
    let inv = Inventory { reserved: RefCell::new(Vec::new()) };
    println!("{:?}", checkout(&inv, "lamp", true)); // Ok(())
    println!("{:?}", checkout(&inv, "desk", false));
    //   released desk
    // Err("payment failed for desk")
    println!("{:?}", inv.reserved.borrow()); // ["lamp"]
}
```

## Extension traits and returning iterators

**The problem.** You want a convenient method on a type you don't own (`str`, `Vec`, a type from another crate), and you want a function to produce a sequence without forcing an allocation on every caller.

**The pattern.** Define a trait with the methods you want and implement it for the foreign type; importing the trait brings the methods into scope (that's how `itertools` adds methods to every iterator). To return a sequence, return `impl Iterator<Item = T>` instead of `Vec<T>`: callers can stop early, chain more adapters, or `collect()` into whatever container they like.

```rust
trait StrExt {
    fn truncate_words(&self, max: usize) -> String;
    fn is_blank(&self) -> bool;
}

impl StrExt for str {
    fn truncate_words(&self, max: usize) -> String {
        let words: Vec<&str> = self.split_whitespace().collect();
        if words.len() <= max {
            words.join(" ")
        } else {
            format!("{}…", words[..max].join(" "))
        }
    }
    fn is_blank(&self) -> bool {
        self.trim().is_empty()
    }
}

// Lazily yields the non-comment, non-blank lines, trimmed.
fn config_lines(text: &str) -> impl Iterator<Item = &str> + '_ {
    text.lines()
        .map(str::trim)
        .filter(|l| !l.is_empty() && !l.starts_with('#'))
}

// An endless sequence is fine: the caller decides how much to take.
fn powers_of(base: u64) -> impl Iterator<Item = u64> {
    std::iter::successors(Some(1u64), move |&x| x.checked_mul(base))
}

fn main() {
    println!("{}", "the quick brown fox jumps".truncate_words(3)); // the quick brown…
    println!("{} {}", "   ".is_blank(), "x".is_blank()); // true false

    let cfg = "# server\nport = 80\n\n  host = a  \n# end";
    println!("{:?}", config_lines(cfg).collect::<Vec<_>>()); // ["port = 80", "host = a"]
    println!("{:?}", config_lines(cfg).next()); // Some("port = 80")  (stops after the first)

    println!("{:?}", powers_of(10).take(4).collect::<Vec<_>>()); // [1, 10, 100, 1000]
    println!("{}", powers_of(2).count()); // 64  (stops before u64 overflows)
}
```

## Mistakes that bite

- **Public newtype fields.** `pub struct Email(pub String)` lets anyone construct an unchecked `Email`. Keep the field private and expose only checked constructors and read-only accessors.
- **Typestate for everything.** Every state becomes a type and every transition a method; APIs get rigid and error messages long. Use it where the order of steps is fixed by the code, and enums where it depends on data.
- **Builders that can't fail but should.** A `build()` that returns the struct directly can't reject invalid combinations. If any combination is invalid, return a `Result`.
- **Taking `String` when `&str` would do.** It forces callers to allocate. Take `&str` unless you store the value, and then consider `impl Into<String>`.
- **Returning references to fresh data.** A function can't return `&str` pointing into a `String` it created; that `String` is dropped at the end of the function. Return `String`, or `Cow` if you sometimes can borrow.
- **Guards dropped too early.** `let _ = lock.lock();` drops the guard immediately (the `_` pattern doesn't bind). Use a named binding like `let _guard = ...` to keep it alive for the scope.
- **Panicking in `Drop`.** A panic during unwinding aborts the process. Keep `Drop` simple and infallible; offer an explicit `close()` that returns a `Result` when cleanup can fail.

## Check yourself

<details class="check">
<summary>Why does making Email's field private matter for the parse, don't validate pattern?</summary>
<p>With a private field, the only way to create an Email from outside the module is through TryFrom/FromStr, which validates. If the field were public, anyone could write Email(anything) and the guarantee would be gone.</p>
</details>

<details class="check">
<summary>In the typestate example, what happens if code calls publish() on a Post&lt;Draft&gt;?</summary>
<p>It doesn't compile: publish is only defined in impl Post&lt;InReview&gt;. The compiler reports that no method named publish exists for Post&lt;Draft&gt;.</p>
</details>

<details class="check">
<summary>escape_html returns Cow&lt;str&gt;. What does that save compared with always returning String?</summary>
<p>For inputs with nothing to escape, which is most text, it returns the input borrowed and allocates nothing. Only inputs that change get a new String.</p>
</details>

<details class="check">
<summary>let _ = mutex.lock().unwrap(); followed by code that touches the shared data. What's wrong?</summary>
<p>The _ pattern doesn't bind, so the MutexGuard is dropped at the end of that statement and the lock is released immediately. The following code runs without holding the lock. Bind it to a name like _guard.</p>
</details>
