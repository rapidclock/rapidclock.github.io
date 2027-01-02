---
title: "Reliability"
description: The network loses packets, and your file arrives complete. Follow the numbers that make it work, and learn to see from the outside when a connection is busy repairing.
level: Intermediate
time: 45 min
prereqs:
  - /networking/transport/tcp-connections/
next:
  - /networking/transport/tcp-congestion/
papers:
  - saltzer-1984
---

## The problem

You send a file of 40 packets. Somewhere on the way, a router's queue is full, and packet 4 is thrown away. Nobody tells you. (There is no ICMP message for that.)

The receiver must get every byte, in order, exactly once. You must find out that number 4 is missing, and send it again. And you should not have to wait long for it. **How do you repair a loss that nobody reports?**

## Building the idea

### Step 1: Number everything and confirm it

Every byte has a number, the **sequence number**. Each packet says: "this is bytes 7241 to 8688." The receiver answers with an **acknowledgement**, ACK: "**I have everything up to 7240. I want 7241 next.**"

Notice what an ACK says. Not "I got this packet" but "I have everything before this number". It is a total and not a receipt. This makes it robust. If an ACK is lost, the next one says the same and more.

If no ACK comes for a while, the sender sends again. That is all that is needed for correctness. The rest of this page is about speed.

### Step 2: Do not wait after each packet

The simplest way is to send one packet, wait for its ACK, and send the next. With 50 ms there and back, that is 20 packets per second, no matter how fast your cable is. 40 packets take two seconds.

So keep several packets on the way at the same time. How many is the **window**. With a window of 10 the same transfer takes 0.2 seconds. With 60, all 40 are on their way at once, and it takes 0.09.

**Throughput is window divided by round-trip time.** Learn this one formula. A window of 64 KB and 100 ms give 5 Mbit/s, even if the line could do 10 Gbit/s. If a transfer over a long distance is slow and nothing is lost, look at the window first.

### Step 3: The receiver has a say

The receiver keeps data in a buffer until its program reads it. If the program is slow, the buffer fills. So every ACK also says how much room is left, the **receive window**. The sender may never have more on the way than that.

If it reaches zero, the sender stops and only asks now and then whether there is room again. In a packet capture you see *zero window*. It means: **the network is fine, and the program on the other side is too slow.**

The field in the header has 16 bits, so at most 64 KB. That is too little today. In the handshake the two sides agree on a factor, the *window scale*, by which the number is multiplied.

### Step 4: Do not wait for the timer

When packet 4 is lost and 5, 6 and 7 arrive, what does the receiver say? "I want 4." And again "I want 4", and once more. It has 5, 6 and 7, but it cannot count over the hole.

The sender sees the same ACK again and again. That tells it two things. Something is missing. And later packets *do* get through, so the network is not dead. After the **third repetition**, it sends 4 again at once. This is **fast retransmit**. It costs about one round trip.

Without it, the sender would have to wait for a timer, the **retransmission timeout**. The timer has to be longer than any normal answer would take, at least 200 ms on Linux. So a loss that is repaired by the timer costs far more. And that is just what happens when the *last* packet is lost. Nothing comes after it that could cause repeated ACKs.

### Step 5: Say exactly what is missing

If packets 5, 7 and 9 are lost, "I want 5" is not enough. When 5 has been repaired, the sender hears "I want 7", and it has lost another round trip or two.

So the receiver adds a list: "I want 5, and I already have 6, 8 and 10." This is **SACK**, selective acknowledgement. The sender fills all holes at once. All systems have used it for over twenty years.

### Step 6: How long is "too long"?

How long should the timer wait? On a local network the answer comes in 0.2 ms, and from the other side of the world in 300 ms. So TCP measures. It keeps an average of the round-trip times and of how much they vary, and waits for the average plus four times the variation. Linux counts the second part as at least 200 ms. So with a round trip of 24 ms, the timer stands at about 225 ms, and with 110 ms at about 310.

If the timer runs out, and then runs out again, the waiting time doubles each time: 0.2 s, 0.4, 0.8, and so on, up to two minutes. On Linux, it goes on for about 15 minutes. That is why a connection to a machine that has vanished seems to "hang". And there is a second effect: when the network is repaired, the connection does not notice. It goes on when its timer runs out the next time, and that can take another minute.

## What people get wrong

- **"TCP guarantees delivery."** It guarantees order and completeness of what arrives. If the machine is gone, your data is not delivered, and you learn of it late.
- **"send() returned, so they have it."** Your *kernel* has it. Only an answer from the other program proves more.
- **"The ACK proves that the program has processed it."** It proves that the other *kernel* has it.
- **"1 % loss makes it 1 % slower."** Each loss costs a round trip and, as the [next page](/networking/transport/tcp-congestion/) shows, half the speed. On a long line, 1 % loss can take 90 % of the throughput.
- **"Retransmissions mean a bad cable."** A few are normal. TCP even causes losses on purpose to find out how fast it can go.

## Try it yourself

