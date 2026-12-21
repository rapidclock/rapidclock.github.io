# Glossary

Every term the track uses, 206 in all, with a definition of one or two plain sentences and the page that explains it properly. This file is the content for two things specified in [site-features.md](site-features.md): the glossary page at `/distributed-systems/glossary/`, and the definitions that appear in place when a page uses a term whose home is another page.

## The rule the pages follow

A term is explained where the reader first needs it.

- On its home page the term is in bold at the point where it is defined, and the definition is part of the sentence, not a footnote.
- When another page uses the term and the reader may not have come through the home page, the page gives a short explanation in passing or links to the home page.
- Everyday words are not treated as terms. A word is in this list when it has a specific meaning in this subject that a working software engineer may not know, or when its meaning here is narrower than its everyday one.

## How this was checked

A script compared this list with all 41 pages.

- Every term appears in bold on its home page. All 206 pass.
- For every other page that uses a term, the script checked that the home page is one of that page's prerequisites, or that the page links to the home page, or that the page defines the term itself. Each case that failed was read by hand. About 60 explanations and links were added to the pages as a result. The cases left are forward references that already say where the idea is explained, uses of an everyday word in its everyday sense, and the closing survey page, which names many ideas from the whole track on purpose.
- A second pass looked for technical words that are not in this list at all, such as hardware and operating system vocabulary, and added an explanation in the text where one was missing.

A check by script and by one reader is not proof that nothing was missed. The in-place definitions in the site feature are the backstop: they show a definition on every page that uses a term, whichever route the reader took to get there.

## Terms

"Also" lists other forms of the term that the in-place definitions should match.

