---
title: "A packet's way through the kernel"
description: Seven stations between the cable and your program, what can go wrong at each one, and which counter tells you.
level: Advanced
time: 60 min
prereqs:
  - /networking/link/cables-and-cards/
  - /networking/ip/routing/
  - /networking/transport/ports-and-udp/
next:
  - /networking/machines/firewalls/
---

## The problem

A server receives 50,000 measurements per second over UDP. The switch says: all delivered. The program says: only 47,000 arrived. There are 3,000 packets missing every second, and there is no longer any network between the two. **They were lost inside the machine.**

`tcpdump` even shows all of them. So where did they go? Many people stop at this point, because a computer seems to be a box from here on. But it has rooms, and at the door of each room somebody is counting. So the question for this whole page is: **how far did it get?**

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

macOS and FreeBSD are built in the same way, with different names: `mbuf` instead of `skb` (the box in memory in which the kernel carries a packet from station to station), `pf` instead of nftables, `netstat -s` for the counters. The stations are the same.

## What people get wrong

- **"tcpdump shows it, so the program has got it."** tcpdump sees it before the firewall and before the buffer.
- **"tcpdump does not show it, so it never arrived."** Mostly true. But the card may have thrown it away: wrong checksum, wrong VLAN, full ring. Look at `ethtool -S`.
- **"An input rule protects the machines behind the router."** They go through forward.
- **"write() has returned, so it is sent."** It is in a buffer. If the machine crashes now, nobody will ever get it.
- **"Bigger buffers solve everything."** They help against bursts. If the program is too slow *on average*, every buffer is full sooner or later, and everything takes longer as well.

## Try it yourself

{% include viz.html type="net-scene" group="kernel" title="Inside one machine" %}

1. In the first story, three stations ask "Lost here?". Which command belongs to which of them? A packet can be lost at the other stations too: find a reason for the card, for prerouting and for "for me?".
2. In the second, at which station does the path divide? Which rules does the packet meet, and which not?
3. In the third, find the place where the source address is chosen.

## See it for real

All of this works in [the lab](/networking/foundations/the-lab/) without any extra. Two small programs are part of it, and you copy them from this page.

### Follow one packet

Which way would a packet take? The kernel tells you what it would do, without sending anything. Here is a packet from the laptop to the web server that comes in to the router at `eth0`:

```text
gw$ ip route get 192.0.2.80 from 192.168.10.20 iif eth0
192.0.2.80 from 192.168.10.20 via 203.0.113.1 dev eth2
    cache iif eth0
```

You can also follow a real one through the rules. `nft monitor trace` reports every step, but only for packets that carry a mark, and at first none does. So make a table of your own, with a chain that stands before all others (that is the number -350) and marks the laptop's pings:

```text
gw$ nft add table inet spy
gw$ nft 'add chain inet spy follow { type filter hook prerouting priority -350; }'
gw$ nft add rule inet spy follow ip saddr 192.168.10.20 icmp type echo-request meta nftrace set 1
```

Now start the monitor, and in a second terminal send one packet from the laptop with `ping -c 1 192.0.2.80`:

```text
gw$ nft monitor trace
inet spy follow packet: iif "eth0" ip saddr 192.168.10.20 ip daddr 192.0.2.80 ... ip ttl 64
inet spy follow rule ip saddr 192.168.10.20 icmp type echo-request meta nftrace set 1 (verdict continue)
inet spy follow policy accept
inet filter forward packet: iif "eth0" oif "eth2" ip saddr 192.168.10.20 ip daddr 192.0.2.80 ... ip ttl 63
inet filter forward rule iifname { "eth0", "eth1" } accept (verdict accept)
ip nat postrouting packet: iif "eth0" oif "eth2" ip saddr 192.168.10.20 ip daddr 192.0.2.80 ... ip ttl 63
ip nat postrouting rule ip saddr 192.168.0.0/16 oifname "eth2" masquerade (verdict accept)
```

