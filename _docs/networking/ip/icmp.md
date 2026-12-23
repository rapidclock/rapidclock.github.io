---
title: "ICMP"
description: When a packet dies on the way, somebody usually writes to the sender and says why. Learn to read these letters. Ping and traceroute are built from nothing else.
level: Beginner
time: 25 min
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
| 3, 1 | host unreachable | The last router asked for the machine with ARP, and nobody answered |
| 3, 3 | port unreachable | The machine is there. No program listens on that UDP port |
| 3, 4 | fragmentation needed | Too big for the next link, and may not be cut. It says which size fits |
| 3, 13 | administratively prohibited | A firewall said no, and was honest about it |
| 11, 0 | time exceeded | The TTL reached zero here |
| 8, 0 and 0, 0 | echo request and echo reply | Ping, and its answer |

Read the list once more as a story of how far the packet came. *Net unreachable*: it got stuck on the way. *Host unreachable*: it reached the last street, and the house is dark. *Port unreachable*: it reached the house, and nobody there does that job. Each one is a step closer to working.

### Step 3: Which packet are we talking about?

Your laptop has forty conversations going. A letter that says "port unreachable" is of no use if it does not say *whose*. So an error message contains the beginning of the packet that caused it: its IP header and at least the next 8 bytes. The ports are in those 8 bytes. That is enough to find the program and tell it.

This is why a router that translates addresses has to look inside ICMP messages too, and why a firewall can tell that an ICMP error belongs to a connection you started.

### Step 4: Ping is an echo

Two message types are not errors. You send an **echo request** with some bytes in it, and the other machine's kernel sends the same bytes back as an **echo reply**. No program is needed on the other side. That is the whole of [ping](/networking/tools/ping/).

So a reply proves that the machine is on, that its address is right, and that routing works in both directions. It proves nothing about the web server on it.

### Step 5: Traceroute is a trick

There is no message that asks "which way did you come?". But there is a TTL, and there is a message that gets sent when it runs out.

So send a packet with TTL 1. The first router lowers it to zero, drops it and writes to you. You now know the first router's address. Send another with TTL 2, and the second router writes. Go on until the destination itself answers.

[Traceroute](/networking/tools/traceroute/) is a series of packets that are meant to die, one step further each time. It works with any kind of packet. On Linux it sends UDP to a port that nobody uses, so the destination answers "port unreachable", and that is how it knows that it has arrived.

### Step 6: Why the letter may never come

You cannot count on it.

- **Some machines keep quiet on purpose.** Many firewalls drop packets without a word, so that a stranger learns nothing.
- **Routers limit it.** Writing letters is work for the router's slow main processor. It writes a few per second and lets the rest go. A router that shows 30 % loss in a traceroute, while everything behind it shows 0 %, is just busy with better things.
- **There are no letters about letters.** An error about an error could go on for ever, so it is forbidden.
- **The letter can get lost too,** or be stopped by a firewall whose owner believes that ICMP is dangerous.

That last belief does real damage. If "fragmentation needed" is blocked, big packets vanish and small ones work. The connection opens, the login works, and the first long page hangs. This is the [MTU black hole](/networking/ip/the-ip-packet/).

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

This is what such a message looks like inside. Look for the quoted packet:

{% include viz.html type="packet-bytes" packet="icmp" title="An ICMP message, byte by byte" %}

## See it for real

A packet with a TTL of 2 dies at the second router:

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

The office router asked for 192.168.20.9 with ARP, waited about three seconds, and gave up. So routing is fine as far as the last network. The machine is missing.

The same words, with a different address in front, mean something quite different. Here, the laptop has the wrong network mask:

```text
laptop$ ping -c 3 192.168.20.5
PING 192.168.20.5 (192.168.20.5) 56(84) bytes of data.
From 192.168.10.20 icmp_seq=1 Destination Host Unreachable
From 192.168.10.20 icmp_seq=2 Destination Host Unreachable
```

The message comes from 192.168.10.20. That is the laptop. It believes that the file server is on its own cable, asks for it there, and complains to itself. Nothing ever went to the router.

UDP to a port where nobody listens:

```text
laptop$ tcpdump -t -n -i eth0 udp
IP 192.168.10.20.45536 > 192.0.2.80.7777: UDP, length 3
IP 192.0.2.80 > 192.168.10.20: ICMP 192.0.2.80 udp port 7777 unreachable, length 39
```

And an address in a network that does not exist:

```text
laptop$ ping -c 1 -W 1 192.168.30.9
PING 192.168.30.9 (192.168.30.9) 56(84) bytes of data.
From 203.0.113.1 icmp_seq=1 Destination Net Unreachable
```

Four errors, and each of them points to a different place in the network. Learn to look at *who* writes before you look at *what*.

## Build it by hand

You will build ICMP messages down to the last bit, let routers send them, and write a traceroute that reads them. It is about 90 lines.

### Build 1: A message with a checksum

```python
def checksum(data: bytes) -> int:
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

The checksum is computed with zeros in its own place and then written in. The receiver adds up everything, checksum included, and gets zero if nothing has changed.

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
        number = struct.unpack("!H", quoted[22:24])[0]              # its destination port
    return who, NAMES[kind, code], number
```

`quoted` is our own packet, or its beginning. Without it, we would know that *something* died, but not what.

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

1. Let the routers limit themselves to one message per second. What does a fast traceroute show?
2. Add an MTU to each link and send "too big" with the size. Then write path MTU discovery in ten lines.
3. Add a second path between two routers and let every packet choose by its port. What does your traceroute show now? Real ones have the same problem.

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
        number = struct.unpack("!H", quoted[22:24])[0]              # its destination port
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
| `Destination Host Unreachable` from your own address | You | Nobody on your cable answers ARP. Wrong mask, or the machine is off |
| `Destination Host Unreachable` from a router | The last router | The network is right, and the machine is missing |
| `Destination Net Unreachable` | A router on the way | It has no route |
| `Time to live exceeded` in a normal ping | A router on the way | A routing loop |
| `Packet filtered`, or "admin prohibited" | A firewall | A rule forbids it |
| `Connection refused` from a UDP program | The machine | Its port is closed |
| Nothing at all | Nobody | Machine off, dropped by a firewall, or no way back |

## Check yourself

<details class="check">
<summary>You ping 10.4.7.9 and get "From 10.4.0.1: Destination Host Unreachable". Which parts of the network are proven to work?</summary>
<p>Everything up to 10.4.0.1, in both directions: your cable, the routes to that router and the routes back. The fault is in the last network. 10.4.7.9 is off, has another address, or is in another VLAN.</p>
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
