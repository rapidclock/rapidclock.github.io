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

A packet from the laptop crosses three routers to reach web. Nobody has drawn it a map. The laptop has never heard of the providers. The first router has never heard of the last one. And if you ask each of them for "the route to 192.0.2.80", not one can tell you.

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

Where does a packet for 10.20.30.40 go? All four lines cover it. The rule is: **the line with the longest prefix wins**, because it is the most specific. "The test lab" says more about this address than "the company". This is **longest prefix match**, and it comes before every other rule. The order of the lines means nothing.

The **default route**, 0.0.0.0/0, compares zero bits. So it covers every address, and loses against every other line. It is the answer when there is no better one.

If no line matches at all, the packet is dropped, and the sender is told: *network unreachable*. That message nearly always means a table without a matching line. (A firewall can be told to send it too.)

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

Three routers, three tables, and not one of them contains the whole way. The office router:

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

Each line answers Step 3's question, where it came from, in its own words:

| In the line | It means |
| --- | --- |
| `via 203.0.113.1` | Give the packet to this neighbour |
| `dev eth2` | Through this card |
| `scope link` | No neighbour needed: the block is on this cable |
| `proto kernel` | The kernel wrote the line itself, when the card got its address. This is "connected" |
| no `proto` at all | Somebody typed it with `ip route add`. Here it was the lab's script |
| `proto static` | The system's network settings wrote it, from a file that a person filled in |
| `proto dhcp` | It came with the address from DHCP |
| `proto ospf`, `proto bgp` | A routing program learned it from other routers |
| `metric 100` | The cost. It decides only between two lines for the same block |

Ask any machine what it would do with an address:

```text
gw$ ip route get 192.168.20.5
192.168.20.5 dev eth1 src 192.168.20.1 uid 0
    cache
```

```text
gw$ ip route get 8.8.8.8
8.8.8.8 via 203.0.113.1 dev eth2 src 203.0.113.2 uid 0
    cache
```

And here is a small mystery with a lesson. The laptop pings 192.168.30.9, which exists nowhere:

```text
laptop$ ping -c 1 -W 1 192.168.30.9
PING 192.168.30.9 (192.168.30.9) 56(84) bytes of data.
From 203.0.113.1 icmp_seq=1 Destination Net Unreachable
```

(On this page, the summary at the end of a ping is left out where it says nothing new.) The error comes from 203.0.113.1. That is the internet provider. The office router had no line for 192.168.30.x, so it used its default route and sent a packet for a private address out to the world. The provider had no line either, and no default, and said so. A tidy network has a line for its own private ranges that throws such packets away.

### Change a table yourself

So make the office tidy. One line on the office router says "whatever in 192.168.x.x has no better line does not exist":

```text
gw$ ip route add unreachable 192.168.0.0/16
gw$ ip route
default via 203.0.113.1 dev eth2
unreachable 192.168.0.0/16
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.1
192.168.20.0/24 dev eth1 proto kernel scope link src 192.168.20.1
203.0.113.0/29 dev eth2 proto kernel scope link src 203.0.113.2
laptop$ ping -c 1 -W 1 192.168.30.9
PING 192.168.30.9 (192.168.30.9) 56(84) bytes of data.
From 192.168.10.1 icmp_seq=1 Destination Host Unreachable
laptop$ ping -c 1 192.168.20.5
64 bytes from 192.168.20.5: icmp_seq=1 ttl=63 time=2.77 ms
```

The error comes from the office's own router now, and nothing leaves the building. The file server still answers, although 192.168.20.5 lies inside 192.168.0.0/16 as well: its /24 is the longer prefix, and wins. That is Step 2 at work. Take the line out again with `ip route del unreachable 192.168.0.0/16`.

The three commands for ordinary lines are `add`, `replace` and `del`:

```text
laptop$ ip route add 192.168.30.0/24 via 192.168.10.1 proto static metric 50
laptop$ ip route
default via 192.168.10.1 dev eth0
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.20
192.168.30.0/24 via 192.168.10.1 dev eth0 proto static metric 50
laptop$ ip route replace 192.168.30.0/24 via 192.168.10.30 proto static metric 50
laptop$ ip route get 192.168.30.9
192.168.30.9 via 192.168.10.30 dev eth0 src 192.168.10.20 uid 0
    cache
laptop$ ip route del 192.168.30.0/24
```

