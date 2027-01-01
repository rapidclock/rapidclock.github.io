---
title: "What a Network Does"
description: Why networks chop everything into packets, what a router really is, and where the milliseconds go. Learn to tell a problem of speed from a problem of distance, which decides half of all diagnoses.
level: Beginner
time: 20 min
next:
  - /networking/foundations/layers/
papers:
  - cerf-1974
---

## The problem

You press a key and a photo appears. It came from a machine 1,800 km away, over cables that it shared with thousands of strangers, and it took a third of a second.

Two computers next to each other can be joined with a cable. That does not get far. To join 1,000 computers directly to each other you would need a cable for every pair, which is 499,500 cables. The telephone network's first answer was to share cables through a switchboard: when you call someone, a path is set aside for you from end to end until you hang up. That works for speech, because people talk most of the time. It is wasteful for computers. You load a page in one second and read it for sixty, and for those sixty the reserved path carries nothing.

So the question is: **how can thousands of machines share the same few cables, when each of them needs the full speed for a moment and nothing for the next minute?**

## Building the idea

### Step 1: Chop everything into packets

The answer is to stop reserving. Cut every message into small pieces, write the destination on each piece, and send the pieces whenever the cable is free. A piece with its label is a **packet**. A full-size one is usually 1,500 bytes, so a 1 MB photo becomes 667 of them.

Packets from different people take turns on the same cable. If you are the only one sending, you get all of it. If ten people send, each gets about a tenth. If nobody sends, nothing is wasted. This is **packet switching**, and every network in this track works this way.

### Step 2: Machines in the middle pass packets on

The packets have to find their way. At each place where cables meet there is a machine that receives a packet, reads its destination, and chooses which cable it goes out on. That machine is a **router**. An ordinary computer with several cables can do the job. So can a purpose-built box. The work is the same.

A router does not know the whole journey. It knows one thing about each destination: which neighbour is the next step. Your packet to a machine 1,800 km away is handed on perhaps ten times, and each handover is called a **hop**.

It also has no memory of you. It treats every packet as if it had never seen one before. That sounds careless and is the reason why the internet survives: when a cable is cut, routers choose another direction for the next packet, and nobody has to re-establish anything.

### Step 3: Nothing is promised

A router receives packets on several cables and may have to send them all out on one. If they come in faster than they can leave, they wait in memory, in a **queue**. The queue has a size. When it is full, the next packet is thrown away.

That is not a fault. It is the design, and it is called **best effort**: the network tries, and promises nothing. A packet may be lost, delayed, duplicated, or overtaken by the one behind it. If you need better than that, the two machines at the ends have to arrange it between themselves. How they do that is the subject of [TCP](/networking/transport/tcp-connections/).

Keep this in mind, because it changes how you read trouble. One lost packet in a thousand is ordinary. One in fifty is a problem you can find.

### Step 4: Four places where time goes

How long does one packet take? There are four parts, and it pays to keep them apart.

| Part | What it is | What makes it bigger |
| --- | --- | --- |
| **Transmission** | Pushing the bits onto the cable | A bigger packet, a slower cable |
| **Propagation** | The signal travelling | Distance. A little also the material: glass is a third slower than air |
| **Queueing** | Waiting behind other packets | Other traffic |
| **Processing** | The router reading and deciding | Usually microseconds, ignore it |

Put numbers on them. Pushing 1,500 bytes (12,000 bits) onto a 50 Mbit/s line takes 12,000 / 50,000,000 seconds, which is 0.24 ms. Light in glass covers about 200,000 km a second, so 1,800 km takes 9 ms. No faster router and no thicker line makes that 9 ms smaller.

### Step 5: Bandwidth and latency are different things

**Bandwidth** is how many bits per second a cable takes. **Latency** is how long one packet needs to get there. People say "fast" for both, and that one word causes a great many wrong repairs.

Think of a road. Bandwidth is the number of lanes. Latency is how long the drive takes. Adding lanes does not make one car arrive sooner.

So ask which one a job depends on. The program below sends a 100-byte question and a 1 MB photo over the same path, then improves the path in two ways:

| Change | 100-byte question | 1 MB photo |
| --- | --- | --- |
| As it is: 50 Mbit/s, 2,200 km in all | 11.02 ms | 171.01 ms |
| Ten times the bandwidth | 11.00 ms | 27.01 ms |
| Half the distance on the slow line | 10.02 ms | 170.01 ms |

