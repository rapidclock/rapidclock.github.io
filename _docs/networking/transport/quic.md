---
title: "QUIC"
description: Web traffic is leaving TCP. See the three things that TCP could never repair, and how a new protocol, hidden inside UDP packets, gets rid of them.
level: Intermediate
time: 45 min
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

So its successor hides. **QUIC** travels inside UDP packets, which nearly all boxes let through, and encrypts nearly everything, its own header included. What nobody can see, nobody can come to rely on. And it lives in the program, not in the kernel. A new version comes with the next update of your browser.

### Step 2: One handshake instead of two

TCP and TLS were invented separately, so they shake hands one after the other. QUIC does both at once. The very first packet already carries the browser's half of the keys for the encryption. After one round trip, the question can go out.

If you have been to this server before, your browser has kept a secret from last time. Then it can put the question into the first packet, and there is no waiting at all. This is **0-RTT**. It has a catch. An attacker who records this packet can send it again. So one uses it only for questions that do no harm if they are asked twice, such as "give me this picture", and never for "transfer 100 euros".

### Step 3: Several streams that do not block each other

TCP promises one thing: all bytes, in order. If 40 pictures share a connection, then to TCP they are one long row of bytes. If a packet with a piece of picture 1 is missing, TCP holds back everything that comes after it, including the finished pieces of 39 other pictures. It cannot do otherwise, because it does not know that there are pictures. This is called **head-of-line blocking**.

QUIC knows about **streams**. Each piece of data says to which stream it belongs. Order is promised within a stream and not between them. If a piece of picture 1 is missing, only picture 1 waits.

### Step 4: A connection with a name

For TCP, a connection *is* its four numbers: your address, your port, their address, their port. If your address changes, it is a different connection.

QUIC gives each connection a number of its own, the **connection ID**, which is in every packet. Your phone moves to the mobile network, gets a new address, and just goes on sending. The server sees the ID, checks quickly that you really can be reached at the new address, and carries on. A download goes on, and a call does not break off.

How does it check? It sends a random number to the new address, and waits until the number comes back. Without this check, somebody could copy one of your packets and send it on with a stranger's address as the sender. The server would then pour your download onto the stranger.

There is a twist for privacy. If your number stayed the same everywhere, somebody who watches both networks could follow you by it. So each side gives the other a small store of spare connection IDs at the beginning. When your phone notices that it has moved, it goes on with a *fresh* one. The old one stays in use only if the phone knows nothing of a change, for example when a [NAT](/networking/ip/nat/) router gives the connection a new port. You will see both cases below.

### Step 5: What stays the same

QUIC did not reinvent the rest. It numbers packets, confirms them with lists as SACK does, repeats what was lost, and finds its speed with CUBIC or BBR, as you saw on the page about [congestion](/networking/transport/tcp-congestion/). What you have learned about TCP remains true.

Its best-known user is **HTTP/3**, which is simply HTTP over QUIC.

### Step 6: What it means for you as a network engineer

- It is **UDP port 443**. A firewall that allows only TCP 443 blocks it. Then browsers quietly go back to TCP, and it works, only a little slower at first.
- You cannot see into it. In a capture you find no sequence numbers and no retransmissions, only encrypted UDP packets. The usual ways of finding losses do not work here. You need the keys or the logs of the program. What still works without either: record at both ends at the same time, and count the packets.
- NAT tables forget UDP after a short time, sometimes after 30 seconds. QUIC has to send keepalives more often.
- It costs more processor time than TCP, because the kernel and the network card have had 40 years to become good at TCP.

## What people get wrong

- **"QUIC is UDP, so it is unreliable."** It is as reliable as TCP. It uses UDP only as an envelope.
- **"It makes everything faster."** It helps with long distances, losses and moving devices. On a good line to a near server you notice nothing.
- **"Head-of-line blocking was solved by HTTP/2."** HTTP/2 is the version of the web's protocol before HTTP/3, and it mixes many requests on one TCP connection. That solved the waiting in HTTP and made the waiting in TCP worse, since now everything hangs on one connection.
- **"We block UDP 443, so we are safer."** You see more in your firewall's log. Your users have slightly slower pages.

## Try it yourself

{% include viz.html type="message-ladder" group="quic" title="From the click to the first byte" %}

