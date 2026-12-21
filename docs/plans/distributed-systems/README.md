# Distributed Systems track: plan and course material

This folder is the complete plan for a new track on the site, written so that
it can be built without further design work. It contains the finished text of
every page, the learning graph, a precise spec for every interactive visual,
the paper list, and the site features the track needs.

Nothing on the site has been changed. Everything here is for review first.

## What is in this folder

| File | What it is |
| --- | --- |
| [learning-graph.md](learning-graph.md) | All 41 pages, what each builds on, a diagram of the graph, and nine suggested routes through it |
| [pages/](pages/) | The finished text of every page, one file each, with final front matter. These are copied into `_docs/` as they are |
| [visuals.md](visuals.md) | A build spec for each of the 34 new interactive visuals |
| [papers.md](papers.md) | The 75 papers the track explains, as data ready for `_data/papers.yml` |
| [glossary.md](glossary.md) | The 206 terms the track uses, each with a plain definition and the page that explains it |
| [sections.md](sections.md) | The track's front page, the nine stage pages, the reading-list and glossary pages, the navigation block and home page changes |
| [site-features.md](site-features.md) | New site features the track needs, and how they line up with the AI track's |

## What changed in the second draft

The first draft was reviewed, and three things were asked for. All three are
in this version.

1. **Every page now shows how to build its idea by hand.** Each of the 40
   concept pages has a new section, "Build it by hand", between the visual and
   the complete program. It builds that program in three to seven steps, with
   the reason for each piece and the line that matters, then says how to check
   the result, gives one way to break it on purpose, and ends with exercises
   that lead toward a real implementation. Every code fragment in a
   walkthrough is taken from the page's complete, tested program, so a reader
   who types the steps in order ends up with code that runs. This added about
   33,000 words. The Raft log replication page ends with an ordered list of
   what to add to reach a complete Raft node.
2. **Every term is explained where it is used.** There is a glossary of 206
   terms, each term is in bold where its home page defines it, and about 60
   short explanations and links were added where a page used a term from
   somewhere else. [glossary.md](glossary.md) says how this was checked and
   what a check like that cannot promise. A small site feature shows the
   definition in place on any page that uses a term.
3. **Concurrency is now a stage of its own.** The single page on concurrency
   bugs has become six pages, placed before everything else: races, locks and
   deadlock, waiting and signalling, memory models, compare-and-swap, and
   message passing. Each has a tested program, a build walkthrough, a visual
   and its papers. The last one ends by naming the three things a single
   machine still guarantees and a network does not, which is where the
   distributed stages begin.

## The track in brief

- **41 pages in 9 stages**, about 14 hours of reading in total. A short route
  of 16 pages takes about 5 hours. These are reading times. Building each
  program by hand and trying the exercises takes longer, and is the point.
- **The arc the brief asked for**: concurrency on one machine, then why
  several machines are harder, then Paxos and Raft built up one rule at a
  time, then the problems engineers work on today. That arc is one of the
  named routes, 22 pages.
- **A graph, not a line.** Each page lists what it builds on. A reader can go
  breadth first (one layer of the graph at a time) or depth first along one
  of six threads: concurrency, agreement, time, data at scale, transactions,
  and keeping systems running. A reader who already knows threads and locks
  can start at stage 2.
- **Every page is built the same way.** A concrete situation where the
  obvious approach fails. The idea, built in numbered steps. An interactive
  visual with things to try. A walkthrough for building it by hand.
  Pseudocode and a complete Python program side by side, with the program's
  real output. The papers behind the idea, explained in plain words. Where
  the idea is used. Its limits. Questions to check yourself.
- **Current to December 2026.** The last stage covers systems built on object
  storage, durable execution, and a survey of what is settled and what is
  open. Pages with facts that will age carry a date.

| Stage | Pages | Minutes | Takes the reader from | To |
| --- | --- | --- | --- | --- |
| 1. Concurrency on one machine | 6 | 151 | Two threads and a lost update | Locks, deadlock, condition variables, memory models, compare-and-swap, actors |
| 2. Foundations | 3 | 51 | Why more machines | Why a timed-out call may have happened anyway |
| 3. Time and order | 4 | 72 | Clocks that disagree | Lamport, vector and hybrid clocks, TrueTime |
| 4. Replication and consistency | 5 | 96 | A leader and its followers | Linearizability, CAP, quorums, CRDTs |
| 5. Consensus | 9 | 193 | Why voting gets stuck | Paxos, Raft, fencing, Byzantine faults, what came after |
| 6. Scaling out | 5 | 97 | Splitting data across machines | Consistent hashing, gossip, Kafka, stream processing |
| 7. Transactions | 4 | 84 | Isolation on one database | Two-phase commit, sagas, distributed SQL |
| 8. Running real systems | 2 | 44 | Retry storms and metastable failure | Simulation testing, Jepsen, formal specs |
| 9. The 2026 frontier | 3 | 53 | Databases on object storage | Durable execution, the state of the field |

