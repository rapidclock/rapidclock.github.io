---
title: "DNS"
description: Nobody keeps the list of all names, and still every name is found in the blink of an eye. Follow one question from server to server, and see why an old answer is sometimes the problem.
level: Beginner
time: 30 min
prereqs:
  - /networking/transport/ports-and-udp/
next:
  - /networking/services/dns-in-practice/
  - /networking/tools/dig/
papers:
  - mockapetris-1988
---

## The problem

People remember names, and packets need addresses. So somewhere there must be a list: `www.harbor.example` is `192.0.2.80`.

In 1983 this was a real file, `HOSTS.TXT`. It was kept at one institute, and every machine on the internet copied it at night. With a few hundred machines, that was fine. Today there are over 350 million registered domains, and each of them has many names that change every minute. No single machine could hold this list, no organisation could look after it, and nobody would trust the one that did.

**How do you build a list that nobody has, in which everybody finds everything?**

## Building the idea

### Step 1: Read the name from the right

A name is a path. `www.harbor.example` means: in `example`, there is `harbor`, and in that there is `www`. You read it from right to left, from the large to the small, as with a postal address.

And the responsibility is divided at the dots. One organisation looks after `example`. It does not know what is in `harbor.example`. It only knows **who does**. And the people at harbor know everything about their own names, and nothing about others.

So nobody has the list. Each has a small piece of it, called a **zone**, and knows whom to ask about the pieces below.

### Step 2: Three questions to the answer

At the top is the **root**. Its servers know only one thing: who is responsible for `com`, `org`, `example` and about 1,400 others. Their addresses hardly ever change, so every resolver in the world has them built in.

Now look for `www.harbor.example`:

1. Ask the **root**. "I don't know, but `example` is looked after by 192.0.2.102."
2. Ask **192.0.2.102**. "I don't know, but `harbor.example` is looked after by 192.0.2.103."
3. Ask **192.0.2.103**. "It is 192.0.2.80."

An answer of the kind "ask over there" is a **referral**. A server that gives a real answer about its own zone is called **authoritative** for it.

### Step 3: Someone does the running for you

Your laptop does not do this itself. It asks one server, "please find out for me", and waits. This server is the **resolver**. It belongs to your company or your provider, or it is a public one such as 1.1.1.1 or 8.8.8.8. It goes from server to server and brings you the finished answer.

So two very different kinds of machine are both called "DNS server":

- The **resolver** knows nothing itself, and finds out everything.
- The **authoritative server** knows its own zone and nothing else.

Keep them apart in your head. When something does not work, the first question is which of the two is to blame.

### Step 4: Remember it

If each click asked the root, the root would be on its knees in a second. So the resolver writes down every answer. How long it may keep it is decided by the owner of the name, in seconds, with every record: the **TTL**, time to live. (It has nothing to do with the TTL of IP packets.)

And the resolver keeps the referrals as well. If you look for `mail.harbor.example` a minute later, it goes straight to harbor's server. So nearly all questions are answered from memory, or with a single step.

### Step 5: The price of memory

harbor moves its website to a new address and changes the record. Who sees it?

Everybody whose resolver has no note. All the others still get the old address, **until their note expires**. There is no way to call the notes back. This is the famous "DNS propagation, please wait 48 hours". Nothing propagates. Old notes run out, that is all.

This is why you lower the TTL *before* a change. The [next page](/networking/services/dns-in-practice/) shows how.

It is also remembered when a name does **not** exist. If you look up a new name before you create it, you will be told for some more minutes that there is no such name.

### Step 6: Several kinds of answers

A name can have different records:

| Kind | Meaning | Example |
| --- | --- | --- |
| **A** | IPv4 address | 192.0.2.80 |
| **AAAA** | IPv6 address | 2001:db8:80::80 |
| **CNAME** | "This is only another name for…" | www is web |
| **MX** | Who takes mail for this domain | 10 mail.harbor.example |
| **NS** | Who is responsible for this zone | ns1.harbor.example |
| **TXT** | Any text; often proof of ownership, and rules against spam | v=spf1 mx -all |
| **PTR** | The other way round: from an address to a name | web.harbor.example |
| **SOA** | Facts about the zone itself | serial number, how long "no" is remembered |

### Step 7: Where your computer looks first

Before the resolver is asked, your system looks into a small file, `/etc/hosts`. What is written there wins. And many systems keep notes of their own, as browsers do. So the same name can have five different answers on one table: browser, system, hosts file, resolver, authoritative server.