1. Count the round trips until the first byte of the answer, in all three conversations.
2. In the second, find the packet that does the work of two.
3. In the third, what does the laptop send before it has heard anything from web? What would happen if someone recorded this packet and sent it again?

## See it for real

### A server that speaks QUIC

curl, as Ubuntu ships it, does not speak HTTP/3, and nginx only does since Ubuntu 24.10. So the lab brings a small server and a small client of its own. They are written in Python and need one package:

```bash
sudo apt install python3-aioquic
```

Start the server on web, on top of [the lab](/networking/foundations/the-lab/), and ask for a page:

```text
$ sudo ./netlab.sh extra quic
web speaks HTTP/3 now, on UDP port 443. Its log is /run/netlab/quic.log
Try: run laptop h3get /index.html
laptop$ h3get /index.html
/index.html: 16 bytes
laptop$ curl -s -o /dev/null -w 'HTTP/%{http_version}, port %{remote_port}\n' https://www.harbor.example/
HTTP/2, port 443
```

`h3get` is the lab's HTTP/3 client. curl has fetched the same page over TCP. Both used port 443. How can two servers have the same port? Look at web:

```text
web$ ss -lnp 'sport = :443'
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:PortProcess
udp   UNCONN 0      0            0.0.0.0:443       0.0.0.0:*    users:(("python3",pid=18735,fd=6))
tcp   LISTEN 0      511          0.0.0.0:443       0.0.0.0:*    users:(("nginx",pid=18713,fd=7),("nginx",pid=18712,fd=7))
tcp   LISTEN 0      511             [::]:443          [::]:*    users:(("nginx",pid=18713,fd=8),("nginx",pid=18712,fd=8))
```

UDP port 443 and TCP port 443 are two different things. `python3` has one and nginx has the other. A firewall treats them separately too, and that will be important below.

### The opening, and what a stranger can see

Record the traffic in one window, and ask for the page in another. The variable `SSLKEYLOGFILE` makes the client write its keys into a file. You need them in a moment.

```text
laptop$ tcpdump -U -n -i eth0 -w /tmp/quic.pcap udp port 443
laptop$ SSLKEYLOGFILE=/tmp/keys h3get /index.html
/index.html: 16 bytes
```

Stop `tcpdump` with Ctrl-C, and let it read the file. (To record once more, delete the old file first. Otherwise tcpdump says `Permission denied`.) These are the first lines:

```text
laptop$ tcpdump -ttttt -n -r /tmp/quic.pcap
 00:00:00.000000 IP 192.168.10.20.51948 > 192.0.2.80.443: UDP, length 1200
 00:00:00.115892 IP 192.0.2.80.443 > 192.168.10.20.51948: UDP, length 1200
 00:00:00.115903 IP 192.0.2.80.443 > 192.168.10.20.51948: UDP, length 404
 00:00:00.165373 IP 192.168.10.20.51948 > 192.0.2.80.443: UDP, length 99
 00:00:00.342909 IP 192.0.2.80.443 > 192.168.10.20.51948: UDP, length 351
 00:00:00.694234 IP 192.168.10.20.51948 > 192.0.2.80.443: UDP, length 338
```

UDP, and a length. Nothing more. `tshark`, the command-line version of [Wireshark](/networking/tools/wireshark/), knows the few things that are not encrypted. (`sudo apt install tshark` if you do not have it. Some of the lines are left out.)

```text
laptop$ tshark -r /tmp/quic.pcap
    1   0.000000 192.168.10.20 → 192.0.2.80   QUIC 1242 Initial, DCID=35b0cf9351342de2, SCID=ebf5acaa76641e89, PKN: 0, CRYPTO, PADDING
    2   0.115892   192.0.2.80 → 192.168.10.20 QUIC 1242 Handshake, DCID=ebf5acaa76641e89, SCID=eb6a5b6dbf1031f7
    5   0.342909   192.0.2.80 → 192.168.10.20 QUIC 393 Handshake, DCID=ebf5acaa76641e89, SCID=eb6a5b6dbf1031f7
    8   0.706198 192.168.10.20 → 192.0.2.80   QUIC 134 Protected Payload (KP0), DCID=eb6a5b6dbf1031f7
   12   0.747962   192.0.2.80 → 192.168.10.20 QUIC 96 Protected Payload (KP0), DCID=ebf5acaa76641e89
```

