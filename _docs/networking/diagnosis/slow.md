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

Every download has four pieces, one after the other: look up the name, make the connection, wait for the first byte, fetch the rest. (With `https` there is a fifth, the encryption, between the connection and the first byte.) `curl` has a stopwatch for each of them. The format from the [curl page](/networking/tools/curl/) shows them, and so does the "Timing" tab in the tools of your browser.

Six ways to be slow, all recorded in the lab, always with the same file:

{% include viz.html type="request-timeline" title="Where does the time go?" %}

1. Before you press play: which of the four pieces do you expect to grow?
2. Go through all six. In four of them it is the last piece that takes the longest. How can you tell these four apart?
3. Choose **Somebody else fills the same line**. It is the only one where the *connection* takes long although the server is near.

Now measure your own case, and read it like this:

| The longest piece | What it means | Go on with |
| --- | --- | --- |
| Name | The name server is slow, or the first one in the list is dead | Step 2 |
| Connection | One round trip takes long: far away, or stuck in a queue. But if `ping` is quick, something was tried in vain before. 0.2 s more: IPv6, so test with `-4` and `-6`. Whole seconds more: a packet got lost | Step 3 |
| Encryption (only with `https`), more than two round trips | A tired processor on one of the two sides | Step 4, at the processor |
| First byte, much more than the connection. (With `https`, count from the end of the encryption) | The program on the server is thinking. (If it is 0.2 or 0.3 s, and only now and then, a packet got lost) | Step 4 |
| The file | Narrow, lossy, or far away with a small window | Step 5. If `iperf3` is quick there, the program or its disk hands out the file slowly: Step 4 |

### Step 2: The name

Measure what your programs feel, and then look at each server's answer. (`getent ahosts` asks as they do. `getent hosts` can take twice as long, because it asks for IPv6 first and for IPv4 afterwards.) In the lab, a dead server has been written into the first line (`run laptop sh -c 'printf "nameserver 192.168.10.53\nnameserver 192.168.10.1\n" > /etc/resolv.conf'`):

```text
laptop$ time getent ahosts web.harbor.example
2001:db8:80::80 STREAM web.harbor.example
2001:db8:80::80 DGRAM
2001:db8:80::80 RAW
192.0.2.80      STREAM
192.0.2.80      DGRAM
192.0.2.80      RAW

real	0m3.405s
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

And how does the one who runs the server find out what it is doing? The next section is for them.

One trap: test **the same** request that is slow. The front page is fast, and the search is slow? Then measure the search.

#### Processor, memory or disk?

You are on the server now, and it is slow. One command shows nearly everything. `vmstat 1 5` prints a line each second. (The first line is the average since the start. Ignore it.) This is a machine with four processors that has nothing to do:

```text
web$ vmstat 1 3
procs -----------memory---------- ---swap-- -----io---- -system-- -------cpu-------
 r  b   swpd   free   buff  cache   si   so    bi    bo   in   cs us sy id wa st gu
 0  0      0 2806976  23188 541692    0    0    15    25 1969    1 23 13 64  0  0  0
 0  0      0 2806976  23188 541732    0    0     0     0  361  166  1  2 98  0  0  0
 0  0      0 2809040  23188 541732    0    0     0     0  583  204  3  3 94  0  0  0
```

Six columns are enough. `r`: how many programs want a processor now. `b`: how many wait for the disk. `si` and `so`: memory that is being moved to the disk and back. `id`: percent of the time without work. `wa`: percent of waiting for the disk. Now the same machine with six programs that only calculate, and after that with four that write to the disk as fast as they can. (You can make both loads yourself. They end after ten seconds at the latest. The second one needs 4 GB of free space: `df -h /var/tmp`.)

```bash
for i in 1 2 3 4 5 6; do timeout 10 sh -c 'while :; do :; done' & done
for i in 1 2 3 4; do timeout 10 dd if=/dev/zero of=/var/tmp/s$i bs=1M count=1000 oflag=direct & done
rm /var/tmp/s[1-4]     # afterwards
```

```text
 r  b   swpd   free   buff  cache   si   so    bi    bo   in   cs us sy id wa st gu
 7  0      0 2807088  23188 541732    0    0     0   552 3218  639 99  1  0  0  0  0
 7  0      0 2808156  23196 541732    0    0     0    32 3446  859 97  3  0  0  0  0

 r  b   swpd   free   buff  cache   si   so    bi    bo   in   cs us sy id wa st gu
 1  4      0 2622892  35304 583700    0    0     0 602112 3462 1358 24 61  0 15  0  0
 6  0      0 2623144  35304 583716    0    0     0 410624 3151 1343 19 50  2 30  0  0
