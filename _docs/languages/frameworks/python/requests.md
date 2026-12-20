---
title: Requests
description: Calling HTTP APIs from synchronous Python with Requests. Sessions for shared headers and connection reuse, timeouts on every call, raise_for_status, retries with backoff, pagination, and streaming downloads.
permalink: /languages/frameworks/python/requests/
level: Beginner
time: 20 min
prereqs:
  - /languages/http-client/
next:
  - /languages/frameworks/python/httpx/
requires:
  python: [requests]
---

## What it's for

Requests is the long-standing way to make HTTP calls from Python: fetch a page, call a JSON API, upload a file, download a report. Its API reads like a sentence (`requests.get(url, params=..., timeout=5).json()`), and it handles the fiddly parts for you: encoding query strings and JSON bodies, following redirects, decompressing responses, cookies, and TLS certificate checks. It's synchronous: each call blocks until the response arrives, which is exactly what you want in scripts, CLIs and most batch jobs.

The [HTTP clients guide](/languages/http-client/) explains the protocol side (status codes, timeouts, keep-alive). This page is about using Requests well.

## The mental model

**A call is method + URL + options, and returns a `Response`.** `requests.get(url, params={"page": 2}, headers=..., timeout=5)`. The response has `.status_code`, `.headers`, `.text`, `.content` (bytes) and `.json()`.

**A `Session` is a client you reuse.** It keeps headers, cookies and auth that apply to every call, and it keeps TCP connections open between calls. Calling the top-level `requests.get` repeatedly opens a new connection every time; a session reuses one. Create one session per service you talk to.

**Errors come in two kinds.** Network failures (refused connection, timeout, DNS) raise exceptions such as `requests.ConnectionError` and `requests.Timeout`. An HTTP error response (404, 500) does **not** raise; it's a normal response with a status code. Call `resp.raise_for_status()` to turn 4xx and 5xx into `requests.HTTPError`.

**There is no default timeout.** Without `timeout=`, a call to a server that accepts the connection and never answers waits forever. Pass a timeout on every call: one number, or `(connect, read)`.

**Retries live in the adapter.** A session sends requests through an `HTTPAdapter`. Mounting one with a `urllib3` `Retry` policy adds automatic retries with backoff for chosen status codes.

## A complete example

A small local API stands in for a real service, so the program runs anywhere: it serves paginated users, an endpoint that fails twice with 503 before succeeding, a slow endpoint and a CSV download, and it requires a bearer token. The client is a session with shared headers and a retry policy, used the way you'd use it against a real API.

```python
import json
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, urlparse

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# A tiny local API so the example runs anywhere: paginated users, an
# endpoint that fails twice before working, a slow one and a download.
USERS = [{"id": i, "name": n} for i, n in enumerate(["Ada", "Grace", "Linus", "Ken", "Barbara"], 1)]
flaky_calls = 0


class QuietServer(ThreadingHTTPServer):
    def handle_error(self, request, client_address):
        pass  # the client hanging up on /slow is expected


class FakeAPI(BaseHTTPRequestHandler):
    def log_message(self, *args):  # keep the output quiet
        pass

    def reply(self, status, body, headers=None):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        for k, v in (headers or {"Content-Type": "application/json"}).items():
            self.send_header(k, v)
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        global flaky_calls
        url = urlparse(self.path)
        if self.headers.get("Authorization") != "Bearer t0ken":
            return self.reply(401, {"error": "unauthorized"})
        if url.path == "/users":
            page = int(parse_qs(url.query).get("page", ["1"])[0])
            items = USERS[(page - 1) * 2: page * 2]
            next_page = page + 1 if page * 2 < len(USERS) else None
            return self.reply(200, {"items": items, "next_page": next_page})
        if url.path == "/flaky":
            flaky_calls += 1
            if flaky_calls <= 2:
                return self.reply(503, {"error": "try again"})
            return self.reply(200, {"ok": True, "attempt": flaky_calls})
        if url.path == "/slow":
            threading.Event().wait(2)
            return self.reply(200, {"ok": True})
        if url.path == "/report.csv":
            rows = b"".join(b"%d,item-%d\n" % (i, i) for i in range(10_000))
            return self.reply(200, rows, {"Content-Type": "text/csv"})
        self.reply(404, {"error": "not found"})


def make_session(token: str) -> requests.Session:
    """One Session per service: shared headers, connection reuse, retries."""
    session = requests.Session()
    session.headers.update({"Authorization": f"Bearer {token}",
                            "User-Agent": "tutorial-client/1.0"})
    retry = Retry(
        total=3,
        backoff_factor=0.1,                     # wait 0.1 s, 0.2 s, 0.4 s
        status_forcelist=[429, 502, 503, 504],  # retry these responses
        allowed_methods=["GET", "HEAD"],        # only methods safe to repeat
        read=False,  # a read timeout raises at once instead of retrying
    )
    session.mount("http://", HTTPAdapter(max_retries=retry))
    session.mount("https://", HTTPAdapter(max_retries=retry))
    return session


def all_users(session: requests.Session, base: str) -> list[dict]:
    users, page = [], 1
    while page is not None:
        resp = session.get(f"{base}/users", params={"page": page}, timeout=5)
        resp.raise_for_status()
        body = resp.json()
        users.extend(body["items"])
        page = body["next_page"]
    return users


if __name__ == "__main__":
    server = QuietServer(("127.0.0.1", 0), FakeAPI)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{server.server_port}"

    with make_session("t0ken") as s:
        print("users:", [u["name"] for u in all_users(s, base)])

        resp = s.get(f"{base}/flaky", timeout=5)
        print("flaky:", resp.status_code, resp.json())

        try:
            s.get(f"{base}/slow", timeout=(3, 0.5))  # (connect, read) seconds
        except requests.Timeout:
            print("slow: gave up after 0.5 s")

        resp = s.get(f"{base}/missing", timeout=5)
        try:
            resp.raise_for_status()
        except requests.HTTPError as err:
            print("missing:", err.response.status_code, err.response.json())

        # Stream a download to disk in chunks instead of holding it in memory.
        size = 0
        with s.get(f"{base}/report.csv", stream=True, timeout=5) as resp:
            resp.raise_for_status()
            for chunk in resp.iter_content(chunk_size=16_384):
                size += len(chunk)  # real code: out_file.write(chunk)
        print("downloaded", size, "bytes")

    resp = requests.get(f"{base}/users", timeout=5)  # no token
    print("without token:", resp.status_code, resp.json())
    server.shutdown()
# users: ['Ada', 'Grace', 'Linus', 'Ken', 'Barbara']
# flaky: 200 {'ok': True, 'attempt': 3}
# slow: gave up after 0.5 s
# missing: 404 {'error': 'not found'}
# downloaded 147780 bytes
# without token: 401 {'error': 'unauthorized'}
```

