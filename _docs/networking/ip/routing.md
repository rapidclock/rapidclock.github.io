---
title: "Routing"
description: No router knows the way. Each knows only the next step, and picks it with one rule. Read a routing table, predict where a packet goes, and never again forget that the answer needs a route too.
level: Beginner
time: 25 min
prereqs:
  - /networking/ip/addresses-and-subnets/
next:
  - /networking/ip/icmp/
  - /networking/ip/nat/
  - /networking/ip/ospf/
---

## The problem

A packet from the laptop crosses four routers to reach web. Nobody has drawn it a map. The laptop has never heard of the providers. The first router has never heard of the last one. And if you ask each of them for "the route to 192.0.2.80", not one can tell you.

And still the packet arrives, a million times out of a million. **How does something get to the right place when nobody involved knows the way?**

## Building the idea

### Step 1: Only the next step

Think of asking for directions in a strange town. The first person says "I don't know that street, but go to the station and ask there". At the station someone says "over the bridge, then ask again". Nobody knew the way. Everybody knew a better place to ask.

Routing works like that. Each machine has a **routing table**. Each line says: *for addresses in this block, give the packet to that neighbour*. The neighbour is called the **next hop** or gateway.

Your laptop's table has two lines:

```text
192.168.10.0/24   directly, on eth0
default           via 192.168.10.1
```

"My own street I know. For anything else, ask the router." That is enough to reach four billion addresses.

### Step 2: The most specific line wins

Lines may overlap. A laptop with a VPN has something like this:

| Block | Next |
| --- | --- |
| 0.0.0.0/0 | home router |
| 10.0.0.0/8 | VPN tunnel |
| 10.20.0.0/16 | the branch office |
| 10.20.30.0/24 | a test lab |

Where does a packet for 10.20.30.40 go? All four lines cover it. The rule is: **the line with the longest prefix wins**, because it is the most specific. "The test lab" says more about this address than "the company". This is **longest prefix match**, and it is the only rule. The order of the lines means nothing.

The **default route**, 0.0.0.0/0, compares zero bits. So it covers every address, and loses against every other line. It is the answer when there is no better one.

If no line matches at all, the packet is dropped, and the sender is told: *network unreachable*. That message always means a table without a matching line.

### Step 3: Where the lines come from

- **Connected.** Give a card the address 192.168.10.1/24, and the machine adds the line for 192.168.10.0/24 itself.
- **Static.** A person types it. Fine for a small network, and it never changes, which is its strength and its weakness.
- **From DHCP.** Your laptop's default route.
- **Learned.** Routers talk to each other and work it out: [OSPF](/networking/ip/ospf/) inside an organisation, [BGP](/networking/ip/bgp/) between them.

If two sources offer the same block, the machine prefers the one with the lower **metric**, a number that means cost. The metric decides only between lines of equal length. A longer prefix always wins, whatever its metric.

### Step 4: A router is a machine that passes packets on

What makes a Linux computer a router? One setting. By default, a machine that receives a packet for another address drops it. With `net.ipv4.ip_forward = 1` it looks in its table and passes it on, with the TTL one lower.

That is all. Forgetting this setting is the most common mistake when people build a router themselves.

### Step 5: The answer needs a route too

Here is the step that people forget, and it is behind a large part of all routing faults.

Every router decides on its own, for each packet, and only by its destination. The reply is a new packet with a different destination: you. It is decided on by the same routers with *other lines* of their tables. Nothing connects the two directions.

Take away the provider's line for the office, and look at what happens. The ping travels all the way to web. web answers. The answer reaches the provider, which does not know where the office is, and drops it. From the laptop you see "no reply", exactly as if the packet had never arrived.

**"No reply" never tells you which direction is broken.** You have to look at the far end, or in the middle, with tcpdump: did the request get there?

It also happens quietly every day that the two directions take different routes. This is **asymmetric routing**. It is harmless for routers. It is fatal for a firewall which sees only one half of a conversation.

### Step 6: Loops

If router A thinks that B is the way, and B thinks that A is, the packet goes back and forth until its [TTL](/networking/ip/the-ip-packet/) runs out. No single table looks wrong. You only see it when you compare them, or with a traceroute that shows the same two addresses again and again.

