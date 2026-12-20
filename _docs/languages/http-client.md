---
title: "HTTP Clients: Calling Web APIs"
description: Calling HTTP APIs from Python, Rust and Go. What a request and response really are, checking status codes, sending and decoding JSON, reusing connections, and the timeouts and retries that keep a client from hanging or hammering a struggling server.
level: Intermediate
time: 35 min
prereqs:
  - /languages/tcp-streams/
  - /languages/file-formats/
next:
  - /languages/frameworks/python/httpx/
  - /languages/frameworks/rust/reqwest/
requires:
  rust: [reqwest+blocking+json, serde+derive, serde_json, tiny_http]
---

## Why it matters

Most programs talk to at least one other service over HTTP: a payment provider, a weather API, your own backend, a cloud storage bucket. Making the request is one line in any language. Making it **reliably** is what this page is about: noticing when the server said no, not waiting forever when it says nothing, not opening a new connection for every call, and retrying the failures that are worth retrying without turning a small outage into a big one.

Every example on this page starts a small API server inside the same program, so you can run it without network access and see exactly what the client does.

## The mental model

### Step 1: A request is a few lines of text on a TCP connection

HTTP/1.1 is plain text on top of a [TCP stream](/languages/tcp-streams/). The client writes a request line, some headers, a blank line, and an optional body. The server answers the same way, with a status line instead of a request line:

```text
POST /users HTTP/1.1
Host: api.example.com
Content-Type: application/json
Authorization: Bearer s3cret
Content-Length: 16

{"name":"Grace"}
```

```text
HTTP/1.1 201 Created
Content-Type: application/json
Content-Length: 26

{"id": 2, "name": "Grace"}
```

The blank line ends the headers and `Content-Length` says how long the body is: that's the framing from the TCP page. HTTP/2 and HTTP/3 encode the same information in binary, but the model is identical: method, path, headers and body go out; status, headers and body come back.

### Step 2: The status code says what happened

The first digit tells you the category: **2xx** it worked, **3xx** look elsewhere (clients usually follow redirects for you), **4xx** your request was wrong (bad input, not logged in, no such thing), **5xx** the server failed. The ones you'll handle most: 200 OK, 201 Created, 400 Bad Request, 401 Unauthorized, 404 Not Found, 429 Too Many Requests, 500 Internal Server Error, 503 Service Unavailable.

A 404 or 500 is a perfectly good HTTP response, so most clients **don't** treat it as an error. Go and Rust hand you the response and let you check. Python's `urllib` is the odd one out: it raises an exception for every 4xx and 5xx.

### Step 3: Connections are expensive, so clients keep them

Before the first byte of a request goes out, the client looks up the name (DNS), opens a TCP connection (a round trip) and negotiates encryption (TLS, one or two more round trips). Against a distant server that's easily 100 to 300 ms. A client object keeps finished connections in a **pool** and reuses them for the next request to the same host. That only works if you create the client once and keep using it.

### Step 4: Every request needs a deadline

A server can hang, a network can silently drop packets, and a load balancer can hold a connection open without answering. Without a timeout, your request waits as long as that lasts, which can be forever. Several client defaults have no timeout at all, so set one yourself, every time.

### Step 5: Some failures deserve a second try

Timeouts, dropped connections, 429, 502, 503 and 504 are often temporary. Trying again after a short wait usually works. Retrying is only safe when repeating the request can't do harm: a `GET` or a `PUT` that sets a value is fine to repeat, a `POST` that charges a card is not (unless the API supports an idempotency key). And the waits between attempts should grow, so a struggling server gets room to recover.

### Step 6: The response body is untrusted input

Check the status before you parse the body: a 500 often comes with an HTML error page, not the JSON you expected. Then decode it into a typed value, so a missing or mistyped field fails right there with a clear error instead of somewhere far away. If the server could be hostile or broken, cap how many bytes you're willing to read.

## Try it yourself

Pick a scenario and watch where the time goes. Compare **new client each time** with **one shared client** to see what connection reuse saves. Then make the server slow and play with the timeout, or make it fail and change how many retries the client allows.

{% include viz.html type="http-timeline" %}

## Call a JSON API

