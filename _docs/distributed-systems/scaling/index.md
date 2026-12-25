---
title: Scaling Out
layout: section
permalink: /distributed-systems/scaling/
description: What to do when the data or the traffic outgrows one machine. Partitioning, consistent hashing, gossip, the log, and processing data in bulk and as it arrives.
---

Replication gives you safety. Partitioning gives you capacity, and it brings its own questions: which machine holds this key, what happens when you add one, and how a thousand machines keep track of each other without a central list. The last two pages cover the log as the backbone for moving data around a company, and the systems that compute over it.
