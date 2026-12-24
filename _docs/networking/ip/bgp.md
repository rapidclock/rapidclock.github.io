---
title: "BGP"
description: The internet is about eighty thousand networks that do not trust each other. One protocol holds them together. See how a path is announced and chosen, and how one wrong line can take a country offline.
level: Advanced
time: 30 min
prereqs:
  - /networking/ip/ospf/
next:
  - /networking/transport/ports-and-udp/
  - /networking/design/topologies/
papers:
  - gao-2001
---

## The problem

Inside your company, all routers share one map and look for the shortest way. Now connect eighty thousand organisations. Can they do the same?

They cannot. No provider would show its competitors a map of its cables. A map of all routers in the world would change every second. And above all, they do not *want* the shortest way. They want the one that is right for them: the one that earns money rather than costing it, the one that avoids a certain country, the one agreed in a contract.

**How do networks that do not trust each other, and want different things, still agree on ways through the whole world?**

## Building the idea

### Step 1: Whole organisations as single points

Each organisation that takes part has a number, its **AS number** (autonomous system). For the rest of the world it is a single point. What happens inside is its own business.

The protocol between them is **BGP**, the Border Gateway Protocol. Two routers of neighbouring networks open an ordinary TCP connection on port 179, and tell each other which address blocks they can reach. Neighbours are never found automatically. Two people have to type each other's address, and usually sign a contract first.

### Step 2: An announcement carries its path

harbor has the block 192.0.2.0/24 and the number 65030. It tells its neighbour north:

> 192.0.2.0/24, path: 65030

north passes it on to office, and puts its own number in front:

> 192.0.2.0/24, path: 65010 65030

This list is the **AS path**. It solves the counting problem that a plain distance has. If a network finds *its own number* in the path, the announcement has come round in a circle, and is thrown away.

Announcements travel from the owner outwards. Packets travel in the opposite direction, along the path from left to right.

### Step 3: Choosing, and who pays

office hears about 192.0.2.0/24 from both of its providers. Which one does it use? A list of rules is gone through until one decides. The important ones, in order:

1. **What the owner prefers** (*local preference*). A number that people set.
2. **The shorter path.** Fewer networks between.
3. A series of tie-breakers, down to the lower router number.

Notice that the owner's wish comes before the length. In practice, it is about money. A network has three kinds of neighbours:

- **Customers** pay it.
- **Peers** exchange traffic with it, for free.
- **Providers** are paid by it.

So everybody prefers the way through a customer, then a peer, then a provider, even if the path is longer.

### Step 4: What you do not say

It matters just as much *whom you tell*. office has two providers. If it told north what it had heard from south, north might send its traffic to south through office's small line. office would carry a stranger's traffic between two giants, and pay both of them for it.

So the rule is: **tell everybody about your customers and yourself. Tell only your customers about the rest.**

When somebody forgets this, it is a **route leak**. In 2019, a small company in Pennsylvania did, and a large provider believed it. For some hours, traffic for a good part of the internet tried to squeeze through that company's line.

### Step 5: No map, no rush

When a cable breaks, the news travels from neighbour to neighbour, and each one chooses again. There is no common map. For a while, networks have different ideas. In a small network this lasts seconds, and in the whole internet it can take minutes.

### Step 6: Anyone can say anything

BGP has no way to check whether an announcement is true. If south says "192.0.2.0/25 is here", its neighbours pass it on.

And now the rule of routing works against you: the longest prefix wins. The false /25 is more specific than harbor's true /24. So it wins everywhere, no matter how long the path is. This is a **hijack**. In 2008, Pakistan wanted to block YouTube inside the country, announced a more specific block by mistake to the world, and YouTube was gone for two hours.

The cure is a signed list: *this block may be announced by this AS, and not be cut smaller than this*. It is called **RPKI**. A network that checks it throws false origins away. Most blocks carry such a signature today, and most large networks check. ([The exact share is on the last page of the track](/networking/design/where-networking-stands/).) It proves only who the origin is, and not that the path is true.

## What people get wrong

