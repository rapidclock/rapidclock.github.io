---
title: "QUIC"
description: Web traffic is leaving TCP. See the three things that TCP could never repair, and how a new protocol, hidden inside UDP packets, gets rid of them.
level: Intermediate
time: 20 min
prereqs:
  - /networking/transport/tcp-congestion/
next:
  - /networking/services/tls/
  - /networking/services/http/
papers:
  - langley-2017
---

## The problem

You open a website on your phone. Before the first byte of the page arrives, TCP has shaken hands (one round trip), and then TLS has negotiated the encryption (another one). On a mobile network with 80 ms per round trip, that is 160 ms of politeness before the question is even asked.

Then the page loads: 40 pictures, over a single connection. One packet is lost. All 40 pictures stop, although 39 of them have nothing to do with it.

And then you leave the house. The phone changes from Wi-Fi to mobile data, and every open connection is dead.

**All three faults are built into TCP. Why not just repair TCP?**

## Building the idea

### Step 1: Why TCP cannot be repaired

TCP lives in the kernel. A change has to reach the kernels of billions of machines first. That takes ten years.

And there is something worse. Between you and the server are firewalls, NAT routers and other boxes that look into TCP headers, and throw away what they do not know. A new option in TCP works in the laboratory and fails in every tenth office. TCP is frozen, not by a decision but because everybody relies on what it looks like.

So its successor hides. **QUIC** travels inside UDP packets, which all boxes let through, and encrypts nearly everything, its own header included. What nobody can see, nobody can come to rely on. And it lives in the program, not in the kernel. A new version comes with the next update of your browser.

### Step 2: One handshake instead of two

TCP and TLS were invented separately, so they shake hands one after the other. QUIC does both at once. The very first packet already carries the keys for the encryption. After one round trip, the question can go out.

If you have been to this server before, your browser has kept a secret from last time. Then it can put the question into the first packet, and there is no waiting at all. This is **0-RTT**. It has a catch. An attacker who records this packet can send it again. So one uses it only for questions that do no harm if they are asked twice, such as "give me this picture", and never for "transfer 100 euros".

### Step 3: Several streams that do not block each other

TCP promises one thing: all bytes, in order. If 40 pictures share a connection, then to TCP they are one long row of bytes. If a packet with a piece of picture 1 is missing, TCP holds back everything that comes after it, including the finished pieces of 39 other pictures. It cannot do otherwise, because it does not know that there are pictures. This is called **head-of-line blocking**.

QUIC knows about **streams**. Each piece of data says to which stream it belongs. Order is promised within a stream and not between them. If a piece of picture 1 is missing, only picture 1 waits.

### Step 4: A connection with a name

For TCP, a connection *is* its four numbers: your address, your port, their address, their port. If your address changes, it is a different connection.

QUIC gives each connection a number of its own, the **connection ID**, which is in every packet. Your phone moves to the mobile network, gets a new address, and just goes on sending. The server sees the ID, checks quickly that you really can be reached at the new address, and carries on. A download goes on, and a call does not break off.

### Step 5: What stays the same

QUIC did not reinvent the rest. It numbers packets, confirms them with lists as SACK does, repeats what was lost, and finds its speed with CUBIC or BBR, as you saw on the [last page](/networking/transport/tcp-congestion/). What you have learned about TCP remains true.

Its best-known user is **HTTP/3**, which is simply HTTP over QUIC.

### Step 6: What it means for you as a network engineer

- It is **UDP port 443**. A firewall that allows only TCP 443 blocks it. Then browsers quietly go back to TCP, and it works, only a little slower at first.
- You cannot see into it. In a capture you find no sequence numbers and no retransmissions, only encrypted UDP packets. The usual ways of finding losses do not work here. You need the keys or the logs of the program.
- NAT tables forget UDP after a short time, sometimes after 30 seconds. QUIC has to send keepalives more often.
- It costs more processor time than TCP, because the kernel and the network card have had 40 years to become good at TCP.

## What people get wrong

- **"QUIC is UDP, so it is unreliable."** It is as reliable as TCP. It uses UDP only as an envelope.
- **"It makes everything faster."** It helps with long distances, losses and moving devices. On a good line to a near server you notice nothing.
- **"Head-of-line blocking was solved by HTTP/2."** HTTP/2 mixes many requests on one TCP connection. That solved the waiting in HTTP and made the waiting in TCP worse, since now everything hangs on one connection.
- **"We block UDP 443, so we are safer."** You see more in your firewall's log. Your users have slightly slower pages.