That is the reason why `dig` can be right while the browser is wrong. They do not ask the same one.

## What people get wrong

- **"DNS has to propagate."** Nobody sends the change around. The old notes have to run out.
- **"My DNS server is 8.8.8.8, so I'll change my records there."** That is a resolver. Your records are at your authoritative server.
- **"The site does not open, so it is DNS."** Check: if `dig` gives the right address, DNS has done its job.
- **"NXDOMAIN and no answer are the same."** NXDOMAIN is a clear and final no: this name does not exist. A timeout means that you could not even ask.
- **"The second name server is used if the first does not know the name."** Only if the first *does not reply*. A "no" is an answer.

## Try it yourself

{% include viz.html type="message-ladder" group="dns" title="Looking for a name" %}

1. In the first conversation, count the questions that the laptop asks, and those that the resolver asks.
2. In the second, who is not needed any more?
3. A neighbouring name: which of the steps is skipped, and why?
4. A name that does not exist: how long will this answer be remembered, and who decided that?

## See it for real

Ask for the name with [dig](/networking/tools/dig/), and again three seconds later:

```text
laptop$ dig www.harbor.example
;; ANSWER SECTION:
www.harbor.example.	300	IN	CNAME	web.harbor.example.
web.harbor.example.	300	IN	A	192.0.2.80

;; Query time: 301 msec
;; SERVER: 192.168.10.1#53(192.168.10.1) (UDP)

laptop$ dig www.harbor.example
;; ANSWER SECTION:
www.harbor.example.	297	IN	CNAME	web.harbor.example.
web.harbor.example.	297	IN	A	192.0.2.80

;; Query time: 12 msec
;; SERVER: 192.168.10.1#53(192.168.10.1) (UDP)
```

(Only the lines that matter here. The [dig page](/networking/tools/dig/) explains all the others.) The first line of the answer says that www is only another name (CNAME) for web, and the second gives web's address. Look at the second number: 300, and then 297. The resolver is counting down its note. 301 ms the first time and 12 ms the second is the difference between searching and remembering. (This lab runs on a slow emulated machine. On a normal one, it is more like 30 and 1.)

What did the resolver do in those 301 ms? Here is its own network traffic, without the side questions it asks to prepare for later:

```text
dns$ tcpdump -t -n -i any udp port 53
IP 192.0.2.53.55721 > 192.0.2.101.53: 54291% [1au] NS? example. (48)
IP 192.0.2.101.53 > 192.0.2.53.55721: 54291- 0/1/2 (107)
IP 192.0.2.53.53853 > 192.0.2.102.53: 59702% [1au] NS? harbor.example. (55)
IP 192.0.2.102.53 > 192.0.2.53.53853: 59702- 0/1/2 (105)
IP 192.0.2.53.35458 > 192.0.2.103.53: 11907% [1au] A? www.harbor.example. (59)
IP 192.0.2.103.53 > 192.0.2.53.35458: 11907*- 2/1/2 CNAME web.harbor.example., A 192.0.2.80 (143)
```

The root (.101) is asked only about `example`, and the registry (.102) only about `harbor.example`. Only harbor's own server (.103) hears the full name. Good resolvers tell each server no more than it needs to know.

Root, registry, harbor: the three steps. You can take them yourself. `+trace` does what the resolver does, and shows each stage:

```text
laptop$ dig +trace +nodnssec www.harbor.example
.			86400	IN	NS	a.root.example.
;; Received 99 bytes from 192.0.2.53#53(192.0.2.53) in 222 ms

example.		86400	IN	NS	a.nic.example.
;; Received 125 bytes from 192.0.2.101#53(a.root.example) in 33 ms

harbor.example.		86400	IN	NS	ns1.harbor.example.
;; Received 109 bytes from 192.0.2.102#53(a.nic.example) in 32 ms

www.harbor.example.	300	IN	CNAME	web.harbor.example.
web.harbor.example.	300	IN	A	192.0.2.80
harbor.example.		300	IN	NS	ns1.harbor.example.
;; Received 143 bytes from 192.0.2.103#53(ns1.harbor.example) in 35 ms
```

A name that does not exist:

```text
laptop$ dig nosuch.harbor.example
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN, id: 19711
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1
```

And one that exists, but without what you asked for. web's mail name has no IPv6 address:

```text
laptop$ dig AAAA mail.harbor.example
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 25558
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1
```

NXDOMAIN and NOERROR with `ANSWER: 0` are two different messages. The first says "there is no such name", and the second "the name exists, but not this kind of record".

## Build it by hand

You will build three servers that each know a little, and a resolver that finds everything and remembers it. It is about 90 lines.

### Build 1: A record

```python
@dataclass
class Record:
    name: str
    kind: str
    ttl: int
    value: str
```

### Build 2: A server that knows one zone

```python
class Server:
    """Knows one zone, and where the zones below it are kept."""

    def __init__(self, zone: str, records: list[Record]) -> None:
        self.zone, self.records = zone, records

    def ask(self, name: str, kind: str) -> tuple[str, list[Record]]:
        for r in self.records:                                       # is it below a cut?
            if r.kind == "NS" and r.name != self.zone and (name == r.name or name.endswith("." + r.name)):
                glue = [g for g in self.records if g.name == r.value and g.kind == "A"]
                return "referral", [r, *glue]
        here = [r for r in self.records if r.name == name]
        found = [r for r in here if r.kind in (kind, "CNAME")]
        if found:
            return "answer", found
        return ("no data" if here else "no such name"), [r for r in self.records if r.kind == "SOA"]
```

There are four possible replies: *ask over there*, *here it is*, *the name exists but not this*, and *there is no such name*.

When it refers you, it also sends the address of the other server along (`glue`). It has to. The server for `harbor.example` is called `ns1.harbor.example`, and to find *its* address you would have to ask itself.

### Build 3: Notes with an end

```python
class Cache:
    def __init__(self) -> None:
        self.notes: dict[tuple[str, str], tuple[int, str, list[Record]]] = {}

    def put(self, name: str, kind: str, status: str, records: list[Record], now: int) -> None:
        self.notes[name, kind] = (now + min((r.ttl for r in records), default=60), status, records)

    def get(self, name: str, kind: str, now: int) -> tuple[str, list[Record]] | None:
        until, status, records = self.notes.get((name, kind), (0, "", []))
        return (status, records) if now < until else None
```

Even a "no" is written down.

### Build 4: The resolver

```python
class Resolver:
    def __init__(self, servers: dict[str, Server], root: str) -> None:
        self.servers, self.root, self.cache = servers, root, Cache()
        self.asked: list[str] = []

    def nearest(self, name: str, now: int) -> str:
        """The lowest server on the way to this name that I still remember."""
        parts = name.split(".")
        for i in range(len(parts)):
            zone = ".".join(parts[i:])
            known = self.cache.get(zone, "NS", now)
            if known:
                return known[1][1].value
        return self.root

    def lookup(self, name: str, kind: str = "A", now: int = 0) -> tuple[str, list[Record]]:
        known = self.cache.get(name, kind, now)
        if not known:
            known = self.search(name, kind, now)
            self.cache.put(name, kind, *known, now)
        status, records = known
        if status == "answer" and records[0].kind == "CNAME" and kind != "CNAME":
            more = self.lookup(records[0].value, kind, now)          # another name for something else
            return more[0], records + more[1]
        return status, records

    def search(self, name: str, kind: str, now: int) -> tuple[str, list[Record]]:
        address = self.nearest(name, now)
        while True:
            server = self.servers[address]
            self.asked.append(server.zone or "root")
            status, records = server.ask(name, kind)
            if status != "referral":
                return status, records
            self.cache.put(records[0].name, "NS", status, records, now)
            address = records[1].value                               # go and ask there
```

`nearest` is the clever part. It looks for the lowest place on the way that is still remembered, and starts there.

### Build 5: Our small world

```python
def build() -> Resolver:
    root = Server("", [Record("example", "NS", 86400, "a.nic.example"), Record("a.nic.example", "A", 86400, "192.0.2.102")])
    example = Server("example", [Record("harbor.example", "NS", 86400, "ns1.harbor.example"), Record("ns1.harbor.example", "A", 86400, "192.0.2.103")])
    harbor = Server("harbor.example", [
        Record("harbor.example", "SOA", 60, "ns1 hostmaster 2026120101"), Record("harbor.example", "MX", 300, "10 mail.harbor.example"),
        Record("web.harbor.example", "A", 300, "192.0.2.80"), Record("www.harbor.example", "CNAME", 300, "web.harbor.example"),
        Record("api.harbor.example", "A", 60, "192.0.2.80")])
    return Resolver({"192.0.2.101": root, "192.0.2.102": example, "192.0.2.103": harbor}, "192.0.2.101")
```

