---
title: "Congestion"
description: Nobody tells you how fast you may send. You have to find out, together with a thousand strangers on the same cable. And find out why a full line makes everything slow, even with nothing lost.
level: Intermediate
time: 45 min
prereqs:
  - /networking/transport/tcp-reliability/
next:
  - /networking/transport/reusing-connections/
  - /networking/transport/quic/
  - /networking/diagnosis/slow/
papers:
  - jacobson-1988
  - cardwell-2016
---

## The problem

Your computer has a gigabit card. The server has ten. Somewhere between them is a cable that carries 4 Mbit/s for you, and in the next second perhaps only 2, since a neighbour has started a film. Nobody can tell you how much it is. The routers do not say, and they do not know you.

If you send too little, the line stands empty. If you send too much, packets are thrown away, for you and for all others. In October 1986, this really happened. The link between two sites in Berkeley, 400 yards apart, fell from 32,000 bits per second to 40. Everyone was busy sending again what had been lost, and this caused more losses. **How do you find the right speed, when nobody tells you and it changes all the time?**

## Building the idea

### Step 1: What the narrow place does

In front of each narrow cable is a router with a **queue**. When packets come in faster than they can leave, they wait there. The queue takes up short bursts. That is its purpose.

But it has an end. When it is full, whatever comes next is thrown away. So from the sender's side, sending more has three stages:

1. Below the capacity: more arrives, and the trip takes as long as before.
2. Above it: *no* more arrives, but the queue grows, and **the trip takes longer**.
3. The queue is full: packets are lost.

Nearly every method for finding the right speed listens for one of these two signals: loss, or a longer trip. (There is a third one. If both sides have agreed to it, a router can put a mark on a packet instead of throwing it away. This is called ECN.)

### Step 2: Start low, double