## What people get wrong

- **"The first matching line is used."** That is how firewalls work. A routing table uses the most specific one.
- **"The sender chooses the route."** It chooses the first hop. Every router then chooses the next.
- **"Traceroute shows the route."** It shows the way there. The way back may be different, and nobody shows you that.
- **"The router keeps track of my connection."** A plain router has no memory. A firewall and a router that does [NAT](/networking/ip/nat/) have.
- **"My machine needs a route to every network."** It needs one default route. Only when you have two ways out does it get interesting.

## Try it yourself

{% include viz.html type="route-lookup" title="Which line wins" %}

1. Look up `10.20.30.40`. Count how many lines match.
2. Change the last number to 7. One line decides about a single machine.
3. Try `8.8.8.8`, and `10.21.0.1`. Predict the answer first.
4. Choose **the office router**, and look up `192.168.30.9`. There is no such network in the office. Where does the packet go, and what will its new owner say?

Now the whole path, with something wrong:

{% include viz.html type="packet-walk" to="web" fault="back" title="The way there, and the way back" %}

1. Play it, and see where the reply dies.
2. Set the fault to **A routing loop**, and watch the TTL.

## See it for real

Four tables, and not one of them contains the whole way. The office router:

```text
gw$ ip route
default via 203.0.113.1 dev eth2
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.1
192.168.20.0/24 dev eth1 proto kernel scope link src 192.168.20.1
203.0.113.0/29 dev eth2 proto kernel scope link src 203.0.113.2
```

The first provider, which knows both the office and the data centre:

```text
isp1$ ip route
192.0.2.0/24 via 198.51.100.2 dev eth1
198.51.100.0/30 dev eth1 proto kernel scope link src 198.51.100.1
203.0.113.0/29 dev eth0 proto kernel scope link src 203.0.113.1
```

The second. Its last line is the way back to the office:

```text
isp2$ ip route
192.0.2.0/24 dev eth1 proto kernel scope link src 192.0.2.1
198.51.100.0/30 dev eth0 proto kernel scope link src 198.51.100.2
203.0.113.0/29 via 198.51.100.1 dev eth0
```

Ask any machine what it would do with an address:

```text
gw$ ip route get 192.168.20.5
192.168.20.5 dev eth1 src 192.168.20.1 uid 0
```

```text
gw$ ip route get 8.8.8.8
8.8.8.8 via 203.0.113.1 dev eth2 src 203.0.113.2 uid 0
```

And here is a small mystery with a lesson. The laptop pings 192.168.30.9, which exists nowhere:

```text
laptop$ ping -c 1 -W 1 192.168.30.9
PING 192.168.30.9 (192.168.30.9) 56(84) bytes of data.
From 203.0.113.1 icmp_seq=1 Destination Net Unreachable
```

The error comes from 203.0.113.1. That is the internet provider. The office router had no line for 192.168.30.x, so it used its default route and sent a packet for a private address out to the world. The provider had no line either, and no default, and said so. A tidy network has a line for its own private ranges that throws such packets away.

Now the fault from Step 5. `break return-route` removes the second provider's way back:

```text
laptop$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2006ms
```

```text
laptop$ traceroute -n -q 1 -w 1 -m 12 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 12 hops max, 60 byte packets
 1  192.168.10.1  2.217 ms
 2  203.0.113.1  8.146 ms
 3  *
 4  *
 5  *
 6  *
 7  *
 8  *
 9  *
10  *
11  *
12  *
```

The first two hops answer, and then there is nothing. It looks as if the packets stop at the second provider. They do not. Here is web at the same moment, while the laptop tries to open a page:

```text
web$ tcpdump -n -i eth0 net 203.0.113.0/24
22:38:55.794095 IP 203.0.113.2.52646 > 192.0.2.80.80: Flags [S], seq 3284637040, win 64240, options [mss 1460,sackOK,TS val 515613170 ecr 0,nop,wscale 7], length 0
22:38:55.794495 IP 192.0.2.80.80 > 203.0.113.2.52646: Flags [S.], seq 1026675636, ack 3284637041, win 65160, options [mss 1460,sackOK,TS val 2226931368 ecr 515613170,nop,wscale 7], length 0
22:38:56.837747 IP 203.0.113.2.52646 > 192.0.2.80.80: Flags [S], seq 3284637040, win 64240, options [mss 1460,sackOK,TS val 515614215 ecr 0,nop,wscale 7], length 0
22:38:56.837956 IP 192.0.2.80.80 > 203.0.113.2.52646: Flags [S.], seq 1042981644, ack 3284637041, win 65160, options [mss 1460,sackOK,TS val 2226932411 ecr 515614215,nop,wscale 7], length 0
```

