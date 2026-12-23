---
title: "Reliability"
description: The network loses packets, and your file arrives complete. Follow the numbers that make it work, and learn to see from the outside when a connection is busy repairing.
level: Intermediate
time: 30 min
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

How long should the timer wait? On a local network the answer comes in 0.2 ms, and from the other side of the world in 300 ms. So TCP measures. It keeps an average of the round-trip times and of how much they vary, and waits for the average plus four times the variation.

If the timer runs out, and then runs out again, the waiting time doubles each time: 0.2 s, 0.4, 0.8, and so on. On Linux, it goes on for about 15 minutes. That is why a connection to a machine that has vanished seems to "hang".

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
3. Lose packets 3 and 5, with repeated ACKs and then with SACK. Where is the time saved?
4. Lose the last one. Why does no method help?

## See it for real

web sends 30,000 bytes to the laptop. A router on the way has been told to throw away exactly one packet, the sixth. Here is the interesting part, recorded at web:

```text
web$ tcpdump -ttttt -n -i eth0 tcp port 9100
 00:00:00.054561 IP 192.0.2.80.9100 > 203.0.113.2.56010: Flags [P.], seq 4345:5793, ack 1, win 510, length 1448
 00:00:00.054825 IP 192.0.2.80.9100 > 203.0.113.2.56010: Flags [.], seq 5793:7241, ack 1, win 510, length 1448
 00:00:00.054833 IP 192.0.2.80.9100 > 203.0.113.2.56010: Flags [P.], seq 7241:8689, ack 1, win 510, length 1448
 00:00:00.054975 IP 192.0.2.80.9100 > 203.0.113.2.56010: Flags [.], seq 8689:10137, ack 1, win 510, length 1448
 00:00:00.054984 IP 192.0.2.80.9100 > 203.0.113.2.56010: Flags [P.], seq 10137:11585, ack 1, win 510, length 1448
```

Bytes 7241 to 8688 are on their way, and will never arrive. A little later:

(The timestamps in the options are left out here, and so are web's other packets.)

```text
 00:00:00.080235 IP 203.0.113.2.56010 > 192.0.2.80.9100: Flags [.], ack 7241, win 546, options [sack 1 {8689:14481}], length 0
 00:00:00.082907 IP 192.0.2.80.9100 > 203.0.113.2.56010: Flags [.], seq 7241:8689, ack 1, win 510, length 1448
 00:00:00.103282 IP 203.0.113.2.56010 > 192.0.2.80.9100: Flags [.], ack 7241, win 569, options [sack 1 {8689:15929}], length 0
 00:00:00.104206 IP 203.0.113.2.56010 > 192.0.2.80.9100: Flags [.], ack 7241, win 569, options [sack 1 {8689:17377}], length 0
 00:00:00.105304 IP 203.0.113.2.56010 > 192.0.2.80.9100: Flags [.], ack 7241, win 569, options [sack 1 {8689:18825}], length 0
 00:00:00.105437 IP 203.0.113.2.56010 > 192.0.2.80.9100: Flags [.], ack 7241, win 569, options [sack 1 {8689:20273}], length 0
 00:00:00.107707 IP 203.0.113.2.56010 > 192.0.2.80.9100: Flags [.], ack 20273, win 547, length 0
```

Read it slowly, because it contains the whole page:

1. `ack 7241`, "I want 7241". And then `sack 1 {8689:14481}`, "but I already have 8689 to 14480".
2. Less than 3 ms later web sends `7241:8689` again. It did not even need three repetitions, since the list shows clearly that four later packets got through.
3. The next four ACKs were on their way already and still say 7241, with a growing list.
4. `ack 20273`. The hole is filled, and the number jumps over everything that had been waiting.

The whole repair took 25 ms, which is one round trip. The kernel counts it:

```text
web$ nstat -z TcpRetransSegs TcpExtTCPFastRetrans TcpExtTCPTimeouts TcpExtTCPLossProbes TcpExtTCPSackRecovery
TcpRetransSegs                  1                  0.0
TcpExtTCPSackRecovery           1                  0.0
TcpExtTCPFastRetrans            1                  0.0
TcpExtTCPTimeouts               0                  0.0
TcpExtTCPLossProbes             0                  0.0
60000
```

One retransmission, fast, and no timer. For a connection that is alive, ask `ss -ti`:

```text
laptop$ ss -tni dst 192.0.2.80
State Recv-Q Send-Q Local Address:Port  Peer Address:PortProcess
ESTAB 0      0      192.168.10.20:37114   192.0.2.80:9001
	 cubic wscale:7,7 rto:229 rtt:24.025/12.012 mss:1448 pmtu:1500 rcvmss:536 advmss:1448 cwnd:10 bytes_acked:1 segs_out:2 segs_in:1 send 4821644bps last
```

`rto:229` is the timer in milliseconds, `rtt:24.025/12.012` the average and its variation, and `cwnd:10` the window in packets. If there were losses, you would also see `retrans:`. This one line is the quickest way to answer "is it the network?".

## Build it by hand

You will build a sender and a receiver over a line that loses exactly the packets you tell it to, and measure what each method of repair is worth. It is about 90 lines.

### Build 1: A line that loses packets

```python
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

`same` counts the repetitions. The timer is just another event with a number. If it has been set again since, the old one no longer counts.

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
- **Break it on purpose:** set `timeout=40`, which is less than a round trip. The timer now runs out before any answer can arrive. One at a time, every packet is sent twice, 80 instead of 40, and it is not a millisecond faster. This is why TCP measures the round trip before it sets the timer.

### Take it further

1. Lose ACKs as well. What changes if one is lost, and what if all ACKs of one round are?
2. Give the receiver a buffer of 5 packets and a program that reads one packet every 10 ms. Send the free room with every ACK.
3. Cure the last-packet problem as Linux does: if no ACK has come after two round trips, send the last packet once more, just to provoke an answer. It is called a *tail loss probe*.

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

| What you see | Likely cause | How to check |
| --- | --- | --- |
| Slow over a long distance, no loss | The window is too small | `ss -ti`: `cwnd` or `rcv_space` × 8 / rtt gives the speed |
| *Zero window* in a capture | The receiving program reads too slowly | Look at that program: disk, CPU |
| Many retransmissions | Loss: Wi-Fi, a bad cable, a full line, wrong duplex | `nstat -az TcpRetransSegs`, then error counters on each link |
| Pauses of 200 ms and more | Losses that only the timer repairs | Gaps in the time column of [tcpdump](/networking/tools/tcpdump/) |
| Hangs for minutes, then an error | The other side is gone | Ping it, and set a time limit in the program |
| *Dup ACK* and *Out-of-order*, but no loss | Packets take different ways and overtake each other | Usually harmless. Look for load balancing over several links |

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
