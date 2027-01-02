---
title: "Load balancers"
description: Spread the work over many machines, survive the death of one of them, and learn who is really speaking when you see a 502.
level: Advanced
time: 80 min
prereqs:
  - /networking/services/http/
  - /networking/transport/tcp-connections/
  - /networking/ip/nat/
next:
  - /networking/design/topologies/
papers:
  - eisenbud-2016
---

## The problem

Your web server manages 400 requests per second. Next week there will be 1,000. You buy two more. Now you have three servers with three addresses, and your users know only one name.

And there is a second problem, which will turn out to be the more important one. On Thursday night one of the three crashes. **How do users reach a machine that is alive, without anyone having to get up?**

## Building the idea

### Step 1: DNS alone is not enough

The first idea: give the name three addresses. DNS returns all of them, in changing order, and each browser starts with the first one it gets.

That does spread the work. And when a server dies? It depends on *how* it dies:

- **It refuses.** Then a browser, and `curl` too, simply tries the next address. Hardly anyone notices.
- **It is silent.** Then the program has to give up waiting before it can try the next one. Depending on the program, this takes seconds or even minutes. And some programs know only the first address.
- **It answers, but with an error.** Then nobody tries another one. An answer is an answer. A third of the users see the error page.

You can take the address out of DNS. But it stays in everyone's [notes](/networking/services/dns-in-practice/) until the TTL runs out. And DNS never knows how busy a server is.

So you need someone in between who makes the decision anew **for each connection**.

### Step 2: One address, many machines behind it

A **load balancer** owns the address that everybody knows. Behind it stands a group of servers, the **pool**. There are two ways to pass on work, and they are named after the [layers](/networking/foundations/layers/):

**Layer 4** looks only at addresses and ports. It rewrites the destination and passes the packets on, like [NAT](/networking/ip/nat/) in the other direction. The TCP connection exists between the user and the server. It is fast, and works for every protocol. It cannot say "this path to that server", because it does not read any paths. And it only works if the server's answers come back *through the balancer*, where the address is put right again. You will see below what happens if they don't. (Very large sites use another kind. It leaves the address as it is and wraps the packet up. The server knows the public address too, and answers the user directly. This is called **direct server return**, and the balancer in the paper below works like this.)

**Layer 7** speaks the protocol itself, nearly always HTTP. The user's connection ends here, TLS included. The balancer reads the request, decides, and asks a server through a connection of its own. So it is a **reverse proxy**. It can do a lot: different paths to different servers, a second try, compression, error pages.

The price: the servers see the *balancer's* address as the sender. So it writes the real one into a header, `X-Forwarded-For`. Only believe what your own balancer has written there, because any user can send such a header too. You will do it yourself below.

### Step 3: Who gets the next one?

- **In turn** (round robin): a, b, c, a, b, c. Good if all servers and all requests are about equal.
- **Fewest open requests** (least connections): whoever has the least to do. If one server is slow, its requests stay open longer, and it automatically gets fewer.
- **By user**: the same user always goes to the same server. This is needed if the server keeps something in its memory, such as a shopping basket. It is called a **sticky session**, and it makes everything harder. Better to keep the basket in a shared database.

If you assign by user, *how* you calculate matters. "User number modulo number of servers" has a nasty property. If you go from four servers to three, three quarters of all users get a different one, and not just the quarter whose server is gone. There are better methods that move only this quarter. The [consistent hashing page](/distributed-systems/scaling/consistent-hashing/) explains them.

### Step 4: Who is alive?

There are two ways to find out. The balancer can **learn it from its visitors**: a request to b has failed, so b gets nothing for the next ten seconds. nginx does this. Or it can **ask by itself**, every few seconds: "Are you well?" This is the **health check**. If it fails several times in a row, the server is taken out of the pool. HAProxy and the balancers of the large clouds do this.

What should it ask?

- **Is the port open?** Then a program that hangs still counts as healthy.
- **Does `/health` give a 200?** Better. But if `/health` itself asks the database, and the database is slow for 15 seconds, then **all** servers are taken out at the same moment. A small problem has become a total failure.

So ask whether *this server* can work, not whether the whole world is in order.

Between the crash and the decision there is a gap: with a check every 5 seconds and three failures, 10 to 15 seconds. During this time, a third of the users see an error. A second try on another server closes this gap, but only for requests that you may repeat. "Show the page" yes, "transfer 100 euros" no. If the server has refused the connection, a second try is always safe, because nobody has read the request yet. If the answer is only *late*, the money may already be on its way.

### Step 5: The remaining ones must be able to carry it

If one of three servers fails, the other two get half as much again. At 60 % load before, that makes 90 %. At 70 % it makes 105 %, and the next one falls, and then the last one.

So plan like this: *n* servers must be enough even when one is missing. With three, each may carry at most 66 %. With ten, 90 %.

### Step 6: And who watches the watchman?

Now everything hangs on the balancer. So there are two of them, which share one address. The one at work sends a sign of life every second, and the other one listens. If it has heard nothing for three seconds, it takes over the address and tells the network with a [gratuitous ARP](/networking/link/arp/): "192.0.2.80 is now with me." The best known protocol for this is **VRRP**.

Really large sites give many balancers the same address in many places, by [anycast](/networking/ip/broadcast-multicast-anycast/).

## What people get wrong

- **"The balancer makes the site faster."** It makes it bigger and tougher. A single request takes a little longer.
- **"502 comes from my server."** It comes from the balancer, and it is *about* your server. The table below shows the difference.
- **"All servers are at 50 %, so we have room."** Not if one of only two fails.
- **"The user's address is in the connection."** Behind a layer 7 balancer it is the balancer's address. If you block it, you block everyone.
- **"The health check is green, so all is well."** It is green for the question that it asks.

## Try it yourself

{% include viz.html type="lb-queue" title="Who gets the next request?" %}

1. Take turns, with one slow server. What happens to a third of the users?
2. Now choose "fewest open requests". Who told the balancer that c is slow?
3. "Always the same server per user", with equal servers. Why is b still overloaded?

And this is what goes on in the two kinds of balancers:

{% include viz.html type="net-scene" group="balance" title="Layer 4, layer 7, and a dead server" %}

## See it for real

In the lab, you can put three equal servers behind web:

```bash
sudo ./netlab.sh extra balancer
```

```text
              203.0.113.2                    .---- shop-a  10.0.0.1
  laptop ----- (office) ----- web -----------+---- shop-b  10.0.0.2
                      192.0.2.80  10.0.0.254 '---- shop-c  10.0.0.3
```

Each shop is a small program on port 8000. It says its name, what its tea costs, and what it knows about the visitor. On web, two balancers wait: nginx on port 8080 and HAProxy on port 8070. (HAProxy has to be installed: `apt install haproxy`.) They do the same job, and each of them can do something that the other can't.

### The settings of a balancer

```text
web$ sed -n '/^  upstream/,$p' /run/netlab/lb/nginx.conf
  upstream shops {
    zone shops 64k;
    server 10.0.0.1:8000;
    server 10.0.0.2:8000;
    server 10.0.0.3:8000;
  }
  server {
    listen 8080;
    proxy_connect_timeout 2s;
    proxy_read_timeout 2s;
    proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
    location / { proxy_pass http://shops; }
  }
}
```