- `Initial` and `Handshake` are the opening. The first packet is filled up to 1200 bytes with zeros. This proves early on that packets of this size get through.
- After that there is only `Protected Payload`. Somebody on the way cannot see that a page was asked for. (They still see whom the laptop talks to: the address, and in the first packet the name of the site. The first packet is only lightly covered, because the two sides have no common keys yet.)
- `DCID` is the connection ID of the receiver. In packet 1 the laptop had to invent one. In packet 2 web says who it is (`SCID=eb6a...`), and from then on every packet to web carries this name.

Now the same file, with the keys:

```text
laptop$ tshark -r /tmp/quic.pcap -o tls.keylog_file:/tmp/keys
    1   0.000000 192.168.10.20 → 192.0.2.80   QUIC 1242 Initial, DCID=35b0cf9351342de2, SCID=ebf5acaa76641e89, PKN: 0, CRYPTO, PADDING
    2   0.115892   192.0.2.80 → 192.168.10.20 QUIC 1242 Handshake, DCID=ebf5acaa76641e89, SCID=eb6a5b6dbf1031f7, PKN: 1, CRYPTO
    5   0.342909   192.0.2.80 → 192.168.10.20 QUIC 393 Handshake, DCID=ebf5acaa76641e89, SCID=eb6a5b6dbf1031f7, PKN: 4, CRYPTO
    6   0.694234 192.168.10.20 → 192.0.2.80   QUIC 380 Protected Payload (KP0), DCID=eb6a5b6dbf1031f7, PKN: 4, ACK, NCI, NCI, NCI, NCI, NCI, NCI, NCI
    8   0.706198 192.168.10.20 → 192.0.2.80   HTTP3 134 Protected Payload (KP0), DCID=eb6a5b6dbf1031f7, PKN: 6, STREAM(2), SETTINGS, MAX_PUSH_ID, STREAM(6), STREAM(10), STREAM(0), HEADERS: GET /index.html
    9   0.727920   192.0.2.80 → 192.168.10.20 QUIC 272 Protected Payload (KP0), DCID=ebf5acaa76641e89, PKN: 5, ACK, DONE, NCI, NCI, NCI, NCI, NCI, NCI, NCI
   12   0.747962   192.0.2.80 → 192.168.10.20 HTTP3 96 Protected Payload (KP0), DCID=ebf5acaa76641e89, PKN: 7, STREAM(0), HEADERS: 200 OK, DATA
```

Now you can read it. Packet 8 is the question, `GET /index.html`, and packet 12 the answer, `200 OK`. `NCI` in packets 6 and 9 means *new connection ID*. These are the spare names of Step 4, seven from each side.

This is how you look into QUIC when you hunt a fault. curl and the browsers understand the same variable. Delete the file afterwards, because the capture and the keys together show everything, passwords included.

**Count the waits.** How often does the laptop have to wait for web before it can ask its question? Over QUIC it is once: packet 1 there, packets 2 and 5 back, and then it asks. Here is curl over TCP for comparison, recorded in the same way:

```text
laptop$ tcpdump -U -n -i eth0 -w /tmp/tcp.pcap tcp port 443
laptop$ SSLKEYLOGFILE=/tmp/keys2 curl -4 -s -o /dev/null https://www.harbor.example/index.html
laptop$ tshark -r /tmp/tcp.pcap -o tls.keylog_file:/tmp/keys2
    1   0.000000 192.168.10.20 → 192.0.2.80   TCP 74 50426 → 443 [SYN] Seq=0 Win=64240 Len=0 MSS=1460 SACK_PERM TSval=2341818211 TSecr=0 WS=128
    2   0.029145   192.0.2.80 → 192.168.10.20 TCP 74 443 → 50426 [SYN, ACK] Seq=0 Ack=1 Win=65160 Len=0 MSS=1460 SACK_PERM TSval=251441925 TSecr=2341818211 WS=128
    4   0.116710 192.168.10.20 → 192.0.2.80   TLSv1 583 Client Hello (SNI=www.harbor.example)
    6   0.239721   192.0.2.80 → 192.168.10.20 TLSv1.3 1481 Server Hello, Change Cipher Spec, Encrypted Extensions, Certificate, Certificate Verify, Finished
   10   0.332029 192.168.10.20 → 192.0.2.80   HTTP2 131 HEADERS[1]: GET /index.html
```

