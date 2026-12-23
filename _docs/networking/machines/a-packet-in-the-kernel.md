---
title: "A packet's way through the kernel"
description: Seven stations between the cable and your program, what can go wrong at each one, and which counter tells you.
level: Advanced
time: 25 min
prereqs:
  - /networking/link/cables-and-cards/
  - /networking/ip/routing/
  - /networking/transport/ports-and-udp/
next:
  - /networking/machines/firewalls/
---

## The problem

A server receives 50,000 measurements per second over UDP. The switch says: all delivered. The program says: only 47,000 arrived. There are 3,000 packets missing every second, and there is no longer any network between the two. **They were lost inside the machine.**

`tcpdump` even shows all of them. So where did they go? Many people stop at this point, because a computer seems to be a box from here on. But it has rooms, and at the door of each room somebody is counting.

## Building the idea

### Step 1: The card works alone

A frame arrives. The [network card](/networking/link/cables-and-cards/) checks it and writes it straight into main memory, without asking the processor. For this, the kernel has prepared a ring of some hundred places. The card fills one place after another.

Then it raises an **interrupt**: "Look here, when you have time."

**First door:** if all places are taken because the kernel has not come by, the card has nowhere to put the next frame. It counts one up, and the frame is gone.

### Step 2: Not one by one

At a million packets per second, a million interrupts would leave no time for anything else. So the kernel switches the bell off after the first ring, and fetches packets from the ring by itself, up to 64 at a time, until it is empty. Then it switches the bell on again. In Linux, this is called **NAPI**.

It also glues small packets of the same connection together into one large packet (**GRO**), so that everything after that has to be done only once. This is why `tcpdump` sometimes shows you packets of 20,000 bytes, which never existed on any cable.

### Step 3: tcpdump looks here

`tcpdump` gets its copy right at this point: after the card, and **before** the firewall. In the other direction, it looks at the very end.

This explains two observations that confuse everyone at first:

- You see a packet come in, although your own firewall throws it away.
- You do not see a packet go out, because your own firewall has already thrown it away.

### Step 4: Is it for me?

Now the kernel looks at the destination address and compares it with **all** of its own.

- **Yes**: the packet goes up, to the program.
- **No**: then it would have to be passed on. This is only done if the machine is a router (`net.ipv4.ip_forward = 1`). Otherwise the packet disappears without a word.

A Linux server, a laptop and a router at home all have the same kernel. This one switch makes the difference.

### Step 5: Five places for rules

On these paths there are five points where a [firewall](/networking/machines/firewalls/) can hook in. In Linux they are called **hooks**:

| Hook | When | What for |
| --- | --- | --- |
| **prerouting** | Before the question "for me?" | Rewrite the destination (port forwarding) |
| **input** | For me | Protect this machine |
| **forward** | Passing through | Protect what lies behind me |
| **output** | From me | What this machine may send |
| **postrouting** | Last thing before the queue | Rewrite the source (NAT) |

A packet takes **either** input **or** forward, never both. If you know this, you will not make the most common firewall mistake.

### Step 6: The buffer in front of the program

For UDP and TCP, the kernel looks for the **socket** with the right numbers. No socket: for TCP there is a reset, for UDP an ICMP message.

If there is one, the data goes into its **receive buffer**. The program fetches it when it finds the time.

**Second door:** if the program is too slow, the buffer is full. With TCP, this is harmless: the window gets small, and the sender waits. With UDP, there is no one to tell the sender. The packet is thrown away, and a number goes up: `UdpRcvbufErrors`.

These were the 3,000 missing measurements.

For new TCP connections there is a third door. Finished handshakes wait in the **accept queue** until the program picks them up. If it is full, the kernel ignores further handshakes. From outside this looks like a firewall: `timed out`, though only sometimes.

### Step 7: And outwards

In the other direction it is similar. `write()` only puts data into the send buffer and returns. TCP decides when to send. Then come the route, the output rules, postrouting and the **queue** of the card. If the queue is full, packets are lost here too, and `tc -s qdisc` counts them.

