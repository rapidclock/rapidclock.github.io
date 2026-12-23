---
title: "Shapes of networks"
description: Look at a network diagram and say within a minute what happens if any box or cable in it breaks.
level: Intermediate
time: 30 min
prereqs:
  - /networking/link/switching/
  - /networking/ip/routing/
  - /networking/link/vlans-and-bonding/
next:
  - /networking/design/attacks-and-defences/
  - /networking/diagnosis/map-a-network/
papers:
  - al-fares-2008
---

## The problem

It is your second week in the job. Somebody hands you a drawing with forty boxes and says: "Tonight we replace the switch in the middle. **Who will call us?**"

The person who drew it has left. In the drawing, every box looks equally important. You have until this evening.

A drawing answers this question, if you know how to ask it. After this page you will.

## Building the idea

### Step 1: Take something away

Do not try to understand all forty boxes. Do this instead: put your finger on **one** thing and imagine that it is gone. Who can no longer reach whom?

If the answer is "somebody", you have found a **single point of failure**: one part whose failure is noticed.

Now do this with a few simple shapes. Every large network is put together from them.

| Shape | What it looks like | One cable breaks | One box breaks |
| --- | --- | --- | --- |
| **Star** | Everybody to one box in the middle | One person is alone | The middle: everybody |
| **Ring** | Everybody has two neighbours | Nobody notices | Only that one is missing |
| **Tree** | A star of stars | A whole branch | The higher up, the more |
| **Mesh** | Everybody to everybody | Nobody notices | Only that one is missing |

The word for such a shape is **topology**. It means only: what is connected to what. Whether a cable is one metre or 500 km long does not matter for it.

Why does not everybody build a mesh? Count the cables. Six computers in a star need 6, in a mesh 15. A hundred need 100 and 4,950.

### Step 2: Follow the people

A tree with a router, a switch in the middle (the **core**) and one switch on each floor. 48 people work on the first floor and 40 on the second.

If the first floor's switch breaks, 48 are cut off. If the core breaks, 88 are. So you know already where to put your money: not where the parts are the most expensive or the oldest, but **where the most people hang on one thing**.

### Step 3: Twice, and at once a new question

You buy a second core, a second router and a second line. Every floor switch gets a cable to each of the two cores. Now any one of the upper parts may break, and nobody notices.

Or do they? Each "twice" brings a question with it, and somebody has to answer it.

**Two cables between switches make a loop.** Without protection, a single broadcast frame would circle there for ever. [Spanning tree](/networking/link/switching/) switches off one of the ways and keeps it for emergencies, or [bonding](/networking/link/vlans-and-bonding/) makes one thick cable out of two.

**Two routers, but every computer knows only one default router.** What happens if exactly this one dies? The computers go on sending to a dead address.

The solution is a trick: **the address belongs to neither of them.** Router 1 is .2 and router 2 is .3. In addition there is .1, and this is the one that all computers know. Router 1 carries it, and calls out every second: "I am here." If router 2 has not heard anything for three seconds, it takes the address over and tells the switches where it lives now. This is called **VRRP** (Virtual Router Redundancy Protocol).

**Two lines to the internet.** Who decides where the packets go? Going out, this is simple. For the way back, the world has to know both ways, with [BGP](/networking/ip/bgp/), or each line has its own address, with [NAT](/networking/ip/nat/) in front.

### Step 4: What breaks together

Both lines to the internet run through the same pipe under the street. A digger comes.

Both cores are plugged into the same power strip. Both routers got the same faulty update last night.

On the drawing there are two of everything. In reality it was one. This is called **shared fate**, and no diagram shows it. So ask about each pair: *what do these two have in common?* Pipe, room, power, cooling, provider, software version, the person who configures them.

And a second trap: a spare that nobody has tried. Router 2 has been standing there for three years. Has it ever carried the traffic? **A spare you have never switched to is a hope.** Pull the plug yourself, on a quiet Tuesday morning, before somebody else does it on a Friday evening.

### Step 5: Where it gets tight

So far we asked "does it still work". The second question is "is it wide enough".

On the first floor there are 48 cables with 1 Gbit/s each. Two cables with 10 Gbit/s each lead up. 48 want to go through 20: **2.4 to 1**. This ratio is called **oversubscription**.