`add` refuses if the line exists. `replace` changes the line if it exists and adds it if not, which makes it the safer habit. But to Linux it is the same line only if the block **and** the metric are the same. Without `metric 50`, the `replace` above would have left the old line where it was and written a second one. So give `replace` the metric that `ip route` shows, and look at the table afterwards. For a new line of your own, you need neither `proto static` nor a metric. They are there to show you where these words in other people's tables come from.

Two lines for the same block, and the metric decides:

```text
laptop$ ip route add default via 192.168.10.30 metric 200
laptop$ ip route
default via 192.168.10.1 dev eth0
default via 192.168.10.30 dev eth0 metric 200
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.20
laptop$ ip route get 192.0.2.80
192.0.2.80 via 192.168.10.1 dev eth0 src 192.168.10.20 uid 0
    cache
laptop$ ip route del default via 192.168.10.30
```

The first default has no metric, which counts as 0, and so it wins. And one error that you will meet: a next hop has to be a neighbour.

```text
laptop$ ip route add 192.168.30.0/24 via 192.168.99.1
Error: Nexthop has invalid gateway.
```

The laptop has no line that makes 192.168.99.1 a neighbour, so it could never hand a packet to it. What you type with `ip route` is gone after a restart, and also when the card is switched off and on. Where the lasting settings are is on [IP Addresses and Subnets](/networking/ip/addresses-and-subnets/).

### The one setting that makes a router

Step 4, on the office router. Switch forwarding off:

```text
gw$ sysctl net.ipv4.ip_forward
net.ipv4.ip_forward = 1
gw$ sysctl -w net.ipv4.ip_forward=0
net.ipv4.ip_forward = 0
laptop$ ping -c 1 -W 1 192.168.10.1
64 bytes from 192.168.10.1: icmp_seq=1 ttl=64 time=1.05 ms
laptop$ ping -c 2 -W 1 192.168.20.5
PING 192.168.20.5 (192.168.20.5) 56(84) bytes of data.

--- 192.168.20.5 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1037ms
```

The router itself answers, and nothing behind it does: not the file server in the next room, and not the internet. There is no error message either. A machine that does not forward is not a router that says no. It is a machine that received a packet for somebody else, and it drops such packets without a word. Switch it on again:

```text
gw$ sysctl -w net.ipv4.ip_forward=1
net.ipv4.ip_forward = 1
laptop$ ping -c 1 192.0.2.80
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=59.7 ms
```

`sysctl -w` lasts until the restart as well. To keep it, the line `net.ipv4.ip_forward = 1` goes into a file in `/etc/sysctl.d/`. IPv6 has its own switch, `net.ipv6.conf.all.forwarding`.

### The way back is missing

Now the fault from Step 5. `sudo ./netlab.sh break return-route` removes the second provider's way back:

```text
laptop$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2078ms
```

```text
laptop$ traceroute -n -q 1 -w 1 -m 6 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  192.168.10.1  2.019 ms
 2  203.0.113.1  5.973 ms
 3  *
 4  *
 5  *
 6  *
```

The first two hops answer, and then there is nothing. It looks as if the packets stop at the second provider. They do not. Hop 3 is silent for the same reason as web: its own message to the laptop needs the way back that is missing. **A star in a traceroute means "no answer came back", never "the packet did not get there".** Here is web at the same moment, while the laptop tries to open a page for three seconds (`curl -m 3 http://192.0.2.80/`):

```text
web$ tcpdump -n -i eth0 net 203.0.113.0/24
05:45:34.112695 IP 203.0.113.2.60856 > 192.0.2.80.80: Flags [S], seq 543232306, win 64240, options [mss 1460,sackOK,TS val 1550133376 ecr 0,nop,wscale 7], length 0
05:45:34.113482 IP 192.0.2.80.80 > 203.0.113.2.60856: Flags [S.], seq 978732396, ack 543232307, win 65160, options [mss 1460,sackOK,TS val 3468867217 ecr 1550133376,nop,wscale 7], length 0
05:45:35.148191 IP 203.0.113.2.60856 > 192.0.2.80.80: Flags [S], seq 543232306, win 64240, options [mss 1460,sackOK,TS val 1550134411 ecr 0,nop,wscale 7], length 0
05:45:35.148464 IP 192.0.2.80.80 > 203.0.113.2.60856: Flags [S.], seq 994906976, ack 543232307, win 65160, options [mss 1460,sackOK,TS val 3468868252 ecr 1550134411,nop,wscale 7], length 0
05:45:36.170461 IP 203.0.113.2.60856 > 192.0.2.80.80: Flags [S], seq 543232306, win 64240, options [mss 1460,sackOK,TS val 1550135435 ecr 0,nop,wscale 7], length 0
05:45:36.170755 IP 192.0.2.80.80 > 203.0.113.2.60856: Flags [S.], seq 1010879940, ack 543232307, win 65160, options [mss 1460,sackOK,TS val 3468869274 ecr 1550135435,nop,wscale 7], length 0
```