- **"BGP finds the fastest way."** It knows no speed, no delay and no load. It knows contracts and the number of networks.
- **"The shorter path wins."** Only when the owner's preference is equal.
- **"Two providers make us safe."** Look whether both cables lie in the same trench, and whether both providers use the same third one.
- **"We decide how traffic comes to us."** You decide how it leaves. For the way in, you can only make one path look less attractive, and hope.
- **"BGP is only for providers."** It is also used inside large data centres, between racks, because it is simple and stands up to anything.

## Try it yourself

{% include viz.html type="net-scene" group="bgp" title="Four networks" %}

1. In the first story, compare the direction of the announcements with that of the packets.
2. In the second, why does the way over north not disappear, but only get longer?
3. In the third, what would happen if south had announced exactly 192.0.2.0/24?

## See it for real

### Four organisations

The lab has an extra network for this page, beside the office. It needs FRR (`sudo apt install frr`), the same routing program as on the [OSPF](/networking/ip/ospf/) page. Start it on top of [the lab](/networking/foundations/the-lab/):

```text
$ sudo ./netlab.sh extra bgp
Four organisations: office (AS 65001, 203.0.113.0/24) and harbor (AS 65030, 192.0.2.0/24)
each buy from north (AS 65010) and south (AS 65020). clerk (203.0.113.10) is a PC in
the office, and shop (192.0.2.80) is harbor's server.
Try: run office vtysh -c 'show ip bgp summary'
```

```text
   office (AS 65001): 203.0.113.0/24, clerk is 203.0.113.10
      /             \
    buys           buys
    /                 \
 north (65010) == peer == south (65020)
    \                 /
    buys           buys
      \             /
   harbor (AS 65030): 192.0.2.0/24, shop is 192.0.2.80
```

office and harbor each buy transit from both providers. north and south exchange traffic for free. Give them ten seconds, then ask office about its neighbours:

```text
office$ vtysh -c "show ip bgp summary"

IPv4 Unicast Summary (VRF default):
BGP router identifier 10.0.1.2, local AS number 65001 vrf-id 0
BGP table version 2
RIB entries 3, using 576 bytes of memory
Peers 2, using 1448 KiB of memory

Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.1        4      65010        22        21        0    0    0 00:00:14            1        1 N/A
10.0.2.1        4      65020        23        20        0    0    0 00:00:14            1        1 N/A

Total number of neighbors 2
```

A *number* under `State/PfxRcd` is good: it says how many blocks that neighbour has told you about. A *word* there, such as `Active` or `Idle`, is bad. In spite of its name, `Active` means that it is trying to connect and failing.

### Two ways to harbor, and the choice

office hears about harbor's block from both providers. (The status legend above the rows is left out here.)

```text
office$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
*  192.0.2.0/24     10.0.2.1                               0 65020 65030 i
*>                  10.0.1.1                               0 65010 65030 i
*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Displayed  2 routes and 3 total paths
```

`*` means usable, `>` means chosen. Both paths are two numbers long, so a tie-breaker had to decide. `show` for the one block tells you which:

```text
office$ vtysh -c "show ip bgp 192.0.2.0/24"
BGP routing table entry for 192.0.2.0/24, version 2
Paths: (2 available, best #2, table default)
  Not advertised to any peer
  65020 65030
    10.0.2.1 from 10.0.2.1 (10.0.2.1)
      Origin IGP, valid, external
      Last update: Thu Dec 24 07:21:19 2026
  65010 65030
    10.0.1.1 from 10.0.1.1 (10.0.1.1)
      Origin IGP, valid, external, best (Router ID)
      Last update: Thu Dec 24 07:21:18 2026
```

`best (Router ID)`: the two paths were equal on every count that matters, down to the router number, where north (10.0.1.1) is lower than south (10.0.2.1). No deeper reason. The kernel gets the chosen path, and a packet to shop follows it:

```text
office$ ip route get 192.0.2.80
192.0.2.80 via 10.0.1.1 dev to-north src 10.0.1.2 uid 0
    cache
```

```text
clerk$ traceroute -n -q 1 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 30 hops max, 60 byte packets
 1  203.0.113.1  11.323 ms
 2  10.0.1.1  0.700 ms
 3  10.0.3.2  0.398 ms
 4  192.0.2.80  1.485 ms
```

