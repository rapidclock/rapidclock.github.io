---
title: "DNS in practice"
description: Change an address without anyone noticing, find out who is telling you the wrong thing, and read the bytes of a real DNS answer.
level: Intermediate
time: 25 min
prereqs:
  - /networking/services/dns/
next:
  - /networking/services/email/
  - /networking/tools/dig/
---

## The problem

Tonight your website moves to a new server. You change one record, the new server is ready, and the old one is switched off at midnight. The next morning half of your customers see an error, and the other half see the new site. Your boss sees the new site on the laptop, and the error on the phone.

All of them asked for the same name. **Who still has the old answer, and how could you have known beforehand?**

## Building the idea

### Step 1: Count the notebooks

On the last page, the resolver kept notes. It is not the only one. Between your record and a user's eyes there may be five places that remember:

1. The **browser**, usually for up to a minute.
2. The **system**: systemd-resolved on Linux, mDNSResponder on macOS.
3. The **router** at home or in the office, which often passes questions on and keeps notes.
4. The **resolver** of the company or provider.
5. The authoritative servers themselves, when the second one has not yet copied the change from the first.

Each one takes over the TTL that it was given, minus the time that has already passed. That is why a chain of notebooks does not add up. No matter how many there are, an answer is never older than the original TTL.

Not quite all of them follow the rule. Some programs keep an address until they are restarted. Older Java programs are known for it, and so are connection pools that simply never look again.

### Step 2: Prepare a move

The rule follows from the TTL, and it is simple. Say your TTL is one day.

1. **More than a day before** the move, lower the TTL to 300 seconds. The old notes with the long TTL need up to a day to disappear.
2. **Make the move:** change the address. Within five minutes, everybody asks again.
3. **Keep the old server running** for a day. There are always some who do not follow the rule.
4. Raise the TTL again.

The mistake is always the same: lowering the TTL an hour before. It does not help. Those who asked in the morning have a note that is good until tomorrow, and they do not know that you have changed your mind.

### Step 3: Who is telling the wrong thing?

When someone gets a wrong address, ask in this order, from the source to the user:

1. The **authoritative server**: `dig @ns1.harbor.example web.harbor.example`. Is it wrong here? Then your record is wrong.
2. **Their resolver**: `dig @192.168.10.1 web.harbor.example`. Is it wrong only here? Then it is an old note. Its TTL tells you how long it will last.
3. **Their system**: `getent hosts web.harbor.example` on Linux, `dscacheutil -q host -a name web.harbor.example` on macOS. Is it wrong only here? The hosts file or the system's notes.
4. The **program**. Restart it.

You go from one to the next until the answer changes. The fault lies between the last right and the first wrong one.

### Step 4: The same name, two answers on purpose

Inside the office, `files.harbor.example` should lead to 192.168.20.5. From outside, the address means nothing. So many companies run two versions of their zone, one for the inside and one for the outside. This is called **split horizon**.

It is useful, and a rich source of confusion. "It works in the office and not from home" is often just this. A VPN has to change the resolver too, or the laptop will get the outside answer while it sits inside.

### Step 5: Is the answer real?

DNS over UDP is neither encrypted nor signed. Anyone on the way can read which names you look up, and can answer faster than the real server.

There are two different cures, for two different problems:

- **DNSSEC** signs the records. The resolver can check that they come from the owner of the zone and were not changed. It hides nothing. If a signature is out of date, resolvers refuse the answer with `SERVFAIL`, and the domain is gone for them.
- **DNS over TLS** and **DNS over HTTPS** encrypt the way between you and your resolver. Nobody in the café can read along. But the resolver itself sees everything.

For you as a network engineer, the second has a consequence. A browser with DNS over HTTPS does not ask your resolver any more. It may not know your inside names, and your filters do not see it.

### Step 6: What an answer looks like

A DNS message has 12 bytes at the front: a number by which the question and its answer find each other, some flags, and four counters. Then come the question and the records.

A name is written without dots, with the length before each part: `3www6harbor7example0`. If a name appears again, there is only a pointer to the first place. This saves room, and for a reason. An answer should fit in one UDP packet. If it does not, the server sets the flag "cut off", and the client asks again **over TCP**. A firewall that allows only UDP to port 53 breaks exactly the long answers.

