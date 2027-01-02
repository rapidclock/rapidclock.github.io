---
title: "tcpdump: See Every Packet"
description: Every other tool gives you an opinion. Tcpdump gives you the packets. Learn to write a filter without fear, to read a line at a glance, and to prove on which side of a cable the fault is.
kind: tool
tool: tcpdump
level: Intermediate
time: 1 h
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

No lab, or no administrator rights? [Level 8](#level-8-does-your-filter-do-what-you-think) works with a ready recording, on every computer that has `tcpdump`.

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

1. Follow the packet from the card upwards. In step 4 it reaches the place where tcpdump listens: behind the card and its ring, and in front of the first firewall rule.
2. So what does it mean if you see a packet in tcpdump and the program does not receive it? It was lost **inside this machine**: a firewall rule, a full buffer, or nobody is listening.
3. And if you do not see it at all? Then it almost always never arrived, and the fault is further out. The exception is in steps 2 and 3: the card throws away damaged frames, and its ring can be full. `ip -s link show eth0` counts them, under `errors` and `missed`.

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

The best filter for a beginner is the one with calls and refusals. On a busy server it shows you, in a few lines, who wants to talk to whom, and whether they succeed. But `tcp[…]` sees only IPv4. For connections over IPv6 the filter is `'ip6 and tcp and ip6[53] & 6 != 0'`: the flags lie 53 bytes behind the beginning of the packet, and 6 is a call (2) plus a refusal (4).

```text
laptop$ tcpdump -n -i eth0 'tcp[tcpflags] & (tcp-syn|tcp-rst) != 0'
23:55:44.260598 IP 192.168.10.20.35556 > 192.0.2.80.80: Flags [S], seq 3377326642, win 64240, options [mss 1460,…], length 0
23:55:44.292342 IP 192.0.2.80.80 > 192.168.10.20.35556: Flags [S.], seq 4071083043, ack 3377326643, win 65160, options [mss 1460,…], length 0
23:55:45.031378 IP 192.168.10.20.39700 > 192.0.2.80.81: Flags [S], seq 2600152023, win 64240, options [mss 1460,…], length 0
23:55:45.055853 IP 192.0.2.80.81 > 192.168.10.20.39700: Flags [R.], seq 0, ack 2600152024, win 0, length 0
```

### Level 3: Faults have a shape

You don't have to understand every number. After a while you recognise the picture.

**Refused.** A call, and at once an `R`:

```text
laptop$ tcpdump -n -i eth0 tcp port 81
23:55:19.239245 IP 192.168.10.20.54358 > 192.0.2.80.81: Flags [S], seq 3096169448, win 64240, options [mss 1460,…], length 0
23:55:19.269118 IP 192.0.2.80.81 > 192.168.10.20.54358: Flags [R.], seq 0, ack 3096169449, win 0, length 0
```

**Silence.** The same call again and again, with the same number, and nothing comes back:

```text
laptop$ tcpdump -n -i eth0 tcp port 25
23:55:23.594239 IP 192.168.10.20.41816 > 192.0.2.99.25: Flags [S], seq 3652191924, win 64240, options [mss 1460,…], length 0
23:55:24.637483 IP 192.168.10.20.41816 > 192.0.2.99.25: Flags [S], seq 3652191924, win 64240, options [mss 1460,…], length 0
23:55:25.659163 IP 192.168.10.20.41816 > 192.0.2.99.25: Flags [S], seq 3652191924, win 64240, options [mss 1460,…], length 0
23:55:26.683009 IP 192.168.10.20.41816 > 192.0.2.99.25: Flags [S], seq 3652191924, win 64240, options [mss 1460,…], length 0
```

Look at `seq`: always 3652191924. It is one and the same call, repeated. A firewall that swallows, or nobody there.

But is it really silence? The filter `tcp port 25` shows only TCP. If a router or a firewall on the way refuses, it does that with an ICMP message, and from its *own* address. This filter has thrown it away. So always add `or icmp`:

```text
laptop$ tcpdump -t -n -i eth0 'host 192.0.2.99 or icmp'
IP 192.168.10.20.36548 > 192.0.2.99.25: Flags [S], seq 2496093449, win 64240, options [mss 1460,…], length 0
IP 192.168.10.20.36548 > 192.0.2.99.25: Flags [S], seq 2496093449, win 64240, options [mss 1460,…], length 0
IP 192.168.10.20.36548 > 192.0.2.99.25: Flags [S], seq 2496093449, win 64240, options [mss 1460,…], length 0
IP 192.168.10.20.36548 > 192.0.2.99.25: Flags [S], seq 2496093449, win 64240, options [mss 1460,…], length 0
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
| The call goes out, nothing comes back | The call comes in, no answer | The server does not want to: its firewall. Or it can't: the program's queue is full (`Recv-Q` in `ss -tln`) |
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

`-v` shows more about the IP header: the TTL, the number, and whether it may be split. And `-X` shows every byte after the frame header, once as a number and once as text. With `-XX` you see the frame header, too.

### Level 6: Record now, look later

Reading live is for simple cases. For everything else, write the packets into a file:

```text
sudo tcpdump -n -i eth0 -w monday.pcap host 192.0.2.80
tcpdump -n -r monday.pcap 'tcp port 443'
```

You read it with `-r`, with any filter, as often as you like, and on another machine. [Wireshark](/networking/tools/wireshark/) opens it too, and that is where you will want to look at anything longer than a page.

What about a fault that comes twice a week, at night? Let it run in a circle. This keeps ten files of 100 megabytes each and always overwrites the oldest:

```text
laptop$ sudo install -d -o tcpdump -m 700 /var/captures
laptop$ sudo tcpdump -n -i eth0 -W 10 -C 100 -w /var/captures/ring.pcap 'port 443 or port 53'
```

Why a folder of its own? This happens if you write the ring into the folder in which you are working:

```text
laptop$ sudo tcpdump -n -i eth0 -W 3 -C 1 -w ring.pcap host 192.0.2.80
tcpdump: ring.pcap0: Permission denied
```

You are the administrator, and still it says `Permission denied`. The reason is a good one. A program that reads whatever strangers send should have as few rights as possible. So tcpdump gives up its rights as soon as it listens, and becomes a user of its own with the name `tcpdump`. This user may not write into your folder.

`install -d` makes a folder, `-o tcpdump` gives it to this user, and `-m 700` keeps everybody else out. (`/tmp` works too, but there everybody on this computer can read along. On some systems the user has another name.) Then it runs, here with a small ring of three files with one megabyte each:

```text
laptop$ sudo tcpdump -n -i eth0 -W 3 -C 1 -w /var/captures/ring.pcap host 192.0.2.80
^C
laptop$ sudo ls -l --time-style=full-iso /var/captures
total 2856
-rw-r--r-- 1 tcpdump tcpdump  907726 2026-12-29 08:49:08.722000000 +0000 ring.pcap0
-rw-r--r-- 1 tcpdump tcpdump 1005540 2026-12-29 08:49:08.346000000 +0000 ring.pcap1
-rw-r--r-- 1 tcpdump tcpdump 1004954 2026-12-29 08:49:08.519000000 +0000 ring.pcap2
```

(The second command shows the files afterwards.) And look at the times. The oldest file ends at 08.346 and the newest at 08.722. During a large download, this ring holds half a second. How long is *your* night? [Level 10](#level-10-when-the-recording-has-holes) calculates it.

**Now you want to go home. If you close the window, tcpdump ends too.** `nohup` keeps it alive, and what it wants to say goes into a file:

```bash
sudo sh -c 'nohup tcpdump -n -i eth0 -W 10 -C 100 -w /var/captures/ring.pcap "port 443 or port 53" > /dev/null 2> /var/captures/messages.txt &'
```

Before you leave, three looks: is it running (`pgrep -a tcpdump`), are the files there (`sudo ls -l /var/captures`), and is there enough space for the whole ring (`df -h /var/captures`)? A full disk at night is a worse fault than the one that you are looking for.

**In the morning, the first thing you do is stop it.** As long as it runs, it goes on overwriting the oldest file, and this is perhaps the one you need. Then read its last words, and find out from when the recording is:

```text
laptop$ sudo pkill -INT tcpdump; sleep 1; sudo tail -n 3 /var/captures/messages.txt
15748 packets captured
15748 packets received by filter
0 packets dropped by kernel
laptop$ sudo sh -c 'for f in /var/captures/ring.pcap*; do echo "$f $(tcpdump -n -tttt -r $f -c 1 2> /dev/null | cut -c1-19)"; done' | sort -k 2 | head -n 3
/var/captures/ring.pcap2 2026-12-29 14:39:38
/var/captures/ring.pcap3 2026-12-29 14:39:38
/var/captures/ring.pcap4 2026-12-29 14:39:39
```

(The folder belongs to `tcpdump` and not to you, so every line needs `sudo`. `ls -l` only shows when each file *ended*. This loop shows the first packet of each, and the oldest file on top. If Wireshark is installed, `capinfos -a -e FILE` shows both.) The night was held from the first of these times on. Copy the files away before you read them.

If you need only the headers, `-s 128` keeps the first 128 bytes of each packet. That saves much space. But it is not a protection of secrets. The headers take 66 bytes with IPv4 and 86 with IPv6, and what follows is content: the beginning of a request, with a password in its address if somebody was careless, and every name that was looked up. Handle such a file as carefully as a whole one.

<div class="callout callout-warn" markdown="1">
**A recording contains what people have written, clicked and typed**, as far as it was not encrypted. Treat it like a letter that belongs to somebody else. Record as little as possible, delete it when you are done, and do not attach it to a public ticket.
</div>

### Level 7: Three things that look strange and are not

- **Packets that are too large.** You see `length 14480` on a line that carries only 1500 bytes. On the way out, the card does the cutting, after tcpdump has seen the packet. On the way in, the pieces have been put together before tcpdump sees them. The tool [ethtool](/networking/tools/ethtool/) can turn both off.
- **`cksum … (incorrect)`** on packets that this machine sends. The card calculates the checksum, also after tcpdump has seen the packet. For packets that **arrive** it is a real fault, if they were recorded whole and came over a real cable. Between virtual machines or containers on one computer, and in the lab, nobody calculates it, and it is "incorrect" everywhere.
- **`packets dropped by kernel`** at the end. Tcpdump was too slow, and your recording has holes. Use a narrower filter, or `-w` instead of the screen.

On a Mac, the cards have other names (`en0`), and there is one special thing: Apple's tcpdump can show which program a packet belongs to, with `-k NP`.

### Level 8: Does your filter do what you think?

A wrong filter gives no message. It just shows you too much or too little, and you believe it. So test your filters where you know the answer: on a recording that never changes.

Download [session.pcap](/assets/labs/session.pcap). It is half a minute from the lab, and 501 packets are in it. You read a file with `-r`, and for that you don't need to be an administrator.

```text
$ tcpdump -n -r session.pcap 'udp port 53' -c 4
00:01:04.856749 IP 192.168.10.20.56460 > 192.168.10.1.53: 27572+ A? web.harbor.example. (36)
00:01:04.860603 IP 192.168.10.20.56460 > 192.168.10.1.53: 21530+ AAAA? web.harbor.example. (36)
00:01:04.961992 IP 192.168.10.1.53 > 192.168.10.20.56460: 27572 1/0/0 A 192.0.2.80 (52)
00:01:04.963174 IP 192.168.10.1.53 > 192.168.10.20.56460: 21530 1/0/0 AAAA 2001:db8:80::80 (64)
```

Two questions, two answers. Which belongs to which? All four lines have the same two addresses and the same ports. The number after the arrow's end is what connects them: 27572 with 27572, 21530 with 21530. Whoever simply takes one line after the other as a pair is right here, and wrong as soon as an answer is late.

Now a filter with two ports. We want everything between us and the server 192.0.2.80, on port 80 or 81. With `wc -l` you count the lines:

```text
$ tcpdump -n -r session.pcap 'host 192.0.2.80 and tcp port 81 or tcp port 80' | wc -l
15
$ tcpdump -n -r session.pcap 'host 192.0.2.80 and (tcp port 81 or tcp port 80)' | wc -l
12
```

(Tcpdump also prints a line "reading from file …". It is left out here.)

<details class="check">
<summary>Three packets too many without the brackets. Where do they come from?</summary>
<p>From another machine. In a filter, <code>and</code> and <code>or</code> have the same rank, and they are read from left to right. So the first filter means: (this server and port 81), <strong>or port 80 with anybody</strong>. In the recording, somebody also knocks three times at port 80 of 192.0.2.99, where nobody lives. Whoever reports "15 packets with our server" has counted a stranger.</p>
</details>

**Put brackets around everything that belongs together with `or`.** And put the whole filter into quotation marks, because brackets mean something to the shell. Then count once with the filter and once with its opposite, `not (…)`. The two must add up to the whole.

If a filter finds nothing although you are sure, look at a few packets without it: `-c 10 -e -v`. Perhaps they are in a VLAN, in a tunnel, or it is IPv6.

### Level 9: A clock beside every line

The time in front of a line tells you *when*. Mostly you want to know *how long*. There are other clocks for that:

- `-ttt`: the time since the line before.
- `-ttttt`: the time since the first line that is shown.
- `-tt`: the seconds since 1970, one number for the whole world.

The attempt to reach port 81:

```text
$ tcpdump -n -ttttt -r session.pcap 'tcp port 81'
 00:00:00.000000 IP 192.168.10.20.50322 > 192.0.2.80.81: Flags [S], seq 3000748949, win 64240, options [mss 1460,…], length 0
 00:00:00.026229 IP 192.0.2.80.81 > 192.168.10.20.50322: Flags [R.], seq 0, ack 3000748950, win 0, length 0
```

A call, and after 26 milliseconds a refusal. Somebody is there and says no. And now the machine where nobody lives:

```text
$ tcpdump -n -ttttt -r session.pcap 'host 192.0.2.99 and tcp port 80'
 00:00:00.000000 IP 192.168.10.20.42484 > 192.0.2.99.80: Flags [S], seq 4278319207, win 64240, options [mss 1460,…], length 0
 00:00:01.005048 IP 192.168.10.20.42484 > 192.0.2.99.80: Flags [S], seq 4278319207, win 64240, options [mss 1460,…], length 0
 00:00:02.028303 IP 192.168.10.20.42484 > 192.0.2.99.80: Flags [S], seq 4278319207, win 64240, options [mss 1460,…], length 0
```

Three lines, always the same `seq`: one attempt with two repetitions, one second apart. (Older systems wait 1, 2, 4 seconds.) Is it really silence? You know the trap from level 3. The same again, and this time ICMP may come along:

```text
$ tcpdump -n -ttttt -r session.pcap 'host 192.0.2.99 and tcp port 80 or icmp'
 00:00:12.102002 IP 192.168.10.20.42484 > 192.0.2.99.80: Flags [S], seq 4278319207, win 64240, options [mss 1460,…], length 0
 00:00:13.107050 IP 192.168.10.20.42484 > 192.0.2.99.80: Flags [S], seq 4278319207, win 64240, options [mss 1460,…], length 0
 00:00:14.130305 IP 192.168.10.20.42484 > 192.0.2.99.80: Flags [S], seq 4278319207, win 64240, options [mss 1460,…], length 0
 00:00:15.240423 IP 198.51.100.2 > 192.168.10.20: ICMP host 192.0.2.99 unreachable, length 68
 00:00:15.241146 IP 198.51.100.2 > 192.168.10.20: ICMP host 192.0.2.99 unreachable, length 68
 00:00:15.241232 IP 198.51.100.2 > 192.168.10.20: ICMP host 192.0.2.99 unreachable, length 68
```

(The four lines of an earlier ping are left out.) Look at the clock. The same call has 0.0 in one output and 12.1 in the other. **`-ttttt` counts from the first line that your filter lets through.** Never compare such times from two different filters.

And with two recordings, from two machines? Then take `-tt`, and look for one packet that is in both. The difference between its two times is mostly the difference between the two *clocks*. Subtract it everywhere, and only then compare. You recognise the same packet by its `seq`, and `-S` prints it as it really was on the wire, not counted from 1. But if a NAT stands in between, the addresses and ports are different on the other side.

### Level 10: When the recording has holes

"It is not in the recording, so it did not happen." Be careful with this sentence. Between the wire and your file, a packet can get lost in three ways, and each leaves another trace.

**Only the beginning was kept.** With `-s` you save space, and if you save too much, it looks like this:

```text
laptop$ sudo tcpdump -n -i eth0 -c 1 -s 40 host 192.0.2.80 and tcp port 80
08:49:11.447355 IP 192.0.2.80.80 > 192.168.10.20.43706:  [|tcp]
```

`[|tcp]` means: here my copy ends, in the middle of the TCP header. What is missing can't be brought back by reading the file again with a larger `-s`.

**Tcpdump was too slow.** While somebody copies a large file, it prints line after line onto the screen, with a very small buffer (`-B 4`, in kilobytes):

```text
laptop$ sudo tcpdump -n -i eth0 -B 4 host 192.168.20.5
2135 packets captured
4206 packets received by filter
2071 packets dropped by kernel
```

Half of it is missing. The last line of each recording says so, and most people don't read it. The same traffic, with a buffer of eight megabytes (without `-B` it has two), into a file, and only the beginning of each packet:

```text
laptop$ sudo tcpdump -n -i eth0 -B 8192 -s 96 -w /tmp/big.pcap host 192.168.20.5
5570 packets captured
5570 packets received by filter
0 packets dropped by kernel
```

Nothing is lost. So the order is: into a file instead of onto the screen, then a narrower filter, then less of each packet, then a larger buffer. The number of dropped packets says something about *your recorder*, not about the network. The packets themselves have arrived.

**It has been overwritten.** The ring in level 6 held half a second. If the call "it has happened again!" comes after five minutes, the ring must hold more than five minutes. So calculate it before you start:

> **size of the ring ÷ megabytes per second = seconds that it holds**

The ring from level 6 has ten files of 100 MB, so 1,000 MB. How much runs over your line? Two looks at the counters of the card tell you. `ip -s link show eth0` has two numbers under `bytes`, one below `RX` (received) and one below `TX` (sent). Add them. Do it again ten seconds later, take the difference, and divide it by 10 and by 1,000,000. Let it be 2 MB per second. Then the ring holds 500 seconds, a little more than **eight minutes**. For a fault at 3 a.m. that somebody reports at 8, you need five hours: 18,000 seconds × 2 MB = 36,000 MB. That is `-W 360`, and 36 GB of space.

Two things make it shorter than you think. The seconds count until you *stop* the ring, not until the fault. And the average is not enough: if the backup runs at night with 50 MB per second, the large ring holds twelve minutes. So take the busiest hour, or leave the backup out with the filter, or keep only the beginning of each packet with `-s 128`.

And note when you started, when you stopped, and from when the oldest file is.

One more trap: a new file every hour, with `-G 3600`. That sounds just right for a night. But without a time in the name, each new file gets the name of the one before, **and replaces it**. Here with two seconds in place of an hour, first wrong, then right:

```text
laptop$ sudo install -d -o tcpdump /var/captures-try
laptop$ sudo timeout 7 tcpdump -n -i eth0 -G 2 -w /var/captures-try/hour.pcap "port 53" & sleep 0.6; for i in 1 2 3 4 5 6; do dig +short web.harbor.example > /dev/null; sleep 1; done; wait; ls /var/captures-try
tcpdump: listening on eth0, link-type EN10MB (Ethernet), snapshot length 262144 bytes
8 packets captured
8 packets received by filter
0 packets dropped by kernel
hour.pcap
laptop$ sudo timeout 7 tcpdump -n -i eth0 -G 2 -w "/var/captures-try/ring-%H%M%S.pcap" "port 53" & sleep 0.6; for i in 1 2 3 4 5 6; do dig +short web.harbor.example > /dev/null; sleep 1; done; wait; ls /var/captures-try
tcpdump: listening on eth0, link-type EN10MB (Ethernet), snapshot length 262144 bytes
8 packets captured
10 packets received by filter
0 packets dropped by kernel
hour.pcap
ring-143958.pcap
ring-144001.pcap
ring-144003.pcap
```

`%H%M%S` is replaced by the time. For an hour, `ring-%H.pcap` is good: after a day, the names begin again, and that is a ring of 24 files. But it is a ring without a limit for the *size*. At 2 MB per second, one day is 173 GB. So calculate this one, too, before you go home. (With `-G`, `-W 10` means something else than before: "stop after ten files".)

### Level 11: Count instead of reading

A question from an ordinary Tuesday: do all our computers ask *our* name server? The rule says so, because our name server filters bad names. A program that asks somebody else goes past it. Two filters answer this, one for the rule and one for the exception:

```text
$ tcpdump -n -r session.pcap 'src host 192.168.10.20 and dst port 53 and dst host 192.168.10.1' | wc -l
7
$ tcpdump -n -r session.pcap 'src host 192.168.10.20 and dst port 53 and not dst host 192.168.10.1' | wc -l
0
```

Seven questions, all to 192.168.10.1, and no exception. You have not read a single name for this. **Often you don't need the content at all to answer the question.** Then don't look at it, and don't put it into the ticket.

<details class="check">
<summary>"So this laptop asks only our name server." What of this has been proved, and what has not?</summary>
<p>Proved: in this half minute it was so, for this address, for IPv4, and for questions on port 53. Not proved: a browser with encrypted DNS over HTTPS uses port 443, and a VPN hides everything. An answer that the laptop still remembered doesn't show up at all. And tomorrow is another day.</p>
</details>

<details class="check">
<summary>The second filter shows 40 lines, all to 9.9.9.9. Is this an attack?</summary>
<p>Probably not. 9.9.9.9 is a public name server, and many devices and VPN programs have such an address built in. First find out <em>which program</em> it is, with <a href="/networking/tools/ss/">ss</a> on that machine, and ask the owner. Then decide: allow it, or set it right, and close port 53 for everybody but your name server at the <a href="/networking/machines/firewalls/">firewall</a>. Afterwards run both filters again. The first must still find something, otherwise nobody has names any more.</p>
</details>

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| `[S]`, `[S.]`, `[.]` | The connection is open | The rest is about the program |
| `[S]` again and again | Nobody answers | Listen on the other side: does it arrive there? |
| `[S]`, then `[R.]` | Refused | [ss](/networking/tools/ss/) on the server |
| `[R]` in the middle | Somebody has cut the conversation | Who has sent it? Compare its TTL with the others (`-v`). If it differs, it was probably a device in between. A recording at the other end decides |
| The same `seq` twice, with content | It was sent again, so something was lost, or it was very late | Count how many. Wireshark does that for you |
| `win 0`, in a line without `R` | "Stop, I have no more room" | The receiving **program** is too slow |
| `ICMP … unreachable - need to frag`, with IPv6 `packet too big` | The packet is too large for the way ahead | [MTU](/networking/ip/the-ip-packet/) |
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
<p><code>dst port 53 and not dst host 192.168.10.1</code>. You find programs that go round your name server. Mostly that is a device with a built-in address, sometimes a VPN, and once in a while it is malware. <a href="#level-11-count-instead-of-reading">Level 11</a> shows how to go on.</p>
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
<p>First the server's own firewall. Tcpdump sees packets before it. If nobody were listening, the kernel would answer with <code>[R.]</code>. Silence mostly means that a rule throws the call away. If there is no such rule, look at <code>ss -tln</code>: when the program no longer picks up its callers, its queue is full, and then the kernel is silent, too.</p>
</details>

<details class="check">
<summary>You see <code>length 65160</code> in a packet to the internet. A colleague says that the MTU is wrong. Are they right?</summary>
<p>No. The kernel hands large pieces to the card, and the card cuts them into packets of the right size. Tcpdump looks at the place before that. On the wire they are at most 1500 bytes.</p>
</details>

<details class="check">
<summary>The first line has the time 10:00:01.000, the answer 10:00:01.180. Ping to the same machine takes 20 ms. Where do the other 160 ms come from?</summary>
<p>From the server. The network needs 20 ms for both ways, whatever is in the packet. The rest is the time that the machine at the other end needed to answer. If the first line is a call and the second is its answer, then the server's kernel is very busy. If it is a request, the program is thinking.</p>
</details>