```

| What you see | The narrow place is | Who is it? |
| --- | --- | --- |
| `r` larger than the number of processors (`nproc` prints it) for a long time, `id` near 0 | The **processor** | `top`, the first line of the list |
| `b` above 0, `wa` high, `bo` or `bi` large | The **disk** | `sudo iotop -o` (`sudo apt install iotop`), or `pidstat -d 1`: the column `kB_wr/s` names the one who writes. How long it takes: `iostat -dx 1`, columns `r_await` and `w_await` (milliseconds) |
| `si` and `so` not 0, again and again | The **memory** is too small, and the disk has to help out | `top`, then the key M |
| None of these, `id` high | First look at the program's line in `top`. At 100% it fills one processor and can't use the others (with four, `id` is still 75). In a container, a limit can hold it back just as quietly. Otherwise it is neither: the program **waits for somebody else** | `ss -tnp`: to whom is it connected? Then go on [along the chain](/networking/diagnosis/a-chain-of-machines/) |

The last line is the most frequent one, and the one that surprises people: a slow server that is bored. More processors would change nothing.

For a copy that is slow, there is one more test: each part by itself. What does the disk manage without a network, and what does the line manage without a disk?

```text
web$ dd if=/dev/zero of=/var/tmp/scratch bs=1M count=300 oflag=direct
314572800 bytes (315 MB, 300 MiB) copied, 1.35403 s, 232 MB/s
web$ dd if=/var/tmp/scratch of=/dev/null bs=1M iflag=direct
314572800 bytes (315 MB, 300 MiB) copied, 0.327565 s, 960 MB/s
```

(`direct` means: without the help of the memory, otherwise you measure the memory. Take a folder on the disk in question, and delete the file afterwards.) `iperf3` measures the line, and it never touches a disk. The smaller of the two numbers is what a copy can reach at best. Mind the units: 232 *megabytes* per second are 1,856 megabits. If the copy is much slower than both, it is the program between them. It waits after each block, or it copies [one small file after the other](/networking/services/file-transfer/).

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

**No loss, not full, and still slow.** Then it is the window. Remember: speed is window divided by round trip. A program that never has more than 64 KB on the way gets 5 Mbit/s at 100 ms, however thick the line is. (In the recording below it is a little more, because Linux takes `-w 64K` generously.)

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
| hardly any, or many | no faster than one | The line is **full**, or simply narrow. Is it the speed that you pay for? Then all is well | Find out who fills it. A fair queue ([tc](/networking/tools/tc/)), or a thicker line |
| many | much faster than one | The line **loses** packets. Or other people fill it, and eight get a larger share than one. `ping` decides: if the line loses packets, its time is the healthy one, and behind a full queue it is much longer | Find the place: cable, Wi-Fi, provider. No setting on your side heals it |
| hardly any | much faster than one | The **window** is too small | A larger window, or several connections, or a program that does not wait |

So begin with the second column. If one connection already gets everything that the line can carry, a high `Retr` is no illness. It is the full queue in front of the line, which throws away what doesn't fit. That is how TCP finds out how fast it may be. (The healthy line above had 235.)

**"Find out who fills it"** is easily said. Three places tell you. `ss -tin` on a machine shows its own connections. `ip -s link` on the router, twice with ten seconds between, shows [which cable](/networking/link/switching/) the bytes come from. And the router's [flow records](/networking/services/monitoring/) say who it was, even yesterday.

### Half speed, exactly

Some numbers give the cause away at once:

| You measure | Look for |
| --- | --- |
| 94 Mbit/s | A card or cable that negotiated 100 Mbit/s instead of a gigabit. One broken wire is enough. `ethtool eth0` |
| 940 Mbit/s | Nothing. That *is* a gigabit, without the envelopes |
| Fast on the cable, slow on Wi-Fi | The [air](/networking/link/wifi/): distance, neighbours, an old device |
| Fast in the morning, slow in the evening | Somebody shares the line with you. Record it over a day |
| Fast without the VPN, slow with it | The VPN's way round, its processor, or its packet size |
| One connection slow, eight fast | The window, lost packets, a line that others fill, or a limit per connection |
| Everything fast, one site slow | That site, or the way there. Try from another network |

## Practise

### Five kinds of slow, five repairs

Two scripts, both next to `netlab.sh`. The first one is your stopwatch. It loads the first megabyte of a large file and prints the four pieces of the time. Then it measures the line, once with one connection and once with eight:

```bash
# measure.sh: the first megabyte of a large file in four pieces, then the line itself
on() { sudo ./netlab.sh run "$@"; }
on laptop curl -4 -sS -m 60 -r 0-999999 -o /dev/null http://web.harbor.example/big.bin \
  -w 'name %{time_namelookup}  connected %{time_connect}  first byte %{time_starttransfer}  all %{time_total}\n'
for n in 1 8; do
  echo "$n at the same time:"
  on laptop iperf3 -c 192.0.2.80 -R -t 6 -P $n | grep 'sender\|receiver' | tail -n 2
