---
title: "Map a network you have never seen"
kind: playbook
description: Two ways to understand an unknown network quickly. Read somebody's drawing with six questions, or make your own with nine commands and a pencil.
level: Intermediate
time: 30 min
prereqs:
  - /networking/diagnosis/the-method/
  - /networking/design/topologies/
  - /networking/tools/traceroute/
  - /networking/tools/nmap/
next:
  - /networking/diagnosis/error-messages/
  - /networking/diagnosis/cannot-connect/
---

## The situation

First day at a new customer. Something does not work, everybody looks at you, and you do not know the network. Is there a drawing? "Somewhere, yes. But it is from before the move."

You can't find a fault on a path that you don't know. So before you repair anything, you need a map. It does not have to be complete. It has to be good enough to put your finger on it and say: "The packet goes along here."

## The way through

There are two ways to such a map: read one, or make one. Usually you do both, because the drawing says how it **should** be, and the commands say how it **is**.

{% include viz.html type="net-scene" group="map" title="Reading a map, and making one" %}

1. Play **One laptop, nine commands**. Before each step, think: which command would I run now?
2. Choose **A drawing, read in two minutes**. At each question, stop and look for the answer yourself.
3. At question 5, take away **router 1** in your head instead of core 1. Who notices?

### Way one: read a drawing

The mistake is to start at the top left and look at every box. After three minutes you have seen everything and understood nothing. Ask these six questions instead, always in this order.

1. **Where is the edge?** Find the internet and what touches it.
2. **Where are the borders between networks?** Look for prefixes such as `10.1.0.0/24`. A box that touches two of them is a router, even if it says "switch", "firewall" or "server" on it.
3. **How does one packet travel inside?** From a computer to the file server, with your finger.
4. **How does one travel to the outside?** What do both ways have in common?
5. **What if this is gone?** Do this with every box that is there only once. You know this from [shapes of networks](/networking/design/topologies/).
6. **What is not in the drawing?** Its date. Which VLANs run over which cable. Which ports a firewall lets through. Where the addresses come from.

After that you can say one sentence about the network, and this is the test: "Two floors and a server room, two cores route between them, two lines out, and floor 2 hangs on a single cable." If you can say it, you have understood it.

### Way two: make one

You have a laptop and a socket in the wall. Paper on the table, write everything down at once. Each command gives you one or two boxes.

| | You want to know | Command on Linux | On a Mac |
| --- | --- | --- | --- |
| 1 | Who am I, and how big is my network? | `ip -br addr` | `ifconfig` |
| 2 | Where is the exit? | `ip route` | `netstat -rn -f inet` |
| 3 | Who answers names? | `resolvectl status` or `/etc/resolv.conf` | `scutil --dns` |
| 4 | Who else is on my cable? | `nmap -sn 192.168.10.0/24` | the same |
| 5 | What lies behind the exit? | `traceroute -n 192.0.2.80` | the same |
| 6 | Where are the internal servers? | `traceroute` to each that you are told about | the same |
| 7 | What are they called, and whose are they? | `dig +short -x ADDRESS`, `whois` | the same |
| 8 | What do they do? | `nmap -F ADDRESS` | the same |
| 9 | Which switch, which socket? | `lldpcli show neighbors` | `tcpdump`, see [All Commands](/networking/tools/reference/) |

Here are the two that bring the most, in the lab. The first one finds the neighbours:

```text
laptop$ nmap -sn 192.168.10.0/24
Nmap scan report for gw.harbor.internal (192.168.10.1)
Host is up (0.0081s latency).
MAC Address: 02:00:00:00:10:01 (Unknown)
Nmap scan report for 192.168.10.30
Host is up (0.0010s latency).
MAC Address: 02:00:00:00:10:30 (Unknown)
Nmap scan report for 192.168.10.20
Host is up.
Nmap done: 256 IP addresses (3 hosts up) scanned in 4.04 seconds
```

And the second finds everything behind the router:

```text
laptop$ traceroute -q 1 192.0.2.80
traceroute to 192.0.2.80 (192.0.2.80), 30 hops max, 60 byte packets
 1  gw.harbor.internal (192.168.10.1)  20.696 ms
 2  203.0.113.1 (203.0.113.1)  9.672 ms
 3  198.51.100.2 (198.51.100.2)  26.194 ms
 4  web.harbor.example (192.0.2.80)  26.500 ms
```

How to read such a list as a map:

- **From private to public**: between line 1 and line 2, the address leaves 192.168. There ends your own network, and there is [NAT](/networking/ip/nat/). Everything after that belongs to somebody else.
- **The time jumps**: 9 ms, 26 ms. The two have a long cable between them. A large jump of 80 ms or more is an ocean.
- **Names give away more than they should.** `fra-core2-ae1` is a core router in Frankfurt, on a bundle of cables.
- **Each line shows only the near side** of a router. Its other addresses you find by coming from another direction.

### Ask the machines themselves

As soon as you are allowed to log in to a router or a switch, it goes much faster. Three commands on the router replace half an hour of scanning:

```text
gw$ ip -br addr
eth0@if8         UP             192.168.10.1/24 2001:db8:10::1/64 fe80::ff:fe00:1001/64
eth1@if12        UP             192.168.20.1/24 2001:db8:20::1/64 fe80::ff:fe00:2001/64
eth2@if14        UP             203.0.113.2/29 2001:db8:ff::2/64 fe80::ff:fe00:7102/64
```

```text
gw$ ip route
default via 203.0.113.1 dev eth2
192.168.10.0/24 dev eth0 proto kernel scope link src 192.168.10.1
192.168.20.0/24 dev eth1 proto kernel scope link src 192.168.20.1
203.0.113.0/29 dev eth2 proto kernel scope link src 203.0.113.2
```

```text
gw$ ip neigh
192.168.10.20 dev eth0 lladdr 02:00:00:00:10:20 STALE
203.0.113.1 dev eth2 lladdr 02:00:00:00:71:01 REACHABLE
192.168.20.5 dev eth1 lladdr 02:00:00:00:20:05 REACHABLE
```

The first shows how many legs it has. The second shows which networks it knows and where the rest goes. The third shows who really lives there, with hardware addresses. **The router knows the map.** Switches know the rest: `show mac address-table` says which hardware address is behind which socket, and LLDP says which switch is behind which. Every maker has other words for it, and all have the same two tables.

### Draw it so that it helps

Two drawings are better than one, because they answer different questions:

- **The cables** (layer 2): which socket goes to which. You need it when something is unplugged or when you hear "loop".
- **The networks** (layer 3): only routers and prefixes, no switches. You need it for all questions of the kind "why can A not reach B?"

Write on each line what is really there: the interface name on both sides, the prefix, the VLAN number, the speed. Mark everything you have only been **told** in another colour. And put the date on it.

### Compare it with the drawing

Now lay both side by side. Each difference is a find: a router that nobody knew about. An address range that was given up two years ago and still has three machines in it. **The fault that you were called for is quite often one of the differences.**

## Practise

<details class="check">
<summary>Make a map of your own network at home. Which boxes are there, which prefix, which way out? How many devices does the scan find that you had forgotten?</summary>
<p>Typically: one prefix, one box that is router, switch, Wi-Fi, DHCP and name server at once, and between 5 and 30 devices. If traceroute shows two private addresses at the beginning, you have two routers one behind the other, and NAT twice. Many people discover this here, and it explains why a port forwarding never worked.</p>
</details>

<details class="check">
<summary>In the lab, make the map from <code>files</code> instead of <code>laptop</code>. What do you see of the office network, and what not?</summary>
<p>You find another first router address (192.168.20.1), although it is the same machine. A scan of 192.168.10.0/24 finds the machines, but without hardware addresses, because these do not pass a router. And from here you can't see that there is a switch in between.</p>
</details>

<details class="check">
<summary>Traceroute shows <code>10.0.0.1</code>, <code>10.0.3.1</code>, <code>10.0.0.1</code>, <code>10.0.3.1</code>. What do you write on the map?</summary>
<p>Two routers, and next to them in red: loop. Each of them believes that the destination is behind the other one. Your map is finished, and so is the search for the fault.</p>
</details>

## Check yourself

<details class="check">
<summary>A box in the drawing is called "firewall", and it touches 10.1.0.0/24 and 10.2.0.0/24. What is it as well?</summary>
<p>A router. Everything between the two networks goes through it. So for the computers in both networks it is probably the default router, and if it is off, both are cut off from each other.</p>
</details>

<details class="check">
<summary>Your scan finds 12 machines. The drawing shows 15. Which three explanations do you check first?</summary>
<p>They are switched off or asleep. They do not answer to this kind of question, because of a firewall on the machine itself. Or they are no longer there, and the drawing is old. The router's <code>ip neigh</code>, or the list of DHCP leases, helps to decide.</p>
</details>

<details class="check">
<summary>Why do switches not appear in a traceroute?</summary>
<p>Because they do not touch the IP packet. They read only the frame around it, and pass it on. They do not lower the TTL, so they never have a reason to answer.</p>
</details>
