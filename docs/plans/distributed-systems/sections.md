# Section pages, navigation and home page

The 36 topic pages are in `pages/`. This file holds everything else that goes
into `_docs/distributed-systems/`: the track's front page, one index page per
stage, the reading-list page, the navigation block and the home page changes.

Section pages use the existing `section` layout, which lists a section's
children with their descriptions. So the text here is only the introduction
above that list, as `templates/section.md` asks.

## Track front page

File: `_docs/distributed-systems/index.md`

```markdown
---
title: Distributed Systems
layout: section
permalink: /distributed-systems/
description: How to build one reliable system out of many unreliable machines. From race conditions on one computer to Paxos, Raft and the problems engineers are working on in 2026.
---

A distributed system is several computers that have to behave like one. That is hard for a single reason: any of them can fail, or just go quiet, while the others carry on, and from the outside you cannot tell which has happened. Everything in this track is a way of coping with that.

You need to be comfortable reading Python. You do not need any background in networking, databases or theory. Every page starts from a concrete situation, builds one idea at a time, and gives you something to run and something to break.

{% include learning-map.html track="distributed-systems" %}

## How to read it

The map above shows every page and what it builds on. Three ways through it:

- **Short on time.** Take the short route: 14 pages, about three hours, and you will know what the words mean and why the hard parts are hard.
- **Breadth first.** Read one layer of the map at a time. You see the whole field at a shallow depth before going deep anywhere.
- **Depth first.** Pick a question and follow it to the end: how machines agree, what time means, where the data lives, how transactions work, or why working systems fall over.

The stages below are also in a sensible order if you would rather read straight through.

<div class="callout callout-tip" markdown="1">
**Four ideas come back on almost every page.** Make an operation safe to do twice. Reject the past by attaching a number that only goes up. Make any two decision-making groups overlap. Put the truth in a log and derive everything else from it. If you finish the track able to spot those four in a system you have never seen, it has done its job.
</div>

Papers matter in this field, and many of the important ones are readable. Each page explains the papers behind its idea in plain words and says which parts are worth your time. The [reading list](/distributed-systems/papers/) collects them.
```

Note for the implementer: the route picker inside the learning map replaces
the three bullets functionally, but keep the bullets. They are what a reader
sees before they touch the map, and what a reader without JavaScript gets.

## Stage index pages

Each is `_docs/distributed-systems/<stage>/index.md` with `layout: section`.

### Foundations

```markdown
---
title: Foundations
layout: section
permalink: /distributed-systems/foundations/
description: Why spreading a system over several machines is harder than it looks. Partial failure, unreliable networks, and the retry that runs twice.
---

Start here. The first page shows what you gain from more machines and what it costs. The second is a reminder of how concurrency goes wrong on a single machine, because every distributed problem is that problem with the safety net removed. The last two introduce the fact that shapes everything after them: when a remote call times out, you cannot know whether it happened.
```

### Time and order

```markdown
---
title: Time and Order
layout: section
permalink: /distributed-systems/time/
description: Clocks on different machines disagree, so "which happened first" needs a better answer than a timestamp. Logical clocks, vector clocks and the hybrids real databases use.
---

Read these in order. The first page takes away something you rely on without noticing, a trustworthy clock. The next two rebuild the idea of "before" from messages alone. The last shows how modern databases combine both, and how Google's Spanner turns clock uncertainty into a guarantee by waiting.
```

### Replication and consistency

```markdown
---
title: Replication and Consistency
layout: section
permalink: /distributed-systems/replication/
description: Keeping copies of data on several machines, and saying precisely what a reader may see while the copies catch up.
---

Copies are how a system survives losing a machine, and they are where most of the difficulty comes from. The first page builds the standard design, a leader with followers, and shows how it fails. The second gives you the vocabulary for what "correct" means. After those two, the remaining pages can be read in any order: the trade a partition forces on you, replication with no leader, and data types that merge by themselves.
```

### Consensus

```markdown
---
title: Consensus
layout: section
permalink: /distributed-systems/consensus/
description: How a group of machines agrees on one value, then on a whole log of them, even while some crash. Paxos and Raft built up one rule at a time, and what came after.
---

This is the centre of the track. Start with the problem page, which shows why the obvious approaches fail and why majorities are the key.

From there you can go two ways. Paxos came first and is the smaller idea: agreeing on a single value. Raft is the algorithm you are most likely to run, and it was designed to be learned. Read either first. Each makes the other easier, and the page between them shows how one value becomes a replicated log.

The last four pages are about living with consensus: what production systems add, how to use it for locks without getting hurt, what changes when participants may lie, and where the research went next.
```

