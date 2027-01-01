---
title: "BGP"
description: The internet is about eighty thousand networks that do not trust each other. One protocol holds them together. See how a path is announced and chosen, and how one wrong line can take a country offline.
level: Advanced
time: 75 min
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

And now the rule of routing works against you: the longest prefix wins. The false /25 is more specific than harbor's true /24. So it wins wherever it is accepted, no matter how long the path is. This is a **hijack**. (On the real internet, most networks refuse a block smaller than a /24. A thief there takes a /24 out of a larger block.) In 2008, Pakistan wanted to block YouTube inside the country. Its telephone company threw the traffic for YouTube away, and by mistake it also announced a more specific block to the world. YouTube was gone for two hours. You will do both halves of this mistake in the lab, find it, and stop it.

The cure is a signed list: *this block may be announced by this AS, and not be cut smaller than this*. It is called **RPKI**. A network that checks it throws false origins away. Most blocks carry such a signature today, and most large networks check. ([The exact share is on the last page of the track](/networking/design/where-networking-stands/).) It proves only who the origin is, and not that the path is true. And it helps only where somebody checks it. A filter in your own router keeps your own table clean, but the next router on the way may still believe the thief.

## What people get wrong

- **"BGP finds the fastest way."** It knows no speed, no delay and no load. It knows contracts and the number of networks.
- **"The shorter path wins."** Only when the owner's preference is equal.
- **"Two providers make us safe."** Look whether both cables lie in the same trench, and whether both providers use the same third one.
- **"We decide how traffic comes to us."** You decide how it leaves. For the way in, you can only make one path look less attractive, and hope.
- **"We filter, so a hijack cannot hurt us."** Your packets travel on through other routers. If one of them believes the thief, they are gone all the same.
- **"The block is signed, so it is safe."** Signing helps the others to notice. It protects your visitors only where their networks throw invalid paths away.
- **"BGP is only for providers."** It is also used inside large data centres, between racks, because it is simple and stands up to anything.

## Try it yourself

{% include viz.html type="net-scene" group="bgp" title="Four networks" %}

1. In the first story, compare the direction of the announcements with that of the packets.
2. In the second, why does the way over north not disappear, but only get longer?
3. In the third, what would happen if south had announced exactly 192.0.2.0/24?

## See it for real

### Four organisations

The lab has an extra network for this page, beside the office. It needs FRR, the same routing program as on the [OSPF](/networking/ip/ospf/) page, and two small packages for the signed list of Step 6:

```bash
sudo apt install frr frr-rpki-rtrlib stayrtr
sudo systemctl disable --now stayrtr     # your computer needs no copy of its own
```

Start it on top of [the lab](/networking/foundations/the-lab/):

```text
$ sudo ./netlab.sh extra bgp
Four organisations: office (AS 65001, 203.0.113.0/24) and harbor (AS 65030, 192.0.2.0/24)
each buy from north (AS 65010) and south (AS 65020). clerk (203.0.113.10) is a PC in
the office. shop is harbor's server, with the addresses 192.0.2.80 and 192.0.2.200.
Try: run office vtysh -c 'show ip bgp summary'
```

```text
     office (AS 65001): 203.0.113.0/24, clerk is 203.0.113.10
      .2 /                     \ .2
   10.0.1.x  buys       buys  10.0.2.x
      .1 /                     \ .1
 north (65010) .1 = 10.0.5.x = .2 south (65020)
      .1 \        peers        / .1
   10.0.3.x  buys       buys  10.0.4.x
      .2 \                     / .2
     harbor (AS 65030): 192.0.2.0/24, shop is .80 and .200
```

office and harbor each buy from both providers. north and south exchange traffic for free. Each cable has a small network of its own: the one between office and north is 10.0.1.0, with north at .1 and office at .2. Give them ten seconds, then ask office about its neighbours:

```text
office$ vtysh -c "show ip bgp summary"

IPv4 Unicast Summary (VRF default):
BGP router identifier 10.0.1.2, local AS number 65001 vrf-id 0
RIB entries 3, using 576 bytes of memory
Peers 2, using 1448 KiB of memory

Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.1        4      65010        25        23        0    0    0 00:00:17            1        1 N/A
10.0.2.1        4      65020        27        22        0    0    0 00:00:15            1        1 N/A

Total number of neighbors 2
```

A *number* under `State/PfxRcd` is good: it says how many blocks that neighbour has told you about. A *word* there, such as `Active` or `Idle`, is bad. In spite of its name, `Active` means that the router is trying to connect and does not get through. (`Connect` is the moment before: the call has gone out, and it is waiting for the other side to pick up. The two words take turns.)

### Two ways to harbor, and the choice

office hears about harbor's block from both providers. (The legend above the rows is left out here and below.)

```text
office$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
*  192.0.2.0/24     10.0.2.1                               0 65020 65030 i
*>                  10.0.1.1                               0 65010 65030 i
*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Displayed  2 routes and 3 total paths
```

`*` means usable, and `>` means chosen. A line without a block belongs to the block above it. Read a path from left to right: the first number is the neighbour, and the last one is the **origin**, the network that says "this block is mine".

Both paths are two numbers long. Ask for this one block, and office tells you what decided:

```text
office$ vtysh -c "show ip bgp 192.0.2.0/24"
BGP routing table entry for 192.0.2.0/24, version 2
Paths: (2 available, best #2, table default)
  Not advertised to any peer
  65020 65030
    10.0.2.1 from 10.0.2.1 (10.0.2.1)
      Origin IGP, valid, external
      Last update: Thu Dec 24 09:15:42 2026
  65010 65030
    10.0.1.1 from 10.0.1.1 (10.0.1.1)
      Origin IGP, valid, external, best (Router ID)
      Last update: Thu Dec 24 09:15:40 2026
```

`best (Router ID)`: the two paths were equal on every count that matters, so the lower router number won, and that is north (10.0.1.1). There is no deeper reason. (The lab has the line `bgp bestpath compare-routerid` for this, so that you see the same as here. Without it, FRR keeps the path that it already uses, and says `best (Older Path)`.) FRR puts the chosen path into the kernel's table, and packets follow it:

```text
office$ ip route show proto bgp
192.0.2.0/24 nhid 14 via 10.0.1.1 dev to-north metric 20
clerk$ traceroute -n -q 1 -w 1 -m 6 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  203.0.113.1  13.104 ms
 2  10.0.1.1  0.609 ms
 3  10.0.3.2  0.216 ms
 4  192.0.2.80  1.674 ms
```

Hop 2 is north, hop 3 is harbor. The announcement travelled from harbor to office, and the packet travels the other way.

### A cable breaks

Pull the cable between north and harbor:

```text
north$ ip link set to-harbor down
```

Within a few seconds, office has chosen again. north can still reach harbor, but only through south. So the path through north has grown to three numbers, and the one through south wins:

```text
office$ vtysh -c "show ip bgp 192.0.2.0/24"
BGP routing table entry for 192.0.2.0/24, version 3
Paths: (2 available, best #1, table default)
  Not advertised to any peer
  65020 65030
    10.0.2.1 from 10.0.2.1 (10.0.2.1)
      Origin IGP, valid, external, best (AS Path)
      Last update: Thu Dec 24 09:15:42 2026
  65010 65020 65030
    10.0.1.1 from 10.0.1.1 (10.0.1.1)
      Origin IGP, valid, external
      Last update: Thu Dec 24 09:15:57 2026
```

```text
clerk$ traceroute -n -q 1 -w 1 -m 6 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  203.0.113.1  0.443 ms
 2  10.0.2.1  0.221 ms
 3  10.0.4.2  0.359 ms
 4  192.0.2.80  0.207 ms
```

