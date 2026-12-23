---
title: "Layers: How a Packet Is Built"
description: Take one real packet apart and find four envelopes inside each other. Know which device reads which one, and you can say where a fault can and cannot be before you touch anything.
level: Beginner
time: 25 min
prereqs:
  - /networking/foundations/what-a-network-does/
next:
  - /networking/foundations/the-lab/
papers:
  - clark-1988
---

## The problem

Your browser wants to send 81 bytes of text to a web server. Think of all that has to be right for it to arrive. The bits have to be turned into electricity or radio. The right device in the room has to pick them up. Ten routers have to know the way. Lost pieces have to be sent again. And at the far end, the text has to reach the web server and not the mail server on the same machine.

You could write one program that does all of it. Then you replace your cable with Wi-Fi, and the program has to change. Someone invents a new kind of application, and it has to solve lost packets all over again.

**How do you split this work so that each part can change without the others noticing?**

## Building the idea

### Step 1: Split by question

Give each part one question, and let it trust the part below for the rest.

| Layer | The question it answers | Its address | What it calls a piece |
| --- | --- | --- | --- |
| Application | What do I want to say? | A name, a page | message |
| **Transport** | Which program, and did everything arrive? | A port, such as 443 | segment (or datagram) |
| **Network** | Which machine in the world? | An IP address | packet |
| **Link** | Which device on this cable? | A hardware address (MAC) | frame |
| Physical | How do I turn bits into a signal? | None | bits |

The browser asks for a page and does not care whether it travels over fibre. The cable carries bits and does not care whether they are a page.

### Step 2: Each layer adds an envelope

How do these parts work together? Each one puts its own notes in front of what it was given, and passes the result down. The notes are a **header**. The act of wrapping is **encapsulation**.

Send the ten bytes `hello, web` from the laptop, and it grows on the way down:

```text
hello, web                                        10 bytes   the message
[UDP  50000 > 7]hello, web                        18 bytes   + 8:  which program
[IP  192.168.10.20 > 192.0.2.80][UDP]hello, web   38 bytes   + 20: which machine
[Ethernet  to the router][IP][UDP]hello, web      52 bytes   + 14: which device next
```

The machine at the other end takes them off in the opposite order. Each layer reads the header that its twin wrote, and hands on what is inside.

### Step 3: Each header says what comes next

How does the receiver know that UDP is inside and not TCP? Every header has a field that names the next one. This is the chain that a tool like Wireshark follows, and you can follow it by hand:

- Ethernet has a **type**: `0x0800` is IPv4, `0x86dd` is IPv6, `0x0806` is ARP.
- IP has a **protocol** number: 6 is TCP, 17 is UDP, 1 is ICMP.
- TCP and UDP have a **port**: 80 is a web server, 53 is DNS.

A port is a number that says which program on the machine a message is for. The machine has one address, and thousands of ports.

### Step 4: One envelope is replaced at every router

This is the step that most people have to read twice, and the one that makes everything later easier.

**The IP header is addressed to the final machine. The Ethernet header is addressed to the next device.** They are different because they answer different questions. When a router gets the frame, it takes the Ethernet header off, reads the IP header to choose a direction, and puts on a new Ethernet header for the next cable.

So on a journey over four cables, the packet has four Ethernet headers, one after another, and one IP header all the way. (There is one common exception. A router that translates addresses, called [NAT](/networking/ip/nat/), rewrites the IP header too. Most home and office routers do.)

### Step 5: Who reads what

Each kind of device looks only as deep as its job needs.

| Device | Reads | So it cannot |
| --- | --- | --- |
| **Switch** | Ethernet | Care about IP addresses |
| **Router** | Ethernet and IP | Tell a web page from an email |
| **Firewall** | and usually ports | See inside encrypted text |
| The two ends | Everything | |

Now turn that round, and you have the most useful tool of this whole track. **If ping to a machine works, then everything up to layer 3 works, in both directions.** The cable, the switches, the routing, the addresses: all proved by one command. Whatever is still broken sits above, in ports, in encryption or in the application. You have just removed most of the suspects.

### Step 6: The seven layers you will hear about

You will hear people say "layer 2" and "layer 7". Those numbers come from the **OSI model**, a plan from about 1980 with seven layers. The internet was built from the simpler set above, often called the **TCP/IP model**. The numbers stayed because they are handy.

| OSI | Name | On the internet |
| --- | --- | --- |
| 7 | Application | HTTP, DNS, SSH |
| 6 | Presentation | No layer of its own. Text encoding and compression live inside the application |
| 5 | Session | No layer of its own either |
| 4 | Transport | TCP, UDP |
| 3 | Network | IP, ICMP |
| 2 | Data link | Ethernet, Wi-Fi, ARP |
| 1 | Physical | Cables, fibre, radio |