Is that bad? In an office, no. The 48 never all send at the same time. Even 20 to 1 often works. In a data centre, where servers copy data to each other all day, they do. There, 3 to 1 is common, and for storage and AI training people pay for 1 to 1.

If one of the two cables breaks, it is 4.8 to 1. Everything still works, but it is slow, and nobody knows why. So a redundant network needs an alarm for the *first* failure. Otherwise you notice only the second.

### Step 6: Three shapes you will meet

**The office: access, distribution, core.** A tree with the upper parts doubled. People are plugged into the *access* switches. Several of these are gathered by a *distribution* pair, which is usually also the router between the VLANs. In large places a *core* joins the distributions. Small places leave a layer out. Most traffic goes up and out, to the internet.

**The data centre: leaf and spine.** Servers mostly talk to each other. In a tree, all of this would have to squeeze through the top. So every *leaf* switch (one for each rack) is connected to **every** *spine* switch. Between two racks there are always exactly two cables and one spine, never more. Every link is a small [routed](/networking/ip/ospf/) network, so there are no loops to switch off, and all ways are used at the same time. More speed? Add another spine. One breaks? With four of them, you lose a quarter of the speed.

**Many places: hub and spoke.** Every branch has a [tunnel](/networking/machines/tunnels-and-vpns/) to the head office. Simple, but two branches 10 km apart talk to each other through a building 500 km away. If this hurts, the branches build direct tunnels to each other. Products that do this automatically are sold as **SD-WAN**.

### Step 7: Read a diagram in six questions

There are two kinds of drawing. The **physical** one shows cables, plugs and rooms. The **logical** one shows networks, addresses and routers. Ten computers in three VLANs on one switch are a star in the first and three separate islands in the second. You need both, and you should always know which one you are holding.

Then ask in this order:

1. **Where is the way out?** Find the internet, and mark the way there.
2. **Where do the networks end?** Every router, and every layer 3 switch, is a border. Write the address range into each area.
3. **Where is something rewritten or refused?** NAT, firewall, VPN, proxy, load balancer. Most riddles live here.
4. **Which way does *this* packet take, and which way does the answer take?** Trace both with your finger. They may be different.
5. **What is there only once?** Take it away and count people.
6. **Where is it narrow?** Look for the point where many wide lines meet a thin one.

With this, forty boxes become five or six that matter.

## What people get wrong

- **"We have two of them, so it is redundant."** Only if they do not share a pipe, a plug or a bug, and if switching over has been tried.
- **"More connections are always safer."** Every additional one brings loops and more possible ways. A network that nobody understands breaks more often than a simple one.
- **"The cable plan shows how packets go."** It shows how they *could* go. Spanning tree, routes and VLANs decide.
- **"Redundancy gives us double the speed."** Only if both ways are used. And then one alone has to be enough for everything.
- **"A failover takes no time."** VRRP needs three to four seconds, spanning tree up to 50, and BGP can take minutes. Ask how long.

## Try it yourself

{% include viz.html type="topo-fail" title="What if this breaks?" %}

1. For each shape, press "Break the worst part". Which shape is hurt the least by its worst failure?
2. Ring: how many cables do you have to click until somebody is cut off? Does it depend on which ones?
3. In the tree with everything twice, find **two** parts that together cut off everybody from both providers.
4. In the same tree, which single failures are still noticed? What would it cost to get rid of them too?

## See it for real

In our [lab](/networking/foundations/the-lab/), every machine pings every other. The row is the one who asks.

```text
lab$ ./reach.sh
        laptop  desk    files   gw      isp1    isp2    web     dns
laptop  .       yes     yes     yes     yes     yes     yes     yes
desk    yes     .       yes     yes     yes     yes     yes     yes
files   yes     yes     .       yes     yes     yes     yes     yes
gw      yes     yes     yes     .       yes     yes     yes     yes
isp1    -       -       -       -       .       yes     yes     yes
isp2    -       -       -       -       yes     .       yes     yes
web     -       -       -       -       yes     yes     .       yes
dns     -       -       -       -       yes     yes     yes     .
```

You can read a topology from such a table without having seen a drawing. The lower left corner is empty: nobody from outside reaches the office. The office can ask, but not be asked. That is NAT and a firewall, sitting in `gw`.