Announcements travel from harbor outwards; the packet travels back along the path, from left to right.

### The owner's wish comes first

Look at north's table, not office's:

```text
north$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
*  192.0.2.0/24     10.0.5.2                               0 65020 65030 i
*>                  10.0.3.2                 0    200      0 65030 i
*  203.0.113.0/24   10.0.5.2                               0 65020 65001 i
*>                  10.0.1.2                 0    200      0 65001 i

Displayed  2 routes and 4 total paths
```

north hears harbor's block two ways: straight from harbor (its customer), and through its peer south. The two paths are even the same length here. `LocPrf 200` on the chosen line is why it wins: north gives everything it hears from a customer a higher local preference, because a customer is the way that earns money. Local preference is the *first* question in the list, before the length of the path.

### A cable breaks

Pull the cable between north and harbor:

```text
north$ ip link set to-harbor down
```

Within a few seconds, office has a new best path. north can still reach harbor, now through south, so the path through north has grown from two numbers to three, and the direct way through south wins:

```text
office$ vtysh -c "show ip bgp 192.0.2.0/24"
BGP routing table entry for 192.0.2.0/24, version 3
Paths: (2 available, best #1, table default)
  Not advertised to any peer
  65020 65030
    10.0.2.1 from 10.0.2.1 (10.0.2.1)
      Origin IGP, valid, external, best (AS Path)
      Last update: Thu Dec 24 07:21:19 2026
  65010 65020 65030
    10.0.1.1 from 10.0.1.1 (10.0.1.1)
      Origin IGP, valid, external
      Last update: Thu Dec 24 07:21:35 2026
```

No common map, no recalculation from scratch. The news travelled from neighbour to neighbour, and each chose again. clerk's traffic has moved to south:

```text
clerk$ traceroute -n -q 1 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 30 hops max, 60 byte packets
 1  203.0.113.1  0.518 ms
 2  10.0.2.1  0.284 ms
 3  10.0.4.2  0.207 ms
 4  192.0.2.80  0.144 ms
```

Put the cable back before you go on:

```text
north$ ip link set to-harbor up
```

### A hijack

south announces half of harbor's block, a /25, as if it were its own:

```text
south$ vtysh -c "conf t" -c "router bgp 65020" -c "network 192.0.2.0/25"
```

A few seconds later, office has a new line, and the rule of routing works against it. The false /25 is more specific than the true /24, so it wins no matter how long its path is:

```text
office$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
*  192.0.2.0/24     10.0.2.1                               0 65020 65030 i
*>                  10.0.1.1                               0 65010 65030 i
*  192.0.2.0/25     10.0.1.1                               0 65010 65020 i
*>                  10.0.2.1                 0             0 65020 i
*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Displayed  3 routes and 5 total paths
```

Now watch where packets go. An address in the lower half of the block, which the /25 covers, is stolen. One in the upper half is not:

```text
office$ ip route get 192.0.2.80
192.0.2.80 via 10.0.2.1 dev to-south src 10.0.2.2 uid 0
    cache
```

```text
office$ ip route get 192.0.2.200
192.0.2.200 via 10.0.1.1 dev to-north src 10.0.1.2 uid 0
    cache
```

harbor sees nothing wrong on its own side. It only wonders why half of its visitors have vanished.

### A defence

RPKI, the signed list from Step 6, is the real cure, and it needs a service that the lab does not run. But a network can also refuse the kind of block a hijack uses. In the public internet, nobody should announce anything smaller than a /24, so office tells both providers to drop anything that is:

```text
office$ vtysh -c "conf t" -c "ip prefix-list CLEAN seq 5 permit 0.0.0.0/0 le 24" -c "router bgp 65001" -c "neighbor 10.0.1.1 prefix-list CLEAN in" -c "neighbor 10.0.2.1 prefix-list CLEAN in"
office$ vtysh -c "clear ip bgp * in"
```

`le 24` means "up to a /24, no smaller". `clear ip bgp * in` asks the neighbours to send their blocks again, so that the new filter sees them. The /25 is gone:

```text
office$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
*  192.0.2.0/24     10.0.2.1                               0 65020 65030 i
*>                  10.0.1.1                               0 65010 65030 i
*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Displayed  2 routes and 3 total paths
```

And both halves of harbor's block follow the true path again:

```text
office$ ip route get 192.0.2.80
192.0.2.80 via 10.0.1.1 dev to-north src 10.0.1.2 uid 0
    cache
office$ ip route get 192.0.2.200
192.0.2.200 via 10.0.1.1 dev to-north src 10.0.1.2 uid 0
```

This does not check *who* owns a block, only its size. The signed list is what checks the owner. The two are used together.

### Steer which way your traffic leaves

office's traffic to harbor leaves through north, because of the router-number tie-break. Suppose south's line is cheaper and you would rather use it. You cannot order harbor to send to you through south, but you can change your own choice, with local preference:

```text
office$ vtysh -c "conf t" -c "route-map PREFER-SOUTH permit 10" -c "set local-preference 200" -c "router bgp 65001" -c "neighbor 10.0.2.1 route-map PREFER-SOUTH in"
```

`clear ip bgp *` restarts the sessions so that the rule is applied. Now south's path wins, not on length but on preference:

```text
office$ vtysh -c "show ip bgp 192.0.2.0/24"
BGP routing table entry for 192.0.2.0/24, version 9
Paths: (2 available, best #1, table default)
  Not advertised to any peer
  65020 65030
    10.0.2.1 from 10.0.2.1 (10.0.2.1)
      Origin IGP, localpref 200, valid, external, best (Local Pref)
      Last update: Thu Dec 24 07:22:16 2026
  65010 65030
    10.0.1.1 from 10.0.1.1 (10.0.1.1)
      Origin IGP, valid, external
      Last update: Thu Dec 24 07:22:15 2026
```

```text
office$ ip route get 192.0.2.80
192.0.2.80 via 10.0.2.1 dev to-south src 10.0.2.2 uid 0
    cache
```

This is the one direction you control: the way *out*. For the way in, you can only make one of your paths look worse to the world, by prepending (the first task below), and hope.

You can look at the real thing. Large networks run *looking glass* pages that show how they see your block, and RIPE's RIPEstat shows the history of any address block in the world. `sudo ./netlab.sh fix` removes the extra network.

## Build it by hand

You will build four networks with contracts, let announcements spread, and then break a cable, steal an address block, and stop the theft. It is about 110 lines, the longest program in this section, and it is really the internet in small.

You will build an internet of organisations that announce their blocks, choose among the paths they hear, and pass them on by the rules of who pays whom. About 90 lines.

### Build 1: One network

```python
import ipaddress


class AS:
    """One organisation with its own number."""

    def __init__(self, number: int, name: str) -> None:
        self.number, self.name = number, name
        self.neighbours: dict[int, str] = {}                    # number -> "customer", "peer" or "provider"
        self.heard: dict[str, dict[int, tuple[int, ...]]] = {}  # block -> neighbour -> path
        self.own: set[str] = set()
        self.checks = False                                     # looks at the signed list?
```

### Build 2: Choosing, telling, using

Three methods of `AS`. They go below `__init__`, indented in the same way.

```python
    def best(self, block: str) -> tuple[int, ...] | None:
        """Who pays whom comes first. Only then comes the length of the path."""
        if block in self.own:
            return ()
        rank = {"customer": 0, "peer": 1, "provider": 2}
        options = [(rank[self.neighbours[n]], len(path), n, path) for n, path in self.heard.get(block, {}).items()]
        return min(options)[3] if options else None

    def may_tell(self, block: str, to: int) -> bool:
        """Tell everybody about my customers. Tell only my customers about the rest."""
        path = self.best(block)
        mine = path == () or self.neighbours[path[0]] == "customer"
        return mine or self.neighbours[to] == "customer"

    def route(self, address: str) -> tuple[str, tuple[int, ...]] | None:
        fits = [b for b in set(self.heard) | self.own
                if self.best(b) is not None and ipaddress.ip_address(address) in ipaddress.ip_network(b)]
        if not fits:
            return None
        block = max(fits, key=lambda b: int(b.split("/")[1]))   # the longest prefix wins, as always
        return block, self.best(block)
```

