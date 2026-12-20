---
title: Reqwest
description: Rust's most popular HTTP client. One shared Client with timeouts and default headers, typed JSON in and out, query strings, streaming large bodies, and turning HTTP statuses into errors.
permalink: /languages/frameworks/rust/reqwest/
level: Intermediate
time: 25 min
prereqs:
  - /languages/http-client/
  - /languages/frameworks/rust/tokio/
next:
  - /languages/frameworks/rust/serde-serde-json/
  - /languages/frameworks/rust/anyhow-thiserror/
requires:
  rust: [reqwest+json+query, tokio+full, serde+derive, serde_json, tiny_http]
---

## What it's for

Rust's standard library has no HTTP client. Reqwest fills the gap with a high-level one: connection pooling, TLS, redirects, cookies, compression, proxies, JSON through [serde](/languages/frameworks/rust/serde-serde-json/), and both an async API (on [Tokio](/languages/frameworks/rust/tokio/)) and a blocking one for simple programs. The [HTTP clients guide](/languages/http-client/) covers what every client should do; this page is how to do it well with reqwest.

## The mental model

**The `Client` is the expensive, shareable thing.** It holds the connection pool, TLS configuration, default headers and timeouts. Build one at startup and reuse it everywhere. Cloning it is cheap (it's an `Arc` inside) and every clone shares the same pool. `reqwest::get(url)` is a shortcut that builds a throwaway client, fine in a quick script and wasteful anywhere else.

**A `RequestBuilder` describes one request.** `client.get(url)` starts it; `.query()`, `.header()`, `.json()`, `.bearer_auth()`, `.timeout()` add to it; `.send().await` sends it.

**A `Response` arrives before its body.** `send()` returns as soon as the status and headers are in. Reading the body is a separate step: `.json::<T>()`, `.text()`, `.bytes()`, or chunk by chunk with `.chunk()` for large downloads.

**HTTP errors aren't Rust errors until you say so.** A 404 or 500 is a successful exchange, so `send()` returns `Ok`. Call `.error_for_status()` to turn 4xx and 5xx into an `Err`, or check `.status()` yourself.

**Async by default, blocking on request.** The main API is async. With the `blocking` feature, `reqwest::blocking::Client` offers the same API without `.await`, running a small runtime internally. Don't call the blocking client from inside async code.

## A complete example

A typed API client: one `Client` with a user agent, an `Authorization` default header, connect and total timeouts. It searches with query parameters, decodes JSON into structs, downloads a large body chunk by chunk without holding it all in memory, runs two requests concurrently, and handles a 401. A small server runs in the same program so you can run it offline.

```rust
// Cargo.toml: reqwest = { version = "0.13", features = ["json", "query"] }
//             tokio = { version = "1", features = ["full"] }
//             serde = { version = "1", features = ["derive"] }
//             serde_json = "1", tiny_http = "0.12" (only for the demo server)
use std::thread;
use std::time::Duration;

use reqwest::header::{AUTHORIZATION, HeaderMap, HeaderValue};
use reqwest::{Client, StatusCode};
use serde::Deserialize;

#[derive(Debug, Deserialize)]
struct Repo {
    name: String,
    stars: u32,
}

#[derive(Debug, Deserialize)]
struct SearchResult {
    query_seen: String,
    items: Vec<Repo>,
}

/// One client for the whole program, wrapped with typed methods.
struct ApiClient {
    http: Client,
    base: String,
}

impl ApiClient {
    fn new(base: &str, token: &str) -> Result<Self, reqwest::Error> {
        let mut auth = HeaderValue::from_str(&format!("Bearer {token}")).expect("token is valid header text");
        auth.set_sensitive(true); // keeps it out of Debug output and logs
        let mut headers = HeaderMap::new();
        headers.insert(AUTHORIZATION, auth);
        let http = Client::builder()
            .user_agent("cookbook-example/1.0")
            .default_headers(headers)
            .connect_timeout(Duration::from_secs(2))
            .timeout(Duration::from_secs(10)) // the whole request, body included
            .build()?;
        Ok(Self { http, base: base.to_string() })
    }

    async fn search(&self, text: &str, limit: u32) -> Result<SearchResult, reqwest::Error> {
        self.http
            .get(format!("{}/search", self.base))
            .query(&[("q", text), ("limit", &limit.to_string())]) // encoded for you
            .send()
            .await?
            .error_for_status()? // 4xx and 5xx become Err
            .json()
            .await
    }

    /// Read a large body piece by piece, never holding all of it.
    async fn download_size(&self, path: &str) -> Result<usize, reqwest::Error> {
        let mut resp = self.http.get(format!("{}{path}", self.base)).send().await?.error_for_status()?;
        let mut total = 0;
        while let Some(chunk) = resp.chunk().await? {
            total += chunk.len(); // in real code: write the chunk to a file
        }
        Ok(total)
    }
}

/// A tiny local API to talk to (sync, on its own thread).
fn start_server() -> String {
    use tiny_http::{Header, Response, Server};
    let server = Server::http("127.0.0.1:0").unwrap();
    let addr = server.server_addr().to_ip().unwrap();
    thread::spawn(move || {
        for req in server.incoming_requests() {
            let authorized = req.headers().iter().any(|h| h.field.equiv("Authorization") && h.value.as_str() == "Bearer s3cret");
            let url = req.url().to_string();
            let json = Header::from_bytes("Content-Type", "application/json").unwrap();
            let response = if !authorized {
                Response::from_string(r#"{"error":"bad token"}"#).with_status_code(401).with_header(json)
            } else if url.starts_with("/search") {
                let body = serde_json::json!({
                    "query_seen": url,
                    "items": [{ "name": "tokio", "stars": 28000 }, { "name": "axum", "stars": 21000 }],
                });
                Response::from_string(body.to_string()).with_header(json)
            } else {
                Response::from_data(vec![b'x'; 1_000_000])
            };
            let _ = req.respond(response);
        }
    });
    format!("http://{addr}")
}

#[tokio::main]
async fn main() -> Result<(), reqwest::Error> {
    let base = start_server();
    let api = ApiClient::new(&base, "s3cret")?;

    // Two requests at once on the same client (and connection pool).
    let (found, size) = tokio::join!(api.search("async rust", 2), api.download_size("/big-file"));
    let found = found?;
    println!("server saw: {}", found.query_seen);
    for repo in &found.items {
        println!("found: {} ({} stars)", repo.name, repo.stars);
    }
    println!("downloaded {} bytes", size?);

    let wrong = ApiClient::new(&base, "wrong")?;
    match wrong.search("x", 1).await {
        Err(e) if e.status() == Some(StatusCode::UNAUTHORIZED) => println!("wrong token: HTTP 401"),
        other => println!("unexpected: {other:?}"),
    }
    Ok(())
}
// server saw: /search?q=async+rust&limit=2
// found: tokio (28000 stars)
// found: axum (21000 stars)
// downloaded 1000000 bytes
// wrong token: HTTP 401
```

Notice the query string the server received: the space in "async rust" was encoded for you. Building it by hand with `format!` would have produced a broken URL.

## Mistakes that bite

- **A new `Client` per request.** Each one starts with an empty pool, so every request pays for DNS, TCP and TLS again, and the old pools linger. Build one and share it (clone it into tasks; it's cheap).
- **Assuming the async client has a timeout.** It doesn't, by default: a request can wait forever. Set `.timeout()` (whole request) and `.connect_timeout()` on the builder, or per request. The blocking client defaults to 30 seconds.
- **Forgetting `error_for_status()`.** Without it, `.json::<T>()` on a 500 response tries to parse an HTML error page and fails with a confusing decode error.
- **Reading huge bodies into memory.** `.bytes()` and `.text()` buffer everything. For downloads, loop over `.chunk()` (or `bytes_stream()` with the `stream` feature) and write as you go.
- **Calling the blocking client inside async code.** It panics when it detects a runtime ("Cannot drop a runtime in a context where blocking is not allowed"). Use the async client there, or `spawn_blocking`.
- **Logging requests with credentials.** `Debug` output of a request includes its headers. Mark secret header values with `set_sensitive(true)`, or use `.bearer_auth()`, which does that for you.
- **Expecting a feature that isn't enabled.** In reqwest 0.13, `json`, `query`, `form`, `blocking`, `cookies`, `stream` and others are opt-in features. A "method not found" error for `.json()` or `.query()` usually means a missing feature in `Cargo.toml`.

## When to use it

Use reqwest whenever a Rust program needs to call HTTP APIs: services talking to other services, CLIs that hit a web API, scrapers, webhook senders. With Tokio already in the program (Axum, SQLx, Tonic), it's the natural choice. The blocking API makes it reasonable for scripts and simple tools too, at the cost of pulling in Tokio as a dependency.

## Alternatives

| Option | Choose it when |
| --- | --- |
| `ureq` | A synchronous CLI or tool: small, no async runtime, quick to compile |
| `hyper` (client) | You need low-level control: custom connection handling, your own pooling, a proxy |
| `isahc` | You want libcurl's protocol support and behaviour |
| SDK crates (`aws-sdk-*`, `octocrab`) | The API has an official or well-kept client that already handles auth, retries and pagination |
| `reqwest-middleware` + `reqwest-retry` | You want reqwest plus retries, tracing or caching as composable middleware |

## Check yourself

<details class="check">
<summary>Why is cloning a reqwest::Client cheap, and why does it matter?</summary>
<p>The Client is a handle around shared, reference-counted internals. Clones share one connection pool, so you can give a clone to every task and they all reuse the same open connections.</p>
</details>

<details class="check">
<summary>A request to an API returns 503, and .json::&lt;Data&gt;() fails with "expected value at line 1 column 1". What went wrong?</summary>
<p>The status wasn't checked. The 503 body was an HTML or text error page, not JSON. Call .error_for_status() before decoding, so you get a clear HTTP 503 error instead.</p>
</details>

<details class="check">
<summary>How do you download a 2 GB file with reqwest without using 2 GB of memory?</summary>
<p>Read the response in pieces with resp.chunk().await in a loop (or bytes_stream()), writing each chunk to the file as it arrives, instead of calling .bytes().</p>
</details>
