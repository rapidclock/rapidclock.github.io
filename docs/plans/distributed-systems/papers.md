# Papers

The track explains 75 papers and essays. Each page introduces a paper with a
callout and then says, in plain words, what problem its authors had, what
their idea was, what is worth reading in it, and what it changed. Those
explanations are in the page files. This file holds the citation data that
the callouts and the reading list are built from.

## How the entries were checked

- **54 entries have a DOI link.** Each was looked up in the Crossref
  registry on 21 December 2026 and resolves to the paper named.
- **2 entries** (`howard-2016` on arXiv and `kreps-2011`) have other links
  that were fetched and answered.
- **19 entries** link to hosts that could not be reached from the planning
  environment, mostly `usenix.org` and university pages. They are marked "to
  check" in the table. The site's link checker will test them in CI. If one
  fails, search for the paper's title and use the publisher's or the author's
  own copy. The link for `fidge-1988` is the least certain, because that
  paper has no official online home.

## Conventions

- Ids follow the shared rule: first author's surname, a hyphen, the year.
  One exception is `ongaro-thesis-2014`, which keeps the Raft paper
  (`ongaro-2014`) and the dissertation apart more readably than a letter
  suffix would.
- `gray-1978`, `corbett-2012` and `ongaro-2014` are each explained on two
  pages, from two different angles.
- `waldo-1994` was a technical report in 1994. Its DOI is for the 1997
  reprint in a Springer volume, which is the citable copy.
- Long author lists are cut after the first few names with "and others".

## Where each paper is explained