Read it aloud. "There is a group named *shops*, and these are its three members. I listen on port 8080. I wait two seconds for a connection, and two seconds for an answer. I write down who asked me, in a header. And everything goes to the shops." That is a whole balancer. The rest of the file is only about logs and folders.

```text
laptop$ curl -s 'http://192.0.2.80:8080/?[1-4]'
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-b: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
web$ cat /run/netlab/lb/access.log
203.0.113.2 "GET /?1 HTTP/1.1" 200 from 10.0.0.1:8000 after 0.048 s
203.0.113.2 "GET /?2 HTTP/1.1" 200 from 10.0.0.2:8000 after 0.025 s
203.0.113.2 "GET /?3 HTTP/1.1" 200 from 10.0.0.3:8000 after 0.027 s
203.0.113.2 "GET /?4 HTTP/1.1" 200 from 10.0.0.1:8000 after 0.014 s
```

a, b, c, in turn. (`[1-4]` lets curl ask four times.) For the shops, the connection comes from 10.0.0.254, the balancer. The laptop's address, or rather the office's NAT, is only in the header.

Look at the log line, too. It says `from 10.0.0.1:8000`: *who* gave the answer. This is not in nginx's usual log. Somebody has to switch it on, with `$upstream_addr` in the `log_format`. If you run a balancer, do this today. It is the first thing that you will want to know tonight.

### A server dies, and nobody notices

```text
$ sudo ./netlab.sh stop shop-b
laptop$ curl -s 'http://192.0.2.80:8080/?[1-5]'
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
web$ tail -n 5 /run/netlab/lb/access.log
203.0.113.2 "GET /?1 HTTP/1.1" 200 from 10.0.0.2:8000, 10.0.0.3:8000 after 0.025 s
203.0.113.2 "GET /?2 HTTP/1.1" 200 from 10.0.0.3:8000 after 0.017 s
203.0.113.2 "GET /?3 HTTP/1.1" 200 from 10.0.0.1:8000 after 0.024 s
203.0.113.2 "GET /?4 HTTP/1.1" 200 from 10.0.0.3:8000 after 0.014 s
203.0.113.2 "GET /?5 HTTP/1.1" 200 from 10.0.0.1:8000 after 0.015 s
```

All five visitors have their page. Look at the first line of the log: `from 10.0.0.2:8000, 10.0.0.3:8000`. nginx has asked b, was refused, and has asked c. Then it left b alone for ten seconds.

This is wonderful, and it is a trap. Nobody has noticed that b is dead. **You haven't either.** If another one dies tomorrow, one is left for all the work. The only place where it can be read is this file:

```text
web$ tail -n 1 /run/netlab/lb/error.log
13:35:47 [error] connect() failed (111: Connection refused) while connecting to upstream,
    request: "GET /?1 HTTP/1.1", upstream: "http://10.0.0.2:8000/?1"
```

(Here and below, the lines of the logs are shortened. A real one begins with the date and has the numbers of the process and the connection in it.) So a balancer needs somebody who watches it, and who asks each machine behind it by its own address, not only the balancer. The page about [watching a network](/networking/services/monitoring/) shows how to ask every minute, and how to be woken up only once. Start the shop again: `sudo ./netlab.sh start shop-b`.

### Every third request fails: find it, repair it, prove it

Break something with `sudo rm /run/netlab/lb/shop-b/prices`, and try to forget what you did.

```text
laptop$ curl -s -o /dev/null -w '%{http_code} ' 'http://192.0.2.80:8080/?[1-9]'
200 200 200 500 200 200 500 200 200
```

A steady pattern: every third one. **Find it.** Count the machines behind the address: three. So ask the log, and then ask each machine directly, past the balancer:

```text
web$ tail -n 4 /run/netlab/lb/access.log
203.0.113.2 "GET /?6 HTTP/1.1" 200 from 10.0.0.3:8000 after 0.024 s
203.0.113.2 "GET /?7 HTTP/1.1" 500 from 10.0.0.2:8000 after 0.012 s
203.0.113.2 "GET /?8 HTTP/1.1" 200 from 10.0.0.1:8000 after 0.026 s
203.0.113.2 "GET /?9 HTTP/1.1" 200 from 10.0.0.3:8000 after 0.020 s
web$ curl -s 'http://10.0.0.[1-3]:8000/'
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
shop-b: sorry. You are 10.0.0.254, X-Forwarded-For: None
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
```

It is shop-b. But why has the balancer not left it out, as before? Because b *answers*. A 500 is an answer, and nginx passes it on.

**First aid** comes before the repair. Two healthy servers are better than two and a sick one, so take b out:

```text
web$ sed -i 's/10.0.0.2:8000;/10.0.0.2:8000 down;/' /run/netlab/lb/nginx.conf
$ sudo ./netlab.sh reload balancer
laptop$ curl -s -o /dev/null -w '%{http_code} ' 'http://192.0.2.80:8080/?[1-9]'
200 200 200 200 200 200 200 200 200
```

Nobody sees an error any more, and you have all the time in the world. (`down` is a word of nginx: this member gets nothing. `reload` lets open requests finish.) Now **the cause**, in peace, in the shop's own log:

```text
shop-b$ grep cannot /run/netlab/lb/shop-b/log | tail -n 1
10.0.0.254 - - [24/Dec/2026 13:36:01] cannot sell anything: [Errno 2] No such file or directory: 'prices'
shop-b$ cp /run/netlab/lb/shop-a/prices /run/netlab/lb/shop-b/
web$ curl -s http://10.0.0.2:8000/
shop-b: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
```

**The proof** comes *before* b gets visitors again: you have asked it directly, and it sells tea. Only now put it back:

```text
web$ sed -i 's/ down;/;/' /run/netlab/lb/nginx.conf
$ sudo ./netlab.sh reload balancer
laptop$ curl -s 'http://192.0.2.80:8080/?[1-3]'
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-b: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
```

Remember the order: ask each one directly, take it out, repair it, ask it directly, put it back.

### 502 at once

Somebody has changed the settings. (You: replace the three `:8000;` in `nginx.conf` by `:8001;`, and reload.)

```text
laptop$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://192.0.2.80:8080/
502 after 0.087788 s
web$ tail -n 1 /run/netlab/lb/error.log
13:36:08 [error] connect() failed (111: Connection refused) while connecting to upstream,
    request: "GET / HTTP/1.1", upstream: "http://10.0.0.3:8001/"
```

**Find it.** 502 means: "I have asked, and got nothing usable." And at once means that somebody has *refused*. The log says who was asked: 10.0.0.3, port **8001**. Is anybody there?

```text
shop-a$ ss -ltn
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      5            0.0.0.0:8000      0.0.0.0:*
web$ curl -s http://10.0.0.1:8000/
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
```

The shop is well and listens on port 8000. So the fault is not in the shop. It is in the balancer's idea of where the shop is. **Repair it, prove it:**

```text
web$ sed -i 's/:8001;/:8000;/' /run/netlab/lb/nginx.conf
$ sudo ./netlab.sh reload balancer
laptop$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://192.0.2.80:8080/
200 after 0.111030 s
```

