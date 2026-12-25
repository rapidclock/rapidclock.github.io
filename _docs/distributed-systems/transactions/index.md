---
title: Transactions
layout: section
permalink: /distributed-systems/transactions/
description: Making several changes succeed or fail as one, first on one database and then across many. Isolation levels, two-phase commit, sagas, and how distributed SQL puts it all together.
---

Read the first three in order. Isolation is about transactions on one database getting in each other's way. Two-phase commit stretches a transaction across several databases, and shows what it costs. Sagas are what most service-based systems use in its place.

The last page is the capstone of the whole track. It takes a distributed SQL database apart and finds, layer by layer, the ideas from every earlier stage. Leave it until you have read the Raft pages.