| Id | Year | Explained on | Link |
| --- | --- | --- | --- |
| `abadi-2012` | 2012 | [CAP and PACELC](pages/replication/cap-and-pacelc.md) | checked |
| `adve-1996` | 1996 | [Memory Models: What Another Thread Can See](pages/concurrency/memory-visibility.md) | checked |
| `akidau-2015` | 2015 | [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md) | checked |
| `armbrust-2020` | 2020 | [Databases on Object Storage](pages/frontier/object-storage.md) | checked |
| `armstrong-2003` | 2003 | [Message Passing: Actors and Channels](pages/concurrency/message-passing.md) | to check |
| `berenson-1995` | 1995 | [Transactions and Isolation Levels](pages/transactions/isolation.md) | checked |
| `birrell-1984` | 1984 | [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md) | checked |
| `bronson-2021` | 2021 | [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) | checked |
| `burckhardt-2021` | 2021 | [Durable Execution](pages/frontier/durable-execution.md) | checked |
| `burrows-2006` | 2006 | [Locks, Leases and Fencing Tokens](pages/consensus/locks-and-leases.md) | to check |
| `cahill-2008` | 2008 | [Transactions and Isolation Levels](pages/transactions/isolation.md) | checked |
| `castro-1999` | 1999 | [Byzantine Faults: When Nodes Lie](pages/consensus/byzantine-faults.md) | to check |
| `chandra-2007` | 2007 | [From One Value to a Replicated Log](pages/consensus/replicated-log.md) | checked |
| `chandy-1985` | 1985 | [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md) | checked |
| `chang-2006` | 2006 | [Partitioning: Splitting Data Across Machines](pages/scaling/partitioning.md) | to check |
| `coffman-1971` | 1971 | [Locks, Critical Sections and Deadlock](pages/concurrency/locks-and-deadlock.md) | checked |
| `corbett-2012` | 2012 | [Hybrid Clocks and TrueTime](pages/time/hybrid-clocks.md), [How Distributed SQL Databases Work](pages/transactions/distributed-sql.md) | to check |
| `dageville-2016` | 2016 | [Databases on Object Storage](pages/frontier/object-storage.md) | checked |
| `das-2002` | 2002 | [Gossip and Failure Detection](pages/scaling/gossip.md) | checked |
| `dean-2004` | 2004 | [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md) | to check |
| `dean-2013` | 2013 | [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) | checked |
| `decandia-2007` | 2007 | [Quorums and Leaderless Replication](pages/replication/quorums.md) | checked |
| `demers-1987` | 1987 | [Gossip and Failure Detection](pages/scaling/gossip.md) | checked |
| `dijkstra-1965` | 1965 | [Locks, Critical Sections and Deadlock](pages/concurrency/locks-and-deadlock.md) | checked |
| `dwork-1988` | 1988 | [Consensus: The Problem](pages/consensus/the-problem.md) | checked |
| `fidge-1988` | 1988 | [Vector Clocks and Detecting Conflicts](pages/time/vector-clocks.md) | to check |
| `fischer-1985` | 1985 | [Consensus: The Problem](pages/consensus/the-problem.md) | checked |
| `garcia-molina-1987` | 1987 | [Sagas and the Outbox Pattern](pages/transactions/sagas.md) | checked |
| `ghemawat-2003` | 2003 | [MapReduce to Stream Processing](pages/scaling/batch-and-stream.md) | checked |
| `gifford-1979` | 1979 | [Quorums and Leaderless Replication](pages/replication/quorums.md) | checked |
| `gilbert-2002` | 2002 | [CAP and PACELC](pages/replication/cap-and-pacelc.md) | checked |
| `gray-1978` | 1978 | [Partial Failure and the Unreliable Network](pages/foundations/partial-failure.md), [Two-Phase Commit](pages/transactions/two-phase-commit.md) | checked |
| `gray-2006` | 2006 | [Two-Phase Commit](pages/transactions/two-phase-commit.md) | checked |
| `helland-2007` | 2007 | [Sagas and the Outbox Pattern](pages/transactions/sagas.md) | to check |
| `herlihy-1990` | 1990 | [Consistency Models](pages/replication/consistency-models.md) | checked |
| `herlihy-1991` | 1991 | [Consensus After Raft](pages/consensus/after-raft.md) | checked |
| `hoare-1974` | 1974 | [Waiting for a Condition: Semaphores and Condition Variables](pages/concurrency/waiting-and-signalling.md) | checked |
| `hoare-1978` | 1978 | [Message Passing: Actors and Channels](pages/concurrency/message-passing.md) | checked |
| `howard-2016` | 2016 | [Consensus After Raft](pages/consensus/after-raft.md) | checked |
| `howard-2020` | 2020 | [Raft in Production](pages/consensus/raft-in-production.md) | checked |
| `huang-2022` | 2022 | [Overload, Retry Storms and Metastable Failures](pages/operations/overload.md) | to check |
| `hunt-2010` | 2010 | [Locks, Leases and Fencing Tokens](pages/consensus/locks-and-leases.md) | to check |
| `karger-1997` | 1997 | [Consistent Hashing](pages/scaling/consistent-hashing.md) | checked |
| `kleppmann-2019` | 2019 | [CRDTs: Merging Without Coordination](pages/replication/crdts.md) | checked |
| `kreps-2011` | 2011 | [The Log: Kafka and Event Streaming](pages/scaling/the-log.md) | checked |
| `kreps-2013` | 2013 | [The Log: Kafka and Event Streaming](pages/scaling/the-log.md) | to check |
| `kulkarni-2014` | 2014 | [Hybrid Clocks and TrueTime](pages/time/hybrid-clocks.md) | checked |
| `lamport-1978` | 1978 | [Lamport Clocks and Happens-Before](pages/time/lamport-clocks.md) | checked |
| `lamport-1979` | 1979 | [Memory Models: What Another Thread Can See](pages/concurrency/memory-visibility.md) | checked |
| `lamport-1982` | 1982 | [Byzantine Faults: When Nodes Lie](pages/consensus/byzantine-faults.md) | checked |
| `lamport-1998` | 1998 | [Paxos: Agreeing on One Value](pages/consensus/paxos.md) | checked |
| `lamport-2001` | 2001 | [Paxos: Agreeing on One Value](pages/consensus/paxos.md) | to check |
| `lampson-1980` | 1980 | [Waiting for a Condition: Semaphores and Condition Variables](pages/concurrency/waiting-and-signalling.md) | checked |
| `liskov-2012` | 2012 | [From One Value to a Replicated Log](pages/consensus/replicated-log.md) | to check |
| `lu-2008` | 2008 | [Threads, Interleavings and Race Conditions](pages/concurrency/threads-and-races.md) | checked |
| `mattern-1989` | 1989 | [Vector Clocks and Detecting Conflicts](pages/time/vector-clocks.md) | to check |
| `michael-1996` | 1996 | [Atomics and Compare-and-Swap: Sharing Without Locks](pages/concurrency/atomics-and-cas.md) | checked |
| `mills-1991` | 1991 | [Why You Cannot Trust the Clock](pages/time/physical-clocks.md) | checked |
| `moraru-2013` | 2013 | [Consensus After Raft](pages/consensus/after-raft.md) | checked |
| `nakamoto-2008` | 2008 | [Byzantine Faults: When Nodes Lie](pages/consensus/byzantine-faults.md) | to check |
| `newcombe-2015` | 2015 | [Testing Distributed Systems](pages/operations/testing.md) | checked |
| `ongaro-2014` | 2014 | [Raft: Electing a Leader](pages/consensus/raft-leader-election.md), [Raft: Replicating the Log Safely](pages/consensus/raft-log-replication.md) | to check |
| `ongaro-thesis-2014` | 2014 | [Raft in Production](pages/consensus/raft-in-production.md) | to check |
| `saltzer-1984` | 1984 | [Timeouts, Retries and Idempotency](pages/foundations/retries-and-idempotency.md) | checked |
| `schneider-1990` | 1990 | [From One Value to a Replicated Log](pages/consensus/replicated-log.md) | checked |
| `sewell-2010` | 2010 | [Memory Models: What Another Thread Can See](pages/concurrency/memory-visibility.md) | checked |
| `shapiro-2011` | 2011 | [CRDTs: Merging Without Coordination](pages/replication/crdts.md) | checked |
| `taft-2020` | 2020 | [How Distributed SQL Databases Work](pages/transactions/distributed-sql.md) | checked |
| `thomson-2012` | 2012 | [How Distributed SQL Databases Work](pages/transactions/distributed-sql.md) | checked |
| `vanrenesse-2004` | 2004 | [Leader and Follower Replication](pages/replication/leader-follower.md) | to check |
| `verbitski-2017` | 2017 | [Databases on Object Storage](pages/frontier/object-storage.md) | checked |
| `vogels-2009` | 2009 | [Consistency Models](pages/replication/consistency-models.md) | checked |
| `waldo-1994` | 1994 | [Why Distribute, and What It Costs](pages/foundations/why-distributed.md) | checked |
| `yuan-2014` | 2014 | [Testing Distributed Systems](pages/operations/testing.md) | to check |
| `zhou-2021` | 2021 | [Testing Distributed Systems](pages/operations/testing.md) | checked |

