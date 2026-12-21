---
title: The Field in 2026, and Where to Go Next
description: A map of distributed systems at the end of 2026. What is settled, what changed in the last five years, what is still unsolved, and a route from this track to real mastery.
kind: survey
level: Intermediate
time: 12 min
as_of: 2026-12
prereqs:
  - /distributed-systems/consensus/raft-log-replication/
  - /distributed-systems/operations/overload/
next:
  - /distributed-systems/frontier/object-storage/
  - /distributed-systems/frontier/durable-execution/
---

## Why it matters

You now know the ideas. A working engineer also needs judgement about them: which are safe to build on without a second thought, which are in motion, and which problems nobody has cracked. That judgement keeps you from re-solving solved problems and from trusting unsolved ones.

This page is dated on purpose. The settled parts will stay true. The rest describes December 2026.

## The mental model

Almost everything in this track is one of four moves, repeated at different scales.

1. **Make it safe to do twice.** Idempotency keys, deduplicated log entries, deterministic tasks, journaled steps.
2. **Reject the past with a number that only goes up.** Terms, ballots, fencing tokens, versions, epochs, conditional writes.
3. **Overlap your quorums.** Majorities, `R + W > N`, election quorums that meet commit quorums.
4. **Put the truth in a log and derive everything else.** Replication logs, consensus logs, Kafka, the outbox, the workflow journal, the table manifest.

When you meet a system you have not seen, look for these four. They are usually there under other names.

## What is settled

Build on these without re-examining them.

- **Consensus is a commodity.** Raft and Multi-Paxos are understood, specified and available as tested libraries and services. Do not write your own. Use etcd, a Raft library, or a database that embeds one.
- **Timeouts, retries with backoff and jitter, and idempotency keys** are the baseline for any call between machines.
- **Leader-based replication with a consensus-managed leader** is the default way to keep copies of data.
- **The consistency vocabulary is fixed.** Linearizable, serializable, snapshot isolation, causal and eventual have precise meanings, and serious vendors state which they provide.
- **Partition by key, replicate each partition.** This two-level structure is how everything scales.
- **Wall-clock timestamps do not order events**, unless the clock's error is bounded and the system waits it out.

## What changed in the last five years

- **Object storage became the foundation.** Strong consistency in 2020 and conditional writes in 2024 turned S3 from a place for backups into the base layer for logs, tables, search indexes and databases. See [databases on object storage](/distributed-systems/frontier/object-storage/).
- **Durable execution went from niche to default** for multi-step processes, and became a built-in feature of the major serverless platforms in late 2025. See [durable execution](/distributed-systems/frontier/durable-execution/).
- **Deterministic simulation became normal practice** for new infrastructure, with commercial tooling that applies it to existing software. See [testing](/distributed-systems/operations/testing/).
- **Distributed SQL became ordinary.** Strictly serializable, multi-region SQL is a service you rent, including serverless offerings. See [distributed SQL](/distributed-systems/transactions/distributed-sql/).
- **Kafka dropped ZooKeeper** in version 4.0 and accepted a design for storing topics directly in object storage in 2026. See [the log](/distributed-systems/scaling/the-log/).
- **Bounded clocks reached everyone.** Cloud time services now expose microsecond-range accuracy with an error bound, which used to need Google's hardware.
- **Local-first moved from research to products.** Sync engines and CRDT libraries are a real architectural option. See [CRDTs](/distributed-systems/replication/crdts/).
- **The database is coming apart into services.** Storage, the log, transaction checking and query execution are increasingly separate systems joined by open formats.

## What AI changed

Three separate effects, often confused.

