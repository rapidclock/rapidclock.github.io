---
title: Tower + Axum
description: Building HTTP services in Rust with Axum, and the Tower middleware model underneath it. Routers, extractors, shared state, errors as responses, middleware layers, and testing a whole app without opening a port.
permalink: /languages/frameworks/rust/tower-axum/
level: Advanced
time: 30 min
prereqs:
  - /languages/frameworks/rust/tokio/
  - /languages/frameworks/rust/serde-serde-json/
next:
  - /languages/frameworks/rust/anyhow-thiserror/
requires:
  rust: [axum, tokio+full, tower+util, serde+derive, serde_json]
---

## What it's for

Axum is a web framework: it turns HTTP requests into calls to your Rust functions and their return values back into responses. It's built by the Tokio team on top of Hyper (the HTTP implementation) and **Tower**, a small library that defines what a "service" is. That foundation is the reason to learn both together: every Axum route, handler and middleware is a Tower service, so timeouts, rate limits, tracing and compression from the Tower ecosystem plug straight in.

## The mental model

**A service is an async function from request to response.** Tower's `Service` trait is essentially `async fn call(&mut self, req: Request) -> Result<Response, Error>`, plus a `poll_ready` method that lets a service say "I'm busy, wait" (which is how concurrency limits and backpressure work).

**A layer wraps a service in another service.** A timeout layer takes your service and returns a new one that calls yours with a deadline. Stacking layers builds an onion: each request passes inward through every layer to your handler, and the response passes back out through them in reverse order.

**A router picks a handler by method and path.** `Router::new().route("/users/{id}", get(get_user))` sends `GET /users/7` to `get_user`.

**Extractors turn the request into typed arguments.** A handler's parameters say what it needs: `Path(id): Path<u64>` parses the path segment, `Json(body): Json<NewUser>` deserialises the body with [serde](/languages/frameworks/rust/serde-serde-json/), `State(db): State<Db>` hands over shared application state. If extraction fails (bad JSON, a path segment that isn't a number), Axum answers with a 4xx response and your handler never runs.

**Anything that implements `IntoResponse` can be returned.** A string, `Json(value)`, a `(StatusCode, Json(value))` tuple, or a `Result` whose both sides implement it. That last one is how errors become HTTP responses: return `Err(...)` and its `IntoResponse` decides the status code and body.

## A complete example

A small users API with shared in-memory state, validation, a custom error type, and a middleware layer that requires an API key. Instead of starting a server, the example sends requests straight into the router with Tower's `oneshot`, which is also how you test Axum apps: no port, no network, fully deterministic.

