---
title: "It is slow"
kind: playbook
description: Slow is not one fault but six, and each eats a different piece of the time. Measure the pieces, find the longest one, and you know where to look and where not to.
level: Intermediate
time: 40 min
prereqs:
  - /networking/transport/tcp-congestion/
  - /networking/tools/curl/
  - /networking/tools/iperf3/
next:
  - /networking/diagnosis/intermittent/
  - /networking/diagnosis/case-files/
---

## The situation

"The network is slow today." Nobody gets an error message. Everything works, but it is torture.

This is the vaguest of all complaints, and it is the one where most money is wasted. Somebody buys a faster line, and nothing changes. The page took four seconds because a dead name server was asked first, and no line in the world helps against that.

**Speed** and **waiting** are two different things. A lorry full of hard disks has a gigantic speed and terrible waiting. Opening a web page is nearly all waiting. Copying a film is nearly all speed. So the first question is not "how slow?" but **"which part is slow?"**

## The way through

### Step 1: Cut the time into pieces

Every download has four pieces, one after the other: look up the name, make the connection, wait for the first byte, fetch the rest. `curl` has a stopwatch for each of them. The format from the [curl page](/networking/tools/curl/) shows them, and so does the "Timing" tab in the tools of your browser.

Six ways to be slow, all recorded in the lab, always with the same file:

{% include viz.html type="request-timeline" title="Where does the time go?" %}

1. Before you press play: which of the four pieces do you expect to grow?
2. Go through all six. In four of them it is the last piece that takes the longest. How can you tell these four apart?
3. Choose **Somebody else fills the same line**. It is the only one where the *connection* takes long although the server is near.

Now measure your own case, and read it like this:

| The longest piece | What it means | Go on with |
| --- | --- | --- |
| Name | The name server is slow, or the first one in the list is dead | Step 2 |
| Connection | One round trip takes long: far away, or stuck in a queue | Step 3 |
| First byte, much more than the connection | The program on the server is thinking | Step 4 |
| The file | Narrow, lossy, or far away with a small window | Step 5 |

### Step 2: The name

Measure what your programs feel, and then look at each server's answer. In the lab, a dead server has been written into the first line (`run laptop sh -c 'printf "nameserver 192.168.10.53\nnameserver 192.168.10.1\n" > /etc/resolv.conf'`):

```text
laptop$ time getent hosts web.harbor.example
2001:db8:80::80 web.harbor.example

real	0m3.317s
laptop$ dig web.harbor.example | grep "timed out\|Query time\|SERVER"
;; communications error to 192.168.10.53#53: timed out
;; communications error to 192.168.10.53#53: timed out
;; communications error to 192.168.10.53#53: timed out
;; Query time: 50 msec
;; SERVER: 192.168.10.1#53(192.168.10.1) (UDP)
```

Don't be deceived by `Query time: 50 msec`. That is only the time of the server that **has** answered, and the last line says which one it was: the second. The three lines above it show the real trouble, the first server is dead. **The repair:** take the dead one out of the list, or bring it back to life. Then the same question takes a tenth of a second.

Typical times are exactly 2, 3, 5 or 10 seconds, because somebody waits until patience runs out. **Round numbers are never the speed of a line. They are a clock that has run down.**

### Step 3: The round trip

Ping shows it best, because it measures nothing else. Then compare with what it should be. Light in glass travels 200 km per millisecond, so a round trip needs 1 ms for each 100 km. Berlin to New York is 6,400 km: 64 ms at best, and 85 in practice.

- **It is always high, and it fits the distance.** Nobody can repair that. Then you need *fewer* round trips: keep connections open, use TLS 1.3 or QUIC, put a copy nearby.
- **It is high, and does not fit the distance.** Look with `mtr` where the jump is. Perhaps your packets go from Berlin to Berlin by way of New York.
- **It is low, and climbs as soon as somebody loads something.** That is a queue. Measure it on purpose, in two windows. In the lab, `sudo ./netlab.sh break slow-line` makes the line narrow. Start `iperf3 -s` on `web`, and in the first window let the laptop download for twelve seconds:

```bash
sudo ./netlab.sh run laptop iperf3 -c 192.0.2.80 -R -t 12
```

And at the same time in the second:

```text
laptop$ ping -c 6 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=205 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=254 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=297 ms
64 bytes from 192.0.2.80: icmp_seq=4 ttl=61 time=357 ms
64 bytes from 192.0.2.80: icmp_seq=5 ttl=61 time=405 ms
64 bytes from 192.0.2.80: icmp_seq=6 ttl=61 time=454 ms
```