The requests arrive, one a second, and web answers each one. The answers are lost on the way back.

So follow the answer. It is addressed to 203.0.113.2, and its first stop is web's router, isp2. Ask that router what it would do with it:

```text
isp2$ ip route get 203.0.113.2
RTNETLINK answers: Network is unreachable
isp2$ ip route
192.0.2.0/24 dev eth1 proto kernel scope link src 192.0.2.1
198.51.100.0/30 dev eth0 proto kernel scope link src 198.51.100.2
```

There is the place. The table has no line for the office's block, and no default. Compare it with the healthy table above: the third line is gone. Put it back, and prove it:

```text
isp2$ ip route add 203.0.113.0/29 via 198.51.100.1
laptop$ ping -c 2 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=24.6 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=24.5 ms
```

`sudo ./netlab.sh check` ends with `All 18 tests pass, so the fault is repaired.` This is the method for every "no reply": **find out with tcpdump whether the request arrives. If it does, walk the way back, and ask each router `ip route get` for the address that the answer is going to.**

### Now you: a network behind the desk

Somebody in the office sets up a small test network, 192.168.50.0/24, with the desk as its router. In the lab you can do that in two lines. `lab` is a card without a cable, which only exists inside the desk and stands for the new network:

```text
desk$ ip link add lab type dummy; ip addr add 192.168.50.1/24 dev lab; ip link set lab up
desk$ sysctl -w net.ipv4.ip_forward=1
net.ipv4.ip_forward = 1
desk$ ping -c 2 -W 1 -I 192.168.50.1 192.168.20.5
PING 192.168.20.5 (192.168.20.5) from 192.168.50.1 : 56(84) bytes of data.

--- 192.168.20.5 ping statistics ---
2 packets transmitted, 0 received, 100% packet loss, time 1038ms
```

`-I 192.168.50.1` sends the ping with the new network's address as the sender. The file server does not answer. An ordinary ping from the desk works.

Three questions, in this order. Does the request arrive? Where does each machine on the way back send the answer? Which one of them is wrong, and what one line repairs it?

<details class="solution" markdown="1">
<summary>Find it, repair it, prove it</summary>

The request arrives, and the file server answers it. Record in a second terminal while you ping:

```text
files$ tcpdump -t -n -i eth0 icmp
IP 192.168.50.1 > 192.168.20.5: ICMP echo request, id 14482, seq 1, length 64
IP 192.168.20.5 > 192.168.50.1: ICMP echo reply, id 14482, seq 1, length 64
```

So it is the way back. Ask each machine on it, beginning with the one that answers:

```text
files$ ip route get 192.168.50.1
192.168.50.1 via 192.168.20.1 dev eth0 src 192.168.20.5 uid 0
    cache
gw$ ip route get 192.168.50.1
192.168.50.1 via 203.0.113.1 dev eth2 src 203.0.113.2 uid 0
    cache
```

files is right: everything that it does not know goes to gw. gw is wrong. It has no line for the new network, so its default route sends the answer out to the provider. Nobody had told it that the desk is a router now:

```text
gw$ ip route add 192.168.50.0/24 via 192.168.10.30
desk$ ping -c 2 -W 1 -I 192.168.50.1 192.168.20.5
PING 192.168.20.5 (192.168.20.5) from 192.168.50.1 : 56(84) bytes of data.
64 bytes from 192.168.20.5: icmp_seq=1 ttl=63 time=1.49 ms
64 bytes from 192.168.20.5: icmp_seq=2 ttl=63 time=1.11 ms
```

The fault in the exercise before announced itself: isp2 said `Network is unreachable`. This one does not. gw has an answer to everything, because it has a default route, and the answer is wrong. **A machine with a default route never says that a line is missing. It sends the packet in a wrong direction.** If an error comes at all, it comes from a stranger further on, as it did for 192.168.30.9 above. So do not wait for an error. Read where the answer goes, and compare it with the map.