## What people get wrong

- **"I lowered the TTL, so I can change now."** Only after the *old* TTL has passed.
- **"A short TTL is always better."** Every short-lived note costs questions and time. An hour is good for names that hardly change.
- **"I have cleared my cache, and it is still wrong."** You have cleared one of five.
- **"A CNAME can be used everywhere."** Not at the top of the zone. `harbor.example` itself needs SOA and NS records, and a CNAME allows nothing beside it.
- **"The name server order in the settings is a preference by quality."** The second is asked only if the first is silent. If the two know different names, you get different answers by chance.

## Try it yourself

{% include viz.html type="packet-bytes" packet="dns" title="A DNS question, byte by byte" %}

1. Find the letters of the name. What stands between the parts, where you would expect the dots?
2. Find the counters. How many questions are in the packet?

Then watch what happens when the answer comes from memory, and imagine that the address changes between the two conversations:

{% include viz.html type="message-ladder" group="dns" talk="dnscached" title="Who still has the old answer?" %}

## See it for real

Look at the resolver counting down. The same question twice, four seconds apart:

```text
laptop$ dig +noall +answer api.harbor.example
api.harbor.example.	60	IN	A	192.0.2.80
laptop$ dig +noall +answer api.harbor.example
api.harbor.example.	56	IN	A	192.0.2.80
```

And the rule for "no". The last number in the zone's SOA record is the time for which a *no such name* may be remembered:

```text
laptop$ dig +noall +answer SOA harbor.example
harbor.example.		59	IN	SOA	ns1.harbor.example. hostmaster.harbor.example. 2026120101 3600 900 604800 60
```

Now somebody makes a mistake in the zone (`break wrong-record`). The name leads to an address where nobody lives:

```text
laptop$ dig +short web.harbor.example
192.0.2.88
```

```text
laptop$ curl -4 -sS https://web.harbor.example/
curl: (7) Failed to connect to web.harbor.example port 443 after 3175 ms: Couldn't connect to server
```

DNS answers quickly and without any error. The answer is just wrong. `dig` alone does not reveal it. You have to know what the right address is, or ask the authoritative server and compare.

This fault has a trick to it, too. Without `-4`, the page opens. The name also has an IPv6 address, that one is right, and programs try IPv6 first. So somebody with IPv6 says "works fine for me", and somebody without it sees nothing. When people report different things about the same name, compare `A` and `AAAA`.

And this is what the other DNS fault of the lab looks like (`break dns-drop`), in which the office router can no longer pass questions on to the resolver on the internet:

```text
laptop$ dig web.harbor.example
;; Got answer:
;; ->>HEADER<<- opcode: QUERY, status: REFUSED, id: 64502
;; flags: qr rd ra; QUERY: 1, ANSWER: 0, AUTHORITY: 0, ADDITIONAL: 1

;; OPT PSEUDOSECTION:
```

```text
laptop$ curl -sS https://web.harbor.example/
curl: (6) Could not resolve host: web.harbor.example
```

`REFUSED` comes from the office router, which gave up on the way. A name of the office itself, `files.harbor.internal`, still works at the same time, because the router knows that one. The two faults are easy to tell apart. A wrong record gives you an address, and `curl` complains about the *connection*. A broken way to the resolver gives you no address, and `curl` complains about the *name*.

Two more questions that you will ask often. The way back from an address to a name, and a try to copy the whole zone:

```text
laptop$ dig +noall +answer -x 192.0.2.80
80.2.0.192.in-addr.arpa. 3600	IN	PTR	web.harbor.example.
```

```text
laptop$ dig @192.0.2.103 AXFR harbor.example
; Transfer failed.
```

The second *should* fail. A name server that gives its whole zone to anyone hands attackers a map of your network.

## Build it by hand

You will build a DNS client without any library: write the question byte by byte, and take a real answer apart. Then you will calculate what a move costs, with and without preparation. It is about 85 lines.

### Build 1: The question

