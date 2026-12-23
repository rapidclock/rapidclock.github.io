---
title: "Congestion"
description: Nobody tells you how fast you may send. You have to find out, together with a thousand strangers on the same cable. And find out why a full line makes everything slow, even with nothing lost.
level: Intermediate
time: 30 min
prereqs:
  - /networking/transport/tcp-reliability/
next:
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

Every method for finding the right speed listens for one of the two signals: loss, or a longer trip.

### Step 2: Start low, double

The sender keeps a number for itself, the **congestion window**, cwnd: how many packets may be on their way. (The receiver's window from the last page applies as well. The smaller one counts.)

It starts with about 10. For each round trip without a loss, it doubles: 10, 20, 40, 80. This is called **slow start**, although it is fast. After ten round trips it would be at 10,000 packets.

This matters more than you may think. A web page of 100 KB needs about 70 packets. That is three or four round trips, however fast your line may be. For short transfers, distance matters, and not bandwidth.

### Step 3: Something is lost: halve

A loss means that the queue was full, so it was too much. The sender **halves** its window. From there it goes up slowly, by one packet per round trip, until the next loss. The curve looks like the teeth of a saw.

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
- **"Packets get lost because something is broken."** Every TCP download causes losses on purpose. That is how it finds its speed.

## Try it yourself

{% include viz.html type="tcp-cwnd" title="Finding the right speed" %}

1. Choose **always 10** and look at how much of the cable is used. Then **always 120**, and look at the losses.
2. Choose **until something is lost** with a sensible queue. Find the slow start, the halving and the slow climb.
3. Now make the queue far too big. Look at the right-hand picture: what does your video call feel?
4. The same queue, with the sender **until it takes longer**.

## See it for real

The line to the lab's office is limited to 4 Mbit/s, with a queue for 400 packets (`break slow-line`). A ping runs twice per second. After two seconds a download starts:

```text
laptop$ ping -i 0.5 -c 24 192.0.2.80
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=59.4 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=24.9 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=23.8 ms
64 bytes from 192.0.2.80: icmp_seq=4 ttl=61 time=25.9 ms
64 bytes from 192.0.2.80: icmp_seq=5 ttl=61 time=24.8 ms
64 bytes from 192.0.2.80: icmp_seq=6 ttl=61 time=168 ms
64 bytes from 192.0.2.80: icmp_seq=7 ttl=61 time=190 ms
64 bytes from 192.0.2.80: icmp_seq=8 ttl=61 time=216 ms
64 bytes from 192.0.2.80: icmp_seq=9 ttl=61 time=243 ms
64 bytes from 192.0.2.80: icmp_seq=10 ttl=61 time=269 ms
64 bytes from 192.0.2.80: icmp_seq=11 ttl=61 time=290 ms
64 bytes from 192.0.2.80: icmp_seq=12 ttl=61 time=313 ms
64 bytes from 192.0.2.80: icmp_seq=13 ttl=61 time=343 ms
64 bytes from 192.0.2.80: icmp_seq=14 ttl=61 time=369 ms
64 bytes from 192.0.2.80: icmp_seq=15 ttl=61 time=387 ms
64 bytes from 192.0.2.80: icmp_seq=16 ttl=61 time=419 ms
64 bytes from 192.0.2.80: icmp_seq=17 ttl=61 time=443 ms
64 bytes from 192.0.2.80: icmp_seq=18 ttl=61 time=470 ms
64 bytes from 192.0.2.80: icmp_seq=19 ttl=61 time=494 ms
64 bytes from 192.0.2.80: icmp_seq=20 ttl=61 time=537 ms
64 bytes from 192.0.2.80: icmp_seq=21 ttl=61 time=606 ms
64 bytes from 192.0.2.80: icmp_seq=22 ttl=61 time=677 ms
64 bytes from 192.0.2.80: icmp_seq=23 ttl=61 time=763 ms
64 bytes from 192.0.2.80: icmp_seq=24 ttl=61 time=549 ms
```

**From 25 ms to 763 ms, and not one packet lost.** That is bufferbloat. Meanwhile, the server's side of the download shows how the window grows:

```text
web$ ss -tni 'sport = :5201'        (every second or so, two of its values)
rtt:168.494   cwnd:60
rtt:232.901   cwnd:81
rtt:303.269   cwnd:106
rtt:373.902   cwnd:130
rtt:432.098   cwnd:151
rtt:490.188   cwnd:176
rtt:616.119   cwnd:243
```

At a round trip of 25 ms and 4 Mbit/s, about 9 packets would fill this cable. CUBIC has 243 on the way. The other 230 stand in the queue, and the ping has to wait behind them.

Now the same with BBR:

```text
laptop$ ping -i 0.5 -c 24 192.0.2.80
64 bytes from 192.0.2.80: icmp_seq=5 ttl=61 time=29.1 ms
64 bytes from 192.0.2.80: icmp_seq=6 ttl=61 time=25.1 ms
64 bytes from 192.0.2.80: icmp_seq=7 ttl=61 time=84.0 ms
64 bytes from 192.0.2.80: icmp_seq=8 ttl=61 time=91.8 ms
64 bytes from 192.0.2.80: icmp_seq=9 ttl=61 time=91.9 ms
64 bytes from 192.0.2.80: icmp_seq=10 ttl=61 time=90.0 ms
64 bytes from 192.0.2.80: icmp_seq=11 ttl=61 time=75.0 ms
64 bytes from 192.0.2.80: icmp_seq=12 ttl=61 time=73.2 ms
64 bytes from 192.0.2.80: icmp_seq=13 ttl=61 time=81.2 ms
...
--- 192.0.2.80 ping statistics ---
24 packets transmitted, 24 received, 0% packet loss, time 11547ms
rtt min/avg/max/mdev = 24.337/64.377/92.716/26.071 ms
```

And the speed of the two downloads:

```text
CUBIC  [  5]   0.00-8.00   sec  3.62 MBytes  3.80 Mbits/sec                  receiver
BBR    [  5]   0.00-8.00   sec  3.62 MBytes  3.80 Mbits/sec                  receiver
```

The same speed, to the last digit. One made everybody else wait for three quarters of a second, and the other did not.

Do this at home: start a large upload, and ping something at the same time. It is the most useful test of a home connection that there is.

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
        if self.fast and queued < 1:
            self.window *= 2
        elif queued > 3 or lost:
            self.window, self.fast = max(2, int(self.window - queued + 2)), False
        else:
            self.window, self.fast = self.window + (queued < 2), False
```

`best` is the shortest trip ever seen, so one without a queue. If the trip takes twice as long now, half of the packets on the way must be waiting somewhere.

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

### Check it

```text
the first rounds, with a queue of 20: [1, 2, 4, 8, 16, 32, 64, 32, 33, 34, 35, 36, 37, 38, 39, 40]
50 ms there and back, 40 packets fit on the cable

 queue  sender                  used  worst trip   lost
     2  fixed window of 10       25%       50 ms      0
     2  fixed window of 500     100%       52 ms  91600
     2  Reno                     78%       52 ms     30
     2  by delay                 98%       52 ms    232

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

1. Write CUBIC's curve: after a loss at window `m`, use `m + 0.4 * (t - k)**3` with `k = (m * 0.3 / 0.4) ** (1/3)`. How fast is it back at `m`?
2. Let a Reno sender and a delay sender share one cable with a large queue. Who wins? You will see why the delay-based idea took 30 years to catch on.
3. Lose 1 % of all packets by accident, as Wi-Fi does. How much of the cable does Reno still use, and how much the other?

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
        if self.fast and queued < 1:
            self.window *= 2
        elif queued > 3 or lost:
            self.window, self.fast = max(2, int(self.window - queued + 2)), False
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

| What you see | Likely cause | How to check |
| --- | --- | --- |
| Everything is slow while somebody uploads | Bufferbloat | Ping during an upload, and without |
| One connection is slow, eight in parallel are fast | Loss or a small window on a long line | [iperf3](/networking/tools/iperf3/) with `-P 8` against one |
| Fast at first, then slow | A limiter that allows a short burst | iperf3 for 60 seconds, and look at each line |
| Speed goes up and down like a saw | Normal TCP with a queue that is too small | `ss -ti` once per second: `cwnd` |
| Good at night, bad in the evening | A shared line is full | Measure at both times, hop by hop with mtr |
| A long line reaches only a few Mbit/s | A little loss with CUBIC | Try BBR on the sending side |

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
<p>It is so large that it takes 880 ms to empty. At 10 Mbit/s that is 1.1 MB, about 730 packets.</p>
</details>
