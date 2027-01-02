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

You work with a company's database over a VPN. Connecting works. A question with three rows as its answer works. A question with a thousand rows prints nothing and hangs for ever. `ssh` to the same server connects, and then never gets as far as the login. Ping works perfectly.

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

This also gives you a little gift. A reply that arrives with `ttl=61` started at 64, so it has passed three routers. One with 117 started at 128 and has passed eleven. Windows starts there. So does Google's name server 8.8.8.8, so take it as a hint and not as proof.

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

An ordinary router leaves the pieces alone. They may take different routes, so only the final receiver is sure to get them all. There is one exception, and it stands in your office: a router that translates addresses or remembers connections needs the port numbers. It waits until it has all the pieces, judges the whole packet, and cuts it up again when it passes it on.

It works, and it is a bad idea. If one piece is lost, everything is lost, and all the pieces have to be sent again. The later pieces carry no port numbers, so a firewall that looks at one packet at a time cannot judge them, and often throws them away. And it costs routers a lot of work.

### Step 5: Second answer, ask for smaller packets

Better, let the sender send packets that fit. But it does not know the path. So it tries.

It sets a flag, **DF**, "don't fragment". A router that cannot pass on such a packet throws it away and sends back an ICMP message: *too big, my next cable takes 1,400*. The sender writes that down for this destination and continues with 1,400. This is **path MTU discovery**. All TCP traffic of today works like this, and IPv6 has nothing else: its routers never cut.

### Step 6: When the message does not come back

Now put a firewall on the path whose owner once read that "ICMP is dangerous", and blocks all of it.

The big packet arrives at the narrow cable. The router throws it away and sends the message. The firewall eats the message. The sender hears nothing. It takes the packet for lost and sends it again, just as big. And again.

Look at what works and what does not:

- Connecting works. Those packets are 60 bytes long.
- Ping works, 84 bytes.
- A short question with a short answer works.
- `ssh` hangs before it asks for a password. Its two sides first exchange their keys, and one of these messages fills a whole packet.
- The first answer that fills a whole packet disappears, every time.

That is the VPN from the beginning of this page. It is called an **MTU black hole**. **"Small things work, large things hang" means MTU until proven otherwise.**

There are two repairs. The right one is to let the ICMP message through. The practical one is on a router of your own in front of the narrow cable: it changes a number in passing TCP connections, so that both ends promise to send smaller pieces from the start. That is **MSS clamping**, and nearly every VPN and DSL router does it. "See it for real" does both.

## What people get wrong

- **"TTL is a time in seconds."** It counts routers.
- **"IP makes sure that the packet arrives."** The checksum covers only the header, and a damaged packet is dropped. IP repairs nothing.
- **"Blocking all ICMP makes a network safer."** It makes it break in ways that are hard to find. See Step 6.
- **"If ping works, the network is fine."** An ordinary ping is tiny. Send one of full size too, with `-M do -s 1472`. An even bigger one proves nothing, because it sets out in pieces.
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
1480 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=65.7 ms
1480 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=25.8 ms
```

```text
laptop$ ping -c 1 -M do -s 1473 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1473(1501) bytes of data.
ping: local error: message too long, mtu=1500
```

(The summaries are left out.) One byte more, and the laptop refuses by itself: its own cable takes no more than 1,500.

### A narrow cable that says so

Now make the cable between the two providers narrower. A cable has two ends, so it takes one command on each router:

```text
isp1$ ip link set eth1 mtu 1400
isp2$ ip link set eth0 mtu 1400
```

```text
laptop$ ping -c 2 -M do -s 1472 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1472(1500) bytes of data.
From 203.0.113.1 icmp_seq=1 Frag needed and DF set (mtu = 1400)
ping: local error: message too long, mtu=1400

--- 192.0.2.80 ping statistics ---
2 packets transmitted, 0 received, +2 errors, 100% packet loss, time 1002ms
```

The first packet travelled to 203.0.113.1, and that router said no, with the exact number. The second never left: the laptop had learned. You can see its note, and that it will forget it after ten minutes:

```text
laptop$ ip route get 192.0.2.80
192.0.2.80 via 192.168.10.1 dev eth0 src 192.168.10.20 uid 0
    cache expires 597sec mtu 1400