Three questions, kept apart: *which path do I like best?*, *whom do I tell?*, and *which line fits this packet?* The third is the ordinary longest-prefix rule.

### Build 3: The world, its contracts and the signed list

```python
class Internet:
    def __init__(self) -> None:
        self.all: dict[int, AS] = {}
        self.signed: dict[str, int] = {}                        # block -> who may announce it

    def add(self, number: int, name: str) -> AS:
        self.all[number] = AS(number, name)
        return self.all[number]

    def pays(self, customer: int, provider: int) -> None:
        self.all[customer].neighbours[provider] = "provider"
        self.all[provider].neighbours[customer] = "customer"

    def valid(self, block: str, origin: int) -> bool:
        net = ipaddress.ip_network(block)
        cover = [who for b, who in self.signed.items() if net.subnet_of(ipaddress.ip_network(b))]
        return not cover or (block in self.signed and origin in cover)
```

### Build 4: Until nobody has news

A method of `Internet`, below the others, indented the same way.

```python
    def settle(self) -> int:
        """Everybody tells everybody, until nobody has news."""
        rounds, changed = 0, True
        while changed:
            changed, rounds = False, rounds + 1
            for a in self.all.values():
                for n in a.neighbours:
                    b = self.all[n]
                    for block in set(a.heard) | a.own | set(b.heard):
                        path = a.best(block)
                        offer = (a.number, *path) if path is not None and a.may_tell(block, n) else None
                        if offer and (n in offer or (b.checks and not self.valid(block, offer[-1]))):
                            offer = None                        # my own number in the path: a loop
                        old = b.heard.setdefault(block, {}).get(a.number)
                        if offer != old:
                            changed = True
                            if offer:
                                b.heard[block][a.number] = offer
                            else:
                                del b.heard[block][a.number]
        return rounds
```

`(a.number, *path)` is the moment at which a network puts its number in front. `n in offer` is the protection against loops.

### Build 5: Our four networks

```python
def build() -> Internet:
    net = Internet()
    for number, name in ((65001, "office"), (65010, "north"), (65020, "south"), (65030, "harbor")):
        net.add(number, name)
    for customer in (65001, 65030):
        for provider in (65010, 65020):
            net.pays(customer, provider)
    net.all[65010].neighbours[65020] = net.all[65020].neighbours[65010] = "peer"
    net.all[65030].own.add("192.0.2.0/24")
    return net
```

### Build 6: Four incidents

```python
def show(net: Internet, text: str) -> None:
    net.settle()
    found = net.all[65001].route("192.0.2.80")
    print(f"{text:34} {found[0]:14} path {' '.join(map(str, found[1]))}" if found else f"{text:34} no route")

net = build()
show(net, "all is well")
print("   office has heard:", net.all[65001].heard["192.0.2.0/24"])

del net.all[65010].neighbours[65030], net.all[65030].neighbours[65010]
net.all[65010].heard["192.0.2.0/24"].pop(65030)
show(net, "north and harbor lose their cable")

net = build()
net.all[65020].own.add("192.0.2.0/25")
show(net, "south announces a smaller block")

net = build()
net.all[65020].own.add("192.0.2.0/25")
net.signed["192.0.2.0/24"] = 65030
net.all[65001].checks = net.all[65010].checks = True
show(net, "the same, but office checks")

net = build()
net.settle()
print("does south know a way to harbor through office?", any(65001 in p for p in net.all[65020].heard["192.0.2.0/24"].values()))
```

Put the six pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

### Check it

```text
all is well                        192.0.2.0/24   path 65010 65030
   office has heard: {65010: (65010, 65030), 65020: (65020, 65030)}
north and harbor lose their cable  192.0.2.0/24   path 65020 65030
south announces a smaller block    192.0.2.0/25   path 65020
the same, but office checks        192.0.2.0/24   path 65010 65030
does south know a way to harbor through office? False
```