### Scaling out

```markdown
---
title: Scaling Out
layout: section
permalink: /distributed-systems/scaling/
description: What to do when the data or the traffic outgrows one machine. Partitioning, consistent hashing, gossip, the log, and processing data in bulk and as it arrives.
---

Replication gives you safety. Partitioning gives you capacity, and it brings its own questions: which machine holds this key, what happens when you add one, and how a thousand machines keep track of each other without a central list. The last two pages cover the log as the backbone for moving data around a company, and the systems that compute over it.
```

### Transactions

```markdown
---
title: Transactions
layout: section
permalink: /distributed-systems/transactions/
description: Making several changes succeed or fail as one, first on one database and then across many. Isolation levels, two-phase commit, sagas, and how distributed SQL puts it all together.
---

Read the first three in order. Isolation is about transactions on one database getting in each other's way. Two-phase commit stretches a transaction across several databases, and shows what it costs. Sagas are what most service-based systems use in its place.

The last page is the capstone of the whole track. It takes a distributed SQL database apart and finds, layer by layer, the ideas from every earlier stage. Leave it until you have read the Raft pages.
```

### Running real systems

```markdown
---
title: Running Real Systems
layout: section
permalink: /distributed-systems/operations/
description: Why correct systems still fall over under load and stay down, and how engineers test software whose bugs depend on timing and failure.
---

Two pages on what the algorithms do not tell you. The first explains the most common shape of a large outage: a system pushed into a state where its own retries keep it down. It includes a walk through a real one from October 2025. The second covers the testing methods that have changed how this kind of software is built.
```

### The 2026 frontier

```markdown
---
title: The 2026 Frontier
layout: section
permalink: /distributed-systems/frontier/
description: Where the field is now. Systems that keep everything in object storage, code that survives crashes by design, and a map of what is settled and what is not.
---

Two ideas that moved from research and a few large companies into everyday engineering in the last few years, followed by a survey of the field as it stands. The survey ends with a route from here to real expertise. These pages are dated, and they will be the first to need updating.
```

## Reading-list page

File: `_docs/distributed-systems/papers.md`

```markdown
---
title: Reading List
layout: doc
permalink: /distributed-systems/papers/
kind: list
description: Every paper and essay the Distributed Systems track explains, with one line on why each matters and a link to the page that walks through it.
---

The papers behind this track, oldest first. Each links to the page that explains it, so you can read the explanation before the paper, or in its place.

If you want to read ten properly, the [closing page](/distributed-systems/frontier/state-of-the-field/) suggests which and in what order.

{% include paper-list.html track="distributed-systems" %}
```

This page has no `level`, and the validator in strict mode fails any leaf
page without one. Add `kind: list` to its front matter and have the validator
check only links for that kind. If the AI track's reading-list page is built
first and solves this another way, do the same here.

## Navigation

Add this block to `_data/navigation.yml`, after "Algorithms" and before
"Languages". Titles are shortened for the sidebar. The page's own title stays
as it is in its front matter.