The program below starts a small API with two endpoints, `GET /users/{id}` and `POST /users` (which needs a token), and then calls it. Look at how each language reports a 404 and a 401: it's different in all three.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import json
import threading
from dataclasses import dataclass
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen


class FakeAPI(BaseHTTPRequestHandler):
    """A tiny local API to talk to: GET /users/1 and POST /users."""

    def do_GET(self) -> None:
        if self.path == "/users/1":
            self.reply(200, {"id": 1, "name": "Ada", "languages": ["python", "rust"]})
        else:
            self.reply(404, {"error": "not found"})

    def do_POST(self) -> None:
        body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.headers.get("Authorization") != "Bearer s3cret":
            self.reply(401, {"error": "missing or bad token"})
        else:
            self.reply(201, {"id": 2, "name": body["name"]})

    def reply(self, status: int, payload: dict) -> None:
        data = json.dumps(payload).encode()
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *args) -> None:  # keep the demo output quiet
        pass


def start_server() -> str:
    server = ThreadingHTTPServer(("127.0.0.1", 0), FakeAPI)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_port}"


@dataclass
class User:
    id: int
    name: str
    languages: list[str]


def get_user(base: str, user_id: int) -> User | None:
    req = Request(f"{base}/users/{user_id}", headers={"Accept": "application/json"})
    try:
        with urlopen(req, timeout=5) as resp:
            data = json.load(resp)
    except HTTPError as e:  # urllib raises for every 4xx and 5xx status
        if e.code == 404:
            return None
        raise
    # Build a typed value now, so a malformed response fails here, loudly.
    return User(id=int(data["id"]), name=str(data["name"]), languages=[str(x) for x in data["languages"]])


def create_user(base: str, name: str, token: str) -> int:
    req = Request(
        f"{base}/users",
        method="POST",
        data=json.dumps({"name": name}).encode(),
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {token}"},
    )
    with urlopen(req, timeout=5) as resp:
        return int(json.load(resp)["id"])


def main() -> None:
    base = start_server()
    user = get_user(base, 1)
    print(f"{user.name} (id {user.id}) knows {', '.join(user.languages)}")
    if get_user(base, 99) is None:
        print("user 99: not found")
    print(f"created user {create_user(base, 'Grace', 's3cret')}")
    try:
        create_user(base, "Mallory", "wrong")
    except HTTPError as e:
        print(f"creating without a valid token: HTTP {e.code}")


if __name__ == "__main__":
    main()
# Ada (id 1) knows python, rust
# user 99: not found
# created user 2
# creating without a valid token: HTTP 401
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
// Cargo.toml: reqwest = { version = "0.13", features = ["blocking", "json"] }
//             serde = { version = "1", features = ["derive"] }
//             serde_json = "1", tiny_http = "0.12" (only for the demo server)
use std::io::Read;
use std::thread;
use std::time::Duration;

use reqwest::StatusCode;
use reqwest::blocking::Client;
use serde::Deserialize;
use serde_json::json;
use tiny_http::{Header, Method, Response, Server};

/// A tiny local API to talk to: GET /users/1 and POST /users.
fn start_server() -> String {
    let server = Server::http("127.0.0.1:0").unwrap();
    let addr = server.server_addr().to_ip().unwrap();
    thread::spawn(move || {
        for mut req in server.incoming_requests() {
            let authorized = req
                .headers()
                .iter()
                .any(|h| h.field.equiv("Authorization") && h.value.as_str() == "Bearer s3cret");
            let mut body = String::new();
            let _ = req.as_reader().read_to_string(&mut body);
            let (status, reply) = match (req.method(), req.url()) {
                (Method::Get, "/users/1") => (200, json!({"id": 1, "name": "Ada", "languages": ["python", "rust"]})),
                (Method::Post, "/users") if authorized => {
                    let input: serde_json::Value = serde_json::from_str(&body).unwrap_or_default();
                    (201, json!({"id": 2, "name": input["name"]}))
                }
                (Method::Post, "/users") => (401, json!({"error": "missing or bad token"})),
                _ => (404, json!({"error": "not found"})),
            };
            let json_type = Header::from_bytes("Content-Type", "application/json").unwrap();
            let response = Response::from_string(reply.to_string()).with_status_code(status);
            let _ = req.respond(response.with_header(json_type));
        }
    });
    format!("http://{addr}")
}