The `/flaky` line says `attempt: 3`: the server answered 503 twice, and the retry policy waited and tried again without the calling code knowing. The `/slow` call shows why the policy sets `read=False`. A read timeout means the server got the request and is slow; retrying sends it again (possibly doing the work twice) and waits three times as long. Worse, when retries of a timeout run out, urllib3 reports it as `ConnectionError`, not `Timeout`, so your `except requests.Timeout` wouldn't catch it.

The download uses `stream=True` with `iter_content`, so only 16 KB is in memory at a time however big the file is. Without `stream=True`, Requests reads the whole body into memory before returning.

## Mistakes that bite

- **No timeout.** The single most common production bug with Requests. A hung server hangs your program, your worker or your whole queue. Always pass `timeout=`.
- **Forgetting `raise_for_status()`.** A 500 response with an HTML error page reaches `.json()`, which then fails with a confusing decode error, or worse, your code treats an error body as data.
- **A new connection per call.** Top-level `requests.get` in a loop opens a fresh TCP (and TLS) connection each time. Use a `Session`; it can make a loop of calls several times faster.
- **Retrying requests that aren't safe to repeat.** Retrying a `POST` that charged a card might charge it twice. Keep `allowed_methods` to `GET`/`HEAD`/`PUT`/`DELETE`, or use an idempotency key the server understands.
- **`verify=False`.** Turning off certificate checks to silence an error lets anyone on the network read and change your traffic. Fix the certificate bundle instead (`verify="/path/to/ca.pem"` or the `REQUESTS_CA_BUNDLE` variable).
- **Calling Requests from async code.** Inside an `async def` handler, `requests.get` blocks the event loop and stalls every other task. Use [HTTPX](/languages/frameworks/python/httpx/) or aiohttp there.
- **Logging whole requests.** Headers often carry tokens. Log the method, URL path, status and timing, not `Authorization`.

## When to use it

Use Requests in synchronous code: scripts, command-line tools, cron jobs, data pipelines, Django and Flask views, and tests. It's stable, documented everywhere, and nearly every API's Python examples use it.

Look elsewhere when you're in async code, when you need HTTP/2, or when you want strict typing and timeouts that are on by default.

## Alternatives

| Option | Choose it when |
| --- | --- |
| [HTTPX](/languages/frameworks/python/httpx/) | You want the same style plus async support, HTTP/2 and default timeouts |
| aiohttp | Async-only code that needs a mature client (and server) with high concurrency |
| `urllib.request` | You can't add a dependency; fine for a simple GET, awkward for anything more |
| urllib3 | You want the lower-level pool that Requests is built on, with less overhead |
| A generated SDK | The service publishes an official client (Stripe, AWS boto3); it handles auth and paging |

## Check yourself

<details class="check">
<summary>A server returns 404 with a JSON error body. Does requests.get raise?</summary>
<p>No. HTTP error responses are normal Response objects. Only resp.raise_for_status() turns 4xx and 5xx into requests.HTTPError.</p>
</details>

<details class="check">
<summary>Why does the example create a Session instead of calling requests.get each time?</summary>
<p>The session sends the token and User-Agent on every call, carries the retry policy, and reuses open connections instead of opening a new TCP and TLS connection per request.</p>
</details>

<details class="check">
<summary>Why are POST requests left out of the retry policy?</summary>
<p>A POST usually creates or changes something. If the first attempt reached the server and only the response was lost, retrying would do it twice. Only methods that are safe to repeat are retried automatically.</p>
</details>