| Term | Meaning | Also | Explained on |
| --- | --- | --- | --- |
| ABA problem | A value changes from A to B and back to A, and a compare-and-swap wrongly concludes that nothing happened. | ABA | [Atomics and Compare-and-Swap](pages/concurrency/atomics-and-cas.md) |
| acceptor | In Paxos, a node that votes on proposals and remembers what it has promised and accepted. | acceptors | [Paxos: Agreeing on One Value](pages/consensus/paxos.md) |
| actor | A unit with private state, a mailbox and a handler that processes one message at a time. | actors, actor model | [Message Passing: Actors and Channels](pages/concurrency/message-passing.md) |
| anti-entropy | A background process in which replicas compare their data and repair any differences. | | [Gossip and Failure Detection](pages/scaling/gossip.md) |
| asynchronous replication | The leader confirms the write to the client first and sends it to followers afterwards. | asynchronous | [Leader and Follower Replication](pages/replication/leader-follower.md) |
| at-least-once | A delivery guarantee: every message is delivered, possibly more than once. | | [The Log: Kafka and Event Streaming](pages/scaling/the-log.md) |
| at-most-once | A delivery guarantee: no message is delivered twice, but some may be lost. | | [The Log: Kafka and Event Streaming](pages/scaling/the-log.md) |
| atomic | Indivisible. An atomic operation happens completely or not at all, and nothing can observe it half done. | atomically | [Atomics and Compare-and-Swap](pages/concurrency/atomics-and-cas.md) |
| atomic commit | All participants in a transaction commit, or all abort. Never some of each. | | [Two-Phase Commit](pages/transactions/two-phase-commit.md) |
| availability | The fraction of time a system is able to do its job. | | [Why Distribute, and What It Costs](pages/foundations/why-distributed.md) |
| backoff | Waiting longer before each retry, usually doubling the wait every time. | exponential backoff | [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md) |
| backpressure | A slow receiver making the sender slow down, instead of letting unfinished work pile up. | | [Waiting for a Condition](pages/concurrency/waiting-and-signalling.md) |
| ballot number | A unique, increasing number attached to each attempt in Paxos. A higher number overrides a lower one. | ballot, ballots, ballot numbers, proposal number | [Paxos: Agreeing on One Value](pages/consensus/paxos.md) |
| bounded buffer | A queue with a maximum size, shared between threads that add items and threads that remove them. | | [Waiting for a Condition](pages/concurrency/waiting-and-signalling.md) |
| busy-waiting | Checking a condition over and over in a tight loop, using a whole processor core while waiting. | | [Waiting for a Condition](pages/concurrency/waiting-and-signalling.md) |
| Byzantine fault | A failure in which a node does not just stop but behaves arbitrarily: sends wrong, conflicting or malicious messages. | Byzantine, Byzantine faults | [Byzantine Faults: When Nodes Lie](pages/consensus/byzantine-faults.md) |
| CAP theorem | During a network partition a replicated system must choose: refuse some requests, or risk answering with out-of-date data. | CAP | [CAP and PACELC](pages/replication/cap-and-pacelc.md) |
| causal consistency | Everyone sees an effect only after its cause. Unrelated updates may be seen in different orders. | causal | [Consistency Models](pages/replication/consistency-models.md) |
| channel | A queue that threads send values into and receive values from, used in place of shared variables. | channels | [Message Passing: Actors and Channels](pages/concurrency/message-passing.md) |
| chaos engineering | Deliberately injecting failures into a running system to check that it copes. | | [Testing Distributed Systems](pages/operations/testing.md) |
| check-then-act | Testing a condition and then acting on it as two separate steps, so that the condition may have changed in between. | | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| circuit breaker | A client-side switch that stops calling a failing service for a while and fails fast instead. | circuit breakers | [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) |
| clock drift | The rate at which a clock runs fast or slow. | drift, drifts | [Why You Cannot Trust the Clock](pages/time/physical-clocks.md) |
| clock skew | The difference between two clocks at the same instant. | skew | [Why You Cannot Trust the Clock](pages/time/physical-clocks.md) |
| commit index | The position in the log up to which entries are known to be safely stored on a majority. | | [From One Value to a Replicated Log](pages/consensus/replicated-log.md) |
| commit wait | Waiting out the clock's uncertainty before reporting a transaction as committed, so that timestamp order matches real order. | | [Hybrid Clocks and TrueTime](pages/time/hybrid-clocks.md) |
| committed | Stored on enough replicas that it can never be lost or changed. Only committed entries are applied. | | [Raft: Replicating the Log Safely](pages/consensus/raft-log-replication.md) |
| compare-and-swap | One indivisible operation: "set this to the new value, but only if it still holds the value I expect". Reports whether it worked. | CAS | [Atomics and Compare-and-Swap](pages/concurrency/atomics-and-cas.md) |
| compensating action | The undo step for one stage of a saga, such as a refund for a charge. | compensation, compensating actions | [Sagas and the Outbox Pattern](pages/transactions/sagas.md) |
| concurrency | Several tasks in progress over the same period, taking turns or truly at once. | | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| concurrent events | Two events where neither could have influenced the other. Not the same as "at the same time". | concurrent | [Lamport Clocks and Happens-Before](pages/time/lamport-clocks.md) |
| condition variable | An object a thread can sleep on until another thread signals that something has changed. Always used with a lock. | condition variables | [Waiting for a Condition](pages/concurrency/waiting-and-signalling.md) |
| conditional write | A write that succeeds only if the object is still in the state the writer last saw. Compare-and-swap for a file. | conditional writes | [Databases on Object Storage](pages/frontier/object-storage.md) |
| consensus | Getting a group of machines to agree on one value, so that the decision stands even if some of them fail. | | [Consensus: The Problem](pages/consensus/the-problem.md) |
| consistency model | A precise statement of what a client may observe when it reads from a replicated system. | consistency models | [Consistency Models](pages/replication/consistency-models.md) |
| consistent hashing | A way of assigning keys to servers so that adding or removing one server moves only a small share of the keys. | | [Consistent Hashing](pages/scaling/consistent-hashing.md) |
| consumer group | A set of readers that share the work of reading a log, each record going to one of them. | consumer groups | [The Log: Kafka and Event Streaming](pages/scaling/the-log.md) |
| coordination service | A small, strongly consistent store, such as etcd or ZooKeeper, that other systems use for locks, leader election and configuration. | coordination services | [Locks, Leases and Fencing Tokens](pages/consensus/locks-and-leases.md) |
| coordinator | The node that runs two-phase commit and makes the final decision. | | [Two-Phase Commit](pages/transactions/two-phase-commit.md) |
| CRDT | A data type designed so that replicas can be updated independently and always merge to the same result. | CRDTs, conflict-free replicated data type | [CRDTs: Merging Without Coordination](pages/replication/crdts.md) |
| critical section | A stretch of code that must not be run by two threads at once. | critical sections | [Locks, Critical Sections and Deadlock](pages/concurrency/locks-and-deadlock.md) |
| CSP | Communicating sequential processes: the style of concurrency built on channels, from Hoare's 1978 paper. | | [Message Passing: Actors and Channels](pages/concurrency/message-passing.md) |
| data race | Two threads touching the same variable at the same time, at least one of them writing, with nothing coordinating them. | data races | [Memory Models](pages/concurrency/memory-visibility.md) |
| deadline | The moment after which a request's answer is no longer wanted, passed along so that nobody works on it past that point. | deadlines | [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md) |
| deadlock | A group of threads each waiting for something another in the group holds, so that none can ever continue. | deadlocks | [Locks, Critical Sections and Deadlock](pages/concurrency/locks-and-deadlock.md) |
| deterministic | Always producing the same result from the same input. No dependence on time, randomness or thread scheduling. | | [From One Value to a Replicated Log](pages/consensus/replicated-log.md) |
| deterministic simulation testing | Running a whole distributed system inside one simulated, repeatable world, so that any failure found can be replayed exactly. | deterministic simulation | [Testing Distributed Systems](pages/operations/testing.md) |
| distributed SQL | A database that offers ordinary SQL transactions while spreading data over many machines with consensus underneath. | | [How Distributed SQL Databases Work](pages/transactions/distributed-sql.md) |
| distributed system | Several computers that work together over a network and appear to their users as one system. | distributed systems | [Why Distribute, and What It Costs](pages/foundations/why-distributed.md) |
| dual-write problem | Updating two systems, such as a database and a message queue, with nothing to make both updates happen or neither. | dual write | [Sagas and the Outbox Pattern](pages/transactions/sagas.md) |
| durable execution | Running ordinary code so that it survives crashes, by recording each completed step and skipping it on restart. | | [Durable Execution](pages/frontier/durable-execution.md) |
| election timeout | How long a Raft follower waits without hearing from a leader before it starts an election. | | [Raft: Electing a Leader](pages/consensus/raft-leader-election.md) |
| end-to-end argument | A guarantee can only be fully provided by the two ends of a conversation. Layers in between can help performance but cannot replace the check. | | [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md) |
| EPaxos | A leaderless consensus protocol in which any replica can commit a command, and only commands that conflict need ordering. | | [Consensus After Raft](pages/consensus/after-raft.md) |
| epoch | A number that goes up every time leadership changes, used to recognise and reject messages from an old leader. | epochs | [Leader and Follower Replication](pages/replication/leader-follower.md) |
| equivocation | Telling different nodes different things about the same decision. | | [Byzantine Faults: When Nodes Lie](pages/consensus/byzantine-faults.md) |
| ETag | An identifier an object store gives each version of an object, used to say "only if it is still this version". | | [Databases on Object Storage](pages/frontier/object-storage.md) |
| event time | When something actually happened, according to the device that recorded it. | | [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md) |
| eventual consistency | If writes stop, all replicas end up with the same value. Nothing is promised about what you read before then. | eventually consistent, eventual | [Consistency Models](pages/replication/consistency-models.md) |
| exactly-once | The effect of each message happens once. Achieved by retrying until delivered and making the receiver ignore duplicates. | | [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md) |
| failover | Promoting a follower to leader after the old leader fails. | | [Leader and Follower Replication](pages/replication/leader-follower.md) |
| failure detector | A component that guesses, from missing replies, which nodes have failed. It can be wrong. | failure detection | [Gossip and Failure Detection](pages/scaling/gossip.md) |
| fanout | How many others each node contacts per round. | | [Gossip and Failure Detection](pages/scaling/gossip.md) |
| fault injection | Making parts of a system fail on purpose: dropping messages, crashing nodes, filling disks. | | [Testing Distributed Systems](pages/operations/testing.md) |
| fencing token | A number that increases every time a lock is granted. The protected resource rejects any request carrying an older number. | fencing tokens, fencing | [Locks, Leases and Fencing Tokens](pages/consensus/locks-and-leases.md) |
| Flexible Paxos | The observation that only the leader-election quorum and the replication quorum need to overlap, so they may be different sizes. | | [Consensus After Raft](pages/consensus/after-raft.md) |
| FLP | The 1985 proof that no protocol can guarantee agreement in a network with no timing limits if even one machine may crash. | FLP result, FLP impossibility | [Consensus: The Problem](pages/consensus/the-problem.md) |
| follower | A replica that copies the leader's changes. Also called a secondary or a standby. | followers, secondary | [Leader and Follower Replication](pages/replication/leader-follower.md) |
| garbage collector | The part of a language runtime that reclaims memory automatically once nothing refers to it. | garbage collection | [Atomics and Compare-and-Swap](pages/concurrency/atomics-and-cas.md) |
| generator | A Python function that can pause at a `yield` and be resumed later. This track uses generators as hand-controlled threads. | generators | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| GIL | A lock inside the standard Python interpreter that lets only one thread run Python code at a time. | global interpreter lock | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| goodput | The useful work a system completes: responses that arrive in time for someone who still wants them. | | [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) |
| gossip | Spreading information by having each node regularly tell a few randomly chosen others. | | [Gossip and Failure Detection](pages/scaling/gossip.md) |
| happened before | Event A happened before event B if A could have influenced B: same node and earlier, or connected by a chain of messages. | happened-before | [Lamport Clocks and Happens-Before](pages/time/lamport-clocks.md) |
| happens-before | The ordering a memory model guarantees: if A happens before B, then B is certain to see A's effects. | happens before | [Memory Models](pages/concurrency/memory-visibility.md) |
| hash function | A function that turns any input into a number that looks random but is always the same for the same input. | hash, hashing | [Partitioning](pages/scaling/partitioning.md) |
| heartbeat | A small message sent regularly to say "I am still here". | heartbeats | [Raft: Electing a Leader](pages/consensus/raft-leader-election.md) |
| hedged request | Sending a second copy of a slow request to another server and using whichever answer comes first. | hedged requests, hedging | [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) |
| hinted handoff | A stand-in node keeping a write for an unreachable replica and passing it on when that replica returns. | | [Quorums and Leaderless Replication](pages/replication/quorums.md) |
| hot spot | One partition or key that receives far more traffic than the rest. | hot key, hot keys, hot spots | [Partitioning](pages/scaling/partitioning.md) |
| hybrid logical clock | A timestamp that stays close to real time and still never runs backwards, by combining a physical clock with a logical counter. | HLC, hybrid logical clocks | [Hybrid Clocks and TrueTime](pages/time/hybrid-clocks.md) |
| idempotency key | A unique identifier a client attaches to a request so that the server can recognise a retry and not repeat the work. | idempotency keys | [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md) |
| idempotent | Safe to do more than once: repeating the operation leaves the same result as doing it once. | idempotence, idempotency | [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md) |
| in doubt | A participant that has voted yes and has not yet heard the decision. It can neither commit nor abort on its own. | | [Two-Phase Commit](pages/transactions/two-phase-commit.md) |
| in-sync replicas | In Kafka, the followers that are fully caught up with the leader. A write counts as committed once all of them have it. | ISR | [The Log: Kafka and Event Streaming](pages/scaling/the-log.md) |
| interleaving | One particular order in which the steps of several threads are mixed together. | interleavings | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| invariant | A statement that must be true at all times, such as "at most one leader per term". | invariants | [Testing Distributed Systems](pages/operations/testing.md) |
| isolation level | How much one transaction is allowed to see of another that is running at the same time. | isolation levels, isolation | [Transactions and Isolation Levels](pages/transactions/isolation.md) |
| jitter | A random amount added to a wait so that many clients do not all retry at the same instant. | | [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md) |
| journal | The stored record of every step a workflow has completed and what each returned. | | [Durable Execution](pages/frontier/durable-execution.md) |
| Lamport clock | A single counter per node, increased on every event and carried on every message, so that a cause always has a smaller number than its effect. | Lamport timestamp, Lamport timestamps, Lamport clocks | [Lamport Clocks and Happens-Before](pages/time/lamport-clocks.md) |
| last write wins | Resolving a conflict by keeping the write with the latest timestamp and discarding the other. | last-writer-wins, LWW | [Why You Cannot Trust the Clock](pages/time/physical-clocks.md) |
| latency | How long one request takes, from sending it to receiving the reply. | | [Why Distribute, and What It Costs](pages/foundations/why-distributed.md) |
| leader | The replica that accepts writes and tells the others what to apply. Also called the primary. | leaders, primary | [Leader and Follower Replication](pages/replication/leader-follower.md) |
| learner | A server that receives the log but does not vote, used to bring a new member up to date safely. | learners | [Raft in Production](pages/consensus/raft-in-production.md) |
| lease | A lock that expires on its own after a set time, so that a crashed holder cannot keep it for ever. | leases | [Locks, Leases and Fencing Tokens](pages/consensus/locks-and-leases.md) |
| linearizability | The strongest single-object guarantee: the system behaves as if there were one copy and every operation took effect at one instant between its start and its end. | linearizable | [Consistency Models](pages/replication/consistency-models.md) |
| livelock | Threads that keep reacting to each other and stay busy without making progress. | | [Locks, Critical Sections and Deadlock](pages/concurrency/locks-and-deadlock.md) |
| liveness | A property of the form "something good eventually happens", such as "every request eventually gets an answer". | | [Locks, Critical Sections and Deadlock](pages/concurrency/locks-and-deadlock.md) |
| load shedding | Deliberately rejecting some requests early so that the rest can still be served well. | | [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) |
| local-first | Software that keeps the working copy of the data on the user's device and synchronises with others in the background. | | [CRDTs: Merging Without Coordination](pages/replication/crdts.md) |
| lock | An object that one thread at a time can hold. Others who want it wait until it is released. Also called a mutex. | locks, mutex, mutexes | [Locks, Critical Sections and Deadlock](pages/concurrency/locks-and-deadlock.md) |
| lock-free | A guarantee that some thread always makes progress, even if others are paused at any point. | | [Atomics and Compare-and-Swap](pages/concurrency/atomics-and-cas.md) |
| log | An ordered list of records that is only ever added to at the end. A replication log is the list of changes a leader sends to its followers. | logs, replication log | [Leader and Follower Replication](pages/replication/leader-follower.md) |
| log compaction | Shrinking a log by discarding entries that later entries have made unnecessary. | | [The Log: Kafka and Event Streaming](pages/scaling/the-log.md) |
| log entry | One command in the replicated log, stored with its position and the term in which it was created. | entry, entries | [Raft: Replicating the Log Safely](pages/consensus/raft-log-replication.md) |
| logical clock | A counter that orders events without reading the time of day. | logical clocks | [Lamport Clocks and Happens-Before](pages/time/lamport-clocks.md) |
| lost update | Two writers each read a value, change it and write it back, and one change silently overwrites the other. | lost updates | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| lost wake-up | A signal sent just before the waiting thread falls asleep, so that nobody is left to wake it. | | [Waiting for a Condition](pages/concurrency/waiting-and-signalling.md) |
| mailbox | The queue in which messages for one actor wait to be handled. | mailboxes | [Message Passing: Actors and Channels](pages/concurrency/message-passing.md) |
| majority | More than half. Two majorities of the same group always overlap in at least one member. | | [Why Distribute, and What It Costs](pages/foundations/why-distributed.md) |
| manifest | A file listing which data files make up the current state of a table. | | [Databases on Object Storage](pages/frontier/object-storage.md) |
| MapReduce | A way to process huge data sets: a map function handles records independently, and a reduce function combines the results for each key. | map, reduce | [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md) |
| membership change | Adding or removing servers from a consensus group while it keeps running. | membership | [Raft in Production](pages/consensus/raft-in-production.md) |
| memory barrier | An instruction that makes a core's pending writes reach memory before it continues. Also called a fence. | memory barriers, fence | [Memory Models](pages/concurrency/memory-visibility.md) |
| memory model | A language's or processor's rules for when a value written by one thread becomes visible to another. | | [Memory Models](pages/concurrency/memory-visibility.md) |
| message | A piece of data sent from one thread, actor or machine to another. | | [Message Passing: Actors and Channels](pages/concurrency/message-passing.md) |
| metastable failure | An outage that keeps itself going after its trigger has gone, because the system's own reaction, such as retries, sustains the overload. | metastable | [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) |
| model checker | A tool that explores every reachable state of a small model of a design and reports any that break a stated rule. | model checking | [Testing Distributed Systems](pages/operations/testing.md) |
| monitor | A lock packaged together with the condition variables threads wait on. | monitors | [Waiting for a Condition](pages/concurrency/waiting-and-signalling.md) |
| monotonic clock | A clock that only moves forwards at a steady rate. Good for measuring durations, meaningless as a date. | | [Why You Cannot Trust the Clock](pages/time/physical-clocks.md) |
| Multi-Paxos | Paxos run once per log slot, with a stable leader so that the first phase is skipped most of the time. | | [From One Value to a Replicated Log](pages/consensus/replicated-log.md) |
| mutual exclusion | The guarantee that at most one thread is inside a critical section at any moment. | | [Locks, Critical Sections and Deadlock](pages/concurrency/locks-and-deadlock.md) |
| MVCC | Keeping several versions of each row so that readers see a consistent picture without blocking writers. | multi-version concurrency control | [Transactions and Isolation Levels](pages/transactions/isolation.md) |
| node | One computer taking part in a distributed system. Also called a server or a machine. | nodes | [Why Distribute, and What It Costs](pages/foundations/why-distributed.md) |
| NTP | The Network Time Protocol, which computers use to set their clocks from more accurate ones over the network. | | [Why You Cannot Trust the Clock](pages/time/physical-clocks.md) |
| object storage | A service, such as Amazon S3, that stores whole files under names and is reached over HTTP. | object store, object stores | [Databases on Object Storage](pages/frontier/object-storage.md) |
| offset | A record's position in a log. A reader keeps track of the offset it has reached. | offsets | [The Log: Kafka and Event Streaming](pages/scaling/the-log.md) |
| optimistic concurrency | Do the work without locking, and check at the end that nobody interfered. Retry if they did. | optimistic | [Atomics and Compare-and-Swap](pages/concurrency/atomics-and-cas.md) |
| outbox | Writing a message into a table in the same database transaction as the change it announces, and sending it afterwards. | outbox pattern | [Sagas and the Outbox Pattern](pages/transactions/sagas.md) |
| PACELC | An extension of CAP: during a partition choose availability or consistency, and otherwise choose low latency or consistency. | | [CAP and PACELC](pages/replication/cap-and-pacelc.md) |
| parallelism | Several tasks running at the same instant on different processor cores. | | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| partial failure | Some parts of a system have failed while others keep running, and the working parts cannot be sure which is which. | | [Why Distribute, and What It Costs](pages/foundations/why-distributed.md) |
| partial order | An ordering in which some pairs of items are not ordered relative to each other at all. | | [Lamport Clocks and Happens-Before](pages/time/lamport-clocks.md) |
| partial synchrony | The realistic assumption that the network misbehaves for a while but eventually delivers messages within some time limit. | | [Consensus: The Problem](pages/consensus/the-problem.md) |
| partition | A network fault that splits the nodes into groups that cannot reach each other. (Also used for one piece of a split-up data set, see shard.) | network partition, partitions | [Partial Failure and the Unreliable Network](pages/foundations/partial-failure.md) |
| Paxos | The first proven consensus protocol, by Leslie Lamport. Two phases: win a promise from a majority, then ask a majority to accept a value. | | [Paxos: Agreeing on One Value](pages/consensus/paxos.md) |
| pessimistic concurrency | Lock first so that nobody can interfere, then do the work. | pessimistic | [Atomics and Compare-and-Swap](pages/concurrency/atomics-and-cas.md) |
| pre-vote | A trial election in Raft that checks whether a candidate could win before it disturbs a working leader. | | [Raft in Production](pages/consensus/raft-in-production.md) |
| process | A running program with its own private memory. Two processes cannot see each other's variables. | processes | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| processing time | When the system got round to handling the record. | | [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md) |
| proposer | In Paxos, a node that tries to get a value chosen. | proposers | [Paxos: Agreeing on One Value](pages/consensus/paxos.md) |
| quorum | The minimum number of replicas that must take part in an operation, chosen so that any two quorums share at least one member. | quorums | [Quorums and Leaderless Replication](pages/replication/quorums.md) |
| race condition | A bug in which the result depends on the timing or order of events you do not control. | race conditions | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| Raft | A consensus protocol designed to be understandable. One elected leader orders all entries, and followers copy its log. | | [Raft: Electing a Leader](pages/consensus/raft-leader-election.md) |
| read repair | Fixing out-of-date replicas at the moment a read notices that they disagree. | | [Quorums and Leaderless Replication](pages/replication/quorums.md) |
| read-your-writes | After you write something, your own later reads always show it. | read your writes | [Consistency Models](pages/replication/consistency-models.md) |
| rebalancing | Moving data between machines when machines are added or removed, or when load is uneven. | | [Partitioning](pages/scaling/partitioning.md) |
| replay | Reading a log again from an earlier position to rebuild state or reprocess data. | | [The Log: Kafka and Event Streaming](pages/scaling/the-log.md) |
| replica | One of the copies, or the machine holding it. | replicas | [Leader and Follower Replication](pages/replication/leader-follower.md) |
| replicated state machine | Several replicas that start in the same state and apply the same commands in the same order, and so stay identical. | state machine replication, state machine | [From One Value to a Replicated Log](pages/consensus/replicated-log.md) |
| replication | Keeping copies of the same data on several machines. | | [Leader and Follower Replication](pages/replication/leader-follower.md) |
| replication lag | How far a follower is behind the leader. | lag | [Leader and Follower Replication](pages/replication/leader-follower.md) |
| retry budget | A limit on retries as a fraction of normal traffic. | | [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) |
| retry storm | A flood of retries that adds more load to a system that is already failing because of load. | retry storms | [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) |
| RPC | A function call that is carried out on another machine, with the arguments and the result sent as messages. | remote procedure call, remote procedure calls | [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md) |
| safety | A property of the form "nothing bad ever happens", such as "two threads are never in the critical section together". | | [Locks, Critical Sections and Deadlock](pages/concurrency/locks-and-deadlock.md) |
| saga | A long operation carried out as a chain of small transactions, each with an undo step to run if a later one fails. | sagas | [Sagas and the Outbox Pattern](pages/transactions/sagas.md) |
| schedule | In this track's programs, a list saying which thread takes each step. Replaying it reproduces a run exactly. | | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| scheduler | The part of the operating system or runtime that decides which thread runs next, and for how long. | | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| seed | The starting number given to a random number generator. The same seed always produces the same sequence, so a run can be repeated. | seeds | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| semaphore | A counter of permits. Taking one waits if none are left. Used to limit how many threads do something at once. | semaphores | [Waiting for a Condition](pages/concurrency/waiting-and-signalling.md) |
| sequential consistency | The result is the same as if all operations had run one at a time in some single order that respects each thread's own order. | sequentially consistent | [Memory Models](pages/concurrency/memory-visibility.md) |
| serializability | Transactions behave as if they had run one after another in some order, with no overlap. | serializable | [Consistency Models](pages/replication/consistency-models.md) |
| sharding | Splitting a data set into pieces, called shards or partitions, that live on different machines. | shard, shards, sharded, partitioning | [Partitioning](pages/scaling/partitioning.md) |
| shared-nothing | An architecture in which each node owns its own disk and data, and nothing is shared between nodes. | | [Databases on Object Storage](pages/frontier/object-storage.md) |
| shuffle | The step that brings together all records with the same key before they are reduced. | | [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md) |
| siblings | Two or more concurrent versions of a value that a store keeps side by side until someone merges them. | | [Vector Clocks and Detecting Conflicts](pages/time/vector-clocks.md) |
| side effect | A change a piece of code makes to the outside world, such as charging a card or sending an email. | side effects | [Partial Failure and the Unreliable Network](pages/foundations/partial-failure.md) |
| sloppy quorum | Accepting a write on any reachable nodes when the proper ones are unreachable, to stay available at the cost of the overlap guarantee. | | [Quorums and Leaderless Replication](pages/replication/quorums.md) |
| snapshot | A saved copy of the whole state at one point, which lets the log before that point be thrown away. | snapshots | [Raft in Production](pages/consensus/raft-in-production.md) |
| snapshot isolation | Each transaction reads from a frozen picture of the data taken when it started, and two transactions that write the same row cannot both commit. | | [Transactions and Isolation Levels](pages/transactions/isolation.md) |
| split brain | Two nodes both believing they are the leader and both accepting writes. | split-brain | [Leader and Follower Replication](pages/replication/leader-follower.md) |
| split vote | A vote in which no option reaches a majority. | split votes | [Consensus: The Problem](pages/consensus/the-problem.md) |
| spurious wake-up | A waiting thread waking although nobody signalled it. Allowed by most systems, which is one reason to recheck the condition. | | [Waiting for a Condition](pages/concurrency/waiting-and-signalling.md) |
| stale read | A read that returns an older value although a newer one has already been confirmed. | stale reads | [Consistency Models](pages/replication/consistency-models.md) |
| starvation | One thread never getting its turn because others always get in first. | | [Locks, Critical Sections and Deadlock](pages/concurrency/locks-and-deadlock.md) |
| stateless | Keeping no data of its own between requests, so that any instance can be replaced by another. | | [Databases on Object Storage](pages/frontier/object-storage.md) |
| store buffer | A small private queue in each processor core where writes wait before reaching shared memory. | store buffers | [Memory Models](pages/concurrency/memory-visibility.md) |
| strict serializability | Serializable, and the order also matches real time: a transaction that finished before another began comes first. | strictly serializable | [Consistency Models](pages/replication/consistency-models.md) |
| strong eventual consistency | Replicas that have received the same set of updates are in the same state, whatever order the updates arrived in. | | [CRDTs: Merging Without Coordination](pages/replication/crdts.md) |
| supervisor | An actor whose job is to notice when another actor has died and start a replacement. | supervisors | [Message Passing: Actors and Channels](pages/concurrency/message-passing.md) |
| SWIM | A membership protocol that checks one random node per round, asks others to double-check before suspecting it, and spreads the result by gossip. | | [Gossip and Failure Detection](pages/scaling/gossip.md) |
| Sybil attack | One attacker pretending to be many independent participants in order to outvote the honest ones. | | [Byzantine Faults: When Nodes Lie](pages/consensus/byzantine-faults.md) |
| synchronous replication | The leader waits for a follower to confirm a write before telling the client it succeeded. | synchronous | [Leader and Follower Replication](pages/replication/leader-follower.md) |
| tail latency | The response time of the slowest few requests. Often quoted as the 99th percentile: the time that 99% of requests beat. | | [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) |
| term | Raft's numbered periods of leadership. Each term has at most one leader, and a higher term always wins. | terms | [Raft: Electing a Leader](pages/consensus/raft-leader-election.md) |
| thread | One sequence of steps running inside a program. Several threads in one program share the same memory. | threads | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) |
| time-of-day clock | The clock that tells the date and time. It can jump forwards or backwards when it is corrected. | wall clock, wall-clock | [Why You Cannot Trust the Clock](pages/time/physical-clocks.md) |
| timeout | Giving up waiting for a reply after a set time. A timeout says the reply did not arrive. It does not say what happened. | timeouts | [Partial Failure and the Unreliable Network](pages/foundations/partial-failure.md) |
| timestamp oracle | One service that hands out increasing timestamps to every transaction in a cluster. | | [How Distributed SQL Databases Work](pages/transactions/distributed-sql.md) |
| TLA+ | A language for describing a system's design precisely enough for a model checker to explore it. | | [Testing Distributed Systems](pages/operations/testing.md) |
| tombstone | A marker recording that something was deleted, kept so that the deletion is not undone by an older copy. | tombstones | [CRDTs: Merging Without Coordination](pages/replication/crdts.md) |
| topic | A named log in Kafka and similar systems. | topics | [The Log: Kafka and Event Streaming](pages/scaling/the-log.md) |
| total order | An ordering in which every pair of items has a definite first and second. | | [Lamport Clocks and Happens-Before](pages/time/lamport-clocks.md) |
| transaction | A group of operations that take effect together or not at all. | transactions | [Transactions and Isolation Levels](pages/transactions/isolation.md) |
| TrueTime | Google's clock service, which returns an interval guaranteed to contain the true time instead of a single value. | | [Hybrid Clocks and TrueTime](pages/time/hybrid-clocks.md) |
| two-phase commit | A protocol for atomic commit: a coordinator asks every participant to prepare, and tells them all to commit only if every one agreed. | 2PC | [Two-Phase Commit](pages/transactions/two-phase-commit.md) |
| vector clock | One counter per node, kept as a list. Comparing two lists tells you whether one event came before the other or the two are concurrent. | vector clocks, version vector, version vectors | [Vector Clocks and Detecting Conflicts](pages/time/vector-clocks.md) |
| virtual node | One of many positions a single server takes on a consistent hashing ring, to even out its share. | virtual nodes, vnodes | [Consistent Hashing](pages/scaling/consistent-hashing.md) |
| wait-free | A stronger guarantee that every thread finishes within a bounded number of its own steps. | | [Atomics and Compare-and-Swap](pages/concurrency/atomics-and-cas.md) |
| watermark | A stream processor's estimate that it has now seen all records up to a certain event time. | watermarks | [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md) |
| window | A slice of a never-ending stream, usually by time, over which a result is computed. | windows | [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md) |
| workflow | A function run under durable execution. It may last seconds or months. | workflows | [Durable Execution](pages/frontier/durable-execution.md) |
| write intent | A provisional value written by a transaction that has not committed yet, visible as "someone is working here". | intent, intents | [How Distributed SQL Databases Work](pages/transactions/distributed-sql.md) |
| write skew | Two transactions each read the same data, each make a change that is fine alone, and together break a rule. | | [Transactions and Isolation Levels](pages/transactions/isolation.md) |

## Data format

For `_data/glossary/distributed-systems.yml`, each row becomes one entry:

```yaml
- term: fencing token
  also: [fencing tokens, fencing]
  home: /distributed-systems/consensus/locks-and-leases/
  definition: >-
    A number that increases every time a lock is granted. The protected
    resource rejects any request carrying an older number.
```

Three notes for the implementer:

- A few "also" forms are everyday words (`term`, `window`, `message`, `entry`, `concurrent`). The in-place definitions should match those only on pages in the stage where the term lives, or leave them out of the matching altogether. The glossary page lists them either way.
- `partition` has two meanings in this subject, a network fault and a piece of a split-up data set. Both are in the list, under `partition` and `sharding`. The pages say which is meant.
- Definitions are written to stand alone, because a reader may see one in a tooltip without the page around it.
