---
title: HTTPX
description: A modern HTTP client for Python that works in both sync and async code. Clients and connection pools, default timeouts, running many requests concurrently with a limit, retry with backoff, and testing with MockTransport.
permalink: /languages/frameworks/python/httpx/
level: Intermediate
time: 25 min
prereqs:
  - /languages/frameworks/python/requests/
  - /languages/general/async-io/
next:
  - /languages/frameworks/python/asyncssh/
requires:
  python: [httpx]
---

## What it's for

HTTPX is an HTTP client with an API very close to [Requests](/languages/frameworks/python/requests/), plus the things Requests doesn't have: an `AsyncClient` for `async`/`await` code, optional HTTP/2, timeouts that are on by default, and pluggable transports that make testing easy. If you know Requests, you can use HTTPX in minutes. It's the usual choice in FastAPI applications and other async code, and a good choice in new sync code too.

## The mental model

**Use a client, not top-level functions.** `httpx.Client()` (sync) and `httpx.AsyncClient()` (async) hold a connection pool, a `base_url`, default headers and timeouts. Open one per service with `with` / `async with`, and close it when you're done.

**Timeouts are on by default.** Every request has a 5-second limit unless you change it. `httpx.Timeout(5.0, read=0.5)` sets connect, write and pool to 5 s and read to 0.5 s. A timeout raises a subclass of `httpx.TimeoutException`.

**Errors work like Requests.** Network problems raise `httpx.TransportError` subclasses (`ConnectError`, `ReadTimeout`...). HTTP error responses don't raise until you call `resp.raise_for_status()`, which raises `httpx.HTTPStatusError`.

**Async means concurrency, not speed per request.** With `AsyncClient`, `await client.get(...)` gives control back to the event loop while the response is on its way, so `asyncio.gather` can keep many requests in flight on one thread. The pool's `max_connections` caps how many are in flight at once.

**The transport is replaceable.** A client sends requests through a transport. `httpx.MockTransport(handler)` replaces the network with a Python function, so tests can return any response, in any order, with no server.

## A complete example

A local server stands in for a slow API (each item takes 0.3 s). The program uses the sync client, shows a read timeout, fetches six items one at a time and then three at a time with the async client, and tests a retry helper with `MockTransport`.

```python
import asyncio
import json
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import httpx


class QuietServer(ThreadingHTTPServer):
    def handle_error(self, request, client_address):
        pass  # clients hanging up on /slow is expected


class FakeAPI(BaseHTTPRequestHandler):
    """A local stand-in for a real service: each /items/N takes 0.3 s."""

    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path.startswith("/items/"):
            time.sleep(0.3)
            body = {"id": int(self.path.rsplit("/", 1)[1]), "ok": True}
        elif self.path == "/slow":
            time.sleep(2)
            body = {"ok": True}
        else:
            self.send_error(404)
            return
        data = json.dumps(body).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)


async def get_with_retries(client: httpx.AsyncClient, url: str, attempts: int = 3) -> httpx.Response:
    """Retry 429/5xx responses and connection errors with exponential backoff."""
    for attempt in range(1, attempts + 1):
        try:
            resp = await client.get(url)
            if resp.status_code not in (429, 500, 502, 503, 504):
                return resp
        except httpx.TransportError:
            if attempt == attempts:
                raise
        if attempt < attempts:
            await asyncio.sleep(0.05 * 2 ** (attempt - 1))  # 0.05 s, 0.1 s, ...
    return resp


async def fetch_all(base: str, ids: list[int], limit: int) -> list[dict]:
    # One client for the whole batch: it keeps a pool of open connections.
    limits = httpx.Limits(max_connections=limit)
    async with httpx.AsyncClient(base_url=base, limits=limits, timeout=5.0) as client:
        async def one(i: int) -> dict:
            resp = await client.get(f"/items/{i}")
            resp.raise_for_status()
            return resp.json()
        return await asyncio.gather(*(one(i) for i in ids))


async def test_retry_helper() -> None:
    # MockTransport answers requests in-process: perfect for tests.
    replies = iter([503, 503, 200])
    seen = []

    def handler(request: httpx.Request) -> httpx.Response:
        status = next(replies)
        seen.append(status)
        return httpx.Response(status, json={"status": status})

    async with httpx.AsyncClient(transport=httpx.MockTransport(handler),
                                 base_url="https://api.test") as client:
        resp = await get_with_retries(client, "/thing")
    print("mock transport saw", seen, "final", resp.status_code)


def main() -> None:
    server = QuietServer(("127.0.0.1", 0), FakeAPI)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"

    # The synchronous client looks just like Requests.
    with httpx.Client(base_url=base, timeout=httpx.Timeout(5.0, read=0.5)) as client:
        print("sync:", client.get("/items/1").json())
        try:
            client.get("/slow")
        except httpx.ReadTimeout:
            print("sync: /slow timed out after 0.5 s")
        print("sync: /nope ->", client.get("/nope").status_code)

    # Six 0.3-second requests: one at a time, then three at once.
    for limit in (1, 3):
        start = time.perf_counter()
        items = asyncio.run(fetch_all(base, list(range(1, 7)), limit))
        took = time.perf_counter() - start
        print(f"async, {limit} at a time: {len(items)} items in {took:.1f} s")

    asyncio.run(test_retry_helper())
    server.shutdown()


if __name__ == "__main__":
    main()
# sync: {'id': 1, 'ok': True}
# sync: /slow timed out after 0.5 s
# sync: /nope -> 404
# async, 1 at a time: 6 items in 1.9 s
# async, 3 at a time: 6 items in 0.6 s
# mock transport saw [503, 503, 200] final 200
```