```rust
// Cargo.toml: axum = "0.8", tokio = { version = "1", features = ["full"] }
//             tower = { version = "0.5", features = ["util"] }
//             serde = { version = "1", features = ["derive"] }, serde_json = "1"
use std::collections::HashMap;
use std::sync::{Arc, Mutex};

use axum::body::{Body, to_bytes};
use axum::extract::{Path, Request, State};
use axum::http::StatusCode;
use axum::middleware::{self, Next};
use axum::response::{IntoResponse, Response};
use axum::routing::{get, post};
use axum::{Json, Router};
use serde::{Deserialize, Serialize};
use serde_json::json;
use tower::ServiceExt; // for .oneshot()

#[derive(Clone, Serialize)]
struct User {
    id: u64,
    name: String,
}

#[derive(Deserialize)]
struct NewUser {
    name: String,
}

#[derive(Default)]
struct Store {
    next_id: u64,
    users: HashMap<u64, User>,
}

// Shared state: cloned into every handler call, so it's an Arc around the real data.
type Db = Arc<Mutex<Store>>;

/// The errors our handlers can return, and how each becomes an HTTP response.
enum ApiError {
    NotFound,
    Invalid(&'static str),
}

impl IntoResponse for ApiError {
    fn into_response(self) -> Response {
        let (status, message) = match self {
            ApiError::NotFound => (StatusCode::NOT_FOUND, "no such user"),
            ApiError::Invalid(why) => (StatusCode::UNPROCESSABLE_ENTITY, why),
        };
        (status, Json(json!({ "error": message }))).into_response()
    }
}

async fn create_user(State(db): State<Db>, Json(input): Json<NewUser>) -> Result<(StatusCode, Json<User>), ApiError> {
    let name = input.name.trim();
    if name.is_empty() {
        return Err(ApiError::Invalid("name must not be empty"));
    }
    let mut store = db.lock().unwrap(); // a short critical section, no .await inside
    store.next_id += 1;
    let user = User { id: store.next_id, name: name.to_string() };
    store.users.insert(user.id, user.clone());
    Ok((StatusCode::CREATED, Json(user)))
}

async fn get_user(State(db): State<Db>, Path(id): Path<u64>) -> Result<Json<User>, ApiError> {
    let store = db.lock().unwrap();
    store.users.get(&id).cloned().map(Json).ok_or(ApiError::NotFound)
}

/// Middleware: reject requests without the right API key before they reach a handler.
async fn require_api_key(req: Request, next: Next) -> Response {
    match req.headers().get("x-api-key") {
        Some(key) if key == "s3cret" => next.run(req).await,
        _ => (StatusCode::UNAUTHORIZED, Json(json!({ "error": "missing or bad API key" }))).into_response(),
    }
}

fn app(db: Db) -> Router {
    Router::new()
        .route("/users", post(create_user))
        .route("/users/{id}", get(get_user))
        .layer(middleware::from_fn(require_api_key)) // wraps every route above
        .with_state(db)
}

/// Send one request through the app and return the status and body text.
async fn send(app: &Router, method: &str, uri: &str, key: &str, body: &str) -> String {
    let req = Request::builder()
        .method(method)
        .uri(uri)
        .header("x-api-key", key)
        .header("content-type", "application/json")
        .body(Body::from(body.to_string()))
        .unwrap();
    let res = app.clone().oneshot(req).await.unwrap();
    let status = res.status();
    let bytes = to_bytes(res.into_body(), 64 * 1024).await.unwrap();
    format!("{} {}", status.as_u16(), String::from_utf8_lossy(&bytes))
}

#[tokio::main]
async fn main() {
    let app = app(Db::default());
    println!("{}", send(&app, "POST", "/users", "s3cret", r#"{"name": "Ada"}"#).await);
    println!("{}", send(&app, "GET", "/users/1", "s3cret", "").await);
    println!("{}", send(&app, "GET", "/users/9", "s3cret", "").await);
    println!("{}", send(&app, "POST", "/users", "s3cret", r#"{"name": "  "}"#).await);
    println!("{}", send(&app, "GET", "/users/1", "wrong", "").await);
    // Extraction failures never reach the handler: Axum answers them itself.
    let bad_path = send(&app, "GET", "/users/abc", "s3cret", "").await;
    println!("{}", &bad_path[..3]);

    // To serve it for real:
    // let listener = tokio::net::TcpListener::bind("127.0.0.1:3000").await.unwrap();
    // axum::serve(listener, app).await.unwrap();
}
// 201 {"id":1,"name":"Ada"}
// 200 {"id":1,"name":"Ada"}
// 404 {"error":"no such user"}
// 422 {"error":"name must not be empty"}
// 401 {"error":"missing or bad API key"}
// 400
```

What each part is doing:

- **`with_state(db)`** stores the shared state; every handler that asks for `State<Db>` gets a clone of the `Arc`. Because handlers run concurrently, the data inside needs a lock. A `std::sync::Mutex` is fine as long as no `.await` happens while it's held.
- **`ApiError` implements `IntoResponse`**, so handlers can use `?` and return `Err(ApiError::NotFound)`; the mapping to status codes lives in one place.
- **`middleware::from_fn`** turns an async function into a Tower layer. `.layer(...)` applies to the routes added **before** it; routes added after aren't wrapped.
- **`oneshot`** calls the router as a Tower service, once. Your tests can exercise routing, extractors, middleware and error handling exactly as a real request would, without a network.