Now we unplug the cable between the switch `sw1` and the router:

```text
lab$ ./reach.sh
        laptop  desk    files   gw      isp1    isp2    web     dns
laptop  .       yes     -       -       -       -       -       -
desk    yes     .       -       -       -       -       -       -
files   -       -       .       yes     yes     yes     yes     yes
gw      -       -       yes     .       yes     yes     yes     yes
isp1    -       -       -       -       .       yes     yes     yes
isp2    -       -       -       -       yes     .       yes     yes
web     -       -       -       -       yes     yes     .       yes
dns     -       -       -       -       yes     yes     yes     .
lo               UNKNOWN        00:00:00:00:00:00 <LOOPBACK,UP,LOWER_UP>
eth0@if125       UP             02:00:00:00:71:01 <BROADCAST,MULTICAST,UP,LOWER_UP>
eth1@if126       UP             02:00:00:00:51:01 <BROADCAST,MULTICAST,UP,LOWER_UP>
lo               UNKNOWN        00:00:00:00:00:00 <LOOPBACK,UP,LOWER_UP>
br0              UP             12:c1:f8:f5:d2:b1 <BROADCAST,MULTICAST,UP,LOWER_UP>
laptop@if113     UP             e2:60:bd:f7:34:3a <BROADCAST,MULTICAST,UP,LOWER_UP>
desk@if115       UP             6a:8c:ef:96:91:4d <BROADCAST,MULTICAST,UP,LOWER_UP>
phone@if117      DOWN           12:c1:f8:f5:d2:b1 <NO-CARRIER,BROADCAST,MULTICAST,UP>
gw@if119         UP             16:b1:26:de:6d:a7 <BROADCAST,MULTICAST,UP,LOWER_UP>
lo               UNKNOWN        00:00:00:00:00:00 <LOOPBACK,UP,LOWER_UP>
br0              UP             16:fb:dd:b0:2f:cc <BROADCAST,MULTICAST,UP,LOWER_UP>
isp2@if129       UP             4e:6a:3b:eb:d9:88 <BROADCAST,MULTICAST,UP,LOWER_UP>
web@if131        UP             22:33:94:4c:ee:2f <BROADCAST,MULTICAST,UP,LOWER_UP>
dns@if133        UP             16:fb:dd:b0:2f:cc <BROADCAST,MULTICAST,UP,LOWER_UP>
lo               UNKNOWN        00:00:00:00:00:00 <LOOPBACK,UP,LOWER_UP>
eth0@if127       UP             02:00:00:00:51:02 <BROADCAST,MULTICAST,UP,LOWER_UP>
eth1@if128       UP             02:00:00:00:02:01 <BROADCAST,MULTICAST,UP,LOWER_UP>
```

Two islands: {laptop, desk} and the rest. `files` still reaches everything. So the problem is not the router and not the line, but something between the first office network and the router. **The pattern of who can and who cannot tells you the place.** You will use this again and again in [diagnosis](/networking/diagnosis/).

And once more, with the cable between the two providers cut:

```text
lab$ ./reach.sh
        laptop  desk    files   gw      isp1    isp2    web     dns
laptop  .       yes     yes     yes     yes     -       -       -
desk    yes     .       yes     yes     yes     -       -       -
files   yes     yes     .       yes     yes     -       -       -
gw      yes     yes     yes     .       yes     -       -       -
isp1    -       -       -       -       .       -       -       -
isp2    -       -       -       -       -       .       yes     yes
web     -       -       -       -       -       yes     .       yes
dns     -       -       -       -       -       yes     yes     .
LLDP
/run/lldp-desk
/run/lldp-desk.lock
/run/lldp-desk.sock
/run/lldp-desk.sock.lock
/run/lldp-files
/run/lldp-files.lock
/run/lldp-files.sock
/run/lldp-files.sock.lock
/run/lldp-gw
/run/lldp-gw.lock
/run/lldp-gw.sock
/run/lldp-gw.sock.lock
/run/lldp-laptop
/run/lldp-laptop.lock
/run/lldp-laptop.sock
/run/lldp-laptop.sock.lock
/run/lldp-sw1
/run/lldp-sw1.lock
/run/lldp-sw1.sock
/run/lldp-sw1.sock.lock
/run/lldp-sw2
/run/lldp-sw2.lock
/run/lldp-sw2.sock
/run/lldp-sw2.sock.lock
/run/lldpd.pid

/run/lldpd:
etc
```