A single download was filling the line. The healthy time is 26 ms. Here you can watch the queue getting longer: each packet waits longer than the one before. **Nothing is broken, and yet every call will be miserable.** The cure is not a faster line but a fairer queue at the narrow place, see [tc](/networking/tools/tc/).

### Step 4: The server

The connection is there after 30 ms, and the first byte comes after two seconds. In the meantime there was silence on the line. No network does that. It is the program, its database, or a third server that it is asking in turn.

Say this in a way that can be checked: "One round trip takes 30 ms, and the answer begins after 1,900. In between, your server is working." With such a sentence nobody sends you back to the network department.

One trap: test **the same** request that is slow. The front page is fast, and the search is slow? Then measure the search.

### Step 5: The transfer

Here you want to know what the line itself can do, without disks and programs. `iperf3` measures that, and **always in both directions**. In the lab with a slow line (`break slow-line`):

```text
laptop$ iperf3 -c 192.0.2.80 -t 5
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-5.05   sec  30.5 MBytes  50.7 Mbits/sec   12             sender
[  5]   0.00-5.17   sec  28.6 MBytes  46.4 Mbits/sec                  receiver
```

```text
laptop$ iperf3 -c 192.0.2.80 -t 6 -R
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-6.03   sec  3.88 MBytes  5.39 Mbits/sec    0             sender
[  5]   0.00-6.01   sec  2.62 MBytes  3.67 Mbits/sec                  receiver
```

Fifty megabits out, and four in. Whoever measures only one direction will say: "The line is fine." Now there are three possibilities:

**The line is as fast as it should be, and full.** Then find out who fills it. `ss -tin` shows it for each connection, and `iftop` or the numbers of the router for everybody.

**The line loses packets.** A normal TCP takes each loss for a traffic jam, and slows down. How much? There is a rule of thumb that you can do in your head:

> speed ≈ packet size ÷ round trip × 1.2 ÷ √loss

In the lab with `break loss`, the provider's line loses 4% per direction, with 26 ms. This gives 1448 × 8 ÷ 0.026 × 1.2 ÷ 0.2, or 2.7 Mbit/s. And measured:

```text
laptop$ iperf3 -c 192.0.2.80 -t 5 -R
[ ID] Interval           Transfer     Bitrate         Retr
[  5]   0.00-5.03   sec  1.50 MBytes  2.50 Mbits/sec   48             sender
[  5]   0.00-5.00   sec  1.25 MBytes  2.10 Mbits/sec                  receiver
```

The same line carried fifty when nothing was lost. And look at how brutal the root is: with **one** loss in a hundred it would still be only 5 Mbit/s, even on a line of a gigabit. So 1% loss is not "nearly fine". It is a disaster. Where it is lost is shown on the page about [mtr](/networking/tools/traceroute/), and why on the page about [intermittent faults](/networking/diagnosis/intermittent/).

**No loss, not full, and still slow.** Then it is the window. Remember: speed is window divided by round trip. A program that never has more than 64 KB on the way gets 5 Mbit/s at 100 ms, however thick the line is.

You can build this case yourself. In a healthy lab, make the world bigger: `sudo ./netlab.sh run gw tc qdisc add dev eth0 root netem delay 80ms limit 10000` moves the web server to another continent. Then `-w 64K` lets `iperf3` behave like an old program with a small window:

```text
laptop$ iperf3 -c 192.0.2.80 -R -t 8 -w 64K | tail -n 4
[  5]   0.00-8.11   sec  6.38 MBytes  6.59 Mbits/sec    0             sender
[  5]   0.00-8.00   sec  6.25 MBytes  6.55 Mbits/sec                  receiver
laptop$ iperf3 -c 192.0.2.80 -R -t 8 -w 64K -P 8 | tail -n 4
[SUM]   0.00-8.12   sec  45.5 MBytes  47.0 Mbits/sec    0             sender
[SUM]   0.00-8.00   sec  44.0 MBytes  46.1 Mbits/sec                  receiver
laptop$ iperf3 -c 192.0.2.80 -R -t 8 | tail -n 4
[  5]   0.00-8.11   sec  45.8 MBytes  47.3 Mbits/sec  235             sender
[  5]   0.00-8.00   sec  42.8 MBytes  44.8 Mbits/sec                  receiver
```

One connection with a small window: 6.6. Eight of them together (`-P 8`): 47, seven times as much. And one connection that may choose its window itself: 47 too. The line has always been fine. It was the program that never asked for enough at once. This is typical of old file servers used over a long distance, because they ask for one block, wait, and ask for the next.

But look at `Retr` before you say so. **A line that loses packets passes the test with eight connections as well.** With `break loss`:

```text
laptop$ iperf3 -c 192.0.2.80 -R -t 8 | tail -n 4
[  5]   0.00-8.03   sec  4.00 MBytes  4.18 Mbits/sec   92             sender
[  5]   0.00-8.01   sec  3.62 MBytes  3.80 Mbits/sec                  receiver
laptop$ iperf3 -c 192.0.2.80 -R -t 8 -P 8 | tail -n 4
[SUM]   0.00-8.03   sec  23.1 MBytes  24.1 Mbits/sec  622             sender
[SUM]   0.00-8.00   sec  20.6 MBytes  21.6 Mbits/sec                  receiver
```

Eight are six times as fast as one here too, because a lost packet slows down only one of the eight. The difference is in the column `Retr`: 0 with the window, 92 and 622 with the loss.

So these three kinds of slow transfer can be told apart by two numbers:

| `Retr` | Eight connections together | So it is | The repair |
| --- | --- | --- | --- |
| hardly any | no faster than one | The line is **full**, or simply narrow | Find out who fills it. A fair queue ([tc](/networking/tools/tc/)), or a thicker line |
| many | much faster than one | The line **loses** packets | Find the place: cable, Wi-Fi, provider. No setting on your side heals it |
| hardly any | much faster than one | The **window** is too small | A larger window, or several connections, or a program that does not wait |

### Half speed, exactly

Some numbers give the cause away at once:

| You measure | Look for |
| --- | --- |
| 94 Mbit/s | A card or cable that negotiated 100 Mbit/s instead of a gigabit. One broken wire is enough. `ethtool eth0` |
| 940 Mbit/s | Nothing. That *is* a gigabit, without the envelopes |
| Fast on the cable, slow on Wi-Fi | The [air](/networking/link/wifi/): distance, neighbours, an old device |
| Fast in the morning, slow in the evening | Somebody shares the line with you. Record it over a day |
| Fast without the VPN, slow with it | The VPN's way round, its processor, or its packet size |
| One connection slow, eight fast | The window, or a limit per connection |
| Everything fast, one site slow | That site, or the way there. Try from another network |

## Practise

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, start <code>iperf3 -s</code> on <code>web</code>, then <code>break loss</code> and later <code>break slow-line</code>. Both times, a download is slow. With which <strong>one</strong> number in the output of <code>iperf3 -R</code> do you tell them apart?</summary>
<p>With <code>Retr</code>, the number of packets that were sent again. With loss there are dozens in five seconds, with the narrow line hardly any. (Start the server again after each <code>break</code>, because the lab is rebuilt.)</p>
<p>Now repair both, as the provider would. The narrow line gets its speed back on <code>isp1</code>: <code>tc qdisc replace dev eth0 root netem delay 2ms rate 50mbit limit 1000</code>. The lossy one gets a new cable: <code>tc qdisc replace dev eth1 root netem delay 9ms limit 1000</code> on <code>isp1</code>, and the same for <code>eth0</code> on <code>isp2</code>. (<code>tc</code> plays the cable here.) Then measure again, and run <code>check</code>.</p>
</details>

<details class="check">
<summary>A page needs 4.1 s. Name 3 ms, connected after 21 ms, first byte after 3.9 s. The boss wants to order a faster line. What do you say?</summary>
<p>That it would save 0.2 seconds at most, because only the last piece depends on the line. The server thinks for almost 3.9 seconds. The money belongs there.</p>
</details>

<details class="check">
<summary>Two offices are connected with 1 Gbit/s, 80 ms apart. Copying a file from the Windows share gives 6 Mbit/s. <code>iperf3 -P 8</code> gives 900. What is going on, and what helps?</summary>
<p>The line is fine. The file copy has too little on the way at any one time: 6 Mbit/s times 0.08 s is 60 KB. Ask for more at once (newer version of the protocol, larger windows, several files in parallel), or use a tool that streams, such as rsync over SSH.</p>
</details>

## Check yourself

<details class="check">
<summary>Something always takes 5.0 seconds, and then it works at once. Is the line too slow?</summary>
<p>No. A slow line gives crooked numbers that change. Exactly five seconds is a patience that has run out: something was tried first, did not answer, and then came the second choice. Nearly always it is a name server, or IPv6 before IPv4.</p>
</details>

<details class="check">
<summary>Ping is at a perfect 12 ms, but video calls are terrible in the afternoon. What have you forgotten?</summary>
<p>To ping <em>while</em> it is bad. An empty queue takes no time. Measure in the afternoon, with somebody uploading, and watch whether the 12 turns into 400.</p>
</details>

<details class="check">
<summary>Why does a line with twice the speed hardly make a web page faster?</summary>
<p>Because a page consists of many small files, and each needs round trips. The time is spent on waiting, and waiting depends on distance and queues, not on width. A film of 4 GB, on the other hand, comes twice as fast.</p>
</details>