#[derive(Deserialize)]
struct User {
    id: u64,
    name: String,
    languages: Vec<String>,
}

#[derive(Deserialize)]
struct Created {
    id: u64,
}

fn get_user(client: &Client, base: &str, id: u64) -> Result<Option<User>, reqwest::Error> {
    let resp = client.get(format!("{base}/users/{id}")).send()?;
    if resp.status() == StatusCode::NOT_FOUND {
        return Ok(None);
    }
    // error_for_status turns any other 4xx or 5xx into an Err.
    // json::<User>() fails if a field is missing or has the wrong type.
    let user = resp.error_for_status()?.json::<User>()?;
    Ok(Some(user))
}

fn create_user(client: &Client, base: &str, name: &str, token: &str) -> Result<u64, reqwest::Error> {
    let created: Created = client
        .post(format!("{base}/users"))
        .bearer_auth(token)
        .json(&json!({ "name": name }))
        .send()?
        .error_for_status()?
        .json()?;
    Ok(created.id)
}

fn main() -> Result<(), reqwest::Error> {
    let base = start_server();
    // One client for the whole program: it owns the connection pool.
    let client = Client::builder().timeout(Duration::from_secs(5)).build()?;

    if let Some(user) = get_user(&client, &base, 1)? {
        println!("{} (id {}) knows {}", user.name, user.id, user.languages.join(", "));
    }
    if get_user(&client, &base, 99)?.is_none() {
        println!("user 99: not found");
    }
    println!("created user {}", create_user(&client, &base, "Grace", "s3cret")?);
    match create_user(&client, &base, "Mallory", "wrong") {
        Err(e) if e.status() == Some(StatusCode::UNAUTHORIZED) => {
            println!("creating without a valid token: HTTP 401");
        }
        other => println!("unexpected: {other:?}"),
    }
    Ok(())
}
// Ada (id 1) knows python, rust
// user 99: not found
// created user 2
// creating without a valid token: HTTP 401
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bytes"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"log"
	"net/http"
	"net/http/httptest"
	"strings"
	"time"
)

// newFakeAPI starts a tiny local API to talk to: GET /users/1 and POST /users.
func newFakeAPI() *httptest.Server {
	reply := func(w http.ResponseWriter, status int, v any) {
		w.Header().Set("Content-Type", "application/json")
		w.WriteHeader(status)
		json.NewEncoder(w).Encode(v)
	}
	mux := http.NewServeMux()
	mux.HandleFunc("GET /users/{id}", func(w http.ResponseWriter, r *http.Request) {
		if r.PathValue("id") != "1" {
			reply(w, 404, map[string]string{"error": "not found"})
			return
		}
		reply(w, 200, map[string]any{"id": 1, "name": "Ada", "languages": []string{"python", "rust"}})
	})
	mux.HandleFunc("POST /users", func(w http.ResponseWriter, r *http.Request) {
		if r.Header.Get("Authorization") != "Bearer s3cret" {
			reply(w, 401, map[string]string{"error": "missing or bad token"})
			return
		}
		var in struct{ Name string }
		json.NewDecoder(r.Body).Decode(&in)
		reply(w, 201, map[string]any{"id": 2, "name": in.Name})
	})
	return httptest.NewServer(mux)
}

type User struct {
	ID        int      `json:"id"`
	Name      string   `json:"name"`
	Languages []string `json:"languages"`
}

var ErrNotFound = errors.New("not found")

// StatusError reports an HTTP status we didn't expect.
type StatusError struct{ Code int }

func (e *StatusError) Error() string { return fmt.Sprintf("HTTP %d", e.Code) }

// One client for the whole program: it owns the connection pool.
var client = &http.Client{Timeout: 5 * time.Second}

func getUser(base string, id int) (*User, error) {
	resp, err := client.Get(fmt.Sprintf("%s/users/%d", base, id))
	if err != nil {
		return nil, err
	}
	defer resp.Body.Close()
	switch {
	case resp.StatusCode == http.StatusNotFound:
		return nil, ErrNotFound
	case resp.StatusCode != http.StatusOK: // Go never turns a status into an error for you
		return nil, &StatusError{resp.StatusCode}
	}
	var u User
	// Cap the body size: a broken or hostile server could send gigabytes.
	if err := json.NewDecoder(io.LimitReader(resp.Body, 1<<20)).Decode(&u); err != nil {
		return nil, fmt.Errorf("decoding user: %w", err)
	}
	return &u, nil
}