`sudo ./netlab.sh fix` takes the test network away again.

</details>

### A loop

`sudo ./netlab.sh break loop` is Step 6:

```text
laptop$ ping -c 2 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
From 203.0.113.1 icmp_seq=1 Time to live exceeded
From 203.0.113.1 icmp_seq=2 Time to live exceeded
```

```text
laptop$ traceroute -n -q 1 -w 1 -m 8 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 8 hops max, 60 byte packets
 1  192.168.10.1  0.972 ms
 2  203.0.113.1  5.182 ms
 3  198.51.100.2  24.094 ms
 4  203.0.113.1  23.725 ms
 5  198.51.100.2  42.455 ms
 6  203.0.113.1  42.616 ms
 7  198.51.100.2  60.269 ms
 8  203.0.113.1  61.438 ms
```

A ping that ends in `Time to live exceeded`, and a traceroute with the same two addresses in turn. The two routers are isp1 (203.0.113.1) and isp2 (198.51.100.2). One of them sends the packet the wrong way, and the traceroute cannot say which: from outside, a loop looks the same from both ends. So ask both, and hold each answer against the map:

```text
isp1$ ip route get 192.0.2.80
192.0.2.80 via 198.51.100.2 dev eth1 src 198.51.100.1 uid 0
    cache
isp2$ ip route get 192.0.2.80
192.0.2.80 via 198.51.100.1 dev eth0 src 198.51.100.2 uid 0
    cache
isp2$ ip route
192.0.2.0/24 dev eth1 proto kernel scope link src 192.0.2.1
192.0.2.80 via 198.51.100.1 dev eth0
198.51.100.0/30 dev eth0 proto kernel scope link src 198.51.100.2
203.0.113.0/29 via 198.51.100.1 dev eth0
```

isp1 hands it to isp2. On the map, web is behind isp2, so that is right. isp2 hands it back to isp1, although web is on isp2's own cable. That is wrong, so the fault is here. The second line of its table is why: a line for this one address, a /32, which `ip route` prints without its length. It is the longest prefix there is, so it beats the correct /24 above it. Delete it:

```text
isp2$ ip route del 192.0.2.80/32
isp2$ ip route get 192.0.2.80
192.0.2.80 dev eth1 src 192.0.2.1 uid 0
    cache
```

No `via` any more: web is a neighbour again, and `check` passes.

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

A method for `Table`. It goes below `__init__`, indented in the same way:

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
        if len(seen) > 1:                # a router takes one off, the sender does not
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

Put the six pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 6 inside `if __name__ == "__main__":`.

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
  there: laptop > gw > isp > edge > isp > edge > isp > edge > isp > TTL ran out
  ping:  no reply