Do not try to force things into it. TLS, which encrypts web traffic, sits between 4 and 7, and no one agrees on its number. Use 1, 2, 3, 4 and 7. Those five are what people mean.

## What people get wrong

- **"The frame is addressed to the server."** Only if the server is on the same cable. Otherwise it is addressed to your router. When you see your router's hardware address on everything you send, that is correct.
- **"The layers are programs."** They are a way of dividing work. In Linux, macOS and Windows, layers 2 to 4 are one part of the kernel.
- **"A layer 3 problem is worse than a layer 2 problem."** The number only says where to look.
- **"Everything fits in the model."** ARP carries IP addresses directly inside Ethernet. Tunnels put an IP packet inside another IP packet. The headers say what is inside, and there is no rule about how many there may be.
- **"More headers cost nothing."** Each full-size packet carries 54 bytes of headers for Ethernet, IPv4 and TCP. For a big file that is 4%. For a one-byte keypress in SSH, it is nearly everything.

## Try it yourself

{% include viz.html type="net-scene" group="layers" title="A packet and its envelopes" %}

1. Play **Wrapping and unwrapping**. Stop at the router, and compare the headers before and after it.
2. Switch to **Who reads which header**. For each device, name one fault that it cannot cause.

Now look at real bytes. These packets were recorded in the practice network.

{% include viz.html type="packet-bytes" title="Every byte of a real packet" %}

1. Press **Next header** and find where Ethernet ends and IP begins. In a ping there are three headers.
2. Click the two bytes `08 00` near the end of the Ethernet header. This is the type field from Step 3.
3. Click the byte `01` in the IP header that says which protocol is inside. Then choose the TCP packet and find the same byte. It is now `06`.

## See it for real

One ping travels from the laptop to web, and three machines record it as it passes. `tcpdump` shows packets, and `-e` adds the Ethernet header.

```text
laptop$ tcpdump -t -e -n -i eth0 icmp
02:00:00:00:10:20 > 02:00:00:00:10:01, ethertype IPv4 (0x0800), length 98: 192.168.10.20 > 192.0.2.80: ICMP echo request, id 5855, seq 1, length 64
```

```text
gw$ tcpdump -t -e -n -i eth2 icmp
02:00:00:00:71:02 > 02:00:00:00:71:01, ethertype IPv4 (0x0800), length 98: 203.0.113.2 > 192.0.2.80: ICMP echo request, id 5855, seq 1, length 64
```

```text
web$ tcpdump -t -e -n -i eth0 icmp
02:00:00:00:02:01 > 02:00:00:00:02:80, ethertype IPv4 (0x0800), length 98: 203.0.113.2 > 192.0.2.80: ICMP echo request, id 5855, seq 1, length 64
```

Read the first line of each from left to right: the hardware addresses, the type `IPv4 (0x0800)`, then the IP addresses.

- The hardware addresses are different all three times. Each cable has its own.
- The destination IP is the same all three times: 192.0.2.80.
- The source IP changes once, at gw. From there on, the packet claims to come from 203.0.113.2. That is the office router translating addresses.
- The ping's `id` and `seq` do not change. That is how you know that this is the same packet.

## Build it by hand

You will wrap a message in real headers, byte for byte the way a kernel does it, and then unwrap it. It takes about 70 lines and no libraries.

### Build 1: The link layer

```python
def ethernet(dst: str, src: str, kind: int, payload: bytes) -> bytes:
    mac = lambda text: bytes.fromhex(text.replace(":", ""))
    return mac(dst) + mac(src) + struct.pack("!H", kind) + payload
```

An Ethernet header is 14 bytes: six for the destination, six for the source, two for the type. The `!` in `"!H"` means **network byte order**, the most significant byte first. Every number in every header on this track is written that way.

### Build 2: The network layer

```python
def checksum(data: bytes) -> int:
    if len(data) % 2:
        data += b"\0"
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def ip(src: str, dst: str, protocol: int, payload: bytes, ttl: int = 64) -> bytes:
    addr = lambda text: bytes(int(part) for part in text.split("."))
    head = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(payload), 0, 0, ttl, protocol, 0, addr(src), addr(dst))
    return head[:10] + struct.pack("!H", checksum(head)) + head[12:] + payload
```

Twenty bytes. `0x45` means version 4, and a header of five groups of four bytes. The **checksum** is a sum over the header that lets a router notice damage. It is calculated with its own field set to zero and then filled in, so when a receiver adds up everything, including the checksum, the result is zero.