```yaml
- title: Distributed Systems
  url: /distributed-systems/
  summary: 'How many unreliable machines become one reliable system. Failure, time, replication, consensus with Paxos and Raft, scale, transactions, and the state of the field in 2026.'
  children:
  - title: Foundations
    url: /distributed-systems/foundations/
    children:
    - title: Why Distribute
      url: /distributed-systems/foundations/why-distributed/
    - title: Concurrency Bugs
      url: /distributed-systems/foundations/concurrency-problems/
    - title: Partial Failure
      url: /distributed-systems/foundations/partial-failure/
    - title: Retries and Idempotency
      url: /distributed-systems/foundations/retries-and-idempotency/
  - title: Time and Order
    url: /distributed-systems/time/
    children:
    - title: Physical Clocks
      url: /distributed-systems/time/physical-clocks/
    - title: Lamport Clocks
      url: /distributed-systems/time/lamport-clocks/
    - title: Vector Clocks
      url: /distributed-systems/time/vector-clocks/
    - title: Hybrid Clocks and TrueTime
      url: /distributed-systems/time/hybrid-clocks/
  - title: Replication and Consistency
    url: /distributed-systems/replication/
    children:
    - title: Leaders and Followers
      url: /distributed-systems/replication/leader-follower/
    - title: Consistency Models
      url: /distributed-systems/replication/consistency-models/
    - title: CAP and PACELC
      url: /distributed-systems/replication/cap-and-pacelc/
    - title: Quorums
      url: /distributed-systems/replication/quorums/
    - title: CRDTs
      url: /distributed-systems/replication/crdts/
  - title: Consensus
    url: /distributed-systems/consensus/
    children:
    - title: The Problem
      url: /distributed-systems/consensus/the-problem/
    - title: Paxos
      url: /distributed-systems/consensus/paxos/
    - title: The Replicated Log
      url: /distributed-systems/consensus/replicated-log/
    - title: 'Raft: Leader Election'
      url: /distributed-systems/consensus/raft-leader-election/
    - title: 'Raft: Log Replication'
      url: /distributed-systems/consensus/raft-log-replication/
    - title: Raft in Production
      url: /distributed-systems/consensus/raft-in-production/
    - title: Locks and Leases
      url: /distributed-systems/consensus/locks-and-leases/
    - title: Byzantine Faults
      url: /distributed-systems/consensus/byzantine-faults/
    - title: After Raft
      url: /distributed-systems/consensus/after-raft/
  - title: Scaling Out
    url: /distributed-systems/scaling/
    children:
    - title: Partitioning
      url: /distributed-systems/scaling/partitioning/
    - title: Consistent Hashing
      url: /distributed-systems/scaling/consistent-hashing/
    - title: Gossip
      url: /distributed-systems/scaling/gossip/
    - title: The Log
      url: /distributed-systems/scaling/the-log/
    - title: Batch and Stream
      url: /distributed-systems/scaling/batch-and-stream/
  - title: Transactions
    url: /distributed-systems/transactions/
    children:
    - title: Isolation Levels
      url: /distributed-systems/transactions/isolation/
    - title: Two-Phase Commit
      url: /distributed-systems/transactions/two-phase-commit/
    - title: Sagas and the Outbox
      url: /distributed-systems/transactions/sagas/
    - title: Distributed SQL
      url: /distributed-systems/transactions/distributed-sql/
  - title: Running Real Systems
    url: /distributed-systems/operations/
    children:
    - title: Overload
      url: /distributed-systems/operations/overload/
    - title: Testing
      url: /distributed-systems/operations/testing/
  - title: The 2026 Frontier
    url: /distributed-systems/frontier/
    children:
    - title: Object Storage
      url: /distributed-systems/frontier/object-storage/
    - title: Durable Execution
      url: /distributed-systems/frontier/durable-execution/
    - title: The Field in 2026
      url: /distributed-systems/frontier/state-of-the-field/
  - title: Reading List
    url: /distributed-systems/papers/
```

The home page shows the first seven children of each track. This track has
nine entries (eight stages and the reading list), so the last two would be
cut. The shared spec already proposes a "see all" link for long tracks. If
that is not built, raise the limit to nine.

## Home page

`index.md` describes the site as data structures, algorithms and languages.
Suggested changes once both new tracks exist:

- Front matter `description`: "Data structures, algorithms, distributed
  systems, AI and language techniques explained step by step, with visuals
  you can run yourself."
- The sentence under "Pick a track": "The data structure, algorithm,
  distributed systems and AI tracks are ordered so each page builds on the
  ones before it, and the two larger tracks have a map so you can choose your
  own route. The language track is a practical reference for Python, Rust,
  and Go."

The hero headline is about data structures and algorithms. Whether to widen
it is a call for the site owner, and the AI track's plan may propose its own
wording. Agree one version when both tracks are in.

## File layout after the build

```text
_docs/distributed-systems/
  index.md
  papers.md
  foundations/   index.md + 4 pages
  time/          index.md + 4 pages
  replication/   index.md + 5 pages
  consensus/     index.md + 9 pages
  scaling/       index.md + 5 pages
  transactions/  index.md + 4 pages
  operations/    index.md + 2 pages
  frontier/      index.md + 3 pages
_data/tracks/distributed-systems.yml
_data/papers.yml                      (65 entries from this track)
assets/js/viz/dist.js                 (helper)
assets/js/viz/<30 new modules>.js
scripts/check_protocols.mjs
```

Each file in this plan's `pages/<stage>/` folder is copied to
`_docs/distributed-systems/<stage>/` unchanged. The front matter is final and
the URL comes from the folder path, as on the rest of the site.
