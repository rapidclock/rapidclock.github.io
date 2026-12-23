---
title: "HTTP"
description: Read a conversation between a browser and a web server word for word, find out where the time goes, and know from the status code who has to fix it.
level: Intermediate
time: 30 min
prereqs:
  - /networking/transport/tcp-connections/
  - /networking/services/tls/
next:
  - /networking/tools/curl/
  - /networking/machines/load-balancers/
---

## The problem

A user reports: "The site is broken." You open it, and it says `502 Bad Gateway`. A second user sees `504 Gateway Timeout`, a third one an old version of the page, and a fourth only a white page that loads for ever.

DNS is right, and TCP and TLS work. So the network has done its job, some would say, and it is a matter for the developers. But four different people would have to look at these four problems, in four different places. **Can you tell from the answer alone where the fault is?**

## Building the idea

### Step 1: A question in plain text

HTTP is a conversation in readable words. The browser opens a TCP connection and writes:

```text
GET /menu HTTP/1.1
Host: www.harbor.example

```

A **method** (what do you want to do?), a **path** (with what?), and then lines with details, called **headers**. An empty line says: I have finished.

`Host` is there because one server often looks after many sites. Without it, the server would not know which one is meant. DNS has already turned the name into an address, and the address alone does not say it any more.

The most important methods are `GET` (give me), `POST` (here is something new), `PUT` (store this here), `DELETE`, and `HEAD` (as GET, but only the headers).

### Step 2: The answer begins with a number

```text
HTTP/1.1 200 OK
Content-Type: text/html
Content-Length: 16

<h1>Harbor</h1>
```

The first digit of the **status code** says who has something to do now:

- **2xx**: it worked.
- **3xx**: look elsewhere, or use what you have.
- **4xx**: **you**, the one asking, made a mistake. Wrong path, not logged in, too many questions.
- **5xx**: **I**, the server, have a problem.

`Content-Length` is the answer to a problem that you know from [the TCP pages](/networking/transport/ports-and-udp/). TCP delivers a stream of bytes without borders. The browser has to know where this answer ends and the next begins.

### Step 3: Who says 502?

Between the browser and the program that makes the page there is often a **reverse proxy**: a server that takes in all questions and passes them on to the right program. It produces three codes of its own:

- **502 Bad Gateway**: I asked the program behind me, and got a refusal or nonsense. It is probably not running.
- **503 Service Unavailable**: I have nobody to ask at the moment, or I am overloaded.
- **504 Gateway Timeout**: I asked, and it has not replied in time. It is running and hangs, or its packets get lost.

This is a diagnosis from the proxy's point of view. It is the same difference as between "refused" and "timed out" in TCP, only one step further back.

### Step 4: Don't ask twice

The fastest question is the one you do not ask. The server may say how long an answer stays good: `Cache-Control: max-age=60`. For this minute the browser uses its own copy, and no packet leaves the machine.

After that it asks, but politely: "I have the version with the mark `6b2b0387-10`. Is it still right?" The mark is the **ETag**. If nothing has changed, the server replies `304 Not Modified`, without the content. That still costs a round trip, but no bytes.

Now you know two reasons why someone sees an old page. And you know the two places where you have to look: their browser, and any cache in between.

### Step 5: One line, many questions

A page consists of a hundred files. A new connection for each would cost a hundred handshakes. So the connection stays open, and one question follows another. This is HTTP/1.1.

But a slow answer holds up everyone behind it. Browsers opened six connections to get around it. **HTTP/2** does better. It puts the messages into small numbered pieces and sends many conversations through **one** connection at the same time. Its weakness lies one layer below. TCP keeps the order, and a single lost packet stops all of them. That is what **HTTP/3** solves with [QUIC](/networking/transport/quic/).

The words are the same in all three: methods, paths, headers, codes. Only the packing changes. `curl` shows you the same thing in each case.

### Step 6: Where does the time go?

A page needs 800 ms. It is made up of parts that follow one another:

1. Name to address (DNS).
2. TCP handshake: one round trip.
3. TLS handshake: one round trip.
4. Question and **first byte**: one round trip *and the server's thinking time*.
5. The rest of the content.