```

`tracepath` does the search for you and shows where the narrow place is. Let the laptop forget its note first:

```text
laptop$ ip route flush cache
laptop$ tracepath -n 192.0.2.80
 1?: [LOCALHOST]                      pmtu 1500
 1:  192.168.10.1                                         15.700ms
 1:  192.168.10.1                                          1.183ms
 2:  203.0.113.1                                          15.335ms
 3:  203.0.113.1                                           7.476ms pmtu 1400
 3:  198.51.100.2                                         43.420ms
 4:  192.0.2.80                                           26.227ms reached
     Resume: pmtu 1400 hops 4 back 4
```

Look at the first line that begins with `3:`. The packet for hop 3 came back from 203.0.113.1 with `pmtu 1400`. The narrow cable begins behind that router.

### Cut into pieces

And if fragmenting is allowed? `-M dont` leaves the flag off. Flush the laptop's note once more, start `tcpdump` on web, and send one ping of 1,500 bytes:

```text
laptop$ ip route flush cache
laptop$ ping -c 1 -M dont -s 1472 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1472(1500) bytes of data.
1480 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=30.8 ms
```

```text
web$ tcpdump -t -n -v -i eth0 icmp
IP (tos 0x0, ttl 61, id 39103, offset 0, flags [+], proto ICMP (1), length 1396)
    203.0.113.2 > 192.0.2.80: ICMP echo request, id 8074, seq 1, length 1376
IP (tos 0x0, ttl 61, id 39103, offset 1376, flags [none], proto ICMP (1), length 124)
    203.0.113.2 > 192.0.2.80: ip-proto-1
IP (tos 0x0, ttl 64, id 5133, offset 0, flags [none], proto ICMP (1), length 1500)
    192.0.2.80 > 203.0.113.2: ICMP echo reply, id 8074, seq 1, length 1480
```

The ping was answered, so the laptop sees nothing unusual. Web received it in two pieces: the same `id` twice, `flags [+]` for "more to come", and `offset 1376`. The second piece is only called `ip-proto-1`, because without the ICMP header tcpdump cannot tell more about it. Neither can a firewall that looks at one packet at a time. (The office router is cleverer: it collects the pieces first, as Step 4 says.) The last two lines are web's answer, which leaves in one piece of 1,500 bytes and is cut on its way back.

To see only the pieces of cut packets, and nothing else, use this filter:

```text
web$ tcpdump -t -n -i eth0 'ip[6:2] & 0x3fff != 0'
IP 203.0.113.2 > 192.0.2.80: ICMP echo request, id 8084, seq 1, length 1376
IP 203.0.113.2 > 192.0.2.80: ip-proto-1
```

`ip[6:2]` means the two bytes at position 6 of the IP header. They hold the flags and the offset from Step 4. `& 0x3fff` keeps the "more to come" flag and the offset, and leaves "don't fragment" out. The result is not zero for a first piece (more to come) and for every later piece (an offset). A whole packet has neither.

### The repair that seems to fail

Let `tracepath` run once more, so that the laptop has its note again, and then give the cable its 1,500 bytes back:

```text
isp1$ ip link set eth1 mtu 1500
isp2$ ip link set eth0 mtu 1500
laptop$ ping -c 1 -M do -s 1472 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1472(1500) bytes of data.
ping: local error: message too long, mtu=1400
laptop$ ip route get 192.0.2.80
192.0.2.80 via 192.168.10.1 dev eth0 src 192.168.10.20 uid 0
    cache expires 592sec mtu 1400
```

The cable is repaired, and the test still fails. Read the error once more: `local error`. Nothing was sent. The laptop still believes its note from before the repair, for another 592 seconds. Many good repairs have been undone at this point, because the test said no. Make the laptop forget, and test again:

```text
laptop$ ip route flush cache
laptop$ ping -c 1 -M do -s 1472 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1472(1500) bytes of data.
1480 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=26.7 ms
```

**After any change to an MTU, flush the cache on the machine that tests, or wait ten minutes, before you judge the change.** The server at the other end keeps such a note as well.

### A narrow cable that keeps silent

Now Step 6. `sudo ./netlab.sh fix`, and then `sudo ./netlab.sh break mtu`: the same narrow cable, and the two routers no longer send the message.

```text
laptop$ ping -c 2 -W 2 -M do -s 1472 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1472(1500) bytes of data.

