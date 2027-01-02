---
title: "Proxies"
description: Somebody stands in the middle and asks in your place. Learn who is really talking to whom, why the browser works and the program does not, and which of the two connections is broken.
level: Intermediate
time: 75 min
prereqs:
  - /networking/services/http/
  - /networking/services/certificates/
next:
  - /networking/services/ssh/
  - /networking/machines/load-balancers/
---

## The problem

A computer stands in the entrance hall of the office, for visitors. The browser on it shows every page. Then somebody installs a small program that fetches the bus times, and the program says: `Connection timed out`. They try `ping`: nothing comes back. "The computer has no internet." But the browser next to it is playing a video.

On the same day, in the data centre, a developer puts their program behind a web server, as everybody does. Now the program believes that all its visitors sit at `127.0.0.1`. It writes links that lead nowhere, and whoever wants to pay is sent round in a circle until the browser gives up.

The two complaints sound as if they had nothing to do with each other. They have the same cause: **somebody stands in the middle and asks in another's place.** How do you see who is really talking to whom?

## Building the idea

### Step 1: Two connections instead of one

You know two machines that stand in the middle of a conversation. A [router](/networking/ip/routing/) passes packets on and leaves them as they are. A [NAT](/networking/ip/nat/) writes another address on them. In both cases there is **one** TCP connection, from one end to the other. The machine in the middle has no part in it.

A **proxy** (the word means *deputy*) is different. It is a program, and it takes part. The visitor's TCP connection **ends** at the proxy. The proxy reads what the visitor wants, and opens a **second** connection of its own to the server.

| | Router | NAT | Proxy |
| --- | --- | --- | --- |
| It works with | Packets | Packets | Questions and answers |
| TCP connections | One, right through | One, right through | Two |
| The server sees the address of | The visitor | The NAT | The proxy |
| `ping`, DNS, SSH go through it | Yes | Yes | No, only what the proxy understands |

Nearly everything on this page follows from the third column. Two connections can break in two places. Two connections can have two different speeds, two certificates, two timeouts. And what belonged to the first one, such as the visitor's address, is not automatically known on the second.

### Step 2: Whose deputy is it?

There are two kinds, and the program can be the same. The difference is who has put it there, and who knows about it.

- A **forward proxy** is the *visitor's* deputy. The office puts it there. Every program in the office has to be told: "don't ask the server, ask the proxy." It can say no, keep copies, and write down who has fetched what.
- A **reverse proxy** is the *server's* deputy. The owner of the site puts it there. DNS gives out its address as if it were the server, so the visitor has nothing to set and does not notice. It spreads work, ends TLS, and hides the programs behind it. You have built one on the page about [HTTP](/networking/services/http/), with `proxy_pass`.

First the visitor's deputy, up to Step 6. Then the server's.

### Step 3: How do you ask a deputy?

An ordinary web server gets this question:

```text
GET /menu HTTP/1.1
Host: www.harbor.example
```

The path is enough, because you are already talking to the right server. A proxy fetches from all servers in the world. So it gets the **whole address** in the first line:

```text
GET http://www.harbor.example/menu HTTP/1.1
Host: www.harbor.example
```

The proxy looks up the name, opens a connection, and asks for `/menu` there. Notice who has asked the name server: **the proxy, not you.** With a proxy, a computer needs no DNS at all to show web pages. It works the other way round as well. `dig` on your computer can give the right answer, and the page still does not come, because the proxy asks a different name server.

### Step 4: How does TLS get through a deputy?

With `https://`, nobody in the middle is supposed to read along. But a deputy that can't read the question can't ask it either. So there is a second kind of question, called **CONNECT**:

```text
CONNECT www.harbor.example:443 HTTP/1.1
```

It means: *open a TCP connection to this name and this port, and then only pass on bytes.* The proxy replies `200 Connection established`, and from then on it is a dumb pipe. Through this pipe your program makes its TLS handshake with the real server, and checks the real certificate.

So the proxy learns a **name**, a **port**, the time and the number of bytes. It never learns the path, the password or the page. It can forbid `chess.games.example`. It can't forbid one page of a site and allow the next.

### Step 5: The filter that opens the letters

Some companies want more than that: a search for viruses inside the pages, or a list of the paths. TLS is made to prevent exactly this. It only works with a trick, and only on computers that belong to the company.

The filter answers the `CONNECT` as usual. But then it does not pass the handshake on. It makes the handshake with the real server itself, and shows *you* a certificate that it has written a moment ago, with the right name in it. The signature is that of the company's own certificate authority. If this authority is on your computer's list of trusted ones, no warning appears.

You can always tell by one question: **who has signed the certificate?** If a bank's certificate is signed by "Harbor Office Filter", somebody opens the letters.

And it explains a common complaint. "The browser works. My program says `self-signed certificate in certificate chain`." The browser uses the computer's list, where the company has added its authority. Many programs bring a list of their own (Python's `requests`, Node.js, Java, Firefox in some settings), and nobody has added anything there. The cure is to give the program the company's certificate. The cure is *not* to switch off the check, because that also opens the door to everybody else.

### Step 6: How does a program know that it should ask the deputy?

Not from the network. No packet says so. **Every program has to be told**, and there is no single place for it:

| Program | Where it looks |
| --- | --- |
| `curl`, `wget`, `git`, `pip`, most command line tools | The environment variables `http_proxy`, `https_proxy`, `no_proxy` |
| Browsers | The settings of the system, or a small program from the network that decides for each address (a *PAC file*) |
| `apt` | Its own files in `/etc/apt/apt.conf.d/`, or the variables |
| Services that systemd starts | Only what is in their unit: `Environment=https_proxy=…` |
| Java | The options `-Dhttps.proxyHost=…` and `-Dhttps.proxyPort=…` |
| `ping`, `dig`, `traceroute`, `ssh` | Nowhere. They do not speak HTTP and go straight to the network |

This is the answer to the first riddle. The browser on the visitors' computer had been told. The new program had not. It went straight for the server, and the router threw its packets away.

Three traps lie in this table:

- `https_proxy` means "the proxy **for** pages with `https://`". Its value usually begins with `http://`, because the first stretch, from you to the proxy, is ordinary HTTP. Many people "correct" this, and break it.
- Variables belong to one shell and its children. `sudo`, `cron` and services begin with an empty table. "It works when I type it, but not at night" is this.
- Machines in your own office should not be asked for through the proxy. That is what **no_proxy** is for: a list of names and addresses to which one goes directly. Unfortunately nobody has ever written down exactly what may stand in it. Some programs understand `192.168.0.0/16`, some only complete addresses and endings of names. You will see that in a moment.

### Step 7: What the server's deputy swallows

Now to the other side. Behind a reverse proxy, your program is visited by only one machine: the proxy. Three things that every web program wants to know are gone:

- **Who asks?** The connection comes from the proxy's address.
- **For which site?** nginx and Apache write their own idea of `Host` into the second question, unless you tell them not to. (Others, such as Caddy and Traefik, leave it as it is.)
- **With TLS or without?** TLS has ended at the proxy. The second connection is mostly plain HTTP.

So the proxy has to write it down. For this there are headers that everybody has agreed on: `X-Forwarded-For` (who), `X-Forwarded-Host` or simply the original `Host` (which site), and `X-Forwarded-Proto` (`http` or `https`). The program has to read them. If one half of the agreement is missing, you get the developer's troubles: visitors from 127.0.0.1, links to 127.0.0.1, and a circle of redirects.

