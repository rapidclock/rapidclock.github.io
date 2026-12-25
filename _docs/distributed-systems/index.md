---
title: Distributed Systems
layout: section
permalink: /distributed-systems/
description: How to build one reliable system out of many unreliable machines. From race conditions on one computer to Paxos, Raft and the problems engineers are working on in 2026. You build every idea by hand, use it on real databases and real processes, and in the end you practice choosing the right one.
---

A distributed system is several computers that have to behave like one. That is hard for a single reason: any of them can fail, or just go quiet, while the others carry on, and from the outside you cannot tell which has happened. Everything in this track is a way of coping with that.

You need to be comfortable reading Python. You do not need any background in threads, networking, databases or theory. Every page starts from a concrete situation, builds one idea at a time, and then walks you through building it yourself, a few lines at a time, with something to run and something to break. After that, it shows the same idea at work: with real threads, a real database, or processes that you can kill. Each exercise has a result to compare with and a solution that you can open. The harder ones have a hint as well.

The track begins on a single machine. Its first stage is about what goes wrong when two things happen at once inside one program: races, locks, deadlock, waiting, what one thread can see of another's work, and message passing. Distributed systems are those same problems with the protection taken away, so they are much easier to follow once you have seen each one up close. If threads and locks are already familiar, start at stage 2 and follow the links back when you need them.

It ends with the question that nobody helps you with at work: *what kind of trouble is this, and what is the simplest thing that holds?* The [last stage](/distributed-systems/putting-it-together/) has no new tools. It trains you to see what is in front of you: in a complaint, on an empty sheet of paper, in the middle of an outage, and in 25 stories that don't say what they are about.

Every term is explained where it first appears, and the [glossary](/distributed-systems/glossary/) has them all in one place.

{% include learning-map.html track="distributed-systems" %}

## How to read it

The map above shows every page and what it builds on. Four ways through it:

- **You have work to do.** Take the route *For work*. It is for people who build on a database that others have written, which is nearly everybody. It leaves out Paxos and Raft, and has the most practice.
- **Short on time.** Take the short route: 15 pages, about 17 hours, and you will know what the words mean and why the hard parts are hard. If you have less, leave out the sections *Pitfalls at work* on a first pass. That saves about five hours. Come back to them before you build something.
- **Breadth first.** Read one layer of the map at a time. You see the whole field at a shallow depth before going deep anywhere.
- **Depth first.** Pick a question and follow it to the end: what goes wrong on one machine, how machines agree, what time means, where the data lives, how transactions work, or why working systems fall over.

The stages below are also in a sensible order if you would rather read straight through.

The time shown on each page is for reading it, with its pictures and its small click exercises. Building the program yourself and solving the exercises takes longer, and it is where most of the learning happens.

<div class="callout callout-tip" markdown="1">
**Four ideas come back on almost every page.** Make an operation safe to do twice. Reject the past by attaching a number that only goes up. Make any two decision-making groups overlap. Put the truth in a log and derive everything else from it. Those are the repairs.

**And there are only four kinds of trouble.** Two at once, half done, old news, and too much. If you finish the track able to spot these four in a story from your own work, and the other four in a system you have never seen, it has done its job.

**And a repair that works in a clean example is a third of the job.** The rest is what is already wrong, who can't be changed, the order of the steps, and what the repair meets at work. [Carrying It Through](/distributed-systems/foundations/carrying-it-through/) teaches how to find that, early, and every later stage has a case to practise it on.
</div>

Papers matter in this field, and many of the important ones are readable. Each page explains the papers behind its idea in plain words and says which parts are worth your time. The [reading list](/distributed-systems/papers/) collects them.
