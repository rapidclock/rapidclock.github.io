---
title: "curl: Try the Real Thing"
description: The best test of a service is to use it. Learn to read a whole web conversation line by line, to recognise a fault from its exit code, and to see in which step the time is lost.
kind: tool
tool: curl
level: Beginner
time: 30 min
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
3. The connection is open. All the lower layers are fine. Whatever comes now is about the service.
4. The request: "give me the page `/`".
5. Which web site you want. One server often has hundreds, and it chooses by this line and not by the address.
6. **The verdict of the server.** 2 is good, 3 means go somewhere else, 4 means your mistake, 5 means its own.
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

{% include viz.html type="message-ladder" group="http" title="From the request to the page" %}

1. Play the first conversation and count the round trips before the first piece of the page.
2. Compare the second one. What is saved, and what not?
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
| 22 | A web error, and you have used `-f` | The status code |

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

The clock starts once and is never set back. **So the interesting thing is the difference between two lines.**

| From … to … | Here | What it is | If it is large |
| --- | --- | --- | --- |
| 0 → name lookup | 48 ms | DNS | Slow or dead name server. A jump of 5 seconds is a server that does not answer, and then the second one |
| name → connected | 32 ms | **One** round trip | Distance, or a queue. This is your ping |
| connected → encrypted | 651 ms | TLS: one or two round trips, and arithmetic | A tired processor on one of the two sides |
| encrypted → first byte | 61 ms | One round trip, **and the server thinks** | The application, its database |
| first byte → finished | 10 ms | The page itself | Little capacity, losses, or a large file |

In this example it is the encryption, and a real server would need a few milliseconds for that. The lab ran in a slow emulated machine. With a real site, the big piece is almost always "encrypted → first byte": the server is thinking. **Then you can stop looking at the network.**

### Level 4: Go around things

Curl can do what a browser cannot: leave out one part of the way, to see whether the fault goes away with it.

**Leave out DNS.** You want to test the new server before you change the name:

```text
laptop$ curl -s --resolve new.harbor.example:80:192.0.2.80 http://new.harbor.example/
<h1>Harbor</h1>
```

Curl believes that the name has this address. Everything else is real, the certificate check too. Use this, and not the line in `/etc/hosts` that you will forget.

**Leave out the load balancer.** In the same way, with the address of a single server behind it. If one of four servers is broken, one in four customers complains, and this is how you find it.

**Leave out one of the two IP versions.** `-4` or `-6`. If a site is slow to start in the browser and fast with `-4`, then [IPv6 is broken](/networking/ip/ipv6-in-practice/) somewhere.

**Leave out the certificate check.** `-k`. It shows whether **only** the certificate is wrong. But only for looking: with `-k` anybody could be answering. It never belongs in a script. If you use a private authority, give curl its certificate with `--cacert ca.crt`. (The lab does this for you, with the variable `CURL_CA_BUNDLE`.)

### Level 5: Redirects, and speaking to an API

A 3xx answer means "go there instead", and the address is in the line `Location`. Curl does not follow it by itself. With `-L` it does:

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

With `-d`, curl uses POST by itself, so you can leave out `-X POST`. And most browsers have "Copy as cURL" in the network part of their developer tools. That gives you exactly the request of the browser, with all its cookies. **It also contains your login. Don't paste it into a ticket.**

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `200` | It works | Is the content right as well? |
| `301`, `302`, `308` | Go somewhere else | Read `Location`, or use `-L` |
| `401` | Who are you? | Login is missing or wrong |
| `403` | I know you, and no | Rights, or a filter in front of the site |
| `404` | No such page | The path. Or **the wrong site**: check the `Host` line |
| `429` | Too many requests | Slow down. `Retry-After` says for how long |
| `500` | The program has crashed | Its log |
| `502`, `503`, `504` | The one in front (a [load balancer](/networking/machines/load-balancers/)) gets nothing useful from the one behind it | The servers behind it. With 504, they are too slow |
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
<p>Curl got a complete answer, and for curl that is a success. With <code>-f</code>, errors from 400 upwards end with number 22. Add <code>-m 10</code> as well, so that the check ends even when the shop hangs.</p>
</details>

<details class="check">
<summary><code>curl https://192.0.2.80/</code> complains about the certificate, and with the name it works. Is the certificate broken?</summary>
<p>No. A certificate is made for names. You asked for an address, and the address is not in it. To test one particular server, use <code>--resolve</code> with the right name.</p>
</details>
