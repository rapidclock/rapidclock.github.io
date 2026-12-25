---
title: Consensus
layout: section
permalink: /distributed-systems/consensus/
description: How a group of machines agrees on one value, then on a whole log of them, even while some crash. Paxos and Raft built up one rule at a time, and what came after.
---

This is the centre of the track. Start with the problem page, which shows why the obvious approaches fail and why majorities are the key.

From there you can go two ways. Paxos came first and is the smaller idea: agreeing on a single value. Raft is the algorithm you are most likely to run, and it was designed to be learned. Read either first. Each makes the other easier, and the page between them shows how one value becomes a replicated log.

Then you put it all together. One page is about what production systems add, and on the next one you write [a complete server](/distributed-systems/consensus/raft-server/), test it in hundreds of invented disasters, and then run it as real processes and kill the leader.

The last three pages are about living with consensus: how to use it for locks without getting hurt, what changes when participants may lie, and where the research went next.