`reload` had not complained, because nothing was wrong with the *spelling* of the settings. A port with nobody behind it is not a spelling mistake.

### One slow question takes everything down

The path `/slow` takes the shops five seconds. The balancer waits only two:

```text
laptop$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://192.0.2.80:8080/slow
504 after 6.095469 s
laptop$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' 'http://192.0.2.80:8080/?[1-3]'
502 after 0.081677 s
502 after 0.034527 s
502 after 0.029803 s
```

The first line is a 504: "I have asked, and the answer took too long." But why after *six* seconds, if it waits for two? And why does the ordinary page fail for *everybody* afterwards, at once, with a 502? All three shops are well!

**Find it** in the log:

```text
web$ tail -n 4 /run/netlab/lb/access.log
203.0.113.2 "GET /slow HTTP/1.1" 504 from 10.0.0.2:8000, 10.0.0.3:8000, 10.0.0.1:8000 after 6.020 s
203.0.113.2 "GET /?1 HTTP/1.1" 502 from shops after 0.000 s
203.0.113.2 "GET /?2 HTTP/1.1" 502 from shops after 0.000 s
203.0.113.2 "GET /?3 HTTP/1.1" 502 from shops after 0.000 s
web$ tail -n 1 /run/netlab/lb/error.log
13:36:17 [error] no live upstreams while connecting to upstream,
    request: "GET /?3 HTTP/1.1", upstream: "http://shops/?3"
web$ grep slow /run/netlab/lb/shop-*/log
/run/netlab/lb/shop-a/log:10.0.0.254 - - [24/Dec/2026 13:36:20] "GET /slow HTTP/1.0" 200 -
/run/netlab/lb/shop-b/log:10.0.0.254 - - [24/Dec/2026 13:36:16] "GET /slow HTTP/1.0" 200 -
/run/netlab/lb/shop-c/log:10.0.0.254 - - [24/Dec/2026 13:36:18] "GET /slow HTTP/1.0" 200 -
```

Read the first line slowly. nginx has asked b, and given up after two seconds. Then c, and given up. Then a. That makes six seconds. And each time it made a note: "this one is not well". Now all three are out. `no live upstreams` means "nobody left whom I could ask", for ten seconds.

The logs of the shops show the other half of the damage. All three have done the full five seconds of work, and nobody was waiting for the answer any more. **A second try has turned one slow question into three.** On a busy day, this is how a site falls that was only a little slow.

**Repair it.** The slow path needs a limit of its own. (Better still is to make it fast, but that takes longer than a minute.) [Too many guests](/networking/machines/too-many-guests/) shows how to set such limits without hitting your good customers.

```text
web$ sed -i 's|location / {|location /slow { proxy_pass http://shops; proxy_read_timeout 10s; }\n    &|' /run/netlab/lb/nginx.conf
web$ grep location /run/netlab/lb/nginx.conf
    location /slow { proxy_pass http://shops; proxy_read_timeout 10s; }
    location / { proxy_pass http://shops; }
$ sudo ./netlab.sh reload balancer
laptop$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' http://192.0.2.80:8080/slow
200 after 5.112770 s
laptop$ curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' 'http://192.0.2.80:8080/?[1-3]'
200 after 0.088915 s
200 after 0.045936 s
200 after 0.041426 s
```

**The proof**: 200 after five seconds, and everybody else has their page at the same time. If you never want a second try after a late answer, there is `proxy_next_upstream error;`. Then only a refused or broken connection leads to one. (This does not save the others. A late answer still earns the note "not well", and after three slow questions all three shops are out again. Against that, only the longer limit helps.)

A request like "send this order" (a POST) is never repeated by nginx once it has been sent, unless you tell it to. Now you see why.

### Asked before anyone falls

HAProxy does not wait for a visitor to fail. It asks. These are its settings:

```text
web$ sed -n '/^frontend/,/shop-c/p' /run/netlab/lb/haproxy.cfg
frontend door
  bind :8070
  default_backend shops

backend shops
  balance roundrobin
  option forwardfor
  option httpchk GET /health
  default-server check inter 2s fall 3 rise 2
  server shop-a 10.0.0.1:8000
  server shop-b 10.0.0.2:8000
  server shop-c 10.0.0.3:8000
```

"Ask each one for `/health`, every 2 seconds. After 3 failures it is out, after 2 successes it is back in." And you can look at what it believes:

```text
web$ curl -s 'http://127.0.0.1:8404/;csv' | grep ^shops | cut -d, -f 2,18,37,38
shop-a,UP,L7OK,200
shop-b,UP,L7OK,200
shop-c,UP,L7OK,200
BACKEND,UP,,
```

(`L7OK` means that the question at [layer 7](/networking/foundations/layers/), so in HTTP, was answered well.)

Now measure the gap. The laptop asks five times per second, 75 times in all. After four seconds, somebody stops shop-b in another terminal:

```text
laptop$ curl -s --rate 5/s -o /dev/null -w '%{http_code}\n' 'http://192.0.2.80:8070/?[1-75]' | sort | uniq -c
     65 200
     10 503
web$ grep 503 /run/netlab/lb/haproxy.log | sed -n '1p;$p'
13:35:50 203.0.113.2:38438 [24/Dec/2026:13:35:50.250] door shops/shop-b 0/0/-1/-1/4 503 217 - - SC-- 1/1/0/0/0 0/0 "GET /?23 HTTP/1.1"
13:35:55 203.0.113.2:46642 [24/Dec/2026:13:35:55.681] door shops/shop-b 0/0/-1/-1/2 503 217 - - SC-- 1/1/0/0/0 0/0 "GET /?50 HTTP/1.1"
web$ grep DOWN /run/netlab/lb/haproxy.log | tail -n 1
13:35:55 Server shops/shop-b is DOWN, reason: Layer4 connection problem, info: "Connection refused",
    check duration: 2ms.
```

Ten visitors have seen a 503, every third one, for almost six seconds. Then the third check failed, b was *DOWN*, and nobody has seen an error since. (For a refused connection, HAProxy says 503 and nginx says 502. The number depends on the program, so always look for its log. `SC` in the middle of the line means that the *s*erver refused the *c*onnection.)

**Close the gap** with a second try on another server. The part of `haproxy.cfg` that holds for everything has a line `retries 0`: if a connection fails, give up at once. `retries 1` allows a second try, and `option redispatch` lets it go to *another* server:

```text
web$ sed -i 's/retries 0/retries 1\n  option redispatch/' /run/netlab/lb/haproxy.cfg
$ sudo ./netlab.sh reload haproxy
laptop$ curl -s --rate 5/s -o /dev/null -w '%{http_code}\n' 'http://192.0.2.80:8070/?[1-75]' | sort | uniq -c
     75 200
```

The same crash, and 75 of 75 pages. HAProxy's `retries` are only for connections that failed, so nothing is ever done twice.

### Green, and still broken

Once more, shop-b loses its prices (`sudo rm /run/netlab/lb/shop-b/prices`):

