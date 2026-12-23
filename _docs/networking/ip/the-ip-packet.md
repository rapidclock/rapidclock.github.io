---
title: "The IP Packet: TTL, Size and Fragments"
description: Twenty bytes carry a packet around the world. Two of its fields cause most of the strange faults, the one that counts down and the one that is too big. Find out why "small things work, large things hang".
level: Intermediate
time: 30 min
prereqs:
  - /networking/ip/addresses-and-subnets/
next:
  - /networking/ip/routing/
  - /networking/ip/icmp/
---

## The problem

You connect to a server over a VPN. Logging in works. `ls` in a small folder works. `ls` in a big folder prints nothing and hangs for ever. The website of the same server shows a title and never finishes loading. Ping works perfectly.

No firewall in the world blocks "big folders". Yet this is a common fault, it has one cause, and it is invisible if you do not know about it.

An IP packet has to cross cables that were built by people who never spoke to each other. Each cable has its own limit on size, and no machine knows the whole route. **How does a packet cope with a path that nobody knows, and what happens when it does not fit?**

## Building the idea

### Step 1: The header

In front of the data are 20 bytes. You need to know six of the fields.

| Field | What for |
| --- | --- |
| Source, destination | Where from, where to. Four bytes each |
| **TTL** | How many more routers this packet may pass |
| **Total length** | The size, header included |
| **Protocol** | What is inside: 1 ICMP, 6 TCP, 17 UDP |
| **Identification, flags, offset** | For cutting packets into pieces |
| Header checksum | Whether the header is damaged. Not the data |

There is nothing about the route. The packet does not know its way.

### Step 2: A packet must die

Two routers disagree. Each believes that the other one is the way to 192.0.2.80. A packet arrives, and they pass it back and forth, 50,000 times a second, for ever. The next packet joins it.

So every packet carries a counter, the **TTL**, time to live. In spite of the name it does not count time. It counts hops. The sender sets it to 64 (Linux, macOS) or 128 (Windows), each router takes off one, and the router that reaches zero throws the packet away and reports it to the sender.

This also gives you a little gift. A reply that arrives with `ttl=61` started at 64, so it has passed three routers. One with 117 comes from a Windows machine eleven hops away.

### Step 3: Every cable has a limit

Each network has a largest size for what a frame may carry, the **MTU**. On Ethernet it is 1,500 bytes, and that has to hold the IP header, the next header and the data.

Not every path is Ethernet. A tunnel wraps each packet in another header, and that takes room. A WireGuard VPN has an MTU of 1,420. Some DSL lines have 1,492. So a packet of 1,500 bytes sets out, and somewhere in the middle there is a cable that takes only 1,400. What now?

### Step 4: First answer, cut it up

The router can cut the packet into pieces, called **fragments**. Each piece gets its own IP header with the same identification number, and an **offset** that says where it belongs. All but the last carry the flag "more to come".

```text
1500 bytes:  id 31732  [ 1480 bytes of data                          ]

becomes      id 31732  [ data 0 to 1375 ]  offset 0, more to come       1396 bytes
             id 31732  [ data 1376 to 1479 ]  offset 1376, last            124 bytes
```

Why 1,376 and not 1,380, which would just fit? The offset field counts in steps of eight bytes, and 1,376 is the largest multiple of eight that fits.

Only the final receiver puts the pieces together, not the next router, because the pieces may take different routes.

It works, and it is a bad idea. If one piece is lost, everything is lost, and all the pieces have to be sent again. The later pieces carry no port numbers, so firewalls cannot judge them and often throw them away. And it costs routers a lot of work.

### Step 5: Second answer, ask for smaller packets

Better, let the sender send packets that fit. But it does not know the path. So it tries.

It sets a flag, **DF**, "don't fragment". A router that cannot pass on such a packet throws it away and sends back an ICMP message: *too big, my next cable takes 1,400*. The sender writes that down for this destination and continues with 1,400. This is **path MTU discovery**. All TCP traffic of today works like this, and IPv6 has nothing else: its routers never cut.

### Step 6: When the message does not come back

Now put a firewall on the path whose owner once read that "ICMP is dangerous", and blocks all of it.

The big packet arrives at the narrow cable. The router throws it away and sends the message. The firewall eats the message. The sender hears nothing. It takes the packet for lost and sends it again, just as big. And again.

Look at what works and what does not:

- Connecting works. Those packets are 60 bytes long.
- Ping works, 84 bytes.
- Logging in works. A prompt is small.
- The first answer that fills a whole packet disappears, every time.

That is the VPN from the beginning of this page. It is called an **MTU black hole**. **"Small things work, large things hang" means MTU until proven otherwise.**