func createUser(base, name, token string) (int, error) {
	body, err := json.Marshal(map[string]string{"name": name})
	if err != nil {
		return 0, err
	}
	req, err := http.NewRequest(http.MethodPost, base+"/users", bytes.NewReader(body))
	if err != nil {
		return 0, err
	}
	req.Header.Set("Content-Type", "application/json")
	req.Header.Set("Authorization", "Bearer "+token)
	resp, err := client.Do(req)
	if err != nil {
		return 0, err
	}
	defer resp.Body.Close()
	if resp.StatusCode != http.StatusCreated {
		return 0, &StatusError{resp.StatusCode}
	}
	var created struct {
		ID int `json:"id"`
	}
	err = json.NewDecoder(io.LimitReader(resp.Body, 1<<20)).Decode(&created)
	return created.ID, err
}

func main() {
	api := newFakeAPI()
	defer api.Close()

	u, err := getUser(api.URL, 1)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("%s (id %d) knows %s\n", u.Name, u.ID, strings.Join(u.Languages, ", "))
	if _, err := getUser(api.URL, 99); errors.Is(err, ErrNotFound) {
		fmt.Println("user 99: not found")
	}
	id, err := createUser(api.URL, "Grace", "s3cret")
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("created user", id)
	var se *StatusError
	if _, err := createUser(api.URL, "Mallory", "wrong"); errors.As(err, &se) {
		fmt.Println("creating without a valid token: HTTP", se.Code)
	}
}

