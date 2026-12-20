---
title: anyhow + thiserror
description: Error handling in real Rust programs. thiserror for precise error types inside libraries, anyhow for easy propagation with context in applications, and how the two fit together so failures read like a story.
permalink: /languages/frameworks/rust/anyhow-thiserror/
level: Intermediate
time: 25 min
prereqs:
  - /languages/language-features/rust/
next:
  - /languages/frameworks/rust/tower-axum/
requires:
  rust: [anyhow, thiserror]
---

## What it's for

Rust functions that can fail return `Result<T, E>`, and `?` passes errors up to the caller. The standard library gives you that machinery but leaves two chores: writing error types (an enum, a `Display` impl, an `Error` impl, `From` conversions) and, at the top of the program, collecting errors of many different types with enough context to understand them.

These two crates take one chore each, and they're designed to be used together:

- **thiserror** writes the boilerplate for your own error types, from a `#[derive(Error)]` and one attribute per variant. Use it where callers need to tell errors apart: libraries, and modules with a clear API.
- **anyhow** gives you one error type, `anyhow::Error`, that can hold any error, plus `.context("...")` to say what you were doing when it happened. Use it in application code, where errors are mostly reported, not matched on.

## The mental model

**An error has a chain of causes.** "Couldn't start the server" was caused by "couldn't load config.toml", which was caused by "line 3: port must be a number". Each layer adds the meaning it knows about, and keeps the lower error as its **source**. The standard `Error::source()` method links the chain; both crates are built around it.

**Libraries describe, applications decide.** A library can't know whether a missing file is fatal for you, so it returns a typed error you can `match` on: `ConfigError::Missing { key }`. The application at the top usually just wants to stop and explain, so it uses `anyhow::Result<()>` and adds context on the way up.

**`?` converts as it propagates.** `?` calls `From::from` on the error. thiserror's `#[from]` writes that `From` impl for you, so an `io::Error` can turn into `ConfigError::Io` automatically. anyhow implements `From` for every error type, so any error turns into `anyhow::Error` with `?`.

**Printing chooses how much of the chain to show.** With anyhow, `{}` prints only the outermost message, `{:#}` prints the whole chain on one line, and `{:?}` (what `main` uses when it returns `Err`) prints the chain as a list, plus a backtrace when `RUST_BACKTRACE=1` is set.

## A complete example

A small config loader written like a library module, with a `thiserror` enum that callers can match on, and an application `main` using `anyhow` that adds context and decides what's fatal.

```rust
// Cargo.toml: anyhow = "1", thiserror = "2"
use std::collections::HashMap;
use std::fs;
use std::path::Path;

use anyhow::{Context, Result};

/// "Library" side: precise, matchable errors.
mod config {
    use super::*;

    #[derive(Debug, thiserror::Error)]
    pub enum ConfigError {
        // #[from] writes `impl From<io::Error> for ConfigError`, so `?` converts automatically.
        #[error("couldn't read the file")]
        Io(#[from] std::io::Error),
        #[error("line {line}: expected `key = value`")]
        Syntax { line: usize },
        #[error("missing required key `{0}`")]
        Missing(&'static str),
        #[error("`{key}` must be a number, got {value:?}")]
        NotANumber { key: &'static str, value: String },
    }

    #[derive(Debug)]
    pub struct Config {
        pub host: String,
        pub port: u16,
    }

    pub fn load(path: &Path) -> Result<Config, ConfigError> {
        let text = fs::read_to_string(path)?; // io::Error → ConfigError::Io
        let mut values = HashMap::new();
        for (i, line) in text.lines().enumerate() {
            let line = line.trim();
            if line.is_empty() || line.starts_with('#') {
                continue;
            }
            let (k, v) = line.split_once('=').ok_or(ConfigError::Syntax { line: i + 1 })?;
            values.insert(k.trim().to_string(), v.trim().to_string());
        }
        let get = |key: &'static str| values.get(key).cloned().ok_or(ConfigError::Missing(key));
        let port = get("port")?;
        Ok(Config {
            host: get("host")?,
            port: port.parse().map_err(|_| ConfigError::NotANumber { key: "port", value: port })?,
        })
    }
}

/// "Application" side: anyhow, context, and deciding what to do.
fn start(path: &Path) -> Result<String> {
    let cfg = config::load(path).with_context(|| format!("loading {}", path.display()))?;
    Ok(format!("listening on {}:{}", cfg.host, cfg.port))
}

fn main() -> Result<()> {
    let dir = std::env::temp_dir().join("anyhow-example");
    fs::create_dir_all(&dir)?;
    let cases = [
        ("good.conf", Some("host = 127.0.0.1\nport = 8080\n")),
        ("bad-port.conf", Some("host = localhost\nport = eighty\n")),
        ("no-host.conf", Some("port = 80\n")),
        ("syntax.conf", Some("host = a\nport 80\n")),
        ("missing.conf", None),
    ];
    for (name, contents) in cases {
        let path = dir.join(name);
        match contents {
            Some(text) => fs::write(&path, text)?,
            None => {
                let _ = fs::remove_file(&path);
            }
        }
        match start(&path) {
            Ok(msg) => println!("{name}: {msg}"),
            // {:#} prints the whole chain on one line, outermost first.
            Err(e) => {
                let shown = format!("{e:#}").replace(&dir.display().to_string(), "$DIR");
                println!("{name}: error: {shown}");
                // The typed error is still inside: callers can match on it.
                if let Some(config::ConfigError::Missing(key)) = e.downcast_ref() {
                    println!("  hint: add `{key} = ...` to the file");
                }
            }
        }
    }
    Ok(())
}
// good.conf: listening on 127.0.0.1:8080
// bad-port.conf: error: loading $DIR/bad-port.conf: `port` must be a number, got "eighty"
// no-host.conf: error: loading $DIR/no-host.conf: missing required key `host`
//   hint: add `host = ...` to the file
// syntax.conf: error: loading $DIR/syntax.conf: line 2: expected `key = value`
// missing.conf: error: loading $DIR/missing.conf: couldn't read the file: No such file or directory (os error 2)
```

