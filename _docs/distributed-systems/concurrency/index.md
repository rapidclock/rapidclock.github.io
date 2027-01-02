---
title: Concurrency on One Machine
layout: section
permalink: /distributed-systems/concurrency/
description: What goes wrong when two things happen at once inside one program, and the tools for coping. Races, locks, deadlock, waiting, memory visibility, compare-and-swap and message passing.
---

Before there is a network, there is one computer doing two things at once. Many of the problems in the rest of this track show up here first in a smaller form, where you can see all of it. One is missing: here, no half of the system dies while the other half goes on. That one begins with the second machine.

Read the first two pages in order: what a race is, and how a lock prevents one and what it costs. After that, the next three pages can be read in any order. Waiting for a condition, what one thread can see of another's writes, and updating shared data without a lock are three separate topics. The last page builds on the one about waiting. It turns the whole approach around, by not sharing data at all and sending messages instead, and that is the step that leads to distributed systems.

The programs that you build in this stage do not use real threads. Each one is its own tiny scheduler, so you decide the order in which the threads take their steps, and a bug that would show up once in a million real runs shows up every time. The first page explains why, including what Python's global interpreter lock does and does not protect. When you have understood a bug that way, the last part of each page goes back to real tools: threads, `asyncio` or a database.

If you want more on the tools your own language gives you, see [Concurrency](/languages/general/detailed-concurrency/) in the Languages track.
