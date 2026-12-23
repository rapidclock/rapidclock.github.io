---
permalink: /data-structures/hashing/
title: Hashing and Bits
layout: section
description: Turn a key into a position and go straight there. Then trade a little certainty, or a little order, for a lot of memory.
---

A hash table finds one key among a million without searching. It is the structure you will use most after the array, so its page goes into detail: what happens when two keys want the same place, why the table must stay partly empty, and when the promise of constant time breaks.

The other pages build on the same idea. A cache joins a hash table to a linked list. A bitset drops the keys and keeps one bit for each. A Bloom filter does that for any kind of key, and accepts being wrong once in a while.
