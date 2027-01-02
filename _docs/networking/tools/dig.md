---
title: "dig: What Did the Name Server Say?"
description: The browser says "server not found". Dig shows the whole answer of the name server, word for word. Learn to read every line, tell "does not exist" from "did not answer", and follow a name from the root to its home.
kind: tool
tool: dig
level: Beginner
time: 55 min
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

1. **The verdict. Read this first.** `NOERROR`: the name exists. (Whether it has what you asked for is another matter: see 3.) `NXDOMAIN`: it does not exist. `SERVFAIL`: the server tried and failed. `REFUSED`: it does not want to answer you.
2. Little notes. `qr`: this is an answer. `rd`: I asked you to do the work for me. `ra`: you are willing to. The important one is missing here: `aa` would mean that this server is the home of the name, and not just repeating what it has heard.
3. How many lines the answer has. **`NOERROR` with `ANSWER: 0` means: the name exists, but it has no record of this kind.**
4. The largest message over UDP that this server can *receive*. How much it may send back stands in your question: `dig` allows 1232 bytes. If an answer is larger, it is asked for again over TCP.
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

But when something is wrong, `+short` hides the most useful line, the verdict. An empty answer with `+short` could mean four different things: no such name, no record of this kind, a server that could not find out, or one that refuses. **For finding faults, always use the long form.**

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

There is no way to ask for "everything". `dig ANY` looks like one, and it deceives: a resolver gives you what it happens to have in its memory at the moment, and many large providers give only one record, because the question was abused for attacks. Both look like a complete answer. So ask for each kind by itself.

### Level 2: Five ways to fail

**The name does not exist.** The verdict is `NXDOMAIN`:

```text
laptop$ dig nosuch.harbor.example
; <<>> DiG 9.18.39-0ubuntu0.24.04.9-Ubuntu <<>> nosuch.harbor.example
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN, id: 23197
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1

;; OPT PSEUDOSECTION:
; EDNS: version: 0, flags:; udp: 1232
; COOKIE: c949574bba514d65010000006b2d2b4ddc8a4e09ea5a1585 (good)
;; QUESTION SECTION:
;nosuch.harbor.example.		IN	A

;; AUTHORITY SECTION:
harbor.example.		60	IN	SOA	ns1.harbor.example. hostmaster.harbor.example. 2026120101 3600 900 604800 60
```

