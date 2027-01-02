---
title: "HTTP"
description: Read a conversation between a browser and a web server word for word, find out where the time goes, and know from the status code who has to fix it.
level: Intermediate
time: 60 min
prereqs:
  - /networking/transport/tcp-connections/
  - /networking/services/tls/
next:
  - /networking/services/proxies/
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

`Content-Length` is the answer to a problem that you know from [TCP](/networking/transport/tcp-connections/). TCP delivers a stream of bytes without borders. The browser has to know where this answer ends and the next begins.

### Step 3: Who says 502?

Between the browser and the program that makes the page there is often a **reverse proxy**: a server that takes in all questions and passes them on to the right program. It produces three codes of its own:

- **502 Bad Gateway**: I asked the program behind me, and got a refusal or nonsense. It is probably not running.
- **503 Service Unavailable**: not now. I am overloaded, or switched off for maintenance, or I know that all the programs behind me are down. (In this last case HAProxy says 503, and nginx says 502.)
- **504 Gateway Timeout**: I asked, and it has not replied in time. It is running and hangs, or its packets get lost.

This is a diagnosis from the proxy's point of view. It is the same difference as between "refused" and "timed out" in TCP, only one step further back. The next page is all about [proxies](/networking/services/proxies/), on both sides of the line.

### Step 4: Don't ask twice

The fastest question is the one you do not ask. The server may say how long an answer stays good: `Cache-Control: max-age=60`. For this minute the browser uses its own copy, and no packet leaves the machine.

After that it asks, but politely: "I have the version with the mark `6b2b0387-10`. Is it still right?" The mark is the **ETag**. If nothing has changed, the server replies `304 Not Modified`, without the content. That still costs a round trip, but no bytes.

If the server says nothing about how long an answer stays good, the browser guesses. The usual guess is a tenth of the page's age: a page that was last changed ten days ago is used for another day without asking.

So there are two reasons why someone sees an old page:

- **Their own browser** has a copy that is still good, and asks nobody. Only this person is affected. Reloading with Ctrl+F5 asks again.
- **A cache on the way** has a copy, for example the one of a content delivery network. Then *everybody* who comes through this cache sees the old page, on a new phone too. The header `Age: 1200` gives it away: this answer has been lying in a cache for 1,200 seconds.

Whatever you have allowed with `max-age`, you cannot take back. The copies are on other people's machines. This is why web sites give a changed picture or program a new name (`app.7f3a.js`), and allow only short times for the page that contains the names.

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

### Step 7: How does the server know that it is you again?

HTTP has no memory. Each question stands alone, and the server answers it without knowing the one before. But you log in once, and a hundred questions later you are still logged in. It can't be the address: a whole office shares one ([NAT](/networking/ip/nat/)), and your phone changes its own on the way home.

So the server gives you a slip of paper. In its answer to the login it writes `Set-Cookie: session=8f1c…`, and the browser puts `Cookie: session=8f1c…` on every later question to this site. That is all a **cookie** is: a text that the browser brings back unread. On the server, a list says who belongs to `8f1c…`.

It follows that **whoever has the slip is you**. No password is asked again. Three words protect it: `Secure` (send it only over HTTPS), `HttpOnly` (the programs in the page may not read it) and `SameSite` (do not send it along when another site asks).

It also explains a common fault. If two servers share the work and each has its own list, you are logged in on one and a stranger to the other. "I am logged out at random" is the typical complaint. The list has to be in a place that both can reach.

### Step 8: When the server wants to speak first

HTTP knows only question and answer. A chat needs something else: a message arrives when somebody else writes it, and not when you ask. Asking every second would work, and it would be a waste.

With **WebSocket**, the browser asks an ordinary question that contains `Upgrade: websocket`. The server replies `101 Switching Protocols`. From then on the TCP connection is no longer used for HTTP. Both sides send short messages whenever they like.

For the network, this is a connection that stays open for hours and is often silent. You know [what happens to silent connections](/networking/transport/tcp-connections/): a NAT, a firewall or a proxy forgets them. nginx, for instance, hangs up after 60 silent seconds. This is why such programs send a small sign of life every 30 seconds or so.

## What people get wrong

