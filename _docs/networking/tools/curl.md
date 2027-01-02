---
title: "curl: Try the Real Thing"
description: The best test of a service is to use it. Learn to read a whole web conversation line by line, to recognise a fault from its exit code, and to see in which step the time is lost.
kind: tool
tool: curl
level: Beginner
time: 1 h
prereqs:
  - /networking/services/http/
  - /networking/tools/netcat/
next:
  - /networking/tools/openssl/
  - /networking/diagnosis/slow/
---

## What it is for

The port is open. Ping is fine. And the page is still white. Something goes wrong **above** the network: with the encryption, with a redirect, with the web server itself. A browser is a bad witness for this. It has memories, it hides what it does, and its error messages are written for people who want to be calmed down.

`curl` does what a browser does, and nothing else. It looks up the name, opens the connection, checks the certificate, asks for the page and shows you what comes back. It has no memory and no opinion. If it fails, it tells you in which of these steps, with a number that a script can read.

So it is two things at once: the tool for looking closely, and the one that you put into scripts to watch a service.

No lab on this computer? [Levels 6 to 9](#level-6-a-check-that-can-say-no) need only Python and curl.

## Your first run

`-v` shows the whole conversation. The lines with `>` are what you say, the lines with `<` are what the server says, and the lines with `*` are curl talking to itself.

{% capture out %}

```text
laptop$ curl -v http://web.harbor.example/
* Host web.harbor.example:80 was resolved.
* IPv6: [[2001:db8:80::80]]
* IPv4: 192.0.2.80
*   [[Trying]] [2001:db8:80::80]:80...
* [[Connected]] to web.harbor.example (2001:db8:80::80) port 80
> [[GET / HTTP/1.1]]
> [[Host: web.harbor.example]]
> User-Agent: curl/8.5.0
> Accept: */*
>
< HTTP/1.1 [[200 OK]]
< Server: nginx/1.24.0 (Ubuntu)
< Content-Type: text/html
< Content-Length: 16
< Last-Modified: Tue, 22 Dec 2026 23:54:51 GMT
<
<h1>Harbor</h1>
* Connection #0 to host web.harbor.example [[left intact]]
```

{% endcapture %}
{% capture notes %}

1. What DNS has answered. If this is the wrong address, you can stop reading.
2. Which address it tries first. With several addresses you see here which ones fail.
3. The connection is open, so the lower layers can talk to each other. What comes now is mostly about the service. (One thing below can still go wrong: [large packets](/networking/tools/ping/#level-5-test-big-packets).)
4. The request: "give me the page `/`".
5. Which web site you want. One server often has hundreds, and it chooses by this line and not by the address.
6. **The verdict of the server.** 2 is good, 3 means go somewhere else (or: keep what you have, [level 8](#level-8-has-the-page-changed)), 4 means your mistake, 5 means its own.
7. The connection stays open in case you want more. That is normal.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

For a quick look, the header lines are often enough. `-I` asks only for them, and `-s` switches off the progress display:

```text
laptop$ curl -sI http://web.harbor.example/
HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
Content-Type: text/html
Content-Length: 16
```

A few servers treat `-I` in another way than a real request. If the answer looks strange, use `curl -s -o /dev/null -D - URL`: a normal request, of which only the header is shown.

## What happens underneath

Before the first word of the page arrives, several things must happen one after the other. Each takes at least one round trip.

{% include viz.html type="message-ladder" group="quic" title="From the request to the page" %}

1. Play the first conversation and count the round trips before the first piece of the page. (The question to DNS comes before all this and is not in the picture. It is one more.)
2. Compare the second one, [QUIC](/networking/transport/quic/), which HTTP/3 uses. What is saved, and what not?
3. Now imagine a server that is 100 ms away. With four round trips you have waited for almost half a second, and nobody has done anything wrong.

## Level by level

### Level 1: The error tells you the layer

Curl fails with a number, and the number says how far it got. These are the ones that you will meet:

```text
laptop$ curl -sS http://nosuch.harbor.example/
curl: (6) Could not resolve host: nosuch.harbor.example
laptop$ curl -sS http://web.harbor.example:81/
curl: (7) Failed to connect to web.harbor.example port 81 after 142 ms: Couldn't connect to server
laptop$ curl -sS -m 3 http://192.0.2.99/
curl: (28) Connection timed out after 3002 milliseconds
laptop$ curl -sS https://web.harbor.example:80/
curl: (35) OpenSSL/3.0.13: error:0A00010B:SSL routines::wrong version number
laptop$ env -u CURL_CA_BUNDLE -u SSL_CERT_FILE curl -sS https://web.harbor.example/
curl: (60) SSL certificate problem: unable to get local issuer certificate
```

(The last command makes curl forget the lab's own authority for once. Normally all machines in the lab trust it.)

| Number | It stopped at | Next tool |
| --- | --- | --- |
| 6 | The name | [dig](/networking/tools/dig/) |
| 7 | The connection: refused, or no way there | [nc](/networking/tools/netcat/), [ss](/networking/tools/ss/) |
| 28 | Time is up. At any step! | `-v`: what was the last line? |
| 35 | The start of the encryption | [openssl](/networking/tools/openssl/). Is it really a TLS port? |
| 60 | The certificate | [openssl](/networking/tools/openssl/): who, for whom, until when? |
| 52, 56 | The server has hung up without a proper answer | The server's log |
| 22 | A web error, and you have used `-f` or `--fail-with-body` | The status code |
| 23 | Curl can't write the answer: disk full, no right to write, or [a trap with `--retry`](#level-9-try-again-or-not) | The file behind `-o` |
| 47 | Sent from one address to the next, too many times | `-sIL`, and read each `Location` |

Two things in this list deserve a second look. `wrong version number` has nothing to do with versions. It means that you spoke TLS and the other side did not: `https` on a port for `http`. And 28 alone says little. Always use it together with `-v`.

`-sS` belongs together: be quiet, **but** show errors. With `-s` alone, a script fails without a word.

### Level 2: Set a time limit, always

Without a limit, curl waits very long. While the connection is being opened, the kernel gives up after about two minutes. After that, nobody gives up. If a server takes the connection and then says nothing, curl waits for ever, and a script that runs every minute has a hundred of them waiting after two hours. So:

```text
curl -sS --connect-timeout 3 -m 10 https://www.harbor.example/
```

At most three seconds until the connection is open, at most ten for everything. **In a script, curl without `-m` is a mistake.**

And by default, curl considers a page with "500 Internal Server Error" a success: it wanted a page, and it got one. For a check, add `-f`. Then errors from 400 upwards end with number 22.

### Level 3: Where does the time go?

"The site is slow" is not a diagnosis. Curl can take the time at each step. Copy this once into your shell's settings:

```bash
FORMAT='
name lookup   %{time_namelookup}s
connected     %{time_connect}s
encrypted     %{time_appconnect}s
first byte    %{time_starttransfer}s
finished      %{time_total}s
code %{response_code} from %{remote_ip}, %{size_download} bytes\n'
```

And use it with `-w`:

```text
laptop$ curl -s -o /dev/null -w "$FORMAT" https://web.harbor.example/

name lookup   0.048440s
connected     0.080060s
encrypted     0.731433s
first byte    0.792278s
finished      0.802283s
code 200 from 2001:db8:80::80, 16 bytes
```

The clock starts once and is never set back. **So the interesting thing is the difference between two lines.** (With `http` there is no encryption, and that line says 0. Then compare "first byte" with "connected".)

| From … to … | Here | What it is | If it is large |
| --- | --- | --- | --- |
| 0 → name lookup | 48 ms | DNS | Slow or dead name server. A jump of 5 seconds is a server that does not answer, and then the second one |
| name → connected | 32 ms | **One** round trip | Distance, or a queue. This is your ping |
| connected → encrypted | 651 ms | TLS: one or two round trips, and arithmetic | A tired processor on one of the two sides |
| encrypted → first byte | 61 ms | One round trip, **and the server thinks** | The application, its database |
| first byte → finished | 10 ms | The page itself | Little capacity, losses, or a large file |

In this example it is the encryption, and a real server would need a few milliseconds for that. The lab ran in a slow emulated machine. With a real site, the big piece is almost always "encrypted → first byte": the server is thinking. **Then you can stop looking at the network.** (If there is a proxy in front, *it* may be the one that waits. Its log says for whom.)

### Level 4: Go around things

Curl can do what a browser cannot: leave out one part of the way, to see whether the fault goes away with it.

**Leave out DNS.** You want to test the new server before you change the name:

```text
laptop$ curl -s --resolve new.harbor.example:80:192.0.2.80 http://new.harbor.example/
<h1>Harbor</h1>
```

Curl believes that the name has this address. Everything else is real, the certificate check too. Use this, and not the line in `/etc/hosts` that you will forget.

**Leave out the load balancer.** In the same way, with the address of a single server behind it. If one of four servers is broken, one in four customers complains, and this is how you find it.

**Leave out one of the two IP versions.** `-4` or `-6`. If a site is slow to start in the browser and fast with `-4`, then [IPv6 is broken](/networking/ip/ipv6-in-practice/) somewhere. Or the two addresses belong to two different servers, and only one of them is well.

**Leave out the certificate check.** `-k`. It shows whether **only** the certificate is wrong. But only for looking, and without a password: with `-k` anybody could be answering. It never belongs in a script. If you use a private authority, give curl its certificate with `--cacert ca.crt`. (The lab does this for you, with the variable `CURL_CA_BUNDLE`.)

### Level 5: Redirects, and speaking to an API

301, 302, 303, 307 and 308 mean "go there instead", and the address is in the line `Location`. Curl does not follow it by itself. With `-L` it does:

```text
laptop$ curl -sIL http://www.harbor.example/old
HTTP/1.1 301 Moved Permanently
Location: http://www.harbor.example/

HTTP/1.1 200 OK
Content-Type: text/html
```

If a browser says "too many redirects", this shows you how two rules send you in a circle.

For an API you usually need a method, a header and some data:

```text
curl -sS -X POST https://api.harbor.example/v1/berths \
  -H 'Content-Type: application/json' \
  -d '{"ship": "Aurora", "berth": 7}'
```

(This is only an example. The lab has no such API.) With `-d`, curl uses POST by itself, so you can leave out `-X POST`. And most browsers have "Copy as cURL" in the network part of their developer tools. That gives you exactly the request of the browser, with all its cookies. **It also contains your login. Don't paste it into a ticket.**

### Level 6: A check that can say no

A check that always says "fine" is worse than none. People trust it. So before you let curl watch a service, look at how it behaves when something is *wrong*.

This level and the next three need no lab. Download [socket_lab.py](/assets/labs/socket_lab.py), start it with `python3 socket_lab.py`, and leave it running. It is a tiny web server for practising, and only your own computer can reach it. Open a second window, in an empty folder.

Ask for a page that does not exist, and look at the number that curl gives back to the shell:

```text
laptop$ curl -sS http://127.0.0.1:8765/missing; echo "exit $?"
{"error":"unknown path"}
exit 0
```

"Unknown path", and the exit is 0: success. From curl's point of view that is right. It has asked, and it got a complete answer. The answer was just "no". If you want an error to *be* an error, you have to say so:

```text
laptop$ curl -sS --fail-with-body http://127.0.0.1:8765/missing; echo "exit $?"
curl: (22) The requested URL returned error: 404
{"error":"unknown path"}
exit 22
```

Now it is 22. The old `-f` does the same, but it throws away the text of the server. The text is often the best part: "unknown path", "account locked", "database is down". So take `--fail-with-body`. (It needs curl 7.76 or newer, from 2021.)

And now the same line with something harmless behind it:

```text
laptop$ curl -sS --fail-with-body http://127.0.0.1:8765/missing | cat; echo "exit $?"
curl: (22) The requested URL returned error: 404
{"error":"unknown path"}
exit 0
```

The message is there, and the exit is 0 again. **In a pipe, the shell reports only the last program**, and `cat` was happy. In a script, begin with `set -o pipefail`, or first save the answer in a file and then look at it.

One more way to deceive yourself. `-I` asks only for the headers. It is quick, and many checks use it:

```text
laptop$ curl -sS -I http://127.0.0.1:8765/berths
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.12.3
Date: Tue, 29 Dec 2026 08:50:03 GMT
ETag: "harbor-1"
Cache-Control: no-cache
Content-Type: application/json
Content-Length: 13

laptop$ curl -sS -o /dev/null -w 'received %{size_download} bytes\n' -I http://127.0.0.1:8765/berths
received 0 bytes

laptop$ curl -sS -o /dev/null -w 'received %{size_download} bytes\n' http://127.0.0.1:8765/berths
received 13 bytes
```

With `-I`, the server *says* that there are 13 bytes, and sends none. So you have tested that it can talk about the page, not that it can deliver it. Some programs even answer the two questions differently.

**A good check asks for the real page, wants a 2, has a time limit, and searches for a word that only the right page contains:**

```text
$ curl -sS --fail-with-body -m 5 http://127.0.0.1:8765/berths > page.txt && grep -q '"berths":' page.txt && echo fine
fine
```

The last part is not too careful. Think of the login page that comes with a cheerful 200 when a session has ended.

### Level 7: Sent on to somewhere else

```text
laptop$ curl -sS -i http://127.0.0.1:8765/old
HTTP/1.0 302 Found
Server: BaseHTTP/0.6 Python/3.12.3
Date: Tue, 29 Dec 2026 08:50:18 GMT
Location: /berths
```

The answer itself is only "it is over there". If a check without `-L` looks at a page like this, it has not seen the page. With `-L`, curl goes on, and `-w` tells you where the journey has ended:

```text
laptop$ curl -sS -L --max-redirs 2 -o /dev/null -w '%{response_code} after %{num_redirects} redirect, now at %{url_effective}\n' http://127.0.0.1:8765/old
200 after 1 redirect, now at http://127.0.0.1:8765/berths

laptop$ curl -sS -L --max-redirs 0 http://127.0.0.1:8765/old; echo "exit $?"
curl: (47) Maximum (0) redirects followed
exit 47
```

The second one shows what you get in a circle: number 47. Without a limit, curl gives up after 50.

Now think about what you carry with you on this journey. The server decides where you go. If it sends you to another name, do your secrets go with you?

- **A password with `-u` and a header `Authorization:`** stay behind. Curl takes them only to the first name.
- **A header that the API has invented**, such as `X-Api-Key:`, goes along to everybody. Curl does not know that it is a secret.
- **The data of `-d`** depends on the number. After 301, 302 and 303, curl asks with a plain GET, without the data. After 307 and 308, it sends everything once more. If you have also written `-X POST`, it stays a POST in all cases, and that is one more reason to leave it out.

So with secrets: first look without `-L` where it goes. And with `--proto-redir =https`, nobody can send you from `https` to a line that everybody can read.

### Level 8: Has the page changed?

A program asks every minute for the same list, and the list changes once a week. Does it have to be sent ten thousand times? No. A server can put a label on each version of a page, an *entity tag* or `ETag`. Curl can keep this label:

```text
laptop$ curl -sS -D - -o berths.json --etag-save berths.tag http://127.0.0.1:8765/berths
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.12.3
Date: Tue, 29 Dec 2026 08:50:22 GMT
ETag: "harbor-1"
Cache-Control: no-cache
Content-Type: application/json
Content-Length: 13

laptop$ cat berths.tag; echo; cat berths.json
"harbor-1"

{"berths":7}
```

(`-D -` shows the headers although the page goes into a file.) Next time, curl brings the label along:

```text
laptop$ curl -sS -v --etag-compare berths.tag http://127.0.0.1:8765/berths 2>&1 | grep "^[<>]"
> GET /berths HTTP/1.1
> Host: 127.0.0.1:8765
> User-Agent: curl/8.5.0
> Accept: */*
> If-None-Match: "harbor-1"
>
< HTTP/1.0 304 Not Modified
< Server: BaseHTTP/0.6 Python/3.12.3
< Date: Tue, 29 Dec 2026 08:50:26 GMT
< ETag: "harbor-1"
< Cache-Control: no-cache
< Content-Type: application/json
< Content-Length: 13
<
```

"I have the version `harbor-1`. Is there a newer one?" `304 Not Modified`: no, keep yours. **There is no page in this answer**, although `Content-Length` still says 13. If you had written this answer over your good copy, the copy would now be empty. This is how a mirror eats its own files. `--etag-compare` together with `-o` takes care of it. A script of your own has to do it itself.

With an old label, the whole page comes, as if you had not asked:

```text
laptop$ curl -sS -i -H 'If-None-Match: "older"' http://127.0.0.1:8765/berths
HTTP/1.0 200 OK
Server: BaseHTTP/0.6 Python/3.12.3
Date: Tue, 29 Dec 2026 08:50:28 GMT
ETag: "harbor-1"
Cache-Control: no-cache
Content-Type: application/json
Content-Length: 13

{"berths":7}
```

Why do you need to know this when you are looking for a fault? Because of the sentence "it shows the old page". Now you can ask the server itself, without any label, and compare its `ETag` with what the browser shows in its tools. If they are different, the old page comes from a memory in between: the browser, a [proxy](/networking/services/proxies/) or a CDN. The line `Cache-Control` says who may keep what. `no-cache` sounds like "don't keep it", and it means "keep it, but always ask first". `no-store` means "don't keep it".

### Level 9: Try again, or not?

A server that is busy says 503, and sometimes when it wants to see you again:

```text
laptop$ curl -sS -i http://127.0.0.1:8765/busy
HTTP/1.0 503 Service Unavailable
Server: BaseHTTP/0.6 Python/3.12.3
Date: Tue, 29 Dec 2026 09:10:53 GMT
Retry-After: 1
Content-Length: 5

busy
```

`--retry 4` means: up to four more attempts, and only for errors that may go away by themselves (a timeout, 408, 429, 500, 502, 503, 504). It waits one second, then two, then four, or as long as the server asks for:

```text
laptop$ curl --no-progress-meter -m 4 --retry 4 --retry-max-time 20 http://127.0.0.1:8765/busy
busy
Warning: Problem : HTTP error. Will retry in 1 seconds. 4 retries left.
here you are
```

(`/busy` in our lab refuses three questions and answers every fourth. We had asked twice before, so this was the third and the fourth. You may see more or fewer lines.) For a page that you only *read*, this is good. Two rules come with it. The time limit `-m` counts for each attempt, so set `--retry-max-time` for all together. And if a thousand programs do this at the same moment, they keep a tired server on the ground. More about that in [too many guests](/networking/machines/too-many-guests/).

Here is a trap that we fell into ourselves while writing this page. In a check, nobody wants to see the page, so people write `-o /dev/null`:

```text
laptop$ curl -sS -m 4 --retry 4 -o /dev/null http://127.0.0.1:8765/busy; echo "exit $?"
exit 23

laptop$ curl -sS -m 4 --retry 4 http://127.0.0.1:8765/busy > /dev/null; echo "exit $?"
exit 0
```

(If your first command says `exit 0`, it was just the turn of a good answer. Repeat it.) The first gives up at once, without a word, with number 23. Before the second attempt, curl wants to empty its output file, and `/dev/null` can't be emptied. With `> /dev/null` it works. (This was curl 8.5, the one of Ubuntu 24.04. Try it with yours.) **So try your checks with a server that is really broken.** `/busy` is there for exactly this.

And now the important question. A booking is not reading:

```text
laptop$ curl -sS -m 2 -d 'room=12' http://127.0.0.1:8765/book; echo "exit $?"
curl: (28) Operation timed out after 2004 milliseconds with 0 bytes received
exit 28

laptop$ curl -s http://127.0.0.1:8765/bookings
1 bookings: room=12
```

"Timed out", 0 bytes received. It has failed, hasn't it? Before you go on: how many rooms are booked now, and what happens if you simply repeat the command with `--retry 2`?

<details class="solution" markdown="1">
<summary>One booking, and then four</summary>

One room *is* booked. The server got the request and did its work. Only the answer did not come in time. **"No answer" does not mean "not done".** And now with `--retry 2`:

```text
laptop$ curl -sS -m 2 --retry 2 -d 'room=12' http://127.0.0.1:8765/book; echo "exit $?"; curl -s http://127.0.0.1:8765/bookings
curl: (28) Operation timed out after 2003 milliseconds with 0 bytes received
curl: (28) Operation timed out after 2003 milliseconds with 0 bytes received
curl: (28) Operation timed out after 2003 milliseconds with 0 bytes received
exit 28
4 bookings: room=12, room=12, room=12, room=12
```

Curl reports a failure, and there are three more bookings. Room 12 is now booked four times.

What should you do after a timeout like this?

1. **Ask before you repeat.** Look at the list of the bookings: is it there?
2. **Give every booking a number of its own**, and send the same number with each repetition. The server recognises it and books only once. Many APIs for payments want a header `Idempotency-Key` for this. It works only if the *server* knows it. Read its documentation.
3. **Leave `--retry` away** wherever something is changed and there is no such number.

[Retries and idempotency](/distributed-systems/foundations/retries-and-idempotency/) goes deeper into this.

</details>

### Level 10: Show it to somebody else

You have found the fault, and now the people of the server have to believe you. Compare the normal way with a way that you have chosen yourself:

```text
laptop$ curl -sS --connect-timeout 2 -m 6 -o /dev/null -w '%{remote_ip} HTTP/%{http_version} %{response_code}\n' https://www.harbor.example/
2001:db8:80::80 HTTP/2 200

laptop$ curl -sS --resolve www.harbor.example:443:192.0.2.80 --connect-timeout 2 -m 6 -o /dev/null -w '%{remote_ip} HTTP/%{http_version} %{response_code}\n' https://www.harbor.example/
192.0.2.80 HTTP/2 200
```

Look closely: both are 200, but these were two different doors. The first time, curl took IPv6. If somebody says "for me it works", ask for this line. Perhaps they have never been where you are.

Why `--resolve`, and not simply the address and a header with the name?

```text
laptop$ curl -sS -m 6 -H 'Host: www.harbor.example' https://192.0.2.80/
curl: (60) SSL: no alternative certificate subject name matches target host name '192.0.2.80'
```

The header `Host` is inside the encrypted part. The certificate is checked *before* that, and for a certificate it counts what stands in the address line. `--resolve` changes only the way, and the name stays right everywhere.

In your report, write:

- when (with the time zone), from which machine, and to which address,
- the command, the exit number, the status,
- the times of [level 3](#level-3-where-does-the-time-go), if it is about slowness,
- and one attempt that works, for comparison.

**Before you send it, read every line of `-v`.** Remove what is behind `Authorization:`, `Cookie:` and `Set-Cookie:`, and keys in the address, such as `?token=…`. With such a line, everybody who can read the ticket is logged in as you. If one of them has already gone out, deleting the message is not enough. Log out, so that it becomes worthless, or have the key changed.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `200` | It works | Is the content right as well? |
| `301`, `302`, `308` | Go somewhere else | Read `Location`, or use `-L` |
| `401` | Who are you? | Login is missing or wrong |
| `304` | Keep the copy that you have | Nothing. It has no page in it |
| `403` | I have understood you, and no | Rights, or a filter in front of the site |
| `404` | No such page | The path. Or **the wrong site**: check the `Host` line |
| `429` | Too many requests | Slow down. `Retry-After` says for how long |
| `500` | The program has crashed, or has caught an error of its own | Its log, at this second |
| `502`, `503`, `504` | The one in front (a [load balancer](/networking/machines/load-balancers/)) gets nothing useful from the one behind it | The servers behind it. With 504, they are too slow. A 503 can also come from the server itself: too busy, or closed for repair |
| `Connected`, and then nothing | The server thinks, or large packets are lost | Time it (Level 3). Is it only with large answers? Then test the [MTU](/networking/tools/ping/#level-5-test-big-packets) |
| `Empty reply from server` | It has hung up in the middle | Log. Or it expects `https` |

## What people get wrong

- **"It works in the browser, so curl must be wrong."** The browser may be showing you a page from its memory, from last week. Press reload while holding Shift. Then compare.
- **"curl works, so the site is fine."** On this machine. It uses its own list of trusted authorities, and it does not run JavaScript. If an intermediate certificate is missing, one of them may complain and the other not.
- **"With `-k` it works, so I leave it."** You have not repaired the certificate. You have switched off the lock.
- **"`time_total` is the speed of the network."** Most of it is often the server. Look at the pieces.

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, break these one after the other: <code>wrong-record</code>, <code>service-down</code>, <code>firewall</code>, <code>expired-cert</code>. For each, ask <code>curl -4 -sS -m 5 https://web.harbor.example/</code>. Which number do you get each time, and how fast? Then leave out <code>-4</code>.</summary>
<p>With the wrong record, 7, after three seconds: nobody lives at this address, and in the end a router says so. With the stopped service, 7, at once. With the firewall, 28. With the expired certificate, 60, and the reason stands behind it. Four faults, and you can tell them apart without opening a second tool. For the repair of each, see <a href="/networking/diagnosis/case-files/">the case files</a>.</p>
<p>Without <code>-4</code>, the first and the third fault are gone. Curl quietly takes IPv6, where nothing is broken. That is good for the users. It is bad for you, because nobody notices half a fault.</p>
</details>

<details class="check">
<summary>Time a page of your favourite site with the format above, three times in a row. Which numbers change, and which stay the same?</summary>
<p>The name lookup is fast from the second time on, because the answer is stored. The distance between "name" and "connected" stays about the same: it is one round trip. The time until the first byte varies most, because it depends on how busy the server is.</p>
</details>

<details class="check">
<summary>From one single measurement, how do you find out roughly what ping would say, even if the server does not answer pings?</summary>
<p>Subtract the name lookup from "connected". Opening a TCP connection takes exactly one round trip.</p>
</details>

## Check yourself

<details class="check">
<summary>Name lookup 0.004, connected 0.021, encrypted 0.055, first byte 3.410, finished 3.450. Who has to do something?</summary>
<p>The people who run the application. The network takes 17 ms per round trip and is fine. Between "encrypted" and "first byte" the server has been thinking for more than three seconds.</p>
</details>

<details class="check">
<summary>A script checks a page with <code>curl -s https://shop.example/ > /dev/null && echo fine</code>. The shop shows "500 Internal Server Error", and the script says "fine". Why?</summary>
<p>Curl got a complete answer, and for curl that is a success. With <code>-f</code>, errors from 400 upwards end with number 22. Add <code>-m 10</code> as well, so that the check ends even when the shop hangs. And search for a word that only the real shop shows (<a href="#level-6-a-check-that-can-say-no">level 6</a>).</p>
</details>

<details class="check">
<summary>A script loads a price list every hour with <code>curl -sS -L -o prices.csv …</code>. One morning, the shop has no prices at all. The file contains <code>&lt;h1&gt;Please log in&lt;/h1&gt;</code>. What went wrong, and which three small changes would have saved the morning?</summary>
<p>The server did not send an error. It sent the script on to the login page (302), <code>-L</code> followed, and the login page came with a 200. Then <code>-o</code> wrote it over the good list.</p>
<p>1. Don't write over the good copy: save it under another name, look at it, and only then rename it. 2. Look for something that only a price list has, for example its first line. 3. Leave out <code>-L</code>, or note with <code>-w '%{url_effective}'</code> where you have ended. And <code>--fail-with-body</code> for the day when it <em>is</em> an error.</p>
</details>

<details class="check">
<summary><code>curl https://192.0.2.80/</code> complains about the certificate, and with the name it works. Is the certificate broken?</summary>
<p>No. A certificate is made for names. You asked for an address, and the address is not in it. To test one particular server, use <code>--resolve</code> with the right name.</p>
</details>