## Entries for `_data/papers.yml`

Paste these as they are. The `why` line is what the callout shows under the
citation, so each is written to make sense to someone who has not read the
page yet.

```yaml
abadi-2012:
  title: "Consistency Tradeoffs in Modern Distributed Database System Design: CAP is Only Part of the Story"
  authors: "Daniel Abadi"
  year: 2012
  venue: "IEEE Computer"
  url: "https://doi.org/10.1109/MC.2012.33"
  why: "Names the trade that CAP leaves out: even with no partition, you choose between latency and consistency."
  tracks: [distributed-systems]

adve-1996:
  title: "Shared Memory Consistency Models: A Tutorial"
  authors: "Adve, Gharachorloo"
  year: 1996
  venue: "IEEE Computer"
  url: "https://doi.org/10.1109/2.546611"
  why: "The clearest explanation of why processors and compilers reorder memory operations, and what each kind of reordering lets a program observe."
  tracks: [distributed-systems]

akidau-2015:
  title: "The Dataflow Model: A Practical Approach to Balancing Correctness, Latency, and Cost in Massive-Scale, Unbounded, Out-of-Order Data Processing"
  authors: "Akidau, Bradshaw, Chambers, Chernyak, Fernández-Moctezuma, Lax, McVeety, Mills, Perry, Schmidt, Whittle"
  year: 2015
  venue: "VLDB"
  url: "https://doi.org/10.14778/2824032.2824076"
  why: "Separated event time from processing time and gave stream processing its vocabulary: windows, watermarks, triggers."
  tracks: [distributed-systems]

armbrust-2020:
  title: "Delta Lake: High-Performance ACID Table Storage over Cloud Object Stores"
  authors: "Armbrust, Das, Sun, Yavuz, Zhu, Murthy, Torres, and others"
  year: 2020
  venue: "VLDB"
  url: "https://doi.org/10.14778/3415478.3415560"
  why: "Shows how a transaction log kept in the object store itself turns a pile of files into a table with ACID commits."
  tracks: [distributed-systems]

armstrong-2003:
  title: "Making Reliable Distributed Systems in the Presence of Software Errors"
  authors: "Joe Armstrong"
  year: 2003
  venue: "PhD thesis, Royal Institute of Technology, Stockholm"
  url: "https://erlang.org/download/armstrong_thesis_2003.pdf"
  why: "The thinking behind Erlang: processes that share nothing, messages only, let it crash, and supervisors that restart what fails."
  tracks: [distributed-systems]

berenson-1995:
  title: "A Critique of ANSI SQL Isolation Levels"
  authors: "Berenson, Bernstein, Gray, Melton, O'Neil, O'Neil"
  year: 1995
  venue: "SIGMOD"
  url: "https://doi.org/10.1145/223784.223785"
  why: "Showed that the SQL standard's isolation levels were ambiguous, and defined snapshot isolation and write skew."
  tracks: [distributed-systems]

birrell-1984:
  title: "Implementing Remote Procedure Calls"
  authors: "Birrell, Nelson"
  year: 1984
  venue: "ACM Transactions on Computer Systems"
  url: "https://doi.org/10.1145/2080.357392"
  why: "The design every RPC system since has copied, including an honest account of what a caller can know after a failure."
  tracks: [distributed-systems]

bronson-2021:
  title: "Metastable Failures in Distributed Systems"
  authors: "Bronson, Aghayev, Charapko, Zhu"
  year: 2021
  venue: "HotOS"
  url: "https://doi.org/10.1145/3458336.3465286"
  why: "Named the outage that outlives its trigger, and showed that retries, caches and failover are what sustain it."
  tracks: [distributed-systems]

burckhardt-2021:
  title: "Durable Functions: Semantics for Stateful Serverless"
  authors: "Burckhardt, Gillum, Justo, Kallas, McMahon, Meiklejohn"
  year: 2021
  venue: "OOPSLA"
  url: "https://doi.org/10.1145/3485510"
  why: "A precise account of how replaying a journal makes ordinary code survive crashes, and what the code must promise in return."
  tracks: [distributed-systems]

burrows-2006:
  title: "The Chubby Lock Service for Loosely-Coupled Distributed Systems"
  authors: "Mike Burrows"
  year: 2006
  venue: "OSDI"
  url: "https://www.usenix.org/legacy/event/osdi06/tech/burrows.html"
  why: "Put consensus behind a lock service so that most engineers never have to run it themselves. Introduces sequencers, the fencing token."
  tracks: [distributed-systems]

cahill-2008:
  title: "Serializable Isolation for Snapshot Databases"
  authors: "Cahill, Röhm, Fekete"
  year: 2008
  venue: "SIGMOD"
  url: "https://doi.org/10.1145/1376616.1376690"
  why: "Made snapshot isolation serializable at low cost by watching for one dangerous pattern. PostgreSQL's serializable mode is built on it."
  tracks: [distributed-systems]

castro-1999:
  title: "Practical Byzantine Fault Tolerance"
  authors: "Castro, Liskov"
  year: 1999
  venue: "OSDI"
  url: "https://pmg.csail.mit.edu/papers/osdi99.pdf"
  why: "The first Byzantine agreement protocol fast enough to use, and the ancestor of today's proof-of-stake protocols."
  tracks: [distributed-systems]

chandra-2007:
  title: "Paxos Made Live: An Engineering Perspective"
  authors: "Chandra, Griesemer, Redstone"
  year: 2007
  venue: "PODC"
  url: "https://doi.org/10.1145/1281100.1281103"
  why: "Google's account of everything the Paxos papers leave out when you build a real system: disks, snapshots, membership, testing."
  tracks: [distributed-systems]

chandy-1985:
  title: "Distributed Snapshots: Determining Global States of Distributed Systems"
  authors: "Chandy, Lamport"
  year: 1985
  venue: "ACM Transactions on Computer Systems"
  url: "https://doi.org/10.1145/214451.214456"
  why: "How to record a consistent picture of a running system without stopping it. Stream processors checkpoint this way."
  tracks: [distributed-systems]

chang-2006:
  title: "Bigtable: A Distributed Storage System for Structured Data"
  authors: "Chang, Dean, Ghemawat, Hsieh, Wallach, Burrows, Chandra, Fikes, Gruber"
  year: 2006
  venue: "OSDI"
  url: "https://www.usenix.org/legacy/event/osdi06/tech/chang.html"
  why: "Range partitioning at scale: sorted tablets that split and move on their own, with a lookup tree to find them."
  tracks: [distributed-systems]

coffman-1971:
  title: "System Deadlocks"
  authors: "Coffman, Elphick, Shoshani"
  year: 1971
  venue: "ACM Computing Surveys"
  url: "https://doi.org/10.1145/356586.356588"
  why: "Stated the four conditions that must all hold for a deadlock to happen. Every way of preventing one is still explained as breaking one of the four."
  tracks: [distributed-systems]

corbett-2012:
  title: "Spanner: Google's Globally-Distributed Database"
  authors: "Corbett, Dean, Epstein, Fikes, Frost, Furman, Ghemawat, and others"
  year: 2012
  venue: "OSDI"
  url: "https://www.usenix.org/conference/osdi12/technical-sessions/presentation/corbett"
  why: "Brought back SQL transactions at global scale by exposing clock uncertainty and waiting it out."
  tracks: [distributed-systems]

dageville-2016:
  title: "The Snowflake Elastic Data Warehouse"
  authors: "Dageville, Cruanes, Zukowski, and others"
  year: 2016
  venue: "SIGMOD"
  url: "https://doi.org/10.1145/2882903.2903741"
  why: "The clearest early case for keeping all data in object storage and treating compute as disposable."
  tracks: [distributed-systems]

das-2002:
  title: "SWIM: Scalable Weakly-consistent Infection-style Process Group Membership Protocol"
  authors: "Das, Gupta, Motivala"
  year: 2002
  venue: "DSN"
  url: "https://doi.org/10.1109/DSN.2002.1028914"
  why: "Failure detection whose cost per node stays constant as the cluster grows, by asking others to double-check before raising the alarm."
  tracks: [distributed-systems]

dean-2004:
  title: "MapReduce: Simplified Data Processing on Large Clusters"
  authors: "Dean, Ghemawat"
  year: 2004
  venue: "OSDI"
  url: "https://www.usenix.org/legacy/event/osdi04/tech/dean.html"
  why: "Two functions and a runtime that re-runs whatever fails. It made large-scale data processing ordinary."
  tracks: [distributed-systems]

dean-2013:
  title: "The Tail at Scale"
  authors: "Dean, Barroso"
  year: 2013
  venue: "Communications of the ACM"
  url: "https://doi.org/10.1145/2408776.2408794"
  why: "Explains why rare slow responses dominate once a request fans out, and the techniques that tame them."
  tracks: [distributed-systems]

decandia-2007:
  title: "Dynamo: Amazon's Highly Available Key-value Store"
  authors: "DeCandia, Hastorun, Jampani, Kakulapati, Lakshman, Pilchin, Sivasubramanian, Vosshall, Vogels"
  year: 2007
  venue: "SOSP"
  url: "https://doi.org/10.1145/1294261.1294281"
  why: "Combined consistent hashing, quorums, version vectors and gossip into one always-writable store. A whole family of databases followed."
  tracks: [distributed-systems]

demers-1987:
  title: "Epidemic Algorithms for Replicated Database Maintenance"
  authors: "Demers, Greene, Hauser, Irish, Larson, Shenker, Sturgis, Swinehart, Terry"
  year: 1987
  venue: "PODC"
  url: "https://doi.org/10.1145/41840.41841"
  why: "The origin of gossip: spread updates the way diseases spread, and borrow the mathematics of epidemics to predict how fast."
  tracks: [distributed-systems]

dijkstra-1965:
  title: "Solution of a Problem in Concurrent Programming Control"
  authors: "Edsger Dijkstra"
  year: 1965
  venue: "Communications of the ACM"
  url: "https://doi.org/10.1145/365559.365617"
  why: "One page that stated the mutual exclusion problem and solved it. The field of concurrent programming starts here."
  tracks: [distributed-systems]

dwork-1988:
  title: "Consensus in the Presence of Partial Synchrony"
  authors: "Dwork, Lynch, Stockmeyer"
  year: 1988
  venue: "Journal of the ACM"
  url: "https://doi.org/10.1145/42282.42283"
  why: "Found the realistic middle ground between a perfect network and a hopeless one. Every practical consensus protocol assumes it."
  tracks: [distributed-systems]

fidge-1988:
  title: "Timestamps in Message-Passing Systems That Preserve the Partial Ordering"
  authors: "Colin Fidge"
  year: 1988
  venue: "Australian Computer Science Conference"
  url: "https://fileadmin.cs.lth.se/cs/Personal/Amr_Ergawy/dist-algos-papers/4.pdf"
  why: "One of the two independent inventions of vector clocks: timestamps that can tell 'before' from 'concurrent'."
  tracks: [distributed-systems]

fischer-1985:
  title: "Impossibility of Distributed Consensus with One Faulty Process"
  authors: "Fischer, Lynch, Paterson"
  year: 1985
  venue: "Journal of the ACM"
  url: "https://doi.org/10.1145/3149.214121"
  why: "Proved that no protocol can guarantee agreement in a fully asynchronous system if even one machine may crash."
  tracks: [distributed-systems]

garcia-molina-1987:
  title: "Sagas"
  authors: "Garcia-Molina, Salem"
  year: 1987
  venue: "SIGMOD"
  url: "https://doi.org/10.1145/38713.38742"
  why: "Replaced one long transaction with a chain of short ones, each with an undo step. The pattern behind most microservice workflows."
  tracks: [distributed-systems]

ghemawat-2003:
  title: "The Google File System"
  authors: "Ghemawat, Gobioff, Leung"
  year: 2003
  venue: "SOSP"
  url: "https://doi.org/10.1145/945445.945450"
  why: "A file system designed on the assumption that machines fail constantly. The storage layer MapReduce stood on."
  tracks: [distributed-systems]

gifford-1979:
  title: "Weighted Voting for Replicated Data"
  authors: "David Gifford"
  year: 1979
  venue: "SOSP"
  url: "https://doi.org/10.1145/800215.806583"
  why: "The origin of read and write quorums: make every read set overlap every write set."
  tracks: [distributed-systems]

gilbert-2002:
  title: "Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services"
  authors: "Gilbert, Lynch"
  year: 2002
  venue: "ACM SIGACT News"
  url: "https://doi.org/10.1145/564585.564601"
  why: "Turned the CAP conjecture into a theorem with precise definitions and a short proof."
  tracks: [distributed-systems]

gray-1978:
  title: "Notes on Data Base Operating Systems"
  authors: "Jim Gray"
  year: 1978
  venue: "Operating Systems: An Advanced Course (Springer)"
  url: "https://doi.org/10.1007/3-540-08755-9_9"
  why: "Lecture notes that defined the transaction, described two-phase commit and posed the two generals problem."
  tracks: [distributed-systems]

gray-2006:
  title: "Consensus on Transaction Commit"
  authors: "Gray, Lamport"
  year: 2006
  venue: "ACM Transactions on Database Systems"
  url: "https://doi.org/10.1145/1132863.1132867"
  why: "Shows that two-phase commit is the zero-fault-tolerance case of a general protocol, and fixes it with Paxos."
  tracks: [distributed-systems]

helland-2007:
  title: "Life beyond Distributed Transactions: an Apostate's Opinion"
  authors: "Pat Helland"
  year: 2007
  venue: "CIDR"
  url: "https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf"
  why: "Why very large applications give up cross-machine transactions, and the entity-and-message discipline that replaces them."
  tracks: [distributed-systems]

herlihy-1990:
  title: "Linearizability: A Correctness Condition for Concurrent Objects"
  authors: "Herlihy, Wing"
  year: 1990
  venue: "ACM Transactions on Programming Languages and Systems"
  url: "https://doi.org/10.1145/78969.78972"
  why: "Defined what it means for a concurrent or replicated object to behave like a single copy."
  tracks: [distributed-systems]

herlihy-1991:
  title: "Wait-Free Synchronization"
  authors: "Maurice Herlihy"
  year: 1991
  venue: "ACM Transactions on Programming Languages and Systems"
  url: "https://doi.org/10.1145/114005.102808"
  why: "Ranked shared objects by their power to solve consensus, and showed that compare-and-swap can do anything."
  tracks: [distributed-systems]

hoare-1974:
  title: "Monitors: An Operating System Structuring Concept"
  authors: "C. A. R. Hoare"
  year: 1974
  venue: "Communications of the ACM"
  url: "https://doi.org/10.1145/355620.361161"
  why: "Packaged shared data, its lock and the conditions threads wait for into one unit. The origin of the condition variable."
  tracks: [distributed-systems]

hoare-1978:
  title: "Communicating Sequential Processes"
  authors: "C. A. R. Hoare"
  year: 1978
  venue: "Communications of the ACM"
  url: "https://doi.org/10.1145/359576.359585"
  why: "Proposed building programs from processes that share nothing and interact only by sending and receiving. Go's channels follow it closely."
  tracks: [distributed-systems]

howard-2016:
  title: "Flexible Paxos: Quorum Intersection Revisited"
  authors: "Howard, Malkhi, Spiegelman"
  year: 2016
  venue: "OPODIS"
  url: "https://arxiv.org/abs/1608.06696"
  why: "Noticed that only election quorums and commit quorums need to overlap, so commit quorums can be small."
  tracks: [distributed-systems]

howard-2020:
  title: "Paxos vs Raft: Have we reached consensus on distributed consensus?"
  authors: "Howard, Mortier"
  year: 2020
  venue: "PaPoC"
  url: "https://doi.org/10.1145/3380787.3393681"
  why: "Describes both algorithms in one vocabulary and finds that they differ mainly in how a leader is elected."
  tracks: [distributed-systems]

huang-2022:
  title: "Metastable Failures in the Wild"
  authors: "Huang, Magnusson, Muralikrishna, Estyak, Isaacs, Aghayev, Zhu, Charapko"
  year: 2022
  venue: "OSDI"
  url: "https://www.usenix.org/conference/osdi22/presentation/huang-lexiang"
  why: "A study of real outages that confirms the metastable pattern and shows retry storms are its most common engine."
  tracks: [distributed-systems]

hunt-2010:
  title: "ZooKeeper: Wait-free Coordination for Internet-scale Systems"
  authors: "Hunt, Konar, Junqueira, Reed"
  year: 2010
  venue: "USENIX ATC"
  url: "https://www.usenix.org/conference/usenix-atc-10/zookeeper-wait-free-coordination-internet-scale-systems"
  why: "A small set of primitives from which locks, elections and membership can all be built by the client."
  tracks: [distributed-systems]

karger-1997:
  title: "Consistent Hashing and Random Trees: Distributed Caching Protocols for Relieving Hot Spots on the World Wide Web"
  authors: "Karger, Lehman, Leighton, Panigrahy, Levine, Lewin"
  year: 1997
  venue: "STOC"
  url: "https://doi.org/10.1145/258533.258660"
  why: "Introduced consistent hashing: add or remove a server and only its share of the keys moves."
  tracks: [distributed-systems]

kleppmann-2019:
  title: "Local-First Software: You Own Your Data, in spite of the Cloud"
  authors: "Kleppmann, Wiggins, van Hardenberg, McGranaghan"
  year: 2019
  venue: "Onward!"
  url: "https://doi.org/10.1145/3359591.3359737"
  why: "The essay that gave local-first software its name and set out what CRDTs make possible for end users."
  tracks: [distributed-systems]

kreps-2011:
  title: "Kafka: a Distributed Messaging System for Log Processing"
  authors: "Kreps, Narkhede, Rao"
  year: 2011
  venue: "NetDB"
  url: "https://www.microsoft.com/en-us/research/wp-content/uploads/2017/09/Kafka.pdf"
  why: "The original Kafka design: an append-only file per partition, and consumers that track their own position."
  tracks: [distributed-systems]

kreps-2013:
  title: "The Log: What every software engineer should know about real-time data's unifying abstraction"
  authors: "Jay Kreps"
  year: 2013
  venue: "LinkedIn Engineering blog"
  url: "https://engineering.linkedin.com/distributed-systems/log-what-every-software-engineer-should-know-about-real-time-datas-unifying"
  why: "Connects database logs, consensus and data pipelines into one idea. The best single essay on why logs matter."
  tracks: [distributed-systems]

kulkarni-2014:
  title: "Logical Physical Clocks and Consistent Snapshots in Globally Distributed Databases"
  authors: "Kulkarni, Demirbas, Madappa, Avva, Leone"
  year: 2014
  venue: "OPODIS"
  url: "https://doi.org/10.1007/978-3-319-14472-6_2"
  why: "The hybrid logical clock: Lamport's guarantee, close to wall-clock time, in the space of one timestamp."
  tracks: [distributed-systems]

lamport-1978:
  title: "Time, Clocks, and the Ordering of Events in a Distributed System"
  authors: "Leslie Lamport"
  year: 1978
  venue: "Communications of the ACM"
  url: "https://doi.org/10.1145/359545.359563"
  why: "Defined 'happened before' without a shared clock, and introduced logical clocks and the replicated state machine."
  tracks: [distributed-systems]

lamport-1979:
  title: "How to Make a Multiprocessor Computer That Correctly Executes Multiprocess Programs"
  authors: "Leslie Lamport"
  year: 1979
  venue: "IEEE Transactions on Computers"
  url: "https://doi.org/10.1109/TC.1979.1675439"
  why: "Two pages that defined sequential consistency: the result must match some one-at-a-time order of all the operations."
  tracks: [distributed-systems]

lamport-1982:
  title: "The Byzantine Generals Problem"
  authors: "Lamport, Shostak, Pease"
  year: 1982
  venue: "ACM Transactions on Programming Languages and Systems"
  url: "https://doi.org/10.1145/357172.357176"
  why: "Proved that agreement with liars among you needs more than three times as many participants as liars."
  tracks: [distributed-systems]

lamport-1998:
  title: "The Part-Time Parliament"
  authors: "Leslie Lamport"
  year: 1998
  venue: "ACM Transactions on Computer Systems"
  url: "https://doi.org/10.1145/279227.279229"
  why: "The original Paxos paper, told as the story of a Greek parliament. Complete, and famously hard to get into."
  tracks: [distributed-systems]

lamport-2001:
  title: "Paxos Made Simple"
  authors: "Leslie Lamport"
  year: 2001
  venue: "ACM SIGACT News"
  url: "https://lamport.azurewebsites.net/pubs/paxos-simple.pdf"
  why: "Paxos again in eleven plain pages, derived from the safety requirement. The one to read."
  tracks: [distributed-systems]

lampson-1980:
  title: "Experience with Processes and Monitors in Mesa"
  authors: "Lampson, Redell"
  year: 1980
  venue: "Communications of the ACM"
  url: "https://doi.org/10.1145/358818.358824"
  why: "What happened when monitors were built into a real operating system. The source of the rule that a woken thread must check its condition again."
  tracks: [distributed-systems]

liskov-2012:
  title: "Viewstamped Replication Revisited"
  authors: "Liskov, Cowling"
  year: 2012
  venue: "MIT technical report"
  url: "https://pmg.csail.mit.edu/papers/vr-revisited.pdf"
  why: "A clean presentation of the leader-based replicated log that predates Paxos's publication and closely resembles Raft."
  tracks: [distributed-systems]

lu-2008:
  title: "Learning from Mistakes: A Comprehensive Study on Real World Concurrency Bug Characteristics"
  authors: "Lu, Park, Seo, Zhou"
  year: 2008
  venue: "ASPLOS"
  url: "https://doi.org/10.1145/1346281.1346323"
  why: "A study of 105 real concurrency bugs in four large programs. Most fell into two simple patterns, and most needed only two threads to trigger."
  tracks: [distributed-systems]

mattern-1989:
  title: "Virtual Time and Global States of Distributed Systems"
  authors: "Friedemann Mattern"
  year: 1989
  venue: "Workshop on Parallel and Distributed Algorithms"
  url: "https://www.vs.inf.ethz.ch/publ/papers/VirtTimeGlobStates.pdf"
  why: "The other independent invention of vector clocks, with the clearest explanation of why they capture causality exactly."
  tracks: [distributed-systems]

michael-1996:
  title: "Simple, Fast, and Practical Non-Blocking and Blocking Concurrent Queue Algorithms"
  authors: "Michael, Scott"
  year: 1996
  venue: "PODC"
  url: "https://doi.org/10.1145/248052.248106"
  why: "A queue that many threads can use with no lock, built from compare-and-swap. The design behind Java's ConcurrentLinkedQueue."
  tracks: [distributed-systems]

mills-1991:
  title: "Internet Time Synchronization: The Network Time Protocol"
  authors: "David Mills"
  year: 1991
  venue: "IEEE Transactions on Communications"
  url: "https://doi.org/10.1109/26.103043"
  why: "How NTP estimates a clock's offset over an unreliable network, and why its accuracy has a floor."
  tracks: [distributed-systems]

moraru-2013:
  title: "There Is More Consensus in Egalitarian Parliaments"
  authors: "Moraru, Andersen, Kaminsky"
  year: 2013
  venue: "SOSP"
  url: "https://doi.org/10.1145/2517349.2517350"
  why: "EPaxos: consensus with no leader, where any replica can commit commands that do not conflict."
  tracks: [distributed-systems]

nakamoto-2008:
  title: "Bitcoin: A Peer-to-Peer Electronic Cash System"
  authors: "Satoshi Nakamoto"
  year: 2008
  venue: "Self-published"
  url: "https://bitcoin.org/bitcoin.pdf"
  why: "Agreement among strangers who can create identities freely, by making votes cost electricity."
  tracks: [distributed-systems]

newcombe-2015:
  title: "How Amazon Web Services Uses Formal Methods"
  authors: "Newcombe, Rath, Zhang, Munteanu, Brooker, Deardeuff"
  year: 2015
  venue: "Communications of the ACM"
  url: "https://doi.org/10.1145/2699417"
  why: "Working engineers explain how model checking found design bugs in production systems that testing could not."
  tracks: [distributed-systems]

ongaro-2014:
  title: "In Search of an Understandable Consensus Algorithm"
  authors: "Ongaro, Ousterhout"
  year: 2014
  venue: "USENIX ATC"
  url: "https://raft.github.io/raft.pdf"
  why: "Raft: consensus designed to be understood, and the algorithm inside etcd, Consul, CockroachDB and Kafka's KRaft."
  tracks: [distributed-systems]

ongaro-thesis-2014:
  title: "Consensus: Bridging Theory and Practice"
  authors: "Diego Ongaro"
  year: 2014
  venue: "PhD dissertation, Stanford University"
  url: "https://web.stanford.edu/~ouster/cgi-bin/papers/OngaroPhD.pdf"
  why: "The long version of Raft, covering what production needs: membership changes, snapshots, linearizable reads, pre-vote."
  tracks: [distributed-systems]

saltzer-1984:
  title: "End-to-End Arguments in System Design"
  authors: "Saltzer, Reed, Clark"
  year: 1984
  venue: "ACM Transactions on Computer Systems"
  url: "https://doi.org/10.1145/357401.357402"
  why: "Argues that only the two ends of a conversation can guarantee correctness, so lower layers should not try."
  tracks: [distributed-systems]

schneider-1990:
  title: "Implementing Fault-Tolerant Services Using the State Machine Approach: A Tutorial"
  authors: "Fred Schneider"
  year: 1990
  venue: "ACM Computing Surveys"
  url: "https://doi.org/10.1145/98163.98167"
  why: "The standard statement of state machine replication: same commands, same order, same result."
  tracks: [distributed-systems]

sewell-2010:
  title: "x86-TSO: A Rigorous and Usable Programmer's Model for x86 Multiprocessors"
  authors: "Sewell, Sarkar, Owens, Zappa Nardelli, Myreen"
  year: 2010
  venue: "Communications of the ACM"
  url: "https://doi.org/10.1145/1785414.1785443"
  why: "A small, precise model of what x86 processors really do with memory: every core has a store buffer, and that explains the surprises."
  tracks: [distributed-systems]

shapiro-2011:
  title: "Conflict-free Replicated Data Types"
  authors: "Shapiro, Preguiça, Baquero, Zawirski"
  year: 2011
  venue: "SSS"
  url: "https://doi.org/10.1007/978-3-642-24550-3_29"
  why: "Gave CRDTs their name and their theory: data types whose merges always converge."
  tracks: [distributed-systems]

taft-2020:
  title: "CockroachDB: The Resilient Geo-Distributed SQL Database"
  authors: "Taft, Sharif, Matei, VanBenschoten, and others"
  year: 2020
  venue: "SIGMOD"
  url: "https://doi.org/10.1145/3318464.3386134"
  why: "The most approachable description of a Spanner-style database built without special clocks."
  tracks: [distributed-systems]

thomson-2012:
  title: "Calvin: Fast Distributed Transactions for Partitioned Database Systems"
  authors: "Thomson, Diamond, Weng, Ren, Shao, Abadi"
  year: 2012
  venue: "SIGMOD"
  url: "https://doi.org/10.1145/2213836.2213838"
  why: "Agree on the order of transactions before running them, and distributed commit becomes unnecessary."
  tracks: [distributed-systems]

vanrenesse-2004:
  title: "Chain Replication for Supporting High Throughput and Availability"
  authors: "van Renesse, Schneider"
  year: 2004
  venue: "OSDI"
  url: "https://www.usenix.org/legacy/event/osdi04/tech/renesse.html"
  why: "Arranges replicas in a line so that strong consistency comes from the shape of the system."
  tracks: [distributed-systems]

verbitski-2017:
  title: "Amazon Aurora: Design Considerations for High Throughput Cloud-Native Relational Databases"
  authors: "Verbitski, Gupta, Saha, and others"
  year: 2017
  venue: "SIGMOD"
  url: "https://doi.org/10.1145/3035918.3056101"
  why: "Took a relational database apart for the cloud: ship only the log, and let a storage service do the rest."
  tracks: [distributed-systems]

vogels-2009:
  title: "Eventually Consistent"
  authors: "Werner Vogels"
  year: 2009
  venue: "Communications of the ACM"
  url: "https://doi.org/10.1145/1435417.1435432"
  why: "A practitioner's guide to weak consistency and the session guarantees that make it usable."
  tracks: [distributed-systems]

waldo-1994:
  title: "A Note on Distributed Computing"
  authors: "Waldo, Wyant, Wollrath, Kendall"
  year: 1994
  venue: "Sun Microsystems Laboratories technical report"
  url: "https://doi.org/10.1007/3-540-62852-5_6"
  why: "Explains why a remote call can never be made to look like a local one, and what goes wrong when you pretend."
  tracks: [distributed-systems]

yuan-2014:
  title: "Simple Testing Can Prevent Most Critical Failures: An Analysis of Production Failures in Distributed Data-Intensive Systems"
  authors: "Yuan, Luo, Zhuang, Rodrigues, Zhao, Zhang, Jain, Stumm"
  year: 2014
  venue: "OSDI"
  url: "https://www.usenix.org/conference/osdi14/technical-sessions/presentation/yuan"
  why: "Found that most catastrophic failures come from error-handling code that nobody tested."
  tracks: [distributed-systems]

zhou-2021:
  title: "FoundationDB: A Distributed Unbundled Transactional Key Value Store"
  authors: "Zhou, Xu, Shraer, and others"
  year: 2021
  venue: "SIGMOD"
  url: "https://doi.org/10.1145/3448016.3457559"
  why: "A database built inside a deterministic simulator from its first day, and the case for testing that way."
  tracks: [distributed-systems]
```

## The reading-list page

`/distributed-systems/papers/` uses the shared `paper-list.html` include with
`track="distributed-systems"`. Its front matter and introduction are in
[sections.md](sections.md).

The closing page of the track names ten to read properly, in this order:
`lamport-1978`, `decandia-2007`, `ongaro-2014`, `lamport-2001`,
`corbett-2012`, `kreps-2011`, `dean-2004`, `fischer-1985`, `huang-2022` and
`taft-2020`. If `paper-list.html` supports a highlighted subset, mark these.