--- 192.0.2.80 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1076ms
```

No `From`, no `Frag needed`, no `local error`. Find the edge by trying sizes: halve the distance each time, as you would look up a word in a dictionary.

```text
laptop$ ping -c 2 -W 2 -M do -s 1372 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1372(1400) bytes of data.
1380 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=47.3 ms
1380 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=25.2 ms
```

```text
laptop$ ping -c 1 -W 2 -M do -s 1373 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 1373(1401) bytes of data.

--- 192.0.2.80 ping statistics ---
1 packets transmitted, 0 received, 100% packet loss, time 0ms
```

1,400 bytes arrive and 1,401 do not, so the path takes 1,400. `tracepath` shows how far the big packets get. The lines 5 to 29 are left out:

```text
laptop$ tracepath -n 192.0.2.80
 1?: [LOCALHOST]                      pmtu 1500
 1:  192.168.10.1                                          7.617ms
 1:  192.168.10.1                                          1.076ms
 2:  203.0.113.1                                           7.255ms
 3:  no reply
 4:  no reply
30:  no reply
     Too many hops: pmtu 1500
     Resume: pmtu 1500
```

203.0.113.1 is the last router that answers. And this is what the people in the office notice. curl fetches a small page and a file of 20 MB. `-m 8` gives up after 8 seconds, `-o /dev/null` throws the content away, and `-w` prints a summary at the end:

```text
laptop$ curl -m 8 -s -o /dev/null -w "%{http_code}, %{size_download} bytes in %{time_total} s\n" http://192.0.2.80/
200, 16 bytes in 0.106160 s
laptop$ curl -m 8 -s -o /dev/null -w "%{http_code}, %{size_download} bytes in %{time_total} s\n" http://192.0.2.80/big.bin
000, 0 bytes in 8.004671 s
```

The small page arrives in a tenth of a second. Of the large file, not one byte arrives in 8 seconds: `000` means that no answer came at all. The connection was made and the request was sent, both in small packets. The first full packet of the answer is still on its way, again and again. `sudo ./netlab.sh check` reports three failures: the full-size packet, the page by HTTPS over IPv4, and the 20 MB. The HTTPS page is as small as the other one. It fails because the server has to send its certificate first, and that fills more than one packet.

### Two repairs

**On your side: make TCP promise smaller pieces.** The narrow cable belongs to the provider. The office router is yours. When a TCP connection is opened, each side names the largest piece that it will accept, its **MSS**. A router can lower that number in passing. 1,400 minus 20 bytes for IP and 20 for TCP leaves 1,360. (With IPv6 the headers take 60 bytes, and the number would be 1,340.)

```text
gw$ nft insert rule inet filter forward tcp flags syn tcp option maxseg size set 1360
```

"In every packet that opens a connection and passes through this router, set the largest segment size to 1,360." (`inet filter` is the name of the table, and `forward` is its list for packets that only pass through. `insert` puts the new rule at the top, before the lines that let a packet pass. The [firewalls](/networking/machines/firewalls/) page explains such lines in full.) Watch a connection being opened, on the laptop:

```text
laptop$ tcpdump -t -n -i eth0 'tcp[tcpflags] & tcp-syn != 0'
IP 192.168.10.20.56122 > 192.0.2.80.80: Flags [S], seq 1632859887, win 64240, options [mss 1460,sackOK,TS val 673089404 ecr 0,nop,wscale 7], length 0
IP 192.0.2.80.80 > 192.168.10.20.56122: Flags [S.], seq 716130287, ack 1632859888, win 65160, options [mss 1360,sackOK,TS val 3394765511 ecr 673089404,nop,wscale 7], length 0
```

The laptop offers `mss 1460`, and the answer that reaches it says `mss 1360`. On web it is the other way round: the laptop's offer arrives there as 1360. Neither machine knows that the router changed the numbers, and both keep to them:

```text
laptop$ curl -m 8 -s -o /dev/null -w "%{http_code}, %{size_download} bytes in %{time_total} s\n" http://192.0.2.80/big.bin
200, 20000000 bytes in 3.485241 s
```

`check` now reports one failure, the full-size packet. That is the limit of this repair: it helps TCP and nothing else. A ping or a UDP answer that just fills a packet still vanishes. (Larger ones arrive, and that has misled many people. The laptop has to cut a ping of 4,000 bytes into pieces itself, they go out without "don't fragment", and so the narrow router may cut them once more. That is why the tests above say `-M do`.) To take the rule out again, find its number and delete it by that number:

```text
gw$ nft -a list chain inet filter forward | grep maxseg
		tcp flags syn tcp option maxseg size set 1360 # handle 8
