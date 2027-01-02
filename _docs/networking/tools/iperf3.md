---
title: "iperf3: How Much Fits Through?"
description: A speed that somebody promised, and a speed that you get. Learn to measure the line itself, without disks and web servers, and to read from one test whether the line, the distance or the losses are the limit.
kind: tool
tool: iperf3
level: Intermediate
time: 25 min
prereqs:
  - /networking/transport/tcp-congestion/
  - /networking/tools/ping/
next:
  - /networking/tools/tc/
  - /networking/diagnosis/slow/
---

## What it is for

The provider has sold you 50 megabits per second. A copy to the data centre runs at 20. Is the line worse than promised? Is it the disk? The program? The distance?

As long as you copy files, you cannot know, because a copy uses all of these at once. So take away everything except the network. `iperf3` runs on **two** machines. One of them makes up data, as fast as it can, and the other throws it away. No disk, no web server, no encryption. What is left is the line, and TCP.

This gives you a number to hold against all other numbers. If iperf3 reaches 48 and your copy 20, the network is not the reason. If iperf3 reaches only 20 as well, look here.

## Your first run

One machine waits, the other one starts. On the server:

```text
web$ iperf3 -s
```

And on the laptop:

{% capture out %}

```text
laptop$ iperf3 -c 192.0.2.80 -t 5
Connecting to host 192.0.2.80, port [[5201]]
[  5] local 192.168.10.20 port 40938 connected to 192.0.2.80 port 5201
[ ID] Interval           Transfer     Bitrate         Retr  Cwnd
[  5]   [[0.00-1.01]]   sec  6.88 MBytes  57.4 Mbits/sec    [[2]]    [[509 KBytes]]
[  5]   1.01-2.00   sec  6.25 MBytes  52.7 Mbits/sec    0    518 KBytes
[  5]   2.00-3.00   sec  5.75 MBytes  48.2 Mbits/sec    0    526 KBytes
[  5]   3.00-4.00   sec  5.75 MBytes  48.2 Mbits/sec    0    535 KBytes
[  5]   4.00-5.06   sec  6.25 MBytes  49.4 Mbits/sec    0    566 KBytes
- - - - - - - - - - - - - - - - - - - - - - - - -
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-5.06   sec  31.0 MBytes  51.4 Mbits/sec    2             [[sender]]
[  5]   0.00-5.15   sec  28.8 MBytes  [[46.8 Mbits/sec]]                  [[receiver]]
```

{% endcapture %}
{% capture notes %}

1. The port. It must be open in every firewall in between, for TCP and for UDP.
2. One line for each second. Look for calm: do the numbers stay the same, or do they jump?
3. Packets that had to be sent again. Compare them with the amount: one MByte is about 700 packets. A few in a thousand are normal, because TCP tries until something is lost. A few in a hundred are not.
4. How much may be on the way at once. This is what [TCP works out](/networking/transport/tcp-congestion/) by itself.
5. What the sender has handed to its own kernel. Some of it is still waiting in a queue there, so this is always a little too high.
6. **This is the result.**
7. What has really arrived.
{% endcapture %}
{% include anatomy.html out=out notes=notes %}

The line in the lab carries 50 Mbit/s. We get 46.8, and the difference is not a fault. Each packet of 1,514 bytes carries only 1,448 bytes of your data. The rest is headers, and iperf3 does not count them. **If you get 93 to 95 percent of the advertised speed, everything is as it should be.**

## What happens underneath

TCP does not know how much fits. It feels its way forward, and every loss frightens it. Watch how the amount goes up and down.

{% include viz.html type="tcp-cwnd" title="Feeling for the limit" %}

1. Play it with the sender **until something is lost**. The first moments are slower than the rest. Between two continents, a test of two seconds measures mostly this. In the lab it costs little: 45.5 instead of 47.8. That is why there is `-O 3`: don't count the first three seconds.
2. Watch what happens after a loss, and how long it takes to recover. The further away the other side is, the longer it takes.
3. Set **Sender** to **always 10**. The cable is mostly empty, and nothing is wrong with it. This is what a window that is too small looks like, and Level 2 shows it in numbers.

## Level by level

### Level 1: Both directions

The test above measured **from the laptop to the server**. That is your upload. Most people want to know the other direction, and forget to ask for it:

```text
laptop$ iperf3 -c 192.0.2.80 -t 5 -R
[  5]   0.00-5.00   sec  28.0 MBytes  47.0 Mbits/sec                  receiver
```

`-R` means *reverse*: now the server sends. Always do both. On many lines the two are different on purpose, and if they are different where they should be the same, that is a clue. One direction may have a damaged fibre or a wrong setting, and the other is fine.

