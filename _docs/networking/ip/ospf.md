---
title: "OSPF"
description: Nobody types the routes. Every router tells all the others about its own cables, each draws the same map, and each works out the best ways for itself. Break a cable and watch it heal.
level: Intermediate
time: 60 min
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

Everybody calculates alone, but from the same map. So the results fit together, and there are no loops as soon as everybody has the same notes. (While a new note is still on its way, two routers can have different maps for a moment, and send a packet back and forth between them.)

### Step 5: Hello, are you there?

How does a router find its neighbours? Every 10 seconds it says hello on each cable, to the multicast group 224.0.0.5. If a neighbour says nothing for 40 seconds, it is taken for dead. If the cable goes dark, the router knows at once.

Then both ends write new notes, "I have one cable less", and send them out. Everybody updates the map and calculates again. In a small network this takes a fraction of a second.

### Step 6: What a cable costs

You choose the costs, and with them you steer the traffic. By default they follow the speed: the faster, the lower. The usual formula divides 100 Mbit/s by the speed. It is from a time when that was fast. Today it gives cost 1 for everything from 100 Mbit/s up, so a 100-gigabit cable looks no better than an old one. FRR has moved on and divides 100 Gbit/s. So with routers of two makers, the same 10-gigabit cable can cost 1 on one end and 10 on the other. **Set the same high reference value on all routers**, or set the costs by hand.

A cost is set on each end of a cable separately, and it counts for the traffic that *leaves* that end. Give both ends the same cost, unless you have a reason not to.

When a company has hundreds of routers, one divides them into **areas**. Each area has its own detailed map and knows only the summary of the others. In a small network, one area, number 0, is right.

## What people get wrong

- **"OSPF takes the route with the fewest routers."** It takes the lowest sum of costs. Three fast cables can beat one slow one.
- **"It balances by load."** It knows nothing about load. A full cable costs the same as an empty one.
- **"It protects against wrong information."** Every router believes every note. Turn on authentication, and do not speak OSPF on ports where users are.
- **"If neighbours see each other, routes are exchanged."** They must also agree on area, timers, network mask and MTU. With one of the first three wrong, they don't even become neighbours. With different MTUs, they get stuck half way.
- **"We use OSPF to talk to our internet provider."** Between organisations one uses [BGP](/networking/ip/bgp/). You do not want to show each other your maps.

## Try it yourself

{% include viz.html type="ospf" title="Everyone draws the map" %}

1. Step through the first part, and watch r4's note spread. Which router gets it from two sides at once?
2. Before you go on, work out the best way from r1 to r4 with a pencil.
3. Break the cable from r2 to r4, and follow r2's new note. Who gets it last, and by which way?
4. Break r1 to r3 instead. Which of r1's routes change? Why is the one to its neighbour r2 among them?

## See it for real

### Four routers in a ring

The lab has an extra network for this page. It needs FRR, a free routing program for Linux (`sudo apt install frr`). Start it on top of [the lab](/networking/foundations/the-lab/):

```text
$ sudo ./netlab.sh extra ospf
Four routers in a ring: r1-r2 and r2-r4 cost 10 each, r1-r3 costs 5, r3-r4 costs 20.
h1 (10.10.1.10) is behind r1, and h4 (10.10.4.10) behind r4.
Try: run r1 vtysh -c 'show ip ospf neighbor'
```

This is what you have now. The program further down builds the same ring:

```text
                 cost 10            cost 10
           +------------- r2 -------------+
           |                              |
 h1 ----- r1                              r4 ----- h4
           |                              |
           +------------- r3 -------------+
                 cost 5             cost 20

 h1 is 10.10.1.10, and h4 is 10.10.4.10.
 The cable between r1 and r2 is the network 10.1.12.0/24,
 with 10.1.12.1 on r1 and 10.1.12.2 on r2. The others likewise.
```

Each router runs its own copy of FRR. `vtysh` is FRR's command line, and `sudo ./netlab.sh run r1 vtysh ...` talks to the copy on r1. Give the routers ten seconds to find each other, and ask r1 for its neighbours:

```text
r1$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface                        RXmtL RqstL DBsmL
2.2.2.2           1 Full/-          17.333s            3.722s 10.1.12.2       to-r2:10.1.12.1                      0     0     0
3.3.3.3           1 Full/-          16.344s            3.211s 10.1.13.3       to-r3:10.1.13.1                      0     0     0
```

`Full` means that the two have the same map. On a cable between two routers, anything else for more than a few seconds is a fault. (If three or more routers share one switch, `2-Way/DROther` is healthy too. There, each router compares its map only with two chosen ones, the *designated router* and its stand-in.) `Dead Time` counts down and jumps back with every hello. The lab's routers say hello every second and give a neighbour up after four, so that you do not have to wait the usual 40.

### The map, and one note

The map is a list with one note from each router. `Seq#` is the note's number:

```text
r1$ vtysh -c "show ip ospf database"

       OSPF Router with ID (1.1.1.1)

                Router Link States (Area 0.0.0.0)

Link ID         ADV Router      Age  Seq#       CkSum  Link count
1.1.1.1        1.1.1.1           17 0x80000005 0xdb7d 5
2.2.2.2        2.2.2.2           17 0x80000004 0xb2ac 4
3.3.3.3        3.3.3.3           11 0x80000004 0xc66e 4
4.4.4.4        4.4.4.4           12 0x80000005 0x7b5c 5
```

And the note of r2, or rather its first half, about the cable to r1. (The header lines above it are left out here.) There are two entries for each cable, one for the neighbour and one for the addresses of the cable:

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

### The table that comes out

The network behind r4 is reached through r2, at cost 30: two cables at 10 each, and 10 for the network itself. (The legend at the top of the output is left out.)

```text
r1$ vtysh -c "show ip route ospf"
O   10.1.12.0/24 [110/10] is directly connected, to-r2, weight 1, 00:00:23
O   10.1.13.0/24 [110/5] is directly connected, to-r3, weight 1, 00:00:23
O>* 10.1.24.0/24 [110/20] via 10.1.12.2, to-r2, weight 1, 00:00:19
O>* 10.1.34.0/24 [110/25] via 10.1.13.3, to-r3, weight 1, 00:00:13
O   10.10.1.0/24 [110/10] is directly connected, lan, weight 1, 00:00:23
O>* 10.10.4.0/24 [110/30] via 10.1.12.2, to-r2, weight 1, 00:00:13
```