The requests arrive, and web answers each one. The answers are lost on the way back.

## Build it by hand

You will build a routing table with the longest-match rule, connect five routers, and break them in the two classic ways. It is about 85 lines.

### Build 1: A table

```python
def number(text: str) -> int:
    a, b, c, d = (int(p) for p in text.split("."))
    return a << 24 | b << 16 | c << 8 | d


class Table:
    def __init__(self, *routes: tuple[str, str]) -> None:
        self.routes = []
        for block, via in routes:
            address, length = block.split("/")
            self.routes.append((number(address), int(length), via, block))
```

### Build 2: Look up

```python
def lookup(self, address: str) -> tuple[str, str] | None:
    """The most specific line that covers the address."""
    best = None
    for start, length, via, block in self.routes:
        shift = 32 - length
        if number(address) >> shift == start >> shift and (best is None or length > best[0]):
            best = (length, via, block)
    return best and (best[1], best[2])
```

`>> shift` pushes the machine bits out on the right, so that only the network part is compared. For /0 everything is pushed out, zero equals zero, and the line always matches. The default route needs no special case.

### Build 3: Follow a packet

```python
class Router:
    def __init__(self, name: str, addresses: list[str], table: Table) -> None:
        self.name, self.addresses, self.table = name, addresses, table


def journey(routers: dict[str, Router], start: str, destination: str, ttl: int = 8) -> list[str]:
    """Follow one packet. Every router decides for itself."""
    here, seen = routers[start], [start]
    while destination not in here.addresses:
        found = here.table.lookup(destination)
        if found is None:
            return seen + ["no route"]
        via = found[0]
        target = destination if via == "direct" else via
        nexthop = next((r for r in routers.values() if target in r.addresses), None)
        if nexthop is None:
            return seen + ["nobody answers"]
        ttl -= 1
        if ttl == 0:
            return seen + ["TTL ran out"]
        here = nexthop
        seen.append(here.name)
    return seen
```

There is no variable for "the route" in this function. There is only `here`, and a table lookup in each round.

### Build 4: There and back

```python
def there_and_back(routers: dict[str, Router], a: str, b: str) -> None:
    out = journey(routers, a, routers[b].addresses[0])
    print("  there:", " > ".join(out))
    if out[-1] == b:
        back = journey(routers, b, routers[a].addresses[0])
        print("  back: ", " > ".join(back))
        print("  ping: ", "works" if back[-1] == a else "no reply")
    else:
        print("  ping:  no reply")
```

### Build 5: A small internet

```python
def lab() -> dict[str, Router]:
    make = lambda name, addresses, *routes: Router(name, addresses, Table(*routes))
    return {r.name: r for r in [
        make("laptop", ["10.1.1.20"], ("10.1.1.0/24", "direct"), ("0.0.0.0/0", "10.1.1.1")),
        make("gw", ["10.1.1.1", "10.9.1.2"], ("10.1.1.0/24", "direct"), ("10.9.1.0/30", "direct"), ("0.0.0.0/0", "10.9.1.1")),
        make("isp", ["10.9.1.1", "10.9.2.1"], ("10.9.1.0/30", "direct"), ("10.9.2.0/30", "direct"), ("10.1.1.0/24", "10.9.1.2"), ("10.5.0.0/16", "10.9.2.2")),
        make("edge", ["10.9.2.2", "10.5.1.1"], ("10.9.2.0/30", "direct"), ("10.5.1.0/24", "direct"), ("0.0.0.0/0", "10.9.2.1")),
        make("web", ["10.5.1.80"], ("10.5.1.0/24", "direct"), ("0.0.0.0/0", "10.5.1.1")),
    ]}
```

### Build 6: Break it