// Ada (id 1) knows python, rust
// user 99: not found
// created user 2
// creating without a valid token: HTTP 401
```

</div>
</div>

A few things worth noticing:

- **The client is created once.** Rust's `Client` and Go's `http.Client` pool connections, so all four requests share one. Python's `urllib` doesn't pool at all: every `urlopen` opens a fresh connection. That's fine for a script; for anything that makes many requests, use `httpx.Client` or `requests.Session`.
- **Errors are reported three different ways.** Python raises `HTTPError`. Rust gives you an `Ok` response until you call `error_for_status()`. Go gives you a response with `err == nil` and leaves the status entirely to you.
- **The body becomes a typed value right away**: a dataclass, a struct with `Deserialize`, a Go struct. If the API changes shape, the program fails at the boundary with a clear message. For real validation in Python, see [Pydantic](/languages/frameworks/python/pydantic/).

## Timeouts and retries

This server has two endpoints. `/flaky` answers 503 twice and then succeeds. `/slow` takes two seconds. The client uses a 0.5-second timeout, retries temporary failures with growing, randomised waits, and gives up cleanly on the slow one.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


class FlakyAPI(BaseHTTPRequestHandler):
    flaky_calls = 0

    def do_GET(self) -> None:
        if self.path == "/slow":
            time.sleep(2)
            status = 200
        else:  # /flaky: fail twice, then succeed
            FlakyAPI.flaky_calls += 1
            status = 503 if FlakyAPI.flaky_calls <= 2 else 200
        body = b"ok" if status == 200 else b"busy"
        self.send_response(status)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args) -> None:
        pass


def start_server() -> str:
    server = ThreadingHTTPServer(("127.0.0.1", 0), FlakyAPI)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    return f"http://127.0.0.1:{server.server_port}"


RETRY_STATUSES = {429, 502, 503, 504}


def get_with_retries(url: str, attempts: int = 4, base_delay: float = 0.05) -> bytes:
    for attempt in range(1, attempts + 1):
        try:
            with urlopen(url, timeout=0.5) as resp:
                print(f"attempt {attempt}: HTTP {resp.status}")
                return resp.read()
        except HTTPError as e:  # a response with a 4xx or 5xx status
            if e.code not in RETRY_STATUSES or attempt == attempts:
                raise
            print(f"attempt {attempt}: HTTP {e.code}, retrying")
        except (TimeoutError, URLError) as e:  # no response at all
            if attempt == attempts:
                raise
            print(f"attempt {attempt}: {e}, retrying")
        # Exponential backoff with full jitter: a random wait of up to 50, 100, 200 ms...
        time.sleep(random.uniform(0, base_delay * 2 ** (attempt - 1)))
    raise AssertionError("unreachable")


def main() -> None:
    base = start_server()
    print("body:", get_with_retries(f"{base}/flaky").decode())
    try:
        urlopen(f"{base}/slow", timeout=0.5)
    except TimeoutError:
        print("slow endpoint: timed out after 0.5 s")


if __name__ == "__main__":
    main()
# attempt 1: HTTP 503, retrying
# attempt 2: HTTP 503, retrying
# attempt 3: HTTP 200
# body: ok
# slow endpoint: timed out after 0.5 s
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::error::Error;
use std::hash::{BuildHasher, RandomState};
use std::thread;
use std::time::Duration;

use reqwest::blocking::Client;
use tiny_http::{Response, Server};

fn start_server() -> String {
    let server = Server::http("127.0.0.1:0").unwrap();
    let addr = server.server_addr().to_ip().unwrap();
    thread::spawn(move || {
        let mut flaky_calls = 0;
        for req in server.incoming_requests() {
            if req.url() == "/slow" {
                // Answer on another thread so other requests aren't held up.
                thread::spawn(move || {
                    thread::sleep(Duration::from_secs(2));
                    let _ = req.respond(Response::from_string("ok"));
                });
                continue;
            }
            flaky_calls += 1; // /flaky: fail twice, then succeed
            let (status, body) = if flaky_calls <= 2 { (503, "busy") } else { (200, "ok") };
            let _ = req.respond(Response::from_string(body).with_status_code(status));
        }
    });
    format!("http://{addr}")
}

const RETRY_STATUSES: [u16; 4] = [429, 502, 503, 504];

/// A random number from 0 to max. (Real code would use the rand crate.)
fn jitter(max: u64) -> u64 {
    RandomState::new().hash_one(0u8) % (max + 1)
}

fn get_with_retries(client: &Client, url: &str, attempts: u32) -> Result<String, Box<dyn Error>> {
    for attempt in 1..=attempts {
        let last = attempt == attempts;
        match client.get(url).send() {
            Ok(resp) if resp.status().is_success() => {
                println!("attempt {attempt}: HTTP {}", resp.status().as_u16());
                return Ok(resp.text()?);
            }
            Ok(resp) if RETRY_STATUSES.contains(&resp.status().as_u16()) && !last => {
                println!("attempt {attempt}: HTTP {}, retrying", resp.status().as_u16());
            }
            Ok(resp) => return Err(format!("HTTP {}", resp.status()).into()),
            // No response at all: a timeout or a failed connection.
            Err(e) if (e.is_timeout() || e.is_connect()) && !last => {
                println!("attempt {attempt}: {e}, retrying");
            }
            Err(e) => return Err(e.into()),
        }
        // Exponential backoff with full jitter: a random wait of up to 50, 100, 200 ms...
        let cap = 50 << (attempt - 1);
        thread::sleep(Duration::from_millis(jitter(cap)));
    }
    Err("no attempts allowed".into())
}

fn main() -> Result<(), Box<dyn Error>> {
    let base = start_server();
    let client = Client::builder().timeout(Duration::from_millis(500)).build()?;

    println!("body: {}", get_with_retries(&client, &format!("{base}/flaky"), 4)?);
    match client.get(format!("{base}/slow")).send() {
        Err(e) if e.is_timeout() => println!("slow endpoint: timed out after 0.5 s"),
        other => println!("unexpected: {other:?}"),
    }
    Ok(())
}
// attempt 1: HTTP 503, retrying
// attempt 2: HTTP 503, retrying
// attempt 3: HTTP 200
// body: ok
// slow endpoint: timed out after 0.5 s
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"errors"
	"fmt"
	"io"
	"log"
	"math/rand/v2"
	"net"
	"net/http"
	"net/http/httptest"
	"slices"
	"sync/atomic"
	"time"
)

func newFlakyAPI() *httptest.Server {
	var flakyCalls atomic.Int32
	mux := http.NewServeMux()
	mux.HandleFunc("GET /flaky", func(w http.ResponseWriter, r *http.Request) {
		if flakyCalls.Add(1) <= 2 { // fail twice, then succeed
			http.Error(w, "busy", http.StatusServiceUnavailable)
			return
		}
		fmt.Fprint(w, "ok")
	})
	mux.HandleFunc("GET /slow", func(w http.ResponseWriter, r *http.Request) {
		select {
		case <-time.After(2 * time.Second):
			fmt.Fprint(w, "ok")
		case <-r.Context().Done(): // the client gave up
		}
	})
	return httptest.NewServer(mux)
}

var retryStatuses = []int{429, 502, 503, 504}

func getWithRetries(client *http.Client, url string, attempts int) ([]byte, error) {
	for attempt := 1; attempt <= attempts; attempt++ {
		last := attempt == attempts
		resp, err := client.Get(url)
		if err != nil {
			// No response at all: a timeout or a failed connection.
			if last {
				return nil, err
			}
			fmt.Printf("attempt %d: %v, retrying\n", attempt, err)
		} else {
			// Read the body to the end and close it, so the connection can be reused.
			body, readErr := io.ReadAll(io.LimitReader(resp.Body, 1<<20))
			resp.Body.Close()
			switch {
			case resp.StatusCode == http.StatusOK:
				fmt.Printf("attempt %d: HTTP %d\n", attempt, resp.StatusCode)
				return body, readErr
			case !slices.Contains(retryStatuses, resp.StatusCode) || last:
				return nil, fmt.Errorf("HTTP %d", resp.StatusCode)
			}
			fmt.Printf("attempt %d: HTTP %d, retrying\n", attempt, resp.StatusCode)
		}
		// Exponential backoff with full jitter: a random wait of up to 50, 100, 200 ms...
		limit := 50 * time.Millisecond << (attempt - 1)
		time.Sleep(rand.N(limit))
	}
	return nil, errors.New("no attempts allowed")
}

func main() {
	api := newFlakyAPI()
	defer api.Close()
	client := &http.Client{Timeout: 500 * time.Millisecond}

	body, err := getWithRetries(client, api.URL+"/flaky", 4)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println("body:", string(body))

	_, err = client.Get(api.URL + "/slow")
	var netErr net.Error
	if errors.As(err, &netErr) && netErr.Timeout() {
		fmt.Println("slow endpoint: timed out after 0.5 s")
	}
}

// attempt 1: HTTP 503, retrying
// attempt 2: HTTP 503, retrying
// attempt 3: HTTP 200
// body: ok
// slow endpoint: timed out after 0.5 s
```

