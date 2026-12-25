---
title: Concurrency on One Machine
layout: section
permalink: /distributed-systems/concurrency/
description: What goes wrong when two things happen at once inside one program, and the tools for coping. Races, locks, deadlock, waiting, memory visibility, compare-and-swap and message passing.
---

Before there is a network, there is one computer doing two things at once. Every problem in the rest of this track shows up here first in a smaller form, where you can see all of it.

Read the first two pages in order: what a race is, and how a lock prevents one and what it costs. After that the pages can be read in any order. Waiting for a condition, what one thread can see of another's writes, and updating shared data without a lock are three separate topics. The last page turns the whole approach around, by not sharing data at all and sending messages instead, and that is the step that leads to distributed systems.

The programs that you build in this stage do not use real threads. Each one is its own tiny scheduler, so you decide the order in which the threads take their steps, and a bug that would show up once in a million real runs shows up every time. The first page explains why, including what Python's global interpreter lock does and does not protect. When you have understood a bug that way, the last part of each page goes back to real threads.

If you want more on the tools your own language gives you, see [Concurrency](/languages/general/detailed-concurrency/) in the Languages track.
