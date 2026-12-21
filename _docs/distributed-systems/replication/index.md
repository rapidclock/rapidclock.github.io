---
title: Replication and Consistency
layout: section
permalink: /distributed-systems/replication/
description: Keeping copies of data on several machines, and saying precisely what a reader may see while the copies catch up.
---

Copies are how a system survives losing a machine, and they are where most of the difficulty comes from. The first page builds the standard design, a leader with followers, and shows how it fails. The second gives you the vocabulary for what "correct" means. After those two, the remaining pages can be read in any order: the trade a partition forces on you, replication with no leader, and data types that merge by themselves.