{% include viz.html type="tcp-stream" title="Ten packets, and one gets lost" %}

1. Run it with packet 3 lost. Count the repetitions of "want 3" until it is sent again.
2. Set the window to 1 packet, and run it again. Compare the time, and explain why there are no repetitions.
3. Set the window back to 6 packets and lose packets 3 and 5, with repeated ACKs and then with SACK. Where is the time saved?
4. Lose the last one. Why does no method help?

## See it for real

### One lost packet, seen from the sender

web sends 30,000 bytes to the laptop, and the office router throws away exactly one packet on the way. Prepare it in [the lab](/networking/foundations/the-lab/):

```text
web$ ethtool -K eth0 tso off gso off
gw$ nft insert rule inet filter forward tcp sport 9100 numgen inc mod 100000 == 6 drop
web$ socat TCP-LISTEN:9100,reuseaddr SYSTEM:'head -c 30000 /dev/zero'
```

The first line makes web's card send packets as they are on the cable. (Normally the kernel hands several at once to the card, and `tcpdump` shows them as one large packet.) The second line drops the packet with the number 6. The counting starts at 0 with the SYN-ACK, so it is the sixth one that carries data. The third line waits for somebody who connects, and sends 30,000 zeros.

Set web's counters to zero, start the capture there in a second window, and fetch the data in a third:

```text
web$ nstat -n
web$ tcpdump -ttttt -n -i eth0 tcp port 9100
laptop$ nc -d 192.0.2.80 9100 | wc -c
30000
```

All 30,000 have arrived. What did it take? In the capture, look at the packets around the loss first. (The timestamps among the options are left out here, and so are some of the lines.)

```text
 00:00:00.127343 IP 192.0.2.80.9100 > 203.0.113.2.55326: Flags [.], seq 5793:7241, ack 1, win 510, length 1448
 00:00:00.127367 IP 192.0.2.80.9100 > 203.0.113.2.55326: Flags [P.], seq 7241:8193, ack 1, win 510, length 952
 00:00:00.128355 IP 192.0.2.80.9100 > 203.0.113.2.55326: Flags [.], seq 8193:9641, ack 1, win 510, length 1448
 00:00:00.128392 IP 192.0.2.80.9100 > 203.0.113.2.55326: Flags [P.], seq 9641:11089, ack 1, win 510, length 1448
 00:00:00.128542 IP 192.0.2.80.9100 > 203.0.113.2.55326: Flags [.], seq 11089:12537, ack 1, win 510, length 1448
```

Bytes 7241 to 8192 are on their way, and will never arrive. Everything after them does. A round trip later, the answers come in:

```text
 00:00:00.151957 IP 203.0.113.2.55326 > 192.0.2.80.9100: Flags [.], ack 7241, win 581, length 0
 00:00:00.152363 IP 203.0.113.2.55326 > 192.0.2.80.9100: Flags [.], ack 7241, win 601, options [sack 1 {8193:9641}], length 0
 00:00:00.152553 IP 203.0.113.2.55326 > 192.0.2.80.9100: Flags [.], ack 7241, win 601, options [sack 1 {8193:11089}], length 0
 00:00:00.152864 IP 203.0.113.2.55326 > 192.0.2.80.9100: Flags [.], ack 7241, win 601, options [sack 1 {8193:12537}], length 0
 00:00:00.153246 IP 192.0.2.80.9100 > 203.0.113.2.55326: Flags [P.], seq 7241:8193, ack 1, win 510, length 952
 00:00:00.175616 IP 203.0.113.2.55326 > 192.0.2.80.9100: Flags [.], ack 7241, win 601, options [sack 1 {8193:15433}], length 0
 00:00:00.176085 IP 203.0.113.2.55326 > 192.0.2.80.9100: Flags [.], ack 7241, win 601, options [sack 1 {8193:16881}], length 0
 00:00:00.177946 IP 203.0.113.2.55326 > 192.0.2.80.9100: Flags [.], ack 7241, win 601, options [sack 1 {8193:30002}], length 0
 00:00:00.178113 IP 203.0.113.2.55326 > 192.0.2.80.9100: Flags [.], ack 30002, win 502, length 0
```

Read it slowly, because it contains the whole page:

1. `ack 7241`: "I have everything up to 7240, and I want 7241." This is still an ordinary answer.
2. The same `ack 7241` again, and now with `sack 1 {8193:9641}`: "but I already have 8193 to 9640". The next two answers have a longer list. One packet more has arrived each time.
3. After the third repetition, web sends `7241:8193` again, less than half a millisecond later. No timer was needed.
4. The following answers were on their way already. They still say 7241, with a growing list, up to the end of the data.
5. `ack 30002`: the hole is filled, and the number jumps over everything that had been waiting. (30,000 bytes, and one number each for SYN and FIN.)

From the first repetition to the last line it took 26 ms, which is one round trip. The kernel has counted it too:

```text
web$ nstat -z TcpRetransSegs TcpExtTCPFastRetrans TcpExtTCPTimeouts TcpExtTCPLossProbes TcpExtTCPSackRecovery
TcpRetransSegs                  1                  0.0
TcpExtTCPSackRecovery           1                  0.0
TcpExtTCPFastRetrans            1                  0.0
TcpExtTCPTimeouts               0                  0.0
TcpExtTCPLossProbes             0                  0.0
```

One packet repeated (`TcpRetransSegs`), by the fast way (`FastRetrans`), with the help of the list (`SackRecovery`). The timer (`Timeouts`) was not needed. On a real server you ask the same question with `nstat -z`: are packets repeated at all, and does the fast way repair them or the slow timer?

Take the rule away again. Each rule has a number, its handle. (Yours can be another one. A number is never used twice, so look it up each time.)

```text
gw$ nft -a list chain inet filter forward
		tcp sport 9100 numgen inc mod 100000 6 drop # handle 8
gw$ nft delete rule inet filter forward handle 8
```

### When only the timer is left

Now let *nothing* through for a while. A program on web waits a few seconds and then sends the word `hello`. Just before that, the way there is cut, and 14 seconds later it is repaired. This needs four windows, and the cut has to come within six seconds after the `nc`. So type all lines first, and then press Enter in this order. The first one is a recording that you will read afterwards:

```text
web$ tcpdump -n -i eth0 -w /tmp/timer.pcap tcp port 9100
web$ socat TCP-LISTEN:9100,reuseaddr SYSTEM:'sleep 6; echo hello; sleep 40'
laptop$ nc -d 192.0.2.80 9100 | while read word; do echo "$word $(date +%T)"; done
gw$ nft insert rule inet filter forward tcp sport 9100 drop; date +%T
10:02:38
gw$ nft -a list chain inet filter forward | grep 9100
		tcp sport 9100 drop # handle 11
gw$ nft delete rule inet filter forward handle 11; date +%T
10:02:52
```

At 10:02:56, `hello` appears on the laptop, four seconds after the repair. Why not at once? Stop the recording with Ctrl+C, because until then the file may still be empty, and read it. (If you try it a second time, delete the file first, with `rm /tmp/timer.pcap`. It belongs to the user `tcpdump`, and in `/tmp` not even root may write over it. Otherwise you get `Permission denied`.)

```text
web$ tcpdump -ttttt -n -r /tmp/timer.pcap
 00:00:06.162260 IP 192.0.2.80.9100 > 203.0.113.2.36638: Flags [P.], seq 1:7, ack 1, win 510, length 6
 00:00:06.393419 IP 192.0.2.80.9100 > 203.0.113.2.36638: Flags [P.], seq 1:7, ack 1, win 510, length 6
 00:00:06.625373 IP 192.0.2.80.9100 > 203.0.113.2.36638: Flags [P.], seq 1:7, ack 1, win 510, length 6
 00:00:07.081350 IP 192.0.2.80.9100 > 203.0.113.2.36638: Flags [P.], seq 1:7, ack 1, win 510, length 6
 00:00:08.017381 IP 192.0.2.80.9100 > 203.0.113.2.36638: Flags [P.], seq 1:7, ack 1, win 510, length 6
 00:00:09.876438 IP 192.0.2.80.9100 > 203.0.113.2.36638: Flags [P.], seq 1:7, ack 1, win 510, length 6
 00:00:13.521453 IP 192.0.2.80.9100 > 203.0.113.2.36638: Flags [P.], seq 1:7, ack 1, win 510, length 6
 00:00:21.203580 IP 192.0.2.80.9100 > 203.0.113.2.36638: Flags [P.], seq 1:7, ack 1, win 510, length 6
 00:00:21.235348 IP 203.0.113.2.36638 > 192.0.2.80.9100: Flags [.], ack 7, win 502, length 0
```

Six bytes, sent eight times. Calculate the pauses: 0.2 s twice, then 0.5, 0.9, 1.9, 3.6, and 7.7. (The first repetition is not the timer yet. It is a *probe*, which you will build below.) From then on, each pause is twice as long as the one before. While it waits, `ss` shows the state of the timer (from a fifth window):

```text
web$ ss -tnoi 'sport = :9100'
State Recv-Q Send-Q       Local Address:Port         Peer Address:Port Process
ESTAB 0      6      [::ffff:192.0.2.80]:9100 [::ffff:203.0.113.2]:36638 timer:(on,320ms,4)
	 ts sack cubic wscale:7,7 rto:3600 backoff:4 rtt:24.598/12.299 mss:1448 pmtu:1500 rcvmss:536 advmss:1448 cwnd:1 ssthresh:7 bytes_sent:36 bytes_retrans:30 segs_out:6 segs_in:2 data_segs_out:6 send 470933bps lastsnd:3281 lastrcv:13130 lastack:13130 pacing_rate 9418648bps delivered:1 app_limited busy:6993ms unacked:1 retrans:1/5 lost:1 rcv_space:14480 rcv_ssthresh:64088 minrtt:24.598 snd_wnd:64256
```

