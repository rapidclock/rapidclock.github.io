---
title: "dig: What Did the Name Server Say?"
description: The browser says "server not found". Dig shows the whole answer of the name server, word for word. Learn to read every line, tell "does not exist" from "did not answer", and follow a name from the root to its home.
kind: tool
tool: dig
level: Beginner
time: 50 min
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

1. **The verdict. Read this first.** `NOERROR` means the server reported no error. Check the answer type and authority section too. `NXDOMAIN`: it does not. `SERVFAIL`: the server tried and failed. `REFUSED`: it does not want to answer you.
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

Somebody who knows has said: there is no such name. Look for a typing mistake, or for a record that was never made. The `SOA` line at the end says who is responsible, and this fresh negative answer can be cached for 60 seconds (see Level 8). If you create the record now, people who have just asked will not see it for another minute.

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

`+cd` asks the resolver to disable checking for this query. Success would point towards a validation problem. Here the failure persists. Check whether the upstream servers answer. Then walk the way yourself. Level 5 shows how, and here is its last part:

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
dig @192.0.2.53 web.harbor.example        what the lab resolver says
```

Now compare. If the domain's own server gives the new address, and yours the old one, a stored copy is one explanation. Check for other authoritative servers and different network views too. Look at the number of seconds: that is how long you have to wait. If the domain's own server still gives the old one, nobody has made the change, or it was made in the wrong place.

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

One thing about `+trace` surprises people. It does need your usual server, but only at the beginning: that is where it asks for the root servers, and for the address of each server that it meets. The first `Received … from` line shows it. So if your usual server is dead, `+trace` fails as well. In the lab, after `break resolver`:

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

The order is a clue. Applications may race addresses or use their own resolver. `resolvectl query NAME` shows it too, where systemd-resolved is running.

</div>
<div class="tab-panel" data-lang="macos" markdown="1">

```text
dscacheutil -q host -a name web.harbor.example
scutil --dns
```

The first queries the system. See [dscacheutil](/networking/tools/dscacheutil/) for a lookup exercise and guidance on stale answers. The second shows all the name servers that macOS knows. There can be several, for different domains, because a VPN often brings its own.

</div>
</div>

If `dig` and this command disagree, look into `/etc/hosts` first. It is embarrassing how often there is a line from last year in it.

### Level 7: Follow every link in a change

A colleague has moved `www`. Which record should have changed? Run these on the [Harbor laptop](/networking/foundations/the-lab/) with the network healthy. The final dot makes the name absolute. `192.0.2.103` holds the zone, while `192.0.2.53` looks answers up for clients.

```bash
dig @192.0.2.103 www.harbor.example. A +norecurse
dig @192.0.2.103 www.harbor.example. AAAA +norecurse
dig @192.0.2.53 www.harbor.example. A +noall +comments +answer +stats
dig @192.0.2.103 harbor.example. SOA +norecurse +multiline
```

1. Check the `SERVER` line. Then find `aa` in the first reply. It means the responding server claims authority for the question. `+norecurse` asks it to use what it already knows. Simply sending that switch cannot make a caching server authoritative.
2. Draw an arrow from `www` through its CNAME, an alias, to `web`. Follow the A record to `192.0.2.80` and the AAAA to `2001:db8:80::80`. Changing the A leaves IPv6 clients on the previous destination. Changing `web` affects clients using that name directly too. Give each arrow its own expiry time.
3. Compare the recursive answer. Match the owner, type and value of each record before comparing its remaining lifetime. `rd` asks for recursion and `ra` advertises that it is available. Neither flag tells you how recently the server contacted the authority.
4. In the SOA, find the serial, the zone's revision number. For a zone with several authoritative servers, compare that number **and the actual records** on each approved server. Different revisions during a rollout can explain alternating answers. Equal revisions with different data call for checking which copy or network view was published.

If only VPN users differ, record the resolver chosen for this suffix, the tunnel state and the application's result from Level 6. A company can deliberately serve different answers inside and outside. Keep private names inside the approved resolver set. Compare a known working name from the same zone too.

### Level 8: Put a time on a missing name

```bash
dig @192.0.2.53 nosuch.harbor.example. A +noall +comments +authority
dig @192.0.2.53 web.harbor.example. TXT +noall +comments +answer +authority
dig @192.0.2.53 web.harbor.example. A +noall +comments +answer
```

Read the first two verdicts against the recordings in Level 2. Both lack the data you asked for. `NXDOMAIN` says the name is absent. `NOERROR` with no answer and the zone's SOA here is a negative answer for that type, often called **NODATA**. The third query proves the distinction. An empty Answer with NS records pointing to another zone instead can be a referral. `+short` hides exactly the clues you need.

Repeat the first command five seconds later. Look at the TTL **before** `IN SOA` and the last number **inside** the SOA. The initial negative lifetime uses the smaller of the SOA record's TTL and its MINIMUM field. Harbor sets 300 and 60 respectively. A cached denial can show 42 seconds left while the final field still says 60. Resolver limits, refreshes and a switch of servers can change that countdown.

<details class="solution" markdown="1">
<summary>At 10:00:00 a resolver stores a fresh denial. At 10:00:20 the operator creates the record with a TTL of 5. When should you test again?</summary>

Check the authority immediately for the new value. Allow about 40 more seconds for this resolver's old denial, then ask it again around 10:01:00. The five seconds apply to the next **positive** copy. Rechecking a different resolver cannot tell you when this one will refresh. If it still fails, save the new status, SOA and server address before trying to clear anything.

</details>

### Level 9: Separate size, transport and validation

Ordinary DNS usually begins with a datagram. An extension called EDNS lets the client advertise how large a UDP reply it can accept. A server that cannot fit its reply can set `tc` for truncated. Dig normally tries again over TCP, which can hide the first result.

```bash
dig @192.0.2.53 www.harbor.example. A +bufsize=1232 +ignore +time=2 +tries=1
dig @192.0.2.53 www.harbor.example. A +tcp +time=2 +tries=1
dig @192.0.2.53 www.harbor.example. A +noedns +time=2 +tries=1
```

Harbor's small reply should fit. `1232` leaves room for a basic IPv6 header and UDP inside 1280 bytes. It cannot guarantee delivery. `+ignore` keeps a truncated UDP answer visible. Use this decision table when a larger **approved** query fails.

| Observation | Next comparison |
| --- | --- |
| UDP has `tc`, TCP succeeds | Repeat normally and check that fallback completes |
| UDP has `tc`, TCP times out | Check TCP port 53 policy, listener and return route between these endpoints |
| UDP times out, TCP succeeds | Compare a small UDP question and both ends' packet records. A timeout alone gives no size or cause |
| Only `+noedns` succeeds | Check resolver and middlebox support. Removing EDNS changes several things, including support for requesting DNSSEC data |

DNSSEC lets a validator check signed data against a chain of trust. Compare `dig @192.0.2.53 web.harbor.example. A +dnssec` with the ordinary query. The lab zone is unsigned. Asking for signatures sets the DO bit in an EDNS request. It cannot add signatures to an unsigned zone or make dig validate the answer.

For a signed service, `ad` is the resolver's claim that it authenticated the data. Rely on it only with a trusted validator and protected path to it. Absence can also mean unsigned data or a resolver that does no validation. When normal queries give `SERVFAIL` but `+cd` returns data, investigate the validator's clock, signature dates, parent DS record and child DNSKEY publication. Keep validation enabled for users. Compare the resolver's diagnostic log with the change time. See [how TLS checks a server](/networking/services/tls/) for what the browser still needs to verify.

### Level 10: Audit the records that are easy to forget

```bash
dig @192.0.2.103 harbor.example. MX +norecurse
dig @192.0.2.103 mail.harbor.example. A +norecurse
dig @192.0.2.103 harbor.example. TXT +norecurse
dig @192.0.2.103 harbor.example. CAA +norecurse
```

Find the mail destination with preference 10. Lower numbers are preferred. Follow its name to the address. Now read the TXT policy `v=spf1 mx -all`. A receiver checking this domain's envelope sender can accept addresses of its mail exchangers under this rule. Other sources fail SPF. Moving the mail host can therefore change **outbound** authorization too. SPF alone says little about the visible From header.

Find the `issue` entry naming `ca.example`. CAA limits which authorities may issue certificates under the applicable policy. It does not revoke existing certificates. Before a change, record the approved senders and issuer. Afterwards compare the published values, test delivery with an approved mailbox and verify the certificate actually served. Escalate an unexplained change with the resolver, UTC time, serial and previous values intact.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `NOERROR` and an answer | The name works | Is it the right address? Then look at the [connection](/networking/tools/curl/) |
| `NOERROR`, `ANSWER: 0` | The name exists, without this kind of record | Ask for another type. Has somebody forgotten `AAAA`? |
| `NXDOMAIN` | There is no such name | Typing mistake, missing record, domain expired |
| `SERVFAIL` | The server could not find out | `+cd`: does it work now? Investigate validation if so. Also check the authority |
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
<p>An AAAA record. Check the authority section for a negative answer, then ask for A separately to see whether IPv4 works. For this customer there is no address that they can use, unless their provider translates.</p>
</details>

<details class="check">
<summary>Your server says 192.0.2.80 with 12 seconds left. The domain's own server says 192.0.2.90. What will you see in half a minute, and why?</summary>
<p>Expect 192.0.2.90 once the copy expires if the resolver can refresh and the authorities agree. Check the actual answer and TTL.</p>
</details>

<details class="check">
<summary><code>dig</code> finds the right address, and the browser goes to another one. Name three places to look.</summary>
<p><code>/etc/hosts</code>. The memory of the browser or of the machine, which <code>getent</code> or <code>dscacheutil</code> shows. And the browser's own encrypted DNS, which uses a server of its own and never asks yours.</p>
</details>
