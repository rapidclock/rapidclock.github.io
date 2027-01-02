---
title: "What the error message really says"
kind: playbook
description: "Refused, timed out, unreachable, reset, 502: each of these words tells you who has spoken and how far your packet got. Read them exactly, and half of the search is done."
level: Beginner
time: 50 min
prereqs:
  - /networking/transport/tcp-connections/
  - /networking/ip/icmp/
  - /networking/diagnosis/the-method/
next:
  - /networking/diagnosis/cannot-connect/
  - /networking/diagnosis/slow/
---

## The situation

"There is an error message." What does it say? "Something with connection." What exactly? "I clicked it away."

It is a pity, because it was nearly the answer. An error message on the network is not a complaint. It is a **report**, and it says how far your packet has come. "Refused" and "timed out" sound alike, and they send you to opposite ends of the building.

## The way through

### Ask of each message: who has said this?

There are only four who can speak:

1. **Your own machine, without having sent anything.** It has looked at its own tables and given up. Comes at once. (If it wants a neighbour on your own cable, it calls for it first. This takes three seconds.)
2. **A router on the way.** It has thrown your packet away, and politely written back to say why.
3. **The other machine.** It is there and says no. Comes after exactly one round trip.
4. **Nobody.** Your machine has waited, and at some point it lost patience. Comes after seconds, and always after the same number of seconds.

**So look at the clock.** The time until the message says as much as its words. Here are all four from the lab, with the time that curl reports. For the first one, take the laptop's default route away: `sudo ./netlab.sh run laptop ip route del default`.

```text
laptop$ python3 -c 'import socket; socket.create_connection(("192.0.2.80", 80), 3)'
OSError: [Errno 101] Network is unreachable
```

It took no time at all, because no packet has left the laptop. (Put the route back now: `run laptop ip route add default via 192.168.10.1`.)

```text
laptop$ curl http://192.0.2.80:81/
curl: (7) Failed to connect to 192.0.2.80 port 81 after 36 ms: Couldn't connect to server
```

After about one round trip. The server itself says: nobody lives on port 81.

```text
laptop$ curl http://192.0.2.99/
curl: (7) Failed to connect to 192.0.2.99 port 80 after 3101 ms: Couldn't connect to server
```

After three seconds, a router has spoken. (Here it is the far one, 198.51.100.2.) There is no machine with this address on its cable. It called for it three times, once per second, and then it wrote back.

```text
laptop$ curl -4 -sS -m 10 https://web.harbor.example/
curl: (28) Connection timed out after 10004 milliseconds
```

This one needs `break firewall`. After exactly the ten seconds that were allowed. So nobody has spoken. **Silence has a round number.**

Curl calls the first three "Couldn't connect to server", all of them. That is not much. With `nc -vz` or `curl -v` you get the word of the kernel, and this one is exact.

### The words of the kernel

Every program gets the same few errors from the operating system, with a number. In logs you often find only this number, and it is **different on Linux and macOS**.

| The words | Linux | macOS | Who says it | What has happened | Next |
| --- | --- | --- | --- | --- | --- |
| **Connection refused** | 111 | 61 | The other machine | The packet has arrived, and nobody listens on this port | [ss](/networking/tools/ss/) over there |
| **Connection timed out** | 110 | 60 | Nobody | Lost on the way there or back, or thrown away in silence | [Cannot connect](/networking/diagnosis/cannot-connect/) |
| **No route to host** | 113 | 65 | A router, or yourself | Nobody answers to this address on the last cable. **Or a firewall refuses politely.** Or the packets go round in a loop | `ip neigh`, the firewall, or `traceroute` |
| **Network is unreachable** | 101 | 51 | Yourself, or a router | No line in the routing table fits. At once: it is your own table. After one round trip: a router on the way has no line for it | `ip route`, then `traceroute` |
| **Connection reset by peer** | 104 | 54 | The other machine, or somebody in between | The connection existed, and was cut off at once | Its log. tcpdump |
| **Broken pipe** | 32 | 32 | Yourself | You are writing into a connection that the other side has closed long ago | Why did it close? |
| **Address already in use** | 98 | 48 | Yourself | Another program has this port. Or yours has only just stopped, and its last connections stay in `TIME-WAIT` for a minute | `ss -ltnp`, and if nobody is there, `ss -tan` |
| **Cannot assign requested address** | 99 | 49 | Yourself | You want to use an address that this machine does not have. Or all outgoing ports are used up | `ip addr`, `ss -s` |
| **Message too long** | 90 | 40 | Yourself | The packet is larger than the way allows, and it must not be cut up | [ip packet](/networking/ip/the-ip-packet/) |

