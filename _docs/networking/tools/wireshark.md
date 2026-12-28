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

Its little brother `tshark` is the same program without a window. Everything on this page works in both.

## Your first run

Don't begin with your own traffic. It is too much and too confusing. Take this recording from [the lab](/networking/foundations/the-lab/). It is half a minute long, with 501 packets, and it contains six small stories:

- [session.pcap](/assets/labs/session.pcap), the recording
- [session.keys](/assets/labs/session.keys), the keys for its encrypted part (for Level 5)

Open it with Wireshark (on Ubuntu `sudo apt install wireshark`, for a Mac or Windows from wireshark.org), and click on line 18:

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
| Names reported absent | `dns.flags.rcode == 3` |
| Web errors | `http.response.code >= 400` |
| Refused calls | `tcp.flags.reset == 1` |
| **TCP analysis flags** | `tcp.analysis.flags` |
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
| `Retransmission` | It has waited until its patience was over, and sends it again. Slow: nothing happens in between |
| `Out-Of-Order` | It came later than its successors |
| `ZeroWindow` | The **receiver** says: stop, I have no more room. The network is innocent |
| `Window Update` | I have room again. Harmless |

This is the story that you know from [TCP reliability](/networking/transport/tcp-reliability/), with real packets. The first line says that a piece is missing. The receiver complains again and again. Then the piece comes again (`tcp.analysis.fast_retransmission` shows which one), and it goes on.

Now look at it as a picture: click on a packet of the download, one that comes **from** the server, then **Statistics → TCP Stream Graphs → Time Sequence (Stevens)**. Time goes to the right, bytes go up. A healthy download is a smooth, steep line. Steps are pauses. Now you can **see** when nothing happened, and for how long.

From here you can answer the question "who is to blame?":

- **Missing pieces and repetitions:** the network loses something.
- **`ZeroWindow`:** the program at the receiving end is too slow.
- **Long pauses before the server's answer:** compare server processing time with the observed gap.
- **Nothing of all this, the line is smooth and flat:** the window is too small for the distance, or the line is full.

### Level 5: Read encrypted packets

Conversation number 1 is encrypted. You see `Application Data`, and that is all. This is exactly as it should be.

But if it is **your own** program, you may look. Some browsers and curl builds support key logging. Use the supplied file below for this exercise. For a separate disposable lab session only, use a fresh file in a private directory:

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

Code 0 means no DNS error, and code 3 means "no such name". To count names with `sort | uniq -c | sort -rn`, export only the name. Including the time would split otherwise identical rows. What a field is called, you find in the window: click on it, and its name is at the very bottom.

### Level 7: Find the right answer to two simultaneous questions

Return to [session.pcap](/assets/labs/session.pcap). Clear the display filter. Type `frame.number >= 3 && frame.number <= 6` into the filter bar and press Enter. Imagine covering the summary column. How would you know which answer belongs to which question?

1. Click frame 3. Expand **User Datagram Protocol**, then **Domain Name System**. Right-click the transaction ID and choose *Apply as Column*. Do the same for the question type inside *Queries*. You can remove these columns afterwards by right-clicking their headings.
2. Compare frames 3 and 4. Both ask about `web.harbor.example` using the same pair of ports. The first asks for type 1 (A), the second type 28 (AAAA). They have different transaction IDs. Follow the generated *Response In* link on the first query. On the reply look for *Request In* and the elapsed time.
3. Match each pair by endpoints, ID, name, type and time. IDs are small enough to be reused. A matching ID in another conversation might be a coincidence.

Try the same comparison in a terminal. The first pass through the file lets TShark learn about later replies before it prints the earlier questions.

```bash
tshark -2 -nr session.pcap -Y 'dns && frame.number <= 6' -T fields -E header=y -e frame.number -e dns.id -e dns.qry.type -e dns.response_in -e dns.response_to
```