If you know the round trip time from `ping`, you can check every one of these numbers. If the first byte takes 500 ms and the round trip 24, the server has been thinking for about 476 ms, and no better network in the world will change that.

## What people get wrong

- **"404 means that the server is unreachable."** On the contrary. It answered, and it says that it does not have this page.
- **"A 5xx is a network problem."** The answer came through the network. The one that wrote it has a problem, or the one behind it.
- **"HTTPS is a different protocol."** It is HTTP inside TLS, on port 443 instead of 80.
- **"The site is up: I get a 200."** Some applications send 200 with the text "an error has occurred". Look at the content.
- **"A redirect is one question."** It is two, and if it leads to another name, it needs DNS, TCP and TLS all over again.

## Try it yourself

{% include viz.html type="message-ladder" group="http" title="A page, first over HTTP/1.1 and then over HTTP/2" %}

1. How many round trips pass until the first byte of the page arrives?
2. What is saved when the second file is fetched over the same connection?
3. Which part would a faster line improve, and which would it not?

## See it for real

HTTP is so simple that you can type it. `nc` opens the TCP connection, and `printf` supplies the words:

```text
laptop$ printf 'GET / HTTP/1.1\r\nHost: www.harbor.example\r\nConnection: close\r\n\r\n' | nc 192.0.2.80 80
HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
Date: Tue, 22 Dec 2026 23:11:59 GMT
Content-Type: text/html
Content-Length: 16
Last-Modified: Tue, 22 Dec 2026 23:11:03 GMT
Connection: close
ETag: "6b2b0387-10"
Accept-Ranges: bytes

<h1>Harbor</h1>
```

A page that has moved, and one that does not exist. `-I` asks for the headers only:

```text
laptop$ curl -sI http://www.harbor.example/old
HTTP/1.1 301 Moved Permanently
Server: nginx/1.24.0 (Ubuntu)
Date: Tue, 22 Dec 2026 23:11:55 GMT
Content-Type: text/html
Content-Length: 178
Location: http://www.harbor.example/
Connection: keep-alive
```

```text
laptop$ curl -sI http://www.harbor.example/nothing
HTTP/1.1 404 Not Found
```

Asking politely, with the mark from last time:

```text
laptop$ curl -si -H 'If-None-Match: "6b2b0387-10"' http://www.harbor.example/
HTTP/1.1 304 Not Modified
Server: nginx/1.24.0 (Ubuntu)
Date: Tue, 22 Dec 2026 23:12:01 GMT
Last-Modified: Tue, 22 Dec 2026 23:11:03 GMT
Connection: keep-alive
ETag: "6b2b0387-10"
```

There is no content, and no `Content-Length`. And where the time goes, for two questions over the same connection:

```text
laptop$ curl -s -o /dev/null -w "$FORMAT" --cacert ca.crt https://www.harbor.example/ https://www.harbor.example/api/health
dns 0.066510  connect 0.094892  tls 0.359108  first byte 0.428497  total 0.439543  http/2
dns 0.002103  connect 0.000000  tls 0.000000  first byte 0.036259  total 0.036893  http/2
```

`FORMAT` holds the names of the times that curl should print. The [curl page](/networking/tools/curl/) has it ready to copy.

The second question needed no DNS, no TCP and no TLS. It cost one round trip of about 25 ms, and a little work. Each number is the time *up to* that point, so you have to subtract: TCP took 28 ms. TLS took 264 ms, which is far too much. Our lab runs on an emulated machine that calculates slowly. On a real one, it would be about one round trip.

## Build it by hand

You will build a web server that copes with half-finished questions, and a browser that remembers. Six visits, five questions, and one of them brings a new page. It is about 95 lines.

### Build 1: Where does a message end?

```python
def split(data: bytes) -> tuple[str, dict[str, str], bytes, bytes] | None:
    """Take one message off the front of what has arrived. None: it is not complete yet."""
    head, mark, rest = data.partition(b"\r\n\r\n")
    if not mark:
        return None
    first, *lines = head.decode().split("\r\n")
    headers = {k.strip().lower(): v.strip() for k, v in (line.split(":", 1) for line in lines)}
    size = int(headers.get("content-length", 0))
    if len(rest) < size:
        return None
    return first, headers, rest[:size], rest[size:]
```

