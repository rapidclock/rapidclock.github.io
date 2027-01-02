---
title: "ICMP"
description: When a packet dies on the way, somebody usually writes to the sender and says why. Learn to read these letters. Ping and traceroute are built from nothing else.
level: Beginner
time: 35 min
prereqs:
  - /networking/ip/routing/
next:
  - /networking/tools/ping/
  - /networking/tools/traceroute/
  - /networking/ip/nat/
---

## The problem

IP makes no promises. A router that cannot deliver a packet throws it away and goes on with the next one.

For the sender, all failures now look the same: silence. The machine may be off. The address may not exist. A router may have no route. The packet may be too big for a tunnel. A firewall may have said no. Five faults, five different cures, and one symptom.

**How does the sender find out what happened to a packet that died three routers away?**

## Building the idea

### Step 1: A letter back to the sender

The router that drops the packet knows exactly why. And it knows who sent it, since the source address is in the header. So it sends a small packet back that says what went wrong. That is **ICMP**, the Internet Control Message Protocol.

An ICMP message travels inside an ordinary IP packet, with protocol number 1. It has no ports, because it is not meant for a program. It is meant for the machine itself, for its network code.

### Step 2: What the letter says

Every message has a **type** and a **code**. The type is the subject, and the code is the detail. These are the ones you will meet:

| Type, code | Message | What it means for you |
| --- | --- | --- |
| 3, 0 | net unreachable | This router has no line for the address |
| 3, 1 | host unreachable | This router asked for its neighbour with ARP, and nobody answered. At the last router, the neighbour is the machine itself |
| 3, 3 | port unreachable | The machine is there. No program listens on that UDP port |
| 3, 4 | fragmentation needed | Too big for the next link, and may not be cut. It says which size fits |
| 3, 13 | administratively prohibited | A firewall said no, and was honest about it |
| 5, 1 | redirect | "Send this to another neighbour of yours, it is closer." Your router passed the packet on to a machine on your own cable. Often your [mask is too long](/networking/ip/addresses-and-subnets/) |
| 11, 0 | time exceeded | The TTL reached zero here |
| 8, 0 and 0, 0 | echo request and echo reply | Ping, and its answer |

Read the list once more as a story of how far the packet came. *Net unreachable*: it got stuck on the way. *Host unreachable*: in most cases it reached the last street, and the house is dark. *Port unreachable*: it reached the house, and nobody there does that job. Each one is a step closer to working.

### Step 3: Which packet are we talking about?

Your laptop has forty conversations going. A letter that says "port unreachable" is of no use if it does not say *whose*. So an error message contains the beginning of the packet that caused it: its IP header and at least the next 8 bytes. The ports are in those 8 bytes. That is enough to find the program and tell it.

This is why a router that translates addresses has to look inside ICMP messages too, and why a firewall can tell that an ICMP error belongs to a connection you started.

### Step 4: Ping is an echo

Two message types are not errors. You send an **echo request** with some bytes in it, and the other machine's kernel sends the same bytes back as an **echo reply**. No program is needed on the other side. That is the whole of [ping](/networking/tools/ping/).

So a reply proves that a machine with this address is on, and that routing works in both directions. It proves nothing about the web server on it, and it does not prove that it is the machine you mean.

### Step 5: Traceroute is a trick

There is no message that asks "which way did you come?". But there is a TTL, and there is a message that gets sent when it runs out.

So send a packet with TTL 1. The first router lowers it to zero, drops it and writes to you. You now know the first router's address. Send another with TTL 2, and the second router writes. Go on until the destination itself answers.

[Traceroute](/networking/tools/traceroute/) is a series of packets that are meant to die, one step further each time. It works with any kind of packet. On Linux it sends UDP to a port that nobody uses, so the destination answers "port unreachable", and that is how it knows that it has arrived.

### Step 6: Why the letter may never come

You cannot count on it.

- **Some machines keep quiet on purpose.** Many firewalls drop packets without a word, so that a stranger learns nothing.
- **Routers limit it.** Writing letters is work for the router's slow main processor. It writes a few per second and lets the rest go. A router that shows 30 % loss in a traceroute, while everything behind it shows 0 %, is just busy with better things. "See it for real" counts the letters of a Linux router: six at once, and then one a second.
- **There are no letters about letters.** An error about an error could go on for ever, so it is forbidden.
- **The letter can get lost too,** or be stopped by a firewall whose owner believes that ICMP is dangerous.

That last belief does real damage. If "fragmentation needed" is blocked, big packets vanish and small ones work. The connection opens, short answers arrive, and the first long page hangs. This is the [MTU black hole](/networking/ip/the-ip-packet/).

## What people get wrong