## Try it yourself

{% include viz.html type="message-ladder" group="quic" title="From the click to the first byte" %}

1. Count the round trips until the first byte of the answer, in all three conversations.
2. In the second, find the packet that does the work of two.
3. In the third, what does the laptop send before it has heard anything from web? What would happen if someone recorded this packet and sent it again?

## See it for real

A small QUIC server runs on web, and the laptop asks it for two files. This is what [tcpdump](/networking/tools/tcpdump/) can see:

```text
laptop$ tcpdump -ttttt -n -i eth0 udp port 443
 00:00:00.000000 IP 192.168.10.20.46377 > 192.0.2.80.443: UDP, length 1200
 00:00:00.012191 IP 192.168.10.20.46377 > 192.0.2.80.443: UDP, length 1200
 00:00:00.183857 IP 192.168.10.20.46377 > 192.0.2.80.443: UDP, length 1200
 00:00:00.184696 IP 192.168.10.20.46377 > 192.0.2.80.443: UDP, length 1200
 00:00:00.260520 IP 192.0.2.80.443 > 192.168.10.20.46377: UDP, length 52
 00:00:00.410246 IP 192.0.2.80.443 > 192.168.10.20.46377: UDP, length 1200
```

UDP, and a length. Nothing more. `tshark`, the command-line version of Wireshark, knows the few things that are not encrypted:

```text
laptop$ tshark -r quic.pcap      (some of the lines)
    1   0.000000 192.168.10.20 → 192.0.2.80   QUIC 1242 Initial, DCID=6be69a3225819cf6, SCID=50b20caeae13f2a5, PKN: 0, CRYPTO
    6   0.409916   192.0.2.80 → 192.168.10.20 QUIC 1242 Initial, DCID=50b20caeae13f2a5, SCID=5ef13c6fd1865a3b, PKN: 1, ACK, CRYPTO
    7   0.410057   192.0.2.80 → 192.168.10.20 QUIC 1242 Handshake, DCID=50b20caeae13f2a5, SCID=5ef13c6fd1865a3b
   12   0.534632 192.168.10.20 → 192.0.2.80   QUIC 1242 Handshake, DCID=5ef13c6fd1865a3b, SCID=50b20caeae13f2a5
   13   0.549343 192.168.10.20 → 192.0.2.80   QUIC 129 Protected Payload (KP0), DCID=5ef13c6fd1865a3b
   14   0.577159   192.0.2.80 → 192.168.10.20 QUIC 1494 Protected Payload (KP0), DCID=50b20caeae13f2a5
```

`Initial` and `Handshake` are the opening. They are padded to 1200 bytes. This proves early on that packets of this size fit through, and makes the protocol useless for [amplification](/networking/transport/ports-and-udp/). After that there is only "Protected Payload".

`DCID` is the connection ID. After the first file, the laptop continues from **another port**, as if it had moved to another network. For TCP, this would be the end:

```text
laptop$ tcpdump -ttttt -n -i eth0 udp port 443
 00:00:00.623247 IP 192.0.2.80.443 > 192.168.10.20.46377: UDP, length 35
 00:00:01.626363 IP 192.168.10.20.50555 > 192.0.2.80.443: UDP, length 35
 00:00:01.655348 IP 192.0.2.80.443 > 192.168.10.20.50555: UDP, length 105
```

```text
laptop$ tshark -r quic.pcap      (packets 26 and 27)
   26   1.626024 192.168.10.20 → 192.0.2.80   QUIC 77 Protected Payload (KP0), DCID=5ef13c6fd1865a3b
   27   1.655014   192.0.2.80 → 192.168.10.20 QUIC 147 Protected Payload (KP0), DCID=50b20caeae13f2a5
```

The port has changed from 46377 to 50555, and the DCID `5ef13c6fd1865a3b` is the same as before. The server's own log confirms that for it, this is one and the same connection:

```text
web$ server log
stream 0 from 203.0.113.2 46377
stream 4 from 203.0.113.2 50555
/usr/bin/tshark
```

Would you like to know whether a site offers it? Ask for the header in which servers announce HTTP/3:

```bash
curl -sI https://www.cloudflare.com | grep -i alt-svc
```

## Build it by hand

You will not build all of QUIC, since that would take a year. You will build the three things that set it apart, each against its TCP counterpart, and measure the difference. It is about 60 lines.