There are two repairs. The right one is to let the ICMP message through. The practical one is on the router with the narrow cable: it changes a number in passing TCP connections, so that both ends promise to send smaller pieces from the start. That is **MSS clamping**, and nearly every VPN and DSL router does it.

## What people get wrong

- **"TTL is a time in seconds."** It counts routers.
- **"IP makes sure that the packet arrives."** The checksum covers only the header, and a damaged packet is dropped. IP repairs nothing.
- **"Blocking all ICMP makes a network safer."** It makes it break in ways that are hard to find. See Step 6.
- **"If ping works, the network is fine."** An ordinary ping is tiny. Send a big one too.
- **"The MTU is a property of my computer."** Of each cable. The smallest one on the path decides, and it may be far away.

## Try it yourself

{% include viz.html type="packet-walk" to="web" what="big" fault="mtu" title="A full-size packet meets a narrow cable" %}

1. Play it. A full-size ping meets a link with an MTU of 1,400. Who sends the error message?
2. Set **Fault** to **Smaller link, and ICMP is blocked**. Compare what the laptop hears.
3. With the same fault, set **What** to **a ping**, a small one. It arrives. This is why the fault is hard to find.
4. Set What to **a ping with a small TTL**, take the fault away, and move the TTL from 1 to 4. Watch who answers.

## See it for real

An ordinary network first. 1,472 bytes of data, plus 8 for ICMP and 20 for IP, make exactly 1,500. `-M do` sets the "don't fragment" flag.

```text
laptop$ ping -c 2 -M do -s 1472 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1472(1500) bytes of data.
1480 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=25.7 ms
1480 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=24.7 ms
```

```text
laptop$ ping -c 1 -M do -s 1473 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1473(1501) bytes of data.
ping: local error: message too long, mtu=1500
```

One byte more, and the laptop refuses by itself: its own cable takes no more than 1,500.

Now one cable between the two providers is reduced to 1,400:

```text
laptop$ ping -c 2 -M do -s 1472 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1472(1500) bytes of data.
From 203.0.113.1 icmp_seq=1 Frag needed and DF set (mtu = 1400)
ping: local error: message too long, mtu=1400
```

The first packet travelled to 203.0.113.1, and that router said no, with the exact number. The second never left: the laptop had learned. You can see its note, and that it forgets after ten minutes:

```text
laptop$ ip route get 192.0.2.80
192.0.2.80 via 192.168.10.1 dev eth0 src 192.168.10.20 uid 0
    cache expires 597sec mtu 1400
```

`tracepath` does the search for you and shows where the narrow place is:

```text
laptop$ tracepath -n 192.0.2.80
 1?: [LOCALHOST]                      pmtu 1500
 1:  192.168.10.1                                          2.517ms
 1:  192.168.10.1                                          0.524ms
 2:  203.0.113.1                                           5.458ms
 3:  203.0.113.1                                           6.261ms pmtu 1400
 3:  198.51.100.2                                         24.348ms
 4:  192.0.2.80                                           24.895ms reached
     Resume: pmtu 1400 hops 4 back 4
```

And if fragmenting is allowed? One ping of 1,500 bytes, as web receives it:

```text
web$ tcpdump -t -n -v -i eth0 icmp
IP (tos 0x0, ttl 61, id 31732, offset 0, flags [+], proto ICMP (1), length 1396)
    203.0.113.2 > 192.0.2.80: ICMP echo request, id 10787, seq 1, length 1376
IP (tos 0x0, ttl 61, id 31732, offset 1376, flags [none], proto ICMP (1), length 124)
    203.0.113.2 > 192.0.2.80: ip-proto-1
```

The same `id` twice, `flags [+]` for "more to come", and `offset 1376`. The second piece is only called `ip-proto-1`, because without the ICMP header tcpdump cannot tell more about it. Neither can a firewall.

## Build it by hand

You will write fragmentation, reassembly and the search for the path's MTU. It is about 85 lines, and its numbers are the same as in the recording above.

### Build 1: The fields that matter

```python
@dataclass(frozen=True)
class Packet:
    ident: int                    # the same for all pieces of one packet
    offset: int                   # where this piece belongs, in bytes
    length: int                   # bytes of data in this piece
    more: bool = False            # more pieces follow
    dont_fragment: bool = False
    ttl: int = 64


HEADER = 20
```

### Build 2: Cut

```python
def fragment(packet: Packet, mtu: int) -> list[Packet]:
    """Cut a packet into pieces that fit. Every piece but the last is a multiple of 8."""
    room = (mtu - HEADER) // 8 * 8
    pieces = []
    for start in range(0, packet.length, room):
        size = min(room, packet.length - start)
        last = start + size == packet.length and not packet.more
        pieces.append(replace(packet, offset=packet.offset + start, length=size, more=not last))
    return pieces
```

