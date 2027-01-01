---
title: "Cables and Network Cards"
description: What a cable can carry, how two cards agree on a speed, and what happens between the wire and your program. Read a card's counters and tell a bad cable from a busy computer.
level: Beginner
time: 25 min
prereqs:
  - /networking/foundations/the-lab/
next:
  - /networking/link/ethernet/
---

## The problem

A server is slow. It is connected at 1 Gbit/s, but copies to it crawl along at 3 MB a second, and now and then they stop for a moment. Ping looks fine. Someone suggests a bigger server. Someone else swaps the cable, and it is over in ten seconds.

Everything on the higher layers assumes that bits put in at one end come out at the other. Usually they do. When they do not, the higher layers hide it: TCP sends the lost pieces again, and all you see is "slow". **How can you tell, without walking to the machine, whether the trouble is the cable, the card, or a computer that cannot keep up?**

The answer is that the card counts everything. You only have to know which counter means what, and for that you need to know the path a packet takes from the wire to your program.

## Building the idea

### Step 1: Three kinds of cable

| | Carries bits as | Good for | Weak point |
| --- | --- | --- | --- |
| **Copper** (twisted pair) | Voltage | Up to 100 m, desks and racks | Distance, bent or badly crimped plugs |
| **Fibre** | Light | 100 m to 100 km, between buildings | A speck of dust on the end |
| **Radio** (Wi-Fi) | Radio waves | People who move | Shared with everyone nearby |

Copper is sold in categories. Cat 5e carries 1 Gbit/s over 100 m. Cat 6 carries 10 Gbit/s for about 55 m, and Cat 6a for the full 100 m. A cable of the wrong category usually still works, at a lower speed, which is why nobody notices.

Fibre is plugged into a small module that turns electricity into light, called a **transceiver** or SFP. It comes in two families, **multi-mode** for hundreds of metres and **single-mode** for kilometres, and the modules at both ends and the fibre between them have to be of the same family.

### Step 2: The two ends agree on a speed

Plug in a cable, and a small light goes on. In that second, the two cards told each other what they can do and chose the best that both know. This is **auto-negotiation**. One part of the agreement is the speed. The other is the **duplex**: full duplex means that both can talk at the same time, half duplex means that they take turns, as on a walkie-talkie. Today everything is full duplex.

Leave auto-negotiation on, on both ends. The classic fault is a person who sets one side by hand to "100, full". The other side hears no offer and can detect the speed, but not the duplex, so it plays safe and assumes half. Now one side talks whenever it likes, and the other thinks that this is a collision. Small things work. Big copies crawl. This is a **duplex mismatch**.

A bad cable shows in the same place. Gigabit needs all four pairs of wires, 100 Mbit/s needs two. **A link that comes up at 100 instead of 1000 usually has one broken wire.**

### Step 3: What the card does by itself

The network card, or **NIC**, is a small computer. It has its own chip, its own **firmware** (the program stored inside it) and its own address. For each frame it does three things before your CPU knows anything:

1. It checks for damage. Every frame ends with a check value. If the sum is wrong, the frame is dropped.
2. It checks the address. A frame that is not for this machine is dropped.
3. It writes the frame into the computer's memory, without asking the CPU. That is called **DMA**, direct memory access.

The memory it writes to is a circle of slots called a **ring buffer**, usually 256 to 4,096 of them. The card fills slots and the CPU empties them.

### Step 4: Waking the CPU

How does the CPU find out? The card sends an **interrupt**, a signal that makes the CPU stop what it is doing.

At small-packet speeds this falls apart. At 1 Gbit/s, up to 1.49 million frames can arrive in a second, one every 0.67 microseconds. Waking up costs the CPU more than that. If it were woken for each one, it would do nothing but wake up, while the ring overflows. The program below shows that: with one interrupt per packet, the CPU is 100% busy and loses 14,258 of 50,000 packets.

So the kernel cheats. On the first interrupt it turns interrupts off, empties as many slots as it can (up to 64 in one go on Linux), and turns them on again when the ring is empty. The same CPU now loses nothing and is half idle. Linux calls this **NAPI**. Every fast system does something like it.

