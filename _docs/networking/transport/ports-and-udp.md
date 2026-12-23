---
title: "Ports and UDP"
description: A packet has reached the right machine, on which two hundred programs are running. Who gets it? Learn what a port really is, and meet the protocol that adds nothing else.
level: Beginner
time: 20 min
prereqs:
  - /networking/ip/the-ip-packet/
next:
  - /networking/transport/tcp-connections/
  - /networking/tools/ss/
---

## The problem

A packet arrives at your laptop. The address is right, so IP's work is done. But your laptop runs a browser with thirty open pages, a music player, a chat program and a backup, and all of them are talking to the network at this moment.

The packet says "192.168.10.20", and that is all of them. **Which program is this packet for?**

## Building the idea

### Step 1: A number for the door

An address leads to a building. To reach a person in it, you also need the number of the door. In a network this number is the **port**, from 0 to 65535. Every packet of a program carries two of them: the port it comes from and the port it goes to.

A port is not a thing in the hardware. It is a number in the packet's header, and an entry in a table of the kernel: *whatever comes for port 53 belongs to this program*. The program's end of such an arrangement is called a **socket**.

### Step 2: Known doors and random doors

When you call a server, you must know its door in advance. So the common services have fixed numbers that everybody knows:

| Port | Service | Port | Service |
| --- | --- | --- | --- |
| 22 | SSH | 123 | NTP, the time |
| 25 | Mail between servers | 443 | HTTPS |
| 53 | DNS | 445 | SMB, Windows file sharing |
| 67, 68 | DHCP | 2049 | NFS |
| 80 | HTTP | 3306, 5432 | MySQL, PostgreSQL |

It is a custom and not a law. A web server can run on port 8080 or 9999, if the visitor knows it.

Your own side needs a door too, for the answers. Its number does not matter, so the kernel takes any free one. On Linux it is one from 32768 to 60999. These are called **ephemeral ports**, because they are gone as soon as the program is done.

On Linux and most Unix systems, only the administrator may open ports below 1024.

### Step 3: Who is it for?

A server program tells the kernel "I want everything for port 53". This is called *binding*. A client says "I am talking to 192.0.2.53, port 53". That is *connecting*.

For each packet that comes in, the kernel looks for the entry that fits best. An entry that also names the other side beats one that names only the port. So a hundred programs can each have their own conversation with the same server.

If nobody fits, the kernel answers with an ICMP message, *port unreachable*.

A server also chooses **on which address** it listens. This is a common trap:

| Listens on | Who can reach it |
| --- | --- |
| `0.0.0.0:80`, or `*:80` | Everybody, on all addresses of the machine |
| `192.168.10.30:80` | Those who use this address |
| `127.0.0.1:80` | Only programs on the machine itself |

Many programs listen on 127.0.0.1 when they are first installed, for safety. The service runs, and you can test it on the machine, but nobody else reaches it.

### Step 4: UDP adds nothing else

**UDP** is IP plus ports. Its header has eight bytes: two ports, a length, and a checksum.

It makes no promises. Packets can be lost, come twice, or in another order, and nobody tells the program. In exchange there is no delay. No connection has to be opened. The first packet already carries the question.

### Step 5: When is that good?

- **One question, one answer.** DNS is like that. If no answer comes within a second, ask again.
- **Late is as bad as lost.** In a phone call, a piece of sound that comes half a second late is of no use. Waiting for it would only hold up what follows.
- **Many receivers at once.** [Multicast](/networking/ip/broadcast-multicast-anycast/) works only this way.
- **Someone wants to build something better on top.** [QUIC](/networking/transport/quic/) runs over UDP and brings all its own promises.

In every case, the *program* takes care of losses, in the way that suits it.

### Step 6: What can go wrong

A program that is too slow loses packets on its own machine. The kernel keeps a small box for each socket. If the box is full, further packets are thrown away, with no sign on the network at all. Only a counter goes up.

And since there is no opening ceremony, anybody can write a false sender on a UDP packet. An attacker sends a small question to thousands of DNS servers, with *your* address as the sender, and they all send their large answers to you. This is called **amplification**, and the reason why open UDP services on the internet are a danger to others.

## What people get wrong