```text
laptop$ curl -s -o /dev/null -w '%{http_code} ' 'http://192.0.2.80:8070/?[1-9]'
200 200 500 200 200 500 200 200 500
web$ curl -s 'http://127.0.0.1:8404/;csv' | grep ^shops | cut -d, -f 2,18,37,38
shop-a,UP,L7OK,200
shop-b,UP,L7OK,200
shop-c,UP,L7OK,200
BACKEND,UP,,
web$ curl -s http://10.0.0.2:8000/health
shop-b: alive. You are 10.0.0.254, X-Forwarded-For: None
```

Every third visitor sees an error, and the table is green. **Find it** in the last answer: `/health` says "alive", and that is true. The program is alive. It just cannot sell anything. The check asks a question that is too easy.

**Repair the check**: let it ask for what a visitor wants.

```text
web$ sed -i 's|GET /health|GET /|' /run/netlab/lb/haproxy.cfg
$ sudo ./netlab.sh reload haproxy
web$ curl -s 'http://127.0.0.1:8404/;csv' | grep ^shops | cut -d, -f 2,18,37,38
shop-a,UP,L7OK,200
shop-b,DOWN,L7STS,500
shop-c,UP,L7OK,200
BACKEND,UP,,
laptop$ curl -s -o /dev/null -w '%{http_code} ' 'http://192.0.2.80:8070/?[1-9]'
200 200 200 200 200 200 200 200 200
```

`L7STS,500` means "it answered, but with the wrong number". b is out, and no visitor is affected. Now repair b as before. You do not have to put it back this time. HAProxy does it, after two good answers:

```text
shop-b$ cp /run/netlab/lb/shop-a/prices /run/netlab/lb/shop-b/
web$ grep ' is ' /run/netlab/lb/haproxy.log | tail -n 1
13:36:55 Server shops/shop-b is UP, reason: Layer7 check passed,
    code: 200, check duration: 16ms.
```

There is a limit to this. If the check also asked the database, all three would fail together. Ask for as much as *this one server* is responsible for, and for no more.

### Update a server without anyone noticing

shop-b needs a new version of its program. If you just stop it, those who are waiting for an answer from it get none. So let it **drain** first. Three visitors ask the slow question, and at this moment you say to HAProxy:

```text
laptop$ for i in 1 2 3; do curl -s http://192.0.2.80:8070/slow & done > /tmp/slow
web$ echo "set server shops/shop-b state drain" | nc -NU /run/netlab/lb/haproxy.sock
web$ curl -s 'http://127.0.0.1:8404/;csv' | grep ^shops | cut -d, -f 2,5,18
shop-a,1,UP
shop-b,1,DRAIN
shop-c,1,UP
BACKEND,3,UP
laptop$ curl -s 'http://192.0.2.80:8070/?[1-4]'
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
```

The number in the middle is the open requests. b still has one, and works on it. All new visitors go to a and c. A few seconds later:

```text
web$ curl -s 'http://127.0.0.1:8404/;csv' | grep shop-b | cut -d, -f 2,5,18
shop-b,0,DRAIN
laptop$ cat /tmp/slow
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-b: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
$ sudo ./netlab.sh restart shop-b
web$ echo "set server shops/shop-b state ready" | nc -NU /run/netlab/lb/haproxy.sock
laptop$ curl -s 'http://192.0.2.80:8070/?[1-3]'
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
shop-b: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 203.0.113.2
```

Zero open requests, and b's visitor has their answer. Only *now* b is restarted. Do this with one server after the other, and you can update a whole site in the middle of the day.

### The name that is asked for only once

So far, the settings contain addresses. Often there is a name instead: `proxy_pass http://app:8000`. That sounds safer, because after an update the program may have a new address, and the name goes with it. It is safer. But there is a trap in it, and it closes exactly on the evening of the update.