This is the most important function on the page. TCP does not care about your messages. Whoever forgets that has a program that works on their own computer and fails on a slow line.

### Build 2: The site

```python
class Site:
    def __init__(self) -> None:
        self.pages = {"/": "<h1>Harbor</h1>", "/logo": "(a picture)"}
        self.moved = {"/old": "/"}

    def answer(self, method: str, path: str, headers: dict[str, str]) -> tuple[int, dict[str, str], str]:
        if "host" not in headers:
            return 400, {}, "which site do you mean?"
        if path in self.moved:
            return 301, {"Location": self.moved[path]}, ""
        if path not in self.pages:
            return 404, {}, "no such page"
        if method not in ("GET", "HEAD"):
            return 405, {"Allow": "GET, HEAD"}, ""
        body = self.pages[path]
        tag = hashlib.sha256(body.encode()).hexdigest()[:8]
        extra = {"ETag": tag, "Cache-Control": "max-age=60"}
        if headers.get("if-none-match") == tag:
            return 304, extra, ""                          # you have it already
        return 200, extra, "" if method == "HEAD" else body
```

### Build 3: One connection

```python
WORDS = {200: "OK", 301: "Moved Permanently", 304: "Not Modified", 400: "Bad Request", 404: "Not Found", 405: "Method Not Allowed"}


class Connection:
    """The server's end of one TCP connection. Bytes arrive in pieces of any size."""

    def __init__(self, site: Site) -> None:
        self.site, self.waiting, self.open = site, b"", True

    def bytes_arrive(self, data: bytes) -> bytes:
        self.waiting += data
        out = b""
        while self.open and (message := split(self.waiting)):
            first, headers, _, self.waiting = message
            method, path, _ = first.split(" ")
            status, extra, body = self.site.answer(method, path, headers)
            self.open = headers.get("connection") != "close"
            extra = {"Content-Length": str(len(body)), **extra}
            lines = [f"HTTP/1.1 {status} {WORDS[status]}", *(f"{k}: {v}" for k, v in extra.items())]
            out += ("\r\n".join(lines) + "\r\n\r\n" + body).encode()
        return out
```

### Build 4: The browser

```python
class Browser:
    def __init__(self, site: Site) -> None:
        self.line, self.saved, self.sent = Connection(site), {}, 0

    def get(self, path: str, now: int) -> str:
        old = self.saved.get(path)
        if old and now < old["until"]:
            return "from my own copy, nothing sent"
        ask = f"GET {path} HTTP/1.1\r\nHost: www.harbor.example\r\n" + (f"If-None-Match: {old['tag']}\r\n" if old else "") + "\r\n"
        self.sent += 1
        first, headers, body, _ = split(self.line.bytes_arrive(ask.encode()))
        status = int(first.split()[1])
        if status == 301:
            return f"moved, so I ask for {headers['location']}: " + self.get(headers["location"], now)
        if status == 304:
            body = old["body"]
        if "etag" in headers:
            self.saved[path] = {"tag": headers["etag"], "until": now + 60, "body": body}
        return f"{status}, {len(body)} bytes" + (", my old copy is still right" if status == 304 else " received")
```

### Build 5: A visit

```python
line = Connection(Site())
print(line.bytes_arrive(b"GET / HTTP/1.1\r\nHo"), "(only half a question so far)")
print(line.bytes_arrive(b"st: www.harbor.example\r\n\r\nGET /nothing HTTP/1.1\r\nHost: x\r\n\r\n").decode())

print("\n\na browser, one connection")
site = Site()
b = Browser(site)
for now, path in ((0, "/old"), (10, "/"), (70, "/"), (80, "/logo")):
    print(f"  t={now:3} {path:6} {b.get(path, now)}")
site.pages["/"] = "<h1>Harbor, new</h1>"
for now in (100, 140):
    print(f"  t={now:3} /      {b.get('/', now)}")
print("  questions sent:", b.sent)
```

### Check it