The office is fine by itself, and people will still say "the network is down".

**Two routers share one address.** For this we build a second small network: a computer `pc`, two routers `r1` and `r2`, and a server behind them. On both routers runs `keepalived`, a program for VRRP. This is what `r1` has been told. `r2` has the same, with priority 100:

```text
r1$ cat keepalived.conf
vrrp_instance office {
  state MASTER
  interface lan
  virtual_router_id 10
  priority 200
  advert_int 1
  virtual_ipaddress { 192.168.10.1/24 }
}
```

`r1` has the higher priority and carries the shared address .1 in addition to its own:

```text
r1$ ip -br addr show dev lan
lan@if4          UP             192.168.10.2/24 192.168.10.1/24 fe80::2ca7:7ff:fef8:1fe5/64
```

```text
r2$ ip -br addr show dev lan
lan@if5          UP             192.168.10.3/24 192.168.10.1/24 fe80::4472:b8ff:feda:ca87/64
Tue Dec 22 23:44:10 2026: Sending gratuitous ARP on wan for 198.51.100.1
Tue Dec 22 23:44:10 2026: Sending gratuitous ARP on wan for 198.51.100.1
Tue Dec 22 23:44:10 2026: Sending gratuitous ARP on wan for 198.51.100.1
Tue Dec 22 23:44:10 2026: Sending gratuitous ARP on wan for 198.51.100.1
Tue Dec 22 23:44:10 2026: Sending gratuitous ARP on wan for 198.51.100.1
```

It calls out every second:

```text
pc$ tcpdump -n -c 3 -i eth0 vrrp
23:43:56.736319 IP 192.168.10.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, authtype none, intvl 1s, length 20
23:43:57.741142 IP 192.168.10.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, authtype none, intvl 1s, length 20
23:43:58.746770 IP 192.168.10.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200, authtype none, intvl 1s, length 20
```

Now `pc` pings the server five times a second, and in the middle of it we pull both of `r1`'s cables. What happens on the wire (shortened to the important fields):

```text
23:44:05.766  192.168.10.2 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 200      r1's last word
              ... silence ...
23:44:09.382  192.168.10.3 > 224.0.0.18: VRRPv2, Advertisement, vrid 10, prio 100      r2 takes over
23:44:09.388  02:00:00:00:10:03 > ff:ff:ff:ff:ff:ff  ARP, who-has 192.168.10.1 tell 192.168.10.1
```

3.6 seconds: three missed calls and a little extra, so that two spares never start at the same moment. The last line is a [gratuitous ARP](/networking/link/arp/). "192.168.10.1 lives at :10:03 now", for all switches and all computers.

```text
pc$ ping -i 0.2 198.51.100.80
--- 198.51.100.80 ping statistics ---
54 packets transmitted, 37 received, 31.4815% packet loss, time 10805ms
rtt min/avg/max/mdev = 0.551/1.740/6.126/1.176 ms
```

17 pings are missing. And what has `pc` noticed? It has the same default router as before, only behind another hardware address:

```text
pc$ ip neigh show 192.168.10.1          # before
192.168.10.1 dev eth0 lladdr 02:00:00:00:10:02 REACHABLE
pc$ ip neigh show 192.168.10.1          # after
192.168.10.1 dev eth0 lladdr 02:00:00:00:10:03 REACHABLE
```

`traceroute` shows the difference, because routers answer with their *own* address. Before it was .2, and now:

```text
pc$ traceroute -n 198.51.100.80
traceroute to 198.51.100.80 (198.51.100.80), 30 hops max, 60 byte packets
 1  192.168.10.3  8.006 ms  0.676 ms  0.332 ms
 2  198.51.100.80  1.318 ms  0.283 ms  0.272 ms
```

## Build it by hand

You will write the program that answers the question from the beginning: which part hurts the most? It is about 80 lines, and it works on any network that you can write down as a list of cables.

### Build 1: Who can be reached?

