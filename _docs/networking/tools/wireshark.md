---
title: "Wireshark: Read a Recording"
description: Five hundred packets, and one of them tells you what is wrong. Learn the three moves that find it, with a real recording to download, and let Wireshark do the arithmetic.
kind: tool
tool: wireshark
level: Intermediate
time: 60 min
prereqs:
  - /networking/tools/tcpdump/
  - /networking/transport/tcp-reliability/
next:
  - /networking/diagnosis/slow/
  - /networking/tools/nmap/
---

## What it is for

A download is slow, but only sometimes. You have recorded it with [tcpdump](/networking/tools/tcpdump/): forty thousand packets. Somewhere in there is the answer, and nobody can read forty thousand lines.

Wireshark opens the same file and does what a person cannot do. It puts together what belongs together. It takes every packet apart, layer by layer, and names each field. It notices by itself what is unusual: this packet came twice, this one is missing, here somebody ran out of room. And it draws pictures of it.

It can also record by itself. But the usual way is this: **record on the machine where the trouble is, with tcpdump, and look at it here, in peace, on your own machine.**

Its little brother `tshark` is the same program without a window. Everything on this page works in both, except the graph in Level 4.

## Your first run

Don't begin with your own traffic. It is too much and too confusing. Take this recording from [the lab](/networking/foundations/the-lab/). It is half a minute long, with 501 packets, and it contains six small stories:

- [session.pcap](/assets/labs/session.pcap), the recording
- [session.keys](/assets/labs/session.keys), the keys for its encrypted part (for Level 5)

Open it with Wireshark (on Ubuntu `sudo apt install wireshark tshark`, for a Mac or Windows from wireshark.org), and click on line 18:

![The Wireshark window. A list of packets with line 18 selected, below it on the left the layers of this packet, and on the right its bytes](/assets/img/networking/wireshark-window.png)

There are only four things in this window:

1. **At the top, the filter.** Here you say what you want to see. It is the most important part of the whole program.
2. **The list.** One line for each packet, just as in tcpdump, but with a readable summary at the end. The colours are only a help: light blue for DNS, green for web, pink for ICMP, **black for trouble**. On the left, a bracket joins everything that belongs to the same conversation.
3. **Below it on the left, the packet taken apart.** One line for each [layer](/networking/foundations/layers/), from the frame at the top to the web request at the bottom. Open one with the small triangle. Here you see the sender's address, the TTL and the request `GET /`.
4. **Below it on the right, the bytes.** Click on a field on the left, and its bytes light up on the right. Nobody needs this every day. It is the best way to understand a protocol.

Look through lines 1 to 24. You already know everything in them: who has this address? What is the number of this name? A ping, and its answer. A call, a request, a page, goodbye.

## What happens underneath

Wireshark does not know what a program meant. It only knows bytes, and rules for how to read them. Take a packet apart yourself, once:

{% include viz.html type="packet-bytes" packet="tcp" title="What the lower half of the window does" %}

1. Click through the layers from left to right. Each one says what comes next: "there is IP in me", "there is TCP in me".
2. For the last step there is no such note. Wireshark looks at the **port number** and guesses: 80, so it will be HTTP. If a program uses an unusual port, the guess is wrong. Then right-click on the packet and choose **Decode As…**.

## Level by level

### Level 1: The display filter

Two languages, and everybody mixes them up at first. When you **record**, you use tcpdump's language: `tcp port 80`. When you **look**, you use Wireshark's own: `tcp.port == 80`. It is longer, and it can ask for every single field.

Type into the bar at the top, and press Enter. The bar becomes green when it understands you, and red when it does not.

