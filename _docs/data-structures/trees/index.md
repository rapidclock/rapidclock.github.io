---
permalink: /data-structures/trees/
title: Trees
layout: section
description: Each node leads to a few others, and each step rules out most of what is left. That is how a million items can be searched in twenty steps.
---

The first two pages belong together: how a tree is built and walked through, and what happens when the smaller items always go to the left. That gives a structure that is sorted and quick to change. It also has a weakness. If items arrive in order, it turns into a list. AVL trees and red-black trees are two ways to prevent that, and one of them is inside most of the sorted collections you use.

The others give up being general, and each is unbeatable at one thing. A heap always has the smallest at hand. A trie finds everything that begins with the same letters. Segment trees and Fenwick trees add up any range while the numbers keep changing. A k-d tree finds the nearest neighbour on a map.