The two async lines are the point of HTTPX. Both send the same six requests through the same code; only `max_connections` changed. With one connection, each request waits for the previous one (6 × 0.3 s). With three, three requests are in flight at once, so the batch takes two rounds. The limit matters as much as the concurrency: firing 10,000 requests at once at a real API gets you rate-limited or blocked, and the pool cap is the simplest way to stay polite.

The last line shows the testing pattern. The retry helper was exercised against a scripted sequence of responses (503, 503, 200) without any server.

## Mistakes that bite

- **A client per request.** `async with httpx.AsyncClient() as c: await c.get(url)` inside a loop opens and closes a pool each time, losing connection reuse. Create the client once (per job, or in your app's lifespan) and pass it around.
- **Unbounded `gather`.** `gather` over thousands of URLs starts them all. Requests then queue for the pool and can fail with `PoolTimeout` after 5 s. Cap concurrency with `max_connections` or an `asyncio.Semaphore`, and raise the pool timeout if queueing is expected.
- **Assuming it retries.** HTTPX doesn't retry failed responses. `HTTPTransport(retries=3)` only retries failed **connections**. For 503s and 429s, write a small helper (like `get_with_retries`) or use a library such as `tenacity`, and only retry requests that are safe to repeat.
- **Redirects aren't followed by default.** Unlike Requests, HTTPX returns the 301/302 response. Pass `follow_redirects=True` on the client or the call when you want them followed.
- **Mixing sync and async clients.** `httpx.Client` inside `async def` blocks the event loop just like Requests does. In async code, use `AsyncClient` and `await`.
- **Reading huge bodies into memory.** `resp.content` holds the whole body. For large downloads, use `client.stream("GET", url)` and `iter_bytes()`.
- **Turning HTTP/2 on and expecting magic.** HTTP/2 (`http2=True`, needs `httpx[http2]`) multiplexes requests over one connection. It helps with many small requests to one host; it doesn't make a single request faster.

## When to use it

Use HTTPX for HTTP calls from async code (FastAPI handlers, asyncio workers, bots), and in sync code when you want default timeouts, `MockTransport` testing, or HTTP/2. It's also the client FastAPI's `TestClient` is built on, so one library covers both calling APIs and testing your own.

If a codebase already uses Requests everywhere and is fully synchronous, there's little reason to switch.

## Alternatives

| Option | Choose it when |
| --- | --- |
| [Requests](/languages/frameworks/python/requests/) | Synchronous code, maximum familiarity, built-in retry adapters through urllib3 |
| aiohttp | Async-only, very high concurrency, or you also need an aiohttp server |
| respx | Not an alternative but a companion: mock HTTPX calls by URL pattern in tests |
| pycurl | Unusual protocols or libcurl features, at the cost of a low-level API |
| [reqwest](/languages/frameworks/rust/reqwest/) | The same client design in Rust, for when the service itself isn't in Python |

## Check yourself

<details class="check">
<summary>Both async runs send the same six requests. Why is the second three times faster?</summary>
<p>max_connections=3 lets three requests be in flight at once, so six 0.3-second requests take two rounds (about 0.6 s) instead of six (about 1.8 s). The code and the requests are otherwise identical.</p>
</details>

<details class="check">
<summary>A server returns 503. Will HTTPTransport(retries=3) retry the request?</summary>
<p>No. Transport retries cover only failed connection attempts. A 503 is a successful HTTP exchange with an error status, so you need your own retry logic for it.</p>
</details>

<details class="check">
<summary>What does MockTransport give you that patching httpx.AsyncClient.get with a mock does not?</summary>
<p>The real client runs: base_url joining, headers, raise_for_status, JSON decoding and your retry loop all execute exactly as in production. Only the network is replaced, so the test checks real behaviour.</p>
</details>