<details class="solution" markdown="1">
<summary>Which pairs should you have? Why are there holes in the table?</summary>

3 goes with 5 (`0x6bb4`) and 4 with 6 (`0x541a`). A question can point forward in `dns.response_in`. A reply can point back in `dns.response_to`. The other field on each row is supposed to be empty. In a different recording a missing forward link could also mean that the capture ended early, missed traffic or saw only one direction.

</details>

### Level 8: Distinguish the file, the view and the message

**The file.** Run these before looking for a missing request.

```bash
capinfos -c -a -e session.pcap
tshark -nr session.pcap -Y 'frame.cap_len < frame.len' -T fields -e frame.number -e frame.cap_len -e frame.len
```

The first gives the saved packet count and time range. The second selects frames for which fewer bytes were saved than the reported frame length. Expect 501 frames and an empty selection. That says something about the frames **present**. It cannot count ones the recorder missed altogether.

**The view.** In the window type `tcp.port == 80`. Compare the displayed and total packet counts in the status bar. Clear the filter. All 501 should be available again. A live capture filter such as `tcp port 80` in Capture Options would have excluded DNS before saving. A display filter uses decoded fields. `-f` and `-Y` are the corresponding TShark switches. When saving a subset with *Export Specified Packets*, reopen the copy and check its count. Keep the original private and intact.

**The message.** Filter on `tcp.stream == 0`. Read frames 18 and 20. Find the request method and path, then the response status. Compare `http.request` with `tcp.len > 0` in this stream. TCP carries bytes. One application message can span several segments and one segment can carry parts of several messages. A decoder may attach the assembled message to the segment that finishes it.

Try `tcp.stream == 4` and use *Follow → TCP Stream* to find the path of the large download. Look for `GET /blob` in frame 70. If the program does not recognize HTTP on 8088, select a packet and try *Analyze → Decode As…* for TCP port 8088 and HTTP. Check that the actual bytes fit the proposed protocol and undo the setting afterwards. A missing beginning, encrypted payload or hole in the sequence can prevent decoding. Forcing a decoder cannot supply missing data.

### Level 9: Build a table you can defend

Suppose a report says “DNS is failing.” Before filtering for failures, decide what to count. A response, a unique name and a person's attempt to open a page are different units.

```bash
tshark -nr session.pcap -Y 'dns.flags.response == 1' -T fields -E header=y -E separator=, -E quote=d -e frame.number -e dns.qry.name -e dns.qry.type -e dns.flags.rcode -e dns.time
tshark -nr session.pcap -Y 'dns.flags.response == 1 && dns.flags.rcode != 0' -T fields -e frame.number -e dns.flags.rcode
```

Count data rows, excluding the heading. `-e` sets column order. `-E` controls formatting. Some packets carry multiple answers. `-E occurrence=f` keeps only the first occurrence of each field and can hide a second address. Preserve all occurrences when checking a migration. Treat names and other packet text as untrusted input. Use a text viewer or import as text with formula evaluation disabled.

<details class="solution" markdown="1">
<summary>Report the numerator, denominator and one thing still unknown.</summary>

One of seven DNS replies has a nonzero code. Frame 59 answers 58 with code 3 for `nosuch.harbor.example`. A server responded to an absent name. Even a perfectly working resolver can do that. Code 0 on the other six replies still requires checking whether each contained the requested type. Look for unanswered queries separately and compare with a longer normal interval before claiming an outage.

</details>

### Level 10: Test a claim about encrypted traffic

Start with no key log selected. Find `tls.handshake.type == 1` and expand *Extensions → server_name* in the ClientHello, the client's opening TLS message. The visible server name indicates which name the client offered. A client can connect speculatively and never send a request. Encrypted ClientHello can conceal the intended name. One address can host many services.

Now use **only** the supplied lab keys from Level 5.

