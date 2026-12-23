---
title: "OSPF"
description: Nobody types the routes. Every router tells all the others about its own cables, each draws the same map, and each works out the best ways for itself. Break a cable and watch it heal.
level: Intermediate
time: 30 min
prereqs:
  - /networking/ip/routing/
next:
  - /networking/ip/bgp/
---

## The problem

Your company has grown to twelve sites with a router each, and several cables between them, so that one broken cable does not cut anybody off. Each router needs about twenty lines in its table.

You type them all by hand. Then an excavator cuts a cable. There is another way around, and still nothing works, because no table says so. You drive to three sites and change them. The cable is repaired, and you drive again.

**How can the routers find the ways themselves, and find new ones when something breaks?**

## Building the idea

### Step 1: The obvious way, and its weakness

Let every router tell its neighbours what it can reach: "I get to network X at cost 5." The neighbour adds the cost of the cable and passes it on. This is called *distance vector*, and the old protocol RIP works like that.

It has a weakness. Suppose A reaches X only through B, and B's cable to X breaks. A still says: "I reach X at cost 6." B believes it, not knowing that A's way leads through B itself. So B says 7, A says 8, and they count each other up while the packets go in circles. The messages contained a result, but not the reason for it.

### Step 2: Share facts, not results

So let the routers tell each other something else. Each one describes only **what it knows for certain: its own cables**. "I am r2. I have a cable to r1 at cost 10, and one to r4 at cost 10."

Such a note is called a **link-state advertisement**, LSA. Every router gives its note to all neighbours, and they pass it on *unchanged*, until everyone has it.

Put all the notes side by side, and you have the complete map. Every router has the same one. This is the idea behind **OSPF**, Open Shortest Path First, and its relative IS-IS.

### Step 3: Passing it on without going in circles

A note is handed from neighbour to neighbour. What stops it from going round for ever? Each note carries a number. When r2 has something new to say, it raises its number by one.

The rule for everybody: *Do I have a note from this router with this number or a higher one? Then do nothing. Is it newer? Keep it, and pass it on to all others.* So each router passes each note on once. This is **flooding**.

### Step 4: Each works out its own best ways

Now comes the calculation. It is the famous one by Dijkstra, and it goes like this:

Start with yourself, at cost 0. Look at the cables from there and note what it costs to reach the neighbours. Take **the cheapest router that is not yet settled**. Nothing can undercut it, because every other way starts with something that is already more expensive. So it is settled. Look at its cables: does a way through it make something cheaper? Go on until all are settled.

For each network, keep only the first step. That goes into the routing table.

Everybody calculates alone, but from the same map. So the results fit together, and there are no loops.

### Step 5: Hello, are you there?

How does a router find its neighbours? Every 10 seconds it says hello on each cable, to the multicast group 224.0.0.5. If a neighbour says nothing for 40 seconds, it is taken for dead. If the cable goes dark, the router knows at once.

Then both ends write new notes, "I have one cable less", and send them out. Everybody updates the map and calculates again. In a small network this takes a fraction of a second.

### Step 6: What a cable costs

You choose the costs, and with them you steer the traffic. By default they follow the speed: the faster, the lower. The usual formula divides 100 Mbit/s by the speed. It is from a time when that was fast. Today it gives cost 1 for everything from 100 Mbit/s up, so a 100-gigabit cable looks no better than an old one. **Change the reference value on all routers**, or set the costs by hand.

When a company has hundreds of routers, one divides them into **areas**. Each area has its own detailed map and knows only the summary of the others. In a small network, one area, number 0, is right.

## What people get wrong

- **"OSPF takes the route with the fewest routers."** It takes the lowest sum of costs. Three fast cables can beat one slow one.
- **"It balances by load."** It knows nothing about load. A full cable costs the same as an empty one.
- **"It protects against wrong information."** Every router believes every note. Turn on authentication, and do not speak OSPF on ports where users are.
- **"If neighbours see each other, routes are exchanged."** They must also agree on area, timers, network mask and MTU. If not, they get stuck half way.
- **"We use OSPF to talk to our internet provider."** Between organisations one uses [BGP](/networking/ip/bgp/). You do not want to show each other your maps.

## Try it yourself

{% include viz.html type="ospf" title="Everyone draws the map" %}

1. Step through the first part, and watch r4's note spread. Which router receives it twice?
2. Before you go on, work out the best way from r1 to r4 with a pencil.
3. Break the cable from r2 to r4. Which routers learn of it last?
4. Break r1 to r3 instead. Which of r1's routes change, and which do not?