A header is only text, and anybody can write one. A visitor may send `X-Forwarded-For: 10.0.0.1` and hope that your program lets the "colleague" in. So: **believe only what your own proxy has written.** The proxy must overwrite the header, or append to it, and the program may trust only the last entry. If the program behind the proxy is another nginx, two lines tell it whom to believe: [here they are tried out](/networking/machines/load-balancers/#who-is-really-asking).

### Step 8: Which half is broken?

Two connections, so two suspects. The error message nearly always says which, if you know who has written it:

| What you see | Who says it | Which half |
| --- | --- | --- |
| `Could not resolve proxy` | Your program | The first: wrong name of the proxy |
| `Failed to connect to … port 3128` | Your program | The first: the proxy is not running, or a wrong port |
| `403` from a proxy | The proxy | Neither. It does not want to. Ask its rules |
| `407 Proxy Authentication Required` | The proxy | Neither. It wants a name and a password |
| `503`, `502`, `504` from a proxy | The proxy | The second: name, connection or patience |
| `404`, `500` or a page | The server | None. Both halves work |

With `CONNECT`, curl says it like this: `CONNECT tunnel failed, response 403`. This number *can't* come from the web server, because there is no connection to it yet. Without TLS, look at the headers. `Server: squid` means that the deputy itself has written this answer. `Via:` only says that the answer has come through a deputy. It stands in the web server's own errors, too.

## What people get wrong

- **"A proxy hides my address, so it is like a NAT."** A NAT carries everything, and you need not know about it. A proxy carries only what it understands, and only for programs that ask it.
- **"The computer has no internet: ping does not work."** Behind a proxy, `ping` never works, and every page does. Test with what the user uses: `curl -x`.
- **"The proxy sees everything I do."** With `https://` it sees names and amounts, unless it opens TLS. Then it does see everything.
- **"The name is right, `dig` says so."** Your name server is not the one that counts. Ask on the proxy.
- **"The certificate error comes from the web site."** Look at who has signed it. If it is your own company, the filter is at work, and the list of your program lacks an entry.
- **"X-Forwarded-For is the visitor's address."** It is what somebody has written there. Only the entry of your own proxy is worth anything.

## Try it yourself

{% include viz.html type="net-scene" group="proxy" title="Four deputies: three for the visitor, one for the server" %}

1. In the first story, which machine asks the name server? What follows for a computer whose DNS is broken?
2. What does the proxy's log say about the page in the second story? What in the third?
3. In the last story, why does the browser go round in a circle although every machine does what it was told?

## See it for real

[The lab](/networking/foundations/the-lab/) has an extra network for this page. It needs Squid, the proxy that many offices use. (Take the package `squid-openssl`. The plain `squid` can't open TLS, which the third experiment needs. After the installation, `sudo systemctl disable --now squid` switches off the copy that Ubuntu starts for itself.)

```text
$ sudo apt install -y squid-openssl
$ sudo ./netlab.sh extra proxy
A new computer stands in the entrance hall: kiosk (192.168.10.50). The router lets
nothing of it out to the internet. The proxy on files (192.168.20.5, port 3128) may
fetch web pages for it. Its settings are /run/netlab/proxy/squid.conf
Try: run kiosk curl -x http://192.168.20.5:3128 https://www.harbor.example/
```

Open a shell on `kiosk`, one on `files` and one on `laptop`.

### The two halves

```text
laptop$ curl -sS -m 5 https://www.harbor.example/
<h1>Harbor</h1>
kiosk$ curl -sS -m 5 https://www.harbor.example/
curl: (28) Connection timed out after 5002 milliseconds
kiosk$ ping -c 2 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.

--- 192.0.2.80 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1053ms
kiosk$ curl -sS -x http://192.168.20.5:3128 https://www.harbor.example/
<h1>Harbor</h1>
```

`-x` tells curl whom to ask. Now fetch something large, slowly, and look at the TCP connections of the machine in the middle while it runs:

```text
kiosk$ curl -sS -o /dev/null --limit-rate 500k -m 8 -x http://192.168.20.5:3128 https://www.harbor.example/big.bin &
files$ ss -tn state established
Recv-Q  Send-Q         Local Address:Port            Peer Address:Port Process
3981562 0               192.168.20.5:34306             192.0.2.80:443
0       803581 [::ffff:192.168.20.5]:3128  [::ffff:192.168.10.50]:57770
```

There they are, one below the other: one connection to the web server, one to the visitor. They don't run at the same speed either. `kiosk` drinks slowly, so 800 kB wait in the lower connection to be sent, and 4 MB that have already come in are waiting in the upper one. (`::ffff:` in front of an address only means that Squid serves IPv4 and IPv6 with the same socket.)

And whom does the web server see?

```text
web$ tail -n 1 /run/netlab/nginx/access.log
203.0.113.2 - - [24/Dec/2026:15:26:00 +0000] "GET / HTTP/2.0" 200 16 "-" "curl/8.5.0"
```

Not `kiosk`. This is the office's public address, because after the proxy the packets also pass the NAT in the office's router.

### What the deputy hears

First a page without TLS. tcpdump writes down what goes over the cable, and `grep` picks out the readable lines:

```text
kiosk$ tcpdump -i eth0 -nlA 'tcp port 3128' 2>/dev/null > /tmp/wire &
kiosk$ curl -sS -x http://192.168.20.5:3128 http://www.harbor.example/api/health
{"ok":true}
kiosk$ grep -aE '^(.*GET|Host|User-Agent|Accept|Proxy|Via)' /tmp/wire
....u...GET http://www.harbor.example/api/health HTTP/1.1
Host: www.harbor.example
User-Agent: curl/8.5.0
Accept: */*
Proxy-Connection: Keep-Alive
Via: 1.1 files.harbor.internal (squid/6.14)
kiosk$ kill $!
```

(`$!` is the number of the program that you have put into the background last. So this stops the listener.) The whole address in the first line, and in the answer a `Via` that says who has carried it. With TLS, `curl -v` shows the other kind of question. This is the beginning of its output:

```text
kiosk$ curl -sSv -x http://192.168.20.5:3128 https://www.harbor.example/api/health
*   Trying 192.168.20.5:3128...
* Connected to 192.168.20.5 (192.168.20.5) port 3128
* CONNECT tunnel: HTTP/1.1 negotiated
* allocate connect buffer
* Establish HTTP proxy tunnel to www.harbor.example:443
> CONNECT www.harbor.example:443 HTTP/1.1
> Host: www.harbor.example:443
> User-Agent: curl/8.5.0
> Proxy-Connection: Keep-Alive
>
< HTTP/1.1 200 Connection established
<
* CONNECT phase completed
* CONNECT tunnel established, response 200
* ALPN: curl offers h2,http/1.1
* TLSv1.3 (OUT), TLS handshake, Client hello (1):
...
```

Only after the `200` does TLS begin. Compare what the proxy could write down about the two:

```text
files$ tail -n 2 /run/netlab/proxy/access.log
15:25:56 192.168.10.50 TCP_MISS/200 273 GET http://www.harbor.example/api/health -> 192.0.2.80
15:25:58 192.168.10.50 TCP_TUNNEL/200 2266 CONNECT www.harbor.example:443 -> 192.0.2.80
```

Time, visitor, what the proxy did and the status code, the number of bytes, the question, and whom it has asked. The path `/api/health` is there once and missing once.

### Who asks for the name?

Let tcpdump listen for DNS questions on both machines, and fetch a page with a name that nobody has asked for yet:

```text
kiosk$ export http_proxy=http://192.168.20.5:3128 https_proxy=http://192.168.20.5:3128
kiosk$ tcpdump -i eth0 -n udp port 53 > /tmp/kiosk.txt 2>&1 &
files$ tcpdump -i eth0 -n udp port 53 > /tmp/files.txt 2>&1 &
kiosk$ curl -sS http://api.harbor.example/api/health
{"ok":true}
kiosk$ kill $!; cat /tmp/kiosk.txt
...
0 packets captured
files$ kill $!; cat /tmp/files.txt
...
15:34:18.750737 IP 192.168.20.5.49183 > 192.168.20.1.53: 8012+ A? api.harbor.example. (36)
15:34:18.754907 IP 192.168.20.5.49183 > 192.168.20.1.53: 56676+ AAAA? api.harbor.example. (36)
15:34:18.990116 IP 192.168.20.1.53 > 192.168.20.5.49183: 56676 0/1/0 (87)
15:34:18.991976 IP 192.168.20.1.53 > 192.168.20.5.49183: 8012 1/0/0 A 192.0.2.80 (52)
```

`kiosk` has not asked anybody. The proxy has.

The `export` line did something else: from now on, curl in this shell asks the proxy without `-x`. So does Python. SSH and `ping` do not care about it, and the proxy does not let you through to every port either:

```text
kiosk$ python3 -c 'import urllib.request as u; print(u.urlopen("https://www.harbor.example/").read())'
b'<h1>Harbor</h1>\n'
kiosk$ ssh -o ConnectTimeout=5 ann@192.0.2.80
ssh: connect to host 192.0.2.80 port 22: Connection timed out
kiosk$ nc -X connect -x 192.168.20.5:3128 192.0.2.80 22
nc: Proxy error: "HTTP/1.1 403 Forbidden"
```

The last command *did* ask with `CONNECT`, for port 22. A `CONNECT` could lead to every machine and every port in the world, so a careful proxy allows it only for 443. (The lab's proxy is not that careful. Its list says 80 and 443, for all questions.)

### The table is empty

`env -i` starts a program without the variables of the shell. This is roughly what `sudo`, `cron` and systemd do:

```text
kiosk$ curl -sS https://www.harbor.example/
<h1>Harbor</h1>
kiosk$ env -i PATH="$PATH" curl -sS -m 5 https://www.harbor.example/
curl: (28) Connection timed out after 5003 milliseconds
```

The same program, on the same machine, in the same second. If somebody says "it works when I do it by hand", this is one of the first things to look at: `env | grep -i proxy`, once in the shell and once in the service.

### The neighbour that can't be reached

On `desk` somebody runs a small page with the rota, on port 8000. `desk` is on the same switch as `kiosk`:

```text
desk$ mkdir /tmp/rota; cd /tmp/rota; echo "Monday: Ann" > index.html
desk$ python3 -m http.server 8000 > /dev/null 2>&1 &
kiosk$ curl -sS -o /dev/null -D - http://192.168.10.30:8000/
HTTP/1.1 403 Forbidden
Server: squid/6.14
Mime-Version: 1.0
Date: Thu, 24 Dec 2026 15:26:24 GMT
Content-Type: text/html;charset=utf-8
Content-Length: 3081
X-Squid-Error: ERR_ACCESS_DENIED 0
Vary: Accept-Language
Content-Language: en
Cache-Status: files.harbor.internal
Via: 1.1 files.harbor.internal (squid/6.14)
Connection: keep-alive
```

`403`: does `desk` refuse? Read who is speaking. `Server: squid` and `X-Squid-Error`. The question never reached `desk`. It went to the proxy, which does not like port 8000. **The repair** is on `kiosk`: don't ask a deputy for the neighbours.

```text
kiosk$ export no_proxy=192.168.0.0/16,.harbor.internal
kiosk$ curl -sS http://192.168.10.30:8000/
Monday: Ann
kiosk$ python3 -c 'import urllib.request as u; print(u.urlopen("http://192.168.10.30:8000/").read())'
...
urllib.error.HTTPError: HTTP Error 403: Forbidden
```

curl is content, and Python still gets the proxy's 403. This is the missing agreement about `no_proxy`. curl understands a whole network, Python does not. **Prove a repair with the program that had the problem**, not with curl. Here, the complete address has to be in the list as well:

```text
kiosk$ export no_proxy=192.168.0.0/16,192.168.10.30,.harbor.internal
kiosk$ python3 -c 'import urllib.request as u; print(u.urlopen("http://192.168.10.30:8000/").read())'
b'Monday: Ann\n'
```

Names are the better way: an entry such as `.harbor.internal` is understood by nearly all programs.

### Who has signed this?

The lab's proxy has a second door, port 3129. Behind it stands the filter that opens TLS. Ask for the same page at both doors:

```text
kiosk$ curl -sS -x http://192.168.20.5:3129 'https://www.harbor.example/api/health?name=ann'
curl: (60) SSL certificate problem: self-signed certificate in certificate chain
...
```

Is something wrong with the web site? `openssl` can go through a proxy too, and shows the certificate that arrives. `s:` is the owner, `i:` (the *issuer*) is the one who has signed:

```text
kiosk$ openssl s_client -proxy 192.168.20.5:3128 -connect www.harbor.example:443 -servername www.harbor.example < /dev/null 2>/dev/null | grep -A1 ' 0 s:'
 0 s:CN = www.harbor.example
   i:CN = Harbor Lab CA
kiosk$ openssl s_client -proxy 192.168.20.5:3129 -connect www.harbor.example:443 -servername www.harbor.example < /dev/null 2>/dev/null | grep -A1 ' 0 s:'
 0 s:CN = www.harbor.example
   i:CN = Harbor Office Filter
```

The same name, but another signature. The second certificate was written by the filter. If the company wants it that way, **the repair** is to give the program the filter's certificate:

```text
kiosk$ curl -sS --cacert /run/netlab/proxy/filter.crt -x http://192.168.20.5:3129 'https://www.harbor.example/api/health?name=ann'
{"ok":true}
files$ tail -n 1 /run/netlab/proxy/access.log
15:25:49 192.168.10.50 TCP_MISS/200 273 GET https://www.harbor.example/api/health? -> 2001:db8:80::80
```

And now the path of an `https://` page is in the log. Squid leaves out what comes after the `?`, out of politeness. It has read it all the same.

### Yesterday's page

A proxy in the middle can keep copies. The web server's page was last changed ten days ago (you make it so), and nobody has said how long it stays good:

```text
web$ touch -d '10 days ago' /run/netlab/www/index.html
kiosk$ curl -sS http://www.harbor.example/
<h1>Harbor</h1>
web$ echo '<h1>Harbor, now with coffee</h1>' > /run/netlab/www/index.html
kiosk$ curl -sS -D - http://www.harbor.example/
HTTP/1.1 200 OK
...
Age: 0
Cache-Status: files.harbor.internal;hit;detail=match
Via: 1.1 files.harbor.internal (squid/6.14)
Connection: keep-alive

<h1>Harbor</h1>
```

No coffee. `Cache-Status: …;hit` says it, and so does the proxy's log with `TCP_MEM_HIT` and no address behind the arrow: it has not asked anybody. You know the reason from the [HTTP page](/networking/services/http/). Without a word from the server, every cache guesses from the age of the page. **First aid** is to ask with "please don't use a copy". **The repair** belongs on the server: it has to say `Cache-Control`.

```text
kiosk$ curl -sS -H 'Cache-Control: no-cache' http://www.harbor.example/
<h1>Harbor, now with coffee</h1>
kiosk$ curl -sS http://www.harbor.example/
<h1>Harbor, now with coffee</h1>
```

The second question shows that the first one has renewed the copy for everybody.

One warning goes with this. A cache in the middle gives the same copy to *all* visitors. If a page with somebody's name and account gets into it, the next visitor sees it. This has happened to large companies. Personal pages need `Cache-Control: private` or `no-store`.

### Is it the first half or the second?

Four broken things, and what they look like from `kiosk`. The proxy itself is gone:

```text
$ sudo ./netlab.sh stop squid
kiosk$ curl -sS https://www.harbor.example/
curl: (7) Failed to connect to 192.168.20.5 port 3128 after 17 ms: Couldn't connect to server
files$ ss -ltn 'sport = :3128'
State Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
$ sudo ./netlab.sh start squid
kiosk$ curl -sS https://www.harbor.example/
<h1>Harbor, now with coffee</h1>
```

Look at the address in the message. It is the *proxy's*. This is the first half. Now three pages whose second half fails:

```text
kiosk$ curl -sS -o /dev/null -D - -w 'after %{time_total} s\n' http://nobody.harbor.example/ | grep -E 'HTTP|X-Squid|after'
HTTP/1.1 503 Service Unavailable
X-Squid-Error: ERR_DNS_FAIL 0
after 0.195974 s
kiosk$ curl -sS -o /dev/null -D - -w 'after %{time_total} s\n' http://192.0.2.53/ | grep -E 'HTTP|X-Squid|after'
HTTP/1.1 503 Service Unavailable
X-Squid-Error: ERR_CONNECT_FAIL 111
after 0.115169 s
kiosk$ curl -sS -o /dev/null -D - -w 'after %{time_total} s\n' http://192.0.2.99/ | grep -E 'HTTP|X-Squid|after'
HTTP/1.1 503 Service Unavailable
X-Squid-Error: ERR_CONNECT_FAIL 113
after 3.204026 s
```

Three times 503, and each time the proxy says why: no such name, *connection refused* (111, at once), *no route to host* (113, after three seconds of asking for the hardware address). They are the numbers that Linux gives to these errors. You know both from [TCP](/networking/transport/tcp-connections/). Only the place has changed: they are about the proxy's own connection. So **go to the proxy and test from there**: `files$ curl …`, `files$ dig …`.

With `https://`, curl shows only the number, `CONNECT tunnel failed, response 503`. To see the reason, ask once for the same name with `http://`, or read the proxy's log.

### The deputy who doesn't want to

```text
files$ sed -i 's|src 192.168.10.0/24|src 192.168.11.0/24|' /run/netlab/proxy/squid.conf
$ sudo ./netlab.sh reload squid
kiosk$ curl -sS https://www.harbor.example/
curl: (56) CONNECT tunnel failed, response 403
```

**Find it.** A 403 to a `CONNECT` is the proxy's own decision. Its log has the proof, because nobody stands behind the arrow. The rules say why:

```text
files$ tail -n 1 /run/netlab/proxy/access.log
15:27:59 192.168.10.50 TCP_DENIED/403 3435 CONNECT www.harbor.example:443 -> -
files$ grep -E '^(acl|http_access)' /run/netlab/proxy/squid.conf
acl office src 192.168.11.0/24
acl web_ports port 80 443
acl games dstdomain .games.example
http_access deny !web_ports
http_access deny games
http_access allow office
http_access deny all
...
```

`acl` gives a name to a group of questions, and `http_access` says what happens to it. The first line that fits decides, as in a [firewall](/networking/machines/firewalls/). `!` means "not": `deny !web_ports` forbids everything that is *not* on the list of ports. Go through it with our visitor, 192.168.10.50, who wants port 443. The port is on the list, so the first line does not fit. The site is no game. The address is not in the "office" of 192.168.11.0/24. So the last line catches it. Such a thing happens when a network gets new addresses and one list is forgotten. **Repair it and prove it:**

```text
files$ sed -i 's|192.168.11.0|192.168.10.0|' /run/netlab/proxy/squid.conf
$ sudo ./netlab.sh reload squid
kiosk$ curl -sS https://www.harbor.example/
<h1>Harbor, now with coffee</h1>
```

### The program behind the deputy

Now the developer's troubles, on `web`. This little program says what it knows about its visitor, and it insists on TLS for payments. Save it as `/tmp/app.py`:

```python
from http.server import BaseHTTPRequestHandler, HTTPServer


class App(BaseHTTPRequestHandler):
    def do_GET(self):
        visitor = self.headers.get("X-Forwarded-For") or self.client_address[0]
        scheme = self.headers.get("X-Forwarded-Proto") or "http"
        site = f"{scheme}://{self.headers['Host']}"
        if self.path == "/pay" and scheme != "https":
            self.send_response(302)          # nobody pays without a lock
            self.send_header("Location", f"https://{self.headers['Host']}/app/pay")
            self.end_headers()
            return
        self.send_response(200)
        self.end_headers()
        self.wfile.write(f"You are {visitor}. Our menu: {site}/app/menu\n".encode())


HTTPServer(("127.0.0.1", 8080), App).serve_forever()
```

Start it, and put the web server in front of it:

```text
web$ python3 /tmp/app.py 2> /tmp/app.log &
web$ sed -i 's|root /run/netlab/www;|&\n    location /app/ {\n      proxy_pass http://127.0.0.1:8080/;\n    }|' /run/netlab/nginx.conf
$ sudo ./netlab.sh reload nginx
laptop$ curl -4 -sS https://www.harbor.example/app/
You are 127.0.0.1. Our menu: http://127.0.0.1:8080/app/menu
```

Everything in this line is wrong, as Step 7 has said. If the program sent an email with this link, nobody could open it. Give it the right `Host`, and ask for the page where one pays:

```text
web$ sed -i 's|proxy_pass http://127.0.0.1:8080/;|&\n      proxy_set_header Host $host;|' /run/netlab/nginx.conf
$ sudo ./netlab.sh reload nginx
laptop$ curl -4 -sS https://www.harbor.example/app/
You are 127.0.0.1. Our menu: http://www.harbor.example/app/menu
laptop$ curl -sS -L -o /dev/null https://www.harbor.example/app/pay
curl: (47) Maximum (50) redirects followed
```

A browser says `ERR_TOO_MANY_REDIRECTS`. **Find it.** Look at where each redirect leads:

```text
laptop$ curl -s -o /dev/null -D - --max-redirs 2 -L https://www.harbor.example/app/pay | grep -E 'HTTP|location'
HTTP/2 302
location: https://www.harbor.example/app/pay
HTTP/2 302
location: https://www.harbor.example/app/pay
HTTP/2 302
location: https://www.harbor.example/app/pay
```

It sends you to the place where you already are. That only makes sense if the program believes that you are somewhere else, namely at `http://`. And from where it stands, it is right: its own connection has no TLS. **The repair** is to tell it, together with the visitor's address:

```text
web$ sed -i 's|proxy_set_header Host $host;|&\n      proxy_set_header X-Forwarded-Proto $scheme;\n      proxy_set_header X-Forwarded-For $remote_addr;|' /run/netlab/nginx.conf
web$ grep -A6 'location /app/' /run/netlab/nginx.conf
    location /app/ {
      proxy_pass http://127.0.0.1:8080/;
      proxy_set_header Host $host;
      proxy_set_header X-Forwarded-Proto $scheme;
      proxy_set_header X-Forwarded-For $remote_addr;
    }
    location = /old { return 301 /; }
$ sudo ./netlab.sh reload nginx
laptop$ curl -4 -sS -L https://www.harbor.example/app/pay
You are 203.0.113.2. Our menu: https://www.harbor.example/app/menu
```

These three lines belong into every `location` with a `proxy_pass`. Most frameworks also have a switch that says whether they may believe the headers (*trusted proxies*).

May they? Let a visitor lie:

```text
laptop$ curl -4 -sS -H 'X-Forwarded-For: 10.0.0.1' https://www.harbor.example/app/
You are 203.0.113.2. Our menu: https://www.harbor.example/app/menu
web$ sed -i 's|X-Forwarded-For $remote_addr|X-Forwarded-For $proxy_add_x_forwarded_for|' /run/netlab/nginx.conf
$ sudo ./netlab.sh reload nginx
laptop$ curl -4 -sS -H 'X-Forwarded-For: 10.0.0.1' https://www.harbor.example/app/
You are 10.0.0.1, 203.0.113.2. Our menu: https://www.harbor.example/app/menu
```

`$remote_addr` overwrites what the visitor has written. `$proxy_add_x_forwarded_for` appends to it. You need the second one if there are several proxies in a row, and then only the entries that your own proxies have added, from the right, are true. A program that reads the *first* entry believes the liar.

Clean up: `web$ kill %1`, and then `sudo ./netlab.sh fix`.

## Build it by hand

You will write a proxy of about 100 lines. It understands both kinds of question, has a list of forbidden names, and keeps a log. Everything runs on your own computer, with a small shop and a "vault" as servers.

### Build 1: Read a question

```python
import socket
import threading
from urllib.parse import urlsplit


def read_head(line: socket.socket) -> tuple[bytes, bytes]:
    """Read up to the empty line. Return the head, and what came after it."""
    data = b""
    while b"\r\n\r\n" not in data:
        more = line.recv(4096)
        if not more:
            raise ConnectionError("hung up in the middle of the question")
        data += more
    head, _, rest = data.partition(b"\r\n\r\n")
    return head, rest
```

You know this from the [HTTP page](/networking/services/http/). TCP delivers pieces, and a question is complete when the empty line has come. New is the second value: what came *after* the empty line may already belong to the tunnel, and must not get lost.

### Build 2: Two kinds of question

```python
def understand(head: bytes) -> tuple[str, str, int, bytes]:
    """What does the visitor want? Method, name, port, and the text for the server."""
    first, *headers = head.decode().split("\r\n")
    method, target, version = first.split(" ")
    if method == "CONNECT":                                # only a name and a port
        host, port = target.rsplit(":", 1)
        return method, host.lower(), int(port), b""        # CHESS and chess are the same name
    url = urlsplit(target)                                 # a whole address
    path = (url.path or "/") + ("?" + url.query if url.query else "")
    keep = [h for h in headers if not h.lower().startswith(("proxy-", "connection:"))]
    lines = [f"{method} {path} {version}", *keep, "Via: 1.1 office-proxy", "Connection: close"]
    question = "\r\n".join(lines) + "\r\n\r\n"
    return method, url.hostname or "", url.port or 80, question.encode()
```

This is Step 3 and Step 4. After a `CONNECT` there is only a name and a port, and nothing to pass on. Otherwise the whole address is taken apart: name and port for the proxy, the path for the server. Headers that were meant for the proxy alone (`Proxy-…`) stay here, and `Via` says who has had it in hand.

### Build 3: Rules, and a pipe

```python
FORBIDDEN = ("games.example",)
PORTS = (80, 443)


def allowed(host: str, port: int) -> bool:
    return port in PORTS and not any(host == f or host.endswith("." + f) for f in FORBIDDEN)


def pour(source: socket.socket, target: socket.socket) -> int:
    """Pass on every byte, unread, until the source has finished. How many were there?"""
    count = 0
    while data := source.recv(65536):
        target.sendall(data)
        count += len(data)
    return count
```

`allowed` sees a name and a port. That is all it can have for a page with TLS. `pour` is the whole secret of a tunnel: read bytes here, write them there, and never look at them.

### Build 4: The deputy

```python
class Proxy:
    def __init__(self, names: dict[tuple[str, int], tuple[str, int]]) -> None:
        self.names, self.log = names, []                   # names: the proxy's own DNS

    def serve(self, visitor: socket.socket) -> None:
        try:
            head, rest = read_head(visitor)
            self.handle(visitor, head, rest)
        except OSError as trouble:                         # one of them has hung up: the end for this visitor only
            self.log.append(f"gave up: {trouble}")
        visitor.close()

    def handle(self, visitor: socket.socket, head: bytes, rest: bytes) -> None:
        method, host, port, question = understand(head)
        target = f"{host}:{port}" if method == "CONNECT" else head.split(b" ")[1].decode()
        if not allowed(host, port):
            return self.refuse(visitor, 403, method, target)
        try:
            server = socket.create_connection(self.names[host, port], timeout=2)
            server.settimeout(None)                        # two seconds to open, but any time to answer
        except (KeyError, OSError):
            return self.refuse(visitor, 503, method, target)
        if method == "CONNECT":
            visitor.sendall(b"HTTP/1.1 200 Connection established\r\n\r\n")
        server.sendall(question + rest)
        threading.Thread(target=self.there, args=(visitor, server), daemon=True).start()
        size = pour(server, visitor)                       # and back
        self.log.append(f"{method:7} {target:28} {size} bytes came back")
        server.close()

    def there(self, visitor: socket.socket, server: socket.socket) -> None:
        try:
            pour(visitor, server)
            server.shutdown(socket.SHUT_WR)                # "that was my last word"
        except OSError:
            pass                                           # the other half has ended already

    def refuse(self, visitor: socket.socket, code: int, method: str, target: str) -> None:
        self.log.append(f"{method:7} {target:28} {code}")
        visitor.sendall(f"HTTP/1.1 {code} No\r\nServer: office-proxy\r\nContent-Length: 0\r\n\r\n".encode())
```

Follow `handle` once with your finger. First understand, then the rules, then the name, then the second connection. Every refusal has its own number: 403 is "I don't want to", 503 is "I can't".

Two pipes run at the same time, because in a tunnel both sides may speak whenever they like. One runs in a thread of its own (`there`), the other one here. With `SHUT_WR`, the proxy passes on the news that the visitor has finished speaking. If you forget this line, some servers wait for ever.

### Build 5: Two servers

```python
def listen(answer) -> tuple[str, int]:
    """A server on a free port of this computer. It calls answer() for each connection."""
    door = socket.create_server(("127.0.0.1", 0))

    def run() -> None:
        while True:
            threading.Thread(target=answer, args=(door.accept()[0],), daemon=True).start()

    threading.Thread(target=run, daemon=True).start()
    return door.getsockname()


heard: list[str] = []


def shop(line: socket.socket) -> None:
    """An ordinary web server."""
    head, _ = read_head(line)
    heard.append(head.decode().split("\r\n")[0])
    line.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 5\r\n\r\nsoup\n")
    line.close()


def vault(line: socket.socket) -> None:
    """Speaks a language that is not HTTP. The proxy cannot read it and need not."""
    word = line.recv(100)
    line.sendall(bytes(b ^ 42 for b in word))
    line.close()
```

`listen` gives every connection a thread of its own. Otherwise one open tunnel would keep everybody else waiting. The vault does not speak HTTP. It takes scrambled bytes and unscrambles them. For the proxy that must not make a difference.

### Build 6: Use it

```python
def ask(proxy: tuple[str, int], question: str, then: bytes = b"") -> str:
    """Send a question to the proxy. After a CONNECT, send `then` through the tunnel."""
    with socket.create_connection(proxy) as line:
        line.sendall(question.encode() + b"\r\n\r\n")
        if then:
            head, _ = read_head(line)
            if b" 200 " not in head:
                return head.decode().split("\r\n")[0]
            line.sendall(then)
        line.shutdown(socket.SHUT_WR)
        answer = b""
        while data := line.recv(4096):
            answer += data
    if then:
        return repr(answer)
    head, _, body = answer.partition(b"\r\n\r\n")
    return head.decode().split("\r\n")[0] + (f" -> {body.decode().strip()}" if body else "")


def start_servers() -> dict[tuple[str, int], tuple[str, int]]:
    """Start the shop and the vault. Return the proxy's own DNS: which name and port is where?"""
    return {
        ("shop.example", 80): listen(shop),
        ("vault.example", 443): listen(vault),
        ("old.example", 80): ("127.0.0.1", 9),             # nobody listens there
    }


office = Proxy(start_servers())
door = listen(office.serve)
print("page     ", ask(door, "GET http://shop.example/menu HTTP/1.1\r\nHost: shop.example"))
print("tunnel   ", ask(door, "CONNECT vault.example:443 HTTP/1.1", bytes(b ^ 42 for b in b"secret")))
print("forbidden", ask(door, "CONNECT chess.games.example:443 HTTP/1.1", b"hello"))
print("no name  ", ask(door, "GET http://shpo.example/ HTTP/1.1\r\nHost: shpo.example"))
print("dead     ", ask(door, "GET http://old.example/ HTTP/1.1\r\nHost: old.example"))
print("the shop heard:", heard[0])
print("the proxy's log:")
for line in office.log:
    print("  " + line)
```

### Check it

```text
page      HTTP/1.1 200 OK -> soup
tunnel    b'secret'
forbidden HTTP/1.1 403 No
no name   HTTP/1.1 503 No
dead      HTTP/1.1 503 No
the shop heard: GET /menu HTTP/1.1
the proxy's log:
  GET     http://shop.example/menu     43 bytes came back
  CONNECT vault.example:443            6 bytes came back
  CONNECT chess.games.example:443      403
  GET     http://shpo.example/         503
  GET     http://old.example/          503
```

Compare the first two lines of the log. For the shop, the proxy can write down the whole address. For the vault it has a name, a port and "6 bytes". And look at what the shop has heard: `GET /menu`, an ordinary question, as if no proxy existed.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Let the proxy keep a copy of each answer for half a second. Ask three times: twice at once, and once after 0.6 seconds. (The shop hears two questions, not three. The second line of the log says "from memory".)
2. Write `goes_direct(host, no_proxy)`, the decision that a program makes *before* it asks a proxy. The list is `.harbor.internal, 192.168.0.0/16, 127.0.0.1`. Watch out for `notharbor.internal`. (Direct: `rota.harbor.internal`, `harbor.internal`, `192.168.10.30` and `127.0.0.1`. By proxy: `notharbor.internal`, `192.0.2.80` and `www.harbor.example`.)
3. The proxy wants to know who is asking. Without a `Proxy-Authorization` header, it answers `407 Proxy Authentication Required`. (The first question gets the 407, and the shop hears nothing of it. The second one, with name and password, gets the soup.)
4. In the lab, forbid `www.harbor.example` in the settings of Squid, by adding it to the line `acl games`. Then try to get the same page in a different way. (`https://www.harbor.example/` gives 403. `https://web.harbor.example/` and `curl -k https://192.0.2.80/` still show the page. A list of names stops an accident, not a person who looks for a way round. Whoever is serious about it allows a few names and forbids the rest.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import base64
import ipaddress
import time


# 1. A proxy that keeps copies.
class Copy:
    """Looks like the visitor's connection, and remembers what was sent."""

    def __init__(self, line: socket.socket) -> None:
        self.line, self.sent = line, b""

    def sendall(self, data: bytes) -> None:
        self.sent += data
        self.line.sendall(data)

    def __getattr__(self, name: str):
        return getattr(self.line, name)


class Keeping(Proxy):
    def __init__(self, names, seconds: float) -> None:
        super().__init__(names)
        self.seconds, self.kept = seconds, {}

    def handle(self, visitor, head, rest) -> None:
        method, target, _ = head.decode().split("\r\n")[0].split(" ")
        when, answer = self.kept.get(target, (0.0, b""))
        if method == "GET" and time.monotonic() - when < self.seconds:
            self.log.append(f"GET     {target:28} from memory")
            visitor.sendall(answer)
            return
        copy = Copy(visitor)
        super().handle(copy, head, rest)
        if method == "GET" and copy.sent.startswith(b"HTTP/1.1 200"):
            self.kept[target] = (time.monotonic(), copy.sent)


heard.clear()
office = Keeping(start_servers(), seconds=0.5)
door = listen(office.serve)
page = "GET http://shop.example/menu HTTP/1.1\r\nHost: shop.example"
for pause in (0, 0, 0.6):
    time.sleep(pause)
    print(ask(door, page))
print("questions that reached the shop:", len(heard))
for line in office.log:
    print("  " + line)


# 2. Is a proxy needed at all?
def goes_direct(host: str, no_proxy: str) -> bool:
    """Is this host on the list of those that need no proxy?"""
    try:
        address = ipaddress.ip_address(host)
    except ValueError:
        address = None
    for entry in no_proxy.replace(" ", "").split(","):
        if entry == "*":
            return True
        if address and "/" in entry:
            if address in ipaddress.ip_network(entry, strict=False):
                return True
        elif entry:
            name = entry.lstrip(".")
            if host == name or (not address and host.endswith("." + name)):
                return True
    return False


LIST = ".harbor.internal, 192.168.0.0/16, 127.0.0.1"
for host in ("rota.harbor.internal", "harbor.internal", "notharbor.internal",
             "192.168.10.30", "192.0.2.80", "127.0.0.1", "www.harbor.example"):
    print(f"{host:22}", "direct" if goes_direct(host, LIST) else "proxy")


# 3. Who is asking?
PEOPLE = {"ann": "tea-at-four"}


class Guarded(Proxy):
    def handle(self, visitor, head, rest) -> None:
        for line in head.decode().split("\r\n")[1:]:
            name, _, value = line.partition(": ")
            if name.lower() == "proxy-authorization":
                ticket = base64.b64decode(value.split()[1]).decode()
                user, _, word = ticket.partition(":")
                if PEOPLE.get(user) == word:
                    return super().handle(visitor, head, rest)
        method = head.decode().split(" ")[0]
        self.log.append(f"{method:7} somebody without a password   407")
        visitor.sendall(b"HTTP/1.1 407 Proxy Authentication Required\r\n"
                        b'Proxy-Authenticate: Basic realm="office"\r\n\r\n')


heard.clear()
office = Guarded(start_servers())
door = listen(office.serve)
page = "GET http://shop.example/menu HTTP/1.1\r\nHost: shop.example"
ticket = base64.b64encode(b"ann:tea-at-four").decode()
print(ask(door, page))
print(ask(door, f"{page}\r\nProxy-Authorization: Basic {ticket}"))
print("the shop heard:", heard)
for line in office.log:
    print("  " + line)
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
proxy, for each visitor:
  read the question up to the empty line
  CONNECT name:port ?       name and port are all I know
  otherwise                 take the whole address apart: name, port, path
  my rules say no           403
  I can't find the name, or nobody opens there: 503
  open a second connection to the server
  CONNECT ?                 tell the visitor "200 Connection established"
  otherwise                 ask the server for the path, and add Via
  pass on every byte in both directions, until one side has finished
  write one line into the log
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import socket
import threading
from urllib.parse import urlsplit


def read_head(line: socket.socket) -> tuple[bytes, bytes]:
    """Read up to the empty line. Return the head, and what came after it."""
    data = b""
    while b"\r\n\r\n" not in data:
        more = line.recv(4096)
        if not more:
            raise ConnectionError("hung up in the middle of the question")
        data += more
    head, _, rest = data.partition(b"\r\n\r\n")
    return head, rest


def understand(head: bytes) -> tuple[str, str, int, bytes]:
    """What does the visitor want? Method, name, port, and the text for the server."""
    first, *headers = head.decode().split("\r\n")
    method, target, version = first.split(" ")
    if method == "CONNECT":                                # only a name and a port
        host, port = target.rsplit(":", 1)
        return method, host.lower(), int(port), b""        # CHESS and chess are the same name
    url = urlsplit(target)                                 # a whole address
    path = (url.path or "/") + ("?" + url.query if url.query else "")
    keep = [h for h in headers if not h.lower().startswith(("proxy-", "connection:"))]
    lines = [f"{method} {path} {version}", *keep, "Via: 1.1 office-proxy", "Connection: close"]
    question = "\r\n".join(lines) + "\r\n\r\n"
    return method, url.hostname or "", url.port or 80, question.encode()


FORBIDDEN = ("games.example",)
PORTS = (80, 443)


def allowed(host: str, port: int) -> bool:
    return port in PORTS and not any(host == f or host.endswith("." + f) for f in FORBIDDEN)


def pour(source: socket.socket, target: socket.socket) -> int:
    """Pass on every byte, unread, until the source has finished. How many were there?"""
    count = 0
    while data := source.recv(65536):
        target.sendall(data)
        count += len(data)
    return count


class Proxy:
    def __init__(self, names: dict[tuple[str, int], tuple[str, int]]) -> None:
        self.names, self.log = names, []                   # names: the proxy's own DNS

    def serve(self, visitor: socket.socket) -> None:
        try:
            head, rest = read_head(visitor)
            self.handle(visitor, head, rest)
        except OSError as trouble:                         # one of them has hung up: the end for this visitor only
            self.log.append(f"gave up: {trouble}")
        visitor.close()

    def handle(self, visitor: socket.socket, head: bytes, rest: bytes) -> None:
        method, host, port, question = understand(head)
        target = f"{host}:{port}" if method == "CONNECT" else head.split(b" ")[1].decode()
        if not allowed(host, port):
            return self.refuse(visitor, 403, method, target)
        try:
            server = socket.create_connection(self.names[host, port], timeout=2)
            server.settimeout(None)                        # two seconds to open, but any time to answer
        except (KeyError, OSError):
            return self.refuse(visitor, 503, method, target)
        if method == "CONNECT":
            visitor.sendall(b"HTTP/1.1 200 Connection established\r\n\r\n")
        server.sendall(question + rest)
        threading.Thread(target=self.there, args=(visitor, server), daemon=True).start()
        size = pour(server, visitor)                       # and back
        self.log.append(f"{method:7} {target:28} {size} bytes came back")
        server.close()

    def there(self, visitor: socket.socket, server: socket.socket) -> None:
        try:
            pour(visitor, server)
            server.shutdown(socket.SHUT_WR)                # "that was my last word"
        except OSError:
            pass                                           # the other half has ended already

    def refuse(self, visitor: socket.socket, code: int, method: str, target: str) -> None:
        self.log.append(f"{method:7} {target:28} {code}")
        visitor.sendall(f"HTTP/1.1 {code} No\r\nServer: office-proxy\r\nContent-Length: 0\r\n\r\n".encode())


def listen(answer) -> tuple[str, int]:
    """A server on a free port of this computer. It calls answer() for each connection."""
    door = socket.create_server(("127.0.0.1", 0))

    def run() -> None:
        while True:
            threading.Thread(target=answer, args=(door.accept()[0],), daemon=True).start()

    threading.Thread(target=run, daemon=True).start()
    return door.getsockname()


heard: list[str] = []


def shop(line: socket.socket) -> None:
    """An ordinary web server."""
    head, _ = read_head(line)
    heard.append(head.decode().split("\r\n")[0])
    line.sendall(b"HTTP/1.1 200 OK\r\nContent-Length: 5\r\n\r\nsoup\n")
    line.close()


def vault(line: socket.socket) -> None:
    """Speaks a language that is not HTTP. The proxy cannot read it and need not."""
    word = line.recv(100)
    line.sendall(bytes(b ^ 42 for b in word))
    line.close()


def ask(proxy: tuple[str, int], question: str, then: bytes = b"") -> str:
    """Send a question to the proxy. After a CONNECT, send `then` through the tunnel."""
    with socket.create_connection(proxy) as line:
        line.sendall(question.encode() + b"\r\n\r\n")
        if then:
            head, _ = read_head(line)
            if b" 200 " not in head:
                return head.decode().split("\r\n")[0]
            line.sendall(then)
        line.shutdown(socket.SHUT_WR)
        answer = b""
        while data := line.recv(4096):
            answer += data
    if then:
        return repr(answer)
    head, _, body = answer.partition(b"\r\n\r\n")
    return head.decode().split("\r\n")[0] + (f" -> {body.decode().strip()}" if body else "")


def start_servers() -> dict[tuple[str, int], tuple[str, int]]:
    """Start the shop and the vault. Return the proxy's own DNS: which name and port is where?"""
    return {
        ("shop.example", 80): listen(shop),
        ("vault.example", 443): listen(vault),
        ("old.example", 80): ("127.0.0.1", 9),             # nobody listens there
    }


if __name__ == "__main__":
    office = Proxy(start_servers())
    door = listen(office.serve)
    print("page     ", ask(door, "GET http://shop.example/menu HTTP/1.1\r\nHost: shop.example"))
    print("tunnel   ", ask(door, "CONNECT vault.example:443 HTTP/1.1", bytes(b ^ 42 for b in b"secret")))
    print("forbidden", ask(door, "CONNECT chess.games.example:443 HTTP/1.1", b"hello"))
    print("no name  ", ask(door, "GET http://shpo.example/ HTTP/1.1\r\nHost: shpo.example"))
    print("dead     ", ask(door, "GET http://old.example/ HTTP/1.1\r\nHost: old.example"))
    print("the shop heard:", heard[0])
    print("the proxy's log:")
    for line in office.log:
        print("  " + line)
```

</div>
</div>

## When it breaks

| What you see | What is behind it | Look at | Repair |
| --- | --- | --- | --- |
| The browser works, a program or `ping` does not | The program was not told about the proxy | <code>env &#124; grep -i proxy</code> | Set `https_proxy` where this program reads it |
| It works in the shell, but not with `sudo`, at night or as a service | An empty table of variables | The unit or the crontab | `Environment=https_proxy=…` in the unit |
| `Could not resolve proxy` | The name of the proxy is wrong | The variable, letter by letter | Correct it |
| `Failed to connect to … port 3128` | The proxy is not running, or listens somewhere else | `ss -ltnp` on the proxy | Start it, or correct the port |
| `403` for everything | The proxy's rules do not know your network | Its log: `DENIED` | Correct the rule |
| `403` only for `https://`, or only for one port | The port is not on the list of allowed ones | The log, and the rules for ports | Add the port, if it should be allowed |
| `403` or `503` for a machine in your own office | You ask the proxy for a neighbour | `Server:` in the answer | `no_proxy` |
| `407` | The proxy wants a name and a password, or the password has expired | The proxy's log | New password. It is often in several places |
| `503` with "DNS" | The *proxy's* name server | Does the program have one of its own? `grep dns_nameservers squid.conf`. Then `dig @THIS_ONE` on the proxy, and only without such a line a plain `dig` | Its own setting, or `resolv.conf`. Then **restart** it, see below |
| `503` or `504` after some seconds | The proxy's way to the server | `curl` on the proxy itself | The firewall or the route of the proxy |
| `self-signed certificate in certificate chain`, only in some programs | A filter opens TLS, and the program has a list of its own | Who has signed? `openssl s_client -proxy` | Give the program the company's certificate |
| An old page, for everybody in the office | A copy in the proxy | `Age`, `Via`, `Cache-Status` | `Cache-Control` on the server |
| All visitors come from one address | A reverse proxy without `X-Forwarded-For` | The proxy's settings | The three lines from above |
| Too many redirects | The program does not know that the visitor has TLS | Where does `Location` lead? | `X-Forwarded-Proto` |

### Somebody stands in front of the kiosk

This script hides one of six faults on the way from the kiosk to the page. Save it as `hide-proxy.sh` next to `netlab.sh`, and run it with `bash hide-proxy.sh`:

```bash
lab="sudo ./netlab.sh"; conf=/run/netlab/proxy/squid.conf
$lab fix > /dev/null 2>&1; $lab extra proxy > /dev/null 2>&1
case $((RANDOM % 6)) in
0) $lab stop squid ;;
1) sudo sed -i 's|src 192.168.10.0/24|src 192.168.11.0/24|' $conf ;;
2) sudo sed -i 's|^http_port 3128|http_port 3182|' $conf ;;
3) echo 'dns_nameservers 192.168.20.35' | sudo tee -a $conf > /dev/null ;;
4) sudo sed -i 's|web_ports port 80 443|web_ports port 80|' $conf ;;
5) $lab run gw nft insert rule inet filter forward iifname eth1 oifname eth2 tcp dport 443 drop ;;
esac
$lab reload squid > /dev/null 2>&1
echo 'A visitor stands in front of the kiosk and gets no page. curl says:'
$lab run kiosk curl -sS -o /dev/null -x http://192.168.20.5:3128 https://www.harbor.example/
```

1. Read the message. Is it the first half that is broken, the second, or neither?
2. Which *one* command decides between the causes that are left?
3. Repair it, and prove it from the kiosk.

<details class="solution" markdown="1">
<summary>The six faults, and what gives each of them away</summary>

The message divides them into three pairs.

**`Failed to connect to 192.168.20.5 port 3128`: the first half.** Nobody opens the door. Ask on `files` which doors there are:

```text
files$ ss -ltnp | grep squid
```

*No line at all:* Squid is not running. `sudo ./netlab.sh start squid`. *Two lines, 3129 and 3182:* it is running and listens at the wrong port. Somebody has swapped two digits.

```text
files$ grep -n '^http_port' /run/netlab/proxy/squid.conf
files$ sed -i 's|^http_port 3182|http_port 3128|' /run/netlab/proxy/squid.conf
$ sudo ./netlab.sh reload squid
```

**`CONNECT tunnel failed, response 403`: the proxy doesn't want to.** Is it against *you*, or against *this question*? Ask for the same page without TLS:

```text
kiosk$ curl -sS -o /dev/null -w '%{http_code}\n' -x http://192.168.20.5:3128 http://www.harbor.example/
```

*403 again:* it is about the visitor. The line `acl office src` has the wrong network. Repair it as above. *200:* only port 443 is refused.

```text
files$ grep -n web_ports /run/netlab/proxy/squid.conf
6:acl web_ports port 80
10:http_access deny !web_ports
files$ sed -i 's|web_ports port 80|web_ports port 80 443|' /run/netlab/proxy/squid.conf
$ sudo ./netlab.sh reload squid
```

**`CONNECT tunnel failed, response 503`: the second half.** Stand where the proxy stands, and ask for the page yourself:

```text
files$ curl -sS -m 5 -o /dev/null -w '%{http_code}\n' https://www.harbor.example/
```

*A timeout here too:* it is not the proxy's fault. The machine `files` can't get out. Its packets pass `gw`, so look at the firewall there. (The number of your rule may be another one.)

```text
gw$ nft -a list chain inet filter forward | grep 443
                iifname "eth1" oifname "eth2" tcp dport 443 drop # handle 9
gw$ nft delete rule inet filter forward handle 9
```

*200:* the machine can do it, and the program on it can't. So the difference is in the program's own settings. Ask for the page without TLS, to see the reason:

```text
kiosk$ curl -sS -o /dev/null -D - -x http://192.168.20.5:3128 http://www.harbor.example/ | grep X-Squid
X-Squid-Error: ERR_DNS_FAIL 0
files$ grep -n '^dns' /run/netlab/proxy/squid.conf
17:dns_timeout 5 seconds
38:dns_nameservers 192.168.20.35
files$ sed -i '/^dns_nameservers/d' /run/netlab/proxy/squid.conf
$ sudo ./netlab.sh restart squid
```

Squid has a name server of its own in its settings, and this one does not exist. `dig` on `files` would have said that everything is fine, because `dig` reads `resolv.conf`.

Why a restart, when a reload was enough for the others? Try the reload, and the kiosk still gets 503, for almost a minute. Squid has written down that this name *can't be found*, and it believes its note for 60 seconds, also after a reload. Many programs remember a failure like this. **If you are sure of a repair that has to do with names, and nothing changes, wait a minute before you take it back.**

**The proof** is the same for all six, from the place where the visitor stands:

```text
kiosk$ curl -sS -x http://192.168.20.5:3128 https://www.harbor.example/
<h1>Harbor</h1>
```

</details>

## Check yourself

<details class="check">
<summary>How many TCP connections are there between a visitor and a server with a NAT in between, and how many with a proxy?</summary>
<p>One with a NAT, two with a proxy.</p>
</details>

<details class="check">
<summary>Why is the whole address in the first line of a question to a proxy, and only the path in a question to a server?</summary>
<p>The proxy fetches from every server in the world, so it has to be told which one. A server knows that it is meant itself.</p>
</details>

<details class="check">
<summary>What does a proxy learn about a page with <code>https://</code>, and what not?</summary>
<p>The name, the port, the time and the number of bytes. Not the path, not the headers, not the content. Unless it opens TLS.</p>
</details>

<details class="check">
<summary>A colleague's script works in the shell and fails every night in <code>cron</code> with a timeout. What do you look at first?</summary>
<p>At the variables: <code>env | grep -i proxy</code> in the shell, and what the crontab sets. <code>cron</code> begins with an almost empty table, so the script goes straight to the server, and the firewall drops it.</p>
</details>

<details class="check">
<summary><code>curl</code> says <code>CONNECT tunnel failed, response 403</code>. Why can't this number come from the web server?</summary>
<p>At this moment there is no tunnel yet, so nobody has spoken with the web server. The number is the proxy's answer to <code>CONNECT</code>: its rules forbid it.</p>
</details>

<details class="check">
<summary>You get 503 from the proxy. On your own computer, <code>dig</code> finds the name. Why does that prove nothing?</summary>
<p>The proxy looks up the name, and it may ask a different name server. On the proxy, look first whether the program has a name server of its own in its settings, and ask exactly this one: <code>dig @SERVER</code>.</p>
</details>

<details class="check">
<summary>How do you find out whether somebody opens your TLS, with one look?</summary>
<p>Look at who has signed the certificate: <code>openssl s_client -proxy …</code>, or a click on the lock in the browser. If it is the company's own filter, it reads along.</p>
</details>

<details class="check">
<summary>Your program behind a reverse proxy sends its visitors round in a circle. Which header is missing, and why does its absence lead to a circle?</summary>
<p><code>X-Forwarded-Proto: https</code>. TLS ends at the proxy, so the program sees plain HTTP and sends the visitor to <code>https://</code>, where they already are. The next question looks exactly the same to it.</p>
</details>