- **"Port 80 is open, so it is a web server."** Open means that some program listens there. Which one it is, only its answer tells you.
- **"A closed port is dangerous."** A port is not a hole. If no program listens, there is nothing to attack.
- **"The client uses port 443 too."** Only the server's side is 443. The client's port is random.
- **"UDP is faster than TCP."** Its first packet is. For a large file, someone still has to deal with losses and with the speed, and then the difference is gone.
- **"Netstat shows UDP as connected."** UDP has no connections. At most, a socket remembers whom it talks to.

## Try it yourself

{% include viz.html type="packet-bytes" packet="dns" title="A question over UDP, byte by byte" %}

1. Find the UDP header. How many bytes of this packet are not the question itself?
2. Find the two ports. Which one belongs to the service, and which one is random?
3. Look at the checksum. What does it protect that the one of the frame does not?

## See it for real

Which programs on web are waiting for something? Ask with [ss](/networking/tools/ss/):

```text
web$ ss -tlnp
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      511          0.0.0.0:443       0.0.0.0:*    users:(("nginx",pid=14348,fd=7),("nginx",pid=14347,fd=7))
LISTEN 0      511          0.0.0.0:80        0.0.0.0:*    users:(("nginx",pid=14348,fd=5),("nginx",pid=14347,fd=5))
```

One program, nginx, listens on 443 and 80 on all addresses.

Now a service that listens on the wrong one. After `break localhost-only`, web's own view:

```text
web$ ss -ltn
State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
LISTEN 0      511        127.0.0.1:80        0.0.0.0:*
LISTEN 0      511        127.0.0.1:443       0.0.0.0:*
```

Everything looks healthy, and from the laptop:

```text
laptop$ nc -vz -w 3 192.0.2.80 443
nc: connect to 192.0.2.80 port 443 (tcp) failed: Connection refused
```

"Refused" came at once, so the machine is there, and nobody is listening *on that address*. One word in a configuration file, and it is one of the most common faults of new servers.

UDP to a port where nobody lives:

```text
laptop$ tcpdump -t -n -i eth0 udp
IP 192.168.10.20.45536 > 192.0.2.80.7777: UDP, length 3
IP 192.0.2.80 > 192.168.10.20: ICMP 192.0.2.80 udp port 7777 unreachable, length 39
```

And whether your machine is losing UDP packets because a program is too slow:

```bash
nstat -az UdpInErrors UdpRcvbufErrors     # Linux
netstat -s -p udp                         # macOS: look for "full socket buffers"
```

## Build it by hand

You will build the kernel's table of sockets, and let it decide for each packet who gets it. It is about 60 lines.

### Build 1: The UDP header

```python
def checksum(data: bytes) -> int:
    if len(data) % 2:
        data += b"\0"
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF or 0xFFFF


def udp(src: str, sport: int, dst: str, dport: int, body: bytes) -> bytes:
    """Eight bytes of header. The checksum also covers the two IP addresses."""
    ends = bytes(map(int, f"{src}.{dst}".split(".")))
    size = 8 + len(body)
    head = struct.pack("!HHHH", sport, dport, size, 0)
    total = checksum(ends + struct.pack("!HH", 17, size) + head + body)
    return head[:6] + struct.pack("!H", total) + body
```

The checksum covers more than the packet's own bytes. The two IP addresses are counted too. So a packet that was delivered to the wrong machine by mistake does not pass the check.

### Build 2: Sockets and a machine

```python
class Socket:
    def __init__(self, program: str, local: tuple[str, int], peer: tuple[str, int] | None = None, room: int = 3) -> None:
        self.program, self.local, self.peer = program, local, peer
        self.box: deque[bytes] = deque()
        self.room, self.dropped = room, 0


class Machine:
    def __init__(self, address: str) -> None:
        self.address = address
        self.sockets: list[Socket] = []
        self.next_free = 32768
```

### Build 3: Take a door

```python
def bind(self, program: str, address: str, port: int) -> Socket:
    for s in self.sockets:
        if s.local[1] == port and s.peer is None and (address in ("0.0.0.0", s.local[0]) or s.local[0] == "0.0.0.0"):
            raise OSError(f"address already in use: {port} belongs to {s.program}")
    self.sockets.append(Socket(program, (address, port)))
    return self.sockets[-1]

def connect(self, program: str, peer: tuple[str, int]) -> Socket:
    port, self.next_free = self.next_free, self.next_free + 1      # any free port will do
    self.sockets.append(Socket(program, (self.address, port), peer))
    return self.sockets[-1]
```