## See it for real

Four routers in the lab run FRR, a free routing program for Linux. The cables and costs are those of the program below. r1's neighbours:

```text
r1$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface        
2.2.2.2           1 Full/-          19.639s            3.043s 10.1.12.2       to-r2:10.1.12.1  
3.3.3.3           1 Full/-          16.628s            3.640s 10.1.13.3       to-r3:10.1.13.1  
```

`Full` means that they have the same map. Anything else for more than a few seconds is a fault.

The map itself. One note from each router, with its number (`Seq#`):

```text
r1$ vtysh -c "show ip ospf database"

Link ID         ADV Router      Age  Seq#       CkSum  Link count
1.1.1.1        1.1.1.1           18 0x80000005 0xdb7d 5
2.2.2.2        2.2.2.2           11 0x80000004 0xb2ac 4
3.3.3.3        3.3.3.3           17 0x80000004 0xc66e 4
4.4.4.4        4.4.4.4           12 0x80000005 0x7b5c 5
```

And the note of r2, or rather its first half, about the cable to r1. There are two entries for each cable, one for the neighbour and one for the addresses of the cable:

```text
r1$ vtysh -c "show ip ospf database router 2.2.2.2"
   Number of Links: 4

    Link connected to: another Router (point-to-point)
     (Link ID) Neighboring Router ID: 1.1.1.1
     (Link Data) Router Interface address: 10.1.12.2
      Number of TOS metrics: 0
       TOS 0 Metric: 10

    Link connected to: Stub Network
     (Link ID) Net: 10.1.12.0
     (Link Data) Network Mask: 255.255.255.0
      Number of TOS metrics: 0
       TOS 0 Metric: 10
```

The network behind r4 is reached through r2, at cost 30:

```text
r1$ vtysh -c "show ip route ospf"
O   10.1.12.0/24 [110/10] is directly connected, to-r2, weight 1, 00:00:23
O   10.1.13.0/24 [110/5] is directly connected, to-r3, weight 1, 00:00:23
O>* 10.1.24.0/24 [110/20] via 10.1.12.2, to-r2, weight 1, 00:00:10
O>* 10.1.34.0/24 [110/25] via 10.1.13.3, to-r3, weight 1, 00:00:15
O   10.10.1.0/24 [110/10] is directly connected, lan, weight 1, 00:00:23
O>* 10.10.4.0/24 [110/30] via 10.1.12.2, to-r2, weight 1, 00:00:00
```

Now the cable between r2 and r4 is cut, while a ping runs with five packets per second:

```text
r1$ ping -i 0.2 -c 50 10.10.4.1
--- 10.10.4.1 ping statistics ---
50 packets transmitted, 49 received, +1 errors, 2% packet loss, time 9903ms
rtt min/avg/max/mdev = 0.371/0.879/1.717/0.329 ms
```

One packet lost out of 50. Nobody has touched anything, and the traffic goes another way:

```text
r1$ traceroute -n -q 1 10.10.4.1
traceroute to 10.10.4.1 (10.10.4.1), 30 hops max, 60 byte packets
 1  10.1.13.3  2.787 ms
 2  10.10.4.1  0.283 ms
```

The hellos on the wire, and an update:

```text
r1$ tcpdump -t -n -i to-r2 proto ospf
IP 10.1.12.2 > 224.0.0.5: OSPFv2, Hello, length 48
IP 10.1.12.1 > 224.0.0.5: OSPFv2, LS-Update, length 112
```

## Build it by hand

You will build routers that describe themselves, flood their notes, and find the shortest ways. It is the network from the lab. About 75 lines.

### Build 1: A router describes itself

```python
class Router:
    def __init__(self, name: str) -> None:
        self.name = name
        self.links: dict[str, int] = {}                 # neighbour -> cost
        self.networks: dict[str, int] = {}              # network plugged in here -> cost
        self.number = 0
        self.notes: dict[str, dict] = {}                # what I know about every router

    def write_note(self) -> dict:
        self.number += 1
        return {"from": self.name, "number": self.number, "links": dict(self.links), "networks": dict(self.networks)}
```

### Build 2: Pass it on