The sender keeps a number for itself, the **congestion window**, cwnd: how many packets may be on their way. (The receiver's window from the last page applies as well. The smaller one counts.)

It starts with about 10. For each round trip without a loss, it doubles: 10, 20, 40, 80. This is called **slow start**, although it is fast. After ten round trips it would be at 10,000 packets.

This matters more than you may think. A web page of 100 KB needs about 70 packets. That is three or four round trips, however fast your line may be. For short transfers, distance matters, and not bandwidth.

### Step 3: Something is lost: halve

A loss means that the queue was full, so it was too much. The sender **halves** its window. From there it goes up slowly, by one packet per round trip, until the next loss. The curve looks like the teeth of a saw.

And if no answer comes back at all, not even one that says "something is missing"? Then the [timer](/networking/transport/tcp-reliability/) ends the wait, and the sender assumes the worst. It begins again with a window of 1.

Why grow slowly and fall fast? Because of the others. Two senders share a cable. One has 50 packets on the way and the other 2. Both grow by one per round: the difference stays. Then something is lost, and both halve: the difference is halved too. After some such rounds, both have the same. **Without ever speaking to each other, they share fairly.** This was Van Jacobson's idea in 1988, and it saved the internet.

### Step 4: Faster on long lines

One packet per round trip is slow when the line is long and wide. After a loss at 10 Gbit/s and 100 ms, it would take more than an hour to get back to full speed.

So nearly all systems today use **CUBIC**. It remembers at which window the last loss happened, goes back up quickly, becomes careful near that point, and then explores further. The idea is the same: grow until something is lost.

### Step 5: The queue that is too big

Memory became cheap, and makers built huge queues into routers and modems. "Then nothing gets lost." It sounds good, and it is a mistake.

A method that waits for losses fills the queue *until it is full*, whatever its size. If the queue takes a second to empty, every packet waits for a second. Your download runs at full speed. But your video call, your game and every click have to stand in the same queue. This is called **bufferbloat**.

So you notice it like this: **as long as someone is uploading or downloading, everything else feels terribly slow. The speed test is excellent.**

There are two cures. The router can manage its queue more cleverly: let the packets of different conversations take turns, and drop something early if the wait becomes too long (*fq_codel*, *CAKE*). Or you limit the traffic a little below the speed of the line, so that the queue forms in *your* router, where you are in control.

### Step 6: Do not wait for the loss

One can also listen for the other signal. **BBR**, from Google, measures two things all the time: how much gets through at most, and how short the trip is at best. From these it calculates how much fits on the line, and sends just that. The queue stays nearly empty, and an accidental loss on Wi-Fi does not make it halve its speed.

It is not perfect. When BBR and CUBIC share a cable, they do not always share it fairly.

## What people get wrong

- **"We have 1 Gbit/s, so the file must come at 1 Gbit/s."** On a long line with a little loss, a single connection often reaches only a fraction of it. Several in parallel reach more.
- **"No packets are lost, so the network is fine."** Look at the round-trip time under load. With a queue that is too large, nothing is lost and everything waits.
- **"A bigger buffer is always better."** Beyond one round trip's worth it only adds waiting.
- **"Low ping means a good line."** Measure it *while* the line is busy. Without load, every line looks good.
- **"Packets get lost because something is broken."** CUBIC sends more and more until something is lost. So a long download causes losses on purpose, and that is how it finds its speed.

## Try it yourself

{% include viz.html type="tcp-cwnd" title="Finding the right speed" %}

1. Choose **always 10** and look at how much of the cable is used. Then **always 120**, and look at the losses.
2. Choose **until something is lost** with a sensible queue. Find the slow start, the halving and the slow climb.
3. Now make the queue far too big. Look at the right-hand picture: what does your video call feel?
4. The same queue, with the sender **until it takes longer**.

## See it for real

### A full queue, and what the others feel

Make the line to [the lab's](/networking/foundations/the-lab/) office slow. It carries 4 Mbit/s now, and in front of it is a queue for 400 packets:

```text
$ sudo ./netlab.sh break slow-line
The access line is down to 4 Mbit/s with a deep queue in front of it.
isp1$ tc qdisc show dev eth0
qdisc netem 804b: root refcnt 5 limit 400 delay 2ms rate 4Mbit
```

Now use three windows. In the first one, a server for speed tests runs on web. In the second one, the laptop pings web twice per second. Two seconds later, a download starts in the third one:

```text
web$ iperf3 -s
laptop$ ping -i 0.5 -c 24 192.0.2.80
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=24.9 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=24.6 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=24.7 ms
64 bytes from 192.0.2.80: icmp_seq=4 ttl=61 time=26.5 ms
64 bytes from 192.0.2.80: icmp_seq=5 ttl=61 time=24.1 ms
64 bytes from 192.0.2.80: icmp_seq=6 ttl=61 time=175 ms
64 bytes from 192.0.2.80: icmp_seq=7 ttl=61 time=202 ms
64 bytes from 192.0.2.80: icmp_seq=8 ttl=61 time=224 ms
64 bytes from 192.0.2.80: icmp_seq=9 ttl=61 time=254 ms
64 bytes from 192.0.2.80: icmp_seq=10 ttl=61 time=279 ms
64 bytes from 192.0.2.80: icmp_seq=11 ttl=61 time=306 ms
64 bytes from 192.0.2.80: icmp_seq=12 ttl=61 time=329 ms
64 bytes from 192.0.2.80: icmp_seq=13 ttl=61 time=349 ms
64 bytes from 192.0.2.80: icmp_seq=14 ttl=61 time=376 ms
64 bytes from 192.0.2.80: icmp_seq=15 ttl=61 time=403 ms
64 bytes from 192.0.2.80: icmp_seq=16 ttl=61 time=426 ms
64 bytes from 192.0.2.80: icmp_seq=17 ttl=61 time=453 ms
64 bytes from 192.0.2.80: icmp_seq=18 ttl=61 time=476 ms
64 bytes from 192.0.2.80: icmp_seq=19 ttl=61 time=504 ms
64 bytes from 192.0.2.80: icmp_seq=20 ttl=61 time=556 ms
64 bytes from 192.0.2.80: icmp_seq=21 ttl=61 time=637 ms
64 bytes from 192.0.2.80: icmp_seq=22 ttl=61 time=708 ms
64 bytes from 192.0.2.80: icmp_seq=23 ttl=61 time=796 ms
64 bytes from 192.0.2.80: icmp_seq=24 ttl=61 time=408 ms

--- 192.0.2.80 ping statistics ---
24 packets transmitted, 24 received, 0% packet loss, time 11532ms
rtt min/avg/max/mdev = 24.088/332.729/796.033/216.140 ms
laptop$ iperf3 -c 192.0.2.80 -R -t 8 | tail -n 4
[  5]   0.00-8.03   sec  5.00 MBytes  5.22 Mbits/sec    0             sender
[  5]   0.00-8.00   sec  3.62 MBytes  3.80 Mbits/sec                  receiver
```

(`-R` turns the direction around, so web sends. `-t 8` means for eight seconds.) **From 25 ms to 796 ms, and not one packet lost.** That is bufferbloat. The download itself is perfect: 3.80 Mbit/s of data, plus the headers, is all that a line of 4 Mbit/s can carry.

What does the sender know? This was recorded at web in the sixth second of the download. (`ss` also shows a second, small connection, by which iperf3 agrees on the test. It is left out here.)

```text
web$ ss -tni 'sport = :5201'
State Recv-Q Send-Q        Local Address:Port         Peer Address:Port Process
ESTAB 0      1229352 [::ffff:192.0.2.80]:5201 [::ffff:203.0.113.2]:55148
	 cubic wscale:7,7 rto:634 rtt:433.117/2.239 ato:40 mss:1448 pmtu:1500 rcvmss:536 advmss:1448 cwnd:151 ssthresh:56 bytes_sent:3048040 bytes_acked:2829392 bytes_received:37 segs_out:2106 segs_in:909 data_segs_out:2105 data_segs_in:1 send 4038595bps lastsnd:4 lastrcv:5962 lastack:4 pacing_rate 4846304bps delivery_rate 3827816bps delivered:1955 busy:5947ms unacked:151 rcv_space:14480 rcv_ssthresh:64088 notsent:1010704 minrtt:24.377 snd_wnd:475264
```

`cwnd:151`: there are 151 packets on their way. At a round trip of 25 ms and 4 Mbit/s, about 8 packets would fill the cable. The other 143 stand in the queue, and the ping has to wait behind them. `rtt:433` says so as well. `cubic` is still growing, because nothing has been lost yet.

### The other signal

Now the same with BBR. The sender chooses the method, so BBR has to be in web's kernel. All machines of the lab share one kernel, which is your own:

```bash
sudo modprobe tcp_bbr
```

`-C bbr` asks for it. (The server that you started with `iperf3 -s` keeps this choice for *all later* tests. So stop it with Ctrl+C after this one, and start it again.)

```text
laptop$ ping -i 0.5 -c 24 192.0.2.80
...
64 bytes from 192.0.2.80: icmp_seq=4 ttl=61 time=24.5 ms
64 bytes from 192.0.2.80: icmp_seq=5 ttl=61 time=24.5 ms
64 bytes from 192.0.2.80: icmp_seq=6 ttl=61 time=41.1 ms
64 bytes from 192.0.2.80: icmp_seq=7 ttl=61 time=43.2 ms
64 bytes from 192.0.2.80: icmp_seq=8 ttl=61 time=44.8 ms
64 bytes from 192.0.2.80: icmp_seq=9 ttl=61 time=45.8 ms
64 bytes from 192.0.2.80: icmp_seq=10 ttl=61 time=52.7 ms
64 bytes from 192.0.2.80: icmp_seq=11 ttl=61 time=50.7 ms
...
64 bytes from 192.0.2.80: icmp_seq=20 ttl=61 time=49.7 ms
64 bytes from 192.0.2.80: icmp_seq=21 ttl=61 time=50.4 ms
64 bytes from 192.0.2.80: icmp_seq=22 ttl=61 time=24.7 ms
64 bytes from 192.0.2.80: icmp_seq=23 ttl=61 time=24.5 ms
...
--- 192.0.2.80 ping statistics ---
24 packets transmitted, 24 received, 0% packet loss, time 11535ms
rtt min/avg/max/mdev = 24.292/39.684/52.745/11.001 ms
laptop$ iperf3 -c 192.0.2.80 -R -t 8 -C bbr | tail -n 4
[  5]   0.00-8.03   sec  3.88 MBytes  4.05 Mbits/sec    0             sender
[  5]   0.00-8.00   sec  3.62 MBytes  3.80 Mbits/sec                  receiver
web$ ss -tni 'sport = :5201'
State Recv-Q Send-Q       Local Address:Port         Peer Address:Port Process
ESTAB 0      353312 [::ffff:192.0.2.80]:5201 [::ffff:203.0.113.2]:57122
	 bbr wscale:7,7 rto:251 rtt:50.104/3.146 ato:40 mss:1448 pmtu:1500 rcvmss:536 advmss:1448 cwnd:28 ssthresh:16 bytes_sent:2856904 bytes_acked:2833736 bytes_received:37 segs_out:1974 segs_in:981 data_segs_out:1973 data_segs_in:1 bbr:(bw:3881072bps,mrtt:24.526,pacing_gain:1,cwnd_gain:2) send 6473575bps lastsnd:1 lastrcv:5963 lastack:1 pacing_rate 3842264bps delivery_rate 3800384bps delivered:1958 busy:5954ms unacked:16 rcv_space:14480 rcv_ssthresh:64088 notsent:330144 minrtt:24.526 snd_wnd:219776
```

The same speed, to the last digit. One made everybody else wait for three quarters of a second, and with the other it is 28 ms more than on an empty line. BBR has 16 packets on their way (`unacked:16`) and would allow itself 28 (`cwnd:28`), where CUBIC had 151. It has measured `bw:3881072bps` and `mrtt:24.526`, the two numbers of Step 6, and knows from them what fits.

On a server of your own, `sudo sysctl net.ipv4.tcp_congestion_control=bbr` chooses it for all new connections, until the next start. To keep it, write the same words without `sudo sysctl` into a file in `/etc/sysctl.d/`.

### Two cures that do not need the sender

Mostly you cannot change the sender, because it belongs to somebody else. But you may own one end of the slow line.

**Cure 1: a better queue at the slow line itself.** The old queue lets everybody stand in one row. `cake` has a row for each conversation, and serves them in turn. The first provider's router is where the narrow place is:

```text
isp1$ tc qdisc replace dev eth0 root cake bandwidth 4mbit
laptop$ ping -i 0.5 -c 24 192.0.2.80
...
64 bytes from 192.0.2.80: icmp_seq=4 ttl=61 time=22.5 ms
64 bytes from 192.0.2.80: icmp_seq=5 ttl=61 time=30.6 ms
64 bytes from 192.0.2.80: icmp_seq=6 ttl=61 time=24.3 ms
64 bytes from 192.0.2.80: icmp_seq=7 ttl=61 time=22.8 ms
64 bytes from 192.0.2.80: icmp_seq=8 ttl=61 time=27.7 ms
64 bytes from 192.0.2.80: icmp_seq=9 ttl=61 time=24.0 ms
64 bytes from 192.0.2.80: icmp_seq=10 ttl=61 time=22.5 ms
64 bytes from 192.0.2.80: icmp_seq=11 ttl=61 time=22.5 ms
64 bytes from 192.0.2.80: icmp_seq=12 ttl=61 time=24.1 ms
...
64 bytes from 192.0.2.80: icmp_seq=22 ttl=61 time=22.3 ms
64 bytes from 192.0.2.80: icmp_seq=23 ttl=61 time=21.9 ms
...
--- 192.0.2.80 ping statistics ---
24 packets transmitted, 24 received, 0% packet loss, time 11540ms
rtt min/avg/max/mdev = 21.815/25.963/72.200/9.933 ms
laptop$ iperf3 -c 192.0.2.80 -R -t 8 | tail -n 4
[  5]   0.00-8.03   sec  3.75 MBytes  3.92 Mbits/sec   19             sender
[  5]   0.00-8.00   sec  3.62 MBytes  3.80 Mbits/sec                  receiver
isp1$ tc -s qdisc show dev eth0 | head -n 2
qdisc cake 80bf: root refcnt 5 bandwidth 4Mbit diffserv3 triple-isolate nonat nowash no-ack-filter split-gso rtt 100ms raw overhead 0
 Sent 4040059 bytes 2706 pkt (dropped 19, overlimits 6913 requeues 0)
```

The download is as fast as before, and the ping does not notice it any more, apart from a moment at the start. The price is in the last line: `dropped 19`. `cake` has thrown away 19 packets of the *download*, early and on purpose. This tells CUBIC in time that it is enough.

**Cure 2: a queue of your own, behind the bad one.** At home, the narrow place is usually in the modem or at the provider, where you can change nothing. So let the slow line be as bad as at the beginning (`sudo ./netlab.sh fix`, then `break slow-line`, and start `iperf3 -s` on web again, because `fix` has ended it), and make sure that its queue never fills. The office router lets only 3.6 Mbit/s through, 90 % of the line:

```text
gw$ tc qdisc replace dev eth0 root cake bandwidth 3600kbit
laptop$ ping -i 0.5 -c 24 192.0.2.80
...
64 bytes from 192.0.2.80: icmp_seq=4 ttl=61 time=24.8 ms
64 bytes from 192.0.2.80: icmp_seq=5 ttl=61 time=25.0 ms
64 bytes from 192.0.2.80: icmp_seq=6 ttl=61 time=48.2 ms
64 bytes from 192.0.2.80: icmp_seq=7 ttl=61 time=78.7 ms
64 bytes from 192.0.2.80: icmp_seq=8 ttl=61 time=28.2 ms
64 bytes from 192.0.2.80: icmp_seq=9 ttl=61 time=28.2 ms
64 bytes from 192.0.2.80: icmp_seq=10 ttl=61 time=28.3 ms
64 bytes from 192.0.2.80: icmp_seq=11 ttl=61 time=28.4 ms
64 bytes from 192.0.2.80: icmp_seq=12 ttl=61 time=28.7 ms
...
64 bytes from 192.0.2.80: icmp_seq=22 ttl=61 time=30.4 ms
64 bytes from 192.0.2.80: icmp_seq=23 ttl=61 time=25.6 ms
...
--- 192.0.2.80 ping statistics ---
24 packets transmitted, 24 received, 0% packet loss, time 11540ms
rtt min/avg/max/mdev = 24.252/31.906/78.718/13.188 ms
laptop$ iperf3 -c 192.0.2.80 -R -t 8 | tail -n 4
[  5]   0.00-8.03   sec  3.50 MBytes  3.66 Mbits/sec   37             sender
[  5]   0.00-8.00   sec  3.12 MBytes  3.28 Mbits/sec                  receiver
```

A tenth of the speed is the price, and the waiting is gone. The queue forms in *your* router now, where you decide who goes first. But your router stands *behind* the slow line. How can it empty the queue *before* it? Through the sender: `cake` drops a few packets, web's TCP slows down, and then less arrives than the slow line can carry. That is why the limit has to be below the speed of the line, and why this cure does not help against a sender that never slows down. The [tc](/networking/tools/tc/) page has more about `cake`. (On this router, `eth0` is the cable to the office network. What arrives from the internet leaves there. The brake also slows down what the office copies from its own file server, so on a real router one uses the port to the provider for uploads, and a detour called `ifb` for downloads. The tc page has the [four lines for it](/networking/tools/tc/#level-5-the-useful-side).)

Undo it with `sudo ./netlab.sh fix`, and start `iperf3 -s` on web once more.

### A long line that loses one packet in a hundred

"We have 50 Mbit/s, and the copy to the other office crawls." Make the line long, and let it lose 1 % by accident, as a bad radio link does:

```text
gw$ tc qdisc replace dev eth0 root netem delay 80ms loss 1% limit 10000
laptop$ ping -c 3 192.0.2.80 | tail -n 1
rtt min/avg/max/mdev = 104.747/145.465/226.491/57.294 ms
```

(The round trip is 105 ms now. The first ping took twice as long, because the laptop first had to ask for the router's hardware address, and the answer came over the same slow cable.)

Then measure one connection, eight at the same time, and one with BBR:

```text
laptop$ iperf3 -c 192.0.2.80 -R -t 15 | tail -n 4
[  5]   0.00-15.11  sec  6.50 MBytes  3.61 Mbits/sec   40             sender
[  5]   0.00-15.00  sec  5.00 MBytes  2.80 Mbits/sec                  receiver
laptop$ iperf3 -c 192.0.2.80 -R -t 15 -P 8 | tail -n 4
[SUM]   0.00-15.11  sec  42.2 MBytes  23.5 Mbits/sec  245             sender
[SUM]   0.00-15.00  sec  35.8 MBytes  20.0 Mbits/sec                  receiver
laptop$ iperf3 -c 192.0.2.80 -R -t 15 -C bbr | tail -n 4
[  5]   0.00-15.11  sec  81.5 MBytes  45.2 Mbits/sec  549             sender
[  5]   0.00-15.00  sec  78.0 MBytes  43.6 Mbits/sec                  receiver
```

And the same line without loss:

```text
gw$ tc qdisc replace dev eth0 root netem delay 80ms limit 10000
laptop$ iperf3 -c 192.0.2.80 -R -t 15 | tail -n 4
[  5]   0.00-15.11  sec  82.2 MBytes  45.7 Mbits/sec    0             sender
[  5]   0.00-15.00  sec  79.6 MBytes  44.5 Mbits/sec                  receiver
```

**1 % of loss has taken 94 % of the speed: 2.8 Mbit/s instead of 44.5.** (Your number may lie anywhere between 2 and 10. In 15 seconds, much depends on *which* packets are lost.) CUBIC takes each lost packet for a full queue, brakes, and needs many of these long round trips to get going again. Eight connections reach 20 Mbit/s together, because a loss brakes only one of them. BBR reaches 43.6, because it looks at what arrives and not at what gets lost.

This is how you recognise the case: one connection is slow, several together are much faster, and `ss -ti` on the sender shows a small `cwnd` and a growing `retrans:`. The real repair is to find the place that loses packets. If you cannot (it belongs to somebody else), BBR on the sender or several connections help.

### At home

Start a large upload, and ping something at the same time. It is the most useful test of a home connection that there is.

## Build it by hand

You will build a narrow cable with a queue, and put four different senders in front of it. It is about 75 lines.

### Build 1: The narrow place

```python
class Pipe:
    """A narrow cable with a queue in front of it. One round = one trip there and back."""

    def __init__(self, per_round: int, room: int, trip: int = 50) -> None:
        self.per_round, self.room, self.trip = per_round, room, trip

    def send(self, packets: int) -> tuple[int, int, float]:
        """Returns what got through, what was lost, and how long the round took."""
        space = self.per_round + self.room
        lost = max(0, packets - space)
        waiting = max(0, packets - lost - self.per_round)
        rtt = self.trip * (1 + waiting / self.per_round)             # the queue makes everybody wait
        return packets - lost, lost, rtt
```

The three stages from Step 1 are three lines: what is lost, what waits, and how long the trip takes.

### Build 2: A sender that does not listen

```python
class Fixed:
    def __init__(self, window: int) -> None:
        self.window = window

    def after(self, lost: int, rtt: float) -> None:
        pass
```

### Build 3: Until something breaks

```python
class Reno:
    """Double until something breaks. Then halve, and feel the way up again."""

    def __init__(self) -> None:
        self.window, self.limit = 1, 10 ** 9

    def after(self, lost: int, rtt: float) -> None:
        if lost:
            self.limit = self.window = max(2, self.window // 2)
        elif self.window < self.limit:
            self.window = min(self.window * 2, self.limit)
        else:
            self.window += 1
```

It is named Reno, after the version of Unix in which it appeared. These eight lines ran the internet for almost twenty years.

### Build 4: Until it takes longer

```python
class ByDelay:
    """Do not wait for losses. A growing round trip already says that a queue is filling."""

    def __init__(self) -> None:
        self.window, self.best, self.fast = 1, float("inf"), True

    def after(self, lost: int, rtt: float) -> None:
        self.best = min(self.best, rtt)
        queued = self.window * (1 - self.best / rtt)
        if self.fast and queued < 1 and not lost:
            self.window *= 2
        elif queued > 3 or lost:
            self.window, self.fast = max(2, int(self.window - lost - queued + 2)), False
        else:
            self.window, self.fast = self.window + (queued < 2), False
```

`best` is the shortest trip ever seen, so one without a queue. If the trip takes twice as long now, half of the packets on the way must be waiting somewhere. If something was lost all the same, because the last doubling was too much for a small queue, the sender takes that back as well.

### Build 5: Measure

```python
def run(pipe: Pipe, sender, rounds: int = 200) -> tuple[list[int], float, float, int]:
    seen, time, good, bad, worst = [], 0.0, 0, 0, 0.0
    for _ in range(rounds):
        seen.append(sender.window)
        through, lost, rtt = pipe.send(sender.window)
        time, good, bad, worst = time + rtt, good + through, bad + lost, max(worst, rtt)
        sender.after(lost, rtt)
    return seen, good / time * pipe.trip / pipe.per_round, worst, bad
```

### Build 6: Use it

```python
print("the first rounds, with a queue of 20:", run(Pipe(40, 20), Reno())[0][:16])
print("50 ms there and back, 40 packets fit on the cable\n")
print(f"{'queue':>6}  {'sender':22}{'used':>6}{'worst trip':>12}{'lost':>7}")
for room in (2, 40, 400):
    for name, sender in (("fixed window of 10", Fixed(10)), ("fixed window of 500", Fixed(500)), ("Reno", Reno()), ("by delay", ByDelay())):
        _, used, worst, lost = run(Pipe(40, room), sender)
        print(f"{room:6}  {name:22}{used:6.0%}{worst:9.0f} ms{lost:7}")
    print()

a, b = Reno(), Reno()
a.window, a.limit, b.window, b.limit = 50, 50, 2, 2
print("two Reno senders share one cable, one of them came first")
for r in range(301):
    if r in (0, 10, 50, 100, 300):
        print(f"  round {r:3}: {a.window:3} and {b.window:3}")
    lost = a.window + b.window > 60
    a.after(lost, 0)
    b.after(lost, 0)
```

The last part lets two Reno senders share one cable that holds 60 packets. Both hear of a loss when they send more than that together.

Put the six pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

### Check it

```text
the first rounds, with a queue of 20: [1, 2, 4, 8, 16, 32, 64, 32, 33, 34, 35, 36, 37, 38, 39, 40]
50 ms there and back, 40 packets fit on the cable

 queue  sender                  used  worst trip   lost
     2  fixed window of 10       25%       50 ms      0
     2  fixed window of 500     100%       52 ms  91600
     2  Reno                     78%       52 ms     30
     2  by delay                 98%       52 ms     22

    40  fixed window of 10       25%       50 ms      0
    40  fixed window of 500     100%      100 ms  84000
    40  Reno                     99%      100 ms     53
    40  by delay                 98%       80 ms      0

   400  fixed window of 10       25%       50 ms      0
   400  fixed window of 500     100%      550 ms  12000
   400  Reno                    100%      550 ms     73
   400  by delay                 98%       80 ms      0

two Reno senders share one cable, one of them came first
  round   0:  50 and   2
  round  10:  31 and   7
  round  50:  28 and  22
  round 100:  26 and  25
  round 300:  22 and  22
```

- A fixed window of 10 uses a quarter of the cable, whatever the queue. A fixed window of 500 loses thousands.
- With a tiny queue, Reno uses only 78 %, because after halving it falls below the capacity. That is what a queue is good for.
- With a huge queue, Reno fills it: 550 ms instead of 50.
- The two senders that began at 50 and 2 end up equal.
- **Break it on purpose:** in `Reno`, subtract 10 after a loss instead of halving. Run the fairness test again. The two never become equal, since the difference no longer shrinks.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Write CUBIC's curve. After a loss at window `m`, the sender goes down to `0.7 * m`. After `t` seconds its window is `m + 0.4 * (t - k)**3`, with `k = (m * 0.3 / 0.4) ** (1/3)`. How many rounds of 50 ms does it need to be back at `m`, and how many does Reno need? (For `m` = 10,000 it is 392 rounds against 5,000. For 1,000 it is 182 against 500. For 100, CUBIC would be *slower*, 85 against 50. So the real CUBIC behaves like Reno on small windows.)
2. Let a Reno sender and a delay sender share one cable with a queue. Who wins? (It depends on the queue. With room for 40 packets Reno gets 89 % of the cable, and with 400 it gets 99 %. The polite one makes room as soon as the queue grows, and the other one fills the room. That is why the idea of listening for delay took so long to catch on. With room for only 2 packets it is the other way round, and Reno gets 8 %: it halves after each loss, and the other one takes back only what was too much.)
3. Lose packets by accident, as Wi-Fi does. How much of the cable does Reno still use, and how much the other one? The queue has 40 places. (With 0.1 % lost, Reno uses 85 %, and with 1 % only 29 %. The delay sender stays at 99 to 100 %, because no queue grows when a packet is lost by accident. You have measured the same in the lab.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import random


class Cubic(Reno):
    """1. Remember where the last loss was. Go back up fast, slow down near
    that point, then look further. One round is `step` seconds here."""

    def __init__(self, step: float = 0.05) -> None:
        super().__init__()
        self.step, self.top, self.t = step, 0, 0.0

    def after(self, lost: int, rtt: float) -> None:
        if lost:
            self.top, self.t = self.window, 0.0
            self.limit = self.window = max(2, int(self.window * 0.7))
        elif self.window < self.limit:
            self.window = min(self.window * 2, self.limit)
        else:
            self.t += self.step
            k = (self.top * 0.3 / 0.4) ** (1 / 3)
            self.window = max(self.window,
                              int(self.top + 0.4 * (self.t - k) ** 3))


def rounds_back_to(top: int, sender) -> int:
    """How many rounds after a loss at `top` until the window is there again?"""
    sender.window, sender.limit = top, top
    sender.after(1, 0)
    count = 0
    while sender.window < top:
        sender.after(0, 0)
        count += 1
    return count


def share(pipe: Pipe, a, b, rounds: int = 2000) -> tuple[float, float]:
    """2. Two senders in one queue. Each gets its part of what gets through."""
    got = [0.0, 0.0]
    for _ in range(rounds):
        both = a.window + b.window
        through, lost, rtt = pipe.send(both)
        got[0] += through * a.window / both
        got[1] += through * b.window / both
        a.after(lost, rtt)
        b.after(lost, rtt)
    return got[0] / sum(got), got[1] / sum(got)


def run_with_accidents(pipe: Pipe, sender, chance: float,
                       rounds: int = 4000) -> float:
    """3. Each packet is lost by accident with this chance."""
    rng = random.Random(1)
    time = good = 0.0
    for _ in range(rounds):
        through, lost, rtt = pipe.send(sender.window)
        accidents = sum(rng.random() < chance for _ in range(through))
        time, good = time + rtt, good + through - accidents
        sender.after(lost + accidents, rtt)
    return good / time * pipe.trip / pipe.per_round


if __name__ == "__main__":
    for top in (100, 1000, 10000):
        print(f"1. loss at {top:6}: Reno is back after "
              f"{rounds_back_to(top, Reno()):5} rounds, "
              f"CUBIC after {rounds_back_to(top, Cubic()):4}")
    for room in (2, 40, 400):
        a, b = share(Pipe(40, room), Reno(), ByDelay())
        print(f"2. queue of {room:3}: Reno gets {a:.0%}, by delay {b:.0%}")
    for chance in (0, 0.001, 0.01):
        used = [run_with_accidents(Pipe(40, 40), s, chance)
                for s in (Reno(), ByDelay())]
        print(f"3. {chance:5.1%} lost: Reno {used[0]:.0%}, "
              f"by delay {used[1]:.0%}")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
window = 10
for each round trip:
  nothing lost, and below the last limit:  window doubles          (slow start)
  nothing lost:                            window + 1               (feel the way up)
  something lost:                          limit = window = half    (back off)
  a timeout:                               window = 1, start again

may be on the way: min(window, the receiver's room)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Pipe:
    """A narrow cable with a queue in front of it. One round = one trip there and back."""

    def __init__(self, per_round: int, room: int, trip: int = 50) -> None:
        self.per_round, self.room, self.trip = per_round, room, trip

    def send(self, packets: int) -> tuple[int, int, float]:
        """Returns what got through, what was lost, and how long the round took."""
        space = self.per_round + self.room
        lost = max(0, packets - space)
        waiting = max(0, packets - lost - self.per_round)
        rtt = self.trip * (1 + waiting / self.per_round)             # the queue makes everybody wait
        return packets - lost, lost, rtt


class Fixed:
    def __init__(self, window: int) -> None:
        self.window = window

    def after(self, lost: int, rtt: float) -> None:
        pass


class Reno:
    """Double until something breaks. Then halve, and feel the way up again."""

    def __init__(self) -> None:
        self.window, self.limit = 1, 10 ** 9

    def after(self, lost: int, rtt: float) -> None:
        if lost:
            self.limit = self.window = max(2, self.window // 2)
        elif self.window < self.limit:
            self.window = min(self.window * 2, self.limit)
        else:
            self.window += 1


class ByDelay:
    """Do not wait for losses. A growing round trip already says that a queue is filling."""

    def __init__(self) -> None:
        self.window, self.best, self.fast = 1, float("inf"), True

    def after(self, lost: int, rtt: float) -> None:
        self.best = min(self.best, rtt)
        queued = self.window * (1 - self.best / rtt)
        if self.fast and queued < 1 and not lost:
            self.window *= 2
        elif queued > 3 or lost:
            self.window, self.fast = max(2, int(self.window - lost - queued + 2)), False
        else:
            self.window, self.fast = self.window + (queued < 2), False


def run(pipe: Pipe, sender, rounds: int = 200) -> tuple[list[int], float, float, int]:
    seen, time, good, bad, worst = [], 0.0, 0, 0, 0.0
    for _ in range(rounds):
        seen.append(sender.window)
        through, lost, rtt = pipe.send(sender.window)
        time, good, bad, worst = time + rtt, good + through, bad + lost, max(worst, rtt)
        sender.after(lost, rtt)
    return seen, good / time * pipe.trip / pipe.per_round, worst, bad


if __name__ == "__main__":
    print("the first rounds, with a queue of 20:", run(Pipe(40, 20), Reno())[0][:16])
    print("50 ms there and back, 40 packets fit on the cable\n")
    print(f"{'queue':>6}  {'sender':22}{'used':>6}{'worst trip':>12}{'lost':>7}")
    for room in (2, 40, 400):
        for name, sender in (("fixed window of 10", Fixed(10)), ("fixed window of 500", Fixed(500)), ("Reno", Reno()), ("by delay", ByDelay())):
            _, used, worst, lost = run(Pipe(40, room), sender)
            print(f"{room:6}  {name:22}{used:6.0%}{worst:9.0f} ms{lost:7}")
        print()

    a, b = Reno(), Reno()
    a.window, a.limit, b.window, b.limit = 50, 50, 2, 2
    print("two Reno senders share one cable, one of them came first")
    for r in range(301):
        if r in (0, 10, 50, 100, 300):
            print(f"  round {r:3}: {a.window:3} and {b.window:3}")
        lost = a.window + b.window > 60
        a.after(lost, 0)
        b.after(lost, 0)
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| Everything is slow while somebody uploads | Bufferbloat | Ping during an upload, and without. Repair: `cake` in your own router, at about 90 % of the line's speed |
| One connection is slow, eight in parallel are fast | Loss or a small window on a long line | [iperf3](/networking/tools/iperf3/) with `-P 8` against one. Then `ss -ti` on the sender: `retrans:` grows, or `rwnd_limited` ([a window too small](/networking/transport/tcp-reliability/)) |
| Fast at first, then slow | A limiter that allows a short burst | iperf3 for 60 seconds, and look at each line. It is a rule that somebody has set: ask the provider, or look at `tc qdisc show` on your own machines |
| Speed goes up and down like a saw | Normal TCP with a queue that is too small | `ss -ti` once per second: `cwnd`. Repair: a queue for about one round trip |
| Good at night, bad in the evening | A shared line is full | Measure at both times, hop by hop with [mtr](/networking/tools/traceroute/). Only more bandwidth or less traffic helps |
| A long line reaches only a few Mbit/s | A little loss with CUBIC | iperf3 with `-C bbr`. If that is much faster, find the loss, or use BBR on the sending side |

To practise with faults that you do not know, use the five on [Slow](/networking/diagnosis/slow/#five-kinds-of-slow-five-repairs).

## The papers behind this

{% include paper.html id="jacobson-1988" %}

{% include paper.html id="cardwell-2016" %}

## Check yourself

<details class="check">
<summary>Why does TCP halve the window after a loss, and not just take a little off?</summary>
<p>A loss says that all senders together are sending more than fits. If each took off only a little, the queue would stay full. And halving takes more from the one that has more, so that the shares become equal.</p>
</details>

<details class="check">
<summary>Your family complains about the internet whenever your backup runs. The backup uploads at the full speed of the line. What do you do?</summary>
<p>The queue in the modem is filling up. Limit the backup to about 80 or 90 % of the upload speed. Or turn on smart queue management in the router, with a limit slightly below the speed of the line. More bandwidth would help only until the backup fills that too.</p>
</details>

<details class="check">
<summary>A page of 60 KB comes from a server 200 ms away. You upgrade from 50 Mbit/s to 1 Gbit/s. How much faster does it get?</summary>
<p>Hardly at all. The time goes into round trips: opening the connection, TLS, the request, and two or three rounds until the window is large enough. Put the content nearer to you, and it gets faster.</p>
</details>

<details class="check">
<summary>During a download, ping goes from 20 ms to 900 ms, with no loss. What do you know about the queue?</summary>
<p>So much is waiting in it that it takes 880 ms to empty. At 10 Mbit/s that is 1.1 MB, about 730 packets. The queue is at least that large. It may be larger, because nothing was lost, so it was never full.</p>
</details>