</div>
</div>

Two refinements real clients add. If a 429 or 503 response carries a `Retry-After` header, wait that long instead of guessing. And put an overall deadline on the whole operation: four attempts with a 5-second timeout each can take over 20 seconds, which is probably longer than whoever is waiting on you is willing to wait.

## How the three compare

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Standard library | `urllib.request` | None | `net/http` |
| Usual choice | `httpx` or `requests` | `reqwest` (or `ureq` for small sync tools) | `net/http` |
| Default timeout | None in `urllib` and `requests`; 5 s in `httpx` | 30 s in `reqwest::blocking`; none in async `reqwest` | None: `http.Client{}` can wait forever |
| A 4xx or 5xx status | `urllib` raises `HTTPError`; `requests` and `httpx` don't until `raise_for_status()` | `Ok(response)`; call `error_for_status()` | Not an error; check `resp.StatusCode` |
| Connection reuse | None in `urllib`; `requests.Session` and `httpx.Client` pool | `Client` pools; cloning it is cheap and shares the pool | `http.Client` pools, if you read and close every body |
| Send JSON | `json.dumps` plus a `Content-Type` header | `.json(&value)` | `json.Marshal` plus a `Content-Type` header |
| Decode JSON | `json.load(resp)` | `resp.json::<T>()` | `json.NewDecoder(resp.Body).Decode(&v)` |
| Async | `httpx.AsyncClient`, `aiohttp` | `reqwest` (async is its main API) | Goroutines with the same client |

## Mistakes that bite