```python
class Network:
    def __init__(self) -> None:
        self.routers: dict[str, Router] = {}
        self.messages = 0

    def link(self, a: str, b: str, cost: int) -> None:
        for x, y in ((a, b), (b, a)):
            self.routers.setdefault(x, Router(x)).links[y] = cost

    def flood(self, origin: str) -> None:
        note = self.routers[origin].write_note()
        waiting = [(origin, None)]
        self.routers[origin].notes[origin] = note
        while waiting:
            here, came_from = waiting.pop(0)
            for n in self.routers[here].links:
                if n == came_from:
                    continue
                self.messages += 1
                known = self.routers[n].notes.get(origin)
                if known is None or known["number"] < note["number"]:      # news: keep it, pass it on
                    self.routers[n].notes[origin] = note
                    waiting.append((n, here))
```

The `if` with the number is what ends it. Without it, the messages would go round for ever.

### Build 3: Shortest ways

```python
def shortest(me: Router) -> dict[str, tuple[int, str]]:
    """Dijkstra on my own copy of the map: router -> (cost, first step)."""
    best: dict[str, tuple[int, str]] = {}
    queue = [(0, me.name, "-")]
    while queue:
        cost, name, first = heapq.heappop(queue)        # the cheapest that is left
        if name in best:
            continue
        best[name] = (cost, first)
        for n, c in me.notes.get(name, {}).get("links", {}).items():
            if n not in best and name in me.notes.get(n, {}).get("links", {}):      # both sides must agree
                heapq.heappush(queue, (cost + c, n, n if name == me.name else first))
    return best
```

`heappop` always gives the cheapest that is left. The first time a router comes out of the queue, its cost is final. `first` is handed on along the way, since the first step is all that we need in the end.

The condition in the inner loop checks that both ends of a cable mention it. If r2 says that it has a cable to r4, and r4 says nothing of it, the cable is broken in one direction, and is not used.

### Build 4: The routing table

```python
def table(me: Router) -> list[str]:
    rows = {}
    for name, (cost, first) in shortest(me).items():
        for net, c in me.notes[name]["networks"].items():
            if net not in rows or cost + c < rows[net][0]:
                rows[net] = (cost + c, first)
    return [f"{net:14} cost {cost:3}  {'directly' if first == '-' else 'via ' + first}" for net, (cost, first) in sorted(rows.items())]
```

### Check it

```text
notes at r1: ['r1', 'r2', 'r3', 'r4']  messages so far: 20
10.10.1.0/24   cost  10  directly
10.10.4.0/24   cost  30  via r2

the cable between r2 and r4 breaks
10.10.1.0/24   cost  10  directly
10.10.4.0/24   cost  35  via r3
new messages: 6
```

- Cost 30 through r2, as in the lab. After the break, 35 through r3.
- Six messages were enough to tell everybody.
- **Break it on purpose:** send out only r4's new note, and leave out r2's. The result is the same, because of the rule that both must agree. Then remove that rule as well, and r1 goes on sending through r2, into the broken cable.

### Take it further

1. Write the distance-vector way from Step 1, and make it count up. Then add RIP's cure: everything above 15 means unreachable.
2. If two ways cost the same, keep both first steps. Real routers then share the traffic between them.
3. Build 20 routers with random cables, break one cable after the other, and check after each that every router's tables lead to the destination without a loop.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
every router:
  say hello on every cable; note who answers
  when my cables change:
    number = number + 1
    send my note (number, my cables, my networks) to all neighbours
  when a note arrives:
    if it is newer than the one I have from that router:
      keep it, pass it on to all others, calculate again

calculate:
  settled = {}, queue = [me at cost 0]
  while queue is not empty:
    take the cheapest; if settled already, skip; settle it
    for each of its cables that both ends mention:
      queue the neighbour at cost + cable, with the same first step
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq


class Router:
    def __init__(self, name: str) -> None:
        self.name = name
        self.links: dict[str, int] = {}                 # neighbour -> cost
        self.networks: dict[str, int] = {}              # network plugged in here -> cost
        self.number = 0
        self.notes: dict[str, dict] = {}                # what I know about every router

    def write_note(self) -> dict:
        self.number += 1
        return {"from": self.name, "number": self.number, "links": dict(self.links), "networks": dict(self.networks)}