A Mac words two of them a little differently: "Operation timed out" and "Can't assign requested address".

The third line needs a second look. A firewall can refuse politely instead of throwing away in silence (`reject` instead of `drop`), and there are two ways of doing it. Here is the first, on the lab's router:

```text
gw$ nft insert rule inet filter forward ip daddr 192.0.2.80 tcp dport 443 reject with icmpx admin-prohibited
laptop$ nc -vz -w 3 192.0.2.80 443
nc: connect to 192.0.2.80 port 443 (tcp) failed: No route to host
```

"No route to host", although the route is perfect! The router has sent an ICMP message "not allowed", and for IPv4 the kernel has no better word for it. (Over IPv6 it has one. There the same rule gives "Permission denied". And a Mac says "Connection refused" here.) And with a plain `reject`:

```text
gw$ nft insert rule inet filter forward ip daddr 192.0.2.80 tcp dport 443 reject
laptop$ nc -vz -w 3 192.0.2.80 443
nc: connect to 192.0.2.80 port 443 (tcp) failed: Connection refused
```

Now it looks as if the server had nobody listening, and the server has never been asked. So in the table above, "the other machine" means "the other machine, or somebody who answers in its name". (`sudo ./netlab.sh fix` takes the rules away.)

How do you tell a firewall from a missing machine? **Try another port.** If the machine answers there, it was the firewall. And by the clock: a missing machine takes three seconds, a firewall one round trip. (It can also be less than three seconds, if somebody else is calling the same missing machine, such as a monitor. So measure it a few times.)

### The words about names

| The words | What has happened | Next |
| --- | --- | --- |
| **Name or service not known**, `NXDOMAIN` | A name server **has answered**: this name does not exist | A typing error? The right ending? |
| **Temporary failure in name resolution** | Nobody has answered, or only with an error | Is the name server reachable? [dig](/networking/tools/dig/) |
| `SERVFAIL` | The name server tried, and failed itself | [DNS in practice](/networking/services/dns-in-practice/), often a broken signature |
| `REFUSED` | The name server doesn't want to answer **you**, or can't | Wrong server, or you are not one of its customers. If it is your own router, perhaps it can't reach [the server that it asks itself](/networking/services/dns-in-practice/) |

Between the first two lies the same difference as between "refused" and "timed out": the first is an answer, the second is not. (`curl` hides it. It says `Could not resolve host` to both. There the clock helps again: the answer comes at once, and giving up takes seconds.)

### The words about certificates

Each of them means: the network below is fine. Leave it in peace.

| The words | What has happened |
| --- | --- |
| **certificate has expired** | It has, or your own clock is wrong. Look at `date` first |
| **no alternative certificate subject name matches** | The certificate is for another name |
| **unable to get local issuer certificate** | The one in the middle is missing, or your machine does not know this authority |
| **wrong version number** | The other side does not speak TLS at all. You are talking to a normal web server on port 80 |

The last one fools everybody once:

```text
laptop$ curl https://192.0.2.80:80/
curl: (35) OpenSSL/3.0.13: error:0A00010B:SSL routines::wrong version number
```

It has nothing to do with a version. The server answered with plain text, and curl tried to read the first letters as the version number of TLS. More about this under [openssl](/networking/tools/openssl/).

### The words of the web

A number with three digits means: DNS, the way, the port and TLS worked. A program has answered you. (If your office sends you through a [proxy](/networking/services/proxies/), the number can come from the proxy, and behind it each of these can have failed. The line `Server:` in `curl -i` shows who has spoken.) From 500 on, it matters **which** program.