For a result that you want to write down: 30 seconds, the first three don't count, three times in a row.

```text
iperf3 -c 192.0.2.80 -t 30 -O 3
```

### Level 2: Find the reason

The number is too small. What is holding it back? There are only a few possibilities, and iperf3 can tell them apart. In the lab, we made each of them on purpose. (For the last column: `sudo ./netlab.sh break loss`. For BBR, first `sudo modprobe tcp_bbr`.)

| Test | Normal line | Small window (`-w 64K`) | 4 % loss |
| --- | --- | --- | --- |
| One connection | 47 | **21** | **2.8** |
| Several (`-P 4`, and `-P 8` with losses) | 47 | 46 | 22 |
| One, with BBR (`-C bbr`) | – | – | 28 |

All numbers in Mbit/s, as the receiver saw them. Read the columns:

- **Normal line.** One connection fills it. Four together get no more. This is a line at its limit, and that is what you want to see.
- **Small window.** One connection reaches less than half, four fill the line. So the line has room, and **a single** connection does not use it. A window of 64 kilobytes and 24 ms of distance allow no more than about 21 Mbit/s: one full window for every round trip. (You may see up to 28. Linux makes the buffer twice as large as you asked, because it also keeps its own notes in there, and it uses a part of that for data.) Usually an old program with a fixed buffer is to blame, or a firewall that interferes.
- **Losses.** Out of 47, less than 3 are left. It is the same line, with 4 packets in 100 missing. TCP takes each loss for a sign that the line is full, and slows down. Several connections recover part of it. BBR is a method that does not get so frightened, and it recovers more.

From this, a rule for the first minute: **is `-P 4` much faster than one connection? Then the line is not the limit, as long as nobody else is using it.** (On a busy line each connection gets one share. Four get four shares, and are faster although the line is full.) Look at the column `Retr` next, and compare it with the amount. If several packets in a hundred were sent again, there are losses. If it is none, or a few in a thousand, it is the window.

### Level 3: UDP, for loss and jitter

A video call does not want a lot of capacity. It wants a steady flow without gaps. TCP hides gaps from you, because it repairs them. UDP does not. With `-u` you send at a fixed speed and count what arrives:

```text
laptop$ iperf3 -c 192.0.2.80 -u -b 5M -t 4
[ ID] Interval           Transfer     Bitrate         Jitter    Lost/Total Datagrams
[  5]   0.00-4.06   sec  2.38 MBytes  4.91 Mbits/sec  3.088 ms  0/1723 (0%)  receiver
```

5 Mbit/s, about what a good call needs, and nothing is lost. The jitter says how irregularly the packets arrive: 3 ms means that one packet needs about 3 ms more or less than the one before it. A program for calls keeps each packet for a moment, so that it can play them evenly. If the jitter is larger than this reserve, the late packets are useless, although none was lost. Below 20 ms, nobody hears it.

Now far too much:

```text
laptop$ iperf3 -c 192.0.2.80 -u -b 200M -t 4
[  5]   0.00-4.03   sec  25.5 MBytes  53.0 Mbits/sec  0.000 ms  0/18457 (0%)  sender
[  5]   0.00-4.07   sec  21.3 MBytes  44.0 Mbits/sec  0.345 ms  2997/18457 (16%)  receiver
```

16% lost. This is **not** a fault of the line. You have pushed more in than fits. To find the real limit, begin low and raise `-b` until the losses begin.

**Never forget `-b`.** Without it, iperf3 sends only 1 Mbit/s of UDP, and then people write down "UDP is terribly slow here".

### Level 4: Look at the delay as well

A line can be fast and still be unusable, if a full queue makes everything wait. So let `ping` run in a second window while iperf3 fills the line:

```text
laptop$ ping 192.0.2.80             in one window
laptop$ iperf3 -c 192.0.2.80 -t 30  in the other
```

If the time stays near 25 ms, all is well. If it climbs to several hundred, you have found [bufferbloat](/networking/transport/tcp-congestion/), and a call will be miserable as soon as somebody uploads something. The lab lies between the two:

```text
rtt min/avg/max/mdev = 140.805/169.738/219.039/22.733 ms
```

That is a queue of moderate length, about 150 ms. You notice it in a call, and it is still bearable. `sudo ./netlab.sh break slow-line` shows the bad case.

A Mac has this built in: `networkQuality` measures both at once, with a server of Apple's. Under the name *Responsiveness* it tells you how the line behaves when it is full.

### Level 5: Good manners