`timer:(on,320ms,4)`: a timer is running, it has 320 ms left, and it has doubled 4 times. `rto:3600 backoff:4` says the same with its full length: the timer stands at 3600 ms, because it has doubled four times, starting at 225. `retrans:1/5` means: one packet is being repeated now, and there were five repetitions in all.

So that is the answer. The network was fine again, and the program still hung, because web's timer had not run out yet. If a connection "still does not work" right after your repair, open a new one before you doubt the repair.

### Slow, and nothing is lost

A user far away complains: "Your server is slow for me." Put the laptop far away, and let it fetch 4 million bytes:

```text
laptop$ sysctl net.ipv4.tcp_rmem
net.ipv4.tcp_rmem = 4096	131072	6291456
gw$ tc qdisc replace dev eth0 root netem delay 100ms limit 10000
laptop$ curl -s -o /dev/null -r 0-3999999 -w '%{size_download} bytes in %{time_total} s\n' http://192.0.2.80/big.bin
4000000 bytes in 1.575006 s
```

1.6 seconds. That is a fast line. But this user's computer has a special setting, which somebody once copied from a guide for saving memory:

```text
laptop$ sysctl -w net.ipv4.tcp_rmem='4096 65536 65536'
net.ipv4.tcp_rmem = 4096 65536 65536
laptop$ curl -s -o /dev/null -r 0-3999999 -w '%{size_download} bytes in %{time_total} s\n' http://192.0.2.80/big.bin
4000000 bytes in 11.252532 s
```

The same line, the same server, and it takes seven times as long. How do you find out why, if you do not know of the setting? Look at the connection from both ends while it runs:

```text
web$ ss -tni 'sport = :80'
State Recv-Q Send-Q Local Address:Port Peer Address:Port Process
ESTAB 0      414128    192.0.2.80:80    203.0.113.2:53884
	 cubic wscale:2,7 rto:327 rtt:126.234/1.04 ato:40 mss:1448 pmtu:1500 rcvmss:536 advmss:1448 cwnd:66 bytes_sent:1384288 bytes_acked:1337952 bytes_received:104 segs_out:973 segs_in:307 data_segs_out:972 data_segs_in:1 send 6056562bps lastsnd:20 lastrcv:3808 lastack:20 pacing_rate 12113096bps delivery_rate 2901984bps delivered:940 busy:3806ms rwnd_limited:3543ms(93.1%) unacked:33 rcv_space:14480 rcv_ssthresh:64088 notsent:367792 minrtt:123.778 snd_wnd:47348
laptop$ ss -tn 'dport = :80'
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      0      192.168.10.20:53884   192.0.2.80:80
```

Go through the list of suspects:

1. **Is something lost?** There is no `retrans:` in the line, so no. The network is not the cause. (You may see `retrans:0/1` here on a healthy line. One or two are normal: a probe that was sent a little too early. `dsack_dups:1` beside it means that the other side already had the packet. It is a loss only if the second number *grows* while you watch.)
2. **Does the server have nothing to send?** `Send-Q` is 414,128, and all of it is waiting. So the server is not the cause.
3. **What holds it back?** `rwnd_limited:3543ms(93.1%)`: for 93 % of the time, web was waiting for the *receive window* of the laptop. `snd_wnd:47348` is its size.
4. **Is the laptop's program too slow?** `Recv-Q` on the laptop is 0. The program takes everything at once. So it is not the program. The window itself is too small.

Now use the formula of Step 2. 47,348 bytes per 126 ms are 376,000 bytes per second, so 4 million bytes take almost 11 seconds. That is what the user sees. **The line could carry more, but nobody lets it.** The largest receive buffer is the third number of `tcp_rmem`.

How large should it be? As much as the line holds, speed times round trip, and then **twice as much**. The kernel does not turn the whole buffer into a window, because its own bookkeeping needs room too: here 65,536 bytes of buffer have become a window of 47,348. This line carries 50 Mbit/s, and the round trip is 126 ms: 6,250,000 bytes per second × 0.126 s = 790,000 bytes on the way, so at least 1.6 million. The usual setting has 6 million, which is enough. Repair it, and prove it. (On a real machine, the bad line stands in a file and comes back at the next start. Look for it with `grep -r tcp_rmem /etc/sysctl.conf /etc/sysctl.d/`, and take it out there.)

```text
laptop$ sysctl -w net.ipv4.tcp_rmem='4096 131072 6291456'
net.ipv4.tcp_rmem = 4096 131072 6291456
laptop$ curl -s -o /dev/null -r 0-3999999 -w '%{size_download} bytes in %{time_total} s\n' http://192.0.2.80/big.bin
4000000 bytes in 1.539172 s
```

Why did nobody in the office ever complain? Take the small buffer again, but near the server. (`qdisc del` takes away the 100 ms that you added on gw.)

