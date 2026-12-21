# Learning graph

The track is a graph, not a list. Each page names the pages it builds on, and a reader may go wide first or deep first. This file defines the nodes, the edges and the suggested routes. The same data, as YAML, is at the end, ready to become `_data/tracks/distributed-systems.yml`.

## The graph

An arrow means "read the first before the second". Arrows come from each page's `prereqs` front matter, which is the single source of truth. Stages are a reading aid and the sidebar grouping. They are not a strict order.

```mermaid
flowchart TD
  subgraph foundations["1. Foundations"]
    why_distributed["Why Distribute, and What It Costs"]
    concurrency_problems["Concurrency Bugs on One Machine"]
    partial_failure["Partial Failure and the Unreliable Network"]
    retries_and_idempotency["Timeouts, Retries and Idempotency"]
  end
  subgraph time["2. Time and order"]
    physical_clocks["Why You Cannot Trust the Clock"]
    lamport_clocks["Lamport Clocks and Happens-Before"]
    vector_clocks["Vector Clocks and Detecting Conflicts"]
    hybrid_clocks["Hybrid Clocks and TrueTime"]
  end
  subgraph replication["3. Replication and consistency"]
    leader_follower["Leader and Follower Replication"]
    consistency_models["Consistency Models"]
    cap_and_pacelc["CAP and PACELC"]
    quorums["Quorums and Leaderless Replication"]
    crdts["CRDTs: Merging Without Coordination"]
  end
  subgraph consensus["4. Consensus"]
    the_problem["Consensus: The Problem"]
    paxos["Paxos: Agreeing on One Value"]
    replicated_log["From One Value to a Replicated Log"]
    raft_leader_election["Raft: Electing a Leader"]
    raft_log_replication["Raft: Replicating the Log Safely"]
    raft_in_production["Raft in Production"]
    locks_and_leases["Locks, Leases and Fencing Tokens"]
    byzantine_faults["Byzantine Faults: When Nodes Lie"]
    after_raft["Consensus After Raft"]
  end
  subgraph scaling["5. Scaling out"]
    partitioning["Partitioning: Splitting Data Across Machines"]
    consistent_hashing["Consistent Hashing"]
    gossip["Gossip and Failure Detection"]
    the_log["The Log: Kafka and Event Streaming"]
    batch_and_stream["MapReduce to Stream Processing"]
  end
  subgraph transactions["6. Transactions"]
    isolation["Transactions and Isolation Levels"]
    two_phase_commit["Two-Phase Commit"]
    sagas["Sagas and the Outbox Pattern"]
    distributed_sql["How Distributed SQL Databases Work"]
  end
  subgraph operations["7. Running real systems"]
    overload["Overload, Retry Storms and Metastable Failures"]
    testing["Testing Distributed Systems"]
  end
  subgraph frontier["8. The 2026 frontier"]
    object_storage["Databases on Object Storage"]
    durable_execution["Durable Execution"]
    state_of_the_field["The Field in 2026, and Where to Go Next"]
  end
  why_distributed --> concurrency_problems
  why_distributed --> partial_failure
  partial_failure --> retries_and_idempotency
  partial_failure --> physical_clocks
  physical_clocks --> lamport_clocks
  lamport_clocks --> vector_clocks
  lamport_clocks --> hybrid_clocks
  retries_and_idempotency --> leader_follower
  leader_follower --> consistency_models
  consistency_models --> cap_and_pacelc
  leader_follower --> quorums
  consistency_models --> quorums
  vector_clocks --> crdts
  cap_and_pacelc --> crdts
  leader_follower --> the_problem
  consistency_models --> the_problem
  the_problem --> paxos
  paxos --> replicated_log
  the_problem --> raft_leader_election
  raft_leader_election --> raft_log_replication
  raft_log_replication --> raft_in_production
  the_problem --> locks_and_leases
  concurrency_problems --> locks_and_leases
  the_problem --> byzantine_faults
  paxos --> after_raft
  raft_log_replication --> after_raft
  leader_follower --> partitioning
  partitioning --> consistent_hashing
  partial_failure --> gossip
  partitioning --> the_log
  retries_and_idempotency --> the_log
  the_log --> batch_and_stream
  concurrency_problems --> isolation
  isolation --> two_phase_commit
  partial_failure --> two_phase_commit
  two_phase_commit --> sagas
  retries_and_idempotency --> sagas
  two_phase_commit --> distributed_sql
  raft_log_replication --> distributed_sql
  partitioning --> distributed_sql
  hybrid_clocks --> distributed_sql
  retries_and_idempotency --> overload
  consistency_models --> testing
  concurrency_problems --> testing
  locks_and_leases --> object_storage
  the_log --> object_storage
  sagas --> durable_execution
  retries_and_idempotency --> durable_execution
  raft_log_replication --> state_of_the_field
  overload --> state_of_the_field
```