- The paths are the same as in the lab.
- In the third line the path is shorter than before, and wrong.
- **Break it on purpose:** let `may_tell` always return `True`. The last line now says `True`: south has heard of a way to harbor that leads through office and its line to north. That is a route leak.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. office wants its incoming traffic to come through south. Let it put its own number into the path three times when it talks to north (*prepending*). Does it work? (It does, where it can. With one copy of office's number, harbor reaches office through north. With three, that path is longer than the one through south, so harbor switches to south. But north itself still reaches its customer office directly, because a customer's local preference beats any path length. Prepending bends the incoming traffic; it cannot command it.)
2. Let south announce exactly the same /24 instead of a /25. Who falls for it now, and why not everyone? (office does: south's path is one number long, shorter than the two numbers through north, so the false block wins. north does not: it hears the real block straight from its customer harbor, and a customer's announcement has a higher local preference than the one from its peer south. A /25 wins against everybody because it is more specific; an equal /24 wins only where the path or the preference lets it.)
3. Build 50 networks with random contracts. How many rounds does `settle` need, and how many announcements pass? (It depends on the contracts. In three runs with different seeds: 8 to 10 rounds, a few thousand announcements in all, every block reachable, and the longest path 9 or 10 numbers. The number of rounds grows with the longest path, not with the count of networks.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import random


class Counting(Internet):
    """The same internet. It counts what is said, and a network may put
    its own number into the path several times for one neighbour."""

    def __init__(self) -> None:
        super().__init__()
        self.said = 0
        self.times: dict[tuple[int, int], int] = {}     # (who, to whom)

    def settle(self) -> int:
        rounds, changed = 0, True
        while changed:
            changed, rounds = False, rounds + 1
            for a in self.all.values():
                for n in a.neighbours:
                    b = self.all[n]
                    for block in set(a.heard) | a.own | set(b.heard):
                        path = a.best(block)
                        offer = None
                        if path is not None and a.may_tell(block, n):
                            count = self.times.get((a.number, n), 1)
                            offer = (*[a.number] * count, *path)
                        if offer and (n in offer or (
                                b.checks
                                and not self.valid(block, offer[-1]))):
                            offer = None
                        old = b.heard.setdefault(block, {}).get(a.number)
                        if offer != old:
                            changed, self.said = True, self.said + 1
                            if offer:
                                b.heard[block][a.number] = offer
                            else:
                                del b.heard[block][a.number]
        return rounds


def four(kind=Internet) -> Internet:
    """The four networks of build(), in any kind of internet."""
    net = kind()
    for number, name in ((65001, "office"), (65010, "north"),
                         (65020, "south"), (65030, "harbor")):
        net.add(number, name)
    for customer in (65001, 65030):
        for provider in (65010, 65020):
            net.pays(customer, provider)
    net.all[65010].neighbours[65020] = "peer"
    net.all[65020].neighbours[65010] = "peer"
    net.all[65030].own.add("192.0.2.0/24")
    return net


def many(count: int, seed: int) -> Counting:
    """3. Three big networks that exchange for free. Every other one buys
    from one or two networks that were there before it."""
    rng = random.Random(seed)
    net = Counting()
    for i in range(count):
        net.add(64600 + i, f"n{i}").own.add(f"10.{i}.0.0/16")
        if i < 3:
            for j in range(i):
                net.all[64600 + i].neighbours[64600 + j] = "peer"
                net.all[64600 + j].neighbours[64600 + i] = "peer"
        else:
            for j in rng.sample(range(i), rng.choice((1, 2))):
                net.pays(64600 + i, 64600 + j)
    return net


if __name__ == "__main__":
    print("1. office puts its number three times in front of north")
    for times in (1, 3):
        net = four(Counting)
        net.all[65001].own.add("203.0.113.0/24")
        net.times[(65001, 65010)] = times
        net.settle()
        print(f"   {times} time(s):")
        for number in (65030, 65010, 65020):
            a = net.all[number]
            print(f"     {a.name:7} sends by", a.route("203.0.113.9")[1])

    print("2. south announces harbor's block, with the same length")
    net = four()
    net.all[65020].own.add("192.0.2.0/24")
    net.settle()
    for number in (65001, 65010):
        a = net.all[number]
        print(f"   {a.name:7} has heard {a.heard['192.0.2.0/24']}")
        print(f"   {'':7} and sends by {a.route('192.0.2.80')[1]}")

    print("3. 50 networks")
    for seed in (1, 2, 3):
        net = many(50, seed)
        rounds = net.settle()
        missing = sum(a.best(f"10.{i}.0.0/16") is None
                      for a in net.all.values() for i in range(50))
        longest = max(len(a.best(f"10.{i}.0.0/16"))
                      for a in net.all.values() for i in range(50))
        cables = sum(len(a.neighbours) for a in net.all.values()) // 2
        print(f"   {cables} contracts: {rounds} rounds, {net.said}"
              f" announcements, {missing} blocks out of reach,"
              f" longest path {longest}")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
when an announcement (block, path) arrives from a neighbour:
  if my number is in the path: throw it away
  if the signed list says that the origin may not announce it: throw it away
  note it for this neighbour
  best = the preferred kind of neighbour, then the shortest path, then a tie-breaker
  if best has changed:
    put it into the routing table
    for each neighbour that I may tell:
      send (block, my number + path)

to forward a packet: longest prefix, as always
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import ipaddress


class AS:
    """One organisation with its own number."""

    def __init__(self, number: int, name: str) -> None:
        self.number, self.name = number, name
        self.neighbours: dict[int, str] = {}                    # number -> "customer", "peer" or "provider"
        self.heard: dict[str, dict[int, tuple[int, ...]]] = {}  # block -> neighbour -> path
        self.own: set[str] = set()
        self.checks = False                                     # looks at the signed list?

    def best(self, block: str) -> tuple[int, ...] | None:
        """Who pays whom comes first. Only then comes the length of the path."""
        if block in self.own:
            return ()
        rank = {"customer": 0, "peer": 1, "provider": 2}
        options = [(rank[self.neighbours[n]], len(path), n, path) for n, path in self.heard.get(block, {}).items()]
        return min(options)[3] if options else None

    def may_tell(self, block: str, to: int) -> bool:
        """Tell everybody about my customers. Tell only my customers about the rest."""
        path = self.best(block)
        mine = path == () or self.neighbours[path[0]] == "customer"
        return mine or self.neighbours[to] == "customer"

    def route(self, address: str) -> tuple[str, tuple[int, ...]] | None:
        fits = [b for b in set(self.heard) | self.own
                if self.best(b) is not None and ipaddress.ip_address(address) in ipaddress.ip_network(b)]
        if not fits:
            return None
        block = max(fits, key=lambda b: int(b.split("/")[1]))   # the longest prefix wins, as always
        return block, self.best(block)


class Internet:
    def __init__(self) -> None:
        self.all: dict[int, AS] = {}
        self.signed: dict[str, int] = {}                        # block -> who may announce it

    def add(self, number: int, name: str) -> AS:
        self.all[number] = AS(number, name)
        return self.all[number]

    def pays(self, customer: int, provider: int) -> None:
        self.all[customer].neighbours[provider] = "provider"
        self.all[provider].neighbours[customer] = "customer"

    def valid(self, block: str, origin: int) -> bool:
        net = ipaddress.ip_network(block)
        cover = [who for b, who in self.signed.items() if net.subnet_of(ipaddress.ip_network(b))]
        return not cover or (block in self.signed and origin in cover)

    def settle(self) -> int:
        """Everybody tells everybody, until nobody has news."""
        rounds, changed = 0, True
        while changed:
            changed, rounds = False, rounds + 1
            for a in self.all.values():
                for n in a.neighbours:
                    b = self.all[n]
                    for block in set(a.heard) | a.own | set(b.heard):
                        path = a.best(block)
                        offer = (a.number, *path) if path is not None and a.may_tell(block, n) else None
                        if offer and (n in offer or (b.checks and not self.valid(block, offer[-1]))):
                            offer = None                        # my own number in the path: a loop
                        old = b.heard.setdefault(block, {}).get(a.number)
                        if offer != old:
                            changed = True
                            if offer:
                                b.heard[block][a.number] = offer
                            else:
                                del b.heard[block][a.number]
        return rounds


def build() -> Internet:
    net = Internet()
    for number, name in ((65001, "office"), (65010, "north"), (65020, "south"), (65030, "harbor")):
        net.add(number, name)
    for customer in (65001, 65030):
        for provider in (65010, 65020):
            net.pays(customer, provider)
    net.all[65010].neighbours[65020] = net.all[65020].neighbours[65010] = "peer"
    net.all[65030].own.add("192.0.2.0/24")
    return net


if __name__ == "__main__":
    def show(net: Internet, text: str) -> None:
        net.settle()
        found = net.all[65001].route("192.0.2.80")
        print(f"{text:34} {found[0]:14} path {' '.join(map(str, found[1]))}" if found else f"{text:34} no route")

    net = build()
    show(net, "all is well")
    print("   office has heard:", net.all[65001].heard["192.0.2.0/24"])

    del net.all[65010].neighbours[65030], net.all[65030].neighbours[65010]
    net.all[65010].heard["192.0.2.0/24"].pop(65030)
    show(net, "north and harbor lose their cable")

    net = build()
    net.all[65020].own.add("192.0.2.0/25")
    show(net, "south announces a smaller block")

    net = build()
    net.all[65020].own.add("192.0.2.0/25")
    net.signed["192.0.2.0/24"] = 65030
    net.all[65001].checks = net.all[65010].checks = True
    show(net, "the same, but office checks")

    net = build()
    net.settle()
    print("does south know a way to harbor through office?", any(65001 in p for p in net.all[65020].heard["192.0.2.0/24"].values()))
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| Neighbour stays in `Active` or `Connect` | TCP port 179 does not get through, or a wrong address | [netcat](/networking/tools/netcat/) to port 179. Repair: open 179, or correct the `neighbor` address |
| Neighbour goes up and down | Wrong password, too many announcements, or an unstable line | The router's log. Repair: match the password, raise the prefix limit, or fix the line |
| Neighbour is up with 0 blocks | A filter, or the other side announces nothing | `show ip bgp neighbor ADDR` for the counts, and compare what they say they send with what you see. Repair: loosen the inbound filter |
| A more specific block you did not expect | A hijack, or a customer that leaks | `show ip bgp BLOCK` for the path and the origin. Repair: a prefix-list that drops blocks smaller than /24, and RPKI |
| Traffic suddenly goes through another continent | A leak: somebody announced what they should not | Compare the AS path with yesterday's. Repair: an export filter, so that only customers and your own blocks go to peers and providers |
| You get the traffic by the wrong line | The far side chose that path | You cannot order it. Prepend on the line you want less, and ask the other side to set a local preference |
| Your block has disappeared everywhere | You stopped announcing it, or an upstream filters it | A looking glass, then your own router. Repair: announce it again, or ask the upstream |

## The paper behind this

{% include paper.html id="gao-2001" %}

## Check yourself

<details class="check">
<summary>A network hears of a block from a customer, with a path of 5 networks, and from a provider, with a path of 2. Which does it use?</summary>
<p>Nearly always the customer's. It earns money there and pays for the other. The preference is looked at before the length.</p>
</details>

<details class="check">
<summary>Why does BGP pass on the whole path and not just a number of hops?</summary>
<p>With the list, each network can see whether it is itself in it, and so avoid a loop. It can also apply rules such as "never through that network".</p>
</details>

<details class="check">
<summary>harbor discovers the hijack of its /24 by a false /25. RPKI is not in place. What can it do in the next ten minutes?</summary>
<p>Announce 192.0.2.0/25 and 192.0.2.128/25 itself. Then the prefixes are equally long, and at least the networks nearer to harbor come back. It should also call south and its providers. (Announcements smaller than /24 are filtered by most networks in reality, so owners of a /24 have a hard time, and attackers of one too.)</p>
</details>

<details class="check">
<summary>In 2021 a large social network disappeared from the internet for six hours, and its staff could not even enter the buildings. The first step was a faulty command that withdrew its BGP routes. Why did the DNS fail as well?</summary>
<p>Its DNS servers were in the same address blocks. With no route to them, nobody in the world could look up the names. And the tools and door locks inside used the same names. One layer took all the others with it.</p>
</details>
