---
title: "From Program to Program"
layout: section
permalink: /networking/transport/
description: "IP brings packets to a machine, sometimes. Ports, UDP, TCP and QUIC turn that into something that a program can rely on: complete, in order, and as fast as the line allows."
---

IP makes no promises. Packets get lost, overtake each other, or arrive twice. And yet a file of ten gigabytes comes out at the other end without one wrong bit.

How this works is one of the most beautiful pieces of engineering there is, and it is also the most useful knowledge for finding faults. "Refused", "timed out", "reset" and "slow" are all words from this layer. The three TCP pages belong together: first how a connection begins and ends, then how nothing gets lost, and then how it finds the right speed.