Would a bigger ring have helped instead? The program tries that too: 512 slots lose nearly as many packets, and each packet waits ten times longer. **A bigger buffer hides a problem of speed for a moment and turns it into a problem of delay.** You will meet that sentence again.

### Step 5: The card takes over more work

Cards have learned to do chores for the CPU. These are called **offloads**. Two of them will confuse you one day:

- **Checksum offload.** The card calculates checksums. If you record traffic on the sender, you see wrong checksums, because the recording is made before the card fills them in.
- **Segmentation offload.** The kernel hands the card one piece of 64 KB, and the card cuts it into frames. A recording on the sender shows packets of 64 KB on a network whose limit is 1,500.

Neither is a fault. The wrong checksums disappear when you record at the receiver. The large packets may be there as well: a Linux receiver joins the frames of a connection together again before tcpdump sees them, which is called generic receive offload. Switch it off on that machine while you record, with `ethtool -K eth0 gro off`.

### Step 6: Four counters, four meanings

Now you can read the numbers. Each belongs to one place on the path.

| Counter | Lost where | Meaning |
| --- | --- | --- |
| **errors**, crc | In the card, before anything else | Damaged on the way: cable, plug, transceiver, or duplex |
| **missed** (or fifo, overrun) | At the ring | The computer was too slow for a moment |
| **dropped** | In the kernel | Nobody wanted it, or a queue was full |
| **carrier** | On sending | The link went away while sending |

**Errors point outwards, at the cable. Missed points inwards, at the computer.** That single distinction answers the question at the top of this page. What counts is whether the number grows. A thousand errors since last year mean nothing. Ten more while you watch mean that you have found it.

## What people get wrong

- **"The link light is on, so the cable is good."** It says that the two ends can hear each other. A cable that damages one frame in a hundred has its light on as well.
- **"Setting the speed by hand is safer than automatic."** On gigabit copper, auto-negotiation is part of the standard. Turning it off on one side is how mismatches are made.
- **"Dropped packets are the network's fault."** `missed` and most of `dropped` happen inside this computer.
- **"Wrong checksums in a recording mean corruption."** On the machine that sent them, they mean checksum offload.
- **"A 10 Gbit/s card makes the server 10 Gbit/s."** The slowest part decides, and at that speed it is often one CPU core or the disk.

## Try it yourself

{% include viz.html type="net-scene" group="card" title="Between the cable and your program" %}

1. Play **A packet comes in**. At each step ask where a packet could be lost and which counter would show it.
2. Play **A packet goes out**. Note where the 64 KB is cut up, and where tcpdump would be watching.

## See it for real

The cables in the practice network are virtual, so they have no speed and never break. This is a real Intel gigabit card, emulated in a virtual machine. `host$` is that computer itself, not a machine of the lab. `ethtool` talks to the card's driver. On your own computer, use the name that `ip -br link` shows for your card in place of `eth0`. (If your computer is a rented server or a virtual machine, its card is made of software too. It then says `Unknown!` or shows a made-up number.)

```text
host$ ethtool eth0
Settings for eth0:
	Supported ports: [ TP ]
	Supported link modes:   10baseT/Half 10baseT/Full
	                        100baseT/Half 100baseT/Full
	                        1000baseT/Full
	Supported pause frame use: Symmetric Receive-only
	Supports auto-negotiation: Yes
	Supported FEC modes: Not reported
	Advertised link modes:  10baseT/Half 10baseT/Full
	                        100baseT/Half 100baseT/Full
	                        1000baseT/Full
	Advertised pause frame use: Symmetric Receive-only
	Advertised auto-negotiation: Yes
	Advertised FEC modes: Not reported
	Link partner advertised link modes:  10baseT/Half 10baseT/Full
	                                     100baseT/Half 100baseT/Full
	                                     1000baseT/Half 1000baseT/Full
	Link partner advertised pause frame use: Symmetric
	Link partner advertised auto-negotiation: Yes
	Link partner advertised FEC modes: Not reported
	Speed: 1000Mb/s
	Duplex: Full
	Auto-negotiation: on
	Port: Twisted Pair
	PHYAD: 1
	Transceiver: internal
	MDI-X: off (auto)
	Supports Wake-on: d
	Wake-on: d
        Current message level: 0x00000007 (7)
                               drv probe link
	Link detected: yes
```