```python
def write_name(name: str) -> bytes:
    """'web.harbor.example' becomes 3web6harbor7example0."""
    return b"".join(bytes([len(p)]) + p.encode() for p in name.split(".")) + b"\0"


def question(number: int, name: str, kind: str) -> bytes:
    code = next(c for c, t in TYPES.items() if t == kind)
    head = struct.pack("!HHHHHH", number, 0x0100, 1, 0, 0, 0)        # 0x0100: please do the whole search
    return head + write_name(name) + struct.pack("!HH", code, 1)
```

### Build 2: Names with pointers

```python
def read_name(packet: bytes, at: int) -> tuple[str, int]:
    """Names may point back to an earlier place in the packet, to save room."""
    parts, end = [], None
    while packet[at]:
        if packet[at] >= 0xC0:
            jump = struct.unpack("!H", packet[at:at + 2])[0] & 0x3FFF
            end = end or at + 2
            at = jump
        else:
            size = packet[at]
            parts.append(packet[at + 1:at + 1 + size].decode())
            at += 1 + size
    return ".".join(parts), end or at + 1
```

Two bits at the top of a length byte say: this is not a length but a place to jump to. A length can be at most 63, so the two bits are otherwise never used.

### Build 3: The answer

```python
def read_value(packet: bytes, at: int, kind: str, size: int) -> str:
    if kind == "A":
        return ".".join(map(str, packet[at:at + 4]))
    if kind in ("CNAME", "NS"):
        return read_name(packet, at)[0]
    if kind == "MX":
        return f"{struct.unpack('!H', packet[at:at + 2])[0]} {read_name(packet, at + 2)[0]}"
    return packet[at:at + size].hex()


def read(packet: bytes) -> dict:
    number, flags, questions, answers, *_ = struct.unpack("!HHHHHH", packet[:12])
    at, found = 12, []
    for _ in range(questions):
        name, at = read_name(packet, at)
        at += 4
    for _ in range(answers):
        name, at = read_name(packet, at)
        code, _, ttl, size = struct.unpack("!HHIH", packet[at:at + 10])
        kind = TYPES.get(code, str(code))
        found.append((name, ttl, kind, read_value(packet, at + 10, kind, size)))
        at += 10 + size
    return {"number": number, "status": RCODES.get(flags & 15, flags & 15), "own zone": bool(flags & 0x0400),
            "cut off": bool(flags & 0x0200), "answers": found}
```

### Build 4: Who is still wrong?

```python
def still_wrong(ttl: int, lowered_at: int | None, new_ttl: int, change_at: int, now: int, people: int = 1000) -> int:
    """People ask at evenly spread moments. How many still have the old address?"""
    wrong = 0
    for i in range(people):
        t, fetched, life = i * ttl / people, i * ttl / people, ttl
        while t <= now:                                              # each asks again when its note expires
            life = new_ttl if lowered_at is not None and t >= lowered_at else ttl
            fetched, t = t, t + life
        wrong += fetched < change_at
    return wrong
```

### Build 5: A real answer

```python
ANSWER = bytes.fromhex(
    "1234818000010002000000000377777706686172626f72076578616d706c6500000100"
    "01c00c000500010000012c000603776562c010c030000100010000012c0004c0000250")


    q = question(0x1234, "www.harbor.example", "A")
    print("question:", q.hex(" "))
    print("answer:")
    for key, value in read(ANSWER).items():
        print(f"  {key}: {value}")

    day = 86400
    print("\nan address changes at t=0. People out of 1,000 who still go to the old one:")
    print(f"{'':34}{'5 min':>8}{'1 hour':>8}{'12 hours':>10}")
    for label, lowered in (("TTL is a day, nothing prepared", None), ("lowered to 300 s an hour before", -3600), ("lowered to 300 s two days before", -2 * day)):
        start = 3 * day                                              # shift, so that all times are positive
        counts = [still_wrong(day, None if lowered is None else start + lowered, 300, start, start + t) for t in (300, 3600, 43200)]
        print(f"{label:34}{counts[0]:8}{counts[1]:8}{counts[2]:10}")
```

`ANSWER` is what the lab's resolver really sent, copied from the network.