```text
b'' (only half a question so far)
HTTP/1.1 200 OK
Content-Length: 15
ETag: c6bf9c81
Cache-Control: max-age=60

<h1>Harbor</h1>HTTP/1.1 404 Not Found
Content-Length: 12

no such page


a browser, one connection
  t=  0 /old   moved, so I ask for /: 200, 15 bytes received
  t= 10 /      from my own copy, nothing sent
  t= 70 /      304, 15 bytes, my old copy is still right
  t= 80 /logo  200, 11 bytes received
  t=100 /      from my own copy, nothing sent
  t=140 /      200, 20 bytes received
  questions sent: 5
```

- The first half of the question brings no answer. The server waits.
- Then one and a half questions arrive at once, and it gives two answers.
- At t=70 the copy is too old, and is confirmed with a 304: a question without a delivery.
- At t=100 the page has already changed, but the browser still shows the old one. Its copy is good until t=130. This is exactly the complaint "I still see the old page".
- **Break it on purpose:** in `split`, remove the check `if len(rest) < size`. Nothing happens here, because GET has no content. Then send a `POST` with `Content-Length: 5` and only two of the five bytes. The server answers a question that it has not read to the end.

### Take it further

1. Add a `Cache-Control: no-store` for one path. What must the browser do?
2. Write a proxy: a `Site` that asks another `Connection`. When does it say 502, when 504?
3. Answers can also come without a `Content-Length`, in pieces with their own length (`Transfer-Encoding: chunked`). Extend `split`. Two servers that disagree on where a message ends can be tricked. This attack is called request smuggling.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
server, for each connection:
  collect bytes until an empty line, and then as many as Content-Length says
  answer: number, headers, empty line, content
  keep the connection open for the next question

browser, for each path:
  copy still good?          use it, ask nobody
  copy too old, has a mark? ask "still this one?"; 304: keep it, 200: replace it
  301 / 302?                ask again at the new place
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib


def split(data: bytes) -> tuple[str, dict[str, str], bytes, bytes] | None:
    """Take one message off the front of what has arrived. None: it is not complete yet."""
    head, mark, rest = data.partition(b"\r\n\r\n")
    if not mark:
        return None
    first, *lines = head.decode().split("\r\n")
    headers = {k.strip().lower(): v.strip() for k, v in (line.split(":", 1) for line in lines)}
    size = int(headers.get("content-length", 0))
    if len(rest) < size:
        return None
    return first, headers, rest[:size], rest[size:]


class Site:
    def __init__(self) -> None:
        self.pages = {"/": "<h1>Harbor</h1>", "/logo": "(a picture)"}
        self.moved = {"/old": "/"}

    def answer(self, method: str, path: str, headers: dict[str, str]) -> tuple[int, dict[str, str], str]:
        if "host" not in headers:
            return 400, {}, "which site do you mean?"
        if path in self.moved:
            return 301, {"Location": self.moved[path]}, ""
        if path not in self.pages:
            return 404, {}, "no such page"
        if method not in ("GET", "HEAD"):
            return 405, {"Allow": "GET, HEAD"}, ""
        body = self.pages[path]
        tag = hashlib.sha256(body.encode()).hexdigest()[:8]
        extra = {"ETag": tag, "Cache-Control": "max-age=60"}
        if headers.get("if-none-match") == tag:
            return 304, extra, ""                          # you have it already
        return 200, extra, "" if method == "HEAD" else body


WORDS = {200: "OK", 301: "Moved Permanently", 304: "Not Modified", 400: "Bad Request", 404: "Not Found", 405: "Method Not Allowed"}


class Connection:
    """The server's end of one TCP connection. Bytes arrive in pieces of any size."""

    def __init__(self, site: Site) -> None:
        self.site, self.waiting, self.open = site, b"", True

    def bytes_arrive(self, data: bytes) -> bytes:
        self.waiting += data
        out = b""
        while self.open and (message := split(self.waiting)):
            first, headers, _, self.waiting = message
            method, path, _ = first.split(" ")
            status, extra, body = self.site.answer(method, path, headers)
            self.open = headers.get("connection") != "close"
            extra = {"Content-Length": str(len(body)), **extra}
            lines = [f"HTTP/1.1 {status} {WORDS[status]}", *(f"{k}: {v}" for k, v in extra.items())]
            out += ("\r\n".join(lines) + "\r\n\r\n" + body).encode()
        return out