Here it is twice: SYN and SYN-ACK first, then the two `Hello`, and only then the question. One round trip more, on every new connection. (Count the waits and not the milliseconds. `h3get` is a small Python program and calculates its keys slowly. A real browser does not.)

### One lost packet, four pictures

Step 3 says that a loss holds up everything on TCP, and only one stream on QUIC. Measure it. Put web far away first, so that a round trip is easy to see:

```text
gw$ tc qdisc replace dev eth0 root netem delay 100ms
laptop$ ping -c 3 192.0.2.80 | tail -n 1
rtt min/avg/max/mdev = 125.105/130.355/140.672/7.295 ms
```

Now ask for four pictures at once. web sends a small piece of each one in turn, every tenth of a second. For each picture, `h3get` prints the longest time that passed between two pieces. `h3get --tcp` does the same over one TCP connection, as HTTP/2 would.

```text
laptop$ h3get /pic1.jpg /pic2.jpg /pic3.jpg /pic4.jpg
/pic1.jpg: 20000 bytes, longest pause 122 ms
/pic2.jpg: 20000 bytes, longest pause 131 ms
/pic3.jpg: 20000 bytes, longest pause 133 ms
/pic4.jpg: 20000 bytes, longest pause 141 ms
laptop$ h3get --tcp
/pic1.jpg: 20000 bytes, longest pause 107 ms
/pic2.jpg: 20000 bytes, longest pause 107 ms
/pic3.jpg: 20000 bytes, longest pause 108 ms
/pic4.jpg: 20000 bytes, longest pause 108 ms
```

A little more than 100 ms everywhere, which is just the rhythm of the pieces. Now let the office router throw away exactly one packet of each transfer:

```text
gw$ nft insert rule inet filter forward udp sport 443 meta length gt 400 numgen inc mod 100000 == 60 counter drop
gw$ nft insert rule inet filter forward tcp sport 9101 meta length gt 400 numgen inc mod 100000 == 60 counter drop
laptop$ h3get /pic1.jpg /pic2.jpg /pic3.jpg /pic4.jpg
/pic1.jpg: 20000 bytes, longest pause 119 ms
/pic2.jpg: 20000 bytes, longest pause 259 ms
/pic3.jpg: 20000 bytes, longest pause 125 ms
/pic4.jpg: 20000 bytes, longest pause 125 ms
laptop$ h3get --tcp
/pic1.jpg: 20000 bytes, longest pause 238 ms
/pic2.jpg: 20000 bytes, longest pause 238 ms
/pic3.jpg: 20000 bytes, longest pause 238 ms
/pic4.jpg: 20000 bytes, longest pause 238 ms
```

Over QUIC, `pic2` had to wait for its lost piece, and the other three did not notice anything. Over TCP, all four stood still for the same 238 ms. The pieces of the other three had *arrived*. The laptop's kernel had them, and was not allowed to hand them over.

Did really only one packet get lost each time? The counters say yes. Then remove everything again:

```text
gw$ nft list chain inet filter forward | grep numgen
	tcp sport 9101 meta length > 400 numgen inc mod 100000 60 counter packets 1 bytes 553 drop
	udp sport 443 meta length > 400 numgen inc mod 100000 60 counter packets 1 bytes 564 drop
```

```bash
sudo ./netlab.sh fix
sudo ./netlab.sh extra quic
```

### The laptop moves

Now the case from the beginning: you leave the house. Open two windows on the laptop. In each one a clock on web ticks once per second, over QUIC in the first and over TCP in the second:

```text
laptop$ h3get /clock
laptop$ nc 192.0.2.80 9100
```

After some seconds, give the laptop another address, as another Wi-Fi would:

```text
laptop$ ip address del 192.168.10.20/24 dev eth0
laptop$ ip address add 192.168.10.77/24 dev eth0
laptop$ ip route add default via 192.168.10.1
```

The TCP clock stops at 9, and stays there as long as the laptop has another address. The QUIC clock hangs for a moment and goes on: 10, 11, 12. It does not even leave out a number, because QUIC repeats what was lost. Look at the dead one:

```text
laptop$ ip -br address show eth0
eth0@if854       UP             192.168.10.77/24 2001:db8:10::20/64 fe80::ff:fe00:1020/64
laptop$ ss -tn dst 192.0.2.80
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      0      192.168.10.20:35080   192.0.2.80:9100
web$ ss -tno sport = :9100
State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
ESTAB 0      36        192.0.2.80:9100  203.0.113.2:35080 timer:(on,3.399ms,5)
```