macOS and FreeBSD are built in the same way, with different names: `mbuf` instead of `skb`, `pf` instead of nftables, `netstat -s` for the counters. The stations are the same.

## What people get wrong

- **"tcpdump shows it, so the program has got it."** tcpdump sees it before the firewall and before the buffer.
- **"tcpdump does not show it, so it never arrived."** Mostly true. But the card may have thrown it away: wrong checksum, wrong VLAN, full ring. Look at `ethtool -S`.
- **"An input rule protects the machines behind the router."** They go through forward.
- **"write() has returned, so it is sent."** It is in a buffer. If the machine crashes now, nobody will ever get it.
- **"Bigger buffers solve everything."** They help against bursts. If the program is too slow *on average*, every buffer is full sooner or later, and everything takes longer as well.

## Try it yourself

{% include viz.html type="net-scene" group="kernel" title="Inside one machine" %}

1. In the first story, note at how many stations the packet could have been lost.
2. In the second, at which station does the path divide? Which rules does the packet meet, and which not?
3. In the third, find the place where the source address is chosen.

## See it for real

Which way would a packet take? The kernel tells you what it would do, without sending anything:

```text
gw$ ip route get 192.0.2.80 from 192.168.10.20 iif eth0
192.0.2.80 from 192.168.10.20 via 203.0.113.1 dev eth2
    cache iif eth0
```

You can even follow a real packet through the rules. `nft monitor trace` reports every hook on gw:

```text
gw$ nft monitor trace
prerouting:    packet: iif "eth0" ... ip saddr 192.168.10.20 ip daddr 192.0.2.80
inet filter forward packet: iif "eth0" oif "eth2" ... ip saddr 192.168.10.20 ip daddr 192.0.2.80
inet filter forward rule iifname { "eth0", "eth1" } accept (verdict accept)
ip nat postrouting packet: iif "eth0" oif "eth2" ... ip saddr 192.168.10.20 ip daddr 192.0.2.80
ip nat postrouting rule ip saddr 192.168.0.0/16 oifname "eth2" masquerade (verdict accept)
```