- **"No ping, so the machine is down."** Or it does not answer pings. Try the port you really need.
- **"ICMP should be blocked for security."** Echo requests may be blocked if you like. Block type 3 and type 11, and you break path MTU discovery and your own diagnosis.
- **"`Destination Host Unreachable` comes from the destination."** It comes from the last machine that tried. Read the address after "From".
- **"A TCP port that is closed sends an ICMP message."** For TCP, the machine itself answers with a reset. ICMP port unreachable is for UDP. (A firewall may send it for either.)
- **"Loss at one hop in traceroute is a problem there."** Only if all the hops behind it show the loss too.

## Try it yourself

{% include viz.html type="packet-walk" to="web" what="ttl" ttl="2" title="A packet that is meant to die" %}

1. Play it with a TTL of 2. Who writes back?
2. Raise the TTL by one each time, and write down who answers. You have just done a traceroute by hand.
3. Set a fault and watch who sends the message, or whether anybody does.

This is what an ICMP message looks like inside. It is a ping, so it quotes nothing. After its first 8 bytes comes only filler. In an error message, your own packet begins at exactly this place:

{% include viz.html type="packet-bytes" packet="icmp" title="An ICMP message, byte by byte" %}

## See it for real

On this page, the summary at the end of a ping is left out where it adds nothing. A packet with a TTL of 2 dies at the second router:

```text
laptop$ ping -c 1 -t 2 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
From 203.0.113.1 icmp_seq=1 Time to live exceeded
```

`From 203.0.113.1` is the important part. Not web answered, but the provider's router.

An address that nobody has, in the server network:

```text
laptop$ ping -c 3 192.168.20.9
PING 192.168.20.9 (192.168.20.9) 56(84) bytes of data.
From 192.168.10.1 icmp_seq=1 Destination Host Unreachable
From 192.168.10.1 icmp_seq=2 Destination Host Unreachable
From 192.168.10.1 icmp_seq=3 Destination Host Unreachable
```

The office router asked for 192.168.20.9 with ARP, waited about three seconds, and gave up. So routing is fine as far as the last network. The machine is missing. (That is true because 192.168.10.1 is the last router on this way. If a router in the middle says the same words, it is the *next router* that does not answer.)

### The same words from your own address

The same words, with a different address in front, mean something quite different. Give the laptop a wrong network mask with `sudo ./netlab.sh break mask`:

```text
laptop$ ping -c 3 192.168.20.5
PING 192.168.20.5 (192.168.20.5) 56(84) bytes of data.
From 192.168.10.20 icmp_seq=1 Destination Host Unreachable
From 192.168.10.20 icmp_seq=2 Destination Host Unreachable
From 192.168.10.20 icmp_seq=3 Destination Host Unreachable
```

The message comes from 192.168.10.20. That is the laptop. It believes that the file server is on its own cable, asks for it there, and complains to itself. Nothing ever went to the router.

Now `sudo ./netlab.sh fix`, and then `sudo ./netlab.sh break gateway`. The target is far away this time:

```text
laptop$ ping -c 2 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
From 192.168.10.20 icmp_seq=1 Destination Host Unreachable
From 192.168.10.20 icmp_seq=2 Destination Host Unreachable
```

Again the laptop complains to itself, and web is certainly not on its cable. The laptop never asks with ARP for a machine that is far away. It asks for the neighbour that it wants to hand the packet to. So the machine that does not answer is the laptop's router:

```text
laptop$ ip neigh
192.168.10.254 dev eth0 FAILED
fe80::ff:fe00:1001 dev eth0 lladdr 02:00:00:00:10:01 router STALE
laptop$ ip route
default via 192.168.10.254 dev eth0
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.20
```

The default route points to 192.168.10.254, and nobody has that address. **"Host unreachable" from your own address means: the neighbour I wanted to give the packet to does not answer. That neighbour is the target itself if it is on your network, and your router if it is not.** `ip neigh` shows which address failed. The repair, and the proof:

```text
laptop$ ip route replace default via 192.168.10.1
laptop$ ping -c 1 192.0.2.80
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=57.5 ms
```

### A letter that is not UDP

UDP to a port where nobody listens. Start `tcpdump` on the laptop, and send three bytes with `nc`, where `-u` means UDP and `-w 1` waits one second:

```text
laptop$ echo hi | nc -u -w 1 192.0.2.80 7777
```

```text
laptop$ tcpdump -t -n -i eth0 'udp or icmp'
IP 192.168.10.20.53483 > 192.0.2.80.7777: UDP, length 3
IP 192.0.2.80 > 192.168.10.20: ICMP 192.0.2.80 udp port 7777 unreachable, length 39
```

`nc` printed nothing. The answer is in the second line: web is there, and no program listens on port 7777. Now look at the filter. With `udp` alone, which is what one types first, the same test looks like this:

```text
laptop$ tcpdump -t -n -i eth0 udp
IP 192.168.10.20.54651 > 192.0.2.80.7777: UDP, length 3
```

One line, and the wrong conclusion: "nothing came back". The letter came, but it is an ICMP packet and not a UDP packet, and the filter threw it away. **When you hunt for a fault, put `or icmp` into the filter.**

An address in a network that does not exist:

```text
laptop$ ping -c 1 -W 1 192.168.30.9
PING 192.168.30.9 (192.168.30.9) 56(84) bytes of data.
From 203.0.113.1 icmp_seq=1 Destination Net Unreachable
```

### A firewall that says no, and one that says nothing

Give the office router a rule that refuses pings to web, and says so:

```text
gw$ nft insert rule inet filter forward ip daddr 192.0.2.80 icmp type echo-request reject with icmp type admin-prohibited
laptop$ ping -c 2 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
From 192.168.10.1 icmp_seq=1 Packet filtered
From 192.168.10.1 icmp_seq=2 Packet filtered
```

`Packet filtered` is ping's wording for type 3, code 13. You know at once what happened and where: a rule, on 192.168.10.1. Take the rule out by its number, and put in one that drops without a word:

```text
gw$ nft -a list chain inet filter forward | grep reject
		ip daddr 192.0.2.80 icmp type echo-request reject with icmp admin-prohibited # handle 9
gw$ nft delete rule inet filter forward handle 9
gw$ nft insert rule inet filter forward ip daddr 192.0.2.80 icmp type echo-request drop
laptop$ ping -c 2 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.

--- 192.0.2.80 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1015ms
```

Nothing. This looks exactly like a machine that is switched off, a missing way back, or a broken cable. That is the price of a silent firewall: it hides the rule from strangers, and from the person who has to find the fault. Delete this rule in the same way, with the number that `nft -a list chain inet filter forward` shows for it.

### A router that limits its letters

Step 6 said that routers write only a few letters a second. Send 20 pings with a TTL of 2 in two seconds:

```text
laptop$ ping -c 20 -i 0.1 -W 1 -t 2 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
From 203.0.113.1 icmp_seq=1 Time to live exceeded
From 203.0.113.1 icmp_seq=2 Time to live exceeded
From 203.0.113.1 icmp_seq=3 Time to live exceeded
From 203.0.113.1 icmp_seq=4 Time to live exceeded
From 203.0.113.1 icmp_seq=5 Time to live exceeded
From 203.0.113.1 icmp_seq=6 Time to live exceeded
From 203.0.113.1 icmp_seq=11 Time to live exceeded

--- 192.0.2.80 ping statistics ---
20 packets transmitted, 0 received, +7 errors, 100% packet loss, time 1964ms
```

All 20 packets died at the same router, and it wrote seven letters: six at once, and one more a second later. For the other 13 there is no line at all. This is Linux's own limit for one receiver (`net.ipv4.icmp_ratelimit`), and every router has one like it. So a missing letter does not prove that nothing happened.

Each of these errors points to a different place in the network. Learn to look at *who* writes before you look at *what*.

### The message that moves a route

All the letters so far *report* something. One of them *changes* something. It is number 5, the **redirect**. Give the office a second router, and see it work:

```text
$ sudo ./netlab.sh extra secondrouter
The office has a second router now, r2 (192.168.10.2). Behind it is the warehouse, 10.77.0.0/24.
Only gw knows this. All other machines still send everything to gw.
laptop$ ip route get 10.77.0.1
10.77.0.1 via 192.168.10.1 dev eth0 src 192.168.10.20 uid 0
    cache
laptop$ ping -c 3 10.77.0.1
PING 10.77.0.1 (10.77.0.1) 56(84) bytes of data.
64 bytes from 10.77.0.1: icmp_seq=1 ttl=64 time=10.9 ms
From 192.168.10.1: icmp_seq=2 Redirect Host(New nexthop: 192.168.10.2)
64 bytes from 10.77.0.1: icmp_seq=2 ttl=64 time=4.90 ms
From 192.168.10.1: icmp_seq=3 Redirect Host(New nexthop: 192.168.10.2)
64 bytes from 10.77.0.1: icmp_seq=3 ttl=64 time=2.88 ms

--- 10.77.0.1 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2007ms
rtt min/avg/max/mdev = 2.875/6.207/10.853/3.386 ms
laptop$ ip route get 10.77.0.1
10.77.0.1 via 192.168.10.2 dev eth0 src 192.168.10.20 uid 0
    cache <redirected> expires 299sec
```

The laptop only knows gw, so it sends everything there. gw sees that the packet has to go back out on the same cable, to r2. It delivers it, and adds a letter: "next time, go to 192.168.10.2 yourself". The laptop obeys. Look at the last answer: `via 192.168.10.2`, `<redirected>`. Nobody has typed a route. A letter from the network has done it. (A router writes only a few such letters to one address and then keeps quiet for a while. If you repeat a step in this section and no `Redirect` comes, wait for half a minute.)