(The packet's number at the start of each line, the hardware addresses and some fields of the header are left out.)

Read it as a way. First your own table, `spy`, at prerouting. Then `forward`, and then `postrouting`: exactly the path for a packet that passes through. No input anywhere. Between the first line and the fourth, two things have happened. There is an outgoing interface now, `oif "eth2"`, so the route has been chosen. And the TTL has gone from 64 to 63.

Put things back when you are done: `gw$ nft delete table inet spy`.

### Packets are missing: find it, repair it, prove it

Here is the problem from the beginning of this page, a little smaller. Save this as `/tmp/reader.py`:

```py
# reader.py BUFFER PAUSE: reads UDP on port 9001, one packet after another,
# and is busy for PAUSE seconds with each of them.
import socket
import sys
import time

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.setsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF, int(sys.argv[1]))
s.bind(("", 9001))
while True:
    s.recv(2000)
    time.sleep(float(sys.argv[2]))
```

Start it on `files` with a buffer of 8,000 bytes and a hundredth of a second of work for each packet. Then send 200 packets from the laptop, as fast as possible. (`/dev/udp/...` is a trick of `bash`: writing to it sends a UDP packet. `nstat -n` sets the kernel's counters to zero, for you alone.)

```text
files$ python3 /tmp/reader.py 8000 0.01 &
files$ nstat -n
laptop$ for i in $(seq 200); do echo $i > /dev/udp/192.168.20.5/9001; done
files$ ss -uamn 'sport = :9001'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
UNCONN 0      0            0.0.0.0:9001      0.0.0.0:*
	 skmem:(r0,rb16000,t0,tb212992,f4096,w0,o0,bl0,d177)
files$ nstat | grep -E 'Kernel|Udp'
UdpInDatagrams                  23                 0.0
UdpInErrors                     177                0.0
UdpRcvbufErrors                 177                0.0
```

**Find it.** 200 were sent, the program has read 23 (`UdpInDatagrams`), and 177 were thrown away because the buffer was full (`UdpRcvbufErrors`). `ss -uamn` says the same for this one socket: `rb16000` is the size of its buffer (Linux doubles what you ask for), and `d177` counts what it has lost. tcpdump would have shown all 200.

What is the right repair? That depends on a question: is the program too slow *always*, or only for a moment? Two hundred packets in a moment, and then nothing for a long time: this is a burst. Here a larger buffer helps. Stop the program, and **repair it** with 200,000 bytes:

```text
files$ python3 /tmp/reader.py 200000 0.01 &
files$ nstat -n
laptop$ for i in $(seq 200); do echo $i > /dev/udp/192.168.20.5/9001; done
files$ ss -uamn 'sport = :9001'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
UNCONN 110400 0            0.0.0.0:9001      0.0.0.0:*
	 skmem:(r168000,rb400000,t0,tb212992,f4032,w0,o0,bl0,d0)
files$ nstat | grep -E 'Kernel|Udp'
UdpInDatagrams                  200                0.0
```

**The proof**: 200 read, no error counter at all, `d0`. For a moment 110,400 bytes were waiting, and then the program caught up.

Now the other case. The work for each packet takes a twentieth of a second, so the program can do 20 per second, and 100 arrive every second. The buffer is the large one:

```text
files$ python3 /tmp/reader.py 200000 0.05 &
files$ nstat -n
laptop$ for second in $(seq 10); do for i in $(seq 100); do echo $i > /dev/udp/192.168.20.5/9001; done; sleep 1; done
files$ ss -uamn 'sport = :9001'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
UNCONN 346560 0            0.0.0.0:9001      0.0.0.0:*
	 skmem:(r395520,rb400000,t0,tb212992,f1792,w0,o0,bl0,d395)
files$ nstat | grep -E 'Kernel|Udp'
UdpInDatagrams                  277                0.0
UdpInErrors                     395                0.0
UdpRcvbufErrors                 395                0.0
```

395 lost, in spite of the large buffer. It was full after a few seconds, and from then on it helped nobody. The packets that did get through also waited for a long time. **No buffer repairs a program that is too slow on average.** Only a faster program does, or several that share the work:

```text
files$ python3 /tmp/reader.py 200000 0.001 &
files$ nstat -n
laptop$ for second in $(seq 10); do for i in $(seq 100); do echo $i > /dev/udp/192.168.20.5/9001; done; sleep 1; done
files$ nstat | grep -E 'Kernel|Udp'
UdpInDatagrams                  1000               0.0
```

All 1,000. So before you reach for a bigger buffer, look at `Recv-Q` several times in a row. If it goes up and down, it is a burst. If it stays at the top, the program is too slow.

(For a program that you cannot change, the size of the buffer is often in its settings. The kernel's upper limit is `sudo sysctl net.core.rmem_max`, typed on your computer itself. The machines of the lab share its kernel and do not show this setting. If a program asks for more, it gets this much and no error message.)

### Some customers wait for a second: find it, repair it, prove it

Now the third door. This is a web server that needs half a second for each customer. Save it as `/tmp/cashier.py`:

```py
# cashier.py PLACES HELPERS: a web server on port 9000 that needs half a
# second for each customer. PLACES is the size of its accept queue.
import socket
import sys
import threading
import time

s = socket.create_server(("", 9000), backlog=int(sys.argv[1]))


def serve():
    while True:
        customer, _ = s.accept()
        customer.recv(1000)
        time.sleep(0.5)
        customer.sendall(b"HTTP/1.0 200 OK\r\n\r\nhello\n")
        customer.close()


for _ in range(int(sys.argv[2])):
    threading.Thread(target=serve).start()
```

Its accept queue gets two places, and it has one helper. Then eight customers come at the same moment. `curl` writes down when each of them was connected, and when it was done. (The lines are sorted here, and shortened to two digits.)

```text
files$ python3 /tmp/cashier.py 2 1 &
files$ nstat -n
laptop$ for i in 1 2 3 4 5 6 7 8; do curl -s -o /dev/null -w 'connected after %{time_connect} s, done after %{time_total} s\n' http://192.168.20.5:9000/ & done; wait
connected after 0.06 s, done after 0.58 s
connected after 0.04 s, done after 1.07 s
connected after 0.03 s, done after 1.55 s
connected after 0.04 s, done after 2.05 s
connected after 1.03 s, done after 2.52 s
connected after 1.05 s, done after 2.98 s
connected after 1.05 s, done after 3.48 s
connected after 1.06 s, done after 4.00 s
```

**Find it.** The numbers have a pattern that you should remember. Four customers are connected at once, and four after *one second and a bit*. Nothing on this network takes a second. But a client whose first SYN gets no answer waits one second and sends the next one. A new Linux (6.5 and later) repeats it five times at a pace of one second, and only then waits longer: the next ones leave after seven seconds, and after eleven. Older ones and most other systems double the pause each time: they try after one second, after three, after seven. **If many of your connection times are close to a whole number of seconds, somebody is throwing away SYN packets.** Here it is the queue:

```text
files$ ss -ltn 'sport = :9000'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 2      2            0.0.0.0:9000      0.0.0.0:*
files$ nstat | grep -E 'Kernel|Listen'
TcpExtListenOverflows           9                  0.0
TcpExtListenDrops               9                  0.0
```

(Look at `ss` while the customers are waiting.) For a listening socket, `Recv-Q` shows how many connections are waiting to be picked up, and `Send-Q` how many may. Two of two, so the queue is full, and nine packets of new customers were thrown away. (Linux lets in one more than the number says. So four are inside: one is being served, and three wait.)

**Repair it.** First try: 100 places instead of 2.

```text
files$ python3 /tmp/cashier.py 100 1 &
files$ nstat -n
laptop$ for i in 1 2 3 4 5 6 7 8; do curl -s -o /dev/null -w 'connected after %{time_connect} s, done after %{time_total} s\n' http://192.168.20.5:9000/ & done; wait
connected after 0.03 s, done after 0.56 s
connected after 0.04 s, done after 1.05 s
connected after 0.04 s, done after 1.54 s
connected after 0.01 s, done after 1.98 s
connected after 0.01 s, done after 2.48 s
connected after 0.04 s, done after 3.00 s
connected after 0.01 s, done after 3.50 s
connected after 0.02 s, done after 4.03 s
files$ ss -ltn 'sport = :9000'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 7      100          0.0.0.0:9000      0.0.0.0:*
```

Everybody is connected at once, and no counter goes up. But look at the last column: the last customer still needs four seconds. They are no longer waiting in front of the shop, they are waiting inside. The queue was only the sign. The cause is one helper for eight customers. Second try, 8 helpers:

```text
files$ python3 /tmp/cashier.py 100 8 &
files$ nstat -n
laptop$ for i in 1 2 3 4 5 6 7 8; do curl -s -o /dev/null -w 'connected after %{time_connect} s, done after %{time_total} s\n' http://192.168.20.5:9000/ & done; wait
connected after 0.01 s, done after 0.52 s
connected after 0.01 s, done after 0.52 s
connected after 0.02 s, done after 0.54 s
connected after 0.03 s, done after 0.55 s
connected after 0.07 s, done after 0.59 s
connected after 0.05 s, done after 0.59 s
connected after 0.08 s, done after 0.60 s
connected after 0.11 s, done after 0.64 s
files$ ss -ltn 'sport = :9000'
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      100          0.0.0.0:9000      0.0.0.0:*
```

**The proof**: everybody is done after about half a second, and nobody is waiting. In real programs, the "helpers" are called workers, threads or processes, and the "places" are the *backlog*. (In PHP-FPM, for example, the two settings are `pm.max_children` and `listen.backlog`. Not every worker is like ours: one worker process of nginx serves hundreds of visitors at the same time.) The kernel has an upper limit for it, `sysctl net.core.somaxconn`.

### Which door was it?

Five machines, five complaints, and each time the same words: "Nothing arrives." Somebody has set the counters to zero with `nstat -n`, tried it (with 20 packets, or 8 connections), and then asked with `nstat`. (Lines about bytes are left out.) `IpInReceives` counts at the entrance, before the firewall and the routing decision. `IpInDelivers` counts what was handed up to TCP, UDP or ICMP on this machine. For each of them, say at which door the packets got lost, what you look at next, and how you would repair it. Decide before you open the solutions.

```text
A, UDP to port 9001 of a server
IpInReceives                    20                 0.0
IpInDelivers                    20                 0.0
IcmpOutDestUnreachs             6                  0.0
UdpNoPorts                      20                 0.0

B, UDP to port 9001 of a server
IpInReceives                    20                 0.0

C, pings from an office through a router
IpInReceives                    20                 0.0
IpInAddrErrors                  20                 0.0

D, connections to port 9000 of a server, every second one hangs
TcpExtListenOverflows           9                  0.0
TcpExtListenDrops               9                  0.0

E, UDP to port 9001 of a server
all counters of nstat stay at 0, and tcpdump shows nothing
```

<details class="check" markdown="1">
<summary>Solutions</summary>

- **A: nobody listens.** All 20 were handed up (`IpInDelivers`), no socket had the number (`UdpNoPorts`), and the kernel has even said so, with ICMP messages. (Only 6 of 20 times, because it limits them.) Look at `ss -lunp`: is the program running, and on this port? Start it, or send to the right port.
- **B: the firewall of the machine itself.** 20 arrived, and *none* was handed up. There is no error counter for this, because a rule that drops something is not an error. The missing line is the evidence. Look at `nft list ruleset`, and put a `counter` into the rule that you suspect. Here it was `udp dport 9001 drop` in the input chain.
- **C: no router any more.** 20 arrived with an address that is not the machine's own, and it does not pass anything on. `sysctl net.ipv4.ip_forward` says 0. Repair: `sudo sysctl -w net.ipv4.ip_forward=1`, and for the next start a file in `/etc/sysctl.d/` with the line `net.ipv4.ip_forward = 1`. (`ip route get` in the form from above answers "No route to host" in this state, although all routes are there.)
- **D: the accept queue is full.** `ss -ltn` shows `Recv-Q` as large as `Send-Q`. The program picks up its connections too slowly.
- **E: it has not arrived at this machine at all,** or the card has thrown it away. `ip -s -s link show dev eth0` (with `-s` twice) shows the card's own counters, among them `crc` for broken frames and `missed` for a full ring. If they are 0 as well, go one machine back, and ask the same question there.

</details>

## Build it by hand

You will build the way in: ring, decision, rules, socket. Every loss is counted at its place, and then you will see six days in the life of a server. It is about 85 lines. Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the last lines of Build 5 inside `if __name__ == "__main__":`.

### Build 1: Packets and counters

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

### Build 5: Use it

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
- **Break it on purpose:** give the socket in "the program is slow" ten times the room, 60,000. Nothing is lost any more, and all 40 are read. Now let it run for 100 bursts instead of 10. 142 of 400 are lost. It only took longer until it started again.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Add TCP's way: if the buffer is nearly full, do not throw away anything, but tell the sender to wait. (On the day of the slow program, all 40 packets arrive. It takes 20 rounds instead of 10, and up to 16 packets wait at the sender.)
2. Several processors can share the work, each with its own ring (**RSS**). Packets of the same connection must always go to the same one. How do you decide which? What if there is only one very large connection? (With 1,000 small connections, the busiest of four processors has about 26 % of the work. With one large one, it has 100 %.)
3. In the lab, run `nstat -n` on the laptop, then `curl -s -o /dev/null http://web.harbor.example/`, and then `nstat`. It shows only what has changed. Which counters move, and what does each of them tell you? (About 30 lines. Look for the DNS question, the connection, and the packets with data.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
# 1: with TCP, the receiver says how much room it has left
def tcp_day(bursts, reads, room=6):
    """Each round, the sender has 4 packets more. Returns read, held back."""
    held_back, waiting, got, longest = 0, 0, 0, 0
    for _ in range(bursts):
        held_back += 4
        send = min(held_back, room - waiting)       # never more than the window
        held_back, waiting = held_back - send, waiting + send
        longest = max(longest, held_back)
        took = min(reads, waiting)
        waiting, got = waiting - took, got + took
    rounds = bursts
    while held_back or waiting:                     # and afterwards the rest
        send = min(held_back, room - waiting)
        held_back, waiting = held_back - send, waiting + send
        took = min(reads, waiting)
        waiting, got, rounds = waiting - took, got + took, rounds + 1
    return got, longest, rounds


for reads in (4, 2):
    got, longest, rounds = tcp_day(10, reads)
    print(f"TCP, {reads} read per round: {got} arrived, none lost, up to "
          f"{longest} waited at the sender, {rounds} rounds")


# 2: which processor? The same four numbers always give the same answer
def processor(src, sport, dst, dport, processors=4):
    return hash((src, sport, dst, dport)) % processors


def share_out(flows):
    """flows: (source port, packets). Returns the packets per processor."""
    work = [0] * 4
    for sport, packets in flows:
        work[processor("10.0.0.9", sport, "10.0.0.5", 443)] += packets
    return work


many = share_out([(40000 + n, 100) for n in range(1000)])
print("1,000 small connections, the busiest processor has",
      f"{max(many) / sum(many):.0%}")
print("one large connection:  ", max(share_out([(40000, 100_000)])),
      "packets on one processor, 0 on the other three")
```

For the third one, these are the lines that matter:

```text
IpInReceives                    2                  0.0
TcpActiveOpens                  1                  0.0
TcpInSegs                       4                  0.0
TcpOutSegs                      6                  0.0
UdpInDatagrams                  2                  0.0
UdpOutDatagrams                 2                  0.0
Ip6InReceives                   5                  0.0
Ip6OutRequests                  7                  0.0
Icmp6OutNeighborSolicits        1                  0.0
```

Two UDP packets went out and two came back: the DNS questions for the IPv4 and the IPv6 address. They are also the two in `IpInReceives`, so everything after that was IPv6. `TcpActiveOpens 1` is the one connection that `curl` has opened, with 6 segments sent and 4 received. And `Icmp6OutNeighborSolicits` is the laptop asking for its router's hardware address. No line contains the words "Errors", "Drops" or "Retrans". This is how a healthy page looks from the inside.

</details>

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

The most useful question is: "How far did it get?" Each door has its own counter. Run `nstat -n`, make the fault happen once, and run `nstat`. Then you see only what this one attempt has moved:

| Where | Counter | If it goes up |
| --- | --- | --- |
| Card, ring | `ethtool -S eth0`, words like `missed`, `no_buffer` | Larger ring (`ethtool -G`), more queues. (Only on a real card. The lab's have no ring.) |
| Card, broken frames | `ip -s -s link` (twice `-s`), `crc` | Cable or optics |
| Kernel too slow | `/proc/net/softnet_stat`, one line for each processor, second column, hexadecimal | If only one line grows, one processor does everything: spread the work (more queues, RSS) |
| Firewall of this machine | `nstat -az IpInReceives IpInDelivers`: the first goes up, the second does not. Then `nft list ruleset`, with a `counter` in the rule | Read your rules |
| No forwarding, no route | `nstat -az IpInAddrErrors IpExtInNoRoutes` | The first: this machine is no router, `sysctl net.ipv4.ip_forward`. The second: it is one, but knows no way, `ip route get` |
| Nobody listens | `nstat -az UdpNoPorts TcpOutRsts` | `ss -ltnup` |
| Socket buffer | `nstat -az UdpRcvbufErrors`, `ss -uamn` | Make the program faster, then the buffer larger |
| Accept queue | `nstat -az TcpExtListenOverflows`, `ss -ltn` | More workers first, then a longer backlog (and `somaxconn`) |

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