class Network:
    def __init__(self) -> None:
        self.routers: dict[str, Router] = {}
        self.messages = 0

    def link(self, a: str, b: str, cost: int) -> None:
        for x, y in ((a, b), (b, a)):
            self.routers.setdefault(x, Router(x)).links[y] = cost

    def flood(self, origin: str) -> None:
        note = self.routers[origin].write_note()
        waiting = [(origin, None)]
        self.routers[origin].notes[origin] = note
        while waiting:
            here, came_from = waiting.pop(0)
            for n in self.routers[here].links:
                if n == came_from:
                    continue
                self.messages += 1
                known = self.routers[n].notes.get(origin)
                if known is None or known["number"] < note["number"]:      # news: keep it, pass it on
                    self.routers[n].notes[origin] = note
                    waiting.append((n, here))


def shortest(me: Router) -> dict[str, tuple[int, str]]:
    """Dijkstra on my own copy of the map: router -> (cost, first step)."""
    best: dict[str, tuple[int, str]] = {}
    queue = [(0, me.name, "-")]
    while queue:
        cost, name, first = heapq.heappop(queue)        # the cheapest that is left
        if name in best:
            continue
        best[name] = (cost, first)
        for n, c in me.notes.get(name, {}).get("links", {}).items():
            if n not in best and name in me.notes.get(n, {}).get("links", {}):      # both sides must agree
                heapq.heappush(queue, (cost + c, n, n if name == me.name else first))
    return best


def table(me: Router) -> list[str]:
    rows = {}
    for name, (cost, first) in shortest(me).items():
        for net, c in me.notes[name]["networks"].items():
            if net not in rows or cost + c < rows[net][0]:
                rows[net] = (cost + c, first)
    return [f"{net:14} cost {cost:3}  {'directly' if first == '-' else 'via ' + first}" for net, (cost, first) in sorted(rows.items())]


if __name__ == "__main__":
    net = Network()
    for a, b, cost in (("r1", "r2", 10), ("r2", "r4", 10), ("r1", "r3", 5), ("r3", "r4", 20)):
        net.link(a, b, cost)
    net.routers["r1"].networks["10.10.1.0/24"] = 10
    net.routers["r4"].networks["10.10.4.0/24"] = 10
    for name in net.routers:
        net.flood(name)
    r1 = net.routers["r1"]
    print("notes at r1:", sorted(r1.notes), " messages so far:", net.messages)
    print("\n".join(table(r1)))

    print("\nthe cable between r2 and r4 breaks")
    del net.routers["r2"].links["r4"], net.routers["r4"].links["r2"]
    before = net.messages
    net.flood("r2")
    net.flood("r4")
    print("\n".join(table(r1)))
    print("new messages:", net.messages - before)
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| No neighbour at all | Hellos do not arrive: a firewall, the wrong network mask, a different area or timers | `tcpdump proto ospf` on both sides |
| Neighbour stuck in `ExStart` or `Exchange` | The two sides have different MTUs | Compare `ip link` on both |
| Neighbour is `Full`, but a network is missing | The network is not announced | Look in the database for the note of its router |
| Traffic takes a slow cable | Costs that do not fit the speed | Add up the costs of both ways |
| Neighbours come and go | Lost hellos: a bad cable, or an overloaded router | Interface error counters, [ethtool](/networking/tools/ethtool/) |
| Two routers with the same ID | Copied configuration | Notes with changing content and rising numbers |

## Check yourself

<details class="check">
<summary>Why do routers send their raw facts to everyone instead of their finished routes?</summary>
<p>A finished route hides how it came about, so a neighbour cannot tell that it leads back through itself. With the facts, every router can check everything, and all calculate from the same map. The results then fit together.</p>
</details>

<details class="check">
<summary>The direct cable from A to B costs 100. The way over C costs 20 + 30. Someone says "OSPF is broken, it takes the detour". What do you answer?</summary>
<p>It is right: 50 is less than 100. If the direct cable should be used, its cost has to be below 50. Somebody may have forgotten to set it.</p>
</details>

<details class="check">
<summary>A router is switched off at the plug. Its neighbours are connected through a switch, so their cables stay lit. How long until the traffic moves?</summary>
<p>Up to 40 seconds with the usual settings, since only the missing hellos give it away. Then comes the update, in a moment. If that is too long, one sets faster hellos, or uses BFD, a small protocol that checks several times per second.</p>
</details>

<details class="check">
<summary>In Dijkstra's calculation, why is the cheapest router in the queue final?</summary>
<p>Any other way to it would have to pass through some router that is still in the queue. That one already costs at least as much, and cables have no negative costs. So no other way can be cheaper.</p>
</details>