### Check it

```text
question: 12 34 01 00 00 01 00 00 00 00 00 00 03 77 77 77 06 68 61 72 62 6f 72 07 65 78 61 6d 70 6c 65 00 00 01 00 01
answer:
  number: 4660
  status: NOERROR
  own zone: False
  cut off: False
  answers: [('www.harbor.example', 300, 'CNAME', 'web.harbor.example'), ('web.harbor.example', 300, 'A', '192.0.2.80')]

an address changes at t=0. People out of 1,000 who still go to the old one:
                                     5 min  1 hour  12 hours
TTL is a day, nothing prepared         996     958       499
lowered to 300 s an hour before        955     917       458
lowered to 300 s two days before         0       0         0
```

- The flag "own zone" is False. The answer comes from a resolver, not from the owner.
- Without preparation, half of the people still go to the wrong place after twelve hours.
- Lowering the TTL an hour before hardly helps. Two days before, it works.
- **Break it on purpose:** change the first byte of the pointer `c00c` in `ANSWER` to `c0ff`. The program tries to read a name beyond the end of the packet and fails. Bugs of this kind have crashed many real DNS programs, and pointers that point to themselves have hung others.

### Take it further

1. Follow a CNAME when the answer does not already contain the address.
2. Ask with a random number and accept only an answer with the same one. How many false answers would an attacker have to send to guess it? Why do resolvers also use a random port?
3. Write a tool that asks the authoritative server and three public resolvers for the same name every 30 seconds, and shows who has seen your change.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
to plan a change:
  old = the record's TTL
  day 0:            set the TTL to 300, leave the address
  day 0 + old:      change the address
  + 300 s:          nearly everybody has the new one
  + some days:      switch the old server off, raise the TTL

to find who is wrong:
  ask: authoritative server, resolver, system, program
  the fault is between the last right answer and the first wrong one
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import struct

TYPES = {1: "A", 2: "NS", 5: "CNAME", 6: "SOA", 15: "MX", 16: "TXT", 28: "AAAA"}
RCODES = {0: "NOERROR", 2: "SERVFAIL", 3: "NXDOMAIN", 5: "REFUSED"}


def write_name(name: str) -> bytes:
    """'web.harbor.example' becomes 3web6harbor7example0."""
    return b"".join(bytes([len(p)]) + p.encode() for p in name.split(".")) + b"\0"


def question(number: int, name: str, kind: str) -> bytes:
    code = next(c for c, t in TYPES.items() if t == kind)
    head = struct.pack("!HHHHHH", number, 0x0100, 1, 0, 0, 0)        # 0x0100: please do the whole search
    return head + write_name(name) + struct.pack("!HH", code, 1)


def read_name(packet: bytes, at: int) -> tuple[str, int]:
    """Names may point back to an earlier place in the packet, to save room."""
    parts, end = [], None
    while packet[at]:
        if packet[at] >= 0xC0:
            jump = struct.unpack("!H", packet[at:at + 2])[0] & 0x3FFF
            end = end or at + 2
            at = jump
        else:
            size = packet[at]
            parts.append(packet[at + 1:at + 1 + size].decode())
            at += 1 + size
    return ".".join(parts), end or at + 1


def read_value(packet: bytes, at: int, kind: str, size: int) -> str:
    if kind == "A":
        return ".".join(map(str, packet[at:at + 4]))
    if kind in ("CNAME", "NS"):
        return read_name(packet, at)[0]
    if kind == "MX":
        return f"{struct.unpack('!H', packet[at:at + 2])[0]} {read_name(packet, at + 2)[0]}"
    return packet[at:at + size].hex()


def read(packet: bytes) -> dict:
    number, flags, questions, answers, *_ = struct.unpack("!HHHHHH", packet[:12])
    at, found = 12, []
    for _ in range(questions):
        name, at = read_name(packet, at)
        at += 4
    for _ in range(answers):
        name, at = read_name(packet, at)
        code, _, ttl, size = struct.unpack("!HHIH", packet[at:at + 10])
        kind = TYPES.get(code, str(code))
        found.append((name, ttl, kind, read_value(packet, at + 10, kind, size)))
        at += 10 + size
    return {"number": number, "status": RCODES.get(flags & 15, flags & 15), "own zone": bool(flags & 0x0400),
            "cut off": bool(flags & 0x0200), "answers": found}