## Pages and prerequisites

### 1. Foundations

| Page | Level | Time | Builds on |
| --- | --- | --- | --- |
| [Why Distribute, and What It Costs](pages/foundations/why-distributed.md) | Beginner | 10 min | nothing |
| [Concurrency Bugs on One Machine](pages/foundations/concurrency-problems.md) | Beginner | 12 min | why-distributed |
| [Partial Failure and the Unreliable Network](pages/foundations/partial-failure.md) | Beginner | 14 min | why-distributed |
| [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md) | Beginner | 14 min | partial-failure |

### 2. Time and order

| Page | Level | Time | Builds on |
| --- | --- | --- | --- |
| [Why You Cannot Trust the Clock](pages/time/physical-clocks.md) | Beginner | 12 min | partial-failure |
| [Lamport Clocks and Happens-Before](pages/time/lamport-clocks.md) | Intermediate | 14 min | physical-clocks |
| [Vector Clocks and Detecting Conflicts](pages/time/vector-clocks.md) | Intermediate | 14 min | lamport-clocks |
| [Hybrid Clocks and TrueTime](pages/time/hybrid-clocks.md) | Advanced | 15 min | lamport-clocks |

### 3. Replication and consistency

| Page | Level | Time | Builds on |
| --- | --- | --- | --- |
| [Leader and Follower Replication](pages/replication/leader-follower.md) | Beginner | 15 min | retries-and-idempotency |
| [Consistency Models](pages/replication/consistency-models.md) | Intermediate | 16 min | leader-follower |
| [CAP and PACELC](pages/replication/cap-and-pacelc.md) | Intermediate | 13 min | consistency-models |
| [Quorums and Leaderless Replication](pages/replication/quorums.md) | Intermediate | 15 min | leader-follower, consistency-models |
| [CRDTs: Merging Without Coordination](pages/replication/crdts.md) | Intermediate | 16 min | vector-clocks, cap-and-pacelc |

### 4. Consensus

| Page | Level | Time | Builds on |
| --- | --- | --- | --- |
| [Consensus: The Problem](pages/consensus/the-problem.md) | Intermediate | 15 min | leader-follower, consistency-models |
| [Paxos: Agreeing on One Value](pages/consensus/paxos.md) | Advanced | 20 min | the-problem |
| [From One Value to a Replicated Log](pages/consensus/replicated-log.md) | Advanced | 14 min | paxos |
| [Raft: Electing a Leader](pages/consensus/raft-leader-election.md) | Intermediate | 16 min | the-problem |
| [Raft: Replicating the Log Safely](pages/consensus/raft-log-replication.md) | Advanced | 18 min | raft-leader-election |
| [Raft in Production](pages/consensus/raft-in-production.md) | Advanced | 16 min | raft-log-replication |
| [Locks, Leases and Fencing Tokens](pages/consensus/locks-and-leases.md) | Intermediate | 15 min | the-problem, concurrency-problems |
| [Byzantine Faults: When Nodes Lie](pages/consensus/byzantine-faults.md) | Advanced | 16 min | the-problem |
| [Consensus After Raft](pages/consensus/after-raft.md) | Advanced | 13 min | paxos, raft-log-replication |

### 5. Scaling out

| Page | Level | Time | Builds on |
| --- | --- | --- | --- |
| [Partitioning: Splitting Data Across Machines](pages/scaling/partitioning.md) | Intermediate | 14 min | leader-follower |
| [Consistent Hashing](pages/scaling/consistent-hashing.md) | Intermediate | 13 min | partitioning |
| [Gossip and Failure Detection](pages/scaling/gossip.md) | Intermediate | 13 min | partial-failure |
| [The Log: Kafka and Event Streaming](pages/scaling/the-log.md) | Intermediate | 16 min | partitioning, retries-and-idempotency |
| [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md) | Intermediate | 15 min | the-log |

