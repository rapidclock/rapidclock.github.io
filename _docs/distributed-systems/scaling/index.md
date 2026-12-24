---
title: Scaling Out
layout: section
permalink: /distributed-systems/scaling/
description: What to do when the data or the traffic outgrows one machine. Partitioning, consistent hashing, caches, gossip, the log, work queues, and processing data in bulk and as it arrives.
---

Replication gives you safety. Partitioning gives you capacity, and it brings its own questions: which machine holds this key, what happens when you add one, and how a thousand machines keep track of each other without a central list.

Most systems never get that far, because two cheaper tools come first. A [cache](/distributed-systems/scaling/caches/) keeps an answer that many people want. A [work queue](/distributed-systems/scaling/work-queues/) puts aside what nobody is waiting for. Both are easy to add, and both bring new trouble along, which is what these two pages are about.

The others cover the log, as the backbone for moving data around a company, and the systems that compute over it.