The line that matters is `Speed: 1000Mb/s`, but only next to the others. The card supports 1000, the partner advertises 1000, and 1000 is what they agreed on. If both could do 1000 and the speed said 100, you would order a new cable.

Now the fault that Step 2 warned about. Somebody sets this side by hand, and the same card reports something else. `ethtool -s` changes a card's settings, so try it only on a machine whose network you can do without for a moment:

```text
host$ ethtool -s eth0 speed 100 duplex half autoneg off
host$ ethtool eth0
Settings for eth0:
	...
	Advertised link modes:  Not reported
	Advertised pause frame use: No
	Advertised auto-negotiation: No
	...
	Speed: 100Mb/s
	Duplex: Half
	Auto-negotiation: off
	...
	Link detected: yes
```

(The lines that did not change are left out.) The link is up, and nothing in the list of interfaces looks wrong. The three lines `100Mb/s`, `Half` and `off` are the whole evidence: a gigabit card at a tenth of its speed that no longer talks to its partner about it. The repair is to hand the decision back to the two cards, on **both** ends:

```text
host$ ethtool -s eth0 autoneg on
```

The kernel writes every such change into its log, with the time in seconds since the start:

```text
host$ dmesg | grep 'Link is'
[   36.835087] e1000e 0000:00:03.0 eth0: NIC Link is Up 1000 Mbps Full Duplex, Flow Control: Rx/Tx
[   43.646340] e1000e 0000:00:03.0 eth0: NIC Link is Up 100 Mbps Half Duplex, Flow Control: None
[   48.607812] e1000e 0000:00:03.0 eth0: NIC Link is Up 1000 Mbps Full Duplex, Flow Control: Rx/Tx
```

The driver and the firmware are separate programs with separate versions, and both have faults that vendors fix. These are the first three lines of the answer:

```text
host$ ethtool -i eth0
driver: e1000e
version: 6.8.0-163-generic
firmware-version: 2.1-0
```

The ring, with its largest possible size and the size in use. The last lines, which this card does not support, are left out:

```text
host$ ethtool -g eth0
Ring parameters for eth0:
Pre-set maximums:
RX:			4096
RX Mini:		n/a
RX Jumbo:		n/a
TX:			4096
TX push buff len:	n/a
Current hardware settings:
RX:			256
RX Mini:		n/a
RX Jumbo:		n/a
TX:			256
```

And the counters. Run this twice, some seconds apart, and compare:

```text
host$ ip -s -s link show eth0
3: eth0: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc pfifo_fast state UP mode DEFAULT group default qlen 1000
    link/ether 52:54:00:12:34:56 brd ff:ff:ff:ff:ff:ff
    RX:  bytes packets errors dropped  missed   mcast
           602       6      0       0       0       2
    RX errors:  length    crc   frame    fifo overrun
                     0      0       0       0       0
    TX:  bytes packets errors dropped carrier collsns
          1056      12      0       0       0       0
    TX errors: aborted   fifo  window heartbt transns
                     0      0       0       0       2
    altname enp0s3
```

On a healthy machine the error columns stay at zero for years. The 2 under `transns` is no error. This column counts how often the link has come or gone, the start of the machine included. If it grows, look for a loose plug.

## Build it by hand

You will simulate the ring between a card and a CPU, and find out why fast systems stopped using one interrupt per packet. It is about 65 lines.

### Build 1: Traffic comes in bursts

```python
from collections import deque


def arrivals(per_burst: int, bursts: int, gap: int) -> list[int]:
    """Bursts of packets, one per microsecond, with silence in between."""
    times = []
    for b in range(bursts):
        times += [b * (per_burst + gap) + i for i in range(per_burst)]
    return times
```

The program starts with its one import: a `deque` is a list that is fast at both ends, which is what a ring needs. Real traffic is never even. Someone clicks, a hundred packets arrive back to back, and then nothing happens.

