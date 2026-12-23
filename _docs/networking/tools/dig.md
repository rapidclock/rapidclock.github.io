---
title: "dig: What Did the Name Server Say?"
description: The browser says "server not found". Dig shows the whole answer of the name server, word for word. Learn to read every line, tell "does not exist" from "did not answer", and follow a name from the root to its home.
kind: tool
tool: dig
level: Beginner
time: 30 min
prereqs:
  - /networking/services/dns/
next:
  - /networking/tools/nslookup/
  - /networking/services/dns-in-practice/
---

## What it is for

You have moved the web site to a new server. You see the new one, your colleague sees the old one, and a customer sees neither. All three of you typed the same name.

Between a name and a page there is a question and an answer that nobody ever sees. Every program on your machine hides it. If something is wrong there, the program says "server not found", whether the name does not exist, the name server is dead, or the answer is simply yesterday's.

`dig` asks the question in the open. It shows you **the whole answer of the name server**, including the parts that the browser throws away: how old the answer is, who gave it, and how sure they were. When a name is involved, and one almost always is, you want to see this.

## Your first run

{% capture out %}

```text
laptop$ dig web.harbor.example

; <<>> DiG 9.18.39-0ubuntu0.24.04.9-Ubuntu <<>> web.harbor.example
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: [[NOERROR]], id: 61641
;; flags: [[qr rd ra]]; QUERY: 1, [[ANSWER: 1]], AUTHORITY: 0, ADDITIONAL: 1

;; OPT PSEUDOSECTION:
; EDNS: version: 0, flags:; [[udp: 1232]]
; COOKIE: 853ae225030917b5010000006b2b0de053b2c3c1b448e4c3 (good)
;; QUESTION SECTION:
[[;web.harbor.example.]]                IN      A

;; ANSWER SECTION:
web.harbor.example.     [[300]] IN      [[A]]   [[192.0.2.80]]

;; Query time: [[362 msec]]
;; SERVER: [[192.168.10.1#53]](192.168.10.1) (UDP)
;; WHEN: Tue Dec 22 23:55:12 UTC 2026
;; MSG SIZE  rcvd: 91
```

{% endcapture %}
{% capture notes %}

1. **The verdict. Read this first.** `NOERROR`: the name exists. `NXDOMAIN`: it does not. `SERVFAIL`: the server tried and failed. `REFUSED`: it does not want to answer you.
2. Little notes. `qr`: this is an answer. `rd`: I asked you to do the work for me. `ra`: you are willing to. The important one is missing here: `aa` would mean that this server is the home of the name, and not just repeating what it has heard.
3. How many lines the answer has. **`NOERROR` with `ANSWER: 0` means: the name exists, but it has no record of this kind.**
4. The largest answer that this server likes to send over UDP. If an answer is larger, it is asked for again over TCP.
5. Your question, repeated. The semicolon at the beginning is a comment. If you find a typing mistake here, you are done.
6. How many seconds this answer may still be used. Ask again: if it has become smaller, you are looking at a stored copy.
7. The kind of record. `A` is an IPv4 address. If you don't say what you want, you get this one.
8. What you came for.
9. How long it took. Close to zero means that the answer was stored. A few hundred milliseconds mean that the server had to ask around.
10. **Who has answered.** People forget this line, and it is wrong surprisingly often: a VPN or a coffee shop has given you another name server.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

The rest is quickly explained. The first two lines repeat what you typed. `COOKIE` is a small secret between you and the server that makes [forged answers](/networking/design/attacks-and-defences/) harder. `MSG SIZE` is the size of the answer in bytes.

You will rarely want all of it. The short form gives only the answer, and it is what you use in scripts:

```text
laptop$ dig +short web.harbor.example
192.0.2.80
```

But when something is wrong, `+short` hides the most useful line, the verdict. An empty answer with `+short` could mean five different things. **For finding faults, always use the long form.**

## What happens underneath

Your machine asks one server, and that server does the running about. Watch what it has to do for a name that it does not know yet, and for one that it does.

{% include viz.html type="message-ladder" group="dns" title="One question, and what follows from it" %}

1. Play the first conversation. Count how many servers are asked. That is why the first question took 362 ms.
2. Choose the one with the stored answer. One question, one answer, a few milliseconds.
3. Now think about the web site that has moved. Whose memory still has the old address, and until when?

## Level by level

### Level 1: Ask for something else than an address

A name can have [many kinds of records](/networking/services/dns/). Say which one you want:

```text
dig AAAA web.harbor.example     the IPv6 address
dig MX harbor.example           who takes the mail for this domain?
dig TXT harbor.example          texts: proofs of ownership, mail rules
dig NS harbor.example           which name servers are the home of this domain?
dig SOA harbor.example          its serial number and its times
dig -x 192.0.2.80               the other way round: which name belongs to this address?
```

There is no way to ask for "everything". `dig ANY` once did that, and most servers now refuse it, because it was abused for attacks.

### Level 2: Five ways to fail

**The name does not exist.** The verdict is `NXDOMAIN`:

```text
laptop$ dig nosuch.harbor.example
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN, id: 14331
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1

;; OPT PSEUDOSECTION:
; EDNS: version: 0, flags:; udp: 1232
; COOKIE: ad5b263734ac9f1d010000006b2b0decb3fef388a38e8a18 (good)
;; QUESTION SECTION:
;nosuch.harbor.example.		IN	A

;; AUTHORITY SECTION:
```

Somebody who knows has said: there is no such name. Look for a typing mistake, or for a record that was never made. The `SOA` line below it says who is responsible, and the last number in it, 60, says how long this "no" will be remembered. If you create the record now, people who have just asked will not see it for another minute.

**The name exists, but not in this way.** The verdict is `NOERROR`, and the answer is empty:

```text
laptop$ dig TXT web.harbor.example
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 35100
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1

;; OPT PSEUDOSECTION:
; EDNS: version: 0, flags:; udp: 1232
; COOKIE: 4d9d774106398191010000006b2b0dedea0100e8f203779a (good)
;; QUESTION SECTION:
;web.harbor.example.		IN	TXT

;; AUTHORITY SECTION:
```

This confuses everybody the first time. No error, no answer. It means: yes, I know this name, and it has no TXT record. The usual case is a name that has an IPv4 address and no IPv6 one.

**The server does not answer at all.**

```text
laptop$ dig +time=1 +tries=2 @192.168.10.99 web.harbor.example
;; communications error to 192.168.10.99#53: timed out
;; communications error to 192.168.10.99#53: timed out

; <<>> DiG 9.18.39-0ubuntu0.24.04.9-Ubuntu <<>> +time=1 +tries=2 @192.168.10.99 web.harbor.example
; (1 server found)
;; global options: +cmd
;; no servers could be reached
```

There is no verdict, because nobody has said anything. This is not about the name. It is about the way to the server: wrong address, firewall, machine off.

**Nobody is listening there.** The same, but with `connection refused`. The machine is on, and no name server is running on it.

**`SERVFAIL`.** The server has tried, and has not got an answer that it can use. Its own way to the outside may be broken. Or the domain is signed with DNSSEC, and the signature is wrong. To find out, ask again with `+cd`, which means "don't check". If it works now, it is the signature.

### Level 3: Ask somebody else

This is what makes `dig` a tool for finding faults, and not just for looking things up. With `@` you choose whom you ask:

```text
dig web.harbor.example                    what my machine believes
dig @192.0.2.103 web.harbor.example       what the domain's own server says
dig @9.9.9.9 web.harbor.example           what a public server says
```

Now compare. If the domain's own server gives the new address, and yours the old one, then the change has been made correctly and yours has a stored copy. Look at the number of seconds: that is how long you have to wait. If the domain's own server still gives the old one, nobody has made the change, or it was made in the wrong place.

**These three questions solve most "I see the old site" cases in a minute.** How do you find the domain's own server? `dig NS harbor.example`.

### Level 4: Watch the copy get older

```text
laptop$ dig +noall +answer web.harbor.example
web.harbor.example.     293     IN      A       192.0.2.80
laptop$ dig +noall +answer web.harbor.example
web.harbor.example.     289     IN      A       192.0.2.80
```

`+noall +answer` switches everything off and then only the answer on. It is the best form for comparing.

Four seconds lie between the two, and the number has become four smaller. So this is a stored answer, and it will be thrown away in 289 seconds. If you want to move a server, make this number small **the day before**. After the move it is too late: everybody has already stored the old answer with the old number.

### Level 5: From the root to the leaf

With `+trace`, `dig` does the running about by itself. It starts at the root of all names, and asks its way down, one level after the other:

```text
laptop$ dig +trace +nodnssec www.harbor.example
.			86378	IN	NS	a.root.example.
;; Received 99 bytes from 192.0.2.53#53(192.0.2.53) in 41 ms

example.		86400	IN	NS	a.nic.example.
;; Received 125 bytes from 192.0.2.101#53(a.root.example) in 33 ms

harbor.example.		86400	IN	NS	ns1.harbor.example.
;; Received 109 bytes from 192.0.2.102#53(a.nic.example) in 28 ms

www.harbor.example.	300	IN	CNAME	web.harbor.example.
web.harbor.example.	300	IN	A	192.0.2.80
harbor.example.		300	IN	NS	ns1.harbor.example.
;; Received 143 bytes from 192.0.2.103#53(ns1.harbor.example) in 32 ms
```

Read it from top to bottom. The root says: ask `a.nic.example` about `example`. That one says: ask `ns1.harbor.example` about `harbor.example`. And that one knows the answer.

Use it when a domain "has disappeared". The step at which it breaks off shows who has to do something. If the second level does not know your domain, it has expired, or was never registered. If the third level does not answer, your own name servers have a problem.

And remember: **`+trace` does not ask your usual server.** It can work perfectly while your usual server is broken, and the other way round.

### Level 6: What the browser really does

`dig` speaks only to name servers. Your programs do more. First they look into the file `/etc/hosts`. Then they may ask a small service on your machine that has a memory of its own. Then they add an ending such as `harbor.internal` to short names. So it happens that `dig` says one thing and the browser another.