```

- In the second case, the way there is complete, and still there is no reply.
- In the third, `isp` and `edge` take turns until the TTL is used up.
- **Break it on purpose:** change `length > best[0]` to `length < best[0]`. The least specific line wins now, so everything takes the default route, and even the last router sends packets for its own neighbour back to the provider.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Real routers have a million lines. Replace the list with a binary tree, in which each step looks at one bit of the address. How many steps does a lookup take at most? (32, one for each bit, whether the table has four lines or a million. For the four lines of the VPN table, the lookups of the page go 6, 11, 19 and 24 steps down the tree and give the same answers.)
2. Add a card and a metric to each line, and give `gw` two providers: 10.9.1.1 through eth2 with metric 100, and 10.8.1.1 through eth3 with metric 200. What should happen when a link breaks? (With both links up, the line with the lower metric wins: `('10.9.1.1', 'eth2')`. When the first link breaks, its line has to be taken out, and the other one is used: `('10.8.1.1', 'eth3')`. Somebody has to notice the break and take the line out, a person or a program. That is the job of the routing protocols on the next pages.)
3. Let the laptop have two cards, a cable and Wi-Fi, both with a default route. Which one is used, and which source address do the packets carry? (The line with the lower metric. A Linux desktop gives the cable 100 and Wi-Fi 600, so the packets leave through the cable and carry the cable's address. Pull the cable, and new connections leave through Wi-Fi with the other address. Connections that were open break, because they belong to the old address.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
class Tree:
    """1. One step for each bit of the address: 32 at most."""

    def __init__(self) -> None:
        self.root = {}

    def add(self, block: str, via: str) -> None:
        address, length = block.split("/")
        node = self.root
        for i in range(int(length)):
            bit = number(address) >> (31 - i) & 1
            node = node.setdefault(bit, {})
        node["via"] = (via, block)

    def lookup(self, address: str) -> tuple:
        """Walk down bit by bit. The last line that was passed wins."""
        node, best, steps = self.root, self.root.get("via"), 0
        for i in range(32):
            node = node.get(number(address) >> (31 - i) & 1)
            if node is None:
                break
            steps += 1
            best = node.get("via", best)
        return best, steps


class Choice:
    """2. and 3. Several lines for one block, each with a cost."""

    def __init__(self) -> None:
        self.lines = []                  # (block, via, card, metric)

    def add(self, block: str, via: str, card: str, metric: int) -> None:
        self.lines.append((block, via, card, metric))

    def lookup(self, address: str) -> tuple | None:
        best = None
        for block, via, card, metric in self.lines:
            start, length = block.split("/")
            shift = 32 - int(length)
            if number(address) >> shift != number(start) >> shift:
                continue
            key = (-int(length), metric)   # longest first, then cheapest
            if best is None or key < best[0]:
                best = (key, via, card)
        return best and best[1:]

    def link_down(self, card: str) -> None:
        self.lines = [line for line in self.lines if line[2] != card]


if __name__ == "__main__":
    tree = Tree()
    lines = [("0.0.0.0/0", "home router"), ("10.0.0.0/8", "tunnel"),
             ("10.20.0.0/16", "branch"), ("10.20.30.0/24", "lab")]
    for block, via in lines:
        tree.add(block, via)
    print("1.")
    for address in ("8.8.8.8", "10.7.7.7", "10.20.5.5", "10.20.30.40"):
        (via, block), steps = tree.lookup(address)
        assert (via, block) == Table(*lines).lookup(address)
        print(f"   {address:12} goes to {via:12} after {steps:2} steps")

    print("2. two providers")
    gw = Choice()
    gw.add("0.0.0.0/0", "10.9.1.1", "eth2", 100)     # the first provider
    gw.add("0.0.0.0/0", "10.8.1.1", "eth3", 200)     # the second, dearer
    print("   both links up:    ", gw.lookup("10.5.1.80"))
    gw.link_down("eth2")
    print("   the first is down:", gw.lookup("10.5.1.80"))

    print("3. a cable and Wi-Fi")
    own = {"eth0": "192.168.10.20", "wlan0": "192.168.10.57"}
    laptop = Choice()
    laptop.add("0.0.0.0/0", "192.168.10.1", "eth0", 100)
    laptop.add("0.0.0.0/0", "192.168.10.1", "wlan0", 600)
    via, card = laptop.lookup("10.5.1.80")
    print(f"   leaves through {card}, from {own[card]}")
    laptop.link_down("eth0")
    via, card = laptop.lookup("10.5.1.80")
    print(f"   cable pulled: through {card}, from {own[card]}")
```

</details>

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
        if len(seen) > 1:                # a router takes one off, the sender does not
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
| `Network is unreachable`, at once | No line matches. Usually no default route. If your machine has one, a router further on has said it | [ip route](/networking/tools/ip/), and `ip route get ADDRESS`. If that prints a way, `ping` the address: the router's name is behind "From" |
| `Destination Net Unreachable` from some router | *That* router has no line | The address behind "From". Repair: `ip route add BLOCK via NEIGHBOUR` on that router |
| No reply, traceroute stops in the middle | A dropped packet, there **or** back | tcpdump at the far end. If the request arrives, ask each router on the way back: `ip route get` for the address of the sender |
| The same two routers in turn, `Time to live exceeded` | A loop | [traceroute](/networking/tools/traceroute/), then `ip route get` on both. Repair: `ip route del` or `ip route replace` for the line that points the wrong way, with the metric that it shows |
| With the VPN on, one site is unreachable | The VPN has brought a more specific line | `ip route get ADDRESS` before and after |
| A new router answers itself and passes nothing on, without any error | Forwarding is off | `sysctl net.ipv4.ip_forward`. Repair: `sysctl -w net.ipv4.ip_forward=1`, and a file in `/etc/sysctl.d/` to keep it |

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