Somebody who knows has said: there is no such name. Look for a typing mistake, or for a record that was never made. The `SOA` line at the end says who is responsible, and the last number in it, 60, says how long this "no" will be remembered ([level 8](#level-8-how-long-is-a-no-remembered) looks closer). If you create the record now, people who have just asked will not see it for another minute.

**The name exists, but not in this way.** The verdict is `NOERROR`, and the answer is empty:

```text
laptop$ dig TXT web.harbor.example
; <<>> DiG 9.18.39-0ubuntu0.24.04.9-Ubuntu <<>> TXT web.harbor.example
;; global options: +cmd
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 28433
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1

;; OPT PSEUDOSECTION:
; EDNS: version: 0, flags:; udp: 1232
; COOKIE: 1d326c1d7516a13a010000006b2d2b4ec684f4fbb52879a6 (good)
;; QUESTION SECTION:
;web.harbor.example.		IN	TXT

;; AUTHORITY SECTION:
harbor.example.		60	IN	SOA	ns1.harbor.example. hostmaster.harbor.example. 2026120101 3600 900 604800 60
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

**`SERVFAIL`.** The server has tried, and has not got an answer that it can use. This is the hardest of the five, because the one who answers you is not the one who has the problem. Make one in the lab: take away the address of the domain's own server with `sudo ./netlab.sh run dns ip address del 192.0.2.103/24 dev eth0`, and ask for a name that nobody has asked for before:

```text
laptop$ dig one.harbor.example
;; communications error to 192.168.10.1#53: timed out
;; communications error to 192.168.10.1#53: timed out
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: SERVFAIL, id: 22103
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 1
;; QUESTION SECTION:
;one.harbor.example.		IN	A
;; Query time: 119 msec
;; SERVER: 192.168.10.1#53(192.168.10.1) (UDP)
```

Who is the sick one? The last line names the server that you have asked, and it is alive, because it has told you something. It could not find out. There are two usual reasons, and one question separates them:

```text
laptop$ dig +cd two.harbor.example | grep status
;; ->>HEADER<<- opcode: QUERY, status: SERVFAIL, id: 2367
```

`+cd` means "don't check the signature". If it worked now, the domain's signature (DNSSEC) would be wrong, and [Can you trust the name?](/networking/services/trust-the-name/) shows how to go on. It still fails, so somebody further up does not answer. Then walk the way yourself. Level 5 shows how, and here is its last part:

```text
laptop$ dig +trace +nodnssec three.harbor.example
(...)
harbor.example.		86400	IN	NS	ns1.harbor.example.
couldn't get address for 'ns1.harbor.example': failure
dig: couldn't get address for 'ns1.harbor.example': no more
```

The level above knows the domain, and says who is responsible: `ns1.harbor.example`. Then `dig` wants to know the *address* of this server, and for that it asks your usual server once more, which can't find out anything about this domain at the moment. So ask the level above yourself. Its answer has the address in it. Then ask this address:

```text
laptop$ dig +norec @192.0.2.102 three.harbor.example | grep -A 1 'ADDITIONAL SECTION'
;; ADDITIONAL SECTION:
ns1.harbor.example.	86400	IN	A	192.0.2.103
laptop$ dig +time=1 +tries=1 @192.0.2.103 three.harbor.example | tail -n 1
;; no servers could be reached
```

It points to 192.0.2.103, and there nobody is at home. (If you have used `+trace` for this domain a little earlier, your usual server still has the address in its notes. Then the end looks different: `communications error to 192.0.2.103#53: timed out`. It means the same.) **Repair it** (`run dns ip address add 192.0.2.103/24 dev eth0`), **and prove it** with a name that has not been asked for yet: a failure is remembered for a few seconds too.

### Level 3: Ask somebody else

This is what makes `dig` a tool for finding faults, and not just for looking things up. With `@` you choose whom you ask:

```text
dig web.harbor.example                    what my machine believes
dig @192.0.2.103 web.harbor.example       what the domain's own server says
dig @192.0.2.53 web.harbor.example        what another resolver says (outside the lab: @9.9.9.9)
```

Now compare. If the domain's own server gives the new address, and yours the old one, then the change has been made correctly and yours has a stored copy. Look at the number of seconds: that is how long you have to wait. (If the old address comes back again and again, the domain has several servers and one of them has not got the change. Ask each.) If the domain's own server still gives the old one, nobody has made the change, or it was made in the wrong place.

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
;; Received 99 bytes from 192.168.10.1#53(192.168.10.1) in 41 ms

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

One thing about `+trace` surprises people. It does need your usual server, for two things: that is where it asks for the root servers at the beginning, and then, before each step, for the address of the next server. The first `Received … from` line shows it. So if your usual server is dead, `+trace` fails as well. In the lab, after `break resolver`:

```text
laptop$ dig +trace +nodnssec www.harbor.example
;; communications error to 192.168.10.53#53: timed out
;; communications error to 192.168.10.53#53: timed out
;; communications error to 192.168.10.53#53: timed out
;; no servers could be reached
laptop$ dig @192.0.2.103 +noall +answer www.harbor.example
www.harbor.example.	300	IN	CNAME	web.harbor.example.
web.harbor.example.	300	IN	A	192.0.2.80
```

The second command goes straight to the domain's own server, and it answers. **To leave your usual server out completely, write `@` and a number.** The answers in between, however, `+trace` fetches itself. So an old copy of *the name* in your usual server cannot deceive you. (An old copy of a name server's *address* can, because `+trace` looks these addresses up in the usual way. If the last step ends in a timeout, ask the server with its number.)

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

The order is important: this is the order in which most programs try the addresses. (Browsers try two almost at once, and some bring a resolver of their own.) `resolvectl query NAME` shows it too, where systemd-resolved is running.

</div>
<div class="tab-panel" data-lang="macos" markdown="1">

```text
dscacheutil -q host -a name web.harbor.example
scutil --dns
```

The first asks in the way that programs ask, and has [a page of its own](/networking/tools/dscacheutil/). The second shows all the name servers that macOS knows. There can be several, for different domains, because a VPN often brings its own.

</div>
</div>

If `dig` and this command disagree, look into `/etc/hosts` first. It is embarrassing how often there is a line from last year in it.

### Level 7: Follow every arrow

"We have moved the web server. I have changed the record." Which one? A name often leads over several arrows to its goal, and there are more arrows than most people think. Ask the domain's own server, and let it answer only from what it knows itself (`+norecurse`):

```text
laptop$ dig @192.0.2.103 www.harbor.example. A +norecurse +noall +comments +answer
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 45254
;; flags: qr aa; QUERY: 1, ANSWER: 2, AUTHORITY: 1, ADDITIONAL: 2
;; ANSWER SECTION:
www.harbor.example.	300	IN	CNAME	web.harbor.example.
web.harbor.example.	300	IN	A	192.0.2.80

laptop$ dig @192.0.2.103 www.harbor.example. AAAA +norecurse +noall +answer
www.harbor.example.	300	IN	CNAME	web.harbor.example.
web.harbor.example.	300	IN	AAAA	2001:db8:80::80
```

(In the first output, a few lines are left out.) First, the note `aa` is there: this is the home of the name, not a copy. Then draw it on paper:

```text
www  --CNAME-->  web  --A----->  192.0.2.80
                 web  --AAAA-->  2001:db8:80::80
```

Now you can answer questions *before* you change something. Change only the `A` line, and everybody with IPv6 goes on visiting the old server. Change `web`, and `www` moves too, whether you want it or not. And each arrow has its own time to live: for up to 300 seconds, somebody may have the old end of one arrow and the new end of another.

**The final dot** in `www.harbor.example.` says: this is the whole name. Without it, some programs try to add the domain of your company at the end.

Has the change arrived at the domain's servers? Every zone has a serial number, and it must become larger with each change:

```text
laptop$ dig @192.0.2.103 harbor.example. SOA +norecurse +noall +answer +multiline
harbor.example.		300 IN SOA ns1.harbor.example. hostmaster.harbor.example. (
				2026120101 ; serial
				3600       ; refresh (1 hour)
				900        ; retry (15 minutes)
				604800     ; expire (1 week)
				60         ; minimum (1 minute)
				)
```

A real domain has two or more servers (`dig NS harbor.example`). Ask *each* of them for the serial. If they differ, one of them still has the old zone, and your users get the old and the new address by turns. A small loop asks all of them, one after the other:

```text
laptop$ for s in $(dig +short NS harbor.example); do echo "$s $(dig +short +norecurse SOA harbor.example @$s)"; done
ns1.harbor.example. ns1.harbor.example. hostmaster.harbor.example. 2026120101 3600 900 604800 60
```

(The lab has only one server for this domain. With yours, you see two or more lines, and the first number after `hostmaster` must be the same in each. There is also `dig +nssearch harbor.example`, which is made for this. It works with two or more servers. With only one, as here, `dig` 9.18 says `NS servers could not be reached`, although the answer has come.)

<details class="check">
<summary>Only the colleagues with the VPN see the old address. All servers of the domain have the new serial. Where do you look?</summary>
<p>A VPN often brings a name server of its own, and it is allowed to give other answers inside than outside. So ask <em>that</em> server, from a machine with the VPN. Look at the line <code>SERVER</code> at the end of the answer: it says who has really spoken. Then somebody has to change the name in the company's own zone as well.</p>
</details>

### Level 8: How long is a "no" remembered?

You have opened a page too early, before the record existed. Now it exists, and you still see "server not found". Why, and for how long? The same question twice, a few seconds apart:

```text
laptop$ dig @192.0.2.53 nosuch.harbor.example. A +noall +comments +authority
;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN, id: 18726
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1
;; AUTHORITY SECTION:
harbor.example.		60	IN	SOA	ns1.harbor.example. hostmaster.harbor.example. 2026120101 3600 900 604800 60

laptop$ dig @192.0.2.53 nosuch.harbor.example. A +noall +comments +authority
;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN, id: 11468
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1
;; AUTHORITY SECTION:
harbor.example.		53	IN	SOA	ns1.harbor.example. hostmaster.harbor.example. 2026120101 3600 900 604800 60
```

There are two numbers 60 in the first answer, and only one of them moves. The one *in front* of `IN SOA` is the clock: 53 seconds to go. The one at the end is a rule of the domain. **The resolver has written down "there is no such name", and it repeats that until the clock is at 0**, even if the record was made a second later. Nothing is broken. You can wait. Or whoever *runs* this resolver lets it forget the name, on the resolver itself: `rndc flushname nosuch.harbor.example` (with BIND). For a resolver that isn't yours, such as the one of your provider, there is only waiting. So make the record first, and open the page afterwards.

The other "no" looks different, and most people overlook it:

```text
laptop$ dig @192.0.2.53 web.harbor.example. TXT +noall +comments +answer +authority
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 15472
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1
;; AUTHORITY SECTION:
harbor.example.		60	IN	SOA	ns1.harbor.example. hostmaster.harbor.example. 2026120101 3600 900 604800 60
```

`NOERROR`, but `ANSWER: 0`. The name `web` exists. It just has no text. This is remembered in the same way. And now see what the short form makes of these two:

```text
laptop$ dig @192.0.2.53 nosuch.harbor.example. A +short
laptop$ dig @192.0.2.53 web.harbor.example. TXT +short
```

Nothing, twice. **`+short` is for reading an answer. When there is none, take it away again**, because then the interesting part is everything else.

<details class="check">
<summary>At 10:00:00 the resolver has noted a "no" for 60 seconds. At 10:00:20 you make the record, with a time to live of 5 seconds. When does it make sense to try again?</summary>
<p>At once, but at the domain's own server: is the record there, and is it right? Your resolver will say "no" until 10:01:00. The 5 seconds do not help here. They are about the <em>new</em> record, and nobody has fetched that yet. If it still fails at 10:01:10, it is not the memory.</p>
<p>And the lesson for next time: first make the record, then tell people about the name.</p>
</details>

### Level 9: An answer that is too large

DNS sends its question in a single UDP packet, and the answer comes in a single one, too. What if it doesn't fit? Then the server sends an empty answer with a note, and the client has to ask again over TCP. Nobody notices this, until somebody closes TCP port 53 "because DNS is UDP".

Let's build it. Over the years, a domain collects lines of text: every service wants one, as a proof that the domain is yours. We give Harbor twenty of them:

```text
dns$ for i in $(seq 20); do echo "@  IN TXT \"service$i-verification=$(echo $i | sha256sum | cut -c1-48)\""; done >> /run/netlab/named/harbor.zone; tail -n 2 /run/netlab/named/harbor.zone
@  IN TXT "service19-verification=a9742eb8ee320e006666aef25ae9aeed948247f3125c9caf"
@  IN TXT "service20-verification=5378796307535df3ec8d8b15a2e2dc5641419c3d3060cfe3"
$ sudo ./netlab.sh restart named
```

Now ask for the text, and with `+ignore` tell dig not to try again:

```text
laptop$ dig @192.0.2.53 harbor.example. TXT +ignore +noall +comments +answer
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 49149
;; flags: qr tc rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 1
```

There it is: `tc`, "truncated", cut off. And `ANSWER: 0`. If you overlook the `tc`, you believe that there is no text. Without `+ignore`, dig does it right:

```text
laptop$ dig @192.0.2.53 harbor.example. TXT +noall +comments +stats
;; Truncated, retrying in TCP mode.
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 21114
;; flags: qr rd ra; QUERY: 1, ANSWER: 21, AUTHORITY: 0, ADDITIONAL: 1
;; Query time: 32 msec
;; SERVER: 192.0.2.53#53(192.0.2.53) (TCP)
;; WHEN: Tue Dec 29 09:13:56 UTC 2026
;; MSG SIZE  rcvd: 1769
```

1,769 bytes, over TCP. Over UDP, dig allows at most 1,232 (`dig +qr` shows `udp: 1232` in the question), so that no packet has to be [cut on the way](/networking/ip/the-ip-packet/).

And now an eager colleague closes TCP port 53 in the firewall. Before you read on: what works now, and what does not?

```text
$ sudo ./netlab.sh run gw nft insert rule inet filter forward tcp dport 53 drop
laptop$ dig @192.0.2.53 web.harbor.example. +short
192.0.2.80

laptop$ dig @192.0.2.53 harbor.example. TXT +short +time=2 +tries=1
;; Connection to 192.0.2.53#53(192.0.2.53) for harbor.example. failed: timed out.
;; no servers could be reached
```

The web site works. Every small question works. Only the text is gone. And who reads the text of a domain? Mail servers: the rule for who may send mail is in there. So the first complaint is not "DNS is broken". It is about mail, and *which* complaint depends on whose door is closed:

- **On the way out of our office**, as here: our own mail server can no longer read the long texts of *others*. It can't check who may send in their name, so **mails to us** are put off ("try again later") or marked as suspicious.
- **In front of our own name server**: now nobody in the world can read *our* text, and it is **our mails** that are put off or distrusted, everywhere.

Three questions find it:

| Question | Healthy | Here |
| --- | --- | --- |
| `dig SMALL-NAME` | An answer | An answer |
| `dig +tcp SMALL-NAME` | The same answer | `timed out`: **TCP 53 is closed** |
| `dig +ignore LARGE-NAME` | `tc` | `tc`, so UDP works and says "ask again" |

If the second question works, and `dig +bufsize=4096 LARGE-NAME` gets no answer at all, not even a `tc`, then the pieces of a packet get lost on the way. (By itself, today's dig allows only 1232 bytes and doesn't notice this fault. A resolver that allows 4096 does, and so does the old dig of macOS.) Then have the large value in the resolver's settings made smaller.

The repair is a rule that allows *both* to port 53. The proof is the text again, with all of its 21 lines, and not just "the web site works". (In the lab: `sudo ./netlab.sh fix`.)

With [DNSSEC](/networking/services/trust-the-name/), answers become larger, because the signatures come along (`+dnssec` shows them). Then this fault hits many more names.

### Level 10: The records that nobody thinks of

You move a server to a new address. You change the `A` and the `AAAA`, the site is there, and you go home. What else has pointed to this machine? Ask for the whole family:

```text
laptop$ dig @192.0.2.103 harbor.example. MX +norecurse +noall +answer +additional
harbor.example.		300	IN	MX	10 mail.harbor.example.
mail.harbor.example.	300	IN	A	192.0.2.80
ns1.harbor.example.	300	IN	A	192.0.2.103

laptop$ dig @192.0.2.103 harbor.example. TXT +norecurse +noall +answer
harbor.example.		300	IN	TXT	"v=spf1 mx -all"

laptop$ dig @192.0.2.103 harbor.example. CAA +norecurse +noall +answer
harbor.example.		300	IN	CAA	0 issue "ca.example"
```

- **`MX`: where does our mail arrive?** At `mail`, and `mail` has an address of its own, 192.0.2.80. That is the machine you have just moved. Nobody changed this line. The number 10 is a rank: with several lines, the smallest is tried first.
- **`TXT` with `v=spf1`: who may send mail in our name?** `mx` means "the machines from the MX line", and `-all` means "nobody else". So if the server moves and the `MX` line does not, then our own mails come from an address that is not allowed, and [others refuse them](/networking/services/email/).
- **`CAA`: who may make certificates for us?** Only `ca.example`. If the new server gets its certificate from another authority, that one must refuse. This will hit you in three months, at the next renewal.

And then the other direction. When you switch a server *off*, look for the arrows that still point to it. An alias to a cloud service that you have cancelled is not only untidy. Somebody else can rent the same name there and then speak in your name. [Can you trust the name?](/networking/services/trust-the-name/) has the whole story.

**So write the family down before a move.** One line for each name and type, and the same list again afterwards:

```bash
dig @192.0.2.103 +norecurse +noall +answer \
  harbor.example. MX  harbor.example. TXT  harbor.example. CAA \
  mail.harbor.example. A  www.harbor.example. A  www.harbor.example. AAAA | sort > before.txt
```

With `diff before.txt after.txt` you see exactly what has changed, and also what has *not* changed and should have.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `NOERROR` and an answer | The name works | Is it the right address? Then look at the [connection](/networking/tools/curl/) |
| `NOERROR`, `ANSWER: 0` | The name exists, without this kind of record | Ask for another type. Has somebody forgotten `AAAA`? |
| `NXDOMAIN` | There is no such name | Typing mistake, missing record, domain expired |
| `SERVFAIL` | The server could not find out | `+cd`: does it work now? Then it is [DNSSEC](/networking/services/trust-the-name/). Otherwise ask the domain's own server |
| `tc` in the flags, or "retrying in TCP mode" | The answer was too large for UDP | Nothing, if the second try works. Otherwise TCP port 53 ([level 9](#level-9-an-answer-that-is-too-large)) |
| `REFUSED` | This server does not work for you | You are asking the wrong one |
| `timed out` | No way to the server | The same question with `+tcp`. An answer now means that only UDP port 53 is closed. No answer: firewall, `SERVER` address |
| `connection refused` | No name server on that machine | Is the service running? |
| The answer has the flag `aa` | It comes from the home of the name | You can rely on it |
| The seconds go down with each question | A stored copy | Wait that long, or ask the domain's own server |
| `SERVER:` is not the one you expected | VPN, DHCP or `/etc/resolv.conf` | `resolvectl status`, `scutil --dns` |

## What people get wrong

- **"DNS changes take 48 hours."** They take as long as the number of seconds that the **old** answer had. With 300 seconds, that is five minutes. The 48 hours come from the top levels, when you change the name servers themselves.
- **"I have cleared my cache, and it is still old."** You have cleared one of them. The browser has its own, your machine has one, your router, your provider.
- **"Ping shows the right address, so DNS is fine."** Fine for this machine, for this name, at this moment. And ping uses only one of the addresses.
- **"`dig +short` shows nothing, so the name does not exist."** Or the record has another type, or the server could not find out. Look at the verdict. (A dead server is not silent. It gives a line with `timed out`, and a script can take that for the address.)

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run <code>netlab.sh break resolver</code>. The laptop finds no names. Prove with two commands that the name servers in the world are fine.</summary>
<p><code>dig web.harbor.example</code> times out, and the first lines name the server: 192.168.10.53. <code>dig @192.168.10.1 web.harbor.example</code> gets an answer at once. So the laptop asks the wrong address. It stands in <code>/etc/resolv.conf</code>.</p>
<p><strong>Repair and proof:</strong> in the lab, <code>run laptop sh -c 'echo "nameserver 192.168.10.1" &gt; /etc/resolv.conf'</code>, then <code>netlab.sh check</code>. On a real machine, look at the first lines of the file before you change it. Often they say "generated by NetworkManager" or "systemd-resolved". Then your line is gone after the next start, and you have to tell the program instead: <a href="/networking/tools/nmcli/"><code>nmcli con mod NAME ipv4.dns 192.168.10.1</code></a>. And if the address came from the DHCP server, repair it there, for everybody.</p>
</details>

<details class="check">
<summary>Run <code>netlab.sh break wrong-record</code>. <code>curl -4 http://web.harbor.example/</code> fails. Where is the mistake, and how do you prove that it is not a stored copy?</summary>
<p><code>dig web.harbor.example</code> says 192.0.2.88. The domain's own server says the same: <code>dig @192.0.2.103 web.harbor.example</code>, with the flag <code>aa</code>. So the record itself is wrong. Waiting will not help. The <a href="/networking/services/dns-in-practice/">repair</a> is a line in the zone, a higher serial number, and a reload. (The IPv6 record is still right, and so many programs notice nothing.)</p>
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
<summary>After a move, the web site works for everybody. Two days later: "customers don't get our invoices any more." <code>dig harbor.example. TXT</code> says <code>v=spf1 mx -all</code>. How do these two fit together?</summary>
<p>The invoices are sent by the server that has moved. The rule allows only the machines behind the <code>MX</code> line, and that one still leads to the old address. So for the mail servers of the customers, the new machine is a stranger who uses your name, and <code>-all</code> asks them to refuse it. Correct the address of <code>mail</code>, wait until the old copy has run out, and send one invoice to yourself at another provider. Then look for <code>spf=pass</code> in its headers. That is the proof.</p>
</details>

<details class="check">
<summary><code>dig</code> finds the right address, and the browser goes to another one. Name three places to look.</summary>
<p><code>/etc/hosts</code>. The memory of the browser or of the machine, which <code>getent</code> or <code>dscacheutil</code> shows. And the browser's own encrypted DNS, which uses a server of its own and never asks yours.</p>
</details>