The laptop has the address .77 now. Its TCP connection still belongs to .20, which does not exist any more. Both sides say `ESTAB`, so for both of them everything is fine. web has 36 bytes under way that nobody confirms, and its timer runs (`timer:(on,...,5)`: it has tried five times). TCP has no way to say "I have moved", since the address *is* the connection.

And the living one? Ask the server's log and the office router:

```text
web$ cat /run/netlab/quic.log
connection 1: opened by 203.0.113.2 43703
connection 1: stream 0 asks for /clock
connection 1: same client, new address: 203.0.113.2 16250
connection 1: sent a random number there, and it came back
gw$ conntrack -L | grep dport=443
udp      17 108 src=192.168.10.20 dst=192.0.2.80 sport=43703 dport=443 src=192.0.2.80 dst=203.0.113.2 sport=443 dport=43703 [ASSURED] mark=0 use=1
udp      17 119 src=192.168.10.77 dst=192.0.2.80 sport=43703 dport=443 src=192.0.2.80 dst=203.0.113.2 sport=443 dport=16250 [ASSURED] mark=0 use=1
```

The packets from .77 were a new conversation for the [NAT](/networking/ip/nat/) router, so it gave them a new port outside, 16250. From web's side, the client has jumped from one port to another. web found the connection by its ID, sent a random number to the new address, got it back, and carried on. The ID is what did not change. (Recorded in a third window, with `tcpdump -U -n -i eth0 -w /tmp/move.pcap udp port 443`. Four of the lines, two from before and two from after:)

```text
laptop$ tshark -r /tmp/move.pcap -Y 'ip.dst == 192.0.2.80'
   34   4.027176 192.168.10.20 → 192.0.2.80   QUIC 71 Protected Payload (KP0), DCID=b4a902ebbb1b80b8
   37   4.097969 192.168.10.20 → 192.0.2.80   QUIC 75 Protected Payload (KP0), DCID=b4a902ebbb1b80b8
   44   7.055455 192.168.10.77 → 192.0.2.80   QUIC 71 Protected Payload (KP0), DCID=b4a902ebbb1b80b8
   45   7.930989 192.168.10.77 → 192.0.2.80   QUIC 71 Protected Payload (KP0), DCID=b4a902ebbb1b80b8
```

### Nobody shall follow you

`h3get` did not notice that it had a new address, so it kept the old ID. With `--fresh` it pays attention to its address, as a phone does. Start it, and give the laptop its old address back, with the same three commands and the two numbers exchanged:

```text
laptop$ h3get --fresh /clock
tick 1
tick 2
tick 3
tick 4
tick 5
my address is 192.168.10.20 now, so I take a fresh connection ID
tick 6
tick 7
```

```text
laptop$ tshark -r /tmp/move2.pcap -Y 'ip.dst == 192.0.2.80'
   27   4.775601 192.168.10.77 → 192.0.2.80   QUIC 71 Protected Payload (KP0), DCID=44f46ada88ef5103
   30   4.817342 192.168.10.77 → 192.0.2.80   QUIC 75 Protected Payload (KP0), DCID=44f46ada88ef5103
   34   6.794413 192.168.10.20 → 192.0.2.80   UDP 71 47311 → 443 Len=29
   35   6.797225 192.168.10.20 → 192.0.2.80   UDP 71 47311 → 443 Len=29
```

After the move, `tshark` does not even recognise QUIC any more. It says `UDP`, because it has never seen this connection ID. But the server knows it, since it is one of the seven spares that it gave to the client itself. **Those who should know still know, and those who watch have lost the trail.** (One trace is left here: the port 47311 is the same as before. A real phone also sends from a new port.)

Is `nc` still open in the other window? After some seconds, its clock comes back to life: 10, 11, 12, and nothing is left out. Its connection belongs to the address .20, and this address exists again. TCP goes on trying for about 15 minutes. A phone that has left the house does not come back so soon.

### A fault that nobody reports

Somebody has tidied up the office's firewall, and "only what we need" may pass:

```text
gw$ nft insert rule inet filter forward udp dport 443 drop
```

No user complains. But the first page of each site has become slower. What do you see?