gw$ nft delete rule inet filter forward handle 8
```

**On the provider's side: let the message through.** In the lab you can look into the provider's router, which in real life only the provider can:

```text
isp1$ nft list ruleset
table ip hide {
	chain out {
		type filter hook output priority filter; policy accept;
		icmp type destination-unreachable icmp code frag-needed drop
	}
}
```

There is the rule that throws the message away. Remove it on both routers, and the network is honest again:

```text
isp1$ nft delete table ip hide
isp2$ nft delete table ip hide
laptop$ curl -m 8 -s -o /dev/null -w "%{http_code}, %{size_download} bytes in %{time_total} s\n" http://192.0.2.80/big.bin
200, 20000000 bytes in 3.493171 s
web$ ip route get 203.0.113.2
203.0.113.2 via 192.0.2.1 dev eth0 src 192.0.2.80 uid 0
    cache expires 596sec mtu 1400
```

The download works without any trick. Web was told the limit and has made its note. If you run a firewall yourself, this is the rule to remember: **never block "destination unreachable"**. It carries this message.

`check` still reports the full-size packet, and rightly: the cable is still narrow, and the office was promised 1,500. The last repair is the cable itself, and then the two notes have to go, or you meet "The repair that seems to fail" once more:

```text
isp1$ ip link set eth1 mtu 1500
isp2$ ip link set eth0 mtu 1500
laptop$ ip route flush cache
web$ ip route flush cache
```

Now `check` ends with `All 18 tests pass, so the fault is repaired.`

## Build it by hand

You will write fragmentation, reassembly and the search for the path's MTU. It is about 85 lines, and its numbers are the same as in the recording above.

### Build 1: The fields that matter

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
```

`@dataclass` writes the usual beginning of a class for you: `Packet(7, 0, 1480)` fills the fields in this order. `frozen=True` means that a packet cannot be changed afterwards. To change one, the program makes a copy with `replace(packet, ttl=5)`.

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

Put the six pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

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

Try each one before you open the solutions. The results to expect are in brackets.