| You want | Filter |
| --- | --- |
| One machine | `ip.addr == 192.0.2.80`, and over IPv6 `ipv6.addr == 2001:db8:80::80`. The first finds nothing if the two are talking over IPv6 |
| One port | `tcp.port == 443` |
| One protocol | `dns`, `http`, `icmp`, `arp`, `tls` |
| Names that do not exist | `dns.flags.rcode == 3` (any error: `!= 0`) |
| Web errors | `http.response.code >= 400` |
| Refused calls | `tcp.flags.reset == 1` |
| **Everything that Wireshark finds strange** | `tcp.analysis.flags` |
| Slow answers from the name server | `dns.time > 0.1` |
| A pause of more than half a second | `tcp.time_delta > 0.5` |
| A word somewhere in the packet | `frame contains "harbor"` |

Join them with `&&`, `||` and `!`. **You don't have to learn any of this by heart.** Right-click on a field in the lower half, then *Apply as Filter*. Wireshark writes the filter for you. This is how you find out what any field is called.

Try the second to last one in the recording:

```text
$ tshark -r session.pcap -Y 'tcp.time_delta > 0.5'
   61  13.251885 192.168.10.20 → 192.0.2.99   TCP 74 [TCP Retransmission] 42484 → 80 [SYN] Seq=0
   63  14.275140 192.168.10.20 → 192.0.2.99   TCP 74 [TCP Retransmission] 42484 → 80 [SYN] Seq=0
   64  15.385258 198.51.100.2 → 192.168.10.20 ICMP 102 Destination unreachable (Host unreachable)
```

Out of 501 packets, three remain, and they tell a whole story. The laptop called 192.0.2.99. After a second it called again, and then once more. After three seconds a router said: there is nobody here.

### Level 2: From the whole to the part

When a recording is new to you, don't scroll. Go through these three windows in the **Statistics** menu, always in this order:

**1. Protocol Hierarchy: what is in here at all?** A table of all protocols with their shares. If something is missing that should be there, you have recorded at the wrong place.

**2. Conversations: who talked to whom, and how much?**

```text
$ tshark -r session.pcap -q -z conv,tcp
                                         |     <-        |      ->       |     Total     | Duration
                                         | Frames  Bytes | Frames  Bytes | Frames  Bytes |
192.168.10.20:55606 <-> 192.0.2.80:8088     287   428 kB     147   11 kB     434  440 kB    0.5103
192.168.10.20:36780 <-> 192.0.2.80:443       11  3018 B       15  1801 B      26  4819 B    0.9349
192.168.10.20:52512 <-> 192.0.2.80:80         4   533 B        6   485 B      10  1018 B    0.1341
192.168.10.20:42484 <-> 192.0.2.99:80         0     0 B        3   222 B       3   222 B    2.0283
192.168.10.20:50322 <-> 192.0.2.80:81         1    54 B        1    74 B       2   128 B    0.0262
```

Five lines instead of 501. Read the last two: in one of them, nothing at all came back, so nobody answered. In the other there was one packet each way, call and refusal. You have found two faults without having looked at a single packet. In the window, sort by *Duration* or *Bytes*, right-click on a line, and you see only this conversation.

**3. Expert Information** (in the menu *Analyze*): **what does Wireshark itself find strange?** It is a list, sorted by how serious it is. Begin with the warnings.

### Level 3: Read a conversation as a whole

Right-click on a packet, then **Follow → TCP Stream** (or HTTP Stream). Now the packets are gone, and you see what the two have said to each other:

```text
GET / HTTP/1.1
Host: www.harbor.example
User-Agent: curl/8.5.0
Accept: */*

HTTP/1.1 200 OK
Server: nginx/1.24.0 (Ubuntu)
Content-Type: text/html
Content-Length: 16

<h1>Harbor</h1>
```

In the window, one side is red and the other blue. The filter bar now says `tcp.stream eq 0`. Every conversation has a number like this. It is the most practical filter of all: **one number, one conversation.**

### Level 4: Find out why it is slow

Conversation number 4 is a download, 400 kilobytes over a line that loses packets. Ask for everything strange in it:

![The packet list with a filter for conversation 4 and its problems. Most of the lines are black, with the words Dup ACK and Previous segment not captured](/assets/img/networking/wireshark-losses.png)

Black, black, black. The words in the square brackets are not in the packet. Wireshark has worked them out. This is what they mean:

| In brackets | In words |
| --- | --- |
| `Previous segment not captured` | The number has jumped. **A piece is missing** |
| `Dup ACK 230#3` | The receiver says for the third time: I am still waiting for the same piece |
| `Fast Retransmission` | After three such messages, the sender sends it again. Good and quick |
| `Retransmission` | It sends a piece again, and Wireshark did not see three such messages before. Look at the pause in front of it. 200 ms or more mean: the sender has waited until its patience was over. That is the slow case |
| `Out-Of-Order` | It came later than its successors. Either it was overtaken on the way, or it is a repetition that Wireshark has not recognised |
| `ZeroWindow` | The **receiver** says: stop, I have no more room. The network is innocent |
| `Window Update` | I have room again. Harmless |

This is the story that you know from [TCP reliability](/networking/transport/tcp-reliability/), with real packets. The first line says that a piece is missing. The receiver complains again and again. Then the piece comes again (`tcp.analysis.fast_retransmission` shows which one), and it goes on.

Now look at it as a picture: click on a packet of the download, one that comes **from** the server, then **Statistics → TCP Stream Graphs → Time Sequence (Stevens)**. Time goes to the right, bytes go up. A healthy download is a smooth, steep line. Steps are pauses. Now you can **see** when nothing happened, and for how long.

From here you can answer the question "who is to blame?":

- **Missing pieces and repetitions:** the network loses something.
- **`ZeroWindow`:** the program at the receiving end is too slow.
- **No black lines, but long pauses before the server's answer:** the server is thinking, or something behind it.
- **Nothing of all this, the line is smooth and flat:** the window is too small for the distance, or the line is full.

### Level 5: Read encrypted packets

Conversation number 1 is encrypted. You see `Application Data`, and that is all. This is exactly as it should be.

But if it is **your own** program, you may look. Firefox, Chrome and most versions of curl write down the keys if you ask them to:

```text
SSLKEYLOGFILE=~/session.keys curl https://www.harbor.example/
```

Tell Wireshark where the file is: *Preferences → Protocols → TLS → (Pre)-Master-Secret log filename*. Choose `session.keys` from above, and the recording changes before your eyes:

```text
$ tshark -r session.pcap -o tls.keylog_file:session.keys -Y http2
   37   6.110160 192.168.10.20 → 192.0.2.80   HTTP2 152 Magic, SETTINGS[0], WINDOW_UPDATE[0]
   42   6.129814 192.168.10.20 → 192.0.2.80   HTTP2 131 HEADERS[1]: GET /
   43   6.137810   192.0.2.80 → 192.168.10.20 HTTP2 128 SETTINGS[0], WINDOW_UPDATE[0]
   44   6.143827   192.0.2.80 → 192.168.10.20 HTTP2 97 SETTINGS[0]
   46   6.149854 192.168.10.20 → 192.0.2.80   HTTP2 97 SETTINGS[0]
   47   6.180091   192.0.2.80 → 192.168.10.20 HTTP2 236 HEADERS[1]: 200 OK, DATA[1] (text/html)
```

It was a web request over HTTP/2, and now you can read it. **With this file, anybody can read this conversation.** Delete it when you are done.

And without the keys? Even then you see a lot. The name of the site is in the first message of the client, in clear text, unless the newer [encrypted form](/networking/design/where-networking-stands/) is used:

```text
$ tshark -r session.pcap -Y 'tls.handshake.type == 1' -T fields -e ip.dst -e tls.handshake.extensions_server_name
192.0.2.80      www.harbor.example
```

### Level 6: tshark, for lists

When you want a table and not a window, `tshark -T fields` picks out single fields. All name lookups, with how long they took:

```text
$ tshark -r session.pcap -Y 'dns.flags.response == 1' -T fields -e dns.qry.name -e dns.flags.rcode -e dns.time
web.harbor.example       0   0.105243000
web.harbor.example       0   0.102571000
80.2.0.192.in-addr.arpa  0   0.031315000
www.harbor.example       0   0.052258000
www.harbor.example       0   0.013604000
web.harbor.example       0   0.002403000
nosuch.harbor.example    3   0.047481000
```