```text
laptop$ sysctl -w net.ipv4.tcp_rmem='4096 65536 65536'
net.ipv4.tcp_rmem = 4096 65536 65536
gw$ tc qdisc del dev eth0 root
laptop$ curl -s -o /dev/null -r 0-3999999 -w '%{size_download} bytes in %{time_total} s\n' http://192.0.2.80/big.bin
4000000 bytes in 2.223890 s
```

2.2 seconds instead of 11. The same window is worth five times as much if the round trip is five times as short. Faults of this kind only show at a distance.

### The program that does not read

The same sign, `rwnd_limited`, has a second cause. Here the laptop's program is slow. (`--limit-rate` lets curl read only 100,000 bytes per second.) Watch both ends again:

```text
laptop$ curl -s --limit-rate 100k -o /dev/null http://192.0.2.80/big.bin
laptop$ ss -tn 'dport = :80'
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 352864 0      192.168.10.20:56870   192.0.2.80:80
web$ ss -tni 'sport = :80'
State Recv-Q Send-Q  Local Address:Port Peer Address:Port Process
ESTAB 0      1848712    192.0.2.80:80    203.0.113.2:56870
	 cubic wscale:7,7 rto:257 backoff:1 rtt:56.851/14.888 ato:40 mss:1448 pmtu:1500 rcvmss:536 advmss:1448 cwnd:131 bytes_sent:1050184 bytes_retrans:1448 bytes_acked:1048736 bytes_received:80 segs_out:740 segs_in:83 data_segs_out:732 data_segs_in:1 send 26692653bps lastsnd:448 lastrcv:6698 lastack:136 pacing_rate 53384832bps delivery_rate 475920bps delivered:733 busy:6676ms rwnd_limited:6033ms(90.4%) retrans:0/1 dsack_dups:1 rcv_space:14480 rcv_ssthresh:64088 notsent:1848712 minrtt:23.839
```

web is waiting for the window again, for 90.4 % of the time. But look at the laptop: `Recv-Q` is 352,864. So many bytes *have arrived*, and lie in the kernel, and the program does not fetch them. Neither the network nor a setting can help here. The program is the place to look.

| `ss` on the receiver | `ss -ti` on the sender | It is |
| --- | --- | --- |
| `Recv-Q` large | `rwnd_limited` | the receiving program |
| `Recv-Q` 0 | `rwnd_limited` | the receive buffer, too small for the distance |
| `Recv-Q` 0 | `retrans:` grows | the network, which loses packets |
| `Recv-Q` 0 | `Send-Q` 0 | the sending program, which has nothing to send |
| `Recv-Q` 0 | `Send-Q` large, and nothing of the above | the line, which is full |

This small table answers "is it the network?" faster than anything else that you will learn here. The other values in the line: `rto` is the timer in milliseconds, `rtt` the average round trip and its variation, `mss` the bytes per packet, and `cwnd` the sender's own window in packets, which is the subject of the [next page](/networking/transport/tcp-congestion/).

Put the lab back with `sudo ./netlab.sh fix`.

## Build it by hand

You will build a sender and a receiver over a line that loses exactly the packets you tell it to, and measure what each method of repair is worth. It is about 90 lines.

### Build 1: A line that loses packets

```python
import heapq


class Line:
    """Carries packets with a delay, and loses those it is told to lose."""

    def __init__(self, delay: int, gap: int, lose: set[int]) -> None:
        self.delay, self.gap, self.lose = delay, gap, lose
        self.events: list = []
        self.count = self.order = self.free = 0

    def data(self, now: float, number: int) -> None:
        self.count += 1
        self.free = max(self.free, now) + self.gap                   # one packet after the other
        if self.count not in self.lose:
            self.put(self.free + self.delay, "data", number)

    def put(self, when: float, what: str, about) -> None:
        self.order += 1
        heapq.heappush(self.events, (when, self.order, what, about))
```

`events` is a list of things that will happen, sorted by time. The program jumps from one to the next and never waits. A simulation of network protocols is always built like that.

### Build 2: The receiver

```python
class Receiver:
    def __init__(self) -> None:
        self.expect, self.early = 0, set()

    def take(self, number: int) -> tuple[int, frozenset[int]]:
        """Returns what I want next, and what I already have beyond that."""
        if number >= self.expect:
            self.early.add(number)
        while self.expect in self.early:
            self.early.remove(self.expect)
            self.expect += 1
        return self.expect, frozenset(self.early)
```

Six lines, and this is the whole receiver. It keeps what comes early, moves on when the hole is filled, and always says what it wants next.

### Build 3: The sender: window and timer

```python
def transfer(total: int, window: int, lose: set[int], method: str = "sack", delay: int = 25, gap: int = 1, timeout: int = 200) -> tuple[float, int]:
    line, receiver = Line(delay, gap, lose), Receiver()
    acked, next_new, same, timer = 0, 0, 0, 0
    known: frozenset[int] = frozenset()                                # what the receiver has beyond the hole
    resent: set[int] = set()
    now = 0.0

    def fill() -> None:
        nonlocal next_new
        while next_new < total and next_new - acked < window:
            line.data(now, next_new)
            next_new += 1

    def set_timer() -> None:
        nonlocal timer
        timer += 1
        line.put(now + timeout, "timer", timer)
```