| Code | Who says it | What has happened |
| --- | --- | --- |
| **404** | The web server | It does not know this page. Perhaps you are talking to the wrong server: check the name |
| **403** | The web server, or [a filter in front of it](#the-words-of-the-guards) | It knows the page, and you may not see it. Or the filter didn't like your question |
| **429** | The web server, or a limit in front of it | [You ask too often](#the-words-of-the-guards), you or somebody who shares your address |
| **500** | The application | It has made a mistake or crashed. Look at its log first. Very often it says there: "could not connect to the database" |
| **502** Bad Gateway | The [load balancer](/networking/machines/load-balancers/) | The server behind it has refused, or answered with nonsense |
| **503** Service Unavailable | The load balancer, or the application | No healthy server is left, or it is overloaded on purpose |
| **504** Gateway Timeout | The load balancer | The server behind it has not answered in time |

502 and 504 are "refused" and "timed out" again, one floor higher up. The connection between you and the balancer is fine. Now the balancer has the same problem with the server, and **you have to continue searching from there.**

This is a rule with a wide reach: **a server is somebody's client.** The web server asks the application, the application asks the database, and the database asks the name server. A number from 500 on often means that one of these inner calls has failed. So take the same tools with you, log in to the machine that has answered you, and ask from *there*: which address does it call, which port, and what does `nc -vz` say? You will find "refused" and "timed out" again, with exactly the same meaning as on your laptop.

### The words of the guards

The messages up to here mean that something is broken. The next ones mean that something **works**: a guard has looked at you and said no. That changes your question. Don't ask "what is defect?", but "what does this guard want to see from me, and should I have it?"

**A firewall that refuses politely.** You have seen that "No route to host" can come from a missing machine or from a firewall. The text is the same for both. Only the packet knows more:

```text
laptop$ nc -vz -w 3 192.0.2.80 443
nc: connect to 192.0.2.80 port 443 (tcp) failed: No route to host
laptop$ tcpdump -t -n -i eth0 icmp
IP 192.168.10.1 > 192.168.10.20: ICMP host 192.0.2.80 unreachable - admin prohibited filter, length 68
```

`admin prohibited filter`: a person has forbidden this. And the sender in front tells you whose firewall it is, here 192.168.10.1, your own router. You don't have to search for the way. You have to write to somebody. (With a missing machine, it would say `host 192.0.2.80 unreachable` and no more. The clock helps, too. A guard answers after one round trip, a missing machine after three seconds.)

**A socket that wants a login.** With [802.1X](/networking/services/who-may-plug-in/), the cable is good, the light is on, and nothing goes through. The computer usually only shows "no internet". Its log says more:

```text
ann$ grep "verif\|FAIL" ann.log
TLS: Certificate verification failed, error 10 (certificate has expired) depth 0 for '/CN=radius.harbo …
OpenSSL: openssl_handshake - SSL_connect error:0A000086:SSL routines::certificate verify failed
eth0: CTRL-EVENT-EAP-FAILURE EAP authentication failed
```

`EAP authentication failed` means: the switch has asked "who are you?", and the conversation has ended badly. The line above it says **on which side**. In this one, your *own* computer didn't trust the login server. If the server doesn't like *you*, there is no such line, and the reason is in the log of the server only.

**A server that wants your certificate.** There are two kinds, and they sound very different:

```text
laptop$ curl -sS https://www.harbor.example:8443/
<head><title>400 No required SSL certificate was sent</title></head>
laptop$ curl -sS https://www.harbor.example:9443/
curl: (56) OpenSSL SSL_read: OpenSSL/3.0.13: error:0A00045C:SSL routines::tlsv13 alert certificate req …
```

The first server lets the connection be made, and then says no on a web page. The second already hangs up in the middle of the greeting. In both cases the network is fine, and so is the *server's* certificate. It is about yours:

| The words | What this guard is missing |
| --- | --- |
| `No required SSL certificate was sent`, `alert certificate required` | You haven't shown any certificate. Is it set in your program at all? |
| `alert unknown ca` | You have shown one, but it wasn't signed by the authority that the server trusts |
| `The SSL certificate error` | You have shown one, and the server doesn't accept it. nginx says this to a wrong authority and to an expired one alike. Only its log knows which |
| `alert certificate expired` | Yours has expired. Not the one of the server! |
| `alert protocol version` | Not your certificate. Your program and this server have no [version of TLS](/networking/services/tls/#the-old-versions-that-are-still-open) in common. Mostly your program is too old, sometimes the server is |
| `curl: (58) unable to set private key file` | Nothing was sent yet. Your own key and certificate don't belong together, or the file can't be read |

Look at the word **alert**. It always means "*the other side* has told me this". Without it, your own program is complaining about the server. (Programs written in Go, such as `docker` and `kubectl`, say `remote error: tls: …` instead.) "certificate has expired" and "alert certificate expired" differ in one word, and they send you to two different people.

**A web server that has had enough of you.**

```text
crowd$ for i in 1 2 3 4; do curl -s -o /dev/null -w "%{http_code} " http://$(cat address)/; done; echo
200 200 429 429
crowd$ curl -sS -i http://$(cat address)/
HTTP/1.1 429 Too Many Requests
Server: nginx/1.24.0 (Ubuntu)
Date: Tue, 29 Dec 2026 05:59:33 GMT
Content-Type: text/html
Content-Length: 178
Connection: keep-alive
Retry-After: 5
```

**429** means "too many requests". It isn't a fault, and it isn't "the site is down". [A limit](/networking/machines/too-many-guests/) has counted you. `Retry-After: 5` says how many seconds you should wait. The worst reaction is the most common one, a program that asks again at once. If you get a 429 although you have done nothing, look at who else sits behind [your address](/networking/ip/nat/). The guard perhaps can't tell a whole office from one person.

**A filter that doesn't like your words.** 403 has two very different meanings. Either the web page knows you, and you may not see this. Or a filter in front of it (a *web application firewall*) has read your question and thought it dangerous. This customer has only searched for a boat:

```text
crowd$ curl -sS "http://$(cat address)/search?q=select+a+boat+from+your+list"
<head><title>403 Forbidden</title></head>
web$ tail -n 1 door.log
198.51.100.130 2026-12-29T05:59:45+00:00 403 0.000 - "/search?q=select+a+boat+from+your+list" "curl/8. …
web$ head -n 1 door.log
198.51.100.130 2026-12-29T05:59:30+00:00 200 0.112 0.112 "/" "curl/8.5.0"
```

How do you tell them apart? In the log of the door. The question with 403 has a `-` in the place where the time of the shop would be. In the ordinary one, it is `0.112`. **The shop has never seen the question.** So it is of no use to look for the reason in the shop. As a visitor without the log, change one word: if `select a boat from your list` gives 403 and `show a boat from your list` doesn't, it was a filter. Then tell the people who run it, with the time and the exact address. They have to teach their filter something, and they can't know it without you.

### When the connection is there, and then ends

To see all the endings yourself, you need a server with bad manners. Save this next to `netlab.sh`, start it with `sudo ./netlab.sh run web python3 $PWD/rude.py crash`, and stop it with Ctrl+C before you try the next one:

```python
# rude.py: four ways to be a bad server. rude.py crash | hangup | reset | silent
import os, socket, struct, sys, time

door = socket.create_server(("", 8081))
while True:
    guest, _ = door.accept()
    guest.recv(1000)                      # the request arrives, and then ...
    if sys.argv[1] == "crash":
        os.abort()                        # ... the program dies in the middle of its work
    if sys.argv[1] == "silent":
        time.sleep(60)                    # ... it hangs
    if sys.argv[1] == "reset":            # ... it cuts the line
        guest.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))
    guest.close()                         # ... it hangs up without a word
```

With `crash`, and with `hangup`:

```text
laptop$ curl http://192.0.2.80:8081/
curl: (52) Empty reply from server
```

The same message twice, for a program that has died in the middle of its work, and for one that has decided to say nothing. Your machine can't tell them apart, because the kernel over there says goodbye politely even for a dead program. Ask a second time. After the crash, nobody listens any more:

```text
laptop$ curl http://192.0.2.80:8081/
curl: (7) Failed to connect to 192.0.2.80 port 8081 after 36 ms: Couldn't connect to server
```

(In real life, a service manager starts it again within a second, and then only its log knows.)

With `reset`:

```text
laptop$ curl http://192.0.2.80:8081/
curl: (56) Recv failure: Connection reset by peer
```

The connection was made, and then somebody cut it off without a goodbye. This is a firewall or balancer in between that has forgotten the connection, or a program that stopped before it had read all that you had sent.

With `silent`:

```text
laptop$ curl -m 4 http://192.0.2.80:8081/
curl: (28) Operation timed out after 4002 milliseconds with 0 bytes received
```

And this time the connection stands, and nothing comes. Pay attention to the wording: **"Operation timed out"** with "0 bytes received" is not the same as "**Connection** timed out". The connection was there! The program over there is hanging, or a large packet can't get through. (Only with `http://` can you trust this. With `https://`, curl says "Connection timed out" until the greeting of TLS is finished, even if the connection stands. Then `nc -vz` to the same port says "succeeded".)

SSH has its own version of this. `Connection closed by remote host` before you were asked for anything: the server has refused you on purpose, or it has no more room. `Permission denied (publickey)`: the network is fine, your key or your user name is not. `Host key verification failed`: another machine is answering at this address, or the same one has been installed again. The second is far more frequent. Take it seriously all the same, and [ask the person who runs it](/networking/services/ssh/) before you delete the old key. (In a script, it can also be the very first connection. Then ssh knows no key yet, and there is nobody whom it could ask.)

### When programs hide it

Many programs replace all this with "Something went wrong". Then ask the same question again with a tool that says what it knows:

1. Look in the program's log for the **number**: `errno=113`, `ECONNREFUSED`.
2. Try the same address and port with [nc](/networking/tools/netcat/) or [curl](/networking/tools/curl/) `-v`.
3. Still nothing? Then `strace -f -e trace=network PROGRAM` shows every call to the kernel, with its answer. On a Mac, record it with tcpdump instead.

## Practise

<details class="check">
<summary>A log says only: <code>connect() failed (113)</code>. The machine runs Linux. What has happened, and which causes are possible?</summary>
<p>113 is "No route to host". Either the machine is not there: the last router, or your own machine if it is next door, has called for its hardware address and nobody has answered. Or a firewall refuses with an ICMP message. Test another port, or look at how long it takes. More rarely, two routers send the packet back and forth until its TTL is used up. <code>traceroute</code> shows that at once.</p>
</details>

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, use <code>nc -vz -w 5</code> from the laptop to these four: 192.168.10.99 port 80, 192.0.2.80 port 81, 192.0.2.80 port 443 after <code>netlab.sh break firewall</code>, and 10.9.9.9 port 80. Predict each message, and the time.</summary>
<p>No route to host after three seconds, because the laptop itself is looking for it on its cable. Refused at once. Timed out after five seconds. And for 10.9.9.9, "Network is unreachable", after one round trip: a router at the provider says that it knows no way there. Your own table is fine this time, because the default route fits everything. The clock tells you which of the two it is, or <code>ip route get 10.9.9.9</code>.</p>
</details>

<details class="check">
<summary>A web site shows "504 Gateway Timeout". The person who runs the network says: "Our line to the site is perfect." Who is right?</summary>
<p>Both. The page with 504 has come through this line without any trouble. The time ran out between the balancer and the server behind it, somewhere in the data centre of the web site.</p>
</details>

## Check yourself

<details class="check">
<summary>A nightly program says: <code>sslv3 alert certificate expired</code>. The person who looks after it says: "I have checked the server's certificate, it is good until June." What do you say?</summary>
<p>The word <code>alert</code> means that the server has said it, about the certificate of the program itself. It has one of its own to log in with, and that has expired. Look there.</p>
</details>

<details class="check">
<summary>From the office, port 22 of a server says "No route to host" after 2 milliseconds. Is the server switched off?</summary>
<p>Probably not. A missing machine is looked for during three seconds. An answer after 2 milliseconds comes from a guard that refuses. <code>tcpdump icmp</code> shows <code>admin prohibited</code>, and in front of it the address of the firewall that has said so.</p>
</details>

<details class="check">
<summary>What does the time tell you: 0 ms, 25 ms, 3 seconds, exactly 10 seconds?</summary>
<p>0 ms: my own machine, nothing was sent. 25 ms: one round trip, so somebody over there or on the way has answered. 3 seconds: somebody has looked for a neighbour with ARP and given up. Exactly 10: a limit that a program has set itself. Nobody has answered.</p>
</details>

<details class="check">
<summary>"Connection reset by peer" after five minutes without any activity. What do you suspect?</summary>
<p>Something in the middle that keeps a list: NAT, a firewall or a load balancer. It has removed the quiet connection from its list. When the next packet comes, it does not know it any more and answers with a reset. The cure is a sign of life every minute, a <em>keepalive</em>.</p>
</details>

<details class="check">
<summary>Which is better for the users, a firewall with <code>drop</code> or with <code>reject</code>?</summary>
<p>Inside your own network, <code>reject</code>: programs get an answer at once, and you find the reason quickly. Towards the internet, many take <code>drop</code>, so that a stranger who scans has to wait. The price is that your own people have to wait too when they make a mistake.</p>
</details>