In `[110/30]`, 30 is the cost. 110 is OSPF's *distance*: when two sources know the same network, the lower distance wins. A network that is plugged in has 0, and a route typed by hand has 1. That is why the three lines of r1's own cables have no `>*`. The kernel knew those networks already.

FRR only calculates. The packets are passed on by the kernel, from its own table, as on the [Routing](/networking/ip/routing/) page. The lines that FRR has put there say `proto ospf`:

```text
r1$ ip route
10.1.12.0/24 dev to-r2 proto kernel scope link src 10.1.12.1
10.1.13.0/24 dev to-r3 proto kernel scope link src 10.1.13.1
10.1.24.0/24 nhid 20 via 10.1.12.2 dev to-r2 proto ospf metric 20
10.1.34.0/24 nhid 23 via 10.1.13.3 dev to-r3 proto ospf metric 20
10.10.1.0/24 dev lan proto kernel scope link src 10.10.1.1
10.10.4.0/24 nhid 20 via 10.1.12.2 dev to-r2 proto ospf metric 20
```

(`metric 20` is not the cost. FRR writes this fixed number behind all its routes in the kernel, and keeps the real costs to itself.)

A packet from h1 to h4 takes that way:

```text
h1$ traceroute -n -q 1 10.10.4.10
traceroute to 10.10.4.10 (10.10.4.10), 30 hops max, 60 byte packets
 1  10.10.1.1  7.444 ms
 2  10.1.12.2  0.675 ms
 3  10.1.24.4  0.208 ms
 4  10.10.4.10  1.275 ms
```

### Hellos on the wire

```text
r1$ tcpdump -t -n -i to-r2 -c 4 proto ospf
IP 10.1.12.1 > 224.0.0.5: OSPFv2, Hello, length 48
IP 10.1.12.2 > 224.0.0.5: OSPFv2, Hello, length 48
IP 10.1.12.1 > 224.0.0.5: OSPFv2, Hello, length 48
IP 10.1.12.2 > 224.0.0.5: OSPFv2, Hello, length 48
```

Each router says hello to the group 224.0.0.5, to which only OSPF routers listen. One hello in full:

```text
r1$ tcpdump -t -v -n -i to-r2 -c 1 proto ospf and src 10.1.12.2
IP (tos 0xc0, ttl 1, id 50315, offset 0, flags [none], proto OSPF (89), length 68)
    10.1.12.2 > 224.0.0.5: OSPFv2, Hello, length 48
	Router-ID 2.2.2.2, Backbone Area, Authentication Type: none (0)
	Options [External]
	  Hello Timer 1s, Dead Timer 4s, Mask 255.255.255.0, Priority 1
	  Neighbor List:
	    1.1.1.1
```

`ttl 1`: a hello never leaves its cable. Both timers are in it, and so is the list of the neighbours that r2 has heard on this cable: `1.1.1.1`. When r1 finds its own ID in that list, it knows that the cable works in both directions.

### A cable is cut

Start a ping from h1 with five packets per second. About four seconds later, in a second terminal, pull the cable between r2 and r4:

```text
r2$ ip link set to-r4 down
```

The ping ends like this:

```text
h1$ ping -i 0.2 -c 50 10.10.4.10 | tail -n 3
--- 10.10.4.10 ping statistics ---
50 packets transmitted, 49 received, +1 errors, 2% packet loss, time 9904ms
rtt min/avg/max/mdev = 0.422/0.800/2.387/0.334 ms
```

One packet of 50 was lost. (In another run, none was.) Nobody has typed a route, and the traffic goes the other way round:

```text
h1$ traceroute -n -q 1 10.10.4.10
traceroute to 10.10.4.10 (10.10.4.10), 30 hops max, 60 byte packets
 1  10.10.1.1  0.563 ms
 2  10.1.13.3  0.166 ms
 3  10.1.34.4  0.129 ms
 4  10.10.4.10  0.138 ms
```

It costs 35 now, which is 5 + 20 + 10:

```text
r1$ vtysh -c "show ip route 10.10.4.0/24"
Routing entry for 10.10.4.0/24
  Known via "ospf", distance 110, metric 35, best
  Last update 00:00:08 ago
  * 10.1.13.3, via to-r3, weight 1
```

Both ends saw the cable go dark, and each wrote a new note at once. r2's log has the moment:

```text
r2$ grep AdjChg /run/netlab/frr/r2/ospfd.log | tail -n 1
2026/12/24 07:06:09 OSPF: [Y05P2-YJVXY] AdjChg: Nbr 4.4.4.4, NbrIP 10.1.24.4 (default) on to-r4:10.1.24.2: Full -> Deleted (KillNbr)
```

And the map on r1 has changed:

```text
r1$ vtysh -c "show ip ospf database"
Link ID         ADV Router      Age  Seq#       CkSum  Link count
1.1.1.1        1.1.1.1            2 0x80000006 0xd97e 5
2.2.2.2        2.2.2.2            9 0x80000006 0x8067 2
3.3.3.3        3.3.3.3           33 0x80000004 0xc66e 4
4.4.4.4        4.4.4.4           10 0x80000007 0xe079 3
```