### 6. Transactions

| Page | Level | Time | Builds on |
| --- | --- | --- | --- |
| [Transactions and Isolation Levels](pages/transactions/isolation.md) | Intermediate | 16 min | concurrency-problems |
| [Two-Phase Commit](pages/transactions/two-phase-commit.md) | Intermediate | 14 min | isolation, partial-failure |
| [Sagas and the Outbox Pattern](pages/transactions/sagas.md) | Intermediate | 14 min | two-phase-commit, retries-and-idempotency |
| [How Distributed SQL Databases Work](pages/transactions/distributed-sql.md) | Advanced | 18 min | two-phase-commit, raft-log-replication, partitioning, hybrid-clocks |

### 7. Running real systems

| Page | Level | Time | Builds on |
| --- | --- | --- | --- |
| [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) | Intermediate | 17 min | retries-and-idempotency |
| [Testing Distributed Systems](pages/operations/testing.md) | Intermediate | 15 min | consistency-models, concurrency-problems |

### 8. The 2026 frontier

| Page | Level | Time | Builds on |
| --- | --- | --- | --- |
| [Databases on Object Storage](pages/frontier/object-storage.md) | Advanced | 15 min | locks-and-leases, the-log |
| [Durable Execution](pages/frontier/durable-execution.md) | Intermediate | 14 min | sagas, retries-and-idempotency |
| [The Field in 2026, and Where to Go Next](pages/frontier/state-of-the-field.md) | Intermediate | 12 min | raft-log-replication, overload |

## Suggested routes

The learning map on the track's index page offers these as buttons. Choosing one highlights its pages in order and dims the rest. All routes respect the prerequisites.

### The short route (14 pages, about 3 hours)

For a reader who wants the spine first and the detail later.

1. why-distributed
2. partial-failure
3. retries-and-idempotency
4. physical-clocks
5. lamport-clocks
6. leader-follower
7. consistency-models
8. cap-and-pacelc
9. the-problem
10. raft-leader-election
11. raft-log-replication
12. partitioning
13. overload
14. state-of-the-field

### Breadth first: one layer at a time

Read every page whose prerequisites you have finished before going deeper anywhere. Each layer is a pass across the whole field at one more level of depth.

| Layer | Pages |
| --- | --- |
| 1 | why-distributed |
| 2 | concurrency-problems, partial-failure |
| 3 | retries-and-idempotency, physical-clocks, gossip, isolation |
| 4 | leader-follower, lamport-clocks, two-phase-commit, overload |
| 5 | consistency-models, partitioning, vector-clocks, hybrid-clocks, sagas |
| 6 | the-problem, cap-and-pacelc, quorums, consistent-hashing, the-log, testing, durable-execution |
| 7 | paxos, raft-leader-election, locks-and-leases, byzantine-faults, crdts, batch-and-stream |
| 8 | replicated-log, raft-log-replication, object-storage |
| 9 | raft-in-production, after-raft, distributed-sql, state-of-the-field |

### Depth first: five threads

Each thread follows one question from its first principle to the current state of the art. A reader can finish one thread and be useful in that area before starting another.

**Agreement.** How do machines agree?
why-distributed, partial-failure, retries-and-idempotency, leader-follower, consistency-models, the-problem, paxos, replicated-log, raft-leader-election, raft-log-replication, raft-in-production, locks-and-leases, after-raft, byzantine-faults.

**Time.** What does "before" mean without a shared clock?
partial-failure, physical-clocks, lamport-clocks, vector-clocks, hybrid-clocks, crdts.

**Data at scale.** Where does the data live, and how does it move?
leader-follower, quorums, partitioning, consistent-hashing, gossip, the-log, batch-and-stream, object-storage.

**Transactions.** How do several changes become one?
concurrency-problems, isolation, two-phase-commit, sagas, durable-execution, distributed-sql.

**Keeping it running.** Why do working systems fall over, and how do we know they are correct?
retries-and-idempotency, overload, testing, state-of-the-field.

### Concurrency to consensus to today

The brief asked for a path "from concurrency issues to Paxos, Raft, and to modern day problems". That exact arc is a valid route through the graph:

concurrency-problems, partial-failure, retries-and-idempotency, leader-follower, consistency-models, the-problem, paxos, replicated-log, raft-leader-election, raft-log-replication, raft-in-production, overload, testing, object-storage, durable-execution, state-of-the-field.