```python
class Net:
    """Boxes and cables. `people` says how many users or servers hang directly on a box."""

    def __init__(self, cables: list[tuple[str, str, int]], people: dict[str, int], way_out: str = "internet") -> None:
        self.cables, self.people, self.way_out = cables, people, way_out     # a cable: from, to, Gbit/s

    def reach(self, start: str, broken: tuple[str, ...] = ()) -> dict[str, int]:
        """Every box that can still be reached from here, and how many cables away it is."""
        far, todo = {start: 0}, deque([start])
        while todo:
            here = todo.popleft()
            for a, b, _ in self.cables:
                if here in (a, b) and f"{a}-{b}" not in broken:
                    there = b if here == a else a
                    if there not in broken and there not in far:
                        far[there] = far[here] + 1
                        todo.append(there)
        return far
```

A [breadth-first search](/algorithms/graph/traversals-bfs-dfs/): first all neighbours, then their neighbours. `broken` may contain boxes and cables, and the search simply does not step on them.

### Build 2: Take something away

```python
def cut_off(self, *broken: str) -> int:
    """How many people no longer get out if all of these break at the same time?"""
    alive = self.reach(self.way_out, broken)
    return sum(n for box, n in self.people.items() if box not in alive)
```

We search from the internet inwards, because "gets out" is the same as "can be reached from outside" on a cable plan.

### Build 3: The worst first

```python
def worst(self) -> list[tuple[str, int]]:
    """Every single part whose failure somebody notices, the worst first."""
    parts = {x for a, b, _ in self.cables for x in (a, b, f"{a}-{b}")} - {self.way_out}
    hurt = {p: self.cut_off(p) for p in parts}
    return sorted(((p, n) for p, n in hurt.items() if n), key=lambda t: (-t[1], t[0]))
```

No clever algorithm. We break every part once and count. For a network with a thousand parts, this takes a moment, and it is easy to believe.

### Build 4: Where does it squeeze?

```python
def squeeze(self, box: str, *broken: str) -> float:
    """What can come in from below, divided by what fits out at the top. Above 1, it can get tight."""
    far = self.reach(self.way_out, broken)
    up, down = 0, self.people.get(box, 0)                    # everybody has a cable with 1 Gbit/s
    for a, b, speed in self.cables:
        if box in (a, b) and f"{a}-{b}" not in broken:
            other = b if box == a else a
            if other in far and far[other] < far[box]:
                up += speed
            elif other in far and far[other] > far[box]:
                down += speed
    return down / up
```

"Up" is every cable that leads to a box closer to the exit.

### Build 5: The report for tonight

```python
def report(title: str, net: Net) -> None:
    print(f"{title}: {len(net.cables)} cables, {sum(net.people.values())} people")
    for part, n in net.worst():
        print(f"  if {part} breaks, {n} are cut off")
```

### Build 6: Three networks

```python
simple = Net([("internet", "router", 1), ("router", "core", 10),
              ("core", "floor1", 10), ("core", "floor2", 10)], {"floor1": 48, "floor2": 40})
report("simple", simple)

double = Net([("internet", "router1", 1), ("internet", "router2", 1),
              ("router1", "core1", 10), ("router2", "core2", 10), ("core1", "core2", 10),
              ("core1", "floor1", 10), ("core2", "floor1", 10),
              ("core1", "floor2", 10), ("core2", "floor2", 10)], {"floor1": 48, "floor2": 40})
report("\ndouble", double)
print("  both lines in one duct, and a digger:", double.cut_off("internet-router1", "internet-router2"), "are cut off")
print("  router1 breaks during work on core2:", double.cut_off("router1", "core2"), "are cut off")

print("\nfloor1 squeezes", double.squeeze("floor1"), "to 1, and", double.squeeze("floor1", "core1-floor1"), "to 1 on one cable")

leaves, spines = [f"leaf{i}" for i in range(1, 5)], [f"spine{i}" for i in range(1, 5)]
fabric = Net([(s, leaf, 100) for leaf in leaves for s in spines], {leaf: 480 for leaf in leaves}, way_out="leaf1")
print("\nleaf-spine:", fabric.reach("leaf1"))
print("  leaf2 squeezes", fabric.squeeze("leaf2"), "to 1, and", fabric.squeeze("leaf2", "spine1"), "to 1 without spine1")
```

### Check it