```python
vpn = Table(("0.0.0.0/0", "home router"), ("10.0.0.0/8", "tunnel"), ("10.20.0.0/16", "branch"), ("10.20.30.0/24", "lab"))
for address in ("8.8.8.8", "10.7.7.7", "10.20.5.5", "10.20.30.40"):
    print(f"{address:12} goes to {vpn.lookup(address)[0]:12} because of {vpn.lookup(address)[1]}")

print("\neverything in order")
there_and_back(lab(), "laptop", "web")

print("the provider has no route back to the office")
net = lab()
net["isp"].table.routes = [r for r in net["isp"].table.routes if r[3] != "10.1.1.0/24"]
there_and_back(net, "laptop", "web")

print("two routers point at each other")
net = lab()
net["edge"].table = Table(("0.0.0.0/0", "10.9.2.1"))
there_and_back(net, "laptop", "web")
```

### Check it

```text
8.8.8.8      goes to home router  because of 0.0.0.0/0
10.7.7.7     goes to tunnel       because of 10.0.0.0/8
10.20.5.5    goes to branch       because of 10.20.0.0/16
10.20.30.40  goes to lab          because of 10.20.30.0/24

everything in order
  there: laptop > gw > isp > edge > web
  back:  web > edge > isp > gw > laptop
  ping:  works
the provider has no route back to the office
  there: laptop > gw > isp > edge > web
  back:  web > edge > isp > no route
  ping:  no reply
two routers point at each other
  there: laptop > gw > isp > edge > isp > edge > isp > edge > TTL ran out
  ping:  no reply
```

- In the second case, the way there is complete, and still there is no reply.
- In the third, `isp` and `edge` take turns until the TTL is used up.
- **Break it on purpose:** change `length > best[0]` to `length < best[0]`. The least specific line wins now, so everything takes the default route, and even the last router sends packets for its own neighbour back to the provider.

### Take it further

1. Real routers have a million lines. Replace the list with a binary tree, in which each step looks at one bit of the address. How many steps does a lookup take at most?
2. Add a second provider and a metric for each line. What should happen when a link breaks?
3. Let the laptop have two cards, a cable and Wi-Fi, both with a default route. Which one is used, and which source address do the packets carry?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
for each packet that is not for me:
  best = none
  for each line in the table:
    if the first line.length bits of the destination match the line:
      if line.length > best.length: best = line
  if best is none: drop, tell the sender "network unreachable"
  lower the TTL; if 0: drop, tell the sender
  next = best.gateway, or the destination itself if directly connected
  find next's hardware address, and send
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
def number(text: str) -> int:
    a, b, c, d = (int(p) for p in text.split("."))
    return a << 24 | b << 16 | c << 8 | d


class Table:
    def __init__(self, *routes: tuple[str, str]) -> None:
        self.routes = []
        for block, via in routes:
            address, length = block.split("/")
            self.routes.append((number(address), int(length), via, block))

    def lookup(self, address: str) -> tuple[str, str] | None:
        """The most specific line that covers the address."""
        best = None
        for start, length, via, block in self.routes:
            shift = 32 - length
            if number(address) >> shift == start >> shift and (best is None or length > best[0]):
                best = (length, via, block)
        return best and (best[1], best[2])


class Router:
    def __init__(self, name: str, addresses: list[str], table: Table) -> None:
        self.name, self.addresses, self.table = name, addresses, table


def journey(routers: dict[str, Router], start: str, destination: str, ttl: int = 8) -> list[str]:
    """Follow one packet. Every router decides for itself."""
    here, seen = routers[start], [start]
    while destination not in here.addresses:
        found = here.table.lookup(destination)
        if found is None:
            return seen + ["no route"]
        via = found[0]
        target = destination if via == "direct" else via
        nexthop = next((r for r in routers.values() if target in r.addresses), None)
        if nexthop is None:
            return seen + ["nobody answers"]
        ttl -= 1
        if ttl == 0:
            return seen + ["TTL ran out"]
        here = nexthop
        seen.append(here.name)
    return seen


def there_and_back(routers: dict[str, Router], a: str, b: str) -> None:
    out = journey(routers, a, routers[b].addresses[0])
    print("  there:", " > ".join(out))
    if out[-1] == b:
        back = journey(routers, b, routers[a].addresses[0])
        print("  back: ", " > ".join(back))
        print("  ping: ", "works" if back[-1] == a else "no reply")
    else:
        print("  ping:  no reply")