To see what your **programs** see, use the way that they use:

<div class="code-tabs os-tabs">
<div class="tab-panel" data-lang="linux" markdown="1">

```text
laptop$ getent ahosts web.harbor.example
2001:db8:80::80 STREAM web.harbor.example
2001:db8:80::80 DGRAM
2001:db8:80::80 RAW
192.0.2.80      STREAM
192.0.2.80      DGRAM
192.0.2.80      RAW
```

The order is important: this is the order in which programs try the addresses. `resolvectl query NAME` shows it too, where systemd-resolved is running.

</div>
<div class="tab-panel" data-lang="macos" markdown="1">

```text
dscacheutil -q host -a name web.harbor.example
scutil --dns
```

The first asks in the way that programs ask. The second shows all the name servers that macOS knows. There can be several, for different domains, because a VPN often brings its own.

</div>
</div>

If `dig` and this command disagree, look into `/etc/hosts` first. It is embarrassing how often there is a line from last year in it.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `NOERROR` and an answer | The name works | Is it the right address? Then look at the [connection](/networking/tools/curl/) |
| `NOERROR`, `ANSWER: 0` | The name exists, without this kind of record | Ask for another type. Has somebody forgotten `AAAA`? |
| `NXDOMAIN` | There is no such name | Typing mistake, missing record, domain expired |
| `SERVFAIL` | The server could not find out | `+cd`: does it work now? Then it is DNSSEC. Otherwise ask the domain's own server |
| `REFUSED` | This server does not work for you | You are asking the wrong one |
| `timed out` | No way to the server | [nc -zv SERVER 53](/networking/tools/netcat/), firewall, `SERVER` address |
| `connection refused` | No name server on that machine | Is the service running? |
| The answer has the flag `aa` | It comes from the home of the name | You can rely on it |
| The seconds go down with each question | A stored copy | Wait that long, or ask the domain's own server |
| `;; Truncated, retrying in TCP mode` | The answer was too large for UDP | Nothing, if TCP port 53 is open. Is it? |
| `SERVER:` is not the one you expected | VPN, DHCP or `/etc/resolv.conf` | `resolvectl status`, `scutil --dns` |

## What people get wrong

- **"DNS changes take 48 hours."** They take as long as the number of seconds that the **old** answer had. With 300 seconds, that is five minutes. The 48 hours come from the top levels, when you change the name servers themselves.
- **"I have cleared my cache, and it is still old."** You have cleared one of them. The browser has its own, your machine has one, your router, your provider.
- **"Ping shows the right address, so DNS is fine."** Fine for this machine, for this name, at this moment. And ping uses only one of the addresses.
- **"`dig +short` shows nothing, so the name does not exist."** Or the server is dead, or the record has another type. Look at the verdict.

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run <code>netlab.sh break resolver</code>. The laptop finds no names. Prove with two commands that the name servers in the world are fine.</summary>
<p><code>dig web.harbor.example</code> times out, and the last lines name the server: 192.168.10.53. <code>dig @192.168.10.1 web.harbor.example</code> gets an answer at once. So the laptop asks the wrong address. It stands in <code>/etc/resolv.conf</code>.</p>
</details>

<details class="check">
<summary>Run <code>netlab.sh break wrong-record</code>. <code>curl -4 http://web.harbor.example/</code> fails. Where is the mistake, and how do you prove that it is not a stored copy?</summary>
<p><code>dig web.harbor.example</code> says 192.0.2.88. The domain's own server says the same: <code>dig @192.0.2.103 web.harbor.example</code>, with the flag <code>aa</code>. So the record itself is wrong. Waiting will not help. (The IPv6 record is still right, and so many programs notice nothing.)</p>
</details>

<details class="check">
<summary>Take the domain of your employer or your school. Who takes its mail? How long may its web address be stored? Which servers are its home?</summary>
<p><code>dig MX</code>, <code>dig</code> and the second column of the answer, <code>dig NS</code>. If you see the names of a large provider in the first or the third, you have just learned who hosts them.</p>
</details>

## Check yourself

<details class="check">
<summary>You get <code>NOERROR</code>, <code>ANSWER: 0</code> for <code>dig AAAA shop.example</code>. A customer who has only IPv6 cannot open the shop. What is missing?</summary>
<p>An AAAA record. The name exists, so A works for everybody with IPv4. For this customer there is no address that they can use, unless their provider translates.</p>
</details>

<details class="check">
<summary>Your server says 192.0.2.80 with 12 seconds left. The domain's own server says 192.0.2.90. What will you see in half a minute, and why?</summary>
<p>The new address, 192.0.2.90. In 12 seconds the stored copy runs out, and the next question goes to the domain's own server.</p>
</details>

<details class="check">
<summary><code>dig</code> finds the right address, and the browser goes to another one. Name three places to look.</summary>
<p><code>/etc/hosts</code>. The memory of the browser or of the machine, which <code>getent</code> or <code>dscacheutil</code> shows. And the browser's own encrypted DNS, which uses a server of its own and never asks yours.</p>
</details>