```text
simple: 4 cables, 88 people
  if core breaks, 88 are cut off
  if internet-router breaks, 88 are cut off
  if router breaks, 88 are cut off
  if router-core breaks, 88 are cut off
  if core-floor1 breaks, 48 are cut off
  if floor1 breaks, 48 are cut off
  if core-floor2 breaks, 40 are cut off
  if floor2 breaks, 40 are cut off

double: 9 cables, 88 people
  if floor1 breaks, 48 are cut off
  if floor2 breaks, 40 are cut off
  both lines in one duct, and a digger: 88 are cut off
  router1 breaks during work on core2: 88 are cut off

floor1 squeezes 2.4 to 1, and 4.8 to 1 on one cable

leaf-spine: {'leaf1': 0, 'spine1': 1, 'spine2': 1, 'spine3': 1, 'spine4': 1, 'leaf2': 2, 'leaf3': 2, 'leaf4': 2}
  leaf2 squeezes 1.2 to 1, and 1.6 to 1 without spine1
```

- In the simple network, the four worst parts are all in the upper half. All 88 people hang on each of them.
- The double one has more than twice as many cables, and only the floor switches are left on the list. A second cable to each desk would solve this too, but for that price you can keep a spare switch in the cupboard.
- The digger: two lines, one duct, and 88 people. The list of single points did not show it, because we had not told the program about the duct.
- The most common real disaster is the line below that: something breaks **while** the other half is being worked on.
- In the data centre, every other leaf is exactly two cables away, whichever one you ask.
- **Break it on purpose:** in `double`, plug floor2's second cable into the wrong core by deleting the line `("core2", "floor2", 10)`. Everything still works, and no user notices. What does the report say now? (Two new lines: core1 and its cable to floor2, 40 people each. This is why you run such a report *after* the work, too.)

### Take it further

1. Find all *pairs* of parts whose failure at the same time cuts off everybody.
2. Add ducts and power strips as named groups, and include them in `worst`.
3. Give each part a probability of failing in a year, and calculate how many hours per year somebody on floor1 is cut off.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
who hangs on what:
  for each box and each cable:
    take it away
    search from the exit, neighbour by neighbour
    count the people who were not found
  sort: the largest number first

where does it squeeze:
  for each box:
    down = the speeds of all cables that lead away from the exit
    up   = the speeds of all cables that lead towards it
    down / up is the oversubscription
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


class Net:
    """Boxes and cables. `people` says how many users or servers hang directly on a box."""

    def __init__(self, cables: list[tuple[str, str, int]], people: dict[str, int], way_out: str = "internet") -> None:
        self.cables, self.people, self.way_out = cables, people, way_out     # a cable: from, to, Gbit/s

    def reach(self, start: str, broken: tuple[str, ...] = ()) -> dict[str, int]:
        """Every box that can still be reached from here, and how many cables away it is."""
        far, todo = {start: 0}, deque([start])
        while todo:
            here = todo.popleft()
            for a, b, _ in self.cables:
                if here in (a, b) and f"{a}-{b}" not in broken:
                    there = b if here == a else a
                    if there not in broken and there not in far:
                        far[there] = far[here] + 1
                        todo.append(there)
        return far


    def cut_off(self, *broken: str) -> int:
        """How many people no longer get out if all of these break at the same time?"""
        alive = self.reach(self.way_out, broken)
        return sum(n for box, n in self.people.items() if box not in alive)


    def worst(self) -> list[tuple[str, int]]:
        """Every single part whose failure somebody notices, the worst first."""
        parts = {x for a, b, _ in self.cables for x in (a, b, f"{a}-{b}")} - {self.way_out}
        hurt = {p: self.cut_off(p) for p in parts}
        return sorted(((p, n) for p, n in hurt.items() if n), key=lambda t: (-t[1], t[0]))


    def squeeze(self, box: str, *broken: str) -> float:
        """What can come in from below, divided by what fits out at the top. Above 1, it can get tight."""
        far = self.reach(self.way_out, broken)
        up, down = 0, self.people.get(box, 0)                    # everybody has a cable with 1 Gbit/s
        for a, b, speed in self.cables:
            if box in (a, b) and f"{a}-{b}" not in broken:
                other = b if box == a else a
                if other in far and far[other] < far[box]:
                    up += speed
                elif other in far and far[other] > far[box]:
                    down += speed
        return down / up