def lab() -> dict[str, Router]:
    make = lambda name, addresses, *routes: Router(name, addresses, Table(*routes))
    return {r.name: r for r in [
        make("laptop", ["10.1.1.20"], ("10.1.1.0/24", "direct"), ("0.0.0.0/0", "10.1.1.1")),
        make("gw", ["10.1.1.1", "10.9.1.2"], ("10.1.1.0/24", "direct"), ("10.9.1.0/30", "direct"), ("0.0.0.0/0", "10.9.1.1")),
        make("isp", ["10.9.1.1", "10.9.2.1"], ("10.9.1.0/30", "direct"), ("10.9.2.0/30", "direct"), ("10.1.1.0/24", "10.9.1.2"), ("10.5.0.0/16", "10.9.2.2")),
        make("edge", ["10.9.2.2", "10.5.1.1"], ("10.9.2.0/30", "direct"), ("10.5.1.0/24", "direct"), ("0.0.0.0/0", "10.9.2.1")),
        make("web", ["10.5.1.80"], ("10.5.1.0/24", "direct"), ("0.0.0.0/0", "10.5.1.1")),
    ]}


if __name__ == "__main__":
    vpn = Table(("0.0.0.0/0", "home router"), ("10.0.0.0/8", "tunnel"), ("10.20.0.0/16", "branch"), ("10.20.30.0/24", "lab"))
    for address in ("8.8.8.8", "10.7.7.7", "10.20.5.5", "10.20.30.40"):
        print(f"{address:12} goes to {vpn.lookup(address)[0]:12} because of {vpn.lookup(address)[1]}")

    print("\neverything in order")
    there_and_back(lab(), "laptop", "web")

    print("the provider has no route back to the office")
    net = lab()
    net["isp"].table.routes = [r for r in net["isp"].table.routes if r[3] != "10.1.1.0/24"]
    there_and_back(net, "laptop", "web")

    print("two routers point at each other")
    net = lab()
    net["edge"].table = Table(("0.0.0.0/0", "10.9.2.1"))
    there_and_back(net, "laptop", "web")
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check |
| --- | --- | --- |
| `Network is unreachable`, at once | No line matches. Usually no default route | [ip route](/networking/tools/ip/) |
| `Destination Net Unreachable` from some router | *That* router has no line | The address behind "From" |
| No reply, traceroute stops in the middle | A dropped packet, there **or** back | tcpdump at the far end |
| The same two routers in turn | A loop | [traceroute](/networking/tools/traceroute/) |
| With the VPN on, one site is unreachable | The VPN has brought a more specific line | `ip route get ADDRESS` before and after |
| A new router passes nothing on | Forwarding is off | `sysctl net.ipv4.ip_forward` |

## Check yourself

<details class="check">
<summary>A table has 10.0.0.0/8 via A with metric 10, and 10.1.0.0/16 via B with metric 500. Where does a packet for 10.1.2.3 go?</summary>
<p>To B. The longer prefix wins, and the metric is not even looked at. It would only decide between two lines with the same /16.</p>
</details>

<details class="check">
<summary>From the office you can ping the file server in the new branch, but its people say they cannot ping you. Is that possible?</summary>
<p>If your ping gets a reply, packets travel in both directions, so routing works both ways between those two addresses. Look at something that treats the directions differently: a firewall that lets answers in but not new requests, or your own laptop's firewall dropping pings.</p>
</details>

<details class="check">
<summary>You add a new network, 192.168.50.0/24, behind a second router. Machines there can send packets out, but never get an answer. What did you forget?</summary>
<p>The way back. The main router does not know that 192.168.50.0/24 is behind the second one. It sends the answers along its default route, to the internet. Add a line: 192.168.50.0/24 via the second router.</p>
</details>

<details class="check">
<summary>Why can your laptop reach a million networks with two lines, when a provider's router needs a million?</summary>
<p>Your laptop has only one way out, so "everything else" is a complete answer. A provider has many neighbours, and has to know which networks are behind which of them.</p>
</details>