### Build 1: Round trips until the first byte

```python
def first_byte(rtt: int, *trips: tuple[str, float]) -> int:
    """Each protocol needs some round trips before the answer starts to arrive."""
    return round(sum(n for _, n in trips) * rtt)


TCP, TLS13, TLS12, ASK = ("TCP", 1), ("TLS 1.3", 1), ("TLS 1.2", 2), ("request", 1)
QUIC, QUIC_AGAIN = ("QUIC with TLS", 1), ("QUIC, known server", 0)
```

### Build 2: Four files, one connection, one loss

```python
def packets(files: int, parts: int) -> list[tuple[int, int]]:
    """Several files on one connection, their parts mixed: (file, part)."""
    return [(f, p) for p in range(parts) for f in range(files)]


def arrivals(sent: list, lose: set[int], rtt: int) -> list[tuple[int, tuple[int, int]]]:
    """One packet per ms. A lost one is sent again and comes one round trip later."""
    return [(i + (rtt if i in lose else 0), what) for i, what in enumerate(sent)]
```

The packets of the files are mixed: a piece of each in turn. This is what HTTP/2 and HTTP/3 both do.

### Build 3: What TCP has to do

```python
def done_over_tcp(sent: list, lose: set[int], rtt: int) -> dict[int, int]:
    """TCP hands out bytes only in order, whatever file they belong to."""
    ready, latest = {}, 0
    for when, (file, _) in arrivals(sent, lose, rtt):
        latest = max(latest, when)                    # nothing overtakes what came before it
        ready[file] = latest
    return ready
```

`latest` never goes down. That one line is head-of-line blocking.

### Build 4: What QUIC can do

```python
def done_over_quic(sent: list, lose: set[int], rtt: int) -> dict[int, int]:
    """QUIC knows the streams. A hole holds up only its own file."""
    ready = {}
    for when, (file, _) in arrivals(sent, lose, rtt):
        ready[file] = max(ready.get(file, 0), when)
    return ready
```

The same line, but with one value for each file.

### Build 5: Who are you?

```python
class Server:
    def __init__(self, by_id: bool) -> None:
        self.by_id, self.known = by_id, {}

    def packet(self, address: str, connection: str, opening: bool = False) -> str:
        key = connection if self.by_id else address
        if opening:
            self.known[key] = "logged in as ann"
        return self.known.get(key, "who are you?")
```

### Check it

```text
until the first byte of the answer, 80 ms there and back
  TCP + TLS 1.2         320 ms
  TCP + TLS 1.3         240 ms
  QUIC                  160 ms
  QUIC, seen before      80 ms

four files on one connection, packet 21 is lost (part 6 of file 1)
  TCP:  {0: 101, 1: 101, 2: 101, 3: 101}
  QUIC: {0: 36, 1: 101, 2: 38, 3: 39}

the phone leaves the Wi-Fi and gets a new address
  TCP   who are you?
  QUIC  logged in as ann
```

- Over TCP, all four files are ready after 101 ms, because of a single packet. Over QUIC, three of them are ready after about 38 ms.
- The time for file 1 is the same in both. QUIC does not repair faster. It only makes nobody else wait.
- **Break it on purpose:** put everything into a single file (`files=1, parts=40`). QUIC's advantage is gone. For one large download, the streams do not help.

### Take it further

1. Lose three packets that belong to different files. How does the comparison look now?
2. Let the server check the new address before it sends much to it: it sends a random number and waits for it to come back. What attack does this prevent?
3. Download a file over HTTP/2 and HTTP/3 with a browser that has its developer tools open, and compare the column "Protocol".

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
open:
  packet 1 contains: a connection ID, my part of the TLS handshake
  the answer contains: their part, and the proof of who they are
  now ask. (If I know the server from before: ask in packet 1 already.)

on a packet:
  find the connection by its ID, not by its address
  if the address is new: check that it is real, then use it from now on
  for each piece in the packet: put it in its own stream
  a stream hands over what is complete, without looking at the others
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
def first_byte(rtt: int, *trips: tuple[str, float]) -> int:
    """Each protocol needs some round trips before the answer starts to arrive."""
    return round(sum(n for _, n in trips) * rtt)


TCP, TLS13, TLS12, ASK = ("TCP", 1), ("TLS 1.3", 1), ("TLS 1.2", 2), ("request", 1)
QUIC, QUIC_AGAIN = ("QUIC with TLS", 1), ("QUIC, known server", 0)


