---
title: Foundations
layout: section
permalink: /distributed-systems/foundations/
description: Why spreading a system over several machines is harder than it looks. Partial failure, unreliable networks, and the retry that runs twice.
---

This is where the network arrives. The first page shows what you gain from more machines and what it costs. The next two introduce the fact that shapes everything after them: when a call to another machine times out, you cannot know whether it happened. The last one leaves the clean example. It takes a repair into a system that is already running, with old damage in it and clients that you can't change, and it gives you three looks that you will use in every stage after this one.