Nobody has a map, and nobody told office that a cable is broken. It only heard that north's path is longer now.

north itself knew it at once, because its own end of the cable went dark. Some lines die silently: both ends look alive, and no packet gets through. Then a router waits for the **hold time**. Neighbours send each other a small sign of life (*keepalive*), and one who has said nothing for the whole hold time counts as gone. The lab has set 1 second and 3 seconds. FRR by itself takes 60 and 180, so the traffic can vanish for three minutes before anybody chooses again. The line for it is `timers bgp 1 3`, under `router bgp`. The smaller number of the two neighbours counts. Put the cable back, and after some seconds the traffic goes through north again:

```text
north$ ip link set to-harbor up
clerk$ traceroute -n -q 1 -w 1 -m 6 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  203.0.113.1  0.528 ms
 2  10.0.1.1  0.300 ms
 3  10.0.3.2  0.346 ms
 4  192.0.2.80  0.210 ms
```

### The owner's wish comes before the length

Step 3 says that a network prefers its customers, *even if the path is longer*. Here is north's table:

```text
north$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
*> 192.0.2.0/24     10.0.3.2                 0    200      0 65030 i
*                   10.0.5.2                               0 65020 65030 i
*  203.0.113.0/24   10.0.5.2                               0 65020 65001 i
*>                  10.0.1.2                 0    200      0 65001 i

Displayed  2 routes and 4 total paths
```

harbor is north's customer, and what north hears from a customer gets the local preference 200. (Without a number, it is 100.) But this table proves nothing yet, because the customer's path is also the shorter one. So make it longer. harbor puts its own number into the path two more times, and only when it talks to north:

```text
harbor$ vtysh -c "conf t" -c "route-map LONGER permit 10" -c "set as-path prepend 65030 65030" \
    -c "router bgp 65030" -c "neighbor 10.0.3.1 route-map LONGER out"
harbor$ vtysh -c "clear ip bgp 10.0.3.1 out"
```

A **route-map** is a list of steps for announcements, and it is attached to a neighbour, here for the way `out`. Each step has a number, and `permit` or `deny`. `route-map LONGER permit 10` is step 10, and it lets pass whatever arrives there, because it names no condition. The `set` line behind it changes the announcement on its way through. An announcement that fits no step at all is refused. So a route-map that shall only change something needs a `permit` for everything else.

What is typed after `conf t` works at once for new announcements. `clear ip bgp ... out` sends the old ones again, by the new rule. Now ask north, and then office:

```text
north$ vtysh -c "show ip bgp 192.0.2.0/24"
BGP routing table entry for 192.0.2.0/24, version 5
Paths: (2 available, best #1, table default)
  Advertised to non peer-group peers:
  10.0.1.2 10.0.3.2 10.0.5.2
  65030 65030 65030
    10.0.3.2 from 10.0.3.2 (10.0.3.2)
      Origin IGP, metric 0, localpref 200, valid, external, best (Local Pref)
      Last update: Thu Dec 24 09:16:23 2026
  65020 65030
    10.0.5.2 from 10.0.5.2 (10.0.2.1)
      Origin IGP, valid, external
      Last update: Thu Dec 24 09:15:41 2026
```

```text
office$ vtysh -c "show ip bgp 192.0.2.0/24"
BGP routing table entry for 192.0.2.0/24, version 5
Paths: (2 available, best #1, table default)
  Not advertised to any peer
  65020 65030
    10.0.2.1 from 10.0.2.1 (10.0.2.1)
      Origin IGP, valid, external, best (AS Path)
      Last update: Thu Dec 24 09:15:42 2026
  65010 65030 65030 65030
    10.0.1.1 from 10.0.1.1 (10.0.1.1)
      Origin IGP, valid, external
      Last update: Thu Dec 24 09:16:18 2026
```

north keeps the customer's path of three numbers, although south offers one of two: `best (Local Pref)`. office has no such preference, sees four numbers against two, and moves to south: `best (AS Path)`.

This trick is called **prepending**. It is how harbor can *ask* the world to come in through south. You have just seen how far it reaches: office followed, and north did not, because north has a reason of its own. Take it away again:

```text
harbor$ vtysh -c "conf t" -c "router bgp 65030" -c "no neighbor 10.0.3.1 route-map LONGER out"
harbor$ vtysh -c "clear ip bgp 10.0.3.1 out"
```

### Steer the way out

For its own outgoing traffic, office does not have to ask anybody. Suppose south's line is the cheaper one. office gives everything that it hears from south a higher preference:

```text
office$ vtysh -c "conf t" -c "route-map PREFER permit 10" -c "set local-preference 200" \
    -c "router bgp 65001" -c "neighbor 10.0.2.1 route-map PREFER in"
office$ vtysh -c "clear ip bgp 10.0.2.1 in"
office$ vtysh -c "show ip bgp 192.0.2.0/24"
BGP routing table entry for 192.0.2.0/24, version 7
Paths: (2 available, best #1, table default)
  Not advertised to any peer
  65020 65030
    10.0.2.1 from 10.0.2.1 (10.0.2.1)
      Origin IGP, localpref 200, valid, external, best (Local Pref)
      Last update: Thu Dec 24 09:16:38 2026
  65010 65030
    10.0.1.1 from 10.0.1.1 (10.0.1.1)
      Origin IGP, valid, external
      Last update: Thu Dec 24 09:16:27 2026
```

(`clear ip bgp ... in` asks the neighbour to say everything again, so that the new rule sees it. The connection stays up. In other people's instructions you will also find `clear ip bgp ... soft in`. In FRR, the two do the same.) Look at the ways there and back:

```text
clerk$ traceroute -n -q 1 -w 1 -m 6 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  203.0.113.1  0.566 ms
 2  10.0.2.1  0.394 ms
 3  10.0.3.2  0.176 ms
 4  192.0.2.80  0.261 ms
shop$ traceroute -n -q 1 -w 1 -m 6 203.0.113.10
traceroute to 203.0.113.10 (203.0.113.10), 6 hops max, 60 byte packets
 1  192.0.2.1  0.604 ms
 2  10.0.3.1  0.200 ms
 3  10.0.2.2  0.223 ms
 4  203.0.113.10  0.286 ms
```

clerk's packets leave through south (10.0.2.1). The answers still come back through north (10.0.3.1 is north's end of its cable to harbor), because that is harbor's choice. (That is also why hop 3 of the first list is 10.0.3.2. The packet reached harbor on the cable from south. But harbor signs its answer with the address of the cable by which the answer leaves.) **On the internet, there and back are often two different ways.** Keep this in mind for every traceroute that you read. Undo it:

```text
office$ vtysh -c "conf t" -c "router bgp 65001" -c "no neighbor 10.0.2.1 route-map PREFER in"
office$ vtysh -c "clear ip bgp 10.0.2.1 in"
```

### A leak that waits for a bad day

office announces its own block and nothing else. These lines in its settings see to that:

```text
office$ vtysh -c 'show running-config' | grep OWN
  neighbor 10.0.1.1 prefix-list OWN out
  neighbor 10.0.2.1 prefix-list OWN out
ip prefix-list OWN seq 5 permit 203.0.113.0/24
office$ vtysh -c "show ip bgp neighbors 10.0.1.1 advertised-routes"
   Network          Next Hop            Metric LocPrf Weight Path
*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Total number of prefixes 1
```

Suppose that somebody finds the filter superfluous and removes it:

```text
office$ vtysh -c "conf t" -c "router bgp 65001" -c "no neighbor 10.0.1.1 prefix-list OWN out" \
    -c "no neighbor 10.0.2.1 prefix-list OWN out"
office$ vtysh -c "clear ip bgp * out"
north$ ip route get 192.0.2.80
192.0.2.80 via 10.0.3.2 dev to-harbor src 10.0.3.1 uid 0
    cache
```