Read the last line from left to right: what the application was doing, what the library failed at, and the operating system's underlying reason. Each layer contributed only what it knew. (The program replaces the temporary directory's path with `$DIR` so the output is the same on every machine.)

## Mistakes that bite

- **Using anyhow in a library's public API.** Callers get an opaque `anyhow::Error` and can't match on what went wrong without downcasting to types you never documented. Return a `thiserror` enum from public functions; keep anyhow for binaries, tests and internal glue.
- **Repeating the source in the message.** `#[error("couldn't read config: {0}")] Io(#[from] io::Error)` prints the io error twice when the chain is shown with `{:#}`: once in your message and again as the source. Either put the source in the message or mark it as a source, not both.
- **Context that says nothing.** `.context("error")` or `.context("failed")` adds a layer with no information. Say what was being attempted, with the specifics: `with_context(|| format!("loading {}", path.display()))`.
- **`.context(format!(...))` on a hot path.** The string is built even when there's no error. `with_context(|| ...)` builds it only on failure.
- **`unwrap()` and `expect()` as error handling.** They turn a recoverable failure into a crash. Keep them for "this can't happen" invariants and for tests, and say why in the `expect` message.
- **Printing with `{}` and losing the cause.** `println!("{e}")` on an anyhow error shows only the outermost context, like "loading config.toml", without the reason. Use `{:#}` or `{:?}` when reporting.
- **One giant error enum for the whole crate.** Every function then appears able to fail in every way. Smaller enums per module or operation document what can actually go wrong.

## When to use it

Use both in almost every non-trivial Rust project: thiserror for the error types of libraries and well-defined modules, anyhow in `main`, command handlers, scripts and tests. In web services, a common pattern is thiserror types in the domain code, an error type that implements Axum's `IntoResponse` at the HTTP boundary (see [Tower + Axum](/languages/frameworks/rust/tower-axum/)), and anyhow for startup and background jobs.

## Alternatives

| Option | Choose it when |
| --- | --- |
| Hand-written error types | No dependencies allowed, or very few variants; thiserror only generates this code |
| `eyre` / `color-eyre` | You want anyhow's model with customisable, colourful reports and span traces for CLIs |
| `snafu` | You want context selectors that attach structured context to each error variant |
| `miette` | Errors that point at a location in source text (compilers, config validators), with fancy diagnostics |
| `Box<dyn Error + Send + Sync>` | Quick prototypes; anyhow is the same idea with context and nicer printing |

## Check yourself

<details class="check">
<summary>A library function returns anyhow::Result. What does that make harder for its callers?</summary>
<p>Telling errors apart. They can't match on variants; they have to guess which concrete types might be inside and downcast. A thiserror enum documents every failure case and lets callers handle each one.</p>
</details>

<details class="check">
<summary>What does #[from] on a thiserror variant do?</summary>
<p>It generates a From implementation from the wrapped error type into your enum, and marks the wrapped error as the source. That lets ? convert, say, an io::Error into ConfigError::Io automatically.</p>
</details>

<details class="check">
<summary>What's the difference between printing an anyhow::Error with {} and with {:#}?</summary>
<p>{} prints only the outermost message (the last context added). {:#} prints the whole chain, outermost first, separated by colons. {:?} prints the chain as a multi-line list, plus a backtrace if enabled.</p>
</details>