### Build 2: The card and its ring

```python
class Card:
    def __init__(self, slots: int) -> None:
        self.ring: deque[int] = deque()
        self.slots = slots
        self.received = self.missed = 0

    def packet(self, now: int) -> None:
        """The card writes a packet to memory, if a free slot is left."""
        if len(self.ring) < self.slots:
            self.ring.append(now)
            self.received += 1
        else:
            self.missed += 1                  # no slot: the packet is gone
```

If no slot is free, there is nowhere to put the packet, and nobody is told. The `missed` counter is the only trace.

### Build 3: The CPU

```python
def run(times: list[int], slots: int, wake: float, each: float, batch: int) -> dict[str, float]:
    """The CPU is woken (cost `wake`), handles up to `batch` packets (cost `each`), sleeps."""
    card, due = Card(slots), deque(times)
    clock, wakes, busy, delay = 0.0, 0, 0.0, 0.0
    while due or card.ring:
        while due and due[0] <= clock:
            card.packet(due.popleft())
        if not card.ring:
            clock = float(due[0])             # nothing to do: sleep until a packet lands
            continue
        wakes += 1
        clock, busy = clock + wake, busy + wake
        for _ in range(batch):
            while due and due[0] <= clock:    # the card keeps writing while the CPU works
                card.packet(due.popleft())
            if not card.ring:
                break
            delay += clock - card.ring.popleft()
            clock, busy = clock + each, busy + each
    return {"received": card.received, "missed": card.missed, "wakes": wakes, "busy": busy / clock, "delay": delay / card.received}
```

`wake` is the price of being interrupted, `each` the price of one packet, and `batch` says how many it takes per interrupt. Set `batch` to 1 and you have a computer from the 1990s.

### Build 4: Compare

```python
def show(name: str, r: dict[str, float]) -> None:
    print(f"{name:34} missed {r['missed']:4}   wakes {r['wakes']:5}   CPU {r['busy']:4.0%}   wait {r['delay']:6.1f} us")


print("500 bursts of 100 packets, then 100 us of silence")
load = arrivals(100, 500, 100)
show("one interrupt per packet, 64 slots", run(load, 64, wake=2.0, each=0.8, batch=1))
show("the same with 512 slots", run(load, 512, wake=2.0, each=0.8, batch=1))
show("64 packets per wake, 64 slots", run(load, 64, wake=2.0, each=0.8, batch=64))

print("\nsize on the wire, and frames per second at 1 Gbit/s")
for size in (64, 1518):
    wire = size + 8 + 12                  # preamble before, silence after
    print(f"  {size:5} byte frame takes {wire:5} bytes: {1e9 / (wire * 8):10,.0f} a second, {wire * 8 / 1e9 * 1e6:6.2f} us each")
```

Put the four pieces into one file in this order, and it runs. The complete program below is the same, with the lines after `show` inside `if __name__ == "__main__":`.

### Check it

```text
500 bursts of 100 packets, then 100 us of silence
one interrupt per packet, 64 slots missed 14258   wakes 35742   CPU 100%   wait  139.7 us
the same with 512 slots            missed 13810   wakes 36190   CPU 100%   wait 1363.0 us
64 packets per wake, 64 slots      missed    0   wakes  5000   CPU  50%   wait    1.0 us

size on the wire, and frames per second at 1 Gbit/s
     64 byte frame takes    84 bytes:  1,488,095 a second,   0.67 us each
   1518 byte frame takes  1538 bytes:     81,274 a second,  12.30 us each
```