### Check it

```text
t=  0  www.harbor.example     A   web.harbor.example > 192.0.2.80  asked: root, example, harbor.example, harbor.example
t= 10  www.harbor.example     A   web.harbor.example > 192.0.2.80  asked: nobody
t= 20  api.harbor.example     A   192.0.2.80                       asked: harbor.example
t=100  api.harbor.example     A   192.0.2.80                       asked: harbor.example
t=100  nosuch.harbor.example  A   no such name                     asked: harbor.example
t=110  nosuch.harbor.example  A   no such name                     asked: nobody
t=110  web.harbor.example     MX  no data                          asked: harbor.example

at t=120 web moves to 192.0.2.99
t=130  the resolver says 192.0.2.80
t=290  the resolver says 192.0.2.80
t=310  the resolver says 192.0.2.99
```

- The first question goes through all levels. The second asks nobody.
- `api` has a TTL of 60. At t=100 the note has expired and it is asked for again, but only at harbor's own server.
- After the move, the resolver gives the old address for almost three minutes, with a clear conscience.
- **Break it on purpose:** let `nearest` always return `self.root`. Everything still works, and the root is asked for every single name. Multiply that by all people on earth.

### Take it further

1. Give each zone two servers, and let one of them not answer. The resolver should try the other one.
2. Let the resolver check that a server gives answers only about its own zone. Why is it dangerous if it believes everything? (Look up *cache poisoning*.)
3. Large resolvers fetch a popular name again shortly *before* its note runs out. Add that, and measure how many questions have to wait.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
lookup(name, kind):
  if I have a note that is still valid: return it          (a "no" counts too)
  server = the lowest one on the way to this name that I remember, or the root
  repeat:
    ask the server
    if it says "ask over there": remember that; server = that one
    else: stop
  remember the answer for as long as its TTL says
  if it is only another name: look that one up as well
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass


@dataclass
class Record:
    name: str
    kind: str
    ttl: int
    value: str


class Server:
    """Knows one zone, and where the zones below it are kept."""

    def __init__(self, zone: str, records: list[Record]) -> None:
        self.zone, self.records = zone, records

    def ask(self, name: str, kind: str) -> tuple[str, list[Record]]:
        for r in self.records:                                       # is it below a cut?
            if r.kind == "NS" and r.name != self.zone and (name == r.name or name.endswith("." + r.name)):
                glue = [g for g in self.records if g.name == r.value and g.kind == "A"]
                return "referral", [r, *glue]
        here = [r for r in self.records if r.name == name]
        found = [r for r in here if r.kind in (kind, "CNAME")]
        if found:
            return "answer", found
        return ("no data" if here else "no such name"), [r for r in self.records if r.kind == "SOA"]


class Cache:
    def __init__(self) -> None:
        self.notes: dict[tuple[str, str], tuple[int, str, list[Record]]] = {}

    def put(self, name: str, kind: str, status: str, records: list[Record], now: int) -> None:
        self.notes[name, kind] = (now + min((r.ttl for r in records), default=60), status, records)

    def get(self, name: str, kind: str, now: int) -> tuple[str, list[Record]] | None:
        until, status, records = self.notes.get((name, kind), (0, "", []))
        return (status, records) if now < until else None


class Resolver:
    def __init__(self, servers: dict[str, Server], root: str) -> None:
        self.servers, self.root, self.cache = servers, root, Cache()
        self.asked: list[str] = []

    def nearest(self, name: str, now: int) -> str:
        """The lowest server on the way to this name that I still remember."""
        parts = name.split(".")
        for i in range(len(parts)):
            zone = ".".join(parts[i:])
            known = self.cache.get(zone, "NS", now)
            if known:
                return known[1][1].value
        return self.root

    def lookup(self, name: str, kind: str = "A", now: int = 0) -> tuple[str, list[Record]]:
        known = self.cache.get(name, kind, now)
        if not known:
            known = self.search(name, kind, now)
            self.cache.put(name, kind, *known, now)
        status, records = known
        if status == "answer" and records[0].kind == "CNAME" and kind != "CNAME":
            more = self.lookup(records[0].value, kind, now)          # another name for something else
            return more[0], records + more[1]
        return status, records

    def search(self, name: str, kind: str, now: int) -> tuple[str, list[Record]]:
        address = self.nearest(name, now)
        while True:
            server = self.servers[address]
            self.asked.append(server.zone or "root")
            status, records = server.ask(name, kind)
            if status != "referral":
                return status, records
            self.cache.put(records[0].name, "NS", status, records, now)
            address = records[1].value                               # go and ask there