def still_wrong(ttl: int, lowered_at: int | None, new_ttl: int, change_at: int, now: int, people: int = 1000) -> int:
    """People ask at evenly spread moments. How many still have the old address?"""
    wrong = 0
    for i in range(people):
        t, fetched, life = i * ttl / people, i * ttl / people, ttl
        while t <= now:                                              # each asks again when its note expires
            life = new_ttl if lowered_at is not None and t >= lowered_at else ttl
            fetched, t = t, t + life
        wrong += fetched < change_at
    return wrong


ANSWER = bytes.fromhex(
    "1234818000010002000000000377777706686172626f72076578616d706c6500000100"
    "01c00c000500010000012c000603776562c010c030000100010000012c0004c0000250")


if __name__ == "__main__":
    q = question(0x1234, "www.harbor.example", "A")
    print("question:", q.hex(" "))
    print("answer:")
    for key, value in read(ANSWER).items():
        print(f"  {key}: {value}")

    day = 86400
    print("\nan address changes at t=0. People out of 1,000 who still go to the old one:")
    print(f"{'':34}{'5 min':>8}{'1 hour':>8}{'12 hours':>10}")
    for label, lowered in (("TTL is a day, nothing prepared", None), ("lowered to 300 s an hour before", -3600), ("lowered to 300 s two days before", -2 * day)):
        start = 3 * day                                              # shift, so that all times are positive
        counts = [still_wrong(day, None if lowered is None else start + lowered, 300, start, start + t) for t in (300, 3600, 43200)]
        print(f"{label:34}{counts[0]:8}{counts[1]:8}{counts[2]:10}")
```

</div>
</div>

To send your own questions, you need only these lines more:

```python
import socket
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.sendto(question(7, "example.com", "A"), ("1.1.1.1", 53))
print(read(s.recv(1232)))
```


## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| Some see the old site, others the new one | Notes with the old TTL | `dig` at their resolver, second column |
| Works in the office, not from home | Split horizon, or a private address in the public zone | Compare `dig @inside` and `dig @1.1.1.1` |
| Works with `dig`, not in the browser | DNS over HTTPS, or the browser's notes | The browser's settings for "secure DNS" |
| `SERVFAIL` from big resolvers, fine from small ones | Broken DNSSEC | `dig +cd` works? Then it is the signature |
| Only names with long answers fail | TCP port 53 is blocked | `dig +tcp NAME` |
| A program goes on using the old address for days | It looked it up once, at the start | Restart it; look for a cache setting |
| The name with a dot at the end works, and without it does not | The search list of `/etc/resolv.conf` | Read that file |

## Check yourself

<details class="check">
<summary>A record has a TTL of 86400. You want to move on Friday at 18:00. When is the latest moment to lower the TTL?</summary>
<p>Thursday at 18:00, and better a few hours earlier. Someone who asked one second before you lowered it keeps the old answer for a full day.</p>
</details>

<details class="check">
<summary>`dig @ns1.harbor.example web` gives .99, the new address. `dig web` gives .80 with a TTL of 140. What do you do?</summary>
<p>Wait for 140 seconds. The record is right, and the resolver's note runs out by then. If you may, you can clear the resolver's notes. There is nothing to repair.</p>
</details>

<details class="check">
<summary>After the move, the shop's program still writes to the old database, although every `dig` shows the new address. Why?</summary>
<p>It has looked up the name once and has kept the connection, or the address, ever since. DNS is not asked again until it opens a new connection, and some programs not even then. Restart it, and stop the old database so that such cases show themselves.</p>
</details>

<details class="check">
<summary>Users with a VPN reach intranet.harbor.example only by its address. What do you check?</summary>
<p>Which resolver their laptop asks. The name exists only in the inside version of the zone. The VPN has to set the company's resolver, at least for this domain. And the browser must not go its own way with DNS over HTTPS.</p>
</details>