### Build 3: The transport layer

```python
def udp(sport: int, dport: int, payload: bytes) -> bytes:
    return struct.pack("!HHHH", sport, dport, 8 + len(payload), 0) + payload
```

UDP is almost nothing: two ports, a length, and a checksum, which IPv4 allows to be left at zero.

### Build 4: Unwrap

```python
def unwrap(frame: bytes) -> list[tuple[str, str, bytes]]:
    layers = []
    kind = struct.unpack("!H", frame[12:14])[0]
    layers.append(("Ethernet", f"to {frame[0:6].hex(':')}, type {kind:#06x}", frame[:14]))
    if kind != 0x0800:                      # not IPv4: nobody here to hand it to
        return layers
    packet = frame[14:]
    size = (packet[0] & 15) * 4             # the header says how long it is
    source, target = (".".join(map(str, packet[i:i + 4])) for i in (12, 16))
    layers.append(("IP", f"{source} to {target}, ttl {packet[8]}, protocol {packet[9]}", packet[:size]))
    if packet[9] != 17:                     # not UDP
        return layers
    datagram = packet[size:]
    sport, dport = struct.unpack("!HH", datagram[:4])
    layers.append(("UDP", f"port {sport} to {dport}", datagram[:8]))
    layers.append(("application", datagram[8:].decode(), datagram[8:]))
    return layers
```

This is Step 3 as code. Every layer finds out from its own header what to do with the rest, and if it does not know the number, it stops.

### Build 5: Be a router

```python
def route(frame: bytes, my_mac: str, next_mac: str) -> bytes:
    packet = bytearray(frame[14:])
    packet[8] -= 1                          # one hop used
    packet[10:12] = b"\0\0"
    packet[10:12] = struct.pack("!H", checksum(bytes(packet[:20])))
    return ethernet(next_mac, my_mac, 0x0800, bytes(packet))
```

Five lines, and that is the core of what a router does to a packet. It did not look at UDP at all.

### Check it

```text
message 10, in UDP 18, in IP 38, in Ethernet 52 bytes

leaving the laptop
  Ethernet     to 02:00:00:00:10:01, type 0x0800
  IP           192.168.10.20 to 192.0.2.80, ttl 64, protocol 17
  UDP          port 50000 to 7
  application  hello, web

after one router
  Ethernet     to 02:00:00:00:71:01, type 0x0800
  IP           192.168.10.20 to 192.0.2.80, ttl 63, protocol 17
  UDP          port 50000 to 7
  application  hello, web

changed by the router: ['Ethernet', 'IP']
header checksum still adds up: True
```

- The sizes match the drawing in Step 2.
- The router changed Ethernet and IP and left the rest alone.
- **Break it on purpose:** delete the line that recalculates the checksum in `route`. The last line now prints `False`. The next router would see a damaged header and throw the packet away without telling anyone.

### Take it further

1. Read a real capture. A `.pcap` file is a 24-byte header, and then a 16-byte header before each frame. Feed each frame to `unwrap`.
2. Add TCP to `unwrap`. Its ports are in the same place as UDP's.
3. Wrap an IP packet inside another IP packet with protocol number 4. You have just built the simplest [tunnel](/networking/machines/tunnels-and-vpns/).

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
send(message):
  segment = [ports] + message
  packet  = [my IP, their IP, TTL, "UDP inside"] + segment
  frame   = [next device, my card, "IP inside"] + packet
  put frame on the cable

router(frame):
  packet = frame without its first header
  packet.TTL = packet.TTL - 1
  fix the checksum
  send [new next device, my card, "IP inside"] + packet

receive(frame):
  for each header: read "what is inside", pass the rest up
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import struct


def ethernet(dst: str, src: str, kind: int, payload: bytes) -> bytes:
    mac = lambda text: bytes.fromhex(text.replace(":", ""))
    return mac(dst) + mac(src) + struct.pack("!H", kind) + payload


def checksum(data: bytes) -> int:
    if len(data) % 2:
        data += b"\0"
    total = sum(struct.unpack(f"!{len(data) // 2}H", data))
    while total >> 16:
        total = (total & 0xFFFF) + (total >> 16)
    return ~total & 0xFFFF


def ip(src: str, dst: str, protocol: int, payload: bytes, ttl: int = 64) -> bytes:
    addr = lambda text: bytes(int(part) for part in text.split("."))
    head = struct.pack("!BBHHHBBH4s4s", 0x45, 0, 20 + len(payload), 0, 0, ttl, protocol, 0, addr(src), addr(dst))
    return head[:10] + struct.pack("!H", checksum(head)) + head[12:] + payload


