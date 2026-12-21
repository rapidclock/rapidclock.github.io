---
title: Time and Order
layout: section
permalink: /distributed-systems/time/
description: Clocks on different machines disagree, so "which happened first" needs a better answer than a timestamp. Logical clocks, vector clocks and the hybrids real databases use.
---

Read these in order. The first page takes away something you rely on without noticing, a trustworthy clock. The next two rebuild the idea of "before" from messages alone. The last shows how modern databases combine both, and how Google's Spanner turns clock uncertainty into a guarantee by waiting.
