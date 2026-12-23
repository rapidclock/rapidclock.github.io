---
permalink: /algorithms/techniques/
title: Techniques
layout: section
description: Three ways of thinking that help everywhere. Cut a problem into halves that report to each other. Try everything, but turn back as soon as it cannot work. And choose fairly from a stream that you cannot store.
---

Some problems can be cut in the middle. [Divide and Conquer](/algorithms/techniques/divide-and-conquer/) shows what each half has to report, so that the two can be joined without looking at them again. It is the plan behind merge sort, and behind work that is shared by many computers.

Many other problems consist of a row of decisions: take this or leave it, go left or right, use this coin or the next one. The number of combinations explodes.

Backtracking tries them all, but turns back as soon as something cannot work. It is the honest beginning, because it is always right, and everything that follows is a way of doing *less*. Read it before you go on. Then come two whole sections about the ways of saving work:

- [Dynamic Programming](/algorithms/dynamic-programming/) notices that the same small question comes up again and again, and writes down its answer.
- [Greedy Algorithms](/algorithms/greedy/) decide once and never look back. That is quick, and often wrong unless you can prove it.

Reservoir sampling is a small bonus: how to choose fairly from a stream when you do not know how long it is.