Four ideas recur across the stages, and the pages point them out each time:
make it safe to do twice, reject the past with a number that only goes up,
make your quorums overlap, and put the truth in a log.

## Decisions to review

These are the choices that shape the track. Each can be changed before the
build starts.

1. **Python and pseudocode only.** The existing tracks show Python, Rust and
   Go. Here every page shows pseudocode and one Python program. The subject
   is protocols, not language technique, and three versions of a Raft
   election would triple the length without adding understanding. Python's
   global interpreter lock, which lets only one thread run Python code at a
   time, does not get in the way, because no program here uses real threads
   (see the next two points). Exercises at the end of several pages suggest
   rewriting the program with real threads in Go, Rust or Java.
2. **Simulation, not real networking.** The Python programs model machines,
   messages and failures inside one process, with a seeded random generator.
   They run in under two seconds, give the same output every time, and CI can
   check them. No page asks the reader to start a cluster.
3. **Hand-made schedulers, not real threads, in the concurrency stage.** Each
   thread is a Python generator that pauses wherever another thread could
   run, and the program decides which one takes the next step. So a program
   can try every possible ordering, or replay the one that fails, and the
   reader sees a bug every time that real threads would show once in a
   million runs. The pages say where real Python differs: the standard build
   hides most races behind its global lock, and the free-threaded build, an
   official option since Python 3.14, does not.
4. **A visual on every page.** That is 34 new visuals. They are ranked in
   three tiers in [visuals.md](visuals.md), so the build can ship the ten
   most important first. The Raft visual is the largest single piece of work.
5. **Consensus gets a quarter of the track.** Nine pages, with Paxos before
   Raft in the list but either readable first. Raft is split over three pages
   (election, log replication, production) because one page would be too
   long to follow.
6. **Byzantine faults and blockchains get one page.** Enough to know what the
   words mean, why the numbers are 3f + 1, and how proof of work and proof of
   stake relate. Not a blockchain course.
7. **A real outage as a case study.** The overload page walks through the AWS
   us-east-1 outage of October 2025, from AWS's own published summary. It is
   the clearest recent example of a small race becoming a long outage.
8. **What is left out on purpose.** Observability and tracing, service
   meshes, Kubernetes internals, security and authentication, and tutorials
   for specific products. From concurrency: lock implementation inside the
   operating system, read-copy-update, transactional memory, and the details
   of memory reclamation for lock-free structures. Each is a subject of its own, and none is needed to
   understand the rest. The closing page tells the reader where to find them.
9. **Paper explanations are prose.** Each paper gets a callout with its
   citation, then one or two paragraphs: what problem the authors had, their
   idea, what is worth reading, what it changed. No summaries of proofs.

## How the content was checked

- All 40 Python programs were run with Python 3.13, and the output shown on
  each page is the program's real output, pasted in by a script. Where the
  text quotes a number from the output, it was compared by hand.
- Every Python fragment in every "Build it by hand" section was checked by
  script against the page's complete program: each line of each fragment
  appears in the program, in the same order. All 40 pages pass.
- The glossary was checked against the pages by script and then by hand, as
  described in [glossary.md](glossary.md).
- Every `prereqs` and `next` URL and every link between pages resolves to a
  page in the plan. The graph has no cycles.
- Every paper id used in a page has an entry in [papers.md](papers.md). 56 of
  the 75 links were confirmed, 54 of them against the Crossref registry. The
  other 19 are listed there for checking. (The first draft said 49 and 16 of
  65. The right figures then were 47 and 18. The table in papers.md was
  correct and the summary line was not.)
- Every page has the sections the agreed page kinds require, in order.
- The plan files pass the repository's markdown lint.

Not checked, because it needs the build: the pages inside the real layouts,
and the visuals, which do not exist yet.

## Build order

The build is a separate piece of work. A suggested order that keeps CI green
at every step:

1. **Shared features first**, once for both tracks: the `concept` and
   `survey` page kinds in the validator, including the "Build it by hand"
   checks, the Pseudocode and Python tabs, `paper.html` with
   `_data/papers.yml`, the `as_of` badge, and the glossary.
2. **Stage 1, concurrency** (6 pages). It needs four small visuals and the
   existing `race` module, and none of them needs the helper module. It is a
   complete, readable unit on its own, so it makes a good first slice.
3. **Helper module and the first visuals.** `dist.js`, the engine additions
   this track uses, then the tier 1 visuals.
4. **Stages 2 to 4** (12 pages) with their visuals.
5. **Stage 5, consensus** (9 pages). The `raft` and `paxos` visuals and the
   protocol check script belong here.
6. **Stages 6 to 9** (14 pages).
7. **Learning map, track front page, reading list and glossary page**, then
   the home page text.

A page cannot be merged before its visual exists, because the validator
requires one and checks that the module file is present. So each step ships
pages and their visuals together.

After each step: `python scripts/validate_content.py --strict`,
`python scripts/check_examples.py`, the markdown lint, a Jekyll build, and
`node scripts/smoke_visuals.js` on the new pages.

## Facts to re-check at build time

The pages were written in December 2026 and state some facts that move. Each
was researched while writing, but anything in this list should be confirmed
again when the pages go live, and the `as_of` date set to that month.

| Page | Fact |
| --- | --- |
| the-log, raft-in-production, state-of-the-field | Kafka runs without ZooKeeper since 4.0. KIP-1150 (diskless topics) was accepted in March 2026: check how far it has shipped |
| object-storage | Amazon S3 conditional writes: `If-None-Match` since August 2024, `If-Match` since November 2024 |
| object-storage, the-log | Which products are built on object storage today. This list changes every few months |
| durable-execution | AWS Lambda durable functions were announced in December 2025. Check the current list of providers |
| distributed-sql, hybrid-clocks | Amazon Aurora DSQL reached general availability in 2025. Check the description of how it uses clocks |
| hybrid-clocks | Spanner's assumed drift of 200 parts per million and its typical uncertainty, from the 2012 paper. Newer figures may be public |
| overload | AWS outage of 19 to 20 October 2025: compare every detail with the AWS summary at `aws.amazon.com/message/101925/`. Also the dates of the other incidents the page mentions: Cloudflare on 18 November 2025, Azure Front Door on 29 October 2025, Google Cloud on 12 June 2025 |
| leader-follower | GitHub's incident of October 2018: 43 seconds of partition, about 24 hours of degraded service |
| physical-clocks | Cloudflare's leap-second bug of 1 January 2017 |
| byzantine-faults | PBFT's overhead of about 3% in the 1999 paper. Ethereum moved to proof of stake in September 2022 |
| testing | Yuan 2014: 92% and 58%. Newcombe 2015: a 35-step bug. The FoundationDB claim about simulated testing hours is quoted loosely on purpose |
| overload | Huang 2022: 22 failures at 11 organisations |
| isolation | PostgreSQL's serializable mode has used SSI since version 9.1 |
| after-raft, raft-leader-election | Cassandra's Accord transactions and ScyllaDB's use of Raft for cluster metadata: check current status |
| retries-and-idempotency | Stripe keeps idempotency keys for at least 24 hours |
| state-of-the-field | The second edition of Designing Data-Intensive Applications was published in 2026. The whole "Where things stand" section |
| threads-and-races, memory-visibility, atomics-and-cas, message-passing | The status of free-threaded Python: experimental in 3.13, an officially supported option since 3.14, with the standard build still using the global lock. Check whether a later release has changed the default. Also the statement that since Python 3.10 a simple loop of increments rarely shows the race on the standard build |
| threads-and-races | Lu 2008: 105 bugs in four programs, and the three findings the page reports |
| atomics-and-cas | Java's `ConcurrentLinkedQueue` follows the Michael and Scott queue |
| message-passing | Armstrong 2003: a production switch of over a million lines of Erlang. WhatsApp and RabbitMQ as Erlang systems |
| all | The 19 paper links marked "to check" in [papers.md](papers.md) |

## Relationship to the AI track

The AI track was planned at the same time in `docs/plans/ai-track/`. The two
plans use the same page kinds, the same paper callouts and the same learning
map, so those are built once. [site-features.md](site-features.md) lists what
this track uses from the shared set and the few additions it asks for. Two
of those additions, the "Build it by hand" section and the glossary, are
meant for both tracks.