Here the letter is honest, and it saves a detour. But read the words again as a careful person: **a machine changes the way of its traffic, because an unsigned message said so.** The laptop checks only that the letter *says* it comes from its present router, and an address is easy to write on a letter. Whoever sits on the same cable can say "for the bank, go to me", and then reads along or changes things. And there is a second danger, without any stranger. Somebody replaces r2 by a new router, with a new address, and enters it in gw, where the route belongs:

```text
r2$ ip addr del 192.168.10.2/24 dev eth0; ip addr add 192.168.10.3/24 dev eth0
gw$ ip route replace 10.77.0.0/24 via 192.168.10.3
desk$ ping -c 1 -W 1 10.77.0.1 | grep -E "ttl|loss"
64 bytes from 10.77.0.1: icmp_seq=1 ttl=64 time=2.47 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
laptop$ ip neigh flush dev eth0; ping -c 3 -W 1 10.77.0.1 | grep -E "ttl|loss|From"
3 packets transmitted, 0 received, 100% packet loss, time 2060ms
laptop$ ip route get 10.77.0.1
10.77.0.1 via 192.168.10.2 dev eth0 src 192.168.10.20 uid 0
    cache <redirected>
```

(`desk` never got a letter, and works. `laptop` fails. The `ip neigh flush` is only for the lab: there, the "new router" has the same network card as the old one, so the laptop would still find it for a while by its hardware address.) Two machines side by side, the same settings, and one of them can't reach the warehouse. In the routing table of the laptop, which you would look at first, there is **nothing wrong**, because a redirected route isn't in it. You only see it with `ip route get`, or with `ip route show cache`, which lists all such routes. After five minutes the fault is gone by itself, before you have found it. If you are in a hurry:

```text
laptop$ ip route flush cache; ping -c 1 -W 1 10.77.0.1 | grep -E "ttl|loss"
64 bytes from 10.77.0.1: icmp_seq=1 ttl=64 time=1.56 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
```

**The rule that follows.** On a server, and on every machine with a fixed place, switch it off: such a machine should have its routes from you, and from nobody else. On Linux there are two switches for it, one for `all` and one for each card. Watch what happens if you only use the first one:

```text
laptop$ sysctl -w net.ipv4.conf.all.accept_redirects=0
net.ipv4.conf.all.accept_redirects = 0
laptop$ ping -c 3 10.77.0.1 | grep -E "ttl|loss|Redirect"; ip route get 10.77.0.1
64 bytes from 10.77.0.1: icmp_seq=1 ttl=64 time=18.7 ms
From 192.168.10.1: icmp_seq=2 Redirect Host(New nexthop: 192.168.10.3)
64 bytes from 10.77.0.1: icmp_seq=2 ttl=64 time=6.44 ms
From 192.168.10.1: icmp_seq=3 Redirect Host(New nexthop: 192.168.10.3)
64 bytes from 10.77.0.1: icmp_seq=3 ttl=64 time=3.02 ms
3 packets transmitted, 3 received, 0% packet loss, time 2006ms
10.77.0.1 via 192.168.10.3 dev eth0 src 192.168.10.20 uid 0
    cache <redirected> expires 299sec
```

Redirected, although `all` is 0! On a machine that is no router, one of the two is enough to say yes. So both must say no:

```text
laptop$ sysctl -w net.ipv4.conf.eth0.accept_redirects=0; ip route flush cache
net.ipv4.conf.eth0.accept_redirects = 0
laptop$ ping -c 3 10.77.0.1 | grep -E "ttl|loss|Redirect"; ip route get 10.77.0.1
64 bytes from 10.77.0.1: icmp_seq=1 ttl=64 time=1.75 ms
From 192.168.10.1: icmp_seq=2 Redirect Host(New nexthop: 192.168.10.3)
64 bytes from 10.77.0.1: icmp_seq=2 ttl=64 time=1.90 ms
From 192.168.10.1: icmp_seq=3 Redirect Host(New nexthop: 192.168.10.3)
64 bytes from 10.77.0.1: icmp_seq=3 ttl=64 time=2.35 ms
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
10.77.0.1 via 192.168.10.1 dev eth0 src 192.168.10.20 uid 0
    cache
```

The letters still come, and the laptop stays with `via 192.168.10.1`. Everything arrives, by the small detour. If you don't like the detour, write the route down yourself, and gw has no reason to write letters any more:

```text
laptop$ ip route add 10.77.0.0/24 via 192.168.10.3; ping -c 3 10.77.0.1 | grep -E "ttl|loss|Redirect"
64 bytes from 10.77.0.1: icmp_seq=1 ttl=64 time=0.710 ms
64 bytes from 10.77.0.1: icmp_seq=2 ttl=64 time=0.523 ms
64 bytes from 10.77.0.1: icmp_seq=3 ttl=64 time=0.505 ms
3 packets transmitted, 3 received, 0% packet loss, time 2006ms
```

To keep it after a restart, put these lines into the file `/etc/sysctl.d/60-no-redirects.conf`, and load it with `sudo sysctl --system`. `default` is for cards that appear later. The last two lines are for IPv6, which has the same letter with another number. `all` is not among them, because for IPv6 only the card's own switch counts:

```ini
net.ipv4.conf.all.accept_redirects = 0
net.ipv4.conf.default.accept_redirects = 0
net.ipv4.conf.eth0.accept_redirects = 0
net.ipv6.conf.default.accept_redirects = 0
net.ipv6.conf.eth0.accept_redirects = 0
```

**How do you notice a false one?** Your network either has redirects for a good reason, or it has none. So look once on a quiet day, for some minutes, and then you know what is normal:

```text
laptop$ timeout 6 tcpdump -l -t -e -n -i eth0 "icmp[0] == 5"
02:00:00:00:10:01 > 02:00:00:00:10:20, ethertype IPv4 (0x0800), length 126: 192.168.10.1 > 192.168.10. …
```

