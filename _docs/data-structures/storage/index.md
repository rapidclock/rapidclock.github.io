---
permalink: /data-structures/storage/
title: Structures for Storage
layout: section
description: What changes when the data lives on a disk, where one trip costs as much as a hundred thousand steps in memory.
---

A disk hands out data in blocks of several thousand bytes, and it is slow to start. So on a disk you do not count comparisons. You count **trips**. These two structures are the answers that nearly every database is built on: one keeps the data sorted in place, and the other writes it down first and sorts it out later.