- **AI workloads are distributed systems problems.** Training runs across thousands of accelerators need checkpointing and recovery, since at that scale something fails every few hours. Serving needs request routing that takes account of what each machine already has cached, batching and admission control under scarce capacity. These are the [overload](/distributed-systems/operations/overload/) and [partitioning](/distributed-systems/scaling/partitioning/) pages with new hardware.
- **Agents are a new kind of client.** They call APIs in long loops, retry readily and act without a person watching. Idempotent, well-specified interfaces matter more, and long-running agent sessions are why durable execution spread so quickly.
- **AI writes more of the code.** Generated code makes strong automated checks more valuable. A specification, a model checker and a deterministic simulator do not care who wrote the implementation. Expect the testing techniques in this track to grow in importance.

## Where things stand

The open problems, as of December 2026.

- **Metastable failures and control planes.** The largest outages of 2025 were not hardware failures. An AWS regional outage in October began with a race in DNS automation. A Cloudflare outage in November began with an oversized configuration file generated after a database permissions change. An Azure outage in October and a Google Cloud outage in June both began with configuration or policy changes that propagated globally. In each, automation designed to keep the system healthy spread or sustained the problem. Predicting these feedback loops before they happen is unsolved.
- **Correctness under weak isolation.** Most applications run at read committed or snapshot isolation and contain anomalies nobody has looked for. Tools that find them automatically are still young.
- **Cost of multi-region strong consistency.** Physics sets a floor on latency. The research on leaderless and flexible-quorum protocols narrows the gap and has not closed it.
- **Verified implementations.** Specifications verify designs. Proving that real code matches them is possible for small systems and expensive for large ones. This is moving quickly.
- **Data sovereignty.** Laws about where data may live pull against designs that replicate freely across regions.

## Where to go next

Reading about distributed systems builds vocabulary. Building them builds judgement. In rough order:

1. **Implement Raft.** MIT's course 6.5840 (formerly 6.824) publishes its labs. You build Raft in Go, then a key-value store on top, against a test suite that injects failures. Nothing else teaches as much per hour.
2. **Read the book.** *Designing Data-Intensive Applications*, second edition (Kleppmann and Riccomini, 2026), covers this track's ground in depth and is the standard reference.
3. **Watch a full lecture course.** Martin Kleppmann's Cambridge lectures and the MIT 6.5840 lectures are both free online.
4. **Read ten papers properly.** In this order: Lamport's clocks, Dynamo, Raft, Paxos Made Simple, Spanner, the Kafka paper, MapReduce, FLP, Metastable Failures in the Wild, and the CockroachDB paper. The track's [reading list](/distributed-systems/papers/) has all of them with notes.
5. **Read Jepsen analyses.** Each one is a case study in how a real system's guarantees fail.
6. **Write a specification.** Leslie Lamport's TLA+ video course is free. Specify something small, such as two-phase commit, and let the model checker find your mistakes.
7. **Build a simulator.** Take any small protocol from this track and test it under seeded faults, as on the [testing page](/distributed-systems/operations/testing/).
8. **Read post-incident reports.** The public ones from large providers are the field's case law.

## Check yourself

<details class="check">
<summary>Name the four recurring moves, and give one example of each from different pages.</summary>
<p>Make it safe to do twice: idempotency keys on payments. Reject the past with an increasing number: Raft terms or fencing tokens. Overlap your quorums: R + W > N, or majorities in Paxos. Put the truth in a log: Kafka, the outbox, or a workflow journal.</p>
</details>

<details class="check">
<summary>A colleague proposes writing a custom leader-election protocol for a new service. What do you suggest, and why?</summary>
<p>Use an existing consensus-backed store, such as etcd or a conditional write on a strongly consistent store, and take a lease with a fencing token. Consensus is settled and available off the shelf, and home-made protocols have subtle bugs that only appear under rare failures.</p>
</details>

<details class="check">
<summary>The large outages of 2025 had what in common, and what does that say about where the hard problems now are?</summary>
<p>They began with configuration changes or automation, not hardware faults, and were spread or prolonged by the systems' own recovery and control mechanisms. The hard problems have moved from surviving machine failure, which is well understood, to understanding feedback loops in control planes.</p>
</details>