```text
laptop$ h3get /index.html
h3get: no answer from 192.0.2.80 on UDP port 443
laptop$ curl -s -o /dev/null -w 'HTTP/%{http_version}\n' https://www.harbor.example/
HTTP/2
```

HTTP/3 is dead, and HTTP/2 works. The server and the way to it are fine then, and the difference is UDP. A browser hides this from its user: if QUIC does not answer within a moment, it takes TCP. Find the place. Record on both ends while `h3get` tries, with `-w /tmp/b.pcap` on the laptop and `-w /tmp/bw.pcap` on web, and compare:

```text
laptop$ tcpdump -ttttt -n -r /tmp/b.pcap
 00:00:00.000000 IP 192.168.10.20.56822 > 192.0.2.80.443: UDP, length 1200
 00:00:00.194225 IP 192.168.10.20.56822 > 192.0.2.80.443: UDP, length 1200
 00:00:00.597472 IP 192.168.10.20.56822 > 192.0.2.80.443: UDP, length 1200
 00:00:01.401437 IP 192.168.10.20.56822 > 192.0.2.80.443: UDP, length 1200
 00:00:03.007240 IP 192.168.10.20.56822 > 192.0.2.80.443: UDP, length 1200
 00:00:06.213877 IP 192.168.10.20.56822 > 192.0.2.80.443: UDP, length 1200
web$ tcpdump -ttttt -n -r /tmp/bw.pcap
```

The laptop asks six times and waits twice as long each time. At web, nothing arrives. So the packets die on the way, and on the way there is one firewall:

```text
gw$ nft -a list chain inet filter forward
table inet filter {
	chain forward { # handle 1
		type filter hook forward priority filter; policy drop;
		udp dport 443 drop # handle 8
		ct state established,related accept # handle 2
		ct state invalid drop # handle 3
		iifname { "eth0", "eth1" } accept # handle 5
		meta l4proto ipv6-icmp accept # handle 6
		limit rate 5/second burst 5 packets log prefix "gw-drop: " # handle 7
	}
}
```

The first rule is the culprit. Every rule has a number, its handle. Delete the rule by it, and prove the repair with the test that failed before:

```text
gw$ nft delete rule inet filter forward handle 8
laptop$ h3get /index.html
/index.html: 16 bytes
```

### On the real internet

Would you like to know whether a site offers HTTP/3? Servers announce it in a header, in an answer over TCP:

```bash
curl -sI https://www.cloudflare.com | grep -i alt-svc
```

`alt-svc: h3=":443"` means: "you can also reach me over HTTP/3, on UDP port 443". That is why a browser often uses HTTP/2 for its first visit and HTTP/3 afterwards.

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

### Build 6: Use it

```python
print("until the first byte of the answer, 80 ms there and back")
for name, trips in (("TCP + TLS 1.2", (TCP, TLS12, ASK)), ("TCP + TLS 1.3", (TCP, TLS13, ASK)), ("QUIC", (QUIC, ASK)), ("QUIC, seen before", (QUIC_AGAIN, ASK))):
    print(f"  {name:20}{first_byte(80, *trips):5} ms")

sent = packets(files=4, parts=10)
print("\nfour files on one connection, packet 21 is lost (part 5 of file 1)")
print("  TCP: ", done_over_tcp(sent, {21}, 80))
print("  QUIC:", done_over_quic(sent, {21}, 80))

print("\nthe phone leaves the Wi-Fi and gets a new address")
for name, by_id in (("TCP", False), ("QUIC", True)):
    s = Server(by_id)
    s.packet("192.168.10.40:50000", "c0ffee", opening=True)
    print(f"  {name:5}", s.packet("100.72.3.9:41000", "c0ffee"))
```

Put the six pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

### Check it