def packets(files: int, parts: int) -> list[tuple[int, int]]:
    """Several files on one connection, their parts mixed: (file, part)."""
    return [(f, p) for p in range(parts) for f in range(files)]


def arrivals(sent: list, lose: set[int], rtt: int) -> list[tuple[int, tuple[int, int]]]:
    """One packet per ms. A lost one is sent again and comes one round trip later."""
    return [(i + (rtt if i in lose else 0), what) for i, what in enumerate(sent)]


def done_over_tcp(sent: list, lose: set[int], rtt: int) -> dict[int, int]:
    """TCP hands out bytes only in order, whatever file they belong to."""
    ready, latest = {}, 0
    for when, (file, _) in arrivals(sent, lose, rtt):
        latest = max(latest, when)                    # nothing overtakes what came before it
        ready[file] = latest
    return ready


def done_over_quic(sent: list, lose: set[int], rtt: int) -> dict[int, int]:
    """QUIC knows the streams. A hole holds up only its own file."""
    ready = {}
    for when, (file, _) in arrivals(sent, lose, rtt):
        ready[file] = max(ready.get(file, 0), when)
    return ready


class Server:
    def __init__(self, by_id: bool) -> None:
        self.by_id, self.known = by_id, {}

    def packet(self, address: str, connection: str, opening: bool = False) -> str:
        key = connection if self.by_id else address
        if opening:
            self.known[key] = "logged in as ann"
        return self.known.get(key, "who are you?")


if __name__ == "__main__":
    print("until the first byte of the answer, 80 ms there and back")
    for name, trips in (("TCP + TLS 1.2", (TCP, TLS12, ASK)), ("TCP + TLS 1.3", (TCP, TLS13, ASK)), ("QUIC", (QUIC, ASK)), ("QUIC, seen before", (QUIC_AGAIN, ASK))):
        print(f"  {name:20}{first_byte(80, *trips):5} ms")

    sent = packets(files=4, parts=10)
    print("\nfour files on one connection, packet 21 is lost (part 6 of file 1)")
    print("  TCP: ", done_over_tcp(sent, {21}, 80))
    print("  QUIC:", done_over_quic(sent, {21}, 80))

    print("\nthe phone leaves the Wi-Fi and gets a new address")
    for name, by_id in (("TCP", False), ("QUIC", True)):
        s = Server(by_id)
        s.packet("192.168.10.40:50000", "c0ffee", opening=True)
        print(f"  {name:5}", s.packet("100.72.3.9:41000", "c0ffee"))
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| The browser uses HTTP/2, although the site offers HTTP/3 | UDP 443 is blocked, or this is the first visit | Developer tools, "Protocol"; the firewall's rules |
| The first page is slow, and later ones are fast | The browser tries QUIC, waits, and goes back to TCP | A capture: UDP 443 with no answer |
| Long idle connections break | The NAT forgets UDP quickly | Shorter keepalives |
| You cannot find the loss in the capture | It is encrypted | Logs of the program (*qlog*), or [Wireshark](/networking/tools/wireshark/) with the keys |
| Large packets are dropped | QUIC never lets its packets be cut up | Path MTU: `tracepath` |

## The paper behind this

{% include paper.html id="langley-2017" %}

## Check yourself

<details class="check">
<summary>A page loads one large picture over a good line. Will HTTP/3 make it faster?</summary>
<p>Only by one round trip at the beginning. There is only one stream, so nothing can be blocked by others, and with hardly any losses there is little to win.</p>
</details>

<details class="check">
<summary>Why does QUIC encrypt even its packet numbers?</summary>
<p>To protect them from curious people, and also from the network itself. If boxes on the way could see the numbers, somebody would build a device that relies on them. Then the protocol could never be changed again, which is what happened to TCP.</p>
</details>

<details class="check">
<summary>Your company's firewall allows TCP 443 only. An employee complains that "HTTP/3 does not work". What happens, and is it bad?</summary>
<p>The browser tries UDP 443, gets no answer, and uses HTTP/2 over TCP. Everything works, at the cost of a round trip more per connection. If that matters, allow UDP 443 outwards.</p>
</details>

<details class="check">
<summary>How can a server recognise a phone that has just got a completely different address?</summary>
<p>By the connection ID in each packet. The packet is also encrypted with keys that only the two of them have, so nobody else can take over the connection by copying the ID.</p>
</details>