`bind` is for servers, which want one particular port. `connect` is for clients, which take any.

### Build 4: Whose is it?

```python
def arrive(self, src: str, dst: str, packet: bytes) -> str:
    """The kernel's question for every packet: whose is it?"""
    sport, dport, size, _ = struct.unpack("!HHHH", packet[:8])

    def score(s: Socket) -> int:
        if s.local[1] != dport or s.local[0] not in (dst, "0.0.0.0") or s.peer not in (None, (src, sport)):
            return -1
        return (s.peer is not None) * 2 + (s.local[0] == dst)       # the most exact one wins

    best = max(self.sockets, key=score, default=None)
    if best is None or score(best) < 0:
        return "nobody: send 'port unreachable'"
    if len(best.box) >= best.room:
        best.dropped += 1
        return f"{best.program}: its box is full, dropped"
    best.box.append(packet[8:size])
    return best.program
```

The most exact entry wins. It is the same thought as the longest prefix in routing.

### Check it

```text
error: address already in use: 53 belongs to dns
packets from the laptop
  to 192.0.2.53:53     dns
  to 192.0.2.53:9125   nobody: send 'port unreachable'
  to 192.0.2.53:7777   nobody: send 'port unreachable'
two programs on the laptop ask the same server
  an answer to port 32769 is for: mail
  an answer to port 32768 is for: browser
  the same port, from a stranger: nobody: send 'port unreachable'
a program that is too slow
  to 192.0.2.53:53     dns
  to 192.0.2.53:53     dns
  to 192.0.2.53:53     dns: its box is full, dropped
  to 192.0.2.53:53     dns: its box is full, dropped
header: 9c 40 00 35 00 0d 92 9a
```

- `metrics` listens on 127.0.0.1 only. A packet to the outside address does not find it, although the port is right.
- An answer from a stranger to a busy port is not accepted, because the socket knows whom it is talking to. A DNS program that skips this check can be fed lies.
- **Break it on purpose:** return 0 for everything that fits in `score`, whether exact or not. Then bind a program to port 32768 on the laptop, before the browser connects. It now receives the browser's answers.

### Take it further

1. Let several programs share one port, and spread the packets among them by the sender's address. Linux can do that (`SO_REUSEPORT`), and large DNS servers use it.
2. Send real packets: Python's `socket` module with `SOCK_DGRAM` takes ten lines for a server that answers each packet with the time.
3. Write a client that asks again after one second if no answer comes, and gives up after three tries. How does it recognise a late answer to its first question?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
when a UDP packet arrives:
  if the checksum is wrong: drop it
  among all sockets with this port:
    leave out those that listen on another address
    leave out those that are talking to somebody else
    prefer the ones that name the other side, then those that name my address
  if none is left: send ICMP "port unreachable"
  else if its box is full: drop it, count it
  else: put it in the box and wake the program
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import struct
from collections import deque


def checksum(data: bytes) -> int:
    if len(data) % 2:
        data += b"\0"
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF or 0xFFFF


def udp(src: str, sport: int, dst: str, dport: int, body: bytes) -> bytes:
    """Eight bytes of header. The checksum also covers the two IP addresses."""
    ends = bytes(map(int, f"{src}.{dst}".split(".")))
    size = 8 + len(body)
    head = struct.pack("!HHHH", sport, dport, size, 0)
    total = checksum(ends + struct.pack("!HH", 17, size) + head + body)
    return head[:6] + struct.pack("!H", total) + body


class Socket:
    def __init__(self, program: str, local: tuple[str, int], peer: tuple[str, int] | None = None, room: int = 3) -> None:
        self.program, self.local, self.peer = program, local, peer
        self.box: deque[bytes] = deque()
        self.room, self.dropped = room, 0