## Recurring ideas to cross-link

Four ideas return throughout the track under different names. The pages already link them in the text. The implementer should keep these links when editing, because they are what makes the graph feel like one subject.

| Idea | Where it appears |
| --- | --- |
| Make it safe to do twice | retries-and-idempotency, replicated-log (client dedup), the-log (idempotent consumers), batch-and-stream (re-running tasks), sagas, durable-execution |
| Reject the past with an increasing number | concurrency-problems (compare-and-swap), lamport-clocks, paxos (ballots), raft-leader-election (terms), locks-and-leases (fencing tokens), object-storage (conditional writes) |
| Overlap your quorums | why-distributed (majority availability), quorums, the-problem, paxos, raft-log-replication, byzantine-faults, after-raft |
| Put the truth in a log | leader-follower, replicated-log, the-log, sagas (outbox), object-storage (manifest), durable-execution (journal) |

## Track data file

Proposed content for `_data/tracks/distributed-systems.yml`, in the format the shared learning-map feature defines (see [site-features.md](site-features.md)). Edges are not repeated here: the map reads them from each page's `prereqs`. A page's column is its section, and its row is its order in the navigation.

```yaml
id: distributed-systems
title: Distributed Systems
root: /distributed-systems/
columns:
  - { id: foundations, title: Foundations }
  - { id: time, title: Time and order }
  - { id: replication, title: Replication and consistency }
  - { id: consensus, title: Consensus }
  - { id: scaling, title: Scaling out }
  - { id: transactions, title: Transactions }
  - { id: operations, title: Running real systems }
  - { id: frontier, title: The 2026 frontier }
routes:
  - id: short
    title: "The short route"
    blurb: "14 pages, about 3 hours. The spine of the subject."
    pages:
      - /distributed-systems/foundations/why-distributed/
      - /distributed-systems/foundations/partial-failure/
      - /distributed-systems/foundations/retries-and-idempotency/
      - /distributed-systems/time/physical-clocks/
      - /distributed-systems/time/lamport-clocks/
      - /distributed-systems/replication/leader-follower/
      - /distributed-systems/replication/consistency-models/
      - /distributed-systems/replication/cap-and-pacelc/
      - /distributed-systems/consensus/the-problem/
      - /distributed-systems/consensus/raft-leader-election/
      - /distributed-systems/consensus/raft-log-replication/
      - /distributed-systems/scaling/partitioning/
      - /distributed-systems/operations/overload/
      - /distributed-systems/frontier/state-of-the-field/
  - id: breadth
    title: "Breadth first"
    blurb: "All 36 pages, one layer of the graph at a time."
    pages:
      - /distributed-systems/foundations/why-distributed/
      - /distributed-systems/foundations/concurrency-problems/
      - /distributed-systems/foundations/partial-failure/
      - /distributed-systems/foundations/retries-and-idempotency/
      - /distributed-systems/time/physical-clocks/
      - /distributed-systems/scaling/gossip/
      - /distributed-systems/transactions/isolation/
      - /distributed-systems/replication/leader-follower/
      - /distributed-systems/time/lamport-clocks/
      - /distributed-systems/transactions/two-phase-commit/
      - /distributed-systems/operations/overload/
      - /distributed-systems/replication/consistency-models/
      - /distributed-systems/scaling/partitioning/
      - /distributed-systems/time/vector-clocks/
      - /distributed-systems/time/hybrid-clocks/
      - /distributed-systems/transactions/sagas/
      - /distributed-systems/consensus/the-problem/
      - /distributed-systems/replication/cap-and-pacelc/
      - /distributed-systems/replication/quorums/
      - /distributed-systems/scaling/consistent-hashing/
      - /distributed-systems/scaling/the-log/
      - /distributed-systems/operations/testing/
      - /distributed-systems/frontier/durable-execution/
      - /distributed-systems/consensus/paxos/
      - /distributed-systems/consensus/raft-leader-election/
      - /distributed-systems/consensus/locks-and-leases/
      - /distributed-systems/consensus/byzantine-faults/
      - /distributed-systems/replication/crdts/
      - /distributed-systems/scaling/batch-and-stream/
      - /distributed-systems/consensus/replicated-log/
      - /distributed-systems/consensus/raft-log-replication/
      - /distributed-systems/frontier/object-storage/
      - /distributed-systems/consensus/raft-in-production/
      - /distributed-systems/consensus/after-raft/
      - /distributed-systems/transactions/distributed-sql/
      - /distributed-systems/frontier/state-of-the-field/
  - id: arc
    title: "Concurrency to consensus to today"
    blurb: "16 pages, about 4 hours. Concurrency bugs, then Paxos and Raft, then modern problems."
    pages:
      - /distributed-systems/foundations/concurrency-problems/
      - /distributed-systems/foundations/partial-failure/
      - /distributed-systems/foundations/retries-and-idempotency/
      - /distributed-systems/replication/leader-follower/
      - /distributed-systems/replication/consistency-models/
      - /distributed-systems/consensus/the-problem/
      - /distributed-systems/consensus/paxos/
      - /distributed-systems/consensus/replicated-log/
      - /distributed-systems/consensus/raft-leader-election/
      - /distributed-systems/consensus/raft-log-replication/
      - /distributed-systems/consensus/raft-in-production/
      - /distributed-systems/operations/overload/
      - /distributed-systems/operations/testing/
      - /distributed-systems/frontier/object-storage/
      - /distributed-systems/frontier/durable-execution/
      - /distributed-systems/frontier/state-of-the-field/
  - id: agreement
    title: "Depth first: agreement"
    blurb: "How do machines agree? From a failed leader to Paxos, Raft and beyond."
    pages:
      - /distributed-systems/foundations/why-distributed/
      - /distributed-systems/foundations/partial-failure/
      - /distributed-systems/foundations/retries-and-idempotency/
      - /distributed-systems/replication/leader-follower/
      - /distributed-systems/replication/consistency-models/
      - /distributed-systems/consensus/the-problem/
      - /distributed-systems/consensus/paxos/
      - /distributed-systems/consensus/replicated-log/
      - /distributed-systems/consensus/raft-leader-election/
      - /distributed-systems/consensus/raft-log-replication/
      - /distributed-systems/consensus/raft-in-production/
      - /distributed-systems/consensus/locks-and-leases/
      - /distributed-systems/consensus/after-raft/
      - /distributed-systems/consensus/byzantine-faults/
  - id: time
    title: "Depth first: time"
    blurb: "What does \"before\" mean without a shared clock?"
    pages:
      - /distributed-systems/foundations/partial-failure/
      - /distributed-systems/time/physical-clocks/
      - /distributed-systems/time/lamport-clocks/
      - /distributed-systems/time/vector-clocks/
      - /distributed-systems/time/hybrid-clocks/
      - /distributed-systems/replication/crdts/
  - id: data
    title: "Depth first: data at scale"
    blurb: "Where does the data live, and how does it move?"
    pages:
      - /distributed-systems/replication/leader-follower/
      - /distributed-systems/replication/quorums/
      - /distributed-systems/scaling/partitioning/
      - /distributed-systems/scaling/consistent-hashing/
      - /distributed-systems/scaling/gossip/
      - /distributed-systems/scaling/the-log/
      - /distributed-systems/scaling/batch-and-stream/
      - /distributed-systems/frontier/object-storage/
  - id: transactions
    title: "Depth first: transactions"
    blurb: "How do several changes become one?"
    pages:
      - /distributed-systems/foundations/concurrency-problems/
      - /distributed-systems/transactions/isolation/
      - /distributed-systems/transactions/two-phase-commit/
      - /distributed-systems/transactions/sagas/
      - /distributed-systems/frontier/durable-execution/
      - /distributed-systems/transactions/distributed-sql/
  - id: operations
    title: "Depth first: keeping it running"
    blurb: "Why do working systems fall over, and how do we know they are correct?"
    pages:
      - /distributed-systems/foundations/retries-and-idempotency/
      - /distributed-systems/operations/overload/
      - /distributed-systems/operations/testing/
      - /distributed-systems/frontier/state-of-the-field/
```

Notes on the routes:

- The depth-first routes list only their own thread. Where a page on a route has a prerequisite outside the route (for example `quorums` builds on `consistency-models`), the map shows that prerequisite as a faded node with a "read first" marker.
- `distributed-sql` closes the transactions route and also needs `raft-log-replication`, `partitioning` and `hybrid-clocks`. It is the track's capstone and is expected to be reached late.