`fill` sends as long as the window allows. Each time an ACK moves `acked` forward, there is room for more.

### Build 4: The sender: what the answers mean

The rest of `transfer`. It goes below `set_timer`, and is indented by four spaces, because it belongs to `transfer`.

```python
    fill()
    set_timer()
    while acked < total:
        now, _, what, about = heapq.heappop(line.events)
        if what == "data":
            line.put(now + delay, "ack", receiver.take(about))
        elif what == "ack":
            want, early = about
            if want > acked:                                           # progress
                acked, same = want, 0
                set_timer()
            else:
                same += 1
            if method == "sack":
                known = early
            if method != "timer only" and same >= 3 and acked not in resent:
                holes = [n for n in range(acked, max(known, default=acked)) if n not in known] or [acked]
                for n in holes:                                        # three later packets got through: it is lost
                    if n not in resent:
                        resent.add(n)
                        line.data(now, n)
            fill()
        elif what == "timer" and about == timer:                       # silence: start again from the hole
            if method == "sack":
                resent.discard(acked)
                line.data(now, acked)
            else:
                next_new = acked
                fill()
            set_timer()
    return now, line.count
```

`same` counts the repetitions. The timer is just another event with a number. If it has been set again since, the old one no longer counts. (To keep the program short, the pause is always the same. A real sender doubles it each time.)

### Build 5: Use it

```python
print("40 packets, 50 ms there and back")
print(f"{'':34}{'time':>8}{'sent':>8}")
for label, window, lose, method in (
    ("one at a time", 1, set(), "sack"),
    ("window of 10", 10, set(), "sack"),
    ("window of 60", 60, set(), "sack"),
    ("one lost, only the timer helps", 10, {4}, "timer only"),
    ("one lost, repeated ACKs", 10, {4}, "acks"),
    ("one lost, with SACK", 10, {4}, "sack"),
    ("three lost, repeated ACKs", 10, {5, 7, 9}, "acks"),
    ("three lost, with SACK", 10, {5, 7, 9}, "sack"),
    ("the very last one lost", 10, {40}, "sack"),
):
    time, sent = transfer(40, window, lose, method)
    print(f"{label:34}{time:6.0f} ms{sent:8}")
```

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

### Check it

```text
40 packets, 50 ms there and back
                                      time    sent
one at a time                       2040 ms      40
window of 10                         213 ms      40
window of 60                          90 ms      40
one lost, only the timer helps       463 ms      50
one lost, repeated ACKs              267 ms      41
one lost, with SACK                  267 ms      41
three lost, repeated ACKs            518 ms      52
three lost, with SACK                269 ms      43
the very last one lost               463 ms      41
```

- One at a time takes 2 seconds, and a window of 60 takes 0.09. Nothing else has changed.
- A loss costs 250 ms if only the timer helps, and 54 ms with repeated ACKs.
- With three losses, SACK halves the time and sends 9 packets fewer.
- **Break it on purpose:** set `timeout=40`, which is less than a round trip. The timer now runs out before any answer can arrive. One at a time, every packet is sent twice, 80 instead of 40, and it is not a millisecond faster. (The lines with a loss do get faster, because the lost packet is repeated after 40 ms already. But this line is empty, and packets that nobody needs cost nothing on it. On a full line they take the place of others, and everybody gets slower.) This is why TCP measures the round trip before it sets the timer.

### Take it further

Try each one before you open the solutions. All of them send 40 packets with a window of 10 and SACK, and without a loss that takes 213 ms and 40 packets. The other results to expect are in brackets.