def build() -> Resolver:
    root = Server("", [Record("example", "NS", 86400, "a.nic.example"), Record("a.nic.example", "A", 86400, "192.0.2.102")])
    example = Server("example", [Record("harbor.example", "NS", 86400, "ns1.harbor.example"), Record("ns1.harbor.example", "A", 86400, "192.0.2.103")])
    harbor = Server("harbor.example", [
        Record("harbor.example", "SOA", 60, "ns1 hostmaster 2026120101"), Record("harbor.example", "MX", 300, "10 mail.harbor.example"),
        Record("web.harbor.example", "A", 300, "192.0.2.80"), Record("www.harbor.example", "CNAME", 300, "web.harbor.example"),
        Record("api.harbor.example", "A", 60, "192.0.2.80")])
    return Resolver({"192.0.2.101": root, "192.0.2.102": example, "192.0.2.103": harbor}, "192.0.2.101")


if __name__ == "__main__":
    resolver = build()
    for now, name, kind in ((0, "www.harbor.example", "A"), (10, "www.harbor.example", "A"), (20, "api.harbor.example", "A"),
                            (100, "api.harbor.example", "A"), (100, "nosuch.harbor.example", "A"), (110, "nosuch.harbor.example", "A"),
                            (110, "web.harbor.example", "MX")):
        resolver.asked.clear()
        status, records = resolver.lookup(name, kind, now)
        values = " > ".join(r.value for r in records) if status == "answer" else status
        print(f"t={now:3}  {name:22} {kind:3} {values:32} asked: {', '.join(resolver.asked) or 'nobody'}")

    harbor = resolver.servers["192.0.2.103"]
    harbor.records[2] = Record("web.harbor.example", "A", 300, "192.0.2.99")
    print("\nat t=120 web moves to 192.0.2.99")
    for now in (130, 290, 310):
        print(f"t={now}  the resolver says", resolver.lookup("web.harbor.example", "A", now)[1][0].value)
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| `NXDOMAIN` | A typing mistake, or the record was never created | `dig` at the authoritative server directly |
| `SERVFAIL` | The resolver tried and failed: a server down, or a broken signature (DNSSEC) | `dig +trace`, and `dig +cd` |
| A timeout | Your resolver cannot be reached | `dig @1.1.1.1`: does another one work? |
| Some people see the old address | Their notes have not expired | Compare TTLs: `dig @resolver` against `dig @authoritative` |
| `dig` is right, and the program is wrong | Hosts file, the system's cache, or the program's own | `getent hosts NAME`, and see [the next page](/networking/services/dns-in-practice/) |
| Every page takes some seconds to start | The first name server is dead, the second one works | `cat /etc/resolv.conf`, ask each of them |

## The paper behind this

{% include paper.html id="mockapetris-1988" %}

## Check yourself

<details class="check">
<summary>You create new.harbor.example. A colleague had tried to open it five minutes before, and still cannot. You can. Why?</summary>
<p>Their resolver has remembered the "no such name". How long is set in the zone's SOA record, 60 seconds here, but often an hour. Your resolver had no such note. Waiting helps, or asking another resolver.</p>
</details>

<details class="check">
<summary>What is the difference between the server that you enter in your laptop's settings, and the one that you enter at your domain's registrar?</summary>
<p>In the laptop you enter a resolver, which looks for anything on your behalf. At the registrar you enter the authoritative servers, which know your zone. The registrar puts them into the zone above, so that others find them.</p>
</details>

<details class="check">
<summary>All root servers fail for one hour. What do you notice?</summary>
<p>Almost nothing. Resolvers remember who is responsible for com, org and so on for two days. Only names in a rarely used top-level domain that nobody has asked for lately would fail.</p>
</details>

<details class="check">
<summary>`ping 192.0.2.80` works, and `ping web.harbor.example` says "Temporary failure in name resolution". Where do you look?</summary>
<p>The network works, and names do not. Look at which resolver is set, and whether it answers: `dig web.harbor.example`, and `dig @192.0.2.53 web.harbor.example`. The message means that nobody replied, and not that the name is unknown.</p>
</details>
