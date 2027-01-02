---
title: "Inside the Machine"
layout: section
permalink: /networking/machines/
description: "What the operating system does with a packet between the network card and your program, and what can be built from that: firewalls, load balancers, protection against overload, tunnels, VPNs, and the networks of containers and clouds."
---

Half of a modern network does not consist of devices any more. It is software inside a computer: a virtual switch, a rule, a tunnel. It behaves exactly like the hardware you know, but you can't see any cable that you could pull out.

The first page is the key to all the others. It follows a packet through the kernel, station by station. After that you will know *where* a firewall catches a packet, *where* a tunnel wraps it, and why `tcpdump` sometimes sees something that the firewall then throws away. Container networks come late because they are nothing new: they are bridge, NAT and tunnel, all at once. The last page goes into a rented cloud, where you meet the same things once more, but can't log in to any of them.