Nothing happens. north still sends to harbor directly. Days later, the cable between north and harbor breaks:

```text
north$ ip link set to-harbor down
north$ vtysh -c "show ip bgp 192.0.2.0/24"
BGP routing table entry for 192.0.2.0/24, version 8
Paths: (2 available, best #1, table default)
  Advertised to non peer-group peers:
  10.0.1.2 10.0.5.2
  65001 65020 65030
    10.0.1.2 from 10.0.1.2 (10.0.1.2)
      Origin IGP, localpref 200, valid, external, best (Local Pref)
      Last update: Thu Dec 24 09:16:55 2026
  65020 65030
    10.0.5.2 from 10.0.5.2 (10.0.2.1)
      Origin IGP, valid, external
      Last update: Thu Dec 24 09:15:41 2026
north$ ip route get 192.0.2.80
192.0.2.80 via 10.0.1.2 dev to-office src 10.0.1.1 uid 0
    cache
```

north, a large provider, now sends its traffic for harbor **through office's small line**. It could have used its peer south. But the path through office comes from a customer, and customers are preferred. A few minutes ago you saw that this rule beats a shorter path. This is what makes leaks so strong.

How would office notice? Its line is full, and the packets on it belong to strangers. Then look at what you tell others:

```text
office$ vtysh -c "show ip bgp neighbors 10.0.1.1 advertised-routes"
   Network          Next Hop            Metric LocPrf Weight Path
*> 192.0.2.0/24     0.0.0.0                                0 65020 65030 i
*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Total number of prefixes 2
```

Two lines, where there should be one. The `Path` shows that the first block is not office's own. Put the filter back, and prove it with north's way:

```text
office$ vtysh -c "conf t" -c "router bgp 65001" -c "neighbor 10.0.1.1 prefix-list OWN out" \
    -c "neighbor 10.0.2.1 prefix-list OWN out"
office$ vtysh -c "clear ip bgp * out"
north$ ip route get 192.0.2.80
192.0.2.80 via 10.0.5.2 dev to-south src 10.0.5.1 uid 0
    cache
north$ ip link set to-harbor up
```

### A hijack, from the first complaint to the cure

This is the incident of 2008 from Step 6, in small. south wants to keep its own customers away from harbor's shop. So it throws everything for the lower half of harbor's block away. This is what `blackhole` does. Then comes the mistake: south also *announces* the half.

```text
south$ ip route add blackhole 192.0.2.0/25
south$ vtysh -c "conf t" -c "router bgp 65020" -c "network 192.0.2.0/25"
```

#### 1. How it is noticed

Nobody gets a message. The clerk in the office only says: "The shop does not open." You test its two addresses:

```text
clerk$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2061ms
clerk$ ping -c 3 -W 1 192.0.2.200
PING 192.0.2.200 (192.0.2.200) 56(84) bytes of data.
64 bytes from 192.0.2.200: icmp_seq=1 ttl=61 time=1.09 ms
64 bytes from 192.0.2.200: icmp_seq=2 ttl=61 time=0.499 ms
64 bytes from 192.0.2.200: icmp_seq=3 ttl=61 time=1.50 ms

--- 192.0.2.200 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2004ms
rtt min/avg/max/mdev = 0.499/1.031/1.503/0.412 ms
```

One address of the *same machine* answers, and the other does not. So the machine is up, its cable is good, and the way to it works. What differs is only the number. Remember this picture: **a part of an address block is dead, and the rest is well.** No broken cable and no crashed server does that. (A firewall rule could, so do not stop at the guess.) Look where the packets stop:

```text
clerk$ traceroute -n -q 1 -w 1 -m 6 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  203.0.113.1  3.236 ms
 2  *
 3  *
 4  *
 5  *
 6  *
```

After office's own router there is silence. Which way does office use for each of the two addresses?

```text
office$ vtysh -c "show ip bgp 192.0.2.200"
BGP routing table entry for 192.0.2.0/24, version 10
Paths: (2 available, best #1, table default)
  Not advertised to any peer
  65010 65030
    10.0.1.1 from 10.0.1.1 (10.0.1.1)
      Origin IGP, valid, external, best (Router ID)
      Last update: Thu Dec 24 09:17:11 2026
  65020 65030
    10.0.2.1 from 10.0.2.1 (10.0.2.1)
      Origin IGP, valid, external
      Last update: Thu Dec 24 09:16:43 2026
```

```text
office$ vtysh -c "show ip bgp 192.0.2.80"
BGP routing table entry for 192.0.2.0/25, version 11
Paths: (2 available, best #2, table default)
  Not advertised to any peer
  65010 65020
    10.0.1.1 from 10.0.1.1 (10.0.1.1)
      Origin IGP, valid, external
      Last update: Thu Dec 24 09:17:26 2026
  65020
    10.0.2.1 from 10.0.2.1 (10.0.2.1)
      Origin IGP, metric 0, valid, external, best (AS Path)
      Last update: Thu Dec 24 09:17:26 2026
```