(The packet's number at the start of each line and the hardware addresses are left out.)

prerouting, forward, postrouting: exactly the lower path. No input. In the first line there is no outgoing interface yet, and from the second on there is (`oif "eth2"`). The route was chosen in between.

Now the doors. A program that reads nothing gets 200 UDP packets, and its buffer is small:

```text
files$ ss -uamn 'sport = :9001'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
UNCONN 16640  0            0.0.0.0:9001      0.0.0.0:*
	 skmem:(r16640,rb16384,t0,tb212992,f3840,w0,o0,bl0,d187)
```

```text
files$ nstat -az UdpInDatagrams UdpRcvbufErrors
#kernel
UdpInDatagrams                  0                  0.0
UdpRcvbufErrors                 187                0.0
```

`Recv-Q` is what is waiting, `rb16384` is the size of the buffer, and `d187` is the number of packets thrown away at this socket. 13 fitted, and 187 did not. tcpdump would have shown all 200.

And the third door: a program that listens but never picks up a connection. The accept queue has room for two and a bit:

```text
laptop$ python3 six_connections.py
connection 1 ok
connection 2 ok
connection 3 ok
connection 4 timed out
connection 5 timed out
connection 6 timed out
files$ ss -ltn 'sport = :9000'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 3      2            0.0.0.0:9000      0.0.0.0:*
```

```text
files$ nstat -az TcpExtListenOverflows TcpExtListenDrops
#kernel
TcpExtListenOverflows           12                 0.0
TcpExtListenDrops               12                 0.0
```

For a listening socket, `Recv-Q` shows how many are waiting, and `Send-Q` how many may. If the first number is larger than 0 for any length of time, the program is too slow.

## Build it by hand

You will build the way in: ring, decision, rules, socket. Every loss is counted at its place, and then you will see six days in the life of a server. It is about 85 lines.

### Build 1: Packets and counters

```python
@dataclass
class Packet:
    src: str
    dst: str
    port: int
    size: int = 1000


class Counters(dict):
    """Every place where a packet can be lost has a counter. This is what you will read later."""

    def drop(self, where: str) -> None:
        self[where] = self.get(where, 0) + 1
```

### Build 2: The card and its ring

```python
class Card:
    """It writes into a ring in memory, all by itself. If the ring is full, there is nothing it can do."""

    def __init__(self, places: int, lost: Counters) -> None:
        self.places, self.ring, self.lost = places, [], lost

    def arrives(self, p: Packet) -> None:
        if len(self.ring) == self.places:
            self.lost.drop("ring full (ethtool -S)")
        else:
            self.ring.append(p)
```

### Build 3: The socket's buffer

```python
@dataclass
class Socket:
    room: int                                                   # bytes
    waiting: list[Packet] = field(default_factory=list)

    def used(self) -> int:
        return sum(p.size for p in self.waiting)

    def read(self) -> Packet | None:
        return self.waiting.pop(0) if self.waiting else None
```

### Build 4: The kernel decides

```python
class Kernel:
    def __init__(self, mine: set[str], router: bool = False, ring: int = 8) -> None:
        self.mine, self.router = mine, router
        self.lost = Counters()
        self.card = Card(ring, self.lost)
        self.sockets: dict[int, Socket] = {}
        self.closed_ports: set[int] = set()                     # what the input rules forbid
        self.sent_on: list[Packet] = []

    def work(self, budget: int) -> int:
        """Called after an interrupt. It takes several packets at once, and then lets others work."""
        batch, self.card.ring = self.card.ring[:budget], self.card.ring[budget:]
        for p in batch:
            self.one(p)
        return len(batch)

    def one(self, p: Packet) -> None:
        if p.dst not in self.mine:                              # the big question
            if self.router:
                self.sent_on.append(p)
            else:
                self.lost.drop("not for me, and I am no router (ip_forward)")
        elif p.port in self.closed_ports:
            self.lost.drop("forbidden by the input rules (nft)")
        elif p.port not in self.sockets:
            self.lost.drop("nobody listens (reset or ICMP sent)")
        elif self.sockets[p.port].used() + p.size > self.sockets[p.port].room:
            self.lost.drop("socket buffer full (UdpRcvbufErrors)")
        else:
            self.sockets[p.port].waiting.append(p)
```

### Build 5: Six days

```python
def day(name: str, k: Kernel, arrive: list[list[Packet]], reads: int) -> None:
    got = 0
    for burst in arrive:
        for p in burst:
            k.card.arrives(p)
        k.work(budget=8)
        for _ in range(reads):
            got += k.sockets[53].read() is not None if 53 in k.sockets else 0
    while 53 in k.sockets and k.sockets[53].read():
        got += 1
    print(f"{name}\n    read by the program: {got}, passed on: {len(k.sent_on)}")
    for where, n in k.lost.items():
        print(f"    lost {n:3}: {where}")


def question(port: int = 53, dst: str = "10.0.0.5") -> Packet:
    return Packet("10.0.0.9", dst, port)


    def server(**kw) -> Kernel:
        k = Kernel({"10.0.0.5"}, **kw)
        k.sockets[53] = Socket(room=6000)
        return k

    day("4 packets at a time, the program keeps up", server(), [[question() for _ in range(4)] for _ in range(10)], reads=4)
    day("the program is slow", server(), [[question() for _ in range(4)] for _ in range(10)], reads=2)
    day("20 packets in one burst", server(), [[question() for _ in range(20)]] + [[]] * 9, reads=4)
    k = server()
    k.closed_ports.add(53)
    day("a firewall rule", k, [[question() for _ in range(4)]], reads=4)
    day("the wrong port, and the wrong address", server(), [[question(54), question(dst="10.0.0.6")]], reads=4)
    day("the same as a router", server(router=True), [[question(54), question(dst="10.0.0.6")]], reads=4)
```

### Check it

```text
4 packets at a time, the program keeps up
    read by the program: 40, passed on: 0
the program is slow
    read by the program: 24, passed on: 0
    lost  16: socket buffer full (UdpRcvbufErrors)
20 packets in one burst
    read by the program: 6, passed on: 0
    lost  12: ring full (ethtool -S)
    lost   2: socket buffer full (UdpRcvbufErrors)
a firewall rule
    read by the program: 0, passed on: 0
    lost   4: forbidden by the input rules (nft)
the wrong port, and the wrong address
    read by the program: 0, passed on: 0
    lost   1: nobody listens (reset or ICMP sent)
    lost   1: not for me, and I am no router (ip_forward)
the same as a router
    read by the program: 0, passed on: 1
    lost   1: nobody listens (reset or ICMP sent)
```

- With a slow program, and with a burst, packets are lost at *different* doors. The same complaint, "some are missing", needs two different answers.
- The burst loses 12 at the ring, because only eight places are free, and the kernel comes too late.
- "Not for me" becomes "passed on" by a single switch.
- **Break it on purpose:** give the socket in "the program is slow" ten times the room, 60,000. Nothing is lost any more. Now let it run for 100 bursts instead of 10. It only took longer until it started again.

### Take it further

1. Add TCP's way: if the buffer is nearly full, do not throw away anything, but tell the sender to wait.
2. Several processors can share the work, each with its own ring (**RSS**). Packets of the same connection must always go to the same one. How do you decide which? What if there is only one very large connection?
3. In the lab, run `nstat -n`, do something, and then run `nstat`. It shows only what has changed. Which counters move during a normal `curl`?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
card:    ring full?                      count, gone
         else write the frame into the ring, ring the bell

kernel, up to 64 at a time:
  tcpdump gets a copy
  prerouting rules (may change the destination)
  destination is one of my addresses?
    yes: input rules, find the socket
           none?         reset or ICMP
           buffer full?  UDP: count, gone.   TCP: the sender has been told to wait
           else          into the buffer, wake the program
    no:  not a router?   gone
         forward rules, postrouting rules (may change the source), queue, card
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from dataclasses import dataclass, field


@dataclass
class Packet:
    src: str
    dst: str
    port: int
    size: int = 1000


class Counters(dict):
    """Every place where a packet can be lost has a counter. This is what you will read later."""

    def drop(self, where: str) -> None:
        self[where] = self.get(where, 0) + 1


class Card:
    """It writes into a ring in memory, all by itself. If the ring is full, there is nothing it can do."""

    def __init__(self, places: int, lost: Counters) -> None:
        self.places, self.ring, self.lost = places, [], lost

    def arrives(self, p: Packet) -> None:
        if len(self.ring) == self.places:
            self.lost.drop("ring full (ethtool -S)")
        else:
            self.ring.append(p)


@dataclass
class Socket:
    room: int                                                   # bytes
    waiting: list[Packet] = field(default_factory=list)

    def used(self) -> int:
        return sum(p.size for p in self.waiting)

    def read(self) -> Packet | None:
        return self.waiting.pop(0) if self.waiting else None


class Kernel:
    def __init__(self, mine: set[str], router: bool = False, ring: int = 8) -> None:
        self.mine, self.router = mine, router
        self.lost = Counters()
        self.card = Card(ring, self.lost)
        self.sockets: dict[int, Socket] = {}
        self.closed_ports: set[int] = set()                     # what the input rules forbid
        self.sent_on: list[Packet] = []

    def work(self, budget: int) -> int:
        """Called after an interrupt. It takes several packets at once, and then lets others work."""
        batch, self.card.ring = self.card.ring[:budget], self.card.ring[budget:]
        for p in batch:
            self.one(p)
        return len(batch)

    def one(self, p: Packet) -> None:
        if p.dst not in self.mine:                              # the big question
            if self.router:
                self.sent_on.append(p)
            else:
                self.lost.drop("not for me, and I am no router (ip_forward)")
        elif p.port in self.closed_ports:
            self.lost.drop("forbidden by the input rules (nft)")
        elif p.port not in self.sockets:
            self.lost.drop("nobody listens (reset or ICMP sent)")
        elif self.sockets[p.port].used() + p.size > self.sockets[p.port].room:
            self.lost.drop("socket buffer full (UdpRcvbufErrors)")
        else:
            self.sockets[p.port].waiting.append(p)


def day(name: str, k: Kernel, arrive: list[list[Packet]], reads: int) -> None:
    got = 0
    for burst in arrive:
        for p in burst:
            k.card.arrives(p)
        k.work(budget=8)
        for _ in range(reads):
            got += k.sockets[53].read() is not None if 53 in k.sockets else 0
    while 53 in k.sockets and k.sockets[53].read():
        got += 1
    print(f"{name}\n    read by the program: {got}, passed on: {len(k.sent_on)}")
    for where, n in k.lost.items():
        print(f"    lost {n:3}: {where}")


def question(port: int = 53, dst: str = "10.0.0.5") -> Packet:
    return Packet("10.0.0.9", dst, port)


if __name__ == "__main__":
    def server(**kw) -> Kernel:
        k = Kernel({"10.0.0.5"}, **kw)
        k.sockets[53] = Socket(room=6000)
        return k

    day("4 packets at a time, the program keeps up", server(), [[question() for _ in range(4)] for _ in range(10)], reads=4)
    day("the program is slow", server(), [[question() for _ in range(4)] for _ in range(10)], reads=2)
    day("20 packets in one burst", server(), [[question() for _ in range(20)]] + [[]] * 9, reads=4)
    k = server()
    k.closed_ports.add(53)
    day("a firewall rule", k, [[question() for _ in range(4)]], reads=4)
    day("the wrong port, and the wrong address", server(), [[question(54), question(dst="10.0.0.6")]], reads=4)
    day("the same as a router", server(router=True), [[question(54), question(dst="10.0.0.6")]], reads=4)
```

</div>
</div>

## When it breaks

The most useful question is: "How far did it get?" Each door has its own counter:

| Where | Counter | If it goes up |
| --- | --- | --- |
| Card, ring | `ethtool -S eth0`, words like `missed`, `no_buffer` | Larger ring (`ethtool -G`), more queues |
| Card, broken frames | `ip -s link`, `crc` | Cable or optics |
| Kernel too slow | `/proc/net/softnet_stat`, second column | One processor does everything |
| Firewall | `nft list ruleset`, with a `counter` in the rule | Read your rules |
| No route, no forwarding | `nstat -az IpInAddrErrors IpForwDatagrams` | `ip route get`, `sysctl` |
| Nobody listens | `nstat -az UdpNoPorts TcpOutRsts` | `ss -ltnup` |
| Socket buffer | `nstat -az UdpRcvbufErrors`, `ss -uamn` | Make the program faster, then the buffer larger |
| Accept queue | `nstat -az TcpExtListenOverflows` | Program too slow, `somaxconn` |

On macOS, `sudo netstat -s` shows most of them, for example "dropped due to full socket buffers", and `netstat -i` those of the card.

## Check yourself

<details class="check">
<summary>tcpdump on the server shows the SYN of a client arriving again and again. Nothing goes out. Name three possible causes inside the server.</summary>
<p>An input rule that drops it. A full accept queue. No way back: the kernel has no route to the client, or it goes out through another card, and you are only watching this one. If nobody listened, you would see a reset going out.</p>
</details>

<details class="check">
<summary>You have a Linux machine with two cards between two networks. Both sides can ping it, but not each other. All routes are right. What do you check?</summary>
<p><code>sysctl net.ipv4.ip_forward</code>. If it is 0, the machine answers for itself and passes nothing on. After that, the rules in forward.</p>
</details>

<details class="check">
<summary>UdpRcvbufErrors goes up by 100 per minute, always at the full hour. The rest of the time nothing is lost. Is the program too slow?</summary>
<p>Not on average. It is a burst. Something sends a lot at the full hour. A larger buffer is the right answer here, or spreading out the senders.</p>
</details>

<details class="check">
<summary>You add "drop everything from 203.0.113.9" to the input chain of the office router. The machine 203.0.113.9 still reaches the web server behind it. Why?</summary>
<p>Its packets pass through and take the path via forward. Input protects only the router itself. The rule has to go into forward.</p>
</details>
