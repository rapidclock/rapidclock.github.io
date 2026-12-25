---
title: Running Real Systems
layout: section
permalink: /distributed-systems/operations/
description: A correct program is only the beginning. How many machines you need, why a system falls over and stays down, how to change it while people use it, and how to find a mistake that shows up once in three months.
---

Up to here, the question was whether a system is *right*. Now real people use it, at all hours, and four new questions come up. There is a page for each of them.

- **How much do I need?** [Waiting and Capacity](/distributed-systems/operations/waiting-and-capacity/) explains why a server that is 90% busy feels so much slower than one that is 60% busy. With a few numbers on a piece of paper, you know how many servers you need.
- **What if more comes than I can handle?** In [Overload](/distributed-systems/operations/overload/), a small shop breaks down and stays down, although the trouble is long over. Its own retries keep it there. Most large outages have this shape.
- **How do I change it?** In [Changing a Running System](/distributed-systems/operations/changing-a-running-system/), old and new versions meet. You find out in which order to go, and up to where you can go back.
- **How do I know that it works?** [Testing](/distributed-systems/operations/testing/) is about mistakes that only show up when a message is late. You find one in less than a second that needs three months in real life.

Read them in this order. Each one uses something from the page before.
