---
permalink: /algorithms/lists/
title: Arrays and Lists
layout: section
description: Five ways to answer a question about a list in one pass, when the obvious way needs a loop inside a loop. Each one rests on a short argument for why most of the work can be skipped.
---

Most questions about a list can be answered by two loops, one inside the other. For a few hundred items, that is fine. For a million, it takes hours.

The five pages here get by with one pass. Two pointers cross out a value with every step. The sliding window carries its result along. Prefix sums prepare once, and then answer with a subtraction. The monotonic stack lets questions wait until their answer comes by. And intervals become easy when they are sorted.

None of them is long. What matters is the **reason** why each may skip so much. If you can give the reason, you can use the method for problems that nobody has shown you.