```bash
tshark -nr session.pcap -o tls.keylog_file:session.keys -Y 'http2.headers.method || http2.headers.status' -T fields -e frame.number -e http2.streamid -e http2.headers.method -e http2.headers.status
```

Pair the method in frame 42 with status 200 in frame 47 using HTTP/2 stream 1 **inside this TCP conversation**. HTTP/2 can interleave several requests on one connection. Other connections can reuse stream number 1. A successful response still leaves the identity and intent of the person at the keyboard unknown.

For [defensive monitoring](/cybersecurity/detection/telemetry/) record the time window, observation point, frame numbers and exact filter. Compare with an authorized application log for the same window. Share the small finding, keep payloads restricted and clear the key log preference. Avoid collecting real session secrets for a question that timing or counts can settle.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| Black lines, spread over the whole recording | Inspect the colouring rule and expert details | Which direction? Record on the other side too |
| Many `Dup ACK` and `Fast Retransmission` | Single packets get lost, and TCP repairs it quickly | A bad line, or a queue that overflows |
| `Retransmission` with long pauses | Whole groups get lost, or the last packet | The same, but worse |
| `ZeroWindow` | The receiving program does not read | [ss](/networking/tools/ss/) there: `Recv-Q` |
| `Out-Of-Order` alone | Possible reordering or capture timing | Compare sequence numbers |
| `[RST]` in the middle | Somebody has cut it off | The TTL of this packet compared with the others |
| `Previous segment not captured`, but no repetition | Gap in the observed sequence | Check later acknowledgements and capture drops |
| Large packets of 10,000 bytes or more | The card does the cutting later | [Normal](/networking/tools/tcpdump/#level-7-three-things-that-look-strange-and-are-not) |
| `Malformed Packet` | Truncation, invalid data or wrong decoder | Check lengths, then *Decode As…* |

## What people get wrong

- **"Red and black mean broken."** They mean "look here". In every healthy recording there are a few.
- **"Two repetitions, so the network is bad."** Put them in relation to the whole. Two in 40,000 are nothing. Forty in 434 are a lot. Between them, it depends on the distance. One percent is hardly noticed inside a building, and over an ocean it costs most of the speed, because TCP needs many round trips [to recover from each loss](/networking/transport/tcp-congestion/).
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
<summary>In the download (<code>tcp.stream == 4</code>), how many packets were sent again? What share is that?</summary>
<p><code>tcp.stream == 4 &amp;&amp; tcp.analysis.retransmission</code> shows 5, and the server has sent 287 packets, so roughly 2 in 100. (With <code>tcp.analysis.out_of_order</code> you find 9 more. Some of these were probably sent again too. Wireshark was not there, it can only guess.) On this short distance it does not hurt much. With 200 ms of distance, the same share would ruin the speed.</p>
</details>

<details class="check">
<summary>Which name was looked up that does not exist?</summary>
<p><code>dns.flags.rcode == 3</code> shows it: <code>nosuch.harbor.example</code>.</p>
</details>

## Check yourself

<details class="check">
<summary>Users say that the application is slow. The recording has no repetitions, no <code>ZeroWindow</code>, and 1.8 seconds pass between the request and the first byte of the answer. What do you tell the network team?</summary>
<p>Report the measured gap and the observation point. Compare server request and response timestamps and the round trip. Proxy queues and path delays can also contribute.</p>
</details>

<details class="check">
<summary>You see <code>ZeroWindow</code> from the client during a download. The customer blames your server. What is happening?</summary>
<p>The client's own program does not pick up what has arrived, its buffer is full, and it asks the server to stop. The cause is on the customer's machine: a slow disk, a virus scanner, a program that is busy.</p>
</details>

<details class="check">
<summary>What is the difference between <code>port 443</code> and <code>tcp.port == 443</code>?</summary>
<p>The first is a capture filter: it decides what is recorded, in tcpdump and in the start window. The second is a display filter: it decides what you see of what has been recorded. What the first one has left out is gone for ever.</p>
</details>