class Browser:
    def __init__(self, site: Site) -> None:
        self.line, self.saved, self.sent = Connection(site), {}, 0

    def get(self, path: str, now: int) -> str:
        old = self.saved.get(path)
        if old and now < old["until"]:
            return "from my own copy, nothing sent"
        ask = f"GET {path} HTTP/1.1\r\nHost: www.harbor.example\r\n" + (f"If-None-Match: {old['tag']}\r\n" if old else "") + "\r\n"
        self.sent += 1
        first, headers, body, _ = split(self.line.bytes_arrive(ask.encode()))
        status = int(first.split()[1])
        if status == 301:
            return f"moved, so I ask for {headers['location']}: " + self.get(headers["location"], now)
        if status == 304:
            body = old["body"]
        if "etag" in headers:
            self.saved[path] = {"tag": headers["etag"], "until": now + 60, "body": body}
        return f"{status}, {len(body)} bytes" + (", my old copy is still right" if status == 304 else " received")


if __name__ == "__main__":
    line = Connection(Site())
    print(line.bytes_arrive(b"GET / HTTP/1.1\r\nHo"), "(only half a question so far)")
    print(line.bytes_arrive(b"st: www.harbor.example\r\n\r\nGET /nothing HTTP/1.1\r\nHost: x\r\n\r\n").decode())

    print("\n\na browser, one connection")
    site = Site()
    b = Browser(site)
    for now, path in ((0, "/old"), (10, "/"), (70, "/"), (80, "/logo")):
        print(f"  t={now:3} {path:6} {b.get(path, now)}")
    site.pages["/"] = "<h1>Harbor, new</h1>"
    for now in (100, 140):
        print(f"  t={now:3} /      {b.get('/', now)}")
    print("  questions sent:", b.sent)
```

</div>
</div>

## When it breaks

| What you see | Who is speaking | Where to look |
| --- | --- | --- |
| No answer at all, `timed out` | Nobody. No HTTP yet | Network, firewall, [cannot connect](/networking/diagnosis/cannot-connect/) |
| `Empty reply from server` | The server took the question and hung up | Its log. HTTP spoken to an HTTPS port? |
| 301 again and again, `too many redirects` | Proxy and application disagree, usually about http and https | `curl -sIL` shows the circle |
| 400 | The first server | `Host` header, too many cookies |
| 401, 403 | The application or a filter in front | Who are you? May you do this? |
| 429 | A limit | You ask too often |
| 502 | The proxy | Is the program behind it running? |
| 503 | The proxy | Health checks, overload, maintenance |
| 504 | The proxy | The program is slow, or packets between them get lost |
| Old content | A cache | `Age` and `Cache-Control` in the answer |
| White page, everything 200 | The program in the browser | The browser's own tools, not the network |

## Check yourself

<details class="check">
<summary>The proxy says 502 to everyone. On the proxy, <code>nc -zv 10.0.0.7 8080</code> says "refused". What do you do?</summary>
<p>The machine 10.0.0.7 is reachable, and nothing listens on port 8080. Go there and look with <code>ss -ltnp</code> whether the program is running, and on which address. If it listens on 127.0.0.1 only, the proxy cannot reach it.</p>
</details>

<details class="check">
<summary>dns 0.004, connect 0.029, tls 0.055, first byte 1.930, total 1.935. What is slow?</summary>
<p>The server. A round trip takes about 25 ms. Between the end of TLS and the first byte there are 1,875 ms, of which only 25 belong to the network. Ask the developers about the database.</p>
</details>

<details class="check">
<summary>dns 5.012, connect 5.037, tls 5.063, first byte 5.095. And now?</summary>
<p>DNS. Five seconds are typical: the first name server does not reply, and after five seconds the second is asked. Test each server from <code>/etc/resolv.conf</code> with <code>dig @</code>.</p>
</details>

<details class="check">
<summary>You have corrected the page. Colleagues see the new one, and customers the old one for another hour. The browser is not the reason, because it also happens on a new device. What is?</summary>
<p>A cache between them, such as a content delivery network. It has kept the answer for as long as your <code>Cache-Control</code> allowed. Look for an <code>Age</code> header. Clear it there, and in future give files a new name with every version.</p>
</details>