class Machine:
    def __init__(self, address: str) -> None:
        self.address = address
        self.sockets: list[Socket] = []
        self.next_free = 32768

    def bind(self, program: str, address: str, port: int) -> Socket:
        for s in self.sockets:
            if s.local[1] == port and s.peer is None and (address in ("0.0.0.0", s.local[0]) or s.local[0] == "0.0.0.0"):
                raise OSError(f"address already in use: {port} belongs to {s.program}")
        self.sockets.append(Socket(program, (address, port)))
        return self.sockets[-1]

    def connect(self, program: str, peer: tuple[str, int]) -> Socket:
        port, self.next_free = self.next_free, self.next_free + 1      # any free port will do
        self.sockets.append(Socket(program, (self.address, port), peer))
        return self.sockets[-1]

    def arrive(self, src: str, dst: str, packet: bytes) -> str:
        """The kernel's question for every packet: whose is it?"""
        sport, dport, size, _ = struct.unpack("!HHHH", packet[:8])

        def score(s: Socket) -> int:
            if s.local[1] != dport or s.local[0] not in (dst, "0.0.0.0") or s.peer not in (None, (src, sport)):
                return -1
            return (s.peer is not None) * 2 + (s.local[0] == dst)       # the most exact one wins

        best = max(self.sockets, key=score, default=None)
        if best is None or score(best) < 0:
            return "nobody: send 'port unreachable'"
        if len(best.box) >= best.room:
            best.dropped += 1
            return f"{best.program}: its box is full, dropped"
        best.box.append(packet[8:size])
        return best.program


if __name__ == "__main__":
    server = Machine("192.0.2.53")
    server.bind("dns", "0.0.0.0", 53)
    server.bind("metrics", "127.0.0.1", 9125)
    try:
        server.bind("second dns", "0.0.0.0", 53)
    except OSError as e:
        print("error:", e)

    def send(dst: str, port: int, sport: int = 40000) -> None:
        packet = udp("192.168.10.20", sport, dst, port, b"hello")
        print(f"  to {dst}:{port:<6} {server.arrive('192.168.10.20', dst, packet)}")

    print("packets from the laptop")
    send("192.0.2.53", 53)
    send("192.0.2.53", 9125)
    send("192.0.2.53", 7777)

    print("two programs on the laptop ask the same server")
    laptop = Machine("192.168.10.20")
    a, b = laptop.connect("browser", ("192.0.2.53", 53)), laptop.connect("mail", ("192.0.2.53", 53))
    for s in (b, a):
        answer = udp("192.0.2.53", 53, *s.local, b"answer")
        print(f"  an answer to port {s.local[1]} is for:", laptop.arrive("192.0.2.53", laptop.address, answer))
    fake = udp("198.51.100.66", 53, *a.local, b"lies")
    print("  the same port, from a stranger:", laptop.arrive("198.51.100.66", laptop.address, fake))

    print("a program that is too slow")
    for _ in range(4):
        send("192.0.2.53", 53)
    print("header:", udp("192.168.10.20", 40000, "192.0.2.53", 53, b"hello")[:8].hex(" "))
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| `Address already in use` | Another program has the port | `ss -lnp` shows which one |
| Works on the machine, refused from outside | It listens on 127.0.0.1 | `ss -lnt`, first address column |
| `Permission denied` when binding | A port below 1024 without rights | Use a higher port, or give the program the right |
| UDP: no answer and no error | Lost, dropped by a firewall, or the program ignored it | tcpdump on both sides |
| Gaps in sound or metrics under load | The program's box is full | `nstat -az UdpRcvbufErrors` |
| `Cannot assign requested address` when connecting | All ephemeral ports to this target are in use | `ss -s`, and look for many `TIME-WAIT` |

## Check yourself

<details class="check">
<summary>Your browser has ten connections to the same web server. How does your kernel know which answer belongs to which?</summary>
<p>Each connection has its own random port on your side. The server's address and port are the same in all ten, and your port is different.</p>
</details>

<details class="check">
<summary>A database runs on a server. `ss` shows 127.0.0.1:5432. A colleague opens port 5432 in the firewall, and it still does not work. Why?</summary>
<p>The firewall was not the problem, or not the only one. The database accepts only connections from its own machine. It has to be told to listen on another address, and then the firewall matters.</p>
</details>

<details class="check">
<summary>Why does DNS use UDP and not first open a connection?</summary>
<p>It is one short question and one short answer. Opening a connection would cost a round trip more, and the server would have to remember something about millions of clients. If a packet is lost, the client simply asks again. For long answers, DNS does change to TCP.</p>
</details>

<details class="check">
<summary>You send a UDP packet and hear nothing. List what may have happened.</summary>
<p>The question was lost. The machine does not exist. A firewall dropped it. The program got it and does not care to answer. The answer was lost. Or it was blocked on the way back. If the port were simply closed, you would usually have got "port unreachable".</p>
</details>