- **"404 means that the server is unreachable."** On the contrary. It answered, and it says that it does not have this page.
- **"A 5xx is a network problem."** The answer came through the network. The one that wrote it has a problem, or the one behind it.
- **"HTTPS is a different protocol."** It is HTTP inside TLS, on port 443 instead of 80.
- **"The site is up: I get a 200."** Some applications send 200 with the text "an error has occurred". Look at the content.
- **"A redirect is one question."** It is two, and if it leads to another name, it needs DNS, TCP and TLS all over again.

## Try it yourself

{% include viz.html type="message-ladder" group="http" title="A page, first over HTTP/1.1 and then over HTTP/2" %}

1. How many round trips pass until the first byte of the page arrives? (One. The picture begins with an open connection. On a first visit, TCP and TLS come before it, with one round trip each.)
2. What is saved when the second file is fetched over the same connection? (Exactly these two round trips.)
3. Play both conversations to the end. HTTP/1.1 is done after 72 ms, HTTP/2 after 48. Where do the 24 ms come from, and would a line with more bandwidth bring them, too? (The second and the third question leave together, and that saves one round trip. More bandwidth brings a big file sooner, but it makes no round trip shorter.)

## See it for real

### Type it yourself

HTTP is so simple that you can type it. `nc` opens the TCP connection to [the lab's](/networking/foundations/the-lab/) web server, and `printf` supplies the words:

```text
laptop$ printf 'GET / HTTP/1.1\r\nHost: www.harbor.example\r\nConnection: close\r\n\r\n' | nc 192.0.2.80 80
HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
Date: Thu, 24 Dec 2026 11:13:06 GMT
Content-Type: text/html
Content-Length: 16
Last-Modified: Thu, 24 Dec 2026 11:12:58 GMT
Connection: close
ETag: "6b2cfe3a-10"
Accept-Ranges: bytes

<h1>Harbor</h1>
```

A page that has moved, and one that does not exist. `-I` asks for the headers only:

```text
laptop$ curl -sI http://www.harbor.example/old
HTTP/1.1 301 Moved Permanently
Server: nginx/1.24.0 (Ubuntu)
Date: Thu, 24 Dec 2026 11:13:07 GMT
Content-Type: text/html
Content-Length: 178
Location: http://www.harbor.example/
Connection: keep-alive
laptop$ curl -sI http://www.harbor.example/nothing
HTTP/1.1 404 Not Found
...
```

Asking politely, with the mark from last time. Take the ETag from your own answer above, because it is different in every lab:

```text
laptop$ curl -si -H 'If-None-Match: "6b2cfe3a-10"' http://www.harbor.example/
HTTP/1.1 304 Not Modified
Server: nginx/1.24.0 (Ubuntu)
Date: Thu, 24 Dec 2026 11:13:10 GMT
Last-Modified: Thu, 24 Dec 2026 11:12:58 GMT
Connection: keep-alive
ETag: "6b2cfe3a-10"
```

There is no content, and no `Content-Length`.

### Where does the time go?

curl can print when each part was finished. Two questions over the same connection:

```text
laptop$ curl -s -o /dev/null -w 'dns %{time_namelookup}  connect %{time_connect}  tls %{time_appconnect}  first byte %{time_starttransfer}  total %{time_total}\n' https://www.harbor.example/ https://www.harbor.example/api/health
dns 0.033786  connect 0.061790  tls 0.347951  first byte 0.402385  total 0.407464
{"ok":true}
dns 0.001486  connect 0.000000  tls 0.000000  first byte 0.028289  total 0.028577
laptop$ ping -c 3 -q www.harbor.example
PING www.harbor.example (2001:db8:80::80) 56 data bytes

--- www.harbor.example ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2004ms
rtt min/avg/max/mdev = 23.676/25.379/28.567/2.255 ms
```

(`-o /dev/null` throws only the first page away. That is why the second one is visible.)

Each number is the time *up to* that point, so you have to subtract. TCP took 62 − 34 = 28 ms, one round trip. TLS took 286 ms, which is far too much. The lab for this recording ran on an emulated machine that calculates slowly. On a real one, it would be about one round trip. The second question needed no DNS, no TCP and no TLS, and was answered after 28 ms.

### Put a program behind the web server

Most sites are not files. A program makes the pages, and the web server stands in front of it as a reverse proxy. You will build this now, in order to break it afterwards. First the program. (Python's little web server does the job. `&` lets it run in the background, and `--bind 127.0.0.1` means that only this machine can reach it.)

```text
web$ mkdir -p /tmp/shop; echo "today: soup" > /tmp/shop/index.html
web$ cd /tmp/shop; python3 -m http.server 8080 --bind 127.0.0.1 > /dev/null 2>&1 &
```

Then one line in the web server's settings. You can write it with an editor. This `sed` puts it below the line that begins with `root`:

```text
web$ sed -i 's|root /run/netlab/www;|&\n    location /shop/ { proxy_pass http://127.0.0.1:8080/; proxy_read_timeout 2s; }|' /run/netlab/nginx.conf
web$ grep -A1 root.*www /run/netlab/nginx.conf
    root /run/netlab/www;
    location /shop/ { proxy_pass http://127.0.0.1:8080/; proxy_read_timeout 2s; }
$ sudo ./netlab.sh reload nginx
laptop$ curl -s http://www.harbor.example/shop/
today: soup
```

`proxy_pass` says where to ask, and `proxy_read_timeout` how long to wait for the answer (without this line: 60 seconds). On a server of your own, the settings are in `/etc/nginx/`. There, always type `sudo nginx -t` before you reload. It reads the new settings and reports typing mistakes while the old ones are still in use.

### The program is dead: 502

Who is listening on port 8080? The last column says it, and also the number of the process (`pid`). Yours is another one. Kill it:

```text
web$ ss -ltnp 'sport = :8080'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      5          127.0.0.1:8080      0.0.0.0:*    users:(("python3",pid=41059,fd=3))
web$ kill 41059
laptop$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://www.harbor.example/shop/
502 after 0.095624 s
```

502, and at once. **Find it.** The one who wrote the 502 is the proxy, so ask the proxy. Its log has the reason in words, and `ss` confirms it:

```text
web$ tail -1 /run/netlab/nginx/error.log
2026/12/24 11:13:22 [error] 41075#41075: *9 connect() failed (111: Connection refused) while connecting to upstream, client: 2001:db8:10::20, server: www.harbor.example, request: "GET /shop/ HTTP/1.1", upstream: "http://127.0.0.1:8080/", host: "www.harbor.example"
web$ ss -ltnp 'sport = :8080'
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
```

`Connection refused` while connecting to the *upstream*, which is nginx's word for the program behind it. `ss` shows an empty list: nobody listens there. **Repair it and prove it:** start the program again, and ask for the page.

```text
web$ cd /tmp/shop; python3 -m http.server 8080 --bind 127.0.0.1 > /dev/null 2>&1 &
laptop$ curl -s http://www.harbor.example/shop/
today: soup
```

At work, do not stop here. A program does not die without a reason. Its own log says why, and a service manager such as systemd should start it again by itself: `Restart=on-failure` in the unit does it.

### The program hangs: 504

This one is worse. The program is there, but it does not work. `kill -STOP` freezes a process without ending it. (Take the number from `ss -ltnp` again.)

```text
web$ kill -STOP 41101
laptop$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://www.harbor.example/shop/
504 after 2.101123 s
```

504, and only after the two seconds that you allowed. **Find it:**

```text
web$ tail -1 /run/netlab/nginx/error.log
2026/12/24 11:13:30 [error] 41075#41075: *13 upstream timed out (110: Connection timed out) while reading response header from upstream, client: 2001:db8:10::20, server: www.harbor.example, request: "GET /shop/ HTTP/1.1", upstream: "http://127.0.0.1:8080/", host: "www.harbor.example"
web$ ss -ltnp 'sport = :8080'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 1      5          127.0.0.1:8080      0.0.0.0:*    users:(("python3",pid=41101,fd=3))
web$ ps -o pid,stat,args -p 41101
    PID STAT COMMAND
  41101 T    python3 -m http.server 8080 --bind 127.0.0.1
```

Compare this with the last time. The log says `timed out` instead of `refused`. In `ss`, the program is listening, so "is it running?" would get the answer *yes*. But look at `Recv-Q`: one connection is waiting to be picked up, and nobody picks it up. The operating system has shaken hands with the proxy, and the program does not know anything about it. `T` in the list of processes means *stopped*.

**Repair it and prove it.** Here, let it go on. In real life you would restart it, after you have looked at what it was waiting for (often a database):

```text
web$ kill -CONT 41101
laptop$ curl -s http://www.harbor.example/shop/
today: soup
web$ ss -ltnp 'sport = :8080'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      5          127.0.0.1:8080      0.0.0.0:*    users:(("python3",pid=41101,fd=3))
```

The queue is empty again.

**A trap.** A program that hangs is rarely frozen like this one. Much more often it is awake, has taken the question, and now waits for somebody else: its database, or another service. Then `Recv-Q` is **0**, because the question *has* been picked up. Try it. This program is stuck for 20 seconds with every question:

```python
# slow.py: takes every question at once, and then waits for "its database"
import http.server, time

class Kitchen(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        time.sleep(20)
        self.send_response(200)
        self.end_headers()

http.server.ThreadingHTTPServer(("127.0.0.1", 8080), Kitchen).serve_forever()
```

Stop the old program (`kill` with its number), and start this one in its place:

```text
laptop$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://www.harbor.example/shop/
504 after 2.577634 s
web$ ss -ltnp 'sport = :8080'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      5          127.0.0.1:8080      0.0.0.0:*    users:(("python3",pid=112664,fd=3))
web$ ss -tnp 'sport = :8080'
State      Recv-Q Send-Q Local Address:Port Peer Address:Port Process
CLOSE-WAIT 1      0          127.0.0.1:8080    127.0.0.1:43240 users:(("python3",pid=112664,fd=4))
```

The first `ss` finds nothing wrong. The second one, without the `l`, shows the connections themselves. There is one, and it belongs to the program (`pid`), so the question has arrived and is being worked on. (`CLOSE-WAIT`: nginx has already given up and closed, and the program hasn't noticed.) So the next question is: what is *it* waiting for? Look at its log, and at the connections that it has opened itself: `ss -tnp | grep pid=112664`. The page about [a chain of machines](/networking/diagnosis/a-chain-of-machines/) goes on from here.

So the numbers have told you, from outside, what you would otherwise have to guess:

| | 502 | 504 |
| --- | --- | --- |
| When? | At once | After the proxy's patience, always the same time |
| Proxy's log | `refused` | `timed out` |
| `ss -ltnp` on the program's machine | Nobody listens | Somebody listens. `Recv-Q` above 0: it does not even pick up. 0: it has picked up and waits itself, and `ss -tnp` shows the connection |
| What helps | Start it, and find out why it died | Find out what it waits for |

### The slip of paper

Two more lines for the web server: one that hands out a seat, and one that reads the slip. (`$cookie_seat` is what the browser has brought along.)

```text
web$ sed -i 's|root /run/netlab/www;|&\n    location = /login { add_header Set-Cookie "seat=12; HttpOnly; Secure"; return 200 "hello\\n"; }\n    location = /me { return 200 "you have seat [$cookie_seat]\\n"; }|' /run/netlab/nginx.conf
web$ grep "location = /[lm]" /run/netlab/nginx.conf
    location = /login { add_header Set-Cookie "seat=12; HttpOnly; Secure"; return 200 "hello\n"; }
    location = /me { return 200 "you have seat [$cookie_seat]\n"; }
$ sudo ./netlab.sh reload nginx
```

Now four questions:

```text
laptop$ curl -s https://www.harbor.example/me
you have seat []
laptop$ curl -si --http1.1 -c /tmp/jar https://www.harbor.example/login
HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
Date: Thu, 24 Dec 2026 11:14:58 GMT
Content-Type: text/plain
Content-Length: 6
Connection: keep-alive
Set-Cookie: seat=12; HttpOnly; Secure

hello
laptop$ curl -s -b /tmp/jar https://www.harbor.example/me
you have seat [12]
laptop$ curl -s -b 'seat=1' https://www.harbor.example/me
you have seat [1]
```

`-c` writes the cookies into a file, and `-b` brings them along. The first question is from a stranger, the third one from somebody with a seat.

The last one is from a liar who has written seat 1 on the slip themselves, and the server believes it. This is why a real site never writes "seat 12" or "user 12" on it, but a long random number that nobody can guess, and looks up the rest in its own list.

Clean up: stop the program with `kill` and its number, and type `sudo ./netlab.sh fix`. It puts the web server's settings back.

## Build it by hand

You will build a web server that copes with half-finished questions, and a browser that remembers. Six visits, five questions, and one of them brings a new page. It is about 100 lines.

### Build 1: Where does a message end?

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
        tag = f'"{hashlib.sha256(body.encode()).hexdigest()[:8]}"'       # the quotation marks are part of it
        extra = {"ETag": tag, "Cache-Control": "max-age=60"}
        if headers.get("if-none-match") == tag:
            return 304, extra, ""                          # you have it already
        return 200, extra, body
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
            content = body.encode()                        # its length is counted in bytes, not in letters
            if status != 304:                              # no content, so no length either
                extra = {"Content-Length": str(len(content)), **extra}
            lines = [f"HTTP/1.1 {status} {WORDS[status]}", *(f"{k}: {v}" for k, v in extra.items())]
            out += ("\r\n".join(lines) + "\r\n\r\n").encode() + (b"" if method == "HEAD" else content)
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
            self.keep(path, headers, body, now)
        return f"{status}, {len(body)} bytes" + (", my old copy is still right" if status == 304 else " received")

    def keep(self, path: str, headers: dict[str, str], body: bytes, now: int) -> None:
        good_for = int(headers["cache-control"].removeprefix("max-age="))      # the server decides
        self.saved[path] = {"tag": headers["etag"], "until": now + good_for, "body": body}
```

### Build 5: Use it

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

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
b'' (only half a question so far)
HTTP/1.1 200 OK
Content-Length: 15
ETag: "c6bf9c81"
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
- **Break it on purpose:** in `split`, remove the check `if len(rest) < size`. Nothing happens here, because GET has no content. Then add `print(Connection(Site()).bytes_arrive(b"POST / HTTP/1.1\r\nHost: x\r\nContent-Length: 5\r\n\r\nab"))`: only two of the five bytes. With the check you get `b''`, because the server waits. Without it, you get a `405`: an answer to a question that it has not read to the end.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Add a `Cache-Control: no-store` for one path. What must the browser do? (Keep no copy. It sends a full question each time, and never says `If-None-Match`, because it has no mark.)
2. Write a proxy: something that looks like a `Site` and asks a program behind it. When does it say 502, when 504? (Nobody there: 502 at once. No answer within its patience: 504. In the second case the program may still finish the work, so asking again can order the soup twice.)
3. Answers can also come without a `Content-Length`, in pieces with their own length (`Transfer-Encoding: chunked`). The length is hexadecimal, and a piece of length 0 is the end. Write the function that puts them together. (`5\r\nHarbo\r\n1\r\nr\r\n0\r\n\r\n` gives `Harbor`. Two servers that disagree on where a message ends can be tricked. This attack is called request smuggling.)
4. A WebSocket server has to prove that it has understood the question, and does not only send back a prepared 101. It takes the `Sec-WebSocket-Key` from the question, appends the fixed text `258EAFA5-E914-47DA-95CA-C5AB0DC85B11`, and returns the SHA-1 of it in base64. (For the key `dGhlIHNhbXBsZSBub25jZQ==`, the answer is `s3pPLMBiTxaQ9kYGzzhZRbK+xOo=`.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import base64


class Private(Site):
    """1. This site allows no copy of one path ..."""

    def answer(self, method: str, path: str, headers: dict[str, str]):
        status, extra, body = super().answer(method, path, headers)
        if path == "/logo":
            extra["Cache-Control"] = "no-store"
        return status, extra, body


class Careful(Browser):
    """... and this browser reads that before it keeps anything."""

    def keep(self, path: str, headers: dict[str, str], body: bytes, now: int) -> None:
        if "no-store" not in headers["cache-control"]:
            super().keep(path, headers, body, now)


class Proxy:
    """2. It looks like a site, and asks another connection."""

    def __init__(self, behind, patience: float) -> None:
        self.behind, self.patience = behind, patience

    def answer(self, method: str, path: str, headers: dict[str, str]):
        if self.behind is None:
            return 502, {}, "nobody listens there"      # refused at once
        seconds, reply = self.behind(path)
        if seconds > self.patience:
            return 504, {}, "no answer in time"         # it may still work
        return 200, {}, reply


WORDS |= {502: "Bad Gateway", 504: "Gateway Timeout"}


def chunks(rest: bytes) -> tuple[bytes, bytes] | None:
    """3. Pieces with their own length, in hexadecimal. A 0 is the end."""
    body = b""
    while True:
        size, mark, rest = rest.partition(b"\r\n")
        if not mark or len(rest) < int(size, 16) + 2:
            return None                                 # not complete yet
        n = int(size, 16)
        if n == 0:
            return body, rest[2:]
        body, rest = body + rest[:n], rest[n + 2:]


def accept(key: str) -> str:
    """4. The server's proof that it understands WebSocket."""
    fixed = "258EAFA5-E914-47DA-95CA-C5AB0DC85B11"      # from the standard
    return base64.b64encode(hashlib.sha1((key + fixed).encode()).digest()
                            ).decode()


b = Careful(Private())
for now in (0, 10):
    print("1.", b.get("/logo", now), "| sent so far:", b.sent)
ask = b"GET /menu HTTP/1.1\r\nHost: x\r\n\r\n"
for name, behind in (("dead", None), ("slow", lambda path: (9.0, "soup")),
                     ("well", lambda path: (0.1, "soup"))):
    reply = Connection(Proxy(behind, 2.0)).bytes_arrive(ask).decode()
    print(f"2. the program is {name}:", reply.split("\r\n")[0])
print("3.", chunks(b"5\r\nHarbo\r\n1\r\nr\r\n0\r\n\r\nGET /next"))
print("3.", chunks(b"5\r\nHar"))
print("4.", accept("dGhlIHNhbXBsZSBub25jZQ=="))
```

</details>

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
        tag = f'"{hashlib.sha256(body.encode()).hexdigest()[:8]}"'       # the quotation marks are part of it
        extra = {"ETag": tag, "Cache-Control": "max-age=60"}
        if headers.get("if-none-match") == tag:
            return 304, extra, ""                          # you have it already
        return 200, extra, body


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
            content = body.encode()                        # its length is counted in bytes, not in letters
            if status != 304:                              # no content, so no length either
                extra = {"Content-Length": str(len(content)), **extra}
            lines = [f"HTTP/1.1 {status} {WORDS[status]}", *(f"{k}: {v}" for k, v in extra.items())]
            out += ("\r\n".join(lines) + "\r\n\r\n").encode() + (b"" if method == "HEAD" else content)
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
            self.keep(path, headers, body, now)
        return f"{status}, {len(body)} bytes" + (", my old copy is still right" if status == 304 else " received")

    def keep(self, path: str, headers: dict[str, str], body: bytes, now: int) -> None:
        good_for = int(headers["cache-control"].removeprefix("max-age="))      # the server decides
        self.saved[path] = {"tag": headers["etag"], "until": now + good_for, "body": body}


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

| What you see | Who is speaking | How to check, and the repair |
| --- | --- | --- |
| No answer at all, `timed out` | Nobody. No HTTP yet | Network, firewall, [cannot connect](/networking/diagnosis/cannot-connect/) |
| `Empty reply from server` | The server took the question and hung up | Its log. The program has often crashed on this question |
| `400 ... plain HTTP request was sent to HTTPS port` | The web server | `http` typed for port 443. Correct the address |
| 301 again and again, `too many redirects` | Proxy and program disagree, usually about http and https | `curl -sIL` shows the circle. The proxy has to tell the program that the visitor came by HTTPS: `proxy_set_header X-Forwarded-Proto $scheme;` |
| 400 | The first server | `Host` header, or too many cookies: delete them for this site |
| 401, 403 | The program or a filter in front | 401: who are you? Log in. 403: you may not, whether I know you or not. Often it is a rule about [addresses](/networking/services/changing-a-service/) |
| 404 from the proxy, although the program has the page | The program has got another path than you think | A `/` at the end of `proxy_pass` cuts the front part off the path. Compare both logs |
| 429 | A limit | You ask too often. Wait as long as `Retry-After` says |
| 502 | The proxy | `ss -ltnp` on the program's machine. Start it, read its log |
| 503 | The proxy, or the program | Maintenance, a full queue, or no healthy program left (HAProxy; nginx says 502 and writes `no live upstreams`). Look at its health checks |
| 504 | The proxy | On the program's machine, `ss -ltnp` and `ss -tnp`. A queue, or a connection that belongs to the program: it hangs, so ask what it waits for. No connection at all: a firewall between the two |
| Logged out at random | One of several servers | Each has its own list of sessions. Put the list where all can reach it |
| A chat stops after exactly 60 s of silence | A proxy | Send signs of life more often, or raise `proxy_read_timeout` |
| Old content | A cache | `Age` and `Cache-Control` in the answer. Clear the cache, and give new versions a new name |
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