`-e` shows the hardware address of the writer, `02:00:00:00:10:01`. That is gw's own card. If the letter says "I am 192.168.10.1" and comes from another card, it is a lie, and the switch tells you [behind which port](/networking/link/switching/) this card is. The opposite proves nothing: a hardware address is copied in ten seconds. If the address is right and you still don't trust the letter, ask the router itself whether it has a route to this place, and look whether the address [jumps between two ports](/networking/link/switching/#an-address-that-jumps).

## Build it by hand

You will build ICMP messages down to the last bit, let routers send them, and write a traceroute that reads them. It is about 90 lines.

### Build 1: A message with a checksum

```python
import struct


def checksum(data: bytes) -> int:
    data += bytes(len(data) % 2)                                    # an odd byte gets a zero beside it
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def icmp(kind: int, code: int, rest: bytes, body: bytes = b"") -> bytes:
    raw = struct.pack("!BBH", kind, code, 0) + rest + body
    return raw[:2] + struct.pack("!H", checksum(raw)) + raw[4:]


def ip(src: str, dst: str, protocol: int, ttl: int, payload: bytes) -> bytes:
    addr = lambda t: bytes(map(int, t.split(".")))
    return struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(payload), 0, 0, ttl, protocol, 0, addr(src), addr(dst)) + payload
```

`struct` packs numbers into bytes: `B` is one byte, `H` two, `4s` four bytes as they are, and `!` means the order that networks use. The checksum is computed with zeros in its own place and then written in. The receiver adds up everything, checksum included, and gets zero if nothing has changed.

### Build 2: The error quotes its cause

```python
def error(router: str, kind: int, code: int, offender: bytes, extra: bytes = b"\0" * 4) -> bytes:
    """An error message carries the start of the packet that caused it."""
    sender = ".".join(map(str, offender[12:16]))
    return ip(router, sender, 1, 64, icmp(kind, code, extra, offender[:28]))
```

28 bytes: 20 for the old IP header and 8 for what follows. `extra` is where "too big" puts the size that fits.

### Build 3: A path

```python
class Path:
    """Routers in a row, and one machine at the end."""

    def __init__(self, routers: list[str], target: str, silent: tuple[str, ...] = (), ports: tuple[int, ...] = ()) -> None:
        self.routers, self.target, self.silent, self.ports = routers, target, silent, ports

    def send(self, packet: bytes) -> bytes | None:
        ttl = packet[8]
        for router in self.routers:
            ttl -= 1
            if ttl == 0:
                return None if router in self.silent else error(router, 11, 0, packet)
        if packet[9] == 1:                                          # a ping: turn it round
            me = ".".join(map(str, packet[12:16]))
            return ip(self.target, me, 1, 64, icmp(0, 0, packet[24:28], packet[28:]))
        port = struct.unpack("!H", packet[22:24])[0]
        return None if port in self.ports else error(self.target, 3, 3, packet)
```

### Build 4: Read the letter

```python
NAMES = {(0, 0): "echo reply", (3, 0): "net unreachable", (3, 1): "host unreachable", (3, 3): "port unreachable",
         (3, 4): "too big", (3, 13): "forbidden by a rule", (11, 0): "time exceeded"}


def read(reply: bytes) -> tuple[str, str, int]:
    """Who says what, and about which of my packets?"""
    who = ".".join(map(str, reply[12:16]))
    kind, code = reply[20], reply[21]
    if kind == 0:
        number = struct.unpack("!H", reply[26:28])[0]               # the ping's sequence number
    else:
        quoted = reply[28:]                                         # my own packet comes back
        place = 26 if quoted[9] == 1 else 22                        # a ping's number, or the destination port
        number = struct.unpack("!H", quoted[place:place + 2])[0]
    return who, NAMES[kind, code], number
```

`quoted` is our own packet, or its beginning. Without it, we would know that *something* died, but not what. Its byte 9 is the protocol, and 1 is ICMP. A ping has no ports, but it has a number.

### Build 5: Traceroute

```python
def traceroute(path: Path, target: str, most: int = 8) -> None:
    for ttl in range(1, most + 1):
        port = 33433 + ttl                                          # a port nobody uses, new each time
        probe = ip("192.168.10.20", target, 17, ttl, struct.pack("!HHHH", 50000, port, 8, 0))
        reply = path.send(probe)
        if reply is None:
            print(f"  {ttl}  *")
            continue
        who, says, about = read(reply)
        print(f"  {ttl}  {who:14} {says}, about port {about}")
        if says == "port unreachable":
            return
```

Each probe goes to a new port. The answers may arrive in any order, and the quoted port says which probe each one is about.

### Build 6: Use it

```python
routers = ["192.168.10.1", "203.0.113.1", "198.51.100.2"]
path = Path(routers, "192.0.2.80")

ping = ip("192.168.10.20", "192.0.2.80", 1, 64, icmp(8, 0, struct.pack("!HH", 77, 1), b"hello"* 2))
print("ping:", read(path.send(ping)), "checksum ok:", checksum(path.send(ping)[20:]) == 0)
print("traceroute:")
traceroute(path, "192.0.2.80")
print("traceroute, when one router keeps quiet:")
traceroute(Path(routers, "192.0.2.80", silent=("203.0.113.1",)), "192.0.2.80")
```

Put the six pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

### Check it

```text
ping: ('192.0.2.80', 'echo reply', 1) checksum ok: True
traceroute:
  1  192.168.10.1   time exceeded, about port 33434
  2  203.0.113.1    time exceeded, about port 33435
  3  198.51.100.2   time exceeded, about port 33436
  4  192.0.2.80     port unreachable, about port 33437
traceroute, when one router keeps quiet:
  1  192.168.10.1   time exceeded, about port 33434
  2  *
  3  198.51.100.2   time exceeded, about port 33436
  4  192.0.2.80     port unreachable, about port 33437
```

- The last line is a different message from the others. That is how traceroute knows that it can stop.
- A silent router is a star, and the packets go through it all the same.
- **Break it on purpose:** make `error` quote only the first 20 bytes (`offender[:20]`). The program fails in `read`. The router's letter arrives, and nobody can say which packet it belongs to.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Let the routers limit themselves to one message per second. What does a fast traceroute show? (Send three probes for each hop, as the real tool does, a tenth of a second apart. Every machine answers the first one and keeps quiet for the other two, so every line looks like `1  192.168.10.1  *  *`. It reads like two packets in three lost at every hop, and nothing is lost.)
2. Add an MTU to each link and send "too big" with the size. Then write path MTU discovery in ten lines. (With 1,400 bytes behind the second router and 1,280 behind the third: `203.0.113.1 says too big, 1400 fits`, then `198.51.100.2 says too big, 1280 fits`, then `1280: arrived`.)
3. Add a second path between two routers and let every packet choose by its port. What does your traceroute show now? Real ones have the same problem. (With three probes for each hop, the second line shows two routers: `2  203.0.113.1  203.0.113.9  203.0.113.1`. Each probe has another port and may take another way. If each way has two routers or more, a traceroute can mix them and show a path that no packet ever takes. The tool `paris-traceroute` keeps the ports the same for all its probes for this reason.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
class Limited(Path):
    """1. Every machine writes at most one letter a second."""

    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        self.clock, self.last = 0.0, {}

    def send(self, packet: bytes) -> bytes | None:
        reply = super().send(packet)
        if reply is None or reply[20] == 0:          # nothing, or an echo
            return reply
        who = reply[12:16]
        if self.clock - self.last.get(who, -9.0) < 1.0:
            return None                              # too soon: no letter
        self.last[who] = self.clock
        return reply


def three_each(path: Path, target: str, gap: float = 0.1) -> None:
    """A traceroute as the real one: three probes for every hop."""
    port = 33434
    for ttl in range(1, 9):
        said = []
        for _ in range(3):
            probe = ip("192.168.10.20", target, 17, ttl,
                       struct.pack("!HHHH", 50000, port, 8, 0))
            reply = path.send(probe)
            said.append("*" if reply is None else read(reply)[0])
            port += 1
            if hasattr(path, "clock"):
                path.clock += gap
        print(f"   {ttl}  " + "  ".join(said))
        if target in said:
            return


class Narrow(Path):
    """2. The cable behind some routers takes smaller packets."""

    def __init__(self, routers: list[str], target: str, behind: dict) -> None:
        super().__init__(routers, target)
        self.behind = behind

    def send(self, packet: bytes) -> bytes | None:
        for router in self.routers:
            fits = self.behind.get(router, 1500)
            if len(packet) > fits:
                size = struct.pack("!HH", 0, fits)
                return error(router, 3, 4, packet, size)
        return super().send(packet)


def discover(path: Path, target: str) -> int:
    size = 1500
    while True:
        udp = struct.pack("!HHHH", 50000, 33434, 8, 0)
        probe = ip("192.168.10.20", target, 17, 64, udp + bytes(size - 28))
        reply = path.send(probe)
        who, says, _ = read(reply)
        if says != "too big":
            print(f"   {size}: arrived")
            return size
        size = struct.unpack("!H", reply[26:28])[0]
        print(f"   {who} says too big, {size} fits")


class TwoWays(Path):
    """3. Two routers side by side. The port decides which one."""

    def send(self, packet: bytes) -> bytes | None:
        port = struct.unpack("!H", packet[22:24])[0]
        twin = "203.0.113.1" if port % 2 else "203.0.113.9"
        way = [twin if r == "203.0.113.1" else r for r in self.routers]
        return Path(way, self.target).send(packet)


if __name__ == "__main__":
    routers = ["192.168.10.1", "203.0.113.1", "198.51.100.2"]
    print("1. three quick probes for every hop")
    three_each(Limited(routers, "192.0.2.80"), "192.0.2.80")
    print("2. the path's limit")
    narrow = {"203.0.113.1": 1400, "198.51.100.2": 1280}
    discover(Narrow(routers, "192.0.2.80", narrow), "192.0.2.80")
    print("3. two ways at the second hop")
    three_each(TwoWays(routers, "192.0.2.80"), "192.0.2.80")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
when a packet cannot be delivered:
  if it is itself an ICMP error: say nothing
  if I sent too many of these lately: say nothing
  message = type, code, extra + the packet's IP header + its next 8 bytes
  send it to the packet's source address

traceroute(target):
  for ttl in 1, 2, 3, ...:
    send a probe with this ttl to an unused port
    wait for a letter; its sender is hop number ttl
    if the letter says "port unreachable": arrived, stop
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import struct


def checksum(data: bytes) -> int:
    data += bytes(len(data) % 2)                                    # an odd byte gets a zero beside it
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def icmp(kind: int, code: int, rest: bytes, body: bytes = b"") -> bytes:
    raw = struct.pack("!BBH", kind, code, 0) + rest + body
    return raw[:2] + struct.pack("!H", checksum(raw)) + raw[4:]


def ip(src: str, dst: str, protocol: int, ttl: int, payload: bytes) -> bytes:
    addr = lambda t: bytes(map(int, t.split(".")))
    return struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(payload), 0, 0, ttl, protocol, 0, addr(src), addr(dst)) + payload


def error(router: str, kind: int, code: int, offender: bytes, extra: bytes = b"\0" * 4) -> bytes:
    """An error message carries the start of the packet that caused it."""
    sender = ".".join(map(str, offender[12:16]))
    return ip(router, sender, 1, 64, icmp(kind, code, extra, offender[:28]))


class Path:
    """Routers in a row, and one machine at the end."""

    def __init__(self, routers: list[str], target: str, silent: tuple[str, ...] = (), ports: tuple[int, ...] = ()) -> None:
        self.routers, self.target, self.silent, self.ports = routers, target, silent, ports

    def send(self, packet: bytes) -> bytes | None:
        ttl = packet[8]
        for router in self.routers:
            ttl -= 1
            if ttl == 0:
                return None if router in self.silent else error(router, 11, 0, packet)
        if packet[9] == 1:                                          # a ping: turn it round
            me = ".".join(map(str, packet[12:16]))
            return ip(self.target, me, 1, 64, icmp(0, 0, packet[24:28], packet[28:]))
        port = struct.unpack("!H", packet[22:24])[0]
        return None if port in self.ports else error(self.target, 3, 3, packet)


NAMES = {(0, 0): "echo reply", (3, 0): "net unreachable", (3, 1): "host unreachable", (3, 3): "port unreachable",
         (3, 4): "too big", (3, 13): "forbidden by a rule", (11, 0): "time exceeded"}


def read(reply: bytes) -> tuple[str, str, int]:
    """Who says what, and about which of my packets?"""
    who = ".".join(map(str, reply[12:16]))
    kind, code = reply[20], reply[21]
    if kind == 0:
        number = struct.unpack("!H", reply[26:28])[0]               # the ping's sequence number
    else:
        quoted = reply[28:]                                         # my own packet comes back
        place = 26 if quoted[9] == 1 else 22                        # a ping's number, or the destination port
        number = struct.unpack("!H", quoted[place:place + 2])[0]
    return who, NAMES[kind, code], number


def traceroute(path: Path, target: str, most: int = 8) -> None:
    for ttl in range(1, most + 1):
        port = 33433 + ttl                                          # a port nobody uses, new each time
        probe = ip("192.168.10.20", target, 17, ttl, struct.pack("!HHHH", 50000, port, 8, 0))
        reply = path.send(probe)
        if reply is None:
            print(f"  {ttl}  *")
            continue
        who, says, about = read(reply)
        print(f"  {ttl}  {who:14} {says}, about port {about}")
        if says == "port unreachable":
            return


if __name__ == "__main__":
    routers = ["192.168.10.1", "203.0.113.1", "198.51.100.2"]
    path = Path(routers, "192.0.2.80")

    ping = ip("192.168.10.20", "192.0.2.80", 1, 64, icmp(8, 0, struct.pack("!HH", 77, 1), b"hello"* 2))
    print("ping:", read(path.send(ping)), "checksum ok:", checksum(path.send(ping)[20:]) == 0)
    print("traceroute:")
    traceroute(path, "192.0.2.80")
    print("traceroute, when one router keeps quiet:")
    traceroute(Path(routers, "192.0.2.80", silent=("203.0.113.1",)), "192.0.2.80")
```

</div>
</div>

## When it breaks

| What you see | Who says it | What it means |
| --- | --- | --- |
| `Destination Host Unreachable` from your own address | You | The neighbour that should get the packet does not answer ARP: the target, or your router if the target is far away. `ip neigh` shows which. Wrong mask, wrong default route, or the machine is off |
| `Destination Host Unreachable` from a router | The router behind "From" | The neighbour that should get the packet next does not answer. At the last router, the network is right and the machine is missing. At a router before that, the next router is missing. (A line of the type `unreachable` makes a router say the same) |
| `Destination Net Unreachable` | A router on the way | It has no route |
| `Time to live exceeded` in a normal ping | A router on the way | A routing loop |
| `Packet filtered`, or "admin prohibited" | A firewall | A rule forbids it |
| `Redirect Host` between the answers | Your router | It had to pass your packet to a neighbour of yours. Your mask is too long, or another router on your cable is the better way |
| Of two equal machines, one can't reach a network, for some minutes, and its routing table is right | The machine | It has followed a redirect to a router that is gone. `ip route get ADDRESS` shows `<redirected>`. Repair: `ip route flush cache`, and switch redirects off |
| `Connection refused` from a UDP program | The machine | Its port is closed |
| Nothing at all | Nobody | Machine off, dropped by a firewall, or no way back |

## Check yourself

<details class="check">
<summary>You have set <code>net.ipv4.conf.all.accept_redirects = 0</code> on a server. A week later <code>ip route get</code> shows <code>&lt;redirected&gt;</code>. How can that be?</summary>
<p>On a machine that doesn't route, a yes from <code>all</code> <em>or</em> from the card is enough. The card still says 1. Set it for the card too, and for <code>default</code>, so that a new card doesn't bring it back. And test it: this setting looks right in the file and does nothing.</p>
</details>

<details class="check">
<summary>You ping 10.4.7.9 and get "From 10.4.0.1: Destination Host Unreachable". Which parts of the network are proven to work?</summary>
<p>Everything up to 10.4.0.1, in both directions: your cable, the routes to that router and the routes back. The fault is right behind it. If 10.4.0.1 is the last router, which its address suggests, then 10.4.7.9 is off, has another address, or is in another VLAN. If there is one more router on the way, that router does not answer.</p>
</details>

<details class="check">
<summary>A program sends UDP to a server and gets "connection refused" at once. How can that be, when UDP has no connections?</summary>
<p>The server's machine answered with ICMP port unreachable. The message quotes the packet, so the sending kernel finds the program and gives it the error "connection refused". The machine is reachable, and nothing listens on that port.</p>
</details>

<details class="check">
<summary>Your traceroute shows hops 1 to 5, then only stars up to 30. But the website opens. Explain.</summary>
<p>From hop 6 on, something drops the probes or the answers, often a firewall in front of the website which lets in only TCP to port 443. Try a traceroute that uses TCP to that port. The stars say only that nobody wrote back.</p>
</details>

<details class="check">
<summary>Why does nobody send an ICMP error about a lost ICMP error?</summary>
<p>Because it could go on for ever. Two routers with a broken route would bury each other in complaints about complaints. The rule is that an error never causes an error.</p>
</details>