- iperf3 takes **everything** it can get. During the day, in a shared office, use `-b 20M`, or wait until the evening.
- The server handles only one test at a time. `the server is busy running a test` is not a fault.
- Don't leave `iperf3 -s` open to the internet. Anybody can fill your line with it. Use `-1`: then it ends after one test.
- If the machine at one end is weak, you measure its processor, not the line. Watch the load. Above 10 Gbit/s, this happens often.
- Over Wi-Fi, you always measure the radio, too. For the line, use a cable.

## Reading the answer

| You see | It means | Do next |
| --- | --- | --- |
| About 94% of the promised speed, steady | All is well | The reason is somewhere else: disk, program, server |
| One connection slow, several fast, `Retr` low | The window is too small for the distance | Which buffer is too small, and who has set it? `ss -ti` says it: [Reused connections and buffers](/networking/transport/reusing-connections/) |
| One connection slow, several faster, `Retr` high | Losses | [mtr](/networking/tools/traceroute/) to find where, [ethtool](/networking/tools/ethtool/) for the cards |
| About 94 Mbit/s on a gigabit line | One link has fallen back to 100 | [ethtool](/networking/tools/ethtool/): cable |
| Fast at first, and after a few seconds much slower | The provider's brake, or an overheated device | Longer test, `-t 120` |
| Good upload, bad download, or the other way round | One direction has a problem | Test both from another machine |
| `unable to connect to server` | Not running, or port 5201 is closed | [nc -zv SERVER 5201](/networking/tools/netcat/) |
| UDP with losses even at a low `-b` | A bad line | The same as for losses above |

## What people get wrong

- **"The speed test in the browser says 200, and iperf3 says 90."** They use another server, another way, and usually many connections at once. Both can be right.
- **"Bits, bytes, what does it matter?"** A factor of 8. `Mbits/sec` is not `MBytes`. (If you check the table above, you need a little more than 8. An MByte of iperf3 has 1,048,576 bytes, an Mbit 1,000,000 bits.) A file with 100 MB takes at least 16 seconds at 50 Mbit/s.
- **"One test is enough."** Measure three times, and at different times of the day. A line that is slow only in the evening is shared with your neighbours.
- **"iperf3 is fast, so the application must be fast as well."** Only if it sends a lot in one go. A program that asks a hundred small questions one after the other waits for a hundred round trips. For that, look at the delay.

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, measure between <code>laptop</code> and <code>web</code> in both directions. Then run <code>netlab.sh break slow-line</code>, start <code>iperf3 -s</code> on <code>web</code> again (the lab is built anew), and repeat it. Is it slower in both directions?</summary>
<p>No, and this is the clue. With <code>-R</code> you get about 3.8 Mbit/s instead of 47. The other direction still gets much more. Only the queue in front of the line to the office has been slowed down, so the download suffers.</p>
</details>

<details class="check">
<summary>During the slow download, let ping run at the same time. What do you see?</summary>
<p>The time climbs from 25 ms to several hundred, and goes on climbing. In the recording for this page it passed one second after ten seconds. The packets wait in a long queue. To the user it feels as if the network were broken, although nothing is lost.</p>
</details>

<details class="check">
<summary>With UDP, find out how much really fits through the lab's line. Begin with <code>-b 20M</code> and go up in steps of 5. When do the losses begin, and why not at 50?</summary>
<p>Somewhere above 40M, depending on how fast your own computer is. The headers need room too, and the line has only 50 for everything. In a slow virtual machine, the losses begin even earlier: then you are measuring the machine, and not the line.</p>
</details>

## Check yourself

<details class="check">
<summary>A line between two cities has 1 Gbit/s and a round trip of 80 ms. One connection reaches 60 Mbit/s, ten together 600. <code>Retr</code> is 0. What is the limit?</summary>
<p>The window. The line has room, or ten would not get more, and nothing is lost. For 1 Gbit/s at 80 ms, about 10 megabytes have to be on the way at the same time. Something allows only about 600 kilobytes.</p>
</details>

<details class="check">
<summary>You measure 94 Mbit/s between two machines on a gigabit switch, exactly and every time. Where do you look?</summary>
<p>At the cable and the cards. 94 is what is left of 100 Mbit/s after the headers. One of the two links has agreed on 100 instead of 1000, usually because one of the four pairs of wires is damaged.</p>
</details>

<details class="check">
<summary>Why do <code>sender</code> and <code>receiver</code> show different speeds?</summary>
<p>The sender counts what it has handed to its kernel, and the receiver counts what has arrived. In between are the queues. At the end of the test, some data was still in them. The receiver's number is the honest one.</p>
</details>