**The small question cares only about distance. The big photo cares almost only about bandwidth.** Loading a web page begins with a chain of small questions: the address, the connection, the keys, the page, and then the parts that the page needs. Each one waits for the answer to the one before. That is why a page can feel slow on a gigabit line, and why nobody fixes it by buying more bandwidth.

A **round trip** is there and back: the question and its answer. Its time is what `ping` shows, and it is written RTT.

### Step 6: Queues hide inside latency

There is a third way to be slow, and it is the one that people notice at home. Send the 1 MB photo, and right behind it a small question. The question is tiny and the distance has not changed, yet it takes 171 ms instead of 11, because it stands in the queue behind the photo.

So latency has a floor, which is distance, and on top of that a part that comes and goes with traffic. **If the time of a small packet is always high, think distance. If it jumps up and down, think queue.** You will use that rule on almost every page about slowness.

## What people get wrong

- **"The internet keeps a line open between me and the site."** None of the routers on the long way knows that you are connected. A connection is a note kept by the two machines at the ends. (Close to home there is often a third note: a router that [translates addresses](/networking/ip/nat/) keeps one, and so does many a firewall. If that one is lost, the connection is dead, and the two ends don't know it.)
- **"A faster line makes everything faster."** It makes big things faster. Small questions depend on distance and queues.
- **"All the packets take the same route."** They usually do, but nothing guarantees it. The way back is often different from the way there.
- **"A lost packet means that something is broken."** Networks drop packets on purpose when a queue is full. The amount is what matters.
- **"Mbps and MB/s are the same."** Network speeds are in bits, files are in bytes, and a byte is 8 bits. A 50 Mbit/s line moves about 6 MB a second.

## Try it yourself

Distance runs across, time runs down. Each band is a packet. Its **height** is the time to push it out, and its **slant** is the time to travel.

{% include viz.html type="link-delay" title="Where the time goes" %}

1. Press **Send** with the settings as they are. Watch the queue build at the router, because the second cable is twenty times slower.
2. Change **Second cable** to fast. The waiting disappears.
3. Set **Its length** to 1,000 km. The bands lean. Every packet takes 5 ms longer, but there is still no queue.
4. Now choose **one 100-byte question**, and compare the slow cable with the fast one at 1,000 km. The difference is almost nothing.
5. Choose **the same 12 KB in one piece** on the fast cable. The router must receive all of it before it can pass anything on, so it takes longer than eight packets do. This is the second reason to chop.

## See it for real

These come from the [practice network](/networking/foundations/the-lab/) that this track is built around. The laptop is in an office, and web is in a data centre behind two internet providers.

First a small question, to a machine in the same room and then to web. The tool is `ping`: it sends a small packet that asks "are you there?", and measures how long the answer takes. `-c 3` asks three times.

```text
laptop$ ping -c 3 192.168.10.30
PING 192.168.10.30 (192.168.10.30) 56(84) bytes of data.
64 bytes from 192.168.10.30: icmp_seq=1 ttl=64 time=8.72 ms
64 bytes from 192.168.10.30: icmp_seq=2 ttl=64 time=1.43 ms
64 bytes from 192.168.10.30: icmp_seq=3 ttl=64 time=0.734 ms

--- 192.168.10.30 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
rtt min/avg/max/mdev = 0.734/3.628/8.719/3.611 ms
```

```text
laptop$ ping -c 3 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=34.5 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=25.1 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=24.4 ms

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2008ms
rtt min/avg/max/mdev = 24.384/28.005/34.512/4.610 ms
```

Each line is one answer. `time` is the way there **and** back, `icmp_seq` numbers the questions, and `ttl` is a counter that every router on the way lowers by one: 64 from the neighbour, 61 from web, so three routers lie between. The last line gives the fastest, the average and the slowest time, and `mdev` says how far the times lie apart. The [ping page](/networking/tools/ping/) reads every part of it.

The first reply is slower in both, because the machines have to find each other's hardware addresses before they can start ([ARP](/networking/link/arp/)). After that, the neighbour answers in about a millisecond, and all of that is equipment. The far one settles at 24 ms, and nearly all of that is distance. A time that holds steady like this tells you that the path is quiet.

Now ask for something big, and look at how fast it goes. `curl` fetches a page or a file, like a browser without a window. `-s` keeps it quiet, `-o /dev/null` throws the file away, and `-w` prints what you want to know at the end, here the time and the speed:

```text
laptop$ curl -s -o /dev/null -w 'total %{time_total}s, %{speed_download} bytes/s\n' http://192.0.2.80/big.bin
total 3.547525s, 5637733 bytes/s
```

5.6 million bytes a second is 45 million bits a second. The office's line is set to 50 Mbit/s, and the rest is packet headers and the time it takes to get up to speed. So the download is limited by bandwidth, and the ping by distance, on the same path at the same moment.

## Build it by hand

You will build a small calculator for any path, about 50 lines, which reproduces every number in Steps 5 and 6. It models three things only: pushing, travelling and waiting.

### Build 1: A cable

```python
def ms(seconds: float) -> str:
    return f"{seconds * 1000:7.2f} ms"


class Cable:
    def __init__(self, name: str, mbit: float, km: float) -> None:
        self.name = name
        self.bits_per_second = mbit * 1_000_000
        self.travel = km / 200_000        # light in glass: 200,000 km a second
        self.free_at = 0.0                # when the sender can start on the next packet

    def push(self, size: int) -> float:
        return size * 8 / self.bits_per_second
```

A cable has a speed and a length. `push` is transmission time and depends on the size. `travel` is propagation and does not. `free_at` is all it takes to model a queue: the moment at which the sender has finished with the packet before.

### Build 2: Carry packets along a path

```python
def deliver(sizes: list[int], path: list[Cable]) -> tuple[float, float]:
    """Send packets down a path. Return when the last one lands, and its queueing."""
    for cable in path:
        cable.free_at = 0.0
    finished = waited = 0.0
    for size in sizes:
        now = waited = 0.0
        for cable in path:
            start = max(now, cable.free_at)      # wait for the packet in front
            waited += start - now
            cable.free_at = start + cable.push(size)
            now = cable.free_at + cable.travel   # the last bit reaches the far end
        finished = now
    return finished, waited
```

The two important lines are `start = max(now, cable.free_at)`, which is the queue, and `now = cable.free_at + cable.travel`, which is the rule that a router has the packet only when the last bit has landed. That rule is called **store and forward**. A router has two reasons for it. It can tell a damaged packet from a good one only when the check sum at the packet's end has arrived. And if the next cable is faster than the one the packet comes in on, it cannot send bits that it does not have yet. (Reading the destination is no reason, because it stands at the front. Some switches in data centres start to send as soon as they have read it, and accept that they pass on damaged packets too. That is called *cut-through*.)

### Build 3: Chop

```python
def pieces(total: int, packet: int) -> list[int]:
    full, rest = divmod(total, packet)
    return [packet] * full + ([rest] if rest else [])
```

### Build 4: Ask it questions

```python
office = Cable("office", 1000, 0.05)
access = Cable("access line", 50, 400)
backbone = Cable("backbone", 10_000, 1800)
path = [office, access, backbone]

print("one 100-byte question    ", ms(deliver([100], path)[0]))
photo = 1_000_000
print("1 MB photo, one piece    ", ms(deliver([photo], path)[0]))
print("1 MB photo, 1500 a piece ", ms(deliver(pieces(photo, 1500), path)[0]))
print()

for change, mbit, km in [("as it is", 50, 400), ("ten times the bandwidth", 500, 400), ("half the distance", 50, 200)]:
    path[1] = Cable("access line", mbit, km)
    question = deliver([100], path)[0]
    whole = deliver(pieces(photo, 1500), path)[0]
    print(f"{change:24} question {ms(question)}   photo {ms(whole)}")
print()

path[1] = access
big = pieces(photo, 1500)
alone = deliver([100], path)[0]
behind, queued = deliver(big + [100], path)
print(f"a question sent alone      {ms(alone)}")
print(f"the same one behind a photo{ms(behind)}, of which {ms(queued).strip()} in a queue")
```

### Check it

```text
one 100-byte question       11.02 ms
1 MB photo, one piece      179.80 ms
1 MB photo, 1500 a piece   171.01 ms

as it is                 question   11.02 ms   photo  171.01 ms
ten times the bandwidth  question   11.00 ms   photo   27.01 ms
half the distance        question   10.02 ms   photo  170.01 ms

a question sent alone        11.02 ms
the same one behind a photo 171.03 ms, of which 160.01 ms in a queue
```

- One piece takes longer than 667 pieces. As one piece, the whole photo has to land at each router before it moves on. In pieces, the first packet is far ahead while the last is still leaving.
- In the last line, 160 of the 171 ms are queueing. No cable changed.
- **Break it on purpose:** in `deliver`, replace `max(now, cable.free_at)` with `now`. The queue is gone, all 667 packets share the cable at the same instant, and the photo arrives in 11 ms. A model without queues makes every network look perfect.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Give each cable a queue limit in packets, drop what does not fit, and count the losses. (Send the photo's 667 packets. With room for 1,000 waiting packets none is lost, with room for 100 it loses 566, and with room for 10 it loses 656. The sender in this model hands over everything in the same instant. That is why real senders do not, and [congestion control](/networking/transport/tcp-congestion/) is the art of it.)
2. Add a second sender whose packets mix with the photo's: one packet from each sender in turn. The question now waits for only some of the photo. That is what fair queueing does. (The question is the second packet on the line, and lands after 11.27 ms where it took 171.03 ms behind the whole photo.)
3. Put in a satellite hop of 72,000 km, up and down. How does a page of 40 small questions feel, each one sent when the answer to the one before has arrived? (Radio in empty space travels at 300,000 km a second, and `Cable` has the speed of glass built in. With the right speed, one question takes 251.03 ms one way, and the 40 questions and answers take 20.1 s. With the speed of glass you get 371.03 ms and 29.7 s, which is wrong by half.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
def deliver_limited(sizes: list[int], path: list[Cable],
                    room: int) -> tuple[float, int]:
    """1. Like deliver, but a cable keeps at most `room` packets waiting."""
    starts: list[list[float]] = [[] for _ in path]
    for cable in path:
        cable.free_at = 0.0
    finished, lost = 0.0, 0
    for size in sizes:
        now = 0.0
        for cable, begun in zip(path, starts):
            waiting = sum(1 for start in begun if start > now)
            if waiting >= room:
                lost += 1
                break
            start = max(now, cable.free_at)
            begun.append(start)
            cable.free_at = start + cable.push(size)
            now = cable.free_at + cable.travel
        else:
            finished = now
    return finished, lost


def taking_turns(first: list[int], second: list[int]) -> list[tuple[str, int]]:
    """2. One packet from each sender in turn, as long as both have some."""
    order = []
    for i in range(max(len(first), len(second))):
        order += [("first", size) for size in first[i:i + 1]]
        order += [("second", size) for size in second[i:i + 1]]
    return order


class Radio(Cable):
    """3. A link through empty space: 300,000 km a second, not 200,000."""

    def __init__(self, name: str, mbit: float, km: float) -> None:
        super().__init__(name, mbit, km)
        self.travel = km / 300_000


if __name__ == "__main__":
    office = Cable("office", 1000, 0.05)
    access = Cable("access line", 50, 400)
    backbone = Cable("backbone", 10_000, 1800)
    path = [office, access, backbone]
    photo = pieces(1_000_000, 1500)

    for room in (1000, 100, 10):
        finished, lost = deliver_limited(photo, path, room)
        print(f"room for {room:4} waiting packets:",
              f"{lost:3} of {len(photo)} lost")

    order = taking_turns(photo, [100])
    place = order.index(("second", 100))
    arrives = deliver([size for _, size in order[:place + 1]], path)[0]
    print(f"the question is packet {place + 1} on the line",
          f"and lands after {ms(arrives).strip()}")

    for name, hop in [("as glass", Cable("satellite", 50, 72_000)),
                      ("as radio", Radio("satellite", 50, 72_000))]:
        one_way = deliver([100], path + [hop])[0]
        print(f"satellite {name}: one question {ms(one_way).strip()} one way,",
              f"40 questions and answers in turn {40 * 2 * one_way:.1f} s")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
send(packets, path):
  for each packet, in order:
    now = 0
    for each cable on the path:
      start = later of (now, cable is free)
      cable is free at start + size / speed
      now = cable is free + distance / signal speed
  return now for the last packet
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
def ms(seconds: float) -> str:
    return f"{seconds * 1000:7.2f} ms"


class Cable:
    def __init__(self, name: str, mbit: float, km: float) -> None:
        self.name = name
        self.bits_per_second = mbit * 1_000_000
        self.travel = km / 200_000        # light in glass: 200,000 km a second
        self.free_at = 0.0                # when the sender can start on the next packet

    def push(self, size: int) -> float:
        return size * 8 / self.bits_per_second


def deliver(sizes: list[int], path: list[Cable]) -> tuple[float, float]:
    """Send packets down a path. Return when the last one lands, and its queueing."""
    for cable in path:
        cable.free_at = 0.0
    finished = waited = 0.0
    for size in sizes:
        now = waited = 0.0
        for cable in path:
            start = max(now, cable.free_at)      # wait for the packet in front
            waited += start - now
            cable.free_at = start + cable.push(size)
            now = cable.free_at + cable.travel   # the last bit reaches the far end
        finished = now
    return finished, waited


def pieces(total: int, packet: int) -> list[int]:
    full, rest = divmod(total, packet)
    return [packet] * full + ([rest] if rest else [])


if __name__ == "__main__":
    office = Cable("office", 1000, 0.05)
    access = Cable("access line", 50, 400)
    backbone = Cable("backbone", 10_000, 1800)
    path = [office, access, backbone]

    print("one 100-byte question    ", ms(deliver([100], path)[0]))
    photo = 1_000_000
    print("1 MB photo, one piece    ", ms(deliver([photo], path)[0]))
    print("1 MB photo, 1500 a piece ", ms(deliver(pieces(photo, 1500), path)[0]))
    print()

    for change, mbit, km in [("as it is", 50, 400), ("ten times the bandwidth", 500, 400), ("half the distance", 50, 200)]:
        path[1] = Cable("access line", mbit, km)
        question = deliver([100], path)[0]
        whole = deliver(pieces(photo, 1500), path)[0]
        print(f"{change:24} question {ms(question)}   photo {ms(whole)}")
    print()

    path[1] = access
    big = pieces(photo, 1500)
    alone = deliver([100], path)[0]
    behind, queued = deliver(big + [100], path)
    print(f"a question sent alone      {ms(alone)}")
    print(f"the same one behind a photo{ms(behind)}, of which {ms(queued).strip()} in a queue")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| Small things are slow, always by the same amount | Distance, or a detour | [ping](/networking/tools/ping/) for the time, [traceroute](/networking/tools/traceroute/) for where it is added |
| Small things are slow only when someone downloads | A queue on the slowest line | ping while the line is busy, and again when it is idle |
| Big things are slow, small ones are fine | Bandwidth, or packet loss | [iperf3](/networking/tools/iperf3/) between two machines you control |
| Everything stops for a moment, now and then | Loss, and waiting for a repeat | A long ping, or [mtr](/networking/tools/traceroute/) |

## The paper behind this

{% include paper.html id="cerf-1974" %}

## Check yourself

<details class="check">
<summary>A team moves its database from the same building to one 2,000 km away, over a much faster line. Pages now take four seconds. What happened?</summary>
<p>Each query is a small question, so its time is distance: about 20 ms for the round trip in glass, probably more. A page that makes 200 queries one after another now spends 4 seconds travelling. The faster line does not matter. The fix is fewer round trips, or moving the program next to the database.</p>
</details>

<details class="check">
<summary>A 12 Mbit/s line sends 1,500-byte packets. How long does one take to push out, and how long does the 50th wait if all 50 arrive at once?</summary>
<p>12,000 bits at 12,000,000 bits a second is 1 ms. The 50th waits for 49 others, so 49 ms. Whoever comes to this line next waits behind all 50, whatever the question and however short the way.</p>
</details>

<details class="check">
<summary>Ping to a server is 80 ms at 3 in the morning, and swings between 80 and 400 ms at 8 in the evening. What are the two parts?</summary>
<p>80 ms is the floor: distance and equipment. The rest, up to 320 ms, is queueing on some line that is full in the evening. More bandwidth on that line would remove the 320, and nothing would remove the 80 except being closer.</p>
</details>

<details class="check">
<summary>Why does a router have to receive a whole packet before sending it on, and what would go wrong with very large packets?</summary>
<p>It can tell a damaged packet from a good one only when the check sum at the end has arrived, and it cannot send bits that it does not have yet when the next cable is faster. With very large packets, that wait is repeated in full at every hop, and one person's packet would block everybody else's for a long time.</p>
</details>
