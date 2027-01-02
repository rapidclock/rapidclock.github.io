---
title: Computer Networking
layout: section
permalink: /networking/
description: How machines talk to each other, from the plug in the wall to a page from the other side of the world. All the layers and the common protocols, 21 command-line tools for Linux and macOS, how to find the fault when it does not work, and how to defend it when somebody means harm.
---

You click on a link, and a page appears. In this tenth of a second, a dozen inventions have worked together, and none of them knows the others. As long as it works, nobody needs to know. **On the day it doesn't, somebody has to.**

This track makes you that person. You need no previous knowledge of networks. You should be able to open a terminal and type a command. At the end you can look at a network that you have never seen, say how it works, and find out why it doesn't, whoever built the devices.

## Three parts

**The concepts.** Seven sections, from the cable up to the whole picture. Most pages start with a situation, build up one idea at a time, let you play with it, and then show it in a real network. Others are workshops that you work through in the practice network from the first line. Often you also build it yourself in a few lines of Python.

**The tools.** [Twenty-one commands](/networking/tools/), from `ping` to `wireshark`. Every tool page has two sides. *Learn* takes you by the hand from the first run. *Reference* is for the day you are in a hurry: every task with its command, and a switch between Linux and macOS. You can paste in a command of these tools and have it explained piece by piece. And there is [one page with all of them](/networking/tools/reference/), with a search field.

**The faults.** [Finding faults](/networking/diagnosis/) brings both together: a method, a path for each of the great complaints, [22 recorded cases](/networking/diagnosis/case-files/) that you solve in your browser, and [eight networks that you have never seen](/networking/diagnosis/unseen-networks/), each with something wrong in it.

**And the defence.** There is no separate section for it, because every part of a network can be misused in its own way. So you find it where the part is explained: false answers beside ARP and DHCP, a stolen key beside the certificates, a flat office beside the VLANs. You always learn it from the side of the person who has to notice it, stop it and prove that it is over. Six pages are about nothing else, and [the last of them](/networking/diagnosis/somebody-is-in-the-network/) is the morning when somebody is already inside.

{% include learning-map.html track="networking" %}

## How to read it

- **The main road.** 34 pages, about 25 hours. Concepts and tools take turns: you learn what a route is, and then you look at yours. If you are new to all this, take this one.
- **I have to repair something now.** Go directly to [Finding faults](/networking/diagnosis/). You can come back later.
- **I program, and the network is a riddle to me.** 18 pages from the port to HTTP and QUIC, with `curl` and `tcpdump`. About 16 hours.
- **I look after servers or containers.** What the kernel does with packets, firewalls, tunnels, balancers, and the networks of containers and clouds. 20 pages, about 22 hours.
- **I have to protect a network.** How each part can be misused, how you notice it, and how you close it. 19 pages, about 28 hours. If you are new to networks, take the main road first.
- **Everything, in order.** 84 pages and about 86 hours of reading. The list on the left is the order.

The times are for reading. If you type along in [the practice network](/networking/foundations/the-lab/), it takes about twice as long, and that is where you really learn it.

<div class="callout callout-tip" markdown="1">
**Six sentences carry the whole track.** Every layer wraps what the one above gives it. A switch looks at hardware addresses, a router at IP addresses, a program at ports. Nobody knows the whole way, only the next step. An answer needs a way back. Silence is something different from "no". And: test in the middle, not at the end. If you use these six without thinking about them, you have what you came for.
</div>

Every term is explained where it first appears, and the [glossary](/networking/glossary/) has them all. The most important original texts are in the [reading list](/networking/reading-list/), with a note on what is worth reading in each.

This is about principles and about free tools that exist everywhere. No page needs a device from a certain manufacturer. If you want to know how *many* machines become one reliable system on top of such a network, go on with [Distributed Systems](/distributed-systems/).
