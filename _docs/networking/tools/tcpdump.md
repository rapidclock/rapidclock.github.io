---
title: "tcpdump: See Every Packet"
description: Every other tool gives you an opinion. Tcpdump gives you the packets. Learn to write a filter without fear, to read a line at a glance, and to prove on which side of a cable the fault is.
kind: tool
tool: tcpdump
level: Intermediate
time: 55 min
prereqs:
  - /networking/foundations/layers/
  - /networking/transport/tcp-connections/
next:
  - /networking/tools/wireshark/
  - /networking/diagnosis/cannot-connect/
papers:
  - mccanne-1993
---

## What it is for

"We are sending it." "It never arrives." Two teams, two logs, two truths. This conversation can go on for days.

It ends when somebody looks at the cable. `tcpdump` prints every packet that goes through a network card, one line for each, at the moment when it happens. It has no opinion and it does not guess. If the packet is there, you see it. If it is not there, it was not sent. **Other tools ask the network a question. This one listens to what the network says anyway.**

Many people are afraid of it, because the lines look like noise. But you never read all of it. You ask for a few packets, with a filter, and then you read three or four words in each line.

To practise without live capture privileges, [start with the downloadable recording](#level-8-make-a-filter-prove-itself). You can inspect it on Linux or macOS.

## Your first run

Somebody opens a web page. This is the whole conversation, from the first packet to the last:

{% capture out %}

```text
laptop$ sudo tcpdump -n -i eth0 [[tcp port 80]]
[[23:55:08.862831]] IP [[192.168.10.20.55674 > 192.0.2.80.80]]: [[Flags]] [S], seq 369975501, win 64240, options [mss 1460,…], length 0
23:55:08.940406 IP 192.0.2.80.80 > 192.168.10.20.55674: [[Flags]] [S.], seq 156884130, ack 369975502, win 65160, options [mss 1460,…], length 0
23:55:08.944619 IP 192.168.10.20.55674 > 192.0.2.80.80: [[Flags]] [.], ack 1, win 502, length 0
23:55:08.954018 IP 192.168.10.20.55674 > 192.0.2.80.80: [[Flags]] [P.], seq [[1:74]], ack 1, win 502, length [[73]]: HTTP: GET / HTTP/1.1
23:55:08.990837 IP 192.0.2.80.80 > 192.168.10.20.55674: Flags [.], ack [[74]], win 509, length 0
23:55:09.017404 IP 192.0.2.80.80 > 192.168.10.20.55674: Flags [P.], seq 1:262, ack 74, win 509, length 261: HTTP: HTTP/1.1 200 OK
23:55:09.023158 IP 192.168.10.20.55674 > 192.0.2.80.80: Flags [.], ack 262, win 501, length 0
23:55:09.049121 IP 192.168.10.20.55674 > 192.0.2.80.80: [[Flags]] [F.], seq 74, ack 262, win 501, length 0
23:55:09.087052 IP 192.0.2.80.80 > 192.168.10.20.55674: Flags [F.], seq 262, ack 75, win 509, length 0
23:55:09.087698 IP 192.168.10.20.55674 > 192.0.2.80.80: Flags [.], ack 263, win 501, length 0
```

{% endcapture %}
{% capture notes %}

1. The filter: only this. Without it you would see everything that the machine does.
2. The time, exact to the microsecond. The differences between the lines are what is interesting.
3. From where, to where. The last number after the last dot is the port. The arrow is the direction.
4. `S`: a call. "I would like to talk to you."
5. `S.`: the answer to the call. The dot means "I have received yours".
6. `.`: only "received". Nothing else in it.
7. `P.`: with content.
8. Bytes 1 to 73 of this direction. The numbers begin at 1 for each conversation, so that you can read them.
9. How much content there was. **0 is not a fault.** Half of all packets have none.
10. "I have everything up to byte 73, and 74 is what I expect next."
11. `F.`: "I have finished." Each side says it once.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

(In the recording, each line also has a pair of time stamps. They are left out here.)

Ten lines, and you can retell them: call, answer, confirmed. Request, received, page, received. Goodbye, goodbye, received. If you can read these ten lines, you can read all the others.

## What happens underneath

The kernel hands a copy of each packet to tcpdump directly **at the card**: on the way in before the firewall, on the way out after it. So you see what is really on the wire.

{% include viz.html type="net-scene" group="kernel" title="Where the copy is made" %}

1. Follow the packet from the card upwards. The place where tcpdump listens is the first one.
2. So what does it mean if you see a packet in tcpdump and the program does not receive it? It was lost **inside this machine**: a firewall rule, a full buffer, or nobody is listening.
3. And if you do not see it at all? Then it never arrived. The fault is further out.

This is the most useful sentence about tcpdump: **a packet that you see has arrived, even if the firewall throws it away afterwards.**

## Level by level

### Level 1: Four switches that you always need

- **`-n`**: no names. Otherwise tcpdump asks the name server about each address, and you see its own questions in between.
- **`-i eth0`**: which card. `-i any` listens on all of them, and on Linux it tells you which card it was. List them with `-D`.
- **`-c 20`**: stop after 20 packets. A safety rope on a busy machine.
- **A filter.** On a server with SSH you **have to** exclude your own session, otherwise each line causes new packets, and these cause new lines.

```text
sudo tcpdump -n -i eth0 -c 20 not port 22
```

It needs `sudo`, for a good reason: you see everything that is not encrypted. On other people's networks, you may only do this if they have allowed it.

### Level 2: Filters, one word at a time

A filter is a small sentence. It is made of three kinds of words: **which direction** (`src`, `dst`), **what** (`host`, `net`, `port`), and **which protocol** (`tcp`, `udp`, `icmp`, `arp`, `ip6`). Join them with `and`, `or` and `not`.

| You want | Filter |
| --- | --- |
| Everything to and from one machine | `host 192.0.2.80` |
| Only what comes from it | `src host 192.0.2.80` |
| A whole network | `net 192.168.10.0/24` |
| One service | `tcp port 443` |
| Several ports | `portrange 8000-8099` |
| Name lookups | `port 53` |
| DHCP | `port 67 or port 68` |
| Pings and all ICMP errors | `icmp or icmp6` |
| Who asks for whom? | `arp` |
| One conversation between two machines | `host 192.0.2.80 and host 192.168.10.20` |
| Everything except my SSH session | `not port 22` |
| Only calls and refusals | <code>'tcp[tcpflags] &amp; (tcp-syn&#124;tcp-rst) != 0'</code> |
| Only large packets | `greater 1400` |
| Inside a VLAN | `vlan 10 and host 192.0.2.80` |

Put filters with brackets, stars or `&` into quotation marks, because otherwise the shell would try to understand them.

Two traps. `vlan` changes the meaning of everything that comes after it, so it must be at the beginning. And a filter with `port` does not match the later pieces of a fragmented packet, since only the first piece has a port number.

The best filter for a beginner is the one with calls and refusals. On a busy server it shows you, in a few lines, who wants to talk to whom, and whether they succeed:

```text
laptop$ tcpdump -n -i eth0 'tcp[tcpflags] & (tcp-syn|tcp-rst) != 0'
23:55:44.260598 IP 192.168.10.20.35556 > 192.0.2.80.80: Flags [S], seq 3377326642, win 64240, options [mss 146
23:55:44.292342 IP 192.0.2.80.80 > 192.168.10.20.35556: Flags [S.], seq 4071083043, ack 3377326643, win 65160,
23:55:45.031378 IP 192.168.10.20.39700 > 192.0.2.80.81: Flags [S], seq 2600152023, win 64240, options [mss 146
23:55:45.055853 IP 192.0.2.80.81 > 192.168.10.20.39700: Flags [R.], seq 0, ack 2600152024, win 0, length 0
```

### Level 3: Faults have a shape

You don't have to understand every number. After a while you recognise the picture.

**Refused.** A call, and at once an `R`:

```text
laptop$ tcpdump -n -i eth0 tcp port 81
23:55:19.239245 IP 192.168.10.20.54358 > 192.0.2.80.81: Flags [S], seq 3096169448, win 64240, options [mss 146
23:55:19.269118 IP 192.0.2.80.81 > 192.168.10.20.54358: Flags [R.], seq 0, ack 3096169449, win 0, length 0
```

**Silence.** The same call again and again, with the same number, and nothing comes back:

```text
laptop$ tcpdump -n -i eth0 tcp port 25
23:55:23.594239 IP 192.168.10.20.41816 > 192.0.2.99.25: Flags [S], seq 3652191924, win 64240, options [mss 146
23:55:24.637483 IP 192.168.10.20.41816 > 192.0.2.99.25: Flags [S], seq 3652191924, win 64240, options [mss 146
23:55:25.659163 IP 192.168.10.20.41816 > 192.0.2.99.25: Flags [S], seq 3652191924, win 64240, options [mss 146
23:55:26.683009 IP 192.168.10.20.41816 > 192.0.2.99.25: Flags [S], seq 3652191924, win 64240, options [mss 146
```

Look at `seq`: always 3652191924. It is one and the same call, repeated. A firewall that swallows, or nobody there.

But is it really silence? The filter `tcp port 25` shows only TCP. If a router or a firewall on the way refuses, it does that with an ICMP message, and from its *own* address. This filter has thrown it away. So always add `or icmp`:

```text
laptop$ tcpdump -t -n -i eth0 'host 192.0.2.99 or icmp'
IP 192.168.10.20.36548 > 192.0.2.99.25: Flags [S], seq 2496093449, win 64240, options [mss 146
IP 192.168.10.20.36548 > 192.0.2.99.25: Flags [S], seq 2496093449, win 64240, options [mss 146
IP 192.168.10.20.36548 > 192.0.2.99.25: Flags [S], seq 2496093449, win 64240, options [mss 146
IP 192.168.10.20.36548 > 192.0.2.99.25: Flags [S], seq 2496093449, win 64240, options [mss 146
IP 198.51.100.2 > 192.168.10.20: ICMP host 192.0.2.99 unreachable, length 68
```

It is not silence at all. After three seconds, the last router before the goal has said that nobody lives there.

**The name server answers, but slowly.**

```text
laptop$ tcpdump -n -i eth0 port 53
23:55:30.416672 IP 192.168.10.20.39502 > 192.168.10.1.53: 10573+ [1au] A? web.harbor.example. (59)
23:55:30.597363 IP 192.168.10.1.53 > 192.168.10.20.39502: 10573 1/0/1 A 192.0.2.80 (91)
```

The number 10573 connects the question and the answer. Between the two there are 181 milliseconds. A `+` means "please find out for me". If the answer is missing, you see the same question again after five seconds. This is the well-known "everything takes five seconds longer".

**A one-way street.** You see packets going out, and none coming back. Or you see the answers coming in, and the program still says "timeout". In the first case the fault is outside, and in the second it is in this machine.

### Level 4: On both sides at the same time

This is the method that ends the argument from the beginning. Listen at two places **at the same time**, with the same filter:

```text
laptop$ sudo tcpdump -n -i eth0 host 192.0.2.80 and tcp port 443
web$    sudo tcpdump -n -i eth0 host 203.0.113.2 and tcp port 443
```

Now try the connection once, for example with `curl -4 -m 5 https://web.harbor.example/`, and compare. (The `-4` matters. Without it, the laptop prefers IPv6, and then not one packet fits the filter `host 192.0.2.80`. Both windows stay empty, although everything works.)

| Laptop sees | Server sees | So |
| --- | --- | --- |
| The call goes out | Nothing | It is lost on the way **there** |
| The call goes out, nothing comes back | The call comes in, the answer goes out | It is lost on the way **back** |
| The call goes out, nothing comes back | The call comes in, no answer | The server does not want to: its firewall |
| Call and answer | The same | The network is fine. Look at the program |

Then you go to the middle, to a router, and halve the way again. Each measurement removes half of the suspects. In the second line of the commands above, note the other address: behind the office router, you are called [203.0.113.2](/networking/ip/nat/). People forget this, see nothing on the server, and draw the wrong conclusion.

### Level 5: Look inside

`-A` prints the content as text. For everything without encryption, you can read along:

```text
laptop$ sudo tcpdump -n -A -i eth0 'tcp port 80 and greater 80'
23:55:14.115394 IP 192.168.10.20.55686 > 192.0.2.80.80: Flags [P.], length 73: HTTP: GET / HTTP/1.1
E..}>.@.@.n...
....P...P..`.6ls^.....|.....
zvn..`.WGET / HTTP/1.1
Host: 192.0.2.80
User-Agent: curl/8.5.0
Accept: */*
```

The gibberish at the beginning is the headers, which are not text. After that you can read the request. This is what everybody on the way could read too. (`greater 80` leaves out the small packets without content.)

`-e` shows the hardware addresses as well, and you need them when you suspect the switch or ARP:

```text
laptop$ tcpdump -n -e -i eth0 icmp or arp
23:55:34.768925 02:00:00:00:10:20 > ff:ff:ff:ff:ff:ff, ethertype ARP (0x0806), length 42: Request who-has 192.168.10.1 tell 192.168.10.20, length 28
23:55:34.769788 02:00:00:00:10:01 > 02:00:00:00:10:20, ethertype ARP (0x0806), length 42: Reply 192.168.10.1 is-at 02:00:00:00:10:01, length 28
23:55:34.769880 02:00:00:00:10:20 > 02:00:00:00:10:01, ethertype IPv4 (0x0800), length 98: 192.168.10.20 > 192.0.2.80: ICMP echo request, id 8270, seq 1, length 64
23:55:34.797301 02:00:00:00:10:01 > 02:00:00:00:10:20, ethertype IPv4 (0x0800), length 98: 192.0.2.80 > 192.168.10.20: ICMP echo reply, id 8270, seq 1, length 64
```

Look at the third line. The packet is for 192.0.2.80, but the frame goes to `…:10:01`, the router. That is [the layer below](/networking/foundations/layers/), live.

`-v` shows more about the IP header: the TTL, the number, and whether it may be split. And `-X` prints the captured bytes after the link header in hex and text.

### Level 6: Record now, look later

Reading live is for simple cases. For everything else, write the packets into a file:

```text
sudo tcpdump -n -i eth0 -w monday.pcap host 192.0.2.80
tcpdump -n -r monday.pcap 'tcp port 443'
```

You read it with `-r`, with any filter, as often as you like, and on another machine. [Wireshark](/networking/tools/wireshark/) opens it too, and that is where you will want to look at anything longer than a page.

What about a fault that comes twice a week, at night? Let it run in a circle. This keeps ten files of 100 megabytes each and always overwrites the oldest:

```text
sudo tcpdump -n -i eth0 -W 10 -C 100 -w /var/log/harbor-capture/ring.pcap 'port 443 or port 53'
```

Choose a dedicated private directory first. The example assumes `/var/log/harbor-capture` already exists and the account tcpdump uses after dropping privileges can write there. Confirm permissions, free space and rotation with a short test. Stop when the event happens.

`-s 128` keeps at most the first 128 bytes per packet. Header sizes vary. That prefix can contain names, cookies or part of a request. Treat it as sensitive even if you asked only for a small sample.

<div class="callout callout-warn" markdown="1">
**A recording contains what people have written, clicked and typed**, as far as it was not encrypted. Treat it like a letter that belongs to somebody else. Record as little as possible, delete it when you are done, and do not attach it to a public ticket.
</div>

### Level 7: Three things that look strange and are not

- **Packets that are too large.** You see `length 14480` on a line that carries only 1500 bytes. The card does the cutting, after tcpdump has seen the packet. The tool [ethtool](/networking/tools/ethtool/) can turn this off.
- **`cksum … (incorrect)`** on packets that this machine sends. The card calculates the checksum, also after tcpdump has seen the packet. Compare at the other end and check the capture length before diagnosing corruption.
- **`packets dropped by kernel`** at the end. Tcpdump was too slow, and your recording has holes. Use a narrower filter, or `-w` instead of the screen.

On a Mac, the cards have other names (`en0`), and there is one special thing: Apple's tcpdump can show which program a packet belongs to, with `-k NP`.

### Level 8: Make a filter prove itself

Download [session.pcap](/assets/labs/session.pcap) and open a terminal in that directory. This is a fixed Harbor recording. You can repeat a measurement against exactly the same packets without administrator rights. Read the file with `-r`. The messages about the file type appear on the error stream and stay out of the counts below.

```bash
tcpdump -nnr session.pcap -c 4
tcpdump -nnr session.pcap 'udp dst port 53'
tcpdump -nnr session.pcap 'udp src port 53'
```

Find the first two questions. The laptop sends both from the same temporary port to `192.168.10.1`. Look for the name and type, A for IPv4 and AAAA for IPv6. On the replies the ports have changed sides. Match the question number printed before each name with the same number in the opposite direction. Just pairing consecutive lines would join two requests.

Now predict three counts. `wc -l` counts lines. These commands use the default one-line TCP summaries, with no payload dumps or verbose wrapping.

```bash
tcpdump -nnr session.pcap 'tcp port 80' | wc -l
tcpdump -nnr session.pcap 'host 192.0.2.80 and (tcp port 80 or tcp port 81)' | wc -l
tcpdump -nnr session.pcap 'tcp port 80 or tcp port 81 and host 192.0.2.80' | wc -l
```

<details class="solution" markdown="1">
<summary>Why can there be fewer packets when we add a port?</summary>

There are **13** on port 80. Ten belong to the web server and three go to `192.0.2.99`. The second filter keeps ten plus two for port 81, giving **12**. The third also gives **12**. In the packet filter language `and` and `or` have equal precedence and group from the left. `not` binds more tightly. Put parentheses around every choice and quote the whole expression so the shell leaves it alone.

Move the host condition to the beginning **without** parentheses. Now the port 81 branch can match any host. The total happens to stay the same here because both port 81 packets involve this server. A correct count on one file cannot prove the filter is correct for every file.

</details>

A port filter needs the relevant transport header. Later IP fragments may lack it. A tunnel can hide it. If the count surprises you, start with a short sample scoped to the two lab hosts and inspect the outer protocol with `-e -v` before narrowing it.

### Level 9: Put the failed connection on a timeline

```bash
tcpdump -nn -ttttt -r session.pcap 'tcp port 81'
tcpdump -nn -ttttt -r session.pcap 'host 192.0.2.99 and tcp port 80'
tcpdump -nn -tt -r session.pcap 'tcp port 81'
```

1. On port 81 follow the addresses. A SYN goes out and a reset with an acknowledgement comes back. The attempt received an explicit rejection. Check the server listener with [ss](/networking/tools/ss/) and the rejecting policy. A device on the path can also send a reset.
2. For `.99` find the same source port, destination port and initial sequence number across three SYNs. Count this as one attempt with retries. Write down the intervals by subtracting adjacent times. Both should be about one second. `-ttttt` measures from the first displayed packet in each run, so the two zeroes are different instants.
3. Use `-tt` for seconds since the Unix epoch when lining up two recordings. Compare a packet present in both to estimate clock offset. Match sequence numbers with `-S` and remember that a translator may rewrite ports. A reply missing on the laptop could have been lost in either direction. Broaden the view to `icmp` in this file. Frame 64 reports a host unreachable error from a router. The TCP filter hid that clue. A second observation point can narrow down where forwarding failed.

### Level 10: Know when the recorder lost the evidence

A packet must reach the observation point, pass the filter, fit in the capture buffer and be written before it becomes a line you can read. Those are separate places to lose information.

- **A short copy.** The snapshot length limits bytes saved per packet. `[|tcp]` can mean the decoder ran out of bytes. Compare saved and original lengths in [Wireshark](/networking/tools/wireshark/). Reading again with a larger `-s` cannot restore missing bytes.
- **A missing packet.** Save the counters printed when a live capture stops. Kernel drops indicate gaps at the recorder. The meaning of “received by filter” varies by system. Dividing drops by that number is an unreliable estimate of network loss.
- **A missing interval.** Keep the start and stop times and the earliest file still in a rotation. A ring of four 25 MB files at 5 MB per second holds about 20 seconds at most, less just after a file is replaced. A report arriving a minute late may describe traffic already overwritten.

In an approved test, use a narrower filter and file output first. If short bursts still overflow, try a larger capture buffer with `-B 4096` (KiB), then repeat at the same traffic rate. Check drops and disk throughput. A buffer absorbs bursts but cannot make slow storage keep up forever. With `-G` use a filename containing a timestamp that changes each rotation. With `-G` alone plus `-W`, reaching the file count ends the capture. For a rolling size limit use `-C` with `-W`.

### Level 11: Check a DNS policy without reading every name

Harbor expects this laptop's ordinary DNS requests to go to the gateway. Start with a specific claim about outbound traffic. Count the allowed requests and the exceptions separately.

```bash
tcpdump -nnr session.pcap 'src host 192.168.10.20 and dst port 53 and dst host 192.168.10.1' | wc -l
tcpdump -nnr session.pcap 'src host 192.168.10.20 and dst port 53 and not dst host 192.168.10.1' | wc -l
```

<details class="solution" markdown="1">
<summary>What can you report, and what would you do about one exception?</summary>

Seven packets match the expected path and zero match the exception. This covers the recorded interval, this IPv4 source and visible port 53 traffic. Cached answers, encrypted DNS over HTTPS and lookups inside a VPN can leave no such packet.

For an exception record time and endpoints. Check the approved VPN resolver list, address configuration and application settings before calling it malicious. If a policy really drifted, restore the intended resolver, repeat the comparison and confirm a new lab lookup still succeeds. Keep the minimum evidence required by the [incident procedure](/cybersecurity/response/evidence/). A ticket rarely needs the full recording.

</details>

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `[S]`, `[S.]`, `[.]` | The connection is open | The rest is about the program |
| `[S]` again and again | Nobody answers | Listen on the other side: does it arrive there? |
| `[S]`, then `[R.]` | Refused | [ss](/networking/tools/ss/) on the server |
| `[R]` in the middle | Somebody has cut the conversation | Who has sent it? Compare its TTL with the others (`-v`). A difference is a clue. Compare captures at both ends |
| The same `seq` twice, with content | Possible retransmission, duplicate capture or delayed acknowledgement | Count how many. Wireshark does that for you |
| `win 0` | "Stop, I have no more room" | The receiving **program** is too slow |
| `ICMP … unreachable - need to frag` | The packet is too large for the way ahead | [MTU](/networking/ip/the-ip-packet/) |
| `ICMP … admin prohibited` | A firewall that says so | The address in front tells you which one |
| Only packets in one direction | Wrong side, wrong card, or the way back is another one | `-i any`. If there are two routers, look at both |
| Nothing at all | The filter is wrong, or nothing arrives | Try it without a filter: `-c 10` |

## What people get wrong

- **"I see it in tcpdump, so the firewall lets it through."** You see it **before** the firewall. Look for an answer.
- **"I don't see it, so it was not sent."** First check that you see anything. Wrong card, a tunnel, a VLAN, and IPv6 are the usual reasons. `host 192.0.2.80` finds nothing if the two are talking over IPv6. Try `tcp port 443` alone.
- **"With tcpdump I can see what my neighbours do."** Not on a [switch](/networking/link/switching/). It gives you only your own packets. You have to listen at the router or at a mirror port.
- **"There are repeated packets, so that is the problem."** A few are normal. Ten in a hundred are not.
- **"I'll just let it run on the production server."** A recording without a filter on a fast line fills a disk in minutes. Use `-c`, or `-W` and `-C`.

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, run <code>netlab.sh break return-route</code>. Listen on <code>web</code> and on <code>laptop</code> while the laptop pings 192.0.2.80. What do you see at each place?</summary>
<p>On <code>web</code>, the requests arrive and the answers go out. On <code>laptop</code>, only the requests go out. So it is lost on the way back. The window on <code>web</code> even names the place, if your filter lets ICMP through: <code>IP 192.0.2.1 &gt; 192.0.2.80: ICMP net 203.0.113.2 unreachable</code>. 192.0.2.1 is <code>isp2</code>. Go there next: there the answers come in on one card and never go out on the other. It has no route for them.</p>
<p><strong>Repair and proof:</strong> <code>run isp2 ip route add 203.0.113.0/29 via 198.51.100.1</code>, then <code>netlab.sh check</code>. This router belongs to the provider. In real life you cannot repair it, but you can send them exactly these two observations.</p>
</details>

<details class="check">
<summary>Write a filter for this: name lookups that go to any server except 192.168.10.1. What could you find with it?</summary>
<p><code>dst port 53 and not dst host 192.168.10.1</code>. You find traffic to another destination on this port. Check for approved alternate resolvers and misconfiguration before investigating malicious activity.</p>
</details>

<details class="check">
<summary>Open two windows on your own computer. In one, run <code>sudo tcpdump -n -i any port 53</code>. In the other, open a page that you have never visited. How many names are looked up for one page?</summary>
<p>Often between ten and fifty: images, fonts, advertising, statistics. If you see none, your browser uses encrypted DNS, or the answer was stored.</p>
</details>

## The paper behind this

{% include paper.html id="mccanne-1993" %}

## Check yourself

<details class="check">
<summary>On the server you see the call <code>[S]</code> come in, five times, with the same number. No answer goes out. The program is listening on the right port. What do you suspect?</summary>
<p>The server's own firewall. Tcpdump sees packets before it. If nobody were listening, the kernel would answer with <code>[R.]</code>. Complete silence means that a rule throws the call away.</p>
</details>

<details class="check">
<summary>You see <code>length 65160</code> in a packet to the internet. A colleague says that the MTU is wrong. Are they right?</summary>
<p>No. The kernel hands large pieces to the card, and the card cuts them into packets of the right size. Tcpdump looks at the place before that. On the wire they are at most 1500 bytes.</p>
</details>

<details class="check">
<summary>The first line has the time 10:00:01.000, the answer 10:00:01.180. Ping to the same machine takes 20 ms. Where do the other 160 ms come from?</summary>
<p>From the server. The network needs 20 ms for both ways, whatever is in the packet. The rest is the time that the machine at the other end needed to answer. If the first line is a call and the second is its answer, then the server's kernel is very busy. If it is a request, the program is thinking.</p>
</details>