1. Lose ACKs as well. What changes if one is lost, and what if all ten ACKs of the first round are? (With the third one lost, almost nothing: 214 ms, and no packet more. The next ACK says the same and more. With all ten lost it is 413 ms and 41 packets. There is only silence, so the timer has to help.)
2. Give the receiver a buffer of 5 packets, and a program that reads one packet every 10 ms. Send the free room with every ACK, and also when the program has read something, or else the sender waits for a room that has long been free. (496 ms. The program needs 400 ms for 40 packets, and nothing can be faster than that. Let it read every millisecond, and it takes 366 ms. Now the limit is the window: 5 packets for each round trip of about 50 ms.)
3. Cure the last-packet problem as Linux does: if no ACK has come after two round trips, send the last packet once more, just to provoke an answer. It is called a *tail loss probe*. (With the last packet lost, 363 ms instead of 463. With the last two lost, 413 instead of 713: the answer to the probe carries a SACK list, and the list shows the hole. Linux waits 200 ms longer if only one packet is unconfirmed, because the receiver may be holding its ACK back for a moment. That is why the probe in the recording above came after 0.23 s, and not after two round trips.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
def transfer2(total, window, lose=(), lose_acks=(), buffer=None,
              read_every=10, probe=False, delay=25, timeout=200):
    """The sender with SACK from above, and the three additions."""
    line, receiver = Line(delay, 1, set(lose)), Receiver()
    acked = next_new = same = timer = acks = read = 0
    room, known, resent, probed, now = window, frozenset(), set(), False, 0.0

    def answer():
        nonlocal acks
        acks += 1
        free = window
        if buffer is not None:                       # 2. how much still fits?
            free = buffer - (receiver.expect - read) - len(receiver.early)
        if acks not in lose_acks:                    # 1. ACKs get lost too
            about = receiver.expect, frozenset(receiver.early), free
            line.put(now + delay, "ack", about)

    def fill():
        nonlocal next_new
        while next_new < min(total, acked + min(window, room)):
            line.data(now, next_new)
            next_new += 1

    def set_timer():
        nonlocal timer
        timer += 1
        line.put(now + timeout, "timer", timer)
        if probe:                                    # 3. two round trips
            line.put(now + 4 * delay, "probe", timer)

    fill()
    set_timer()
    if buffer is not None:
        line.put(read_every, "read", None)
    while acked < total:
        now, _, what, about = heapq.heappop(line.events)
        if what == "data":
            receiver.take(about)
            answer()
        elif what == "read":                         # 2. the slow program
            if read < receiver.expect:
                read += 1
                answer()                             # "there is room again"
            line.put(now + read_every, "read", None)
        elif what == "ack":
            want, known, room = about
            if want > acked:
                acked, same, probed = want, 0, False
                set_timer()
            elif known:
                same += 1
            if known and (same >= 3 or probed):
                for n in range(acked, max(known)):
                    if n not in known and n not in resent:
                        resent.add(n)
                        line.data(now, n)
            fill()
        elif what == "probe" and about == timer:     # 3. anybody there?
            probed = True
            line.data(now, next_new - 1)
        elif what == "timer" and about == timer:
            resent.discard(acked)
            line.data(now, acked)
            set_timer()
    return now, line.count


if __name__ == "__main__":
    first_round = range(1, 11)
    for label, options in (
        ("nothing lost", {}),
        ("1. one ACK lost", {"lose_acks": {3}}),
        ("1. all ACKs of the first round", {"lose_acks": first_round}),
        ("2. room for 5, read every 10 ms", {"buffer": 5}),
        ("2. room for 5, read every 1 ms", {"buffer": 5, "read_every": 1}),
        ("3. last packet lost, no probe", {"lose": {40}}),
        ("3. last packet lost, probe", {"lose": {40}, "probe": True}),
        ("3. last two lost, no probe", {"lose": {39, 40}}),
        ("3. last two lost, probe", {"lose": {39, 40}, "probe": True}),
    ):
        time, sent = transfer2(40, 10, **options)
        print(f"{label:34}{time:6.0f} ms{sent:8}")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
receiver, for each packet:
  keep it, even if it comes too early
  move "wanted" past everything that is complete, and hand that to the program
  answer: ACK(wanted), SACK(list of what I have beyond), room left in my buffer

sender:
  keep at most min(my window, the receiver's room) unconfirmed
  on an ACK that moves forward: slide on, restart the timer, send more
  on the third repetition of the same ACK: resend the holes, at once
  if the timer runs out: resend the first hole, double the timer
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


class Line:
    """Carries packets with a delay, and loses those it is told to lose."""

    def __init__(self, delay: int, gap: int, lose: set[int]) -> None:
        self.delay, self.gap, self.lose = delay, gap, lose
        self.events: list = []
        self.count = self.order = self.free = 0

    def data(self, now: float, number: int) -> None:
        self.count += 1
        self.free = max(self.free, now) + self.gap                   # one packet after the other
        if self.count not in self.lose:
            self.put(self.free + self.delay, "data", number)

    def put(self, when: float, what: str, about) -> None:
        self.order += 1
        heapq.heappush(self.events, (when, self.order, what, about))


class Receiver:
    def __init__(self) -> None:
        self.expect, self.early = 0, set()

    def take(self, number: int) -> tuple[int, frozenset[int]]:
        """Returns what I want next, and what I already have beyond that."""
        if number >= self.expect:
            self.early.add(number)
        while self.expect in self.early:
            self.early.remove(self.expect)
            self.expect += 1
        return self.expect, frozenset(self.early)


def transfer(total: int, window: int, lose: set[int], method: str = "sack", delay: int = 25, gap: int = 1, timeout: int = 200) -> tuple[float, int]:
    line, receiver = Line(delay, gap, lose), Receiver()
    acked, next_new, same, timer = 0, 0, 0, 0
    known: frozenset[int] = frozenset()                                # what the receiver has beyond the hole
    resent: set[int] = set()
    now = 0.0

    def fill() -> None:
        nonlocal next_new
        while next_new < total and next_new - acked < window:
            line.data(now, next_new)
            next_new += 1

    def set_timer() -> None:
        nonlocal timer
        timer += 1
        line.put(now + timeout, "timer", timer)

    fill()
    set_timer()
    while acked < total:
        now, _, what, about = heapq.heappop(line.events)
        if what == "data":
            line.put(now + delay, "ack", receiver.take(about))
        elif what == "ack":
            want, early = about
            if want > acked:                                           # progress
                acked, same = want, 0
                set_timer()
            else:
                same += 1
            if method == "sack":
                known = early
            if method != "timer only" and same >= 3 and acked not in resent:
                holes = [n for n in range(acked, max(known, default=acked)) if n not in known] or [acked]
                for n in holes:                                        # three later packets got through: it is lost
                    if n not in resent:
                        resent.add(n)
                        line.data(now, n)
            fill()
        elif what == "timer" and about == timer:                       # silence: start again from the hole
            if method == "sack":
                resent.discard(acked)
                line.data(now, acked)
            else:
                next_new = acked
                fill()
            set_timer()
    return now, line.count


if __name__ == "__main__":
    print("40 packets, 50 ms there and back")
    print(f"{'':34}{'time':>8}{'sent':>8}")
    for label, window, lose, method in (
        ("one at a time", 1, set(), "sack"),
        ("window of 10", 10, set(), "sack"),
        ("window of 60", 60, set(), "sack"),
        ("one lost, only the timer helps", 10, {4}, "timer only"),
        ("one lost, repeated ACKs", 10, {4}, "acks"),
        ("one lost, with SACK", 10, {4}, "sack"),
        ("three lost, repeated ACKs", 10, {5, 7, 9}, "acks"),
        ("three lost, with SACK", 10, {5, 7, 9}, "sack"),
        ("the very last one lost", 10, {40}, "sack"),
    ):
        time, sent = transfer(40, window, lose, method)
        print(f"{label:34}{time:6.0f} ms{sent:8}")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| Slow over a long distance, no loss | The window is too small | `ss -ti` on the sender: `rwnd_limited`, while `Recv-Q` on the receiver is 0. Speed = window × 8 / round trip. Repair: a larger third number in `net.ipv4.tcp_rmem` on the receiver, twice what the line holds. If the word is `sndbuf_limited` instead, it is the *sender's* buffer: the same with `net.ipv4.tcp_wmem` there. Look also for a buffer size in the settings of the program itself |
| *Zero window* in a capture, `Recv-Q` large | The receiving program reads too slowly | Look at that program: disk, CPU, a database that it waits for. A larger buffer only delays it |
| Many retransmissions | Loss: Wi-Fi, a bad cable, a full line | `nstat -z TcpRetransSegs`, twice, then the error counters on each link (`ip -s link`). Repair the link. TCP itself is doing the right thing already |
| Pauses of 200 ms and more | Losses that only the timer repairs, mostly at the end of short answers | Gaps in the time column of [tcpdump](/networking/tools/tcpdump/), and `TcpExtTCPLossProbes` grows (the probe has repaired it) or `TcpExtTCPTimeouts` (the timer has). Repair the loss, or keep connections open, so that fewer packets are "the last one" |
| Hangs for minutes, then an error | The other side is gone, or the way to it | `ss -to`: the timer has a high number of tries. Ping the other side. In the program, set a time limit of its own |
| The network is repaired, and the connection still hangs | Its timer has doubled to a long time | Open a new connection. The old one recovers by itself when the timer runs out |
| *Dup ACK* and *Out-of-order*, but no loss | Packets take different ways and overtake each other | Usually harmless. Look for load balancing over several links |

To practise with faults that you do not know, use the five on [Slow](/networking/diagnosis/slow/#five-kinds-of-slow-five-repairs).

## The paper behind this

{% include paper.html id="saltzer-1984" %}

## Check yourself

<details class="check">
<summary>A line has 1 Gbit/s and a round trip of 200 ms. How large must the window be to fill it?</summary>
<p>1,000,000,000 × 0.2 / 8 = 25,000,000 bytes, so 25 MB must be on the way at any time. This is called the bandwidth-delay product. With the old limit of 64 KB you would get 2.6 Mbit/s.</p>
</details>

<details class="check">
<summary>The receiver says "I want 5000" and then again "I want 5000", three times. Did packets get through?</summary>
<p>Yes. Every ACK is caused by a packet that has arrived. Three packets after the hole have got through. If nothing at all were arriving, there would be silence.</p>
</details>

<details class="check">
<summary>In a capture, the server's packets carry "win 0" for ten seconds. Your colleague wants to exchange the switch. What do you say?</summary>
<p>The server is saying that its buffer is full. Its network works, or the message would not have arrived. The program on the server is not reading. Look at its disk, its CPU, or whether it is waiting for a database.</p>
</details>

<details class="check">
<summary>Why can the loss of the last packet take much longer to repair than one in the middle?</summary>
<p>Nothing comes after it, so there are no repeated ACKs. Only the timer notices, and it waits at least 200 ms. That is why short web requests suffer so much from losses: every packet is near the end.</p>
</details>