Compare it with the first listing. r2's note has the number 6 instead of 4, and lists 2 links instead of 4. r4's note lists 3 instead of 5. (r1's own number has gone up too, with the same five links as before. A router may write its note again at any time, and the higher number replaces the older copy everywhere.)

Put the cable back. Some seconds later the two are `Full` again:

```text
r2$ ip link set to-r4 up
r2$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface                        RXmtL RqstL DBsmL
1.1.1.1           1 Full/-          1m00s              3.295s 10.1.12.1       to-r1:10.1.12.2                      0     0     0
4.4.4.4           1 Full/-          16.165s            3.836s 10.1.24.4       to-r4:10.1.24.2                      0     0     0
```

And the old way is in use:

```text
h1$ traceroute -n -q 1 10.10.4.10
traceroute to 10.10.4.10 (10.10.4.10), 30 hops max, 60 byte packets
 1  10.10.1.1  0.575 ms
 2  10.1.12.2  0.262 ms
 3  10.1.24.4  0.146 ms
 4  10.10.4.10  0.344 ms
```

### A cable that fails without a word

A cut cable is the easy case, because both ends see the light go out. Now let the cable stay lit and lose every packet, as a broken device in the middle of a long line does. [tc](/networking/tools/tc/) can make a card do that. Start the ping again, with 60 packets, and four seconds later:

```text
r2$ tc qdisc add dev to-r4 root netem loss 100%
r4$ tc qdisc add dev to-r2 root netem loss 100%
```

This time the ping ends like this:

```text
h1$ ping -i 0.2 -c 60 10.10.4.10 | tail -n 3
--- 10.10.4.10 ping statistics ---
60 packets transmitted, 42 received, 30% packet loss, time 12017ms
rtt min/avg/max/mdev = 0.457/0.869/1.599/0.262 ms
```

18 packets are missing. At five per second, that is about three and a half seconds. Nothing told r2 that the cable was dead, and its card still says `UP`:

```text
r2$ ip -br link show to-r4
to-r4@if436      UP             ae:d5:e6:7c:4b:cb <BROADCAST,MULTICAST,UP,LOWER_UP>
```

Only the hellos were missing. After four seconds without one, r2 gave its neighbour up. (The last hello had arrived a moment before the fault, so the gap in the ping is a little shorter than four seconds.) The log names the reason:

```text
r2$ grep AdjChg /run/netlab/frr/r2/ospfd.log | tail -n 1
2026/12/24 07:06:47 OSPF: [Y05P2-YJVXY] AdjChg: Nbr 4.4.4.4, NbrIP 10.1.24.4 (default) on to-r4:10.1.24.2: Full -> Deleted (InactivityTimer)
```

`InactivityTimer`, where the cut cable gave `KillNbr`. That word tells you afterwards which kind of failure it was. With the usual timers of 10 and 40 seconds, the same fault costs up to 40 seconds. This is why people set faster hellos on important lines, or add BFD, a small protocol that asks several times per second.

Take the fault away again:

```text
r2$ tc qdisc del dev to-r4 root
r4$ tc qdisc del dev to-r2 root
r2$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface                        RXmtL RqstL DBsmL
1.1.1.1           1 Full/-          1m36s              3.969s 10.1.12.1       to-r1:10.1.12.2                      0     0     0
4.4.4.4           1 Full/-          16.483s            3.508s 10.1.24.4       to-r4:10.1.24.2                      0     0     0
```

### Steer the traffic with a cost

So far you have only read. Now change something. `conf t` opens FRR's settings, and each `-c` after it is one line typed there. Make r1's end of the cable to r2 expensive:

```text
r1$ vtysh -c "conf t" -c "interface to-r2" -c "ip ospf cost 100"
r1$ vtysh -c "show ip route 10.10.4.0/24"
Routing entry for 10.10.4.0/24
  Known via "ospf", distance 110, metric 35, best
  Last update 00:00:05 ago
  * 10.1.13.3, via to-r3, weight 1
```

The way through r2 would now cost 120, so r1 sends through r3, at 35. But look at both directions:

```text
h1$ traceroute -n -q 1 10.10.4.10
traceroute to 10.10.4.10 (10.10.4.10), 30 hops max, 60 byte packets
 1  10.10.1.1  0.599 ms
 2  10.1.13.3  0.264 ms
 3  10.1.24.4  0.165 ms
 4  10.10.4.10  0.180 ms
```

And the way back, from h4:

```text
h4$ traceroute -n -q 1 10.10.1.10
traceroute to 10.10.1.10 (10.10.1.10), 30 hops max, 60 byte packets
 1  10.10.4.1  0.673 ms
 2  10.1.24.2  0.232 ms
 3  10.1.13.1  0.186 ms
 4  10.10.1.10  0.286 ms
```

From h1, the packets go through r3. From h4, they still come back through r2 (`10.1.24.2`). A cost counts for what leaves its end of the cable. r4 adds up its own cost towards r2 and r2's cost towards r1, and nobody has changed those:

```text
r4$ vtysh -c "show ip route 10.10.1.0/24"
Routing entry for 10.10.1.0/24
  Known via "ospf", distance 110, metric 30, best
  Last update 00:00:26 ago
  * 10.1.24.2, via to-r2, weight 1
```

(Hop 3 looks odd in both listings. A Linux router answers a traceroute with the address of the card through which its *answer* leaves. r4's answer to h1 leaves towards r2. So r4 appears as `10.1.24.4`, although the packet had reached it from r3.)

**This is how you empty a cable before somebody works on it.** Raise the cost on *both* ends, and the traffic leaves it while the old way still works. How gentle is that? Here h1 and h4 ping each other fifty times per second, and in the middle of it, r1 and r2 get the cost 100 for their common cable:

```text
r1$ vtysh -c "conf t" -c "interface to-r2" -c "ip ospf cost 100"
r2$ vtysh -c "conf t" -c "interface to-r1" -c "ip ospf cost 100"
h1$ ping -i 0.02 -c 700 -q 10.10.4.10
700 packets transmitted, 700 received, 0% packet loss, time 14897ms
h4$ ping -i 0.02 -c 700 -q 10.10.1.10
700 packets transmitted, 700 received, 0% packet loss, time 14897ms
r1$ tcpdump -t -n -i to-r2
IP 10.1.12.1 > 224.0.0.5: OSPFv2, Hello, length 48
IP 10.1.12.2 > 224.0.0.5: OSPFv2, Hello, length 48
```

Not one packet is lost in this run. In yours it may be a few: r2 calculates with the new cost a moment before r4 does, sends the packets for h1 to r4, and r4 sends them back. Without `-q`, `ping` shows it as `Time to live exceeded`. That is still far less than a pulled cable can cost. And only when `tcpdump` shows nothing but hellos on the cable do you say "now you can pull it". (Look before that whether the other way is wide enough for the additional load.) If somebody pulls it without this, you lose at least what is on the way, and [much more](#a-cable-that-fails-without-a-word) if the cards don't notice. Afterwards, wait for `Full`, and then put the costs back, on both ends:

```text
r2$ vtysh -c "conf t" -c "interface to-r1" -c "ip ospf cost 10"
r1$ vtysh -c "conf t" -c "interface to-r2" -c "ip ospf cost 10"
r1$ vtysh -c "show ip route 10.10.4.0/24"
Routing entry for 10.10.4.0/24
  Known via "ospf", distance 110, metric 30, best
  Last update 00:00:05 ago
  * 10.1.12.2, via to-r2, weight 1
```

### Three faults to find and repair

Each of these is a classic. Break it, read what the routers say, and repair it. After each repair, wait until `show ip ospf neighbor` says `Full` again.

**1. The two ends disagree about the timers.**

```text
r2$ vtysh -c "conf t" -c "interface to-r4" -c "ip ospf hello-interval 5"
```

A few seconds later, each has lost the other:

```text
r2$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface                        RXmtL RqstL DBsmL
1.1.1.1           1 Full/-          2m04s              3.459s 10.1.12.1       to-r1:10.1.12.2                      0     0     0
r4$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface                        RXmtL RqstL DBsmL
3.3.3.3           1 Full/-          1m58s              3.671s 10.1.34.3       to-r3:10.1.34.4                      0     0     0
```

The cable is fine and the hellos arrive. They are thrown away, and each log says why:

```text
r4$ tail -n 1 /run/netlab/frr/r4/ospfd.log
2026/12/24 07:07:42 OSPF: [YMNZB-QCM62][EC 134217741] Packet 2.2.2.2 [Hello:RECV]: HelloInterval mismatch on to-r2:10.1.24.4 (expected 1, but received 5).
r2$ tail -n 1 /run/netlab/frr/r2/ospfd.log
2026/12/24 07:07:45 OSPF: [YMNZB-QCM62][EC 134217741] Packet 4.4.4.4 [Hello:RECV]: HelloInterval mismatch on to-r4:10.1.24.2 (expected 5, but received 1).
```

If you cannot read the logs, a capture shows the same, because both timers are in every hello. (`-l` makes tcpdump hand each line to `grep` at once.)

```text
r4$ tcpdump -l -t -v -n -i to-r2 -c 7 proto ospf | grep Timer
	  Hello Timer 5s, Dead Timer 4s, Mask 255.255.255.0, Priority 1
	  Hello Timer 1s, Dead Timer 4s, Mask 255.255.255.0, Priority 1
	  Hello Timer 1s, Dead Timer 4s, Mask 255.255.255.0, Priority 1
	  Hello Timer 1s, Dead Timer 4s, Mask 255.255.255.0, Priority 1
	  Hello Timer 1s, Dead Timer 4s, Mask 255.255.255.0, Priority 1
	  Hello Timer 1s, Dead Timer 4s, Mask 255.255.255.0, Priority 1
	  Hello Timer 5s, Dead Timer 4s, Mask 255.255.255.0, Priority 1
```

And each router tells you what it has set:

```text
r2$ vtysh -c "show ip ospf interface to-r4" | grep Timer
  Timer intervals configured, Hello 5s, Dead 4s, Wait 4s, Retransmit 5
r4$ vtysh -c "show ip ospf interface to-r2" | grep Timer
  Timer intervals configured, Hello 1s, Dead 4s, Wait 4s, Retransmit 5
```

The repair is to make both ends the same:

```text
r2$ vtysh -c "conf t" -c "interface to-r4" -c "ip ospf hello-interval 1"
r2$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface                        RXmtL RqstL DBsmL
1.1.1.1           1 Full/-          2m32s              3.430s 10.1.12.1       to-r1:10.1.12.2                      0     0     0
4.4.4.4           1 Full/-          13.031s            3.961s 10.1.24.4       to-r4:10.1.24.2                      0     0     0
```

**2. The two ends disagree about the largest packet.**

```text
r2$ ip link set to-r4 mtu 1400
r2$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface                        RXmtL RqstL DBsmL
1.1.1.1           1 Full/-          2m44s              3.339s 10.1.12.1       to-r1:10.1.12.2                      0     0     0
4.4.4.4           1 ExStart/-       11.131s            3.877s 10.1.24.4       to-r4:10.1.24.2                      0     0     0
```

`ExStart`, and no further. The two hear each other's hellos, so they begin to compare their maps, and the first packet of that comparison names the sender's MTU. r2's log:

```text
r2$ tail -n 1 /run/netlab/frr/r2/ospfd.log
2026/12/24 07:08:21 OSPF: [XZZ9Y-NNTMQ][EC 134217741] Packet[DD]: Neighbor 4.4.4.4 MTU 1500 is larger than [to-r4:10.1.24.2]'s MTU 1400
```

Compare the two ends of the cable:

```text
r2$ ip link show to-r4
437: to-r4@if436: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1400 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether ae:d5:e6:7c:4b:cb brd ff:ff:ff:ff:ff:ff link-netns r4
r4$ ip link show to-r2
436: to-r2@if437: <BROADCAST,MULTICAST,UP,LOWER_UP> mtu 1500 qdisc noqueue state UP mode DEFAULT group default qlen 1000
    link/ether b2:5a:96:3c:e6:42 brd ff:ff:ff:ff:ff:ff link-netns r2
```

This fault hides well. The ping from h1 to h4 still works, because the ring has a second way:

```text
h1$ ping -c 2 10.10.4.10 | tail -n 2
2 packets transmitted, 2 received, 0% packet loss, time 1003ms
rtt min/avg/max/mdev = 1.237/2.164/3.091/0.927 ms
```

Nobody complains until that second way fails too. So after a change, look at the neighbours of every router, and not only at whether the traffic flows. The repair:

```text
r2$ ip link set to-r4 mtu 1500
r2$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface                        RXmtL RqstL DBsmL
1.1.1.1           1 Full/-          3m08s              3.761s 10.1.12.1       to-r1:10.1.12.2                      0     0     0
4.4.4.4           1 Full/-          14.694s            3.308s 10.1.24.4       to-r4:10.1.24.2                      0     0     0
```

**3. A network that nobody announces.**

Somebody tidies up r4's settings, and makes its `network` line narrower:

```text
r4$ vtysh -c "conf t" -c "router ospf" -c "no network 10.0.0.0/8 area 0" -c "network 10.1.0.0/16 area 0"
```

From h1, the network behind r4 is gone:

```text
h1$ ping -c 2 10.10.4.10
PING 10.10.4.10 (10.10.4.10) 56(84) bytes of data.
From 10.10.1.1 icmp_seq=1 Destination Net Unreachable
From 10.10.1.1 icmp_seq=2 Destination Net Unreachable

--- 10.10.4.10 ping statistics ---
2 packets transmitted, 0 received, +2 errors, 100% packet loss, time 1003ms
```

`Destination Net Unreachable` from 10.10.1.1 means that r1 itself has no route. Yet both of its neighbours are `Full`:

```text
r1$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface                        RXmtL RqstL DBsmL
2.2.2.2           1 Full/-          3m25s              3.036s 10.1.12.2       to-r2:10.1.12.1                      0     0     0
3.3.3.3           1 Full/-          3m24s              3.586s 10.1.13.3       to-r3:10.1.13.1                      0     0     0
```

So the routers talk, and one of them does not say everything. Whose note should name 10.10.4.0? That of r4. Read its networks:

```text
r1$ vtysh -c "show ip ospf database router 4.4.4.4" | grep -A1 "Stub Network"
    Link connected to: Stub Network
     (Link ID) Net: 10.1.24.0
--
    Link connected to: Stub Network
     (Link ID) Net: 10.1.34.0
```

Two networks, where there should be three. On r4 itself:

```text
r4$ vtysh -c "show ip ospf interface lan"
lan is up
  ifindex 444, MTU 1500 bytes, BW 10000 Mbit <UP,BROADCAST,RUNNING,MULTICAST>
  OSPF not enabled on this interface
```

The settings say why:

```text
r4$ vtysh -c "show running-config" | grep -A4 "^router ospf"
router ospf
 ospf router-id 4.4.4.4
 log-adjacency-changes
 network 10.1.0.0/16 area 0
exit
```

`network 10.1.0.0/16 area 0` means: speak OSPF on every card whose address is in 10.1.0.0/16. The card `lan` has 10.10.4.1, and that is outside. Add a line that covers it:

```text
r4$ vtysh -c "conf t" -c "router ospf" -c "network 10.10.4.0/24 area 0"
```

The ping works again:

```text
h1$ ping -c 2 10.10.4.10
PING 10.10.4.10 (10.10.4.10) 56(84) bytes of data.
64 bytes from 10.10.4.10: icmp_seq=1 ttl=61 time=5.35 ms
64 bytes from 10.10.4.10: icmp_seq=2 ttl=61 time=0.453 ms

--- 10.10.4.10 ping statistics ---
2 packets transmitted, 2 received, 0% packet loss, time 1003ms
rtt min/avg/max/mdev = 0.453/2.901/5.350/2.448 ms
```

The third network is back in the note:

```text
r1$ vtysh -c "show ip ospf database router 4.4.4.4" | grep -A1 "Stub Network"
    Link connected to: Stub Network
     (Link ID) Net: 10.1.24.0
--
    Link connected to: Stub Network
     (Link ID) Net: 10.1.34.0
--
    Link connected to: Stub Network
     (Link ID) Net: 10.10.4.0
```

### Find it yourself

Now the ring hides something from you. Build it fresh (`fix`, then `extra ospf`), and write down how a healthy day looks, because you will compare with it:

- r1 and r4 have two neighbours each, and every one is `Full`.
- `traceroute -n -q 1 -w 1 -m 6 10.10.4.10` on h1 goes over 10.1.12.2, that is r2. The way back, from h4 to 10.10.1.10, goes over r2 as well.
- `ping -c 20 -i 0.2 -q 10.10.4.10` on h1 loses nothing.

Save this as `hide-ospf.sh`, next to `netlab.sh`. It breaks one of six things and does not tell you which:

```bash
run="sudo ./netlab.sh run"
tell() { $run "$1" vtysh -c "conf t" -c "$2" -c "$3"; }
case $((RANDOM % 6)) in
  0) tell r2 "interface to-r1" "ip ospf hello-interval 5" ;;
  1) $run r2 ip link set to-r1 mtu 1400 ;;
  2) tell r4 "interface to-r2" "ip ospf passive" ;;
  3) tell r4 "interface to-r2" "ip ospf cost 100" ;;
  4) tell r4 "router ospf" "no network 10.0.0.0/8 area 0"
     tell r4 "router ospf" "network 10.1.0.0/16 area 0" ;;
  5) $run r2 tc qdisc add dev to-r4 root netem loss 40% ;;
esac > /dev/null
```

Run it with `bash hide-ospf.sh`, wait ten seconds, and compare with your three notes. If all three are right, compare again a minute later, because one of the six comes and goes. In most of the six cases, nobody in the two offices would notice anything. Find the place, repair it, and prove it with the same three notes.

<details class="solution" markdown="1">
<summary>How to tell the six apart</summary>

| What you see | So | The repair |
| --- | --- | --- |
| h1's router says `Destination Net Unreachable` (`!N` in traceroute), and all neighbours are `Full` | Nobody announces 10.10.4.0. On r4, `show ip ospf interface lan` says `OSPF not enabled` | On r4, under `router ospf`: `network 10.10.4.0/24 area 0` |
| Both ways go over r3. r1 lists only r3 | r1 and r2 do not accept each other's hellos. r1's log: `HelloInterval mismatch ... (expected 1, but received 5)` | On r2, `interface to-r1`: `ip ospf hello-interval 1` |
| Both ways go over r3. r1 lists r2 with `ExStart` or `Exchange`, and it stays there | The hellos pass, and the map does not. r2's log: `MTU 1500 is larger than ... MTU 1400`. (Only the end with the *smaller* number writes this. r1's log says nothing, so read both) | On r2: `ip link set to-r1 mtu 1500` |
| Both ways go over r3. r4 lists only r3 | One end is silent. `tcpdump -t -n -i to-r2 proto ospf` on r4 shows only the hellos of 10.1.24.2. `show ip ospf interface to-r2` says `No Hellos (Passive interface)` | On r4, `interface to-r2`: `no ip ospf passive` |
| All are `Full`. The way there goes over r2, and the way back over r3 | The two ends of a cable have different costs. On r4, `show ip ospf interface to-r2` says `Cost: 100`, and on r2 the same cable says 10 | On r4, `interface to-r2`: `ip ospf cost 10` |
| It changes all the time. Now r4 shows r2 as `Full`, now in `ExStart`, now not at all. While the way goes over r2, a quarter or more of the pings is lost, and while it goes over r3, none | A bad cable, which loses hellos too. (With a wrong MTU, `ExStart` *stays*.) r4's log gets a new line with `InactivityTimer` several times a minute. Ping along the cables, one cable at a time: `ping -c 50 -i 0.1 -q 10.1.12.2` on r1 loses nothing, and `ping -c 50 -i 0.1 -q 10.1.24.4` on r2 loses 40 percent | `tc qdisc show dev to-r4` on r2 shows a forgotten test. `tc qdisc del dev to-r4 root` |

Three lessons from this. A network with a spare way hides its faults, so look at the neighbours every day, and not only when somebody complains. Two ends of one cable must have the same settings, so always look at both. And OSPF does not notice a bad cable as long as one hello in four arrives. It chooses the way by cost, and the cost knows nothing of loss.

</details>

### A neighbour nobody invited

Two routers become neighbours because they hear each other's hello. Nobody asks who the other one is. In the ring this is what you want. But r1 also has a port called `lan`, and there is no router behind it, only the desks of an office. If r1 says hello there too, then every desk can answer.

```text
h1$ ping -c 1 -W 1 10.10.4.10 | grep -E "ttl|loss"
64 bytes from 10.10.4.10: icmp_seq=1 ttl=61 time=11.8 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
$ sudo ./netlab.sh extra guestrouter
The ring of the page about OSPF. In the office behind r1, somebody is trying out a router of their
own, on h1, for a course. They have copied the settings from a book.
```

**The complaint** comes from the other end of the company, 10 to 15 seconds later. (OSPF needs this time to get to know a new neighbour. Before that, everything still works.) h4 (10.10.4.10) is an important machine behind r4, and r3 can't reach it any more:

```text
r3$ ping -c 2 -W 1 10.10.4.10 | grep -E "ttl|loss|From"
2 packets transmitted, 0 received, 100% packet loss, time 1010ms
```

Two pings are lost, and nothing is written. Is a cable cut? Then the ring would have chosen the other way. So ask r3 for the way that it takes:

```text
r3$ vtysh -c "show ip route 10.10.4.10" | head -n 9
Routing entry for 10.10.4.0/25
  Known via "ospf", distance 110, metric 25, best
  Last update 00:00:06 ago
  * 10.1.13.1, via to-r1, weight 1
```

Read two things here. The way goes `via 10.1.13.1`, to **r1**. But 10.10.4.0 is behind **r4**! And it says `10.10.4.0/25`. Your network is a /24. Nobody in your company has a /25. Somebody announces *half* of your network, and [the most exact route wins](/networking/ip/routing/), whatever it costs. Go where the way leads, and ask r1 for its neighbours:

```text
r1$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface …
9.9.9.9           1 Full/-          16.396s            3.895s 10.10.1.10      lan:10.10.1.1 …
2.2.2.2           1 Full/-          31.225s            3.836s 10.1.12.2       to-r2:10.1.12.1 …
3.3.3.3           1 Full/-          30.236s            3.954s 10.1.13.3       to-r3:10.1.13.1 …
```

`2.2.2.2` and `3.3.3.3` are in your plan. `9.9.9.9` is not, and it is on the port `lan`. The rest you know: the hardware address, and from there the port of the switch.

```text
r1$ ip neigh show 10.10.1.10
10.10.1.10 dev lan lladdr 3e:b0:04:a8:8e:67 REACHABLE proto zebra
r1$ tail -n 1 /run/netlab/frr/r1/ospfd.log
2026/12/29 04:00:08 OSPF: [Y05P2-YJVXY] AdjChg: Nbr 9.9.9.9, NbrIP 10.10.1.10 (default) on lan:10.10.1.1: Load …
```

The last line of the log is what you should have received as an alarm, by [Monitoring](/networking/services/monitoring/): a *new* neighbour that became `Full`. This happens on the day when you install a router. On any other day, somebody has to look.

It was no attack. Somebody has tried out a router for a course, and copied the settings from a book. With bad luck, the same machine would have announced your whole company.

**First aid** is the switch port. **The block** is one line: this port stays silent. r1 goes on announcing the network behind it, but it says no hello there, and hears none:

```text
r1$ vtysh -c "conf t" -c "interface lan" -c "ip ospf passive"; sleep 5
r1$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface …
2.2.2.2           1 Full/-          43.516s            3.547s 10.1.12.2       to-r2:10.1.12.1 …
3.3.3.3           1 Full/-          42.527s            3.667s 10.1.13.3       to-r3:10.1.13.1 …
r3$ ping -c 1 -W 1 10.10.4.10 | grep -E "ttl|loss"
64 bytes from 10.10.4.10: icmp_seq=1 ttl=63 time=0.695 ms
1 packets transmitted, 1 received, 0% packet loss, time 0ms
```

The guest is gone, and h4 is back. So here is a rule for every router: **`ip ospf passive` on every port, except those with a router of yours behind them.** Such a silent port is called a **passive interface**. Many routers can turn it round, so that all ports are silent and you name the exceptions. In FRR and on Cisco routers this is `passive-interface default` under `router ospf`. With it, a port that is added next year is silent too, and nobody has to remember it. (Name the exceptions first, with `no ip ospf passive` on each port that leads to a router of yours. Otherwise this one line takes all your neighbours away.)

### A key for the others

On the cables between the routers, somebody has to speak. If such a cable runs through a cellar, or through the network of another company, give both ends a key. Each message then carries a signature, and a message without the right one is thrown away:

```text
r1$ vtysh -c "conf t" -c "interface to-r2" -c "ip ospf authentication message-digest" \
    -c "ip ospf message-digest-key 1 md5 blue-harbour"
r2$ vtysh -c "conf t" -c "interface to-r1" -c "ip ospf authentication message-digest" \
    -c "ip ospf message-digest-key 1 md5 blue-harbour"
r1$ timeout 3 tcpdump -t -v -n -c 1 -i to-r2 proto ospf 2> /dev/null
IP (tos 0xc0, ttl 1, id 13659, offset 0, flags [none], proto OSPF (89), length 84)
    10.1.12.1 > 224.0.0.5: OSPFv2, Hello, length 48
        Router-ID 1.1.1.1, Backbone Area, Authentication Type: MD5 (2)
        Key-ID: 1, Auth-Length: 16, Crypto Sequence Number: 0x6b333529
        Options [External]
          Hello Timer 1s, Dead Timer 4s, Mask 255.255.255.0, Priority 1
          Neighbor List:
            2.2.2.2
```

`Authentication Type: MD5`, and a number that rises with every message, so that nobody can play an old one again. The key itself is not in there. MD5 is an old method. If both of your routers can do more, use `hmac-sha-256`, which is a *key chain* in FRR and Cisco. (FRR can do it from version 9.1 on. The 8.4 of Ubuntu 24.04 cannot.) A signature is not a secret: everybody on the cable can still *read* your map.

**The fault that this causes** is the most common one of all: the two keys are not the same. On r2 somebody types `blue-harbor`, without the u. Five seconds later:

```text
r1$ vtysh -c "show ip ospf neighbor"

Neighbor ID     Pri State           Up Time         Dead Time Address         Interface …
3.3.3.3           1 Full/-          30.147s            3.065s 10.1.13.3       to-r3:10.1.13.1 …
r1$ tail -n 2 /run/netlab/frr/r1/ospfd.log
2026/12/29 04:21:03 OSPF: [PZGE1-BMMXB][EC 134217740] interface to-r2:10.1.12.1: ospf_check_md5 checksum mismatch, Router-ID: 2.2. …
```

r2 has disappeared from the list. It looks like a cut cable, and `ping 10.1.12.2` works. This contrast is your hint: **the cable is good, and the neighbour is gone, so the two don't understand each other.** The log says it in clear words: `checksum mismatch`. Compare the keys on both routers with `show running-config` (yes, it shows them in plain text, so treat the saved file as a secret). Repair the wrong one, and count the neighbours again.

Because the ring has a second way, nobody in the offices noticed any of this. So plan a change of keys like this: one cable at a time, both ends within half a minute (after 40 seconds without a valid hello the neighbour is dropped), and then look at the neighbours, before you go to the next cable. If you do all cables first, and then look, you may have locked yourself out of half of your routers.

### Keep what you changed

What you type after `conf t` works at once, and it is forgotten when the program starts again. To keep it, save it:

```text
r1$ vtysh -c "write memory"
Note: this version of vtysh never writes vtysh.conf

Warning: attempting direct configuration write without watchfrr.
File permissions and ownership may be incorrect, or write may fail.

Building Configuration...
Integrated configuration saved to /run/netlab/frr/r1/frr.conf
[OK]
```

On a real router the file is `/etc/frr/frr.conf`, and FRR reads it at every start. Here it lies in the lab's own folder and is thrown away with the lab. (The warning is about the lab too: FRR's guard program `watchfrr` does not run there.) `cat /run/netlab/frr/r1/frr.conf` prints what was saved. Its lines for the cable to r2:

```text
interface to-r2
 ip ospf authentication message-digest
 ip ospf cost 10
 ip ospf dead-interval 4
 ip ospf hello-interval 1
 ip ospf message-digest-key 1 md5 blue-harbour
 ip ospf network point-to-point
exit
```

A change that was typed and never saved is a common reason why a network works for months and breaks after a power cut.

`sudo ./netlab.sh fix` removes the ring and builds the plain lab again.

## Build it by hand

You will build routers that describe themselves, flood their notes, and find the shortest ways. It is the ring from the lab. About 75 lines.

### Build 1: A router describes itself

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

### Build 5: Use it

```python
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

Put the five pieces into one file in this order, and it runs. The complete program below is the same, with the lines of Build 5 inside `if __name__ == "__main__":`.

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

- Cost 30 through r2, as on the lab's ring. After the break, 35 through r3.
- Six messages were enough to tell everybody.
- **Break it on purpose:** send out only r4's new note, and leave out r2's. The result is the same, because of the rule that both must agree. Then remove that rule as well, and r1 goes on sending through r2, into the broken cable.

### Take it further

Try each one before you open the solutions. The results to expect are in brackets.

1. Write the distance-vector way from Step 1, and make it count up. Then add RIP's cure: everything above 15 means unreachable. (Take r1, r2 and r4 in a line, with a network behind r4, and cut the cable between r2 and r4. r2 then says 3 hops, r1 says 4, r2 says 5, and so on without an end, because each believes that the other knows a way. With the cure it ends after 13 such messages: the next one would say 16, and both give the network up. RIP sends its messages every 30 seconds, so counting up that far can take minutes. And no network that uses it may be more than 15 routers wide.)
2. If two ways cost the same, keep both first steps. Real routers then share the traffic between them. (Give the cable from r3 to r4 the cost 15. Both ways from r1 to r4 then cost 20, and the answer is `(20, ['r2', 'r3'])`.)
3. Build 20 routers with random cables, break one cable after the other, and check after each that every router's tables lead to the destination without a loop. (In a run with 34 cables, each of the 400 walks from one router to another either arrives or ends at a router that knows no way, after every single cut. None goes in a circle. That stays true when the network has fallen into parts that no longer hear each other's news, because a cable counts only if both of its ends mention it.)

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# Goes below the program from "In code".
import random


def count_up(limit: int | None, steps: int = 6) -> list[str]:
    """1. r1 - r2 - r4 in a line, and a network behind r4. Each router only
    knows "how many hops, and through whom". The cable between r2 and r4 has
    just been cut, and r2 has thrown its route away."""
    hops = {"r1": 2, "r2": None}
    lines = []
    for step in range(steps):
        me, other = ("r2", "r1") if step % 2 == 0 else ("r1", "r2")
        hops[me] = hops[other] + 1            # "my neighbour knows a way"
        if limit is not None and hops[me] > limit:
            lines.append(f"{me}: more than {limit} hops means no way")
            lines.append(f"{other}: my way went through {me}, so no way")
            break
        lines.append(f"{me}: {hops[me]} hops, through {other}")
    return lines


def distances(notes: dict[str, dict], start: str) -> dict[str, int]:
    """Dijkstra again, from any router of the map, costs only."""
    best: dict[str, int] = {}
    queue = [(0, start)]
    while queue:
        cost, name = heapq.heappop(queue)
        if name in best:
            continue
        best[name] = cost
        for n, c in notes.get(name, {}).get("links", {}).items():
            if n not in best and name in notes.get(n, {}).get("links", {}):
                heapq.heappush(queue, (cost + c, n))
    return best


def first_steps(me: Router, goal: str) -> tuple[int, list[str]]:
    """2. Every neighbour through which the goal costs the least."""
    cost = distances(me.notes, me.name)[goal]
    steps = [n for n, c in me.links.items()
             if c + distances(me.notes, n).get(goal, cost) == cost]
    return cost, sorted(steps)


def random_net(count: int, more: int, rng: random.Random) -> Network:
    """3. A tree first, so that all are connected, then more cables."""
    net = Network()
    for i in range(1, count):
        net.link(f"r{i}", f"r{rng.randrange(i)}", rng.randint(1, 20))
    while more:
        a, b = rng.sample(sorted(net.routers), 2)
        if b not in net.routers[a].links:
            net.link(a, b, rng.randint(1, 20))
            more -= 1
    return net


def walk(net: Network, start: str, goal: str) -> str:
    """Go from router to router, as a packet does, by each one's own table."""
    here, seen = start, set()
    while here != goal:
        if here in seen:
            return "loop"
        seen.add(here)
        best = shortest(net.routers[here])
        if goal not in best:
            return "no way"
        here = best[goal][1]
    return "arrived"


def cut_and_check(count: int = 20, more: int = 15, seed: int = 1) -> None:
    rng = random.Random(seed)
    net = random_net(count, more, rng)
    for name in net.routers:
        net.flood(name)
    cables = sorted({tuple(sorted((a, b)))
                     for a, r in net.routers.items() for b in r.links})
    rng.shuffle(cables)
    loops = 0
    for cut, (a, b) in enumerate(cables, 1):
        del net.routers[a].links[b], net.routers[b].links[a]
        net.flood(a)
        net.flood(b)
        ends = [walk(net, s, g) for s in net.routers for g in net.routers]
        loops += ends.count("loop")
        if cut in (1, 10, 20, len(cables)):
            print(f"  after {cut:2} cuts: {ends.count('arrived'):3} walks"
                  f" arrive, {ends.count('no way'):3} have no way,"
                  f" {ends.count('loop')} go in circles")
    print(f"  {len(cables)} cables cut, {loops} loops in all,"
          f" {net.messages} messages")


if __name__ == "__main__":
    print("1. counting up")
    for line in count_up(limit=None):
        print("  ", line)
    print("   ... and so on, without an end. With RIP's cure:")
    cured = count_up(limit=15, steps=99)
    print("  ", len(cured) - 2, "such lines, the last one is:", cured[-3])
    for line in cured[-2:]:
        print("  ", line)

    print("2. two ways at the same price")
    net = Network()
    for a, b, cost in (("r1", "r2", 10), ("r2", "r4", 10),
                       ("r1", "r3", 5), ("r3", "r4", 15)):
        net.link(a, b, cost)
    for name in net.routers:
        net.flood(name)
    print("   from r1 to r4:", first_steps(net.routers["r1"], "r4"))

    print("3. 20 routers, and one cable after the other is cut")
    cut_and_check()
```

</details>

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

| What you see | Likely cause | How to check, and the repair |
| --- | --- | --- |
| No neighbour at all | Hellos do not arrive, or are thrown away: a firewall, the wrong network mask, a different area or timers | `tcpdump -v proto ospf` on both sides, and compare what the two say. The log names the reason, such as `HelloInterval mismatch`. Make both ends the same |
| Neighbour stuck in `ExStart` or `Exchange` | The two sides have different MTUs | `ip link` on both, and the log (`MTU 1500 is larger than`). Set the same MTU on both ends |
| Neighbour is `Full`, but a network is missing | The network is not announced | `show ip ospf database router ID` for the router that should name it. There, `show ip ospf interface NAME`. Repair: a `network` line that covers the card |
| Traffic takes a slow cable | Costs that do not fit the speed | Add up the costs of both ways. Set `ip ospf cost` on the cards |
| Packets go one way and come back another | A cost was changed on one end of a cable only | traceroute from both sides. Set the same cost on both ends |
| Neighbours come and go | Lost hellos: a bad cable, or an overloaded router | `grep AdjChg` in the log: `InactivityTimer` means that hellos were missing. Interface error counters, [ethtool](/networking/tools/ethtool/) |
| A line fails, and traffic stops for up to 40 seconds although there is another way | The line failed without going dark, so only the missing hellos gave it away | The log says `InactivityTimer`. Faster hellos on that line, or BFD |
| After a restart, an old fault is back | The repair was typed and never saved | Compare `show running-config` with the saved file. `write memory` |
| Some ways make no sense, and the map has one note fewer than you have routers | Two routers with the same ID, from a copied configuration | Count the notes in `show ip ospf database`. Give each router its own `ospf router-id`, and then type `clear ip ospf process`, because FRR keeps the old one until then |
| A network is suddenly somewhere else, and the route is smaller than yours (/25 in place of /24) | A router that nobody invited | `show ip ospf neighbor` where the way leads: a number that is not in your plan. Repair: `ip ospf passive` on every port without a router |
| The cable answers a ping, and the neighbour is gone, since "security was improved" | The keys differ | The log says `checksum mismatch`. If only one end has a key, the log gives no reason. Then `tcpdump -v proto ospf` shows `Authentication Type: MD5` from one end and `none` from the other. Compare both ends |

## Check yourself

<details class="check">
<summary>You make the port to the desks passive. A colleague is afraid that the other routers will now forget the network of the desks. Is that right?</summary>
<p>No. A passive port sends no hello and accepts none, but its network is still in the note that the router writes for the others. Prove it: on another router, <code>show ip route 10.10.1.0</code> still has the way. What does disappear is every neighbour on that port. So the one mistake to avoid is to make a port passive that has a router of yours behind it.</p>
</details>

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

<details class="check">
<summary>You set the cost 100 on r1's card towards r2. The packets from h1 now avoid r2, but the packets from h4 to h1 still come through r2. Is something broken?</summary>
<p>No. A cost belongs to one end of a cable, and counts for the packets that leave there. r4 adds up the costs on its own way to r1: its cost towards r2, and r2's cost towards r1. Nobody has changed those. To empty the cable in both directions, raise the cost on r2's end as well.</p>
</details>

<details class="check">
<summary>After a change at night, every ping in the network still works. Why should you look at the neighbour lists of all routers anyway?</summary>
<p>A neighbour that is stuck, for example in <code>ExStart</code> because the MTUs differ, takes its cable out of the map. As long as there is another way, the traffic goes round and nobody notices. But the spare way is gone, and the next single failure cuts the network in two.</p>
</details>