def report(title: str, net: Net) -> None:
    print(f"{title}: {len(net.cables)} cables, {sum(net.people.values())} people")
    for part, n in net.worst():
        print(f"  if {part} breaks, {n} are cut off")


if __name__ == "__main__":
    simple = Net([("internet", "router", 1), ("router", "core", 10),
                  ("core", "floor1", 10), ("core", "floor2", 10)], {"floor1": 48, "floor2": 40})
    report("simple", simple)

    double = Net([("internet", "router1", 1), ("internet", "router2", 1),
                  ("router1", "core1", 10), ("router2", "core2", 10), ("core1", "core2", 10),
                  ("core1", "floor1", 10), ("core2", "floor1", 10),
                  ("core1", "floor2", 10), ("core2", "floor2", 10)], {"floor1": 48, "floor2": 40})
    report("\ndouble", double)
    print("  both lines in one duct, and a digger:", double.cut_off("internet-router1", "internet-router2"), "are cut off")
    print("  router1 breaks during work on core2:", double.cut_off("router1", "core2"), "are cut off")

    print("\nfloor1 squeezes", double.squeeze("floor1"), "to 1, and", double.squeeze("floor1", "core1-floor1"), "to 1 on one cable")

    leaves, spines = [f"leaf{i}" for i in range(1, 5)], [f"spine{i}" for i in range(1, 5)]
    fabric = Net([(s, leaf, 100) for leaf in leaves for s in spines], {leaf: 480 for leaf in leaves}, way_out="leaf1")
    print("\nleaf-spine:", fabric.reach("leaf1"))
    print("  leaf2 squeezes", fabric.squeeze("leaf2"), "to 1, and", fabric.squeeze("leaf2", "spine1"), "to 1 without spine1")
```

</div>
</div>

## When it breaks

First find out the *shape* of the failure: who is affected, and what do they have in common?

| Who is affected? | Look at |
| --- | --- |
| One person | Their cable, their port, their computer |
| One desk island or one floor | The access switch and its uplinks |
| One VLAN on all floors | Its router address, its DHCP server, the trunks |
| Everybody, but only to the internet | Router, line, provider, DNS |
| Everybody, and also internally | The core, or a loop: all lights blink wildly |
| Two places, only to each other | The tunnel or the line between them |
| Nobody, but it is slow | One half of a pair is gone. Look for the first failure |
| All for a few seconds, now and then | Something is switching back and forth: VRRP, spanning tree, a loose cable |

Two special cases of redundancy:

- **Both routers think they are in charge.** Each of them no longer hears the other, because the connection *between* them is broken. Both carry .1, and the hardware address in `ip neigh` changes back and forth. This is called **split brain**.
- **The answer takes another way.** Out through router 1 and back through router 2. For routers this is fine. A firewall that has never seen the question throws the answer away. This is called **asymmetric routing**.

## The paper behind this

{% include paper.html id="al-fares-2008" %}

## Check yourself

<details class="check">
<summary>An office has two internet lines from two providers, two routers with VRRP and one switch in the middle. What would you buy next?</summary>
<p>A second switch for the middle. Everything passes through the one, so two routers and two lines do not help if it breaks. After that, ask whether the two lines run through the same duct.</p>
</details>

<details class="check">
<summary>A rack has 40 servers with 25 Gbit/s each and 4 uplinks with 100 Gbit/s each. What is the oversubscription, and what is it with one broken uplink?</summary>
<p>40 × 25 = 1,000 to 400, so 2.5 to 1. With three uplinks it is 1,000 to 300, about 3.3 to 1.</p>
</details>

<details class="check">
<summary>A computer loses the internet for four seconds, once. Afterwards `ip neigh` shows another hardware address for the default router. What has happened, and what do you do?</summary>
<p>The second router has taken over the shared address. So the first one has failed or was not heard. The network works, but without a spare. Find out what is wrong with the first router today, not after the second one has failed too.</p>
</details>

<details class="check">
<summary>You get a drawing in which all 200 computers hang on one line labelled "LAN". Is that a star, a ring or something else?</summary>
<p>You cannot say. It is a logical drawing: it says that they are all in one network. For the question "what if this breaks", you need the physical one, or you go and look.</p>
</details>