Give the tea shop a name with a short memory of five seconds, and let a second, very small nginx use it. Save this on your computer as `/tmp/tea.conf`. (The lab's machines share its folders.)

```text
pid /tmp/tea.pid;
error_log /tmp/tea.log;
events { }
http {
  access_log off;
  server {
    listen 8090;
    proxy_connect_timeout 2s;
    location / { proxy_pass http://tea.harbor.example:8000; }
  }
}
```

```text
dns$ sed -i 's/^web     IN A .*/&\ntea     5 IN A 10.0.0.1/; s/2026120101/2026120102/' /run/netlab/named/harbor.zone
$ sudo ./netlab.sh reload named
web$ nginx -c /tmp/tea.conf
laptop$ curl -s http://192.0.2.80:8090/
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
```

Now the update. The shop moves to another machine, the name follows, and the old machine is switched off:

```text
dns$ sed -i 's/^tea .*/tea     5 IN A 10.0.0.2/; s/2026120102/2026120103/' /run/netlab/named/harbor.zone
$ sudo ./netlab.sh reload named
$ sudo ./netlab.sh stop shop-a
```

Wait ten seconds, so that nobody can blame DNS.

```text
laptop$ curl -s -o /dev/null -w '%{http_code}\n' http://192.0.2.80:8090/
502
web$ dig +short tea.harbor.example
10.0.0.2
web$ curl -s http://tea.harbor.example:8000/
shop-b: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
```

A strange picture. DNS is right. On the *same machine*, `curl` with the *same name* gets its page. And nginx says 502. **Find it:** ask nginx itself where it goes.

```text
web$ tail -n 1 /tmp/tea.log
21:07:39 [error] connect() failed (111: Connection refused) while connecting to upstream,
    request: "GET / HTTP/1.1", upstream: "http://10.0.0.1:8000/"
```

(Shortened, as above.) It goes to the *old* address. nginx looks up the name **once, when it reads its settings**, and never again. The five seconds do not interest it. **Repair it** by letting it read them again, and **prove it.** (nginx answers with `signal process started`. That is no error.)

```text
web$ nginx -c /tmp/tea.conf -s reload
laptop$ curl -s http://192.0.2.80:8090/
shop-b: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
```

**So that it does not come back,** there are two ways. The simple one: every update ends with a reload of the proxy. Write it into the script that does the update, not into a wiki. The other one makes nginx ask again and again. It needs two things, the address of a name server and a variable, because a name in a variable can only be looked up when a question arrives. (Since version 1.27.3, of November 2024, nginx has a third way, made for this: an `upstream` group with a `zone`, and in it `server tea.harbor.example:8000 resolve;`. It needs the `resolver` too. `nginx -v` tells you what you have.) Here is the one that works everywhere:

```text
web$ sed -i 's|location / .*|resolver 192.0.2.53 valid=5s;\n    set $tea tea.harbor.example;\n    location / { proxy_pass http://$tea:8000; }|' /tmp/tea.conf
web$ sed -n '/listen/,/location/p' /tmp/tea.conf
    listen 8090;
    proxy_connect_timeout 2s;
    resolver 192.0.2.53 valid=5s;
    set $tea tea.harbor.example;
    location / { proxy_pass http://$tea:8000; }
web$ nginx -c /tmp/tea.conf -s reload
dns$ sed -i 's/^tea .*/tea     5 IN A 10.0.0.3/; s/2026120103/2026120104/' /run/netlab/named/harbor.zone
$ sudo ./netlab.sh reload named
```

Ten seconds later, and without another reload:

```text
laptop$ curl -s http://192.0.2.80:8090/
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
```

(With Docker, the name server is `127.0.0.11`.) nginx is not alone in this. Many programs that run for months ask for a name at the start and keep the answer, databases' clients too. **The sign is always the same: `dig` and `curl` on that machine are right, and only the one long-running program goes to the old address.** Clean up with `nginx -c /tmp/tea.conf -s stop` on web and `sudo ./netlab.sh start shop-a`.

### Who is really asking?

```text
laptop$ curl -s -H 'X-Forwarded-For: 192.168.99.99' http://192.0.2.80:8080/
shop-b: tea 3.00. You are 10.0.0.254, X-Forwarded-For: 192.168.99.99, 203.0.113.2
```

The laptop has sent the header itself, with an address it made up. The balancer has *added* what it knows behind it. If your program takes the first address in this list, anyone can pretend to be anyone. **Count from the right**: the last one was written by your own balancer. If you have two balancers in a row, the last two were.

You rarely have to write that yourself. Most servers can do it, but you have to switch it on and tell them *which* sender they may believe. Give shop-a a small nginx of its own on port 8001, which says who it thinks is visiting. Paste this into a shell on shop-a:

```bash
cat > /tmp/a.conf <<'END'
pid /tmp/a.pid;
error_log /tmp/a.err;
events {}
http {
  access_log /tmp/a.log;
  server {
    listen 8001;
    default_type text/plain;
    return 200 "You are $remote_addr\n";
  }
}
END
nginx -c /tmp/a.conf
```

Then let the balancer send everything there, and keep a copy of its old settings:

```text
web$ cp /run/netlab/lb/nginx.conf /tmp/before
web$ sed -i 's/10.0.0.1:8000/10.0.0.1:8001/; /10.0.0.[23]:8000/d' /run/netlab/lb/nginx.conf
$ sudo ./netlab.sh reload balancer
laptop$ curl -s http://192.0.2.80:8080/
You are 10.0.0.254
shop-a$ cat /tmp/a.log
10.0.0.254 - - [24/Dec/2026:19:06:03 +0000] "GET / HTTP/1.0" 200 19 "-" "curl/8.5.0"
```

This is the fault as you meet it at work: a new balancer, and from that day on the log of every server says that all visitors are one and the same. A limit of "ten attempts per address" now counts all of them together. Two lines repair it:

```text
shop-a$ sed -i 's/listen 8001;/&\n    set_real_ip_from 10.0.0.254;\n    real_ip_header X-Forwarded-For;/' /tmp/a.conf
shop-a$ sed -n '/server/,/^  }/p' /tmp/a.conf
  server {
    listen 8001;
    set_real_ip_from 10.0.0.254;
    real_ip_header X-Forwarded-For;
    default_type text/plain;
    return 200 "You are $remote_addr\n";
  }
shop-a$ nginx -s reload -c /tmp/a.conf
```

Aloud: "If the connection comes from 10.0.0.254, my balancer, then take the visitor's address from the header `X-Forwarded-For`, and take the last one in it." Now prove three things: the real visitor is known, a made-up address does not help, and whoever goes past the balancer is not believed.

```text
laptop$ curl -s http://192.0.2.80:8080/
You are 203.0.113.2
laptop$ curl -s -H 'X-Forwarded-For: 192.168.99.99' http://192.0.2.80:8080/
You are 203.0.113.2
shop-b$ curl -s -H 'X-Forwarded-For: 192.168.99.99' http://10.0.0.1:8001/
You are 10.0.0.2
```

The third test is the reason for `set_real_ip_from`. shop-b is not the balancer, so what it writes into the header counts for nothing. If somebody writes `set_real_ip_from 0.0.0.0/0` there, "believe everybody", then shop-b can choose its own address, and so can everybody else who gets past the balancer. And with `real_ip_recursive on`, which often stands beside it, every visitor can.

Other programs have the same two settings under other names, *which header* and *whom to trust*: `RemoteIPHeader` and `RemoteIPTrustedProxy` in Apache, `trust proxy` in Express. Look for "trusted proxies" in the manual of yours.

Put the balancer back before you go on:

```text
web$ cp /tmp/before /run/netlab/lb/nginx.conf
$ sudo ./netlab.sh reload balancer
shop-a$ kill $(cat /tmp/a.pid)
```

### The same at layer 4

For this, no program is needed. Three lines of nftables on web are enough, on port 8081:

```text
web$ nft add table ip lb
web$ nft 'add chain ip lb pre { type nat hook prerouting priority dstnat; }'
web$ nft 'add rule ip lb pre tcp dport 8081 dnat to numgen inc mod 3 map { 0 : 10.0.0.1, 1 : 10.0.0.2, 2 : 10.0.0.3 } : 8000'
```

The last line, aloud: "What comes for port 8081 gets a new destination. Count the connections (`numgen inc`), and take the remainder when divided by three (`mod 3`). For 0 it is 10.0.0.1, for 1 it is 10.0.0.2, for 2 it is 10.0.0.3. And the port is always 8000."

```text
laptop$ curl -sS -m 2 http://192.0.2.80:8081/
curl: (28) Connection timed out after 2002 milliseconds
web$ sysctl -w net.ipv4.ip_forward=1
net.ipv4.ip_forward = 1
laptop$ for i in 1 2 3; do curl -s http://192.0.2.80:8081/; done
shop-c: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
shop-a: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
shop-b: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
```

At first there was silence, because web did not pass on any packets. No computer does, until `ip_forward` is switched on. You know this from [routing](/networking/ip/routing/). (nginx had no need of it. It makes connections of its own.) And now the shops see the visitor's real address, 203.0.113.2, and no header, because nobody has read the request. The notes of the kernel show who was given to whom:

```text
web$ conntrack -L -p tcp --dport 8081
tcp 6 119 TIME_WAIT src=203.0.113.2 dst=192.0.2.80 sport=52014 dport=8081
    src=10.0.0.2 dst=203.0.113.2 sport=8000 dport=52014 [ASSURED] mark=0 use=1
tcp 6 119 TIME_WAIT src=203.0.113.2 dst=192.0.2.80 sport=52010 dport=8081
    src=10.0.0.1 dst=203.0.113.2 sport=8000 dport=52010 [ASSURED] mark=0 use=1
```

The first half is what the visitor sent, and the second half is who really answered.

### The way back: find it, repair it, prove it

shop-b has got a new network card, and somebody has forgotten a line. (`sudo ./netlab.sh run shop-b ip route del default`)

```text
laptop$ for i in 1 2 3 4 5 6; do curl -sS -m 2 http://192.0.2.80:8081/; done
shop-c: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
shop-a: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
curl: (28) Connection timed out after 2002 milliseconds
shop-c: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
shop-a: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
curl: (28) Connection timed out after 2002 milliseconds
web$ for i in 1 2 3; do curl -sS -m 2 http://10.0.0.$i:8000/; done
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
shop-b: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
```

Every third one is silent. So you do what you have learned, and ask each shop directly from web. All three are well! No health check from web would notice anything either. **Find it** where the packets arrive, on shop-b, while the laptop asks again:

```text
shop-b$ tcpdump -t -n -i eth0 port 8000 and not host 10.0.0.254
IP 203.0.113.2.56746 > 10.0.0.2.8000: Flags [S] ... length 0
IP 203.0.113.2.56746 > 10.0.0.2.8000: Flags [S] ... length 0
shop-b$ ip route
10.0.0.0/24 dev eth0 proto kernel scope link src 10.0.0.2
shop-b$ ip route get 203.0.113.2
RTNETLINK answers: Network is unreachable
```

The question arrives, twice, and no answer leaves. Look at the sender: 203.0.113.2, the real visitor. This is the difference to layer 7. There, all questions came from 10.0.0.254, a neighbour. Here the shop has to answer somebody far away, and it knows no way out of its own network. **Repair it, prove it:**

```text
shop-b$ ip route add default via 10.0.0.254
laptop$ for i in 1 2 3; do curl -sS -m 2 http://192.0.2.80:8081/; done
shop-c: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
shop-a: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
shop-b: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
```

The way must lead through *web*, and not just anywhere. If the answer took another road, it would come to the visitor from 10.0.0.2, a stranger, and would be thrown away. If you cannot change the shops' routes, let web put its own address on the questions as well. This is the repair that you will meet most often. Here it is, with shop-b's default route missing again:

```text
web$ nft 'add chain ip lb post { type nat hook postrouting priority srcnat; }'
web$ nft 'add rule ip lb post ip daddr 10.0.0.0/24 tcp dport 8000 masquerade'
laptop$ for i in 1 2 3; do curl -sS -m 2 http://192.0.2.80:8081/; done
shop-a: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
shop-b: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
shop-c: tea 3.00. You are 10.0.0.254, X-Forwarded-For: None
```

All three answer, because web is their neighbour. And you see the price: the shops no longer know who is asking. (Take it away again with `nft delete chain ip lb post`, and give shop-b its route.)

### And nobody checks

```text
$ sudo ./netlab.sh stop shop-b
laptop$ for i in 1 2 3 4 5 6; do curl -sS -m 2 http://192.0.2.80:8081/; done
shop-c: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
shop-a: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
curl: (7) Failed to connect to 192.0.2.80 port 8081 after 41 ms: Couldn't connect to server
shop-c: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
shop-a: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
curl: (7) Failed to connect to 192.0.2.80 port 8081 after 35 ms: Couldn't connect to server
```

Every third one is refused, now and tomorrow. This rule cannot ask how anyone is, and cannot try twice. It only counts to three. You have to take the dead one out by hand. `nft -a` shows the number (*handle*) of the rule:

```text
web$ nft -a list chain ip lb pre
table ip lb {
	chain pre { # handle 1
		type nat hook prerouting priority dstnat; policy accept;
		tcp dport 8081 dnat to numgen inc mod 3 map { 0 : 10.0.0.1, 1 : 10.0.0.2, 2 : 10.0.0.3 }:8000 # handle 3
	}
}
web$ nft 'replace rule ip lb pre handle 3 tcp dport 8081 dnat to numgen inc mod 2 map { 0 : 10.0.0.1, 1 : 10.0.0.3 } : 8000'
laptop$ for i in 1 2 3 4; do curl -sS -m 2 http://192.0.2.80:8081/; done
shop-a: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
shop-c: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
shop-a: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
shop-c: tea 3.00. You are 203.0.113.2, X-Forwarded-For: None
```

Real layer 4 balancers (IPVS, Katran, the "network load balancers" of the clouds) come with a second program that does the asking and changes the map.

Tidy up with `sudo ./netlab.sh fix`.

## Practise: whose fault is it?

Seven lines from the logs of different balancers. (The ones of lines 1 to 3 never ask a second server.) Say for each one who is to blame, and what you would do next. Then open the answers.

```text
1  "GET / HTTP/1.1" 502 from 10.0.0.2:8000 after 0.001 s
2  "GET / HTTP/1.1" 504 from 10.0.0.2:8000 after 2.002 s
3  "GET / HTTP/1.1" 500 from 10.0.0.2:8000 after 0.014 s
4  "GET / HTTP/1.1" 502 from shops after 0.000 s
5  "GET / HTTP/1.1" 200 from 10.0.0.2:8000, 10.0.0.3:8000 after 2.013 s
6  "GET / HTTP/1.1" 200 from 10.0.0.2:8000 after 1.870 s
7  (A user complains, and there is no line at all.)
```

<details class="solution" markdown="1">
<summary>The answers</summary>

1. b refused, or hung up at once. Is its program running, and on the right port? `ss -ltn` on b.
2. b took the connection or was silent, and no answer came for two seconds. Ask b directly, with `curl -w '%{time_total}'`. If it is slow there too, look into the program. If it is silent, look at firewalls in between.
3. b is there and answers, and its *program* has a problem. Read b's own log. The network and the balancer have nothing to do with it.
4. Nobody was asked at all. The balancer believes that all of them are down. Look at the lines *before* this one: what made it think so?
5. The visitor has a page, but had to wait for two seconds. b is *silent* (a refusal would take no time). Something throws b's packets away, or the machine is off, or its program hangs. Try `nc -zv` to its port: if that succeeds, it is the program. Nobody will complain loudly about this one, so you have to look for it.
6. Everybody is well, but b is almost too slow. At 2.0 seconds, this becomes a 504. Compare it with the times of a and c.
7. The request never reached the balancer. So look in front of it: name, address, route, firewall. Start on the user's machine.

</details>

Now live. Build the lab again (`fix`, then `extra balancer`), and save this as `hide-balancer.sh`, next to `netlab.sh`. It hides one of four faults, and does not tell you which. Run it with `bash hide-balancer.sh`.

```bash
case $((RANDOM % 4)) in
  0) sudo ./netlab.sh stop shop-c ;;
  1) sudo rm /run/netlab/lb/shop-a/prices ;;
  2) sudo sed -i 's/10.0.0.3:8000/10.0.0.3:8080/' /run/netlab/lb/nginx.conf
     sudo ./netlab.sh reload balancer ;;
  3) sudo ./netlab.sh run shop-a nft 'add table ip x; add chain ip x in { type filter hook input priority filter; }; add rule ip x in tcp dport 8000 drop' ;;
esac > /dev/null
```

Start with `curl -s -o /dev/null -w '%{http_code} after %{time_total} s\n' 'http://192.0.2.80:8080/?[1-6]'` on the laptop, and go on until you can say: who, why, repaired, and proved.

<details class="solution" markdown="1">
<summary>How to tell the four apart</summary>

First, the laptop only sees *whether* there is a fault. In two of the four cases, it sees nothing at all. The log of the balancer (`sudo ./netlab.sh run web tail -n 6 /run/netlab/lb/access.log`) and one question to each shop tell them apart:

| The laptop sees | The log says | Asked directly | So |
| --- | --- | --- | --- |
| Six times 200, quickly | `10.0.0.3:8000, 10.0.0.1:8000`: a second try | c refuses on port 8000 | c's program is not running. `sudo ./netlab.sh start shop-c` |
| Every third time 500 | `500 from 10.0.0.1:8000` | a says "sorry" | a's log names the missing file. Copy `prices` from another shop |
| Six times 200, quickly | `10.0.0.3:8080, 10.0.0.1:8000` | c is well, on port **8000** | The balancer asks the wrong port. Correct `nginx.conf`, then `reload balancer` |
| 200, but one takes 2.1 seconds | `10.0.0.1:8000, 10.0.0.2:8000 after 2.023 s` | a is silent | `nft list ruleset` on a shows the rule. `nft delete table ip x` |

**Proof** in all four cases: ask each of the three directly, and then look into the log for lines `from` all three, one address per line.

The first and the third are twins. The visitors see the same, and the log differs in one number. If you had restarted shop-c in the third case, nothing would have changed.

</details>

## Build it by hand

You will build a balancer with two ways to choose, health checks, a second try and a gentle way to take a server out. Then you will compare two ways of assigning users. It is about 80 lines. Put the five pieces into one file in this order, and it runs. (The two functions of Build 3 belong to the class `Balancer`, so they are indented.) The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Build 1: A server, and what is believed about it

```python
import hashlib
from collections import Counter
from dataclasses import dataclass


@dataclass
class Server:
    name: str
    works: bool = True
    open: int = 0                                    # requests being worked on
    failed: int = 0                                  # health checks in a row
    healthy: bool = True                             # what the balancer believes
    draining: bool = False                           # finish what you have, and get nothing new
```

`works` is the truth, and `healthy` is the balancer's belief. The whole difficulty lies in the time between them.

### Build 2: Who is next?

```python
@dataclass
class Balancer:
    servers: list[Server]
    turn: int = 0

    def usable(self) -> list[Server]:
        return [s for s in self.servers if s.healthy and not s.draining]

    def in_turn(self) -> Server | None:
        up = self.usable()
        self.turn += 1
        return up[self.turn % len(up)] if up else None

    def least_open(self) -> Server | None:
        return min(self.usable(), key=lambda s: s.open, default=None)
```

### Build 3: A request and a check

```python
    def request(self, choose, retry: bool = False) -> int:
        """Returns what the user sees."""
        s = choose()
        if s is None:
            return 503                               # nobody left to ask
        if s.works:
            return 200
        if retry:                                    # only for requests that may be repeated!
            other = next((o for o in self.usable() if o is not s), None)
            return 200 if other and other.works else 502
        return 502

    def check(self, falls: int = 3) -> list[str]:
        """The health check. One failure is an accident, three are a fact."""
        news = []
        for s in self.servers:
            s.failed = 0 if s.works else s.failed + 1
            now = s.failed < falls
            if now != s.healthy:
                s.healthy = now
                news.append(f"{s.name} {'is back' if now else 'taken out'}")
        return news
```

### Build 4: Always the same server

```python
def by_remainder(user: str, servers: list[str]) -> str:
    return servers[number(user) % len(servers)]


def by_score(user: str, servers: list[str]) -> str:
    """Rendezvous hashing: each server gets a score for this user. The best one wins."""
    return max(servers, key=lambda s: number(user + s))


def number(text: str) -> int:
    return int(hashlib.sha256(text.encode()).hexdigest()[:12], 16)


def moved(choose, before: list[str], after: list[str], users: int = 10_000) -> float:
    return sum(choose(f"user{u}", before) != choose(f"user{u}", after) for u in range(users)) / users
```

### Build 5: Use it

```python
for retry in (False, True):
    lb = Balancer([Server("a"), Server("b"), Server("c")])
    print(f"b dies at second 7. A check every 5 s, {'with' if retry else 'without'} a second try")
    seen: Counter = Counter()
    for second in range(30):
        if second == 7:
            lb.servers[1].works = False
        if second % 5 == 0 and (news := lb.check()):
            print(f"  second {second}: {', '.join(news)}")
        for _ in range(10):
            seen[lb.request(lb.in_turn, retry)] += 1
    print("  what users saw:", dict(seen))

lb = Balancer([Server("a"), Server("b")])
lb.servers[0].draining = True
print("\na is to be updated:", Counter(lb.in_turn().name for _ in range(6)), "new requests")
for s in lb.servers:
    s.healthy = False
print("all are down:", lb.request(lb.in_turn))

four, three = ["a", "b", "c", "d"], ["a", "b", "c"]
print("\nd is taken out. Users who suddenly have a different server:")
print(f"  by remainder {moved(by_remainder, four, three):.0%}, by score {moved(by_score, four, three):.0%}")
```

### Check it

```text
b dies at second 7. A check every 5 s, without a second try
  second 20: b taken out
  what users saw: {200: 257, 502: 43}
b dies at second 7. A check every 5 s, with a second try
  second 20: b taken out
  what users saw: {200: 300}

a is to be updated: Counter({'b': 6}) new requests
all are down: 503

d is taken out. Users who suddenly have a different server:
  by remainder 74%, by score 25%
```

- b dies at second 7 and is taken out at second 20. In between are 13 seconds, with a third of the requests lost: 43 errors.
- With a second try, users notice nothing.
- `draining` is how you update a server without anyone noticing: no new requests, wait until the old ones are finished, then restart.
- When one of four goes, "by remainder" moves three quarters of the users, and "by score" only the quarter that has to move.
- **Break it on purpose:** in the main part, call `lb.check(falls=1)`. b is out after 3 seconds instead of 13. That looks better. Now let every server fail for a single second now and then. The balancer throws out healthy servers all the time.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Let the servers have a limit of 40 requests per second each, and send 100. What happens when b dies? (With three servers, all 100 are answered. With two, 80 are, and 20 are too much. And no health check has done anything wrong.)
2. A server that has just been restarted has empty caches and is slow. Give it only a little work at first (**slow start**). One way: a server that has been up for t seconds has the share t/10, and at most 1. The next request goes to the server with the smallest (open requests + 1) / share. (With a share that grows over ten seconds, b gets 4 of 90 requests in the first second, 18 in the fifth, and 30 in the tenth.)
3. If more than half of all servers seem to be ill, it is probably the check that is ill. Some balancers then ignore it and use all of them. Build this rule. (One of three ill: the other two are used. Two or three ill: all three are used.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
# 1: every server manages 40 requests per second, and 100 arrive
def busy_second(names: list[str], limit=40, arriving=100) -> Counter:
    """One second: who gets how much, and what is too much for them?"""
    lb = Balancer([Server(name) for name in names])
    seen: Counter = Counter()
    for _ in range(arriving):
        s = lb.least_open()
        if s.open < limit:
            s.open += 1
            seen["answered"] += 1
        else:
            seen["too much"] += 1
    return seen


print("\nthree servers:", dict(busy_second(["a", "b", "c"])))
print("b is dead:    ", dict(busy_second(["a", "c"])))


# 2: slow start. A new server gets a growing share of the work.
@dataclass
class Fresh(Server):
    age: int = 60                                    # seconds since its start

    def share(self) -> float:
        return min(1.0, max(self.age, 1) / 10)    # all of it after 10 seconds


def by_share(servers: list[Fresh]) -> Fresh:
    return min(servers, key=lambda s: (s.open + 1) / s.share())


servers = [Fresh("a"), Fresh("b", age=0), Fresh("c")]
print()
for second in (1, 5, 10):
    servers[1].age = second
    for s in servers:
        s.open = 0
    for _ in range(90):
        by_share(servers).open += 1
    print("second", second, {s.name: s.open for s in servers})


# 3: if more than half seem to be ill, do not believe the check
class Careful(Balancer):
    def usable(self) -> list[Server]:
        rest = [s for s in self.servers if not s.draining]
        well = [s for s in rest if s.healthy]
        return well if len(well) * 2 >= len(rest) else rest


print()
for ill in ("a", "ab", "abc"):
    lb = Careful([Server(name, healthy=name not in ill) for name in "abc"])
    used = [s.name for s in lb.usable()]
    print("ill, says the check:", ill.ljust(3), " used:", used)
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each connection (layer 4) or request (layer 7):
  pool = servers that are healthy and not being emptied
  empty?             503
  pick:  in turn, or fewest open, or by user
  refused / broken?  if it may be repeated: once more with another one; else 502
  no answer in time? 504

every 5 seconds, for each server:
  well?  failures = 0        ill?  failures + 1
  3 in a row: take it out.   Well again: let it back in (real ones want a few good checks first)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
from collections import Counter
from dataclasses import dataclass


@dataclass
class Server:
    name: str
    works: bool = True
    open: int = 0                                    # requests being worked on
    failed: int = 0                                  # health checks in a row
    healthy: bool = True                             # what the balancer believes
    draining: bool = False                           # finish what you have, and get nothing new


@dataclass
class Balancer:
    servers: list[Server]
    turn: int = 0

    def usable(self) -> list[Server]:
        return [s for s in self.servers if s.healthy and not s.draining]

    def in_turn(self) -> Server | None:
        up = self.usable()
        self.turn += 1
        return up[self.turn % len(up)] if up else None

    def least_open(self) -> Server | None:
        return min(self.usable(), key=lambda s: s.open, default=None)

    def request(self, choose, retry: bool = False) -> int:
        """Returns what the user sees."""
        s = choose()
        if s is None:
            return 503                               # nobody left to ask
        if s.works:
            return 200
        if retry:                                    # only for requests that may be repeated!
            other = next((o for o in self.usable() if o is not s), None)
            return 200 if other and other.works else 502
        return 502

    def check(self, falls: int = 3) -> list[str]:
        """The health check. One failure is an accident, three are a fact."""
        news = []
        for s in self.servers:
            s.failed = 0 if s.works else s.failed + 1
            now = s.failed < falls
            if now != s.healthy:
                s.healthy = now
                news.append(f"{s.name} {'is back' if now else 'taken out'}")
        return news


def by_remainder(user: str, servers: list[str]) -> str:
    return servers[number(user) % len(servers)]


def by_score(user: str, servers: list[str]) -> str:
    """Rendezvous hashing: each server gets a score for this user. The best one wins."""
    return max(servers, key=lambda s: number(user + s))


def number(text: str) -> int:
    return int(hashlib.sha256(text.encode()).hexdigest()[:12], 16)


def moved(choose, before: list[str], after: list[str], users: int = 10_000) -> float:
    return sum(choose(f"user{u}", before) != choose(f"user{u}", after) for u in range(users)) / users


if __name__ == "__main__":
    for retry in (False, True):
        lb = Balancer([Server("a"), Server("b"), Server("c")])
        print(f"b dies at second 7. A check every 5 s, {'with' if retry else 'without'} a second try")
        seen: Counter = Counter()
        for second in range(30):
            if second == 7:
                lb.servers[1].works = False
            if second % 5 == 0 and (news := lb.check()):
                print(f"  second {second}: {', '.join(news)}")
            for _ in range(10):
                seen[lb.request(lb.in_turn, retry)] += 1
        print("  what users saw:", dict(seen))

    lb = Balancer([Server("a"), Server("b")])
    lb.servers[0].draining = True
    print("\na is to be updated:", Counter(lb.in_turn().name for _ in range(6)), "new requests")
    for s in lb.servers:
        s.healthy = False
    print("all are down:", lb.request(lb.in_turn))

    four, three = ["a", "b", "c", "d"], ["a", "b", "c"]
    print("\nd is taken out. Users who suddenly have a different server:")
    print(f"  by remainder {moved(by_remainder, four, three):.0%}, by score {moved(by_score, four, three):.0%}")
```

</div>
</div>

## When it breaks

| What you see | What it means | How to check, and the repair |
| --- | --- | --- |
| 502 at once | The server refuses, or hangs up in the middle. (HAProxy says 503 if it refuses, and 502 if it hangs up) | The balancer's error log names the address and port. `ss -ltn` on that server: start the program, or correct the port in the balancer's settings |
| 502 or 503, and nobody was asked | The balancer believes that all of them are down | Look at what happened just before. One slow path can do it (see above): give it a limit of its own. Or the health check asks too much |
| 504 after exactly 30 or 60 s | The server has not answered in time | `curl` the server directly, with the time. Slow there too: the program. Fast: a firewall or a route in between |
| Every third request fails | One of three is broken, and the check does not notice | Ask each server directly. Take the sick one out (`down`, `drain`) *before* you repair it. Then let the check ask for more |
| Every third is silent, but each server answers the balancer | Layer 4: a server's way back does not lead through the balancer | `ip route get USER` on the server. Set the default route to the balancer, or let the balancer masquerade |
| Now and then a 502, under load | The server closes an idle connection just as the balancer uses it | The server's keepalive time must be *longer* than the balancer's |
| All requests go to one server | Sticky, or one large long-lived connection | `awk '{print $(NF-3)}' /run/netlab/lb/access.log`, then `sort` and `uniq -c`, show the shares. (`NF-3` is the fourth field from the end. In your log it may be another one.) Layer 7, or shorter connections |
| Users are logged out all the time | Their session lies on another server | Keep sessions in a shared place. Until then: sticky (`ip_hash` in nginx, `balance source` in HAProxy) |
| All visitors have the same address | The program looks at the connection, and not at the header | Read `X-Forwarded-For`, counted from the right, and only from your own balancer. In nginx on the servers: `set_real_ip_from` and `real_ip_header` |

"Every third" is a wonderful clue. If something fails in a steady pattern, count the machines behind the address.

## The paper behind this

{% include paper.html id="eisenbud-2016" %}

## Check yourself

<details class="check">
<summary>The site is slow for some users. You run <code>curl</code> ten times: 0.05 s, 0.05, 3.1, 0.05, 0.05, 3.1, ... What do you suspect?</summary>
<p>Three servers in turn, one of which is ill. Ask them one by one, directly by address. The health check only wants a 200, and not a fast one.</p>
</details>

<details class="check">
<summary>Two servers at 60 % load each. Is this site safe against the failure of one?</summary>
<p>No. The remaining one would have to do 120 %. You need a third: then each has 40 %, and 60 % if one fails.</p>
</details>

<details class="check">
<summary>After switching to a layer 7 balancer, the login page blocks everyone after five wrong passwords by a single person. Why?</summary>
<p>The page counts wrong attempts per address, and now all of them come from the balancer's address. It has to read <code>X-Forwarded-For</code>, and only if the request really came through the balancer.</p>
</details>

<details class="check">
<summary>The database has a hiccup of 15 seconds. Your site answers 503 for 25 seconds. Why so long?</summary>
<p>The health check asked the database too, and failed on all servers. After the third failure, the balancer took out everyone at once, and let them back in only after several good checks: five of them, one every five seconds. The check should test only the server itself.</p>
</details>