Compare the first line and the ends of the paths. `.200` belongs to 192.0.2.0/**24**, and its paths end with 65030, which is harbor. `.80` belongs to 192.0.2.0/**25**, and its paths end with 65020. **A smaller block has appeared inside the known one, and somebody else says that it is theirs.** That is the fingerprint of a hijack.

(You need to know who the right owner is. Here, the picture at the top says it. In real life, [whois](/networking/tools/whois/) tells you, and public services such as RIPEstat show who announced a block yesterday and who does today.)

Now go to harbor, the victim:

```text
harbor$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2057ms
harbor$ ip route get 192.0.2.80
192.0.2.80 via 10.0.4.1 dev to-south src 10.0.4.2 uid 0
    cache
```

**harbor's own router cannot reach the shop, which stands in the next room.** It heard the announcement too, and believed it. The longest prefix wins, even against its own network card. Ask it for everything that it knows inside its block:

```text
harbor$ vtysh -c "show ip bgp 192.0.2.0/24 longer-prefixes"
   Network          Next Hop            Metric LocPrf Weight Path
*> 192.0.2.0/24     0.0.0.0                  0         32768 i
*  192.0.2.0/25     10.0.3.1                               0 65010 65020 i
*>                  10.0.4.1                 0             0 65020 i

Displayed  2 routes and 5 total paths
```

The first line is harbor's own (`0.0.0.0`, weight 32768). The other two come from outside, and nobody outside should ever announce a piece of harbor's block. That is the alarm. Owners of address blocks let a service watch for it (BGP monitoring, with programs such as BGPalerter), because otherwise they learn of it from angry customers.

#### 2. First aid: harbor helps itself

First harbor makes sure that it never again believes others about its own block. A **prefix list** is read from the top, and the first line that fits decides:

```text
harbor$ vtysh -c "conf t" -c "ip prefix-list INBOUND seq 5 deny 192.0.2.0/24 le 32" \
    -c "ip prefix-list INBOUND seq 10 permit 0.0.0.0/0 le 24" -c "router bgp 65030" \
    -c "neighbor 10.0.3.1 prefix-list INBOUND in" \
    -c "neighbor 10.0.4.1 prefix-list INBOUND in"
harbor$ vtysh -c "clear ip bgp * in"
harbor$ ip route get 192.0.2.80
192.0.2.80 dev lan src 192.0.2.1 uid 0
    cache
harbor$ ping -c 3 -W 1 192.0.2.80 | tail -n 3
--- 192.0.2.80 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
rtt min/avg/max/mdev = 0.645/0.675/0.719/0.031 ms
```

`192.0.2.0/24 le 32` means: this block and every smaller piece of it, down to single addresses. `0.0.0.0/0 le 24` means: any block, but none smaller than a /24.

harbor reaches its shop again. The clerk does not yet, because office and north still believe south:

```text
clerk$ ping -c 3 -W 1 192.0.2.80 | tail -n 3
--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2052ms
```

harbor cannot change their tables. But it can do what the thief did, and announce something smaller still. The address .80 is in 192.0.2.64/26:

```text
harbor$ vtysh -c "conf t" -c "ip prefix-list OWN seq 10 permit 192.0.2.64/26" \
    -c "router bgp 65030" -c "network 192.0.2.64/26"
office$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
*> 192.0.2.0/24     10.0.1.1                               0 65010 65030 i
*                   10.0.2.1                               0 65020 65030 i
*  192.0.2.0/25     10.0.1.1                               0 65010 65020 i
*>                  10.0.2.1                 0             0 65020 i
*  192.0.2.64/26    10.0.2.1                               0 65020 65030 i
*>                  10.0.1.1                               0 65010 65030 i
*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Displayed  4 routes and 7 total paths
```

```text
clerk$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=1.29 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=1.29 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=0.591 ms

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
rtt min/avg/max/mdev = 0.591/1.054/1.287/0.327 ms
```

Three blocks fit to .80 now. The /26 is the longest prefix, so it wins everywhere, and the clerk can work.

YouTube did this in 2008, and [the times are known](https://www.ripe.net/about-us/news/youtube-hijacking-a-ripe-ncc-ris-case-study/). The false block, a /24, appeared at 18:47 UTC. YouTube announced the same /24 at 20:07, which helped only in a part of the internet. At 20:18 it announced the two halves. At 21:01 the provider of the network that had made the mistake put an end to it.

First aid has a limit. Most networks do not accept anything smaller than a /24, so our /26 would not get far on the real internet. YouTube could answer with a /24 and then with two /25, and the halves helped only where they were accepted. This buys time, and it is no cure. Take it back:

```text
harbor$ vtysh -c "conf t" -c "router bgp 65030" -c "no network 192.0.2.64/26"
clerk$ ping -c 3 -W 1 192.0.2.80 | tail -n 3
--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2064ms
```

#### 3. Filters, and how far one reaches

office does not want to wait for others. It refuses everything that is smaller than a /24. A **prefix-list** is a list of blocks, and it has one line here: `permit 0.0.0.0/0 le 24`, "any block may come in whose length is at most 24". There is no line that forbids anything, and none is needed: **what fits no line is refused.** (So a list that only says `deny` refuses everything. Its last line has to be a `permit` for the rest.)

```text
office$ vtysh -c "conf t" -c "ip prefix-list CLEAN seq 5 permit 0.0.0.0/0 le 24" \
    -c "router bgp 65001" -c "neighbor 10.0.1.1 prefix-list CLEAN in" \
    -c "neighbor 10.0.2.1 prefix-list CLEAN in"
office$ vtysh -c "clear ip bgp * in"
office$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
*> 192.0.2.0/24     10.0.1.1                               0 65010 65030 i
*                   10.0.2.1                               0 65020 65030 i
*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Displayed  2 routes and 3 total paths
```

office's table is clean. **Do not stop here.** A clean table is not a working shop, so test as the clerk does:

```text
clerk$ traceroute -n -q 1 -w 1 -m 6 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  203.0.113.1  6.545 ms
 2  10.0.1.1  0.666 ms
 3  *
 4  *
 5  *
 6  *
```

It is still dead, but one hop later. office now sends the packet to north, as it should. And north believes the thief:

```text
north$ ip route get 192.0.2.80
192.0.2.80 via 10.0.5.2 dev to-south src 10.0.5.1 uid 0
    cache
```

A filter protects only the one who has it. The packet is lost at the next router that still believes. So north has to filter too, and it is the one that should have done it first:

```text
north$ vtysh -c "conf t" -c "ip prefix-list CLEAN seq 5 permit 0.0.0.0/0 le 24" \
    -c "router bgp 65010" -c "neighbor 10.0.5.2 prefix-list CLEAN in"
north$ vtysh -c "clear ip bgp 10.0.5.2 in"
clerk$ traceroute -n -q 1 -w 1 -m 6 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  203.0.113.1  0.932 ms
 2  10.0.1.1  0.212 ms
 3  10.0.3.2  0.153 ms
 4  192.0.2.80  0.974 ms
```

Now every router on the way to the shop knows better: office, north, and harbor since its first aid.

#### 4. The same block, and the signed list

Now south announces the *whole* block, exactly as harbor does. That is no smaller than a /24, so the filters let it pass:

```text
south$ ip route del blackhole 192.0.2.0/25
south$ ip route add blackhole 192.0.2.0/24
south$ vtysh -c "conf t" -c "router bgp 65020" -c "no network 192.0.2.0/25" \
    -c "network 192.0.2.0/24"
office$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
*  192.0.2.0/24     10.0.1.1                               0 65010 65030 i
*>                  10.0.2.1                 0             0 65020 i
*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Displayed  2 routes and 3 total paths
```

```text
clerk$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2055ms
clerk$ ping -c 3 -W 1 192.0.2.200
PING 192.0.2.200 (192.0.2.200) 56(84) bytes of data.

--- 192.0.2.200 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2061ms
```

For office, south's path is one number long and the true one two. So office falls for it, and this time both addresses are dead. north does not:

```text
north$ ip route get 192.0.2.80
192.0.2.80 via 10.0.3.2 dev to-harbor src 10.0.3.1 uid 0
    cache
```

The false path comes from a peer and the true one from a customer. With the same block, the ordinary choice of Step 3 decides, and so a part of the world is fooled and a part is not. (That is why YouTube's own /24 helped only some.) The typical complaint is then: "It works from my phone, but not from the office."

No filter on the size can help here. office has to know **who may announce this block**. That is the signed list:

```text
office$ cat /run/netlab/frr/signed.json
{
  "roas": [
    { "asn": 65001, "prefix": "203.0.113.0/24", "maxLength": 24, "ta": "lab" },
    { "asn": 65030, "prefix": "192.0.2.0/24",   "maxLength": 24, "ta": "lab" }
  ]
}
```

Each entry says: this network (`asn`) may announce this block (`prefix`), and no piece of it that is smaller than `maxLength`. In real life the owner signs its entry at the registry that gave it the block. A program collects all entries from all over the world and checks the signatures. Here they lie in a file, and `stayrtr` hands them to the router. Tell office where to ask:

```text
office$ vtysh -c "conf t" -c "rpki" -c "rpki cache 127.0.0.1 3323 preference 1" -c "exit"
office$ vtysh -c "show rpki prefix-table"
RPKI/RTR prefix table
Prefix                                   Prefix Length  Origin-AS
192.0.2.0                                   24 -  24        65030
203.0.113.0                                 24 -  24        65001
Number of IPv4 Prefixes: 2
Number of IPv6 Prefixes: 0
office$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
V*  192.0.2.0/24     10.0.1.1                               0 65010 65030 i
I*>                  10.0.2.1                 0             0 65020 i
V*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Displayed  2 routes and 3 total paths
```

```text
clerk$ ping -c 3 -W 1 192.0.2.80 | tail -n 3
--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2056ms
```

(`No connection to RPKI cache server`? Then you were too quick. Ask again after some seconds.) There is a new letter in front of each line: `V` is valid, `I` is invalid, and `N` means that the list says nothing about this block. south's path is marked `I`, and office uses it all the same (`I*>`). **The mark alone changes nothing.** A rule has to act on it. This route-map has two steps. Step 10 refuses what is marked as invalid. Step 20 names no condition and lets the rest pass. Without step 20, the rest would be refused too, and office would lose every route:

```text
office$ vtysh -c "conf t" -c "route-map CHECKED deny 10" -c "match rpki invalid" \
    -c "route-map CHECKED permit 20" -c "router bgp 65001" \
    -c "neighbor 10.0.1.1 route-map CHECKED in" -c "neighbor 10.0.2.1 route-map CHECKED in"
office$ vtysh -c "clear ip bgp * in"
office$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
VS> 192.0.2.0/24     10.0.1.1                               0 65010 65030 i
V*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Displayed  2 routes and 2 total paths
```

```text
clerk$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=0.754 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=0.811 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=0.535 ms

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2006ms
rtt min/avg/max/mdev = 0.535/0.700/0.811/0.118 ms
```

The false path is gone, and the shop is back. (`S` for *stale* stands in the place of the `*` only for a moment, while north repeats what it said before.) The list also makes the filter on the size unnecessary. Take the filter away, and let south announce the /25 again as well:

```text
office$ vtysh -c "conf t" -c "router bgp 65001" -c "no neighbor 10.0.1.1 prefix-list CLEAN in" \
    -c "no neighbor 10.0.2.1 prefix-list CLEAN in"
south$ vtysh -c "conf t" -c "router bgp 65020" -c "network 192.0.2.0/25"
office$ vtysh -c "clear ip bgp * in"
office$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
V*> 192.0.2.0/24     10.0.1.1                               0 65010 65030 i
V*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Displayed  2 routes and 2 total paths
```

Nothing gets through. The origin 65020 is wrong for the /25 too.

Now you know why "most blocks are signed" is only one half. The other half are the networks that *throw invalid paths away*. And the list has two blind spots:

- **It checks who the origin is, and not the way there.** A thief who writes the owner's number at the end of the path passes the test. For the same block, the false path is one number longer then, so it fools fewer networks. But suppose that harbor had signed with a `maxLength` of 25, just in case, and announces only its /24. Then the thief announces the /25 with harbor's number behind its own. The list calls it valid, and the longer prefix wins. So sign exactly what you announce, and nothing smaller. (ASPA, a second signed list that is still very new, is meant for this. The [last page of the track](/networking/design/where-networking-stands/) has the state of things.)
- **It does not see a leak.** When office passed on harbor's block, the origin was the right one. Against leaks, the rule of Step 4 helps, on every router that announces something. (Newer routers can watch over it themselves. You tell both ends of a connection who is the customer, the provider or a peer, in FRR with `neighbor 10.0.1.1 local-role customer`. Then office does not pass on what it heard from a provider, even if its filter is missing. ASPA is meant to notice leaks, too.)

#### 5. The cause

All this time, the cause was sitting in south's settings. In real life you call south, and south's provider if nobody answers. What south has to do is short:

```text
south$ vtysh -c "conf t" -c "router bgp 65020" -c "no network 192.0.2.0/24" \
    -c "no network 192.0.2.0/25"
south$ ip route del blackhole 192.0.2.0/24
office$ vtysh -c "show ip bgp"
   Network          Next Hop            Metric LocPrf Weight Path
V*  192.0.2.0/24     10.0.2.1                               0 65020 65030 i
V*>                  10.0.1.1                               0 65010 65030 i
V*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Displayed  2 routes and 3 total paths
```

office has both true paths again. Leave the filters and the list where they are. They were not a repair for this one day.

### Two faults to find and repair

**1. Two people agreed on a number, and one has mistyped it.**

```text
office$ vtysh -c "conf t" -c "router bgp 65001" -c "neighbor 10.0.2.1 remote-as 65021"
```

The clerk notices nothing, because north still carries everything. Only the spare way is gone, as with the stuck neighbour on the OSPF page. The summary shows it:

```text
office$ vtysh -c "show ip bgp summary"
Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.1        4      65010        45        44        0    0    0 00:00:38            1        1 N/A
10.0.2.1        4      65021        36        34        0    0    0 00:00:14         Idle        0 N/A

Total number of neighbors 2
clerk$ ping -c 3 -W 1 192.0.2.80 | tail -n 3
--- 192.0.2.80 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
rtt min/avg/max/mdev = 1.101/2.321/4.583/1.600 ms
```

`Idle`, a word where a number should be. Both logs say why:

```text
office$ grep NOTIFICATION /run/netlab/frr/office/bgpd.log | tail -n 1
2026/12/24 09:30:05 BGP: [HZN6M-XRM1G] %NOTIFICATION: sent to neighbor 10.0.2.1 2/2 (OPEN Message Error/Bad Peer AS) 2 bytes f
south$ grep NOTIFICATION /run/netlab/frr/south/bgpd.log | tail -n 1
2026/12/24 09:30:05 BGP: [HZN6M-XRM1G] %NOTIFICATION: received from neighbor 10.0.2.2 2/2 (OPEN Message Error/Bad Peer AS) 2 bytes fd fc
```

`Bad Peer AS`: office hung up, because south introduced itself with another number than the one in office's settings. Which one is right? south's log has the number at the end, in hexadecimal: `fd fc` is 65020. If you cannot read the neighbour's log, because the neighbour is another company, let the wire tell you. Each side introduces itself with its number:

```text
office$ timeout 20 tcpdump -l -t -v -n -i to-south tcp port 179 | grep "my AS"
	  Version 4, my AS 65001, Holdtime 3s, ID 10.0.1.2
	  Version 4, my AS 65020, Holdtime 3s, ID 10.0.2.1
	  Version 4, my AS 65020, Holdtime 3s, ID 10.0.2.1
	  Version 4, my AS 65001, Holdtime 3s, ID 10.0.1.2
```

65001 is office itself, and the other one is what south says of itself.

Correct it. The two find each other again after some seconds, sometimes after half a minute, because each side waits a little before it calls again:

```text
office$ vtysh -c "conf t" -c "router bgp 65001" -c "neighbor 10.0.2.1 remote-as 65020"
office$ vtysh -c "show ip bgp summary"
Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.1        4      65010        63        62        0    0    0 00:00:56            1        1 N/A
10.0.2.1        4      65020        44        41        0    0    0 00:00:02            1        1 N/A

Total number of neighbors 2
```

The word has become a number.

**2. The same silence as in the hijack.**

```text
office$ vtysh -c "conf t" -c "router bgp 65001" -c "no network 203.0.113.0/24"
```

The clerk calls: the shop does not open.

```text
clerk$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 0 received, 100% packet loss, time 2039ms
clerk$ traceroute -n -q 1 -w 1 -m 6 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 6 hops max, 60 byte packets
 1  203.0.113.1  2.516 ms
 2  *
 3  *
 4  *
 5  *
 6  *
```

This looks exactly like the hijack. One hop, and then silence. Do not guess, and look from the other end. Start a capture on shop, and let the clerk try once more:

```text
shop$ tcpdump -t -n -i eth0 icmp
IP 203.0.113.10 > 192.0.2.80: ICMP echo request, id 14584, seq 1, length 64
IP 192.0.2.80 > 203.0.113.10: ICMP echo reply, id 14584, seq 1, length 64
IP 192.0.2.1 > 192.0.2.80: ICMP net 203.0.113.10 unreachable, length 92
```

The question arrives, and shop answers. Then harbor's router tells shop: `net 203.0.113.10 unreachable`. **So the way there is fine, and the way back does not exist.** (That is why the traceroute was silent too. The answers of the routers behind office had no way back either.)

```text
harbor$ ip route get 203.0.113.10
RTNETLINK answers: Network is unreachable
harbor$ vtysh -c "show ip bgp 203.0.113.0/24"
% Network not in table
```

harbor has never heard of office's block. Is office telling anybody?

```text
office$ vtysh -c "show ip bgp summary"
Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.1        4      65010       369       352        0    0    0 00:05:18            1        0 N/A
10.0.2.1        4      65020       362       343        0    0    0 00:00:08            1        0 N/A

Total number of neighbors 2
```

`PfxSnt 0`: nothing was sent, to both neighbours. The line `network 203.0.113.0/24` is missing in office's settings. Put it back:

```text
office$ vtysh -c "conf t" -c "router bgp 65001" -c "network 203.0.113.0/24"
office$ vtysh -c "show ip bgp neighbors 10.0.1.1 advertised-routes"
   Network          Next Hop            Metric LocPrf Weight Path
*> 203.0.113.0/24   0.0.0.0                  0         32768 i

Total number of prefixes 1
clerk$ ping -c 3 -W 1 192.0.2.80
PING 192.0.2.80 (192.0.2.80) 56(84) bytes of data.
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=0.624 ms
64 bytes from 192.0.2.80: icmp_seq=2 ttl=61 time=0.639 ms
64 bytes from 192.0.2.80: icmp_seq=3 ttl=61 time=0.995 ms

--- 192.0.2.80 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2005ms
rtt min/avg/max/mdev = 0.624/0.752/0.995/0.171 ms
```

Two incidents, one symptom. In the hijack, office's *own table* was wrong. Here, office's table is right, and the others know nothing of office. `show ip bgp ADDRESS` on your side tells you about the way there. For the way back, you have to ask somebody on the other side.

### Find it yourself

Build the four organisations fresh (`fix`, then `extra bgp`), and wait fifteen seconds. A healthy day looks like this:

- `show ip bgp summary` on office and on harbor has two lines each, and at the end of every line `1` and `1`: one block heard, one block told.
- `show ip bgp` on office has two paths to 192.0.2.0/24, `65010 65030` and `65020 65030`.
- `ping -c 3 192.0.2.80` on clerk gets three answers.

Save this as `hide-bgp.sh`, next to `netlab.sh`. It breaks one of five things and does not tell you which:

```bash
run="sudo ./netlab.sh run"
tell() { $run "$1" vtysh -c "conf t" -c "$2" -c "$3"; }
case $((RANDOM % 5)) in
  0) tell harbor "router bgp 65030" "neighbor 10.0.4.1 remote-as 65002" ;;
  1) tell harbor "router bgp 65030" "no network 192.0.2.0/24" ;;
  2) $run office vtysh -c "conf t" -c "ip prefix-list OWN seq 5 permit 203.0.112.0/24" ;;
  3) tell north "router bgp 65010" "neighbor 10.0.3.2 shutdown" ;;
  4) $run office vtysh -c "conf t" -c "ip prefix-list IN seq 5 deny 10.0.0.0/8 le 32"
     tell office "router bgp 65001" "neighbor 10.0.1.1 prefix-list IN in"
     tell office "router bgp 65001" "neighbor 10.0.2.1 prefix-list IN in" ;;
esac > /dev/null
```

Run it with `bash hide-bgp.sh`, wait fifteen seconds, and begin with the clerk's ping. In a real network you could log in at only one of the four, so ask as few routers as you can.

<details class="solution" markdown="1">
<summary>How to tell the five apart</summary>

**The ping says `Destination Net Unreachable`.** office's own router knows no way. Its summary shows `0` blocks heard, from both neighbours. Is nobody telling, or is office not listening? Ask on harbor how much it has told (the last number, `PfxSnt`):

| harbor's `PfxSnt` | So | The repair |
| --- | --- | --- |
| 0 | harbor announces nothing. Its settings have no `network` line | On harbor, `router bgp 65030`: `network 192.0.2.0/24` |
| 1 | harbor has told it, and office throws it away. `show running-config` on office has a list `IN` for both neighbours, with one line, a `deny`. What fits no line is refused, so this list refuses everything | On office: `ip prefix-list IN seq 10 permit 0.0.0.0/0 le 24`, and then `vtysh -c "clear ip bgp * soft in"`. The second command asks the neighbours to tell everything again. Without it, nothing happens, because office has not kept what it refused |

**The ping is silent.** The way there exists, and the way back does not. office's summary says `0` in the last column: it tells nobody of its block. The line `network 203.0.113.0/24` is there. But both neighbours have the list `OWN` in the direction `out`, and it permits 203.0.**112**.0/24. The repair on office: `ip prefix-list OWN seq 5 permit 203.0.113.0/24`.

**The ping works.** Then a spare way is gone, and nobody has noticed. harbor's summary has a word where a number should be:

| The word | So | The repair |
| --- | --- | --- |
| `Idle` for 10.0.4.1 | harbor's log says `Bad Peer AS`. The summary shows which number harbor expects: 65002. south is 65020 | On harbor, `router bgp 65030`: `neighbor 10.0.4.1 remote-as 65020` |
| `Active` for 10.0.3.1 | harbor keeps trying. `grep NOTIFICATION /run/netlab/frr/harbor/bgpd.log`, piped into `tail -n 1`, shows `received from neighbor 10.0.3.1 ... Administrative Shutdown`: somebody at north has switched this neighbour off on purpose, with the word `shutdown` in the settings. north's summary says `Idle (Admin)` | Nothing that harbor could do alone. Call north. In the lab, on north, `router bgp 65010`: `no neighbor 10.0.3.2 shutdown` |

office can see the last two as well, without asking anybody. One of its two paths has become longer: `65020 65010 65030` says that south goes to harbor by way of north, so the cable between south and harbor carries nothing. (In the other case it is `65010 65020 65030`.)

**The proof** is all three lines of the healthy day, and not only the ping.

</details>

### Two guards for a neighbour that you trust

A filter says *which* blocks you accept. But a filter has to be written, and people make mistakes in it. Two short lines help on the day when that happens. Both can also cut a healthy line, if you set them wrongly, so you will see that too.

#### How many blocks at most?

office has one block, and north knows it:

```text
north$ vtysh -c "show ip bgp summary" | grep -A9 Neighbor
Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.2        4      65001        18        20        0    0    0 00:00:11            1        2 N/A
10.0.3.2        4      65030        15        16        0    0    0 00:00:08            1        2 N/A
10.0.5.2        4      65020        16        14        0    0    0 00:00:10            2        2 N/A
```

The first line is office: 1 block received. Now office makes a mistake. It has divided its /24 into small pieces for its own use, and a line too many in its filter lets all of them out:

```bash
office="sudo ./netlab.sh run office vtysh"
$office -c "conf t" -c "ip prefix-list OWN seq 10 permit 203.0.113.0/24 le 28"
for i in 0 16 32 48 64 80 96 112 128 144 160 176; do
  $office -c "conf t" -c "router bgp 65001" -c "network 203.0.113.$i/28"
done
```

```text
north$ vtysh -c "show ip bgp summary" | grep -A9 Neighbor
Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.2        4      65001        28        29        0    0    0 00:00:19           13       14 N/A
10.0.3.2        4      65030        22        24        0    0    0 00:00:16            1       14 N/A
10.0.5.2        4      65020        25        23        0    0    0 00:00:18           14       14 N/A
```

13 blocks, and north has passed all of them on: look at the 14 in the column `PfxSnt`. With a real mistake of this kind it is not 13 but some hundred thousand, because a customer with two providers hands the whole table of the one to the other. That fills the memory of routers, and [draws the traffic of strangers](#a-leak-that-waits-for-a-bad-day). So north says what is reasonable for a company with one block. The setting is called **maximum-prefix**:

```text
north$ vtysh -c "conf t" -c "router bgp 65010" -c "neighbor 10.0.1.2 maximum-prefix 5"
north$ vtysh -c "show ip bgp summary" | grep -A9 Neighbor
Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.2        4      65001        30        32        0    0    0 00:00:05 Idle (PfxCt)        0 N/A
10.0.3.2        4      65030        30        33        0    0    0 00:00:24            1       14 N/A
10.0.5.2        4      65020        33        32        0    0    0 00:00:26           14       14 N/A
north$ grep -i -E "prefix|maximum" /run/netlab/frr/north/bgpd.log | tail -n 3
2027/01/01 20:35:13 BGP: [QAZ2C-BZRW5] %MAXPFXEXCEED: No. of IPv4 Unicast prefix received from 10.0.1.2(office) 13 exceed, limit 5
2027/01/01 20:35:13 BGP: [HZN6M-XRM1G] %NOTIFICATION(Hard Reset): sent to neighbor 10.0.1.2 6/1 (Cease/Maximum Number of Prefixes …
```

`Idle (PfxCt)`: the session is cut, and it says why. *Pfx* is short for prefix, and *Ct* for count. The rest of the world has its peace. And office? Here you see the use of a second provider: it still reaches harbor, by south.

```text
clerk$ ping -c 1 -W 1 192.0.2.80 | grep -E "ttl|loss"
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=5.56 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
```

**What does office see?** The line is dead, and the last lines of its log speak only of failed calls. But the reason stands there once, further up:

```text
office$ grep -A 2 "Maximum Number" /run/netlab/frr/office/bgpd.log
2027/01/01 20:35:13 BGP: [HZN6M-XRM1G] %NOTIFICATION(Hard Reset): received from neighbor 10.0.1.1 6/1 (Cease/Maximum Number of Prefixes Reached) …
2027/01/01 20:35:13 BGP: [PXVXG-TFNNT] %ADJCHANGE: neighbor 10.0.1.1(north) in vrf default Down BGP Notification received
2027/01/01 20:35:17 BGP: [MJ4D6-VBJKV][EC 33554454] 10.0.1.1 [Error] bgp_read_packet error: Connection reset by peer
```

A notification with the reason, and then a closed door. So look for the word `NOTIFICATION`, and not at the end of the log. If you are the one who is cut off because of too many blocks, don't ask your neighbour to raise the limit. First ask yourself: **why do I send more than yesterday?** `show ip bgp neighbors 10.0.1.1 advertised-routes` lists what you send.

office takes its mistake back. And nothing happens:

```text
north$ vtysh -c "show ip bgp summary" | grep -A9 Neighbor
Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.2        4      65001        30        32        0    0    0 00:00:15 Idle (PfxCt)        0 N/A
```

The cause is gone, and the line stays dead. A session that has gone over the limit waits for a human being. Somebody at north has to open it again:

```text
north$ vtysh -c "clear ip bgp 10.0.1.2"
north$ vtysh -c "show ip bgp summary" | grep -A9 Neighbor
Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.2        4      65001        40        44        0    0    0 00:00:07            1        2 N/A
```

If nobody at your side is awake at night, let it warn first and try again by itself: this line writes a warning at 80 percent, and after a cut it tries again after one minute.

```text
north$ vtysh -c "conf t" -c "router bgp 65010" -c "neighbor 10.0.1.2 maximum-prefix 5 80 restart 1"
```

**Which number?** Look at how many blocks the neighbour sends today, and take about twice as much. Too near, and a new customer of your neighbour cuts your line on a Friday evening. Too far, and it doesn't protect you. Write the number down, and check it once a year.

#### Is the neighbour really next door?

A BGP neighbour is nearly always at the other end of one cable. But port 179 is a normal TCP port, and packets can come to it from anywhere. How could a router tell whether the sender is next door? By the [TTL](/networking/ip/routing/). Every router on the way takes one off. The highest number that exists is 255. So if both neighbours *send* with 255, then a packet that still *has* 255 was not touched by any router. Nobody from far away can make such a packet, whatever they write into it. This is called **TTL security** (or GTSM).

Without it, this is what goes over the cable:

```text
office$ timeout 4 tcpdump -t -v -n -c 2 -i any tcp port 179 and host 10.0.1.1 2> /dev/null | grep ttl
to-north In  IP (tos 0xc0, ttl 1, id 39688, offset 0, flags [DF], pr …
to-north Out IP (tos 0xc0, ttl 1, id 48309, offset 0, flags [DF], pr …
```

TTL 1, in both directions. That only makes sure that your *own* packets don't travel far. Now switch it on, but at first **only at office**, which is the mistake that everybody makes once:

```text
office$ vtysh -c "conf t" -c "router bgp 65001" -c "neighbor 10.0.1.1 ttl-security hops 1"
office$ vtysh -c "show ip bgp summary" | grep -A9 Neighbor
Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.1        4      65010        23        24        0    0    0 00:00:10         Idle        0 N/A
10.0.2.1        4      65020        34        29        0    0    0 00:00:23            1        1 N/A
office$ timeout 8 tcpdump -t -v -n -c 4 -i any tcp port 179 and host 10.0.1.1 2> /dev/null | grep ttl | cut -c1-60
to-north Out IP (tos 0xc0, ttl 255, id 8614, offset 0, flags
to-north In  IP (tos 0xc0, ttl 1, id 64257, offset 0, flags
office$ nstat -az TcpExtTCPMinTTLDrop | tail -n 1
TcpExtTCPMinTTLDrop             70                 0.0
```

The line to north is dead. office sends with 255 and *expects* 255, and north still sends with 1. office throws all of that away, and tells nobody. Only the counter `TCPMinTTLDrop` knows. The cable is good, a ping works, the password is right. If you ever stand before such a riddle, look at the `ttl` in the recording. The repair is the same line at the other end:

```text
north$ vtysh -c "conf t" -c "router bgp 65010" -c "neighbor 10.0.1.2 ttl-security hops 1"
office$ vtysh -c "show ip bgp summary" | grep -A9 Neighbor
Neighbor        V         AS   MsgRcvd   MsgSent   TblVer  InQ OutQ  Up/Down State/PfxRcd   PfxSnt Desc
10.0.1.1        4      65010        35        37        0    0    0 00:00:08            1        1 N/A
10.0.2.1        4      65020        50        45        0    0    0 00:00:39            1        1 N/A
clerk$ ping -c 1 -W 1 192.0.2.80 | grep -E "ttl|loss"
64 bytes from 192.0.2.80: icmp_seq=1 ttl=61 time=7.11 ms
```

So agree on a minute with your neighbour, by telephone, and change both ends in it. And use it only if there really is no router in between.

### Keep it, and look at the real thing

Settings typed after `conf t` are lost at the next start. `vtysh -c "write memory"` saves them, as on the [OSPF](/networking/ip/ospf/) page. `sudo ./netlab.sh fix` removes the extra network.

You cannot run commands on other people's routers, but large networks have public web pages that show their view, called *looking glasses*. RIPEstat shows the history of any address block in the world, its origin, and whether the signed list agrees. Look up the block of your own provider there. Who is the origin, and is it valid?

## Build it by hand

You will build four networks with contracts, let announcements spread, and then break a cable, steal an address block, and stop the theft. It is about 115 lines, the longest program in this section, and it is really the internet in small.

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
        return not cover or self.signed.get(block) == origin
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
show(net, "the same, two of them check")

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
the same, two of them check        192.0.2.0/24   path 65010 65030
does south know a way to harbor through office? False
```

- The paths are the same as in the lab.
- In the third line the path is shorter than before, and wrong.
- In the fourth, office *and* north check. Take `net.all[65010].checks` away, so that only office does. The line still looks right, because it shows office's own table. Ask north with `net.all[65010].route("192.0.2.80")`, and you see the trap from the lab again: north would pass the packet to south.
- **Break it on purpose:** let `may_tell` always return `True`. The last line now says `True`: south has heard of a way to harbor that leads through office and its line to north. That is a route leak.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. office wants its incoming traffic to come through south. Let the program put office's number into the path three times when it talks to north (*prepending*). Does it work? (Partly, as in the lab. With one copy, harbor sends to office by `(65010, 65001)`, through north. With three, it moves to `(65020, 65001)`, through south. north goes on sending directly, because office is its customer.)
2. Let south announce exactly harbor's /24 instead of a /25. Who falls for it, and who does not? (office does: it has heard `(65020,)` and `(65010, 65030)`, both from providers, and takes the shorter one. north does not: it has heard `(65020,)` from a peer and `(65030,)` from its customer.)
3. Build 50 networks with random contracts, in which each one buys from one or two that were there before it. How many rounds does `settle` need, and how many announcements pass? (In three runs: 8 to 10 rounds, between 3,900 and 5,200 announcements, every block reachable from everywhere, and the longest path 9 or 10 numbers. With 200 networks instead of 50, it is only 12 rounds, but about 90,000 announcements. News needs as many rounds as the longest path has steps, and paths grow slowly.)
4. In the lab, switch on the signed list at office as above. Then make a mistake in the list: `sudo ./netlab.sh run office sed -i s/65030/65031/ /run/netlab/frr/signed.json`. Before you look: what will the clerk notice, and when? (After about ten seconds, `show ip bgp` at office marks both paths to harbor with `I`. The ping still works, because this version of FRR applies the rule when a path arrives, and these arrived earlier. After `clear ip bgp * in` both are gone, and the clerk gets `Destination Net Unreachable`. **A wrong signature is a hijack that you do to yourself.** Change the number back, and run `clear ip bgp * in` once more.)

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
        return not cover or self.signed.get(block) == origin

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
    show(net, "the same, two of them check")

    net = build()
    net.settle()
    print("does south know a way to harbor through office?", any(65001 in p for p in net.all[65020].heard["192.0.2.0/24"].values()))
```

</div>
</div>

## When it breaks

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| Neighbour stays in `Active` or `Connect` | TCP port 179 does not get through, a wrong address, or a password that only one side has | `nc -vz ADDRESS 179`. **It times out:** a firewall, a wrong `neighbor` address, or the *neighbour* wants a password and ignores everybody who sends none or a wrong one. **It succeeds:** look for `NOTIFICATION` in the log. `Administrative Shutdown` means that the other side has switched you off. If there is no such line, *you* have a password set and the other side has none. Agree on one by telephone |
| Neighbour stays in `Idle`, and the log says `Bad Peer AS` | The AS number is mistyped on one side | The number that the neighbour sent is in its log. Correct `neighbor ... remote-as` |
| `(Policy)` in place of the number of blocks | FRR wants you to say what may come in and go out, and drops everything until you do. (The lab switches this off.) | Give the neighbour a `prefix-list` or a `route-map` in both directions |
| Neighbour is up, with 0 blocks received | The other side announces nothing, or your filter refuses all | Ask them for `show ip bgp neighbors YOU advertised-routes`. Then look at your own `in` filter |
| Neighbour goes up and down | An unstable line, or more blocks than the limit that you set | The log has the reason for each fall. Repair the line, or raise `maximum-prefix` after you have asked why there are more |
| `Idle (PfxCt)` | You receive more blocks than your limit | Ask the neighbour why. After the repair on their side, `clear ip bgp ADDRESS`, because it stays closed until then |
| Neighbour is dead since one side switched on `ttl-security`, and ping works | Only one side has it | `ttl` in `tcpdump -v` on port 179: 255 in one direction, 1 in the other. The counter `TcpExtTCPMinTTLDrop` rises. Both sides need the line |
| Your packets leave, and no answer comes back | Nobody has heard of your block | `PfxSnt` is 0, or `advertised-routes` lacks it. Repair: the `network` line, or your `out` filter |
| A part of a block is dead, and the rest is well | A hijack with a smaller block | `show ip bgp ADDRESS` for a dead and a living address, and compare block and origin. Refuse blocks smaller than a /24, check the signed list, and call the origin |
| It works from one network and not from another | A hijack with the same block. Or your announcement has not reached everybody, or was thrown away as invalid | Looking glasses at several providers: is the origin the same everywhere? Then check your own signature |
| Traffic suddenly goes through another continent | A leak: somebody passes on what they should not | Compare the path with yesterday's. The repair is an `out` filter at the network that leaks, so tell them |
| Your line is full of other people's traffic | *You* are leaking | `show ip bgp neighbors ADDRESS advertised-routes`. Only your own blocks and your customers' may be there |
| Your block has disappeared everywhere | You no longer announce it | A looking glass, then `show ip bgp` on your own router |

## The paper behind this

{% include paper.html id="gao-2001" %}

## Check yourself

<details class="check">
<summary>Your provider cuts your line with "maximum prefix reached". Your colleague calls them and asks for a higher limit. What do you say?</summary>
<p>First look at what you send: <code>show ip bgp neighbors ADDRESS advertised-routes</code>. If you have one block and you are sending 40, the limit has just protected the internet from a mistake of yours. Repair the filter, and then ask the provider to clear the session. A higher limit is right only if you really do have more blocks than before.</p>
</details>

<details class="check">
<summary>A network hears of a block from a customer, with a path of 5 networks, and from a provider, with a path of 2. Which does it use?</summary>
<p>Nearly always the customer's. It earns money there and pays for the other. The preference is looked at before the length.</p>
</details>

<details class="check">
<summary>Why does BGP pass on the whole path and not just a number of hops?</summary>
<p>With the list, each network can see whether it is itself in it, and so avoid a loop. It can also apply rules such as "never through that network".</p>
</details>

<details class="check">
<summary>Your company owns a /20 and announces it as one block. It is signed, with a maxLength of 20. At three in the morning, a stranger announces one /24 out of it. Who is hit? What do you do, and what stands in your way?</summary>
<p>Only the addresses in that /24 are hit, and only for visitors whose networks do not check the signed list. The others have thrown the false path away. First make your own routers refuse your own blocks from outside. Then announce the same /24 yourself. You cannot go smaller, because hardly anybody accepts less than a /24. So it helps where your path is the shorter one, or where you are a customer. But your own signature is in the way: with a maxLength of 20, your /24 is invalid too. Sign the /24 for your number as well, and expect that it takes a while until everybody has the new list. At the same time, call the network that announces it, and its provider.</p>
</details>

<details class="check">
<summary>You put a filter against small blocks into your router. <code>show ip bgp</code> is clean, and the shop is still dead. Why?</summary>
<p>Your router now sends the packet to the right neighbour. But that neighbour still has the false block in its own table, and passes the packet to the thief. A filter protects only the router that has it. Look at the traceroute: the silence begins one hop later than before.</p>
</details>

<details class="check">
<summary>In 2021 a large social network disappeared from the internet for six hours, and its staff could not even enter the buildings. The first step was a faulty command that cut the lines between its own data centres. Why did its DNS disappear from the whole internet as well?</summary>
<p>Its DNS servers announce their own addresses by BGP. They were built to take the announcement back when they can no longer reach the data centres, because one sick place should not answer for the others. Now none of them could, so all of them took it back at the same time. They were still running, but without a route to them nobody in the world could look up the names. And the tools and door locks inside used the same names. One layer took all the others with it.</p>
</details>