## Mistakes that bite

- **Putting the body extractor first.** The request body can only be read once, so `Json<T>` (or `String`, `Bytes`) must be the **last** handler argument. Otherwise you get a long, confusing compile error about `Handler` not being implemented.
- **Puzzling over "the trait `Handler` is not implemented".** It also appears when a handler holds something non-`Send` across an `.await` (often a `MutexGuard`), or returns a type that isn't `IntoResponse`. The `#[axum::debug_handler]` attribute turns it into a readable message.
- **Layer order surprises.** `.layer()` wraps everything added before it, and the last layer added runs **first** on the way in. Put authentication outside the routes it protects, and add route-specific layers with `.route_layer()` or on a nested router.
- **Using the old path syntax.** Axum 0.8 writes path parameters as `/users/{id}`. The `/:id` syntax from earlier versions panics at startup.
- **Leaking internal errors.** Turning every error into a 500 with `e.to_string()` as the body can expose SQL, file paths or secrets. Log the details; send the client a stable, short message.
- **No timeouts or limits.** By default a slow client or slow handler can hold a connection as long as it likes. Add `tower_http::timeout::TimeoutLayer`, a body size limit, and a concurrency limit for anything public.
- **Blocking in handlers.** Handlers are async tasks on [Tokio](/languages/frameworks/rust/tokio/). A synchronous database call or heavy computation stalls other requests; use async drivers or `spawn_blocking`.

## When to use it

Choose Axum for HTTP APIs and web backends in Rust, especially when you're already on Tokio: JSON APIs, internal microservices, websocket servers, backends that need Rust's performance and type safety. Its handlers are plain async functions, so there's little framework-specific magic to learn, and the Tower ecosystem (`tower-http`) gives you tracing, CORS, compression, timeouts and auth layers ready-made.

Learn the Tower half even if you never write a `Service` by hand: it's how you'll read middleware, configure timeouts and limits, and test services. The same `Service` trait is used by Tonic (gRPC) and by HTTP clients built on Hyper, so the knowledge carries over.

## Alternatives

| Option | Choose it when |
| --- | --- |
| Actix Web | You want a mature, very fast framework with its own ecosystem (it runs on its own Tokio-based runtime) |
| Rocket | You prefer a batteries-included framework with macros for routes, forms and guards |
| Poem / Salvo | You want OpenAPI generation built into the framework |
| Tonic | The API is gRPC rather than HTTP and JSON |
| Python [FastAPI](/languages/frameworks/python/fastapi/) or Go [Gin](/languages/frameworks/go/gin/) | The team ships faster in those languages and raw performance isn't the bottleneck |

## Check yourself

<details class="check">
<summary>A handler takes (Json(body): Json&lt;NewUser&gt;, State(db): State&lt;Db&gt;) and won't compile. Why?</summary>
<p>The body extractor must come last, because it consumes the request body. Swap the arguments: State first, Json last.</p>
</details>

<details class="check">
<summary>GET /users/abc reaches a router whose handler takes Path&lt;u64&gt;. Does the handler run?</summary>
<p>No. Extraction fails because "abc" isn't a number, and Axum responds with 400 Bad Request before calling the handler.</p>
</details>

<details class="check">
<summary>How do you make a handler's errors turn into proper HTTP responses?</summary>
<p>Return Result&lt;T, E&gt; where E implements IntoResponse. Its into_response method picks the status code and body, so every handler can use ? and the mapping is defined once.</p>
</details>

<details class="check">
<summary>Why can the example test the whole API without opening a port?</summary>
<p>A Router is a Tower service: something you call with a request and await a response from. oneshot calls it directly, running routing, middleware, extractors and handlers exactly as a real request would, minus the network.</p>
</details>