- **No timeout.** Go's default `http.Client`, `http.Get`, Python's `requests` and `urllib` all wait forever by default. One stuck upstream then ties up every thread that calls it. Set a timeout on every client.
- **Not checking the status.** In Go and Rust (and Python's `requests`), a 500 response is a "successful" call. Decode its HTML error page as JSON and you get a baffling parse error instead of "the server failed".
- **A new client per request.** You pay DNS, TCP and TLS every time, and in Go each new `Transport` also leaks idle connections. Create one client and share it; all three are safe to use from many threads.
- **Not closing the body in Go.** An unclosed `resp.Body` holds its connection open forever. A body that isn't read to the end can't be reused for the next request. `defer resp.Body.Close()`, and drain it if you stop early.
- **Retrying anything that failed.** Retrying a `POST /payments` after a timeout can charge twice: the first request may have succeeded and only the response was lost. Retry only idempotent requests, or send an idempotency key the server uses to drop duplicates.
- **Retrying instantly and forever.** Immediate retries from thousands of clients turn a hiccup into an outage. Cap the attempts, back off exponentially, and add jitter.
- **Reading unbounded bodies.** `resp.read()`, `io.ReadAll` and `.text()` read whatever the server sends. When the server isn't yours, cap it (`io.LimitReader`, or check `Content-Length` first).
- **Building URLs by pasting strings.** `f"{base}/search?q={term}"` breaks when `term` contains `&`, `#` or a space. Use `urllib.parse.urlencode`, reqwest's `.query()`, or Go's `url.Values`.
- **Logging secrets.** Logging a whole request logs its `Authorization` header and maybe its body. Redact before logging.
- **Turning off certificate checks** to make a TLS error go away. That removes the protection TLS exists for. Fix the certificate or the trust store instead.

## Choosing a client

<div class="verdict">
<div class="verdict-yes" markdown="1">
### The standard library is enough when

- **Go**: almost always. `net/http` is what most Go libraries are built on; just set a timeout.
- **Python**: a script that makes a handful of requests and must not have dependencies. `urllib` works, it's just clumsy.
- You need nothing beyond a request, a status and a body.

</div>
<div class="verdict-no" markdown="1">
### Use a library when

- **Python**: anything long-running or making many requests. [`httpx`](/languages/frameworks/python/httpx/) gives pooling, timeouts by default, HTTP/2 and an async API; [`requests`](/languages/frameworks/python/requests/) is the long-standing sync favourite.
- **Rust**: always, since the standard library has no HTTP client. [`reqwest`](/languages/frameworks/rust/reqwest/) is the default; `ureq` is a lighter synchronous option without an async runtime.
- You need retries, middleware, tracing or mocking built in: look for retry wrappers (`tenacity`, `reqwest-middleware`, `go-retryablehttp`) rather than writing your own loop everywhere.
- The API ships an official client (Stripe, AWS, GitHub). It already knows the API's retry and pagination rules.

</div>
</div>

## Check yourself

<details class="check">
<summary>In Go, client.Get returns err == nil and resp.StatusCode == 500. Did the request fail?</summary>
<p>The HTTP exchange worked, so there's no Go error. But the server reports that it failed to handle the request. Your code has to check the status and treat it as a failure.</p>
</details>

<details class="check">
<summary>Why is creating a new client for every request slow?</summary>
<p>Each new client has an empty connection pool, so every request pays for a DNS lookup, a TCP handshake and a TLS handshake before it's even sent. A shared client reuses an open connection and skips all three.</p>
</details>

<details class="check">
<summary>Which of these are safe to retry automatically after a timeout: GET /users/1, PUT /users/1 with a new name, POST /payments?</summary>
<p>The GET and the PUT: doing them twice has the same effect as doing them once. The POST isn't, because the first attempt may have gone through and only the response was lost. Retry it only if the API takes an idempotency key.</p>
</details>

<details class="check">
<summary>Why add random jitter to the backoff delay?</summary>
<p>Without it, every client that failed at the same moment retries at the same moment too, hitting the server in synchronised waves. Randomising the delay spreads the retries out.</p>
</details>

<details class="check">
<summary>The timeout is 5 s and the client retries up to 3 times. How long can one call take in the worst case?</summary>
<p>Four attempts of 5 s each, plus the backoff waits: over 20 seconds. If the caller can't wait that long, add a deadline for the whole operation, not just each attempt.</p>
</details>
