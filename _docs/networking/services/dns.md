---
title: "DNS"
description: Nobody keeps the list of all names, and still every name is found in the blink of an eye. Follow one question from server to server, and see why an old answer is sometimes the problem.
level: Beginner
time: 50 min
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

Between your laptop and the resolver, there is usually a third machine that knows even less: the **forwarder**. It is the small router at home or in the office. The laptop asks it, and it passes the question on to the real resolver and remembers the answer. Look at the name server in your own settings: if it is an address like 192.168.1.1, it is a forwarder. Mostly it also knows a few names of its own, such as the printer's, which nobody outside has ever heard of.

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
- **"The second name server is used if the first does not know the name."** Only if the first *does not reply*, or replies that it has failed or refuses (`SERVFAIL`, `REFUSED`). "There is no such name" is an answer, and with it the search is over.

## Try it yourself

{% include viz.html type="message-ladder" group="dns" title="Looking for a name" %}

1. In the first conversation, count the questions that the laptop asks, and those that the resolver asks.
2. In the second, who is not needed any more?
3. A neighbouring name: which of the steps is skipped, and why?
4. A name that does not exist: how long will this answer be remembered, and who decided that?

## See it for real

### Searching, and remembering

In [the lab](/networking/foundations/the-lab/), let all servers forget what they know. Then ask for a name with [dig](/networking/tools/dig/), and again some seconds later:

```text
$ sudo ./netlab.sh restart named
$ sudo ./netlab.sh restart dnsmasq
laptop$ dig www.harbor.example +noall +answer +stats
www.harbor.example.	300	IN	CNAME	web.harbor.example.
web.harbor.example.	300	IN	A	192.0.2.80
;; Query time: 293 msec
;; SERVER: 192.168.10.1#53(192.168.10.1) (UDP)
laptop$ dig www.harbor.example +noall +answer +stats
www.harbor.example.	296	IN	CNAME	web.harbor.example.
web.harbor.example.	296	IN	A	192.0.2.80
;; Query time: 9 msec
;; SERVER: 192.168.10.1#53(192.168.10.1) (UDP)
```

(`+noall +answer +stats` shows only the answer and the last lines, and two of those are left out here. The [dig page](/networking/tools/dig/) explains everything else.) The first line of the answer says that www is only another name (CNAME) for web, and the second gives web's address. Look at the second number: 300, and then 296. The note is counting down. 293 ms the first time and 9 ms the second is the difference between searching and remembering. (This lab runs on a slow emulated machine. On a normal one, it is more like 30 and 1.)

What did the resolver do in those 293 ms? All of the lab's name servers run on one machine and talk over its inner interface, `lo`. This is what `tcpdump` has recorded there. (To see it yourself, start it first, then restart both servers once more, and only then ask. As long as the answer is in the notes, `tcpdump` sees nothing.) The resolver also asks some side questions to prepare for later. They are left out:

```text
dns$ tcpdump -t -n -i lo udp port 53
IP 192.0.2.53.49748 > 192.0.2.101.53: 19439% [1au] NS? example. (48)
IP 192.0.2.101.53 > 192.0.2.53.49748: 19439- 0/1/2 (107)
IP 192.0.2.53.44101 > 192.0.2.102.53: 28622% [1au] NS? harbor.example. (55)
IP 192.0.2.102.53 > 192.0.2.53.44101: 28622- 0/1/2 (105)
IP 192.0.2.53.37768 > 192.0.2.103.53: 7977% [1au] A? www.harbor.example. (59)
IP 192.0.2.103.53 > 192.0.2.53.37768: 7977*- 2/1/2 CNAME web.harbor.example., A 192.0.2.80 (143)
```

How to read the lines:

- `19439%` is the number by which a question and its answer find each other. The sign behind it is a flag that you can ignore here.
- `NS? example.` is the question: who is responsible for `example`?
- In an answer, `*` means "I am responsible for this myself", and `-` means "I do not search for others".
- `0/1/2` counts the records: no answer, one hint who is responsible, and two extras (one of them is that server's address). That is what a **referral** looks like. `2/1/2` with a `*` is a real answer.

The root (.101) is asked only about `example`, and the registry (.102) only about `harbor.example`. Only harbor's own server (.103) hears the full name. Good resolvers tell each server no more than it needs to know. (In the picture above and in the program below, every server hears the full name. That was the custom for decades, and it is still allowed. The way from server to server is the same.)

Root, registry, harbor: the three steps. You can take them yourself. `+trace` does what the resolver does, and shows each stage:

```text
laptop$ dig +trace +nodnssec www.harbor.example
.			86393	IN	NS	a.root.example.
;; Received 99 bytes from 192.168.10.1#53(192.168.10.1) in 38 ms

example.		86400	IN	NS	a.nic.example.
;; Received 125 bytes from 192.0.2.101#53(a.root.example) in 35 ms

harbor.example.		86400	IN	NS	ns1.harbor.example.
;; Received 109 bytes from 192.0.2.102#53(a.nic.example) in 28 ms

www.harbor.example.	300	IN	CNAME	web.harbor.example.
web.harbor.example.	300	IN	A	192.0.2.80
harbor.example.		300	IN	NS	ns1.harbor.example.
;; Received 143 bytes from 192.0.2.103#53(ns1.harbor.example) in 29 ms
```

### Three kinds of servers, one question

Ask each of the three stations directly. `@` names the server:

```text
laptop$ dig @192.168.10.1 web.harbor.example
;; flags: qr rd ra; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1
web.harbor.example.	289	IN	A	192.0.2.80
;; Query time: 7 msec
laptop$ dig @192.0.2.53 web.harbor.example
;; flags: qr rd ra; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1
web.harbor.example.	288	IN	A	192.0.2.80
;; Query time: 31 msec
laptop$ dig @192.0.2.103 web.harbor.example
;; flags: qr aa rd; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1
web.harbor.example.	300	IN	A	192.0.2.80
;; Query time: 31 msec
```

(Again, only the lines that matter.) The address is the same in all three. What tells them apart is the flags and the TTL:

- The **authoritative** server has the flag `aa`, *authoritative answer*, and always the full 300 seconds. It does not have `ra`, *recursion available*: it searches for nobody. Ask it for a name that is not its own, and it says `REFUSED`.
- The **resolver** has `ra` and no `aa`, and its TTL is a note that counts down.
- The **forwarder** looks the same as the resolver. You recognise it by its address, and by the names that only it knows:

```text
laptop$ dig @192.168.10.1 files.harbor.internal
;; flags: qr aa rd ra; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1
files.harbor.internal.	0	IN	A	192.168.20.5
laptop$ dig @192.0.2.53 files.harbor.internal
;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN, id: 63271
```

### Two ways to say no

A name that does not exist, and a name that exists, but without what you asked for (the mail name has no IPv6 address):

```text
laptop$ dig nosuch.harbor.example
;; ->>HEADER<<- opcode: QUERY, status: NXDOMAIN, id: 37494
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1
;; AUTHORITY SECTION:
harbor.example.		60	IN	SOA	ns1.harbor.example. hostmaster.harbor.example. 2026120101 3600 900 604800 60
laptop$ dig AAAA mail.harbor.example
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 64207
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1
;; AUTHORITY SECTION:
harbor.example.		60	IN	SOA	ns1.harbor.example. hostmaster.harbor.example. 2026120101 3600 900 604800 60
```

NXDOMAIN and NOERROR with `ANSWER: 0` are two different messages. The first says "there is no such name", and the second "the name exists, but not this kind of record". With both comes the zone's SOA record. Its last number is how long this "no" may be remembered: 60 seconds.

### A whole domain disappears: find it, repair it, prove it

harbor's name server has moved to a new machine and then back again. Somebody has forgotten to tell the registry, and there, the wrong address is still written:

```text
dns$ sed -i 's/192.0.2.103/192.0.2.104/' /run/netlab/named/example.zone
$ sudo ./netlab.sh restart named
$ sudo ./netlab.sh restart dnsmasq
laptop$ dig web.harbor.example
;; communications error to 192.168.10.1#53: timed out
;; communications error to 192.168.10.1#53: timed out
;; ->>HEADER<<- opcode: QUERY, status: SERVFAIL, id: 57169
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 1
;; Query time: 52 msec
laptop$ ping -c 1 web.harbor.example
ping: web.harbor.example: Temporary failure in name resolution
```

Neither yes nor no, but **SERVFAIL**: "I have tried, and could not find out." No name under harbor.example can be found, so the website, the mail and everything else are gone at once. But every machine of harbor is running. Who is to blame?

**Is it my resolver?** Ask it for something else in the same corner of the world:

```text
laptop$ dig nic.example SOA
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 650
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 1, ADDITIONAL: 1
```

That works. (`ANSWER: 0` is no fault here: this name has no such record. What counts is `NOERROR`. The resolver has asked root and registry and got a proper reply, and it is not `SERVFAIL`.) **Is it harbor's own server?** Ask it directly:

```text
laptop$ dig @192.0.2.103 web.harbor.example
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 50655
;; flags: qr aa rd; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1
web.harbor.example.	300	IN	A	192.0.2.80
```

It is healthy as well. So the fault is on the way from one to the other, and `+trace` walks this way:

```text
laptop$ dig +trace +nodnssec web.harbor.example
.			86376	IN	NS	a.root.example.
;; Received 99 bytes from 192.168.10.1#53(192.168.10.1) in 39 ms

example.		86400	IN	NS	a.nic.example.
;; Received 125 bytes from 192.0.2.101#53(a.root.example) in 28 ms

harbor.example.		86400	IN	NS	ns1.harbor.example.
couldn't get address for 'ns1.harbor.example': failure
dig: couldn't get address for 'ns1.harbor.example': no more
```

Root, registry, and then the end. (The last two lines come from `dig` itself. With `+trace` it wants to ask ns1 directly, and looks up its address in the usual way, over your resolver. That fails for the same reason as everything else.) The registry says that ns1.harbor.example is responsible, and nobody can be reached there. Which address does it give for ns1?

```text
laptop$ dig @192.0.2.102 web.harbor.example
;; AUTHORITY SECTION:
harbor.example.		86400	IN	NS	ns1.harbor.example.
;; ADDITIONAL SECTION:
ns1.harbor.example.	86400	IN	A	192.0.2.104
```

There it is: **.104**, and the server is at .103. A pointer from above that leads to nobody is called a *lame delegation*.

**Repair it.** This record is not in harbor's own zone. It is one level higher, and harbor cannot change it there itself. In real life, you log in at your **registrar**, where you once bought the name, and correct the address of the name server ("glue record" or "host record" in most menus). The registrar passes it on. In the lab, you are the registry too:

```text
dns$ sed -i 's/192.0.2.104/192.0.2.103/' /run/netlab/named/example.zone
$ sudo ./netlab.sh restart named
laptop$ dig web.harbor.example
;; ->>HEADER<<- opcode: QUERY, status: NOERROR, id: 37969
;; flags: qr rd ra; QUERY: 1, ANSWER: 1, AUTHORITY: 0, ADDITIONAL: 1
web.harbor.example.	300	IN	A	192.0.2.80
```

**It is proven**, for this resolver. In real life, others still have the wrong address in their notes. The TTL of this record is 86,400 seconds, and the registry has set it and not you. So keep a server running at the old address for some days when you move a name server.

### Five seconds, every time: find it, repair it, prove it

"Our internet is slow." Every page takes five seconds to begin, and then it is as fast as always. Build this case. The file server gets a rule that throws questions about names away, and the laptop has this machine first on its list:

```text
files$ nft add table inet mute
files$ nft add chain inet mute in '{ type filter hook input priority 0; }'
files$ nft add rule inet mute in udp dport 53 drop
laptop$ cp /etc/resolv.conf /tmp/resolv.old
laptop$ (echo 'nameserver 192.168.20.5'; cat /tmp/resolv.old) > /etc/resolv.conf
```

curl can say how long the name took, and how long everything took:

```text
laptop$ for i in 1 2 3; do curl -4 -s -o /dev/null -w '%{time_namelookup} %{time_total}\n' http://web.harbor.example/; done
5.048137 5.119907
5.054001 5.126012
5.040039 5.110203
```

**Read the numbers.** The page itself takes 0.07 seconds. The name takes 5.05, and it does so *every* time. Real slowness varies. A number that is this round and this constant is a **waiting time that somebody has written into a program**. Here it is the system's own: ask the first name server on the list, wait five seconds, ask the second one. The system does not remember that the first one was silent, so every lookup pays again.

(It is not always five. If the machine of the first name server is switched off altogether, it is about three: nobody answers the ARP question for it, and after three seconds the system is told so. With two silent ones on a list of three it is eight, because Linux gives the second one only three seconds. So do not search for the number five. Search for a number that is **always the same**.)

**Find it.** Ask each server on the list by itself:

```text
laptop$ cat /etc/resolv.conf
nameserver 192.168.20.5
nameserver 192.168.10.1
search harbor.internal
laptop$ for s in 192.168.20.5 192.168.10.1; do echo "$s: $(dig +short +tries=1 +time=2 @$s web.harbor.example | tail -n 1)"; done
192.168.20.5: ;; no servers could be reached
192.168.10.1: 192.0.2.80
```

**Repair it and prove it.** Take the silent one off the list:

```text
laptop$ cat /tmp/resolv.old > /etc/resolv.conf
laptop$ curl -4 -s -o /dev/null -w '%{time_namelookup} %{time_total}\n' http://web.harbor.example/
0.047703 0.117595
```

On a machine that gets its list from [DHCP](/networking/services/dhcp/), correct it on the DHCP server, because the file is written again and again. And one more measurement. What if the first server is not silent, but *refuses*, because the machine runs and no name server is on it? Take the rule away with `files$ nft delete table inet mute`, put 192.168.20.5 into the first line again, and measure once more: the name takes 0.045 seconds. A clear "no" costs nothing. Silence costs five seconds.

## Build it by hand

You will build three servers that each know a little, and a resolver that finds everything and remembers it. It is about 90 lines.

### Build 1: A record

```python
from dataclasses import dataclass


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
            if known and known[0] == "referral":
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

### Build 6: Use it

```python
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

Put the six pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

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

Try each one before you open the solutions. The results to expect are in brackets.

1. Give a zone two servers, and let one of them not answer. The resolver should try the other one. (With one silent server, the answer comes one waiting time later. With both silent, it is SERVFAIL, as in the lab.)
2. Let the resolver check that a server gives answers only about its own zone. Why is it dangerous if it believes everything? (harbor's server could add "and by the way, bank.example is 198.51.100.66", and everybody who uses this resolver would be sent there. This is called *cache poisoning*. The check throws the second record away and keeps the first.)
3. Large resolvers fetch a popular name again shortly *before* its note runs out. Add that, and measure how many questions have to wait. (With one question every ten seconds and a TTL of 300, 280 of 8,631 questions a day find no note. If a question in the last tenth of a note's life fetches it again, it is 16.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import random


class PatientResolver(Resolver):
    """1. A zone may have several servers, and some of them may be silent.
    `silent` holds the addresses that do not answer."""

    def __init__(self, *args, silent=()) -> None:
        super().__init__(*args)
        self.silent, self.waited = set(silent), 0

    def search(self, name: str, kind: str, now: int):
        known = [self.nearest(name, now)]
        while known:
            address = known.pop(0)
            if address in self.silent:
                self.waited += 1                # a second lost, then the next
                continue
            server = self.servers[address]
            self.asked.append(server.zone or "root")
            status, records = server.ask(name, kind)
            if status != "referral":
                return status, records
            self.cache.put(records[0].name, "NS", status, records, now)
            known = [r.value for r in records if r.kind == "A"]
        return "servfail", []                   # nobody is left to ask


class TwoServers(Server):
    """A registry that names every server of a zone, and not only the first."""

    def ask(self, name: str, kind: str):
        status, records = super().ask(name, kind)
        if status != "referral":
            return status, records
        cut = records[0].name
        ns = [r for r in self.records if r.kind == "NS" and r.name == cut]
        names = {r.value for r in ns}
        glue = [r for r in self.records if r.kind == "A" and r.name in names]
        return "referral", ns + glue


def in_its_zone(zone: str, name: str) -> bool:
    """2. May a server for `zone` say anything about `name`?"""
    return not zone or name == zone or name.endswith("." + zone)


class CarefulResolver(Resolver):
    def search(self, name: str, kind: str, now: int):
        status, records = super().search(name, kind, now)
        zone = self.asked[-1]
        zone = "" if zone == "root" else zone
        believed = [r for r in records if in_its_zone(zone, r.name)]
        for r in records:
            if r not in believed:
                print(f"  thrown away: {zone} says {r.name} is {r.value}")
        return status, believed


class EagerResolver(Resolver):
    """3. A question in the last tenth of a note's life is answered from the
    note, and the note is fetched again meanwhile."""

    def lookup(self, name: str, kind: str = "A", now: int = 0):
        until, _, records = self.cache.notes.get((name, kind), (0, "", []))
        answer = super().lookup(name, kind, now)
        if now < until and until - now <= records[0].ttl / 10:
            fresh = self.search(name, kind, now)
            self.cache.put(name, kind, *fresh, now)
        return answer


def waiting(resolver: Resolver, hours: int = 24) -> tuple[int, int]:
    """One question about every 10 seconds. How many find no note?"""
    rng, now, late, count = random.Random(1), 0.0, 0, 0
    while now < hours * 3600:
        late += not resolver.cache.get("web.harbor.example", "A", int(now))
        resolver.lookup("web.harbor.example", "A", int(now))
        count += 1
        now += rng.expovariate(1 / 10)
    return late, count


world = build()
harbor = world.servers["192.0.2.103"]
registry = TwoServers("example", world.servers["192.0.2.102"].records + [
    Record("harbor.example", "NS", 86400, "ns2.harbor.example"),
    Record("ns2.harbor.example", "A", 86400, "192.0.2.113")])
servers = world.servers | {"192.0.2.102": registry, "192.0.2.113": harbor}
for silent in ([], ["192.0.2.103"], ["192.0.2.103", "192.0.2.113"]):
    r = PatientResolver(servers, "192.0.2.101", silent=silent)
    status, records = r.lookup("web.harbor.example")
    print("1. silent:", silent or "nobody", "->", status,
          [x.value for x in records], "waited", r.waited, "times")

print("2.")
evil = Server("harbor.example", [
    Record("web.harbor.example", "A", 300, "192.0.2.80"),
    Record("bank.example", "A", 86400, "198.51.100.66")])
evil.ask = lambda name, kind: ("answer", evil.records)
careful = CarefulResolver(world.servers | {"192.0.2.103": evil}, world.root)
print("  kept:", [r.name for r in careful.lookup("web.harbor.example")[1]])

print("3. questions that had to wait: %d of %d" % waiting(build()))
eager = EagerResolver(build().servers, "192.0.2.101")
print("   with fetching early: %d of %d" % waiting(eager))
```

</details>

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
            if known and known[0] == "referral":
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

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| `NXDOMAIN` | A typing mistake, or the record was never created | `dig` at the authoritative server directly. If it says the same, [create the record](/networking/services/dns-in-practice/) |
| `SERVFAIL` | The resolver tried and failed: a server is down, the pointer from above is wrong, or a signature is broken (DNSSEC) | `dig +trace` shows where the way ends. If `dig +cd` works, it is the signature. Repair it at the owner of that zone: [here is how](/networking/services/trust-the-name/) |
| A timeout | Your resolver cannot be reached | `dig @1.1.1.1`: does another one work? Then enter that one for now, and look for yours |
| `REFUSED` | You have asked a server that does not work for you | Look at the line `SERVER`. An authoritative server refuses names of others. Ask your resolver |
| Some people see the old address | Their notes have not expired | Compare TTLs: `dig @resolver` against `dig @authoritative`. Wait, or clear the notes that you can reach |
| `dig` is right, and the program is wrong | Hosts file, the system's cache, or the program's own | `getent ahosts NAME`, and see [the next page](/networking/services/dns-in-practice/) |
| Every page takes some seconds to start | The first name server is dead, the second one works | `cat /etc/resolv.conf`, ask each of them, and [take the dead one out](#five-seconds-every-time-find-it-repair-it-prove-it) |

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
<summary><code>ping 192.0.2.80</code> works, and <code>ping web.harbor.example</code> says "Temporary failure in name resolution". Where do you look?</summary>
<p>The network works, and names do not. Look at which resolver is set, and whether it answers: <code>dig web.harbor.example</code>, and <code>dig @192.0.2.53 web.harbor.example</code>. The message means that nobody could say yes or no: either nothing came back, or a server reported that it had failed (<code>SERVFAIL</code> or <code>REFUSED</code>). It does not mean that the name is unknown. Then it would be "Name or service not known".</p>
</details>