Code 0 is fine, and code 3 is "no such name". Leave out the time, put `| sort | uniq -c | sort -rn` behind the line, and you have a statistic of a whole day. ([Level 9](#level-9-a-number-that-you-can-defend) shows how to count without fooling yourself.) What a field is called, you find in the window: click on it, and its name is at the very bottom.

### Level 7: Two questions at the same time

Real recordings are not tidy. Questions overlap, and their answers come in any order. Which answer belongs to which question? In [session.pcap](/assets/labs/session.pcap), it already happens in the first six packets:

```text
$ tshark -n -r session.pcap -Y 'frame.number <= 6'
    1   0.000000 02:00:00:00:10:20 → ff:ff:ff:ff:ff:ff ARP 42 Who has 192.168.10.1? Tell 192.168.10.20
    2   0.000596 02:00:00:00:10:01 → 02:00:00:00:10:20 ARP 42 192.168.10.1 is at 02:00:00:00:10:01
    3   0.000677 192.168.10.20 → 192.168.10.1 DNS 78 Standard query 0x6bb4 A web.harbor.example
    4   0.004531 192.168.10.20 → 192.168.10.1 DNS 78 Standard query 0x541a AAAA web.harbor.example
    5   0.105920 192.168.10.1 → 192.168.10.20 DNS 94 Standard query response 0x6bb4 A web.harbor.example A 192.0.2.80
    6   0.107102 192.168.10.1 → 192.168.10.20 DNS 106 Standard query response 0x541a AAAA web.harbor.example AAAA 2001:db8:80::80
```

(In the window: type `frame.number <= 6` into the filter bar.) Lines 3 and 4 are two questions about the same name, from the same port, four milliseconds apart. Both were still open when the first answer came.

Don't trust the order. Trust the number in the middle: `0x6bb4` and `0x541a`. The client has made it up, and the server must give it back. In the window, click on line 3, open **Domain Name System** in the middle, and you find *Response In: 5*. Wireshark has already looked for the partner. Double-click on it, and you are there. Line 5 has *Request In: 3*, and the time in between.

You can have the number as a column of its own: right-click on *Transaction ID*, *Apply as Column*. And `tshark` prints the same table for a thousand questions:

```text
$ tshark -2 -n -r session.pcap -Y 'dns && frame.number <= 6' -T fields -E header=y -e frame.number -e dns.id -e dns.qry.type -e dns.response_in -e dns.response_to
frame.number	dns.id	dns.qry.type	dns.response_in	dns.response_to
3	0x6bb4	1	5
4	0x541a	28	6
5	0x6bb4	1		3
6	0x541a	28		4
```

(`-2` lets tshark read the file twice. Otherwise, at the question, it doesn't know the answer yet.)

<details class="check">
<summary>Why are there holes in this output, and what would it mean if a question had no number under <code>dns.response_in</code>?</summary>
<p>The holes are right. A question has an answer in front of it, and an answer has a question behind it, never both. A question without <code>response_in</code> was not answered <strong>in this recording</strong>. Perhaps the server was silent. But perhaps you stopped recording too early, or the answer came along another cable. Look at the time: was it one of the last packets?</p>
</details>

The same works for every protocol with overlapping questions. You need *some* number that both sides use: in DNS the transaction ID, in HTTP/2 the stream (level 10), in TCP `seq` and `ack`.

`tshark` prints numbers where the window shows words. For DNS, these are enough:

| `dns.qry.type` | It asks for | | `dns.flags.rcode` | The answer says |
| --- | --- | --- | --- | --- |
| 1 | `A`, an IPv4 address | | 0 | `NOERROR`, all is well |
| 28 | `AAAA`, an IPv6 address | | 2 | `SERVFAIL`: the server could not find out. **This is a real fault** |
| 12 | `PTR`, the name that belongs to an address | | 3 | `NXDOMAIN`: this name does not exist. Often only a typing mistake |
| 65 | `HTTPS`, how to reach a website. Browsers ask it, too | | 5 | `REFUSED`: this server doesn't want to answer *you* |

### Level 8: "It is not in the recording"

A colleague says: "I have recorded everything, and the request is not there. So the client never sent it." There are three quite different reasons why you may not see something. Go through them in this order.

**1. Is it in the file?** Look at the file itself first:

```text
$ capinfos -c -a -e session.pcap
File name:           session.pcap
Number of packets:   501
First packet time:   2026-12-23 00:01:04.856072
Last packet time:    2026-12-23 00:01:34.812438

$ tshark -n -r session.pcap -Y 'frame.cap_len < frame.len' | wc -l
0
```

Which time does the file cover? Half a minute, from 00:01:04. If the fault was at 00:03, you can stop here. The second line counts the packets of which only the beginning was kept. 0 is good. But even this can't show you what the recorder has *missed*. That is in the message that `tcpdump` prints at the end, [`dropped by kernel`](/networking/tools/tcpdump/#level-10-when-the-recording-has-holes), and it is not in the file. Write it down when you record.

**2. Is it hidden?** With a filter in the bar, you see only a part:

```text
$ tshark -n -r session.pcap | wc -l
501

$ tshark -n -r session.pcap -Y 'tcp.port == 80' | wc -l
16
```

In the window, both numbers are at the bottom right: *Packets: 501 · Displayed: 16*. Look there before you say "there is nothing". Clear the filter, and everything is back. This is the *display* filter. The other one, the *capture* filter, is set before the recording starts, and **what it has thrown away never comes back.** So record with a wide filter and look with a narrow one.

**3. Is it there under another name?** Wireshark guesses from the port what is inside. A web server on port 8088 is recognised here, but another program on another port may only appear as `TCP`. If you know better, tell it: right-click on a packet, *Decode As…*, and choose `HTTP` for this port. If the result is nonsense, you were wrong. Take it back. If the conversation is encrypted, or if its beginning is missing, this doesn't help either.

And one that surprises many people: one request is not one packet. A long one is spread over several, and Wireshark shows it at the *last* of them. If you search for `http.request`, you find one line. The bytes began earlier.

### Level 9: A number that you can defend

"DNS is broken, I see errors in the recording!" How many, and out of how many? A number without its whole is only a mood. First, the whole:

```text
$ tshark -n -r session.pcap -Y 'dns.flags.response == 0' | wc -l
7

$ tshark -2 -n -r session.pcap -Y 'dns.flags.response == 0 && !dns.response_in' | wc -l
0

$ tshark -n -r session.pcap -Y 'dns.flags.response == 1' -T fields -E header=y -E separator=, -E quote=d -e frame.number -e dns.qry.name -e dns.qry.type -e dns.flags.rcode -e dns.time
frame.number,dns.qry.name,dns.qry.type,dns.flags.rcode,dns.time
"5","web.harbor.example","1","0","0.105243000"
"6","web.harbor.example","28","0","0.102571000"
"10","80.2.0.192.in-addr.arpa","12","0","0.031315000"
"14","www.harbor.example","1","0","0.052258000"
"27","www.harbor.example","1","0","0.013604000"
"55","web.harbor.example","1","0","0.002403000"
"59","nosuch.harbor.example","1","3","0.047481000"
```

Seven questions. 0 of them without an answer. And the seven answers as a table, ready for a spreadsheet: `-E header=y` writes the first line, `separator=,` and `quote=d` make it a proper CSV file.

<details class="solution" markdown="1">
<summary>Is DNS broken? Write one sentence that nobody can attack</summary>

"In these 30 seconds, this laptop asked 7 questions. All 7 were answered, the slowest after 105 ms. One answer was 'no such name', for `nosuch.harbor.example`."

And this is not a fault at all. The server has done its work and said that this name does not exist. A sentence such as "14 % of the DNS answers are errors" would also be correct, and it would send a whole team in the wrong direction.

What remains open: is that name a typing mistake, or is a record missing? And is half a minute typical? For that you need a longer recording from a normal day.

</details>

Three traps when you count:

- **What is one?** A question, an answer, a name, and "somebody opens a page" are four different things. One page can ask for twenty names, and each of them twice, for IPv4 and for IPv6.
- **One packet, several answers.** `dns.a` prints all addresses of an answer, with commas between them. `-E occurrence=f` prints only the first, and then a second address is silently missing.
- **Text from strangers.** A name in a recording can be anything, also `=HYPERLINK(…)`. A spreadsheet would run that as a formula. Import such columns as *text*.

### Level 10: What encryption does not hide

In a company, most of what you record is encrypted. What can you still see without a key? And how far may you go with your conclusions? This is the page from level 5 once more, first without the keys:

```text
$ tshark -n -r session.pcap -Y 'tls.handshake.type == 1' -T fields -e frame.number -e ip.dst -e tls.handshake.extensions_server_name
31	192.0.2.80	www.harbor.example
```

At the very beginning, the client calls out the name of the site, still unencrypted, so that a server with many sites can show the right certificate. (This is changing. With *Encrypted Client Hello*, only the name of the provider is visible.) So with a recording you know: from where, to which name, when, for how long, and how many bytes in each direction.

With the keys of our own session ([session.keys](/assets/labs/session.keys)) the rest is there too:

```text
$ tshark -n -r session.pcap -o tls.keylog_file:session.keys -Y 'http2.headers.method || http2.headers.status' -T fields -e frame.number -e tcp.stream -e http2.streamid -e http2.headers.method -e http2.headers.path -e http2.headers.status
42	1	1	GET	/
47	1	1,1			200
```

Line 42 is the request and line 47 the answer, and both belong to stream 1 of the TCP conversation 1. In HTTP/2, many requests run through one connection at the same time, and the stream is the number that connects question and answer. Other connections have a stream 1 as well. So always write down both.

<details class="check">
<summary>A manager wants to know: "Ann's computer had a connection to www.harbor.example at 00:01. So Ann was on that site during her working time." What do you answer?</summary>
<p>The recording says that <em>a program on this computer</em> opened a connection to this name. It does not say who sat there, and not even whether anybody has seen a page. Browsers open connections in advance, for links that nobody clicks. Pages load pictures and scripts from other names. Mail programs and updates do it at night.</p>
<p>And it is not only a question of technology. In many countries, recording what people do is allowed only within narrow limits, and somebody has to agree to it first. You record to repair a network. If somebody wants to use it for something else, that is a decision for other people, before the recording and not after it.</p>
</details>

For defence, these outside signs are often enough: a computer that sends 40 MB to an unknown name every night at three does not need to be decrypted to be suspicious. [A sensor on the wire](/networking/services/a-sensor-on-the-wire/) does this all day, and [Somebody is in the network](/networking/diagnosis/somebody-is-in-the-network/) shows how to go on from there.

A file with keys opens everything that was recorded in that session. Delete it when you are done, and switch the variable `SSLKEYLOGFILE` off again.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| Black lines, spread over the whole recording | Losses | Which direction? Record on the other side too |
| Many `Dup ACK` and `Fast Retransmission` | Single packets get lost, and TCP repairs it quickly | A bad line, or a queue that overflows |
| `Retransmission` with long pauses | Whole groups get lost, or the last packet | The same, but worse |
| `ZeroWindow` | The receiving program does not read | [ss](/networking/tools/ss/) there: `Recv-Q` |
| `Out-Of-Order` alone | There are two paths of different length | Usually harmless |
| `[RST]` in the middle | Somebody has cut it off | The TTL of this packet compared with the others |
| `Previous segment not captured`, but no repetition | The other side has confirmed it, so the packet did arrive. **Your recording** has a hole | Record with a narrower filter |
| Large packets of 10,000 bytes or more | The card does the cutting later. Or, at the receiving end, the pieces have been put together already | [Normal](/networking/tools/tcpdump/#level-7-three-things-that-look-strange-and-are-not) |
| `Malformed Packet` | Wireshark has guessed the wrong protocol, or only the beginning of the packet was recorded | *Decode As…*, and look at the length |

## What people get wrong

- **"Red and black mean broken."** They mean "look here". In every healthy recording there are a few.
- **"Two repetitions, so the network is bad."** Put them in relation to the whole. Two in 40,000 are nothing. Forty in 500 are a lot. Between them, it depends on the distance. One percent is hardly noticed inside a building, and over an ocean it costs most of the speed, because TCP needs many round trips [to recover from each loss](/networking/transport/tcp-congestion/).
- **"The recording shows what is on the wire."** It shows what was there at **this** place. In front of the router, behind it, and at the other end, it looks different.
- **"I'll record with Wireshark directly on the server."** It is a large program with a window, and a long history of security holes in its many decoders. Record with `tcpdump`, and copy the file.

## Practise

All of these are about the recording from above.

<details class="check">
<summary>How many different TCP conversations are there, and which one was refused? What did you type?</summary>
<p>Five. <em>Statistics → Conversations → TCP</em> shows them. The filter <code>tcp.flags.reset == 1</code> leaves one packet, number 57: port 81 of the web server has answered with a refusal.</p>
</details>

<details class="check">
<summary>How long did opening the connection to port 80 take, and what does that have to do with ping?</summary>
<p>Look at lines 15 and 16: 3.378 and 3.409, so about 30 ms. The pings in lines 7 to 12 took 32 and 26 ms. It is the same way, once there and back.</p>
</details>

<details class="check">
<summary>In the download (<code>tcp.stream == 4</code>), how many packets were sent again? What share is that of the packets that the server has sent?</summary>
<p>14. <code>tcp.stream == 4 &amp;&amp; tcp.analysis.retransmission</code> shows only some of them: 5 in version 4.2, 8 in 4.6, 11 in 5.0. <code>tcp.analysis.out_of_order</code> shows the other 9, 6 or 3. Wireshark was not there and has to guess, and each version guesses a little differently. Together they are always 14. And all of them were sent again: open the IP header, and each has a higher <em>Identification</em> than everything that came before it, so the server sent it later. The whole is not all 434 packets of this conversation: 147 of them come from the laptop, and nearly all of these are confirmations. The server has sent 287 (<code>tcp.stream == 4 &amp;&amp; tcp.srcport == 8088</code>), so it is roughly 5 in 100. On this short distance it does not hurt much. With 200 ms of distance, the same share would ruin the speed.</p>
</details>

<details class="check">
<summary>Which name was looked up that does not exist?</summary>
<p><code>dns.flags.rcode == 3</code> shows it: <code>nosuch.harbor.example</code>.</p>
</details>

## Check yourself

<details class="check">
<summary>Users say that the application is slow. The recording has no repetitions, no <code>ZeroWindow</code>, and 1.8 seconds pass between the request and the first byte of the answer. What do you tell the network team?</summary>
<p>That it is not their fault, and they can stop looking. The request arrived, and the server took 1.8 seconds to think about it. The network needed only one round trip of that. (If you have recorded at the <em>client</em>, first check that the request was confirmed at once. Then it is certain that it did not get stuck on the way.)</p>
</details>

<details class="check">
<summary>You see <code>ZeroWindow</code> from the client during a download. The customer blames your server. What is happening?</summary>
<p>The client's own program does not pick up what has arrived, its buffer is full, and it asks the server to stop. The cause is on the customer's machine: a slow disk, a virus scanner, a program that is busy.</p>
</details>

<details class="check">
<summary>What is the difference between <code>port 443</code> and <code>tcp.port == 443</code>?</summary>
<p>The first is a capture filter: it decides what is recorded, in tcpdump and in the start window. The second is a display filter: it decides what you see of what has been recorded. What the first one has left out is gone for ever.</p>
</details>