1. Make `discover` survive silence: if it hears nothing, try 1,280, then something in between. This is called packetisation layer path MTU discovery. TCP can do it too, but Linux ships it switched off, and that is why curl waited in vain above. If the server is yours, this is a third repair: after `sysctl -w net.ipv4.tcp_mtu_probing=1` on web, the 20 MB arrive in about ten seconds, and the black hole is still there. (On the page's path with the silent router it finds 1,400 with 10 packets: one of 1,500 that vanishes, one of 1,280 that arrives, and eight in between.)
2. Add a VPN: a link that puts 80 bytes in front of every packet before it goes over a cable of 1,500. Which MTU should the tunnel announce? (1,420, which is 1,500 minus 80, and `discover` finds it with two packets. If the tunnel announced 1,500, every full packet would grow to 1,580 bytes and leave in two pieces, of 1,500 and of 100 bytes.)
3. Send 1,000 packets of three pieces over a path that loses 1% of all pieces. How many packets survive? Compare with whole packets. (With `random.seed(1)`, 964 of the packets in three pieces survive, and 986 of 1,000 whole ones. The numbers to expect are 970 and 990: three pieces are three chances to lose everything.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import random


def arrives(size: int, links: list[int], silent: set[int]) -> bool:
    packet = Packet(1, 0, size - HEADER, dont_fragment=True)
    return travel(packet, links, silent)[0] == "arrived"


def discover_alone(links: list[int], silent: set[int]) -> tuple:
    """1. Needs no message from anybody. A packet that arrives is the
    only proof. Returns the size it found and the packets it spent."""
    low, high, tries = 1280, links[0], 2      # 1280 fits nearly everywhere
    if arrives(high, links, silent):
        return high, 1
    if not arrives(low, links, silent):
        return None, tries
    while high - low > 1:                     # low arrives, high does not
        middle = (low + high) // 2
        tries += 1
        if arrives(middle, links, silent):
            low = middle
        else:
            high = middle
    return low, tries


def survivors(packets: int, loss: float, size: int) -> int:
    """3. How many packets are complete at the other end?"""
    whole = 0
    for ident in range(packets):
        pieces = fragment(Packet(ident, 0, size), 1500)
        kept = [p for p in pieces if random.random() >= loss]
        whole += reassemble(kept) is not None
    return whole


if __name__ == "__main__":
    path = [1500, 1500, 1400, 1500]
    print("1. the black hole of the page:", discover_alone(path, {2}))

    print("2. a tunnel that adds 80 bytes, over a cable of 1500")
    print("   it announces 1420:", discover([1500, 1420, 1500]))
    outer = Packet(1, 0, 1500 - HEADER + 80)  # a full packet, wrapped
    cut = fragment(outer, 1500)
    print("   it announces 1500: every full packet leaves as",
          [p.length + HEADER for p in cut])

    random.seed(1)
    three = survivors(1000, 0.01, 4000)       # 4000 bytes: three pieces
    one = survivors(1000, 0.01, 1000)         # 1000 bytes: one piece
    print("3. of 1000 packets:", three, "in three pieces,", one, "whole")
    print("   expected:", round(1000 * 0.99 ** 3), "and", round(1000 * 0.99))
```

</details>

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
| Small things work, large ones hang | MTU black hole, mostly with a VPN or a tunnel | [ping](/networking/tools/ping/) with `-M do`, first 1472, then 1372, and find the edge. Repair: let "fragmentation needed" through, or limit the segment size at your router (`tcp option maxseg size set`) |
| A test still fails right after an MTU was repaired | Your machine remembers the old limit for ten minutes | `ip route get` shows `mtu 1400`. `ip route flush cache`, on both ends |
| `Time to live exceeded` | A routing loop | [traceroute](/networking/tools/traceroute/): the same two routers in turn |
| `Frag needed` in a ping | A narrow cable, and the network tells you honestly | Nothing to repair, unless your own MTU should match it |
| Large UDP answers get lost, for example from DNS | Fragments dropped by a firewall | `tcpdump 'ip[6:2] & 0x3fff != 0'` shows fragments, as explained above |

## Check yourself

<details class="check">
<summary>A reply arrives with ttl=52. How far away is the machine, and what do you assume?</summary>
<p>Twelve routers, if it started at 64, which is usual for Linux and macOS. It could have started at 128 and passed 76 routers, but paths longer than about 30 hardly exist.</p>
</details>

<details class="check">
<summary>A database behind a VPN answers short questions. At the first long list, the session freezes. A colleague suspects the server's disk. What do you try first?</summary>
<p>A big ping with "don't fragment": <code>ping -M do -s 1472 server</code>. If it gets no answer and a small one does, and you see no "Frag needed", then large packets vanish without a message. Lower the size until it works, add 28 for the two headers, and you have the path's MTU. Set the VPN's MTU to it, or let the ICMP message through.</p>
</details>

<details class="check">
<summary>Why does the final machine put fragments together, and not the next router?</summary>
<p>The pieces may take different routes, so no router in the middle is sure to see all of them. It would also have to keep pieces in memory for thousands of packets at the same time. A router that does NAT takes this trouble all the same, because it needs the port numbers. It can do so because it stands at the only door.</p>
</details>

<details class="check">
<summary>Why does a TTL of 64 not stop you from reaching anything on the internet?</summary>
<p>The internet is wide, but not deep. Almost every destination is fewer than 30 routers away, because the large networks connect directly to each other.</p>
</details>