`// 8 * 8` rounds down to a multiple of eight. A piece can be cut again further on, so offsets are added to the one that is already there.

### Build 3: Put together

```python
def reassemble(pieces: list[Packet]) -> int | None:
    """The receiver's job. Return the whole length, or None if a piece is missing."""
    have = 0
    for p in sorted(pieces, key=lambda p: p.offset):
        if p.offset != have:
            return None
        have += p.length
        if not p.more:
            return have
    return None
```

If there is a gap, there is no packet. A real kernel waits up to 30 seconds for the missing piece, and then gives up on all of them.

### Build 4: Travel along a path

```python
def travel(packet: Packet, links: list[int], silent: set[int] = frozenset()) -> tuple[str, object]:
    """Send a packet over links with these MTUs. `silent` routers send no error messages."""
    arrived = [packet]
    for hop, mtu in enumerate(links):
        onward = []
        for p in arrived:
            if hop and p.ttl <= 1:
                return "time exceeded", hop
            p = replace(p, ttl=p.ttl - 1) if hop else p
            if p.length + HEADER <= mtu:
                onward.append(p)
            elif p.dont_fragment:
                return ("silence", hop) if hop in silent else ("too big", mtu)
            else:
                onward += fragment(p, mtu)
        arrived = onward
    return "arrived", arrived
```

### Build 5: Discover the limit

```python
def discover(links: list[int], silent: set[int] = frozenset()) -> int | None:
    """Find the largest packet that fits, the way a sending machine does."""
    size = links[0]
    while True:
        result, detail = travel(Packet(1, 0, size - HEADER, dont_fragment=True), links, silent)
        print(f"    a packet of {size}: {result}" + (f", the limit is {detail}" if result == "too big" else ""))
        if result == "arrived":
            return size
        if result == "silence":
            return None
        size = detail
```

This is the whole of path MTU discovery. It rests entirely on somebody telling the truth: `return None` is the black hole.

### Build 6: Four situations

```python
path = [1500, 1500, 1400, 1500]
result, pieces = travel(Packet(7, 0, 1480), path)
print(f"1500 bytes over {path}: {result} in {len(pieces)} pieces")
for p in pieces:
    print(f"    id {p.ident}, offset {p.offset:4}, {p.length + HEADER:4} bytes, more={p.more}, ttl {p.ttl}")
print("  put together:", reassemble(pieces), "bytes;  one piece lost:", reassemble(pieces[1:]))

print("with 'do not fragment':")
print("  largest packet:", discover(path))
print("the same, but router 2 may not send error messages:")
print("  largest packet:", discover(path, silent={2}))
print("a TTL of 2 on this path:", travel(Packet(8, 0, 56, ttl=2), path))
```

### Check it

```text
1500 bytes over [1500, 1500, 1400, 1500]: arrived in 2 pieces
    id 7, offset    0, 1396 bytes, more=True, ttl 61
    id 7, offset 1376,  124 bytes, more=False, ttl 61
  put together: 1480 bytes;  one piece lost: None
with 'do not fragment':
    a packet of 1500: too big, the limit is 1400
    a packet of 1400: arrived
  largest packet: 1400
the same, but router 2 may not send error messages:
    a packet of 1500: silence
  largest packet: None
a TTL of 2 on this path: ('time exceeded', 2)
```

- Two pieces of 1,396 and 124 bytes, offset 1,376, as in the recording.
- With one piece lost, nothing is left.
- The last search ends after a single try. The sender cannot tell "too big" from "lost".
- **Break it on purpose:** remove `// 8 * 8`. The first piece now has 1,400 bytes and an offset for the second of 1,380. Our toy receiver is happy. A real header stores 1,380 / 8 = 172.5, which it cannot.

### Take it further

1. Make `discover` survive silence: if it hears nothing, try 1,280, then something in between. This is what modern TCP does, and it is called packetisation layer path MTU discovery.
2. Add a VPN: a link that puts 80 bytes in front of every packet before it goes over a cable of 1,500. Which MTU should the tunnel announce?
3. Send 1,000 packets of three pieces over a path that loses 1% of all pieces. How many packets survive? Compare with whole packets.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
router, for each packet:
  ttl = ttl - 1; if it is 0: drop it, tell the sender "time exceeded"
  if the packet fits the next cable: send it
  else if "don't fragment" is set: drop it, tell the sender "too big, limit is N"
  else: cut it into pieces, each a multiple of 8 bytes, and send them

sender:
  send with "don't fragment"
  on "too big, limit is N": remember N for this destination, send smaller pieces
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass, replace