```text
until the first byte of the answer, 80 ms there and back
  TCP + TLS 1.2         320 ms
  TCP + TLS 1.3         240 ms
  QUIC                  160 ms
  QUIC, seen before      80 ms

four files on one connection, packet 21 is lost (part 5 of file 1)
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

Try each one before you open the solutions. The results to expect are in brackets.

1. Lose three packets: once in three different files, and once all three in the same file. When is QUIC's advantage larger? (Packet number = part × 4 + file. If you lose 24, 25 and 26, only file 3 is ready early, after 39 ms, and the others need 104 to 106. If you lose 24, 28 and 32, all in file 0, the other three are ready after 37 to 39 ms. Over TCP, all four need 106 and 112 ms. So QUIC helps most when the losses hit few streams.)
2. Let the server check a new address before it sends much there, as in Step 4. Test it with a thief: ann loads 1,000,000 bytes, and after 200,000 of them somebody sends a copy of one of ann's packets, with the address of a victim as its sender. How many bytes hit the victim? (Without the check 800,000, and ann's download stands still. With it 1,200, which is one packet with the number. It never comes back, so ann gets the whole million.)
3. Open a site that offers HTTP/3 in a browser, with the network part of its developer tools open, and add the column "Protocol". Load the page twice. (The first visit often shows `h2`, because the browser does not know yet that the site speaks HTTP/3. It learns it from `alt-svc`, and the second visit shows `h3`. If `h3` never appears, UDP port 443 is probably blocked on the way.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import random
from collections import Counter


class CarefulServer(Server):
    """2. A download goes to the address that the last packet came from.
    With `check`, a new address first has to give back a random number."""

    def __init__(self, check: bool) -> None:
        super().__init__(by_id=True)
        self.check, self.now, self.asked = check, None, {}
        self.sent = Counter()                       # address -> bytes

    def packet(self, address, connection, opening=False, number=None):
        answer = super().packet(address, connection, opening)
        proved = number is not None and self.asked.get(address) == number
        if opening or proved or not self.check:
            self.now = address
        elif address != self.now:
            self.asked[address] = random.getrandbits(64)
            self.sent[address] += 1200              # a packet with the number
        return answer

    def download(self, size: int) -> None:
        self.sent[self.now] += size


if __name__ == "__main__":
    sent = packets(files=4, parts=10)
    # Packet 24 is part 6 of file 0, and packet 28 is part 7 of file 0.
    for label, lose in (("one loss in each of three files", {24, 25, 26}),
                        ("three losses in one file", {24, 28, 32})):
        print("1.", label)
        print("   TCP: ", done_over_tcp(sent, lose, 80))
        print("   QUIC:", done_over_quic(sent, lose, 80))

    ann, victim = "192.168.10.40:50000", "198.51.100.9:7"
    moved = "100.72.3.9:41000"
    for check in (False, True):
        s = CarefulServer(check)
        s.packet(ann, "c0ffee", opening=True)
        s.download(200_000)
        s.packet(victim, "c0ffee")                  # a copy of ann's packet
        s.download(800_000)
        print(f"2. check: {check!s:6} ann {s.sent[ann]:9,}  "
              f"victim {s.sent[victim]:9,}")

    s.packet(moved, "c0ffee")                       # ann really moves
    s.packet(moved, "c0ffee", number=s.asked[moved])
    s.download(500_000)
    print(f"   ann at the new address: {s.sent[moved]:,}")
```

</details>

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
    print("\nfour files on one connection, packet 21 is lost (part 5 of file 1)")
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

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| The browser uses HTTP/2, although the site offers HTTP/3 | The first visit, or UDP 443 is blocked | Load the page again. If it stays at `h2`, record UDP 443 on your side. Questions without an answer mean a filter on the way. Repair: allow UDP 443 outwards |
| The first page is slow, and later ones are fast | The browser tries QUIC, waits, and goes back to TCP | The same capture. Either allow UDP 443, or `reject` it instead of `drop`, so that the browser gives up at once |
| After a long silence, nothing more comes from the server | The NAT has forgotten the conversation, and what the server sends ends there. (If the client speaks first, the connection goes on. This is what its ID is for) | `conntrack -L -p udp` shows how many seconds are left. Repair: a sign of life from the program more often than that, or a longer `net.netfilter.nf_conntrack_udp_timeout_stream` on the router |
| You cannot find the loss in the capture | It is encrypted | Let the client write its keys (`SSLKEYLOGFILE`), or read the log of the server |
| The server is behind a load balancer, and connections die when phones move | The balancer chooses by address and port, not by connection ID, and sends the moved client to another server | The balancer's settings: it has to understand QUIC. Until then, only new connections help |
| Large packets are dropped | QUIC never lets its packets be cut up | `tracepath` to the server shows the largest size. The opening needs 1200 bytes, plus the headers. If less gets through, QUIC cannot start, and the [MTU](/networking/ip/the-ip-packet/) of the tunnel in between has to grow |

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