- The first two lines lose more than a quarter of the traffic, with the CPU at 100%. The third loses nothing at half the load. Nothing changed but the number of packets handled per interrupt.
- The last lines show why people who build network equipment speak of packets per second and not of gigabits. The same cable can bring 81,000 large frames a second or 1.5 million small ones, and each costs about the same work.
- **Break it on purpose:** set `slots` to 2 in the third run. Packets are missed again, although the CPU is half idle. The ring has to hold what arrives while the CPU is waking up.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Raise `each` to 1.2, more than a packet's share of the burst, and find the smallest ring that survives the bursts of 100 with 64 packets per wake. (20 slots. With 19, packets are missed.)
2. Add a second CPU with its own ring, and send each packet to the ring chosen by `hash(connection) % 2`. That is called receive-side scaling, and it is how one card feeds 32 cores. (Make the work heavy first, 2.5 us a packet. One CPU then misses 10,470 packets at 100% load. Let packet number `i` belong to connection `i % 8`, and two CPUs with 64 slots each receive 25,000 packets each, miss none, and are busy 64% of the time.)
3. Print the longest wait, not only the average. That is the number a game or a phone call would notice. (With one interrupt per packet and 512 slots, the longest wait is 1433.6 us. With 64 packets per wake and 64 slots it is 2.0 us.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
def smallest_ring(times: list[int], each: float) -> int:
    """1. Try one size after another until no packet is missed."""
    slots = 1
    while run(times, slots, wake=2.0, each=each, batch=64)["missed"]:
        slots += 1
    return slots


def two_rings(times: list[int], connections: int, each: float) -> list[dict]:
    """2. Each packet goes to the ring that its connection's number chooses."""
    rings: list[list[int]] = [[], []]
    for i, now in enumerate(times):
        connection = i % connections           # packet i belongs to this one
        rings[hash(connection) % 2].append(now)
    return [run(ring, 64, wake=2.0, each=each, batch=64) for ring in rings]


def longest_wait(times: list[int], slots: int, wake: float, each: float,
                 batch: int) -> float:
    """3. The same loop as run, but it remembers the worst wait."""
    card, due = Card(slots), deque(times)
    clock, longest = 0.0, 0.0
    while due or card.ring:
        while due and due[0] <= clock:
            card.packet(due.popleft())
        if not card.ring:
            clock = float(due[0])
            continue
        clock += wake
        for _ in range(batch):
            while due and due[0] <= clock:
                card.packet(due.popleft())
            if not card.ring:
                break
            longest = max(longest, clock - card.ring.popleft())
            clock += each
    return longest


if __name__ == "__main__":
    load = arrivals(100, 500, 100)
    print("1. smallest ring with 1.2 us a packet:", smallest_ring(load, 1.2))

    alone = run(load, 64, wake=2.0, each=2.5, batch=64)
    print(f"2. 2.5 us a packet, one CPU: missed {alone['missed']},",
          f"CPU {alone['busy']:.0%}")
    for number, r in enumerate(two_rings(load, 8, 2.5)):
        print(f"   CPU {number}: received {r['received']},",
              f"missed {r['missed']}, CPU {r['busy']:.0%}")

    for name, batch, slots in [("one per wake, 512 slots", 1, 512),
                               ("64 per wake, 64 slots", 64, 64)]:
        worst = longest_wait(load, slots, 2.0, 0.8, batch)
        print(f"3. {name}: longest wait {worst:.1f} us")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
card, for each frame:
  if a slot in the ring is free: write it there
  else: missed = missed + 1

CPU, when interrupted:
  turn interrupts off
  repeat up to 64 times, while the ring is not empty:
    take a packet and handle it
  if the ring is empty: turn interrupts on
  else: come straight back
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


def arrivals(per_burst: int, bursts: int, gap: int) -> list[int]:
    """Bursts of packets, one per microsecond, with silence in between."""
    times = []
    for b in range(bursts):
        times += [b * (per_burst + gap) + i for i in range(per_burst)]
    return times


class Card:
    def __init__(self, slots: int) -> None:
        self.ring: deque[int] = deque()
        self.slots = slots
        self.received = self.missed = 0

    def packet(self, now: int) -> None:
        """The card writes a packet to memory, if a free slot is left."""
        if len(self.ring) < self.slots:
            self.ring.append(now)
            self.received += 1
        else:
            self.missed += 1                  # no slot: the packet is gone


def run(times: list[int], slots: int, wake: float, each: float, batch: int) -> dict[str, float]:
    """The CPU is woken (cost `wake`), handles up to `batch` packets (cost `each`), sleeps."""
    card, due = Card(slots), deque(times)
    clock, wakes, busy, delay = 0.0, 0, 0.0, 0.0
    while due or card.ring:
        while due and due[0] <= clock:
            card.packet(due.popleft())
        if not card.ring:
            clock = float(due[0])             # nothing to do: sleep until a packet lands
            continue
        wakes += 1
        clock, busy = clock + wake, busy + wake
        for _ in range(batch):
            while due and due[0] <= clock:    # the card keeps writing while the CPU works
                card.packet(due.popleft())
            if not card.ring:
                break
            delay += clock - card.ring.popleft()
            clock, busy = clock + each, busy + each
    return {"received": card.received, "missed": card.missed, "wakes": wakes, "busy": busy / clock, "delay": delay / card.received}


def show(name: str, r: dict[str, float]) -> None:
    print(f"{name:34} missed {r['missed']:4}   wakes {r['wakes']:5}   CPU {r['busy']:4.0%}   wait {r['delay']:6.1f} us")


if __name__ == "__main__":
    print("500 bursts of 100 packets, then 100 us of silence")
    load = arrivals(100, 500, 100)
    show("one interrupt per packet, 64 slots", run(load, 64, wake=2.0, each=0.8, batch=1))
    show("the same with 512 slots", run(load, 512, wake=2.0, each=0.8, batch=1))
    show("64 packets per wake, 64 slots", run(load, 64, wake=2.0, each=0.8, batch=64))

    print("\nsize on the wire, and frames per second at 1 Gbit/s")
    for size in (64, 1518):
        wire = size + 8 + 12                  # preamble before, silence after
        print(f"  {size:5} byte frame takes {wire:5} bytes: {1e9 / (wire * 8):10,.0f} a second, {wire * 8 / 1e9 * 1e6:6.2f} us each")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| No link at all | Unplugged, switch port off, wrong transceiver | `ip -br link` says `NO-CARRIER`. Try another port, then another cable |
| 100 instead of 1000 | A broken wire in the cable, or one side set by hand | [ethtool](/networking/tools/ethtool/): `Auto-negotiation: off` means set by hand, and `ethtool -s eth0 autoneg on` on both ends repairs it. Otherwise swap the cable |
| Slow, and `crc` errors grow | Cable, dirty fibre, duplex mismatch | `ip -s -s link`, twice. Check the duplex on both ends |
| Slow, `missed` grows, no errors | The computer is too slow in bursts | CPU load per core, ring size with `ethtool -g` |
| The link goes up and down | Loose plug, failing transceiver, power saving | `dmesg` shows every change with its time |

## Check yourself

<details class="check">
<summary>Copies to a server are slow. Its card shows 0 errors and 48,000 missed, and the number grows. Someone wants to replace the cable. What do you say?</summary>
<p>The cable is fine: a damaged frame would count as an error. "Missed" means that the frame arrived in good shape and the ring was full. Look at the computer: is one CPU core at 100%, is the ring at its small default, is the machine a virtual one on a crowded host?</p>
</details>

<details class="check">
<summary>A server's port was set by hand to 100/full, and the switch is on automatic. Both show a link, and large copies are terribly slow. What would you change?</summary>
<p>Set the server back to auto-negotiation. With one side fixed, the other cannot learn the duplex and may assume half, which gives a duplex mismatch: errors and collisions under load, while small traffic looks normal.</p>
</details>

<details class="check">
<summary>A colleague records traffic on the web server and shows you packets of 23,000 bytes with bad checksums. The network allows 1,500. What is going on?</summary>
<p>Nothing is wrong. The recording was made on the sender, before the card did its work. The card cuts the big piece into frames and fills in the checksums. To see what is really on the cable, record at the other end, and switch off <code>gro</code> there first. Otherwise the receiver joins the frames together again before the recording.</p>
</details>

<details class="check">
<summary>Why does making the ring eight times bigger not save the CPU that takes one interrupt per packet?</summary>
<p>Because the CPU is slower than the traffic on average, not only in bursts. Any buffer fills up when more goes in than comes out. The bigger one takes longer to fill, and then every packet waits longer before it is handled.</p>
</details>