@dataclass(frozen=True)
class Packet:
    ident: int                    # the same for all pieces of one packet
    offset: int                   # where this piece belongs, in bytes
    length: int                   # bytes of data in this piece
    more: bool = False            # more pieces follow
    dont_fragment: bool = False
    ttl: int = 64


HEADER = 20


def fragment(packet: Packet, mtu: int) -> list[Packet]:
    """Cut a packet into pieces that fit. Every piece but the last is a multiple of 8."""
    room = (mtu - HEADER) // 8 * 8
    pieces = []
    for start in range(0, packet.length, room):
        size = min(room, packet.length - start)
        last = start + size == packet.length and not packet.more
        pieces.append(replace(packet, offset=packet.offset + start, length=size, more=not last))
    return pieces


def reassemble(pieces: list[Packet]) -> int | None:
    """The receiver's job. Return the whole length, or None if a piece is missing."""
    have = 0
    for p in sorted(pieces, key=lambda p: p.offset):
        if p.offset != have:
            return None
        have += p.length
        if not p.more:
            return have
    return None


def travel(packet: Packet, links: list[int], silent: set[int] = frozenset()) -> tuple[str, object]:
    """Send a packet over links with these MTUs. `silent` routers send no error messages."""
    arrived = [packet]
    for hop, mtu in enumerate(links):
        onward = []
        for p in arrived:
            if hop and p.ttl <= 1:
                return "time exceeded", hop
            p = replace(p, ttl=p.ttl - 1) if hop else p
            if p.length + HEADER <= mtu:
                onward.append(p)
            elif p.dont_fragment:
                return ("silence", hop) if hop in silent else ("too big", mtu)
            else:
                onward += fragment(p, mtu)
        arrived = onward
    return "arrived", arrived


def discover(links: list[int], silent: set[int] = frozenset()) -> int | None:
    """Find the largest packet that fits, the way a sending machine does."""
    size = links[0]
    while True:
        result, detail = travel(Packet(1, 0, size - HEADER, dont_fragment=True), links, silent)
        print(f"    a packet of {size}: {result}" + (f", the limit is {detail}" if result == "too big" else ""))
        if result == "arrived":
            return size
        if result == "silence":
            return None
        size = detail


if __name__ == "__main__":
    path = [1500, 1500, 1400, 1500]
    result, pieces = travel(Packet(7, 0, 1480), path)
    print(f"1500 bytes over {path}: {result} in {len(pieces)} pieces")
    for p in pieces:
        print(f"    id {p.ident}, offset {p.offset:4}, {p.length + HEADER:4} bytes, more={p.more}, ttl {p.ttl}")
    print("  put together:", reassemble(pieces), "bytes;  one piece lost:", reassemble(pieces[1:]))

    print("with 'do not fragment':")
    print("  largest packet:", discover(path))
    print("the same, but router 2 may not send error messages:")
    print("  largest packet:", discover(path, silent={2}))
    print("a TTL of 2 on this path:", travel(Packet(8, 0, 56, ttl=2), path))
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| Small things work, large ones hang | MTU black hole, mostly with a VPN or a tunnel | [ping](/networking/tools/ping/) with `-M do`, first 1472, then 1372, and find the edge |
| `Time to live exceeded` | A routing loop | [traceroute](/networking/tools/traceroute/): the same two routers in turn |
| `Frag needed` in a ping | A narrow cable, and the network tells you honestly | Nothing to repair, unless your own MTU should match it |
| Large UDP answers get lost, for example from DNS | Fragments dropped by a firewall | `tcpdump 'ip[6:2] & 0x3fff != 0'` shows fragments |

## Check yourself

<details class="check">
<summary>A reply arrives with ttl=52. How far away is the machine, and what do you assume?</summary>
<p>Twelve routers, if it started at 64, which is usual for Linux and macOS. It could have started at 128 and passed 76 routers, but paths longer than about 30 hardly exist.</p>
</details>

<details class="check">
<summary>SSH to a server over a VPN works until you print a long file. Then the session freezes. A colleague suspects the server's disk. What do you try first?</summary>
<p>A big ping with "don't fragment": <code>ping -M do -s 1472 server</code>. If it gets no answer and a small one does, and you see no "Frag needed", then large packets vanish without a message. Lower the size until it works, and you have the path's MTU. Set the VPN's MTU to it, or let the ICMP message through.</p>
</details>

<details class="check">
<summary>Why does the final machine put fragments together, and not the next router?</summary>
<p>The pieces may take different routes, so no router in the middle is sure to see all of them. It would also have to keep pieces in memory for thousands of packets at the same time.</p>
</details>

<details class="check">
<summary>Why does a TTL of 64 not stop you from reaching anything on the internet?</summary>
<p>The internet is wide, but not deep. Almost every destination is fewer than 30 routers away, because the large networks connect directly to each other.</p>
</details>