done
```

Run `bash measure.sh` in a healthy lab first, with `sudo ./netlab.sh run web iperf3 -s -D` before it, and write the result down. Without a healthy number, every number is a riddle:

```text
name 0.188424  connected 0.221012  first byte 0.268639  all 0.505050
1 at the same time:
[  5]   0.00-6.03   sec  37.0 MBytes  51.5 Mbits/sec   27             sender
[  5]   0.00-6.00   sec  33.8 MBytes  47.2 Mbits/sec                  receiver
8 at the same time:
[SUM]   0.00-6.03   sec  37.5 MBytes  52.1 Mbits/sec   69             sender
[SUM]   0.00-6.01   sec  33.6 MBytes  47.0 Mbits/sec                  receiver
```

The second script hides one of five causes. Save it as `hide-slow.sh`, copy it without reading it closely, and run it with `bash hide-slow.sh`:

```bash
lab="sudo ./netlab.sh"; on() { $lab run "$@"; }
$lab fix > /dev/null 2>&1
{ case $((RANDOM % 5)) in
0) on laptop sh -c 'printf "nameserver 192.168.10.53\nnameserver 192.168.10.1\n" > /etc/resolv.conf' ;;
1) $lab break loss ;;
2) $lab break slow-line ;;
3) on gw tc qdisc add dev eth0 root netem delay 80ms limit 10000
   on web sysctl -w net.ipv4.tcp_wmem='4096 16384 32768' ;;
4) sudo sed -i 's/^http {/http { limit_rate 250k;/' /run/netlab/nginx.conf
   $lab reload nginx ;;
esac
on web iperf3 -s -D; } > /dev/null 2>&1
echo 'The complaint: "The pictures from the web server take for ever."'
```

1. Run `bash measure.sh`, once. **Say which of the five kinds it is before you touch anything:** the name, a narrow line, a lossy line, a window, or the program.
2. Name the machine on which you have to repair it.
3. Repair it, and measure again. The numbers have to be the healthy ones.

<details class="solution" markdown="1">
<summary>The five pictures, and their repairs</summary>

**`name 3.65`, and the line is perfect.** The time is gone before the first packet has left for the web server. `dig` on the laptop shows that the first name server is silent, and `/etc/resolv.conf` has a server in it that doesn't exist.

```text
laptop$ echo nameserver 192.168.10.1 > /etc/resolv.conf
```

**One connection 3.3, eight 21.8, and `Retr` is 71.** The line loses packets. Sometimes `name` or `connected` also shows whole seconds, because a lost question has to be asked again. Fifty pings to each station say where: clean up to 203.0.113.1, dirty from 198.51.100.2 on. The provider has to change a cable, and in the lab you are the provider:

```text
isp1$ tc qdisc replace dev eth1 root netem delay 9ms limit 1000
isp2$ tc qdisc replace dev eth0 root netem delay 9ms limit 1000
```

**One connection 3.7, eight 3.0, `Retr` 0.** Eight are no faster than one. So the line is narrow, or it is full. Nobody else is using it, for the byte counters of the router stand still when you stop. The provider has set the wrong speed:

```text
isp1$ tc qdisc replace dev eth0 root netem delay 2ms rate 50mbit limit 200
```

**One connection 8.6, eight 44.5, `Retr` 0, and `connected` takes 0.11 instead of 0.03.** The server has moved far away, and a single connection doesn't have enough on the way. 32 KB per 106 ms is not much. By the rule from above it would be only 2.5 Mbit/s, but Linux takes this limit generously too. Who is holding it back? The one who sends, so look at `web`:

```text
web$ sysctl net.ipv4.tcp_wmem
net.ipv4.tcp_wmem = 4096	16384	32768
web$ sysctl -w net.ipv4.tcp_wmem='4096 16384 4194304'
```

After it, one connection reaches 43.8. The distance stays, and so does the long first piece. No setting repairs geography. (The end of the page about [reused connections](/networking/transport/reusing-connections/) says how large the window has to be.)

**The line is perfect, and `all` takes 4 seconds for one megabyte.** The first three pieces are healthy too. So the network could do it, and the program doesn't. Ask again, and it takes 4 seconds again, almost to the tenth. A line is never so regular. Somebody has decided this. Here it is a limit in the web server's settings:

```text
web$ grep -n limit_rate /run/netlab/nginx.conf
```

```bash
sudo sed -i 's/ limit_rate 250k;//' /run/netlab/nginx.conf
sudo ./netlab.sh reload nginx
```

This is the case in which most people order a faster line.

</details>

### Three more questions

<details class="check">
<summary>In <a href="/networking/foundations/the-lab/">the lab</a>, start <code>iperf3 -s</code> on <code>web</code>, then <code>break loss</code> and later <code>break slow-line</code>. Both times, a download is slow. With which <strong>one</strong> number in the output of <code>iperf3 -R</code> do you tell them apart?</summary>
<p>With <code>Retr</code>, the number of packets that were sent again. With loss there are dozens in five seconds, with the narrow line hardly any. (Between the two you need <code>fix</code>. It builds the lab anew, so start the server again after it.)</p>
<p>Now repair both, as the provider would. The narrow line gets its speed back on <code>isp1</code>: <code>tc qdisc replace dev eth0 root netem delay 2ms rate 50mbit limit 200</code>. The lossy one gets a new cable: <code>tc qdisc replace dev eth1 root netem delay 9ms limit 1000</code> on <code>isp1</code>, and the same for <code>eth0</code> on <code>isp2</code>. (<code>tc</code> plays the cable here.) Then measure again, and run <code>check</code>.</p>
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