def udp(sport: int, dport: int, payload: bytes) -> bytes:
    return struct.pack("!HHHH", sport, dport, 8 + len(payload), 0) + payload


def unwrap(frame: bytes) -> list[tuple[str, str, bytes]]:
    layers = []
    kind = struct.unpack("!H", frame[12:14])[0]
    layers.append(("Ethernet", f"to {frame[0:6].hex(':')}, type {kind:#06x}", frame[:14]))
    if kind != 0x0800:                      # not IPv4: nobody here to hand it to
        return layers
    packet = frame[14:]
    size = (packet[0] & 15) * 4             # the header says how long it is
    source, target = (".".join(map(str, packet[i:i + 4])) for i in (12, 16))
    layers.append(("IP", f"{source} to {target}, ttl {packet[8]}, protocol {packet[9]}", packet[:size]))
    if packet[9] != 17:                     # not UDP
        return layers
    datagram = packet[size:]
    sport, dport = struct.unpack("!HH", datagram[:4])
    layers.append(("UDP", f"port {sport} to {dport}", datagram[:8]))
    layers.append(("application", datagram[8:].decode(), datagram[8:]))
    return layers


def route(frame: bytes, my_mac: str, next_mac: str) -> bytes:
    packet = bytearray(frame[14:])
    packet[8] -= 1                          # one hop used
    packet[10:12] = b"\0\0"
    packet[10:12] = struct.pack("!H", checksum(bytes(packet[:20])))
    return ethernet(next_mac, my_mac, 0x0800, bytes(packet))


if __name__ == "__main__":
    message = b"hello, web"
    segment = udp(50000, 7, message)
    packet = ip("192.168.10.20", "192.0.2.80", 17, segment)
    frame = ethernet("02:00:00:00:10:01", "02:00:00:00:10:20", 0x0800, packet)
    print(f"message {len(message)}, in UDP {len(segment)}, in IP {len(packet)}, in Ethernet {len(frame)} bytes")

    print("\nleaving the laptop")
    for name, says, _ in unwrap(frame):
        print(f"  {name:12} {says}")

    later = route(frame, "02:00:00:00:71:02", "02:00:00:00:71:01")
    print("\nafter one router")
    for name, says, _ in unwrap(later):
        print(f"  {name:12} {says}")

    print("\nchanged by the router:", [a for (a, _, x), (_, _, y) in zip(unwrap(frame), unwrap(later)) if x != y])
    print("header checksum still adds up:", checksum(later[14:34]) == 0)
```

</div>
</div>

## When it breaks

Work from the bottom to the top, and let each test clear everything beneath it.

| Layer | Quick test | If it fails |
| --- | --- | --- |
| 1 and 2, my cable | `ip -br link` says UP, and [ARP](/networking/tools/arp/) finds my router | Cable, Wi-Fi, switch port, wrong VLAN |
| 3, my network | [ping](/networking/tools/ping/) my router | Address or subnet is wrong |
| 3, the way there | ping the far machine | Routing, or something filters ping |
| 4, the program | [nc](/networking/tools/netcat/) to its port | Program not running, firewall |
| 7, the conversation | [curl -v](/networking/tools/curl/) | Certificate, name, application |

## The paper behind this

{% include paper.html id="clark-1988" %}

## Check yourself

<details class="check">
<summary>You record traffic on your laptop, and every frame that you send has the same destination hardware address, although you are talking to forty websites. Is something wrong?</summary>
<p>No. All forty are outside your network, so every frame goes first to your router, and its hardware address is on all of them. The forty different addresses are one layer further in, in the IP headers.</p>
</details>

<details class="check">
<summary>Ping to a server works. The website on it does not load. Which layers have you cleared, and what is left?</summary>
<p>Layers 1 to 3 work in both directions, because the ping went there and its answer came back. What is left: the port may be blocked by a firewall, the program may not be running (layer 4), or encryption or the application may fail (above).</p>
</details>

<details class="check">
<summary>A packet crosses three routers. How many Ethernet headers and how many IP headers has it had?</summary>
<p>Three routers means four cables, so four Ethernet headers, each replaced at the next router. One IP header, with its TTL lowered three times. If one of them does NAT, an address in that header was rewritten.</p>
</details>

<details class="check">
<summary>A packet arrives with 17 in the protocol field, and nothing on the machine uses UDP. Which layer notices, and what does it do?</summary>
<p>IP reads 17 and hands the rest to UDP, which every kernel has. UDP looks at the port, finds no program there, and the machine sends back an ICMP message: port unreachable. So the machine's address is fine and only the port is empty.</p>
</details>
