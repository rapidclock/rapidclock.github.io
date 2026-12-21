---
title: Leader and Follower Replication
description: Keep copies of your data on several machines by sending every change through one leader. Covers synchronous and asynchronous replication, replication lag, failover, and the ways failover goes wrong.
kind: concept
level: Beginner
time: 19 min
prereqs:
  - /distributed-systems/foundations/retries-and-idempotency/
next:
  - /distributed-systems/replication/consistency-models/
  - /distributed-systems/scaling/partitioning/
papers:
  - vanrenesse-2004
---

## The problem

Your database lives on one server. If its disk dies, the data is gone. If it reboots, the application is down. If reads pile up, there is nowhere to send them.

The cure is to keep the same data on several machines. Each copy, and the machine that holds it, is called a **replica**. Copying data that never changes is easy. The whole difficulty of **replication** is keeping the copies the same while the data keeps changing and machines keep failing.

## Building the idea

### Step 1: One writer, many copies

Pick one machine to be the **leader**. All writes go to it. The leader records each change in an ordered **log** and sends that log to the other machines, the **followers**. Each follower applies the same changes in the same order.

Same starting point, same changes, same order: the copies end up identical. Reads can go to any copy.

### Step 2: When do you tell the client "done"?

- **Synchronous.** The leader waits until followers confirm they have the change, then answers. Nothing acknowledged is ever lost. But writes are as slow as the slowest follower, and one dead follower blocks every write.
- **Asynchronous.** The leader answers at once and ships the change in the background. Fast, and unaffected by slow followers. But if the leader dies, recent writes that were acknowledged may exist nowhere else.
- **Semi-synchronous.** Wait for one follower, not all. One other copy is always current. This is the common middle ground.

### Step 3: Followers lag, and readers notice

With asynchronous shipping, a follower is always slightly behind. Usually by milliseconds. Under load, by seconds or minutes. Reading from followers then produces oddities:

- **You don't see your own write.** You post a comment, the page reloads from a follower, and the comment is missing.
- **Time goes backwards.** One read hits an up-to-date follower and the next hits a lagging one. A comment appears, then disappears.

Common fixes: read your own recent changes from the leader, pin a user to one follower, or have the client remember the log position of its last write and wait for a follower to reach it.

### Step 4: The leader dies

**Failover** has three parts:

1. **Detect.** Followers stop hearing from the leader for some timeout.
2. **Promote.** Choose the follower with the most complete log as the new leader.
3. **Redirect.** Tell clients and the other followers where the leader now is.

### Step 5: How failover goes wrong

- **Lost writes.** With asynchronous replication, the new leader may be missing the old leader's last writes. Clients were told those writes succeeded.
- **Split brain.** The old leader was not dead, only slow or cut off. It comes back still believing it is the leader. Now two machines accept writes and the copies diverge.
- **False alarms.** A timeout is a guess. A short one triggers failovers during every network hiccup. A long one means long outages.

Look closely at split brain. It happens because two machines each decided, on their own, who the leader is. The machines need to **agree**. Getting a group of machines to agree on one fact, despite failures, is called [consensus](/distributed-systems/consensus/the-problem/), and it has a stage of this track to itself.

### Step 6: A variation worth knowing

**Chain replication** arranges the copies in a line. Writes enter at the head and pass down the chain. Reads are served by the tail, which only ever holds changes every node has seen. It gives strong consistency with simple logic, at the cost of write latency that grows with the chain.

## What people get wrong

- **"Ok" means the data is safe.** It means whatever the replication mode says it means. With asynchronous shipping, "ok" is a statement about one machine's disk.
- **"Replication is a backup."** A replica faithfully copies everything, including the `DELETE` someone ran by mistake, within milliseconds. Backups protect against bad changes. Replicas protect against dead machines.
- **"Read replicas are free capacity."** They move reads off the leader and hand the application stale data. Every read sent to a follower is a decision about how out of date an answer may be.
- **"Synchronous replication is the safe setting."** Waiting for *all* followers makes every write depend on every machine, so the system is less available than a single server. Waiting for one, or for a majority, is the setting people actually run.
- **"Failover is automatic, so it is solved."** Automatic failover acts on a timeout, and a timeout cannot tell dead from slow. Without agreement on who leads and a way to shut out the old leader, automation only makes split brain happen faster.
- **"The new leader has everything the old one had."** It has everything the old one *shipped*. The difference is exactly the acknowledged writes that asynchronous replication loses.

## Try it yourself

{% include viz.html type="replication" %}

A leader and two followers, each showing its log. A client sends numbered writes.

1. In **asynchronous** mode, send a few writes and watch the followers trail behind. Use the **lag** slider.
2. Read from a lagging follower right after a write. That is the missing-comment bug.
3. Press **Crash leader** while a follower is behind. See which acknowledged writes are gone after promotion.
4. Switch to **semi-synchronous** and repeat. Nothing acknowledged is lost.
5. Press **Revive old leader** without telling it about the failover. Two leaders, two histories.

## Build it by hand

You will build a leader with two followers as three Python lists, write five entries, kill the leader, and count which acknowledged writes survive. One parameter, how many followers the leader waits for, decides everything.

### Build 1: Three logs

A replica's state here is only its log, the ordered list of writes it has stored. The leader has one and each follower has one.

```python
def scenario(wait_for: int) -> None:
    """wait_for is how many followers must confirm before the client hears ok."""
    leader: list[str] = []
    followers: dict[str, list[str]] = {"n2": [], "n3": []}
    lag = {"n2": 2, "n3": 3}  # how many entries each follower trails by when not waited for
    acknowledged: list[str] = []
```

`lag` says how many entries each follower trails by when the leader does not wait for it. `acknowledged` records every write the client was told had succeeded. That list is the promise we will hold the system to.

### Build 2: Write and replicate

For each write, the leader appends to its own log, then each follower copies the leader's log up to wherever its lag allows. Only then is the client told "ok".

```python
    for i in range(1, 6):
        entry = f"w{i}"
        leader.append(entry)
        for rank, (name, log) in enumerate(followers.items()):
            behind = 0 if rank < wait_for else lag[name]
            log[:] = leader[: max(0, len(leader) - behind)]
        acknowledged.append(entry)  # the client is told ok
```

The decision is in one line: `behind = 0 if rank < wait_for else lag[name]`. The first `wait_for` followers are **synchronous**: the leader waits for them, so they have everything. The rest are **asynchronous**: they catch up when they can. With `wait_for=0` nobody is waited for.

`log[:] = ...` replaces the contents of the follower's list in place, which stands in for the follower receiving and storing entries.

### Build 3: Fail over

The leader dies. Promote the follower with the longest log, then compare what the client was promised with what the new leader actually has.

```python
    # The leader's disk dies here. Promote the follower with the longest log.
    new_leader = max(followers, key=lambda name: len(followers[name]))
    lost = [w for w in acknowledged if w not in followers[new_leader]]
    mode = "asynchronous" if wait_for == 0 else f"wait for {wait_for} follower"
    print(f"{mode:20} new leader {new_leader} has {followers[new_leader]}, lost {lost}")
```

`lost` is the bug report: writes that were acknowledged and are now gone.

### Build 4: Run both modes

```python
scenario(wait_for=0)
scenario(wait_for=1)
```

With no waiting, the best follower was two entries behind, so two acknowledged writes vanish. Waiting for one follower costs latency on every write and loses nothing.

### Check it

- `wait_for=0` must lose `w4` and `w5`. `wait_for=1` must lose nothing.
- Break it on purpose: promote the follower with the *shortest* log. More writes are lost, and even `wait_for=1` now loses data. Choosing which follower to promote is part of the protocol, not an operational detail.

### Take it further

1. Give each replica a class with `append`, `replicate_to` and a `position`, and have followers pull from the leader by position, the way real replication streams work.
2. Add reads from followers. Write, then immediately read from the most lagged follower, and build "read your writes" (a client always sees its own earlier writes) by having the client remember the position of its last write and refusing any replica that is behind it.
3. Bring the old leader back still believing it leads, and let it accept a write. You now have two histories. Add an **epoch** number that increases on every promotion and make followers reject entries from an older epoch. You have just built a fencing token, which the [locks page](/distributed-systems/consensus/locks-and-leases/) covers.

## In code

Five writes are acknowledged to the client, then the leader's disk dies and the most up-to-date follower is promoted.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
leader, on write(change):
    append change to my log
    send change to every follower
    wait for `wait_for` followers to confirm     (0 = asynchronous)
    reply "ok" to the client

failover:
    new leader = follower with the longest log
    lost = acknowledged writes missing from its log
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
def scenario(wait_for: int) -> None:
    """wait_for is how many followers must confirm before the client hears ok."""
    leader: list[str] = []
    followers: dict[str, list[str]] = {"n2": [], "n3": []}
    lag = {"n2": 2, "n3": 3}  # how many entries each follower trails by when not waited for
    acknowledged: list[str] = []

    for i in range(1, 6):
        entry = f"w{i}"
        leader.append(entry)
        for rank, (name, log) in enumerate(followers.items()):
            behind = 0 if rank < wait_for else lag[name]
            log[:] = leader[: max(0, len(leader) - behind)]
        acknowledged.append(entry)  # the client is told ok

    # The leader's disk dies here. Promote the follower with the longest log.
    new_leader = max(followers, key=lambda name: len(followers[name]))
    lost = [w for w in acknowledged if w not in followers[new_leader]]
    mode = "asynchronous" if wait_for == 0 else f"wait for {wait_for} follower"
    print(f"{mode:20} new leader {new_leader} has {followers[new_leader]}, lost {lost}")


if __name__ == "__main__":
    scenario(wait_for=0)
    scenario(wait_for=1)
```

</div>
</div>

Output:

```text
asynchronous         new leader n2 has ['w1', 'w2', 'w3'], lost ['w4', 'w5']
wait for 1 follower  new leader n2 has ['w1', 'w2', 'w3', 'w4', 'w5'], lost []
```

## Where it shows up

- **PostgreSQL** streams its write-ahead log to standbys, asynchronously by default and synchronously on request.
- **MySQL**, **MongoDB** replica sets and **Redis** all use one writer with followers.
- **Kafka** gives every partition a leader and a set of in-sync replicas. See [the log](/distributed-systems/scaling/the-log/).
- **Chain replication** and its descendants run inside Microsoft Azure Storage and several other large stores.

## The paper

Leader and follower replication grew out of practice in the 1970s and has no single founding paper. This one is the clearest short paper in the family.

{% include paper.html id="vanrenesse-2004" %}

## Limits

- **One writer.** Every write goes through one machine, so write throughput does not grow by adding followers. To scale writes you [partition](/distributed-systems/scaling/partitioning/).
- **Asynchronous replication can lose acknowledged data.** This is a property, not a bug, and it surprises people at the worst moment.
- **Failover is the dangerous part.** In October 2018, GitHub's automatic failover promoted a database in another region after a 43-second network fault. The old and new leaders each held writes the other lacked. Untangling them took more than 24 hours.
- **Automatic failover needs agreement.** Without [consensus](/distributed-systems/consensus/the-problem/) on who the leader is, two leaders are always possible. Some teams keep failover manual for that reason.

## Check yourself

<details class="check">
<summary>With asynchronous replication, a client gets "ok" for a write and the leader crashes one millisecond later. Is the write safe?</summary>
<p>Not necessarily. "Ok" only meant the leader had it. If no follower received it before the crash, the promoted follower's log does not contain it, and the write is gone despite being acknowledged.</p>
</details>

<details class="check">
<summary>A user updates their profile and immediately sees the old one. Nothing was lost. What happened, and name one fix.</summary>
<p>The read went to a follower that had not yet applied the write. Fixes: read a user's own recent changes from the leader, or have the client pass the log position of its write so the follower can wait until it has caught up.</p>
</details>

<details class="check">
<summary>Why does making the failure timeout shorter not solve split brain?</summary>
<p>Split brain comes from the old leader being alive but unreachable, which no timeout can distinguish from dead. A shorter timeout makes that mistake more often. The fix is agreement on who leads, plus a way to reject the old leader's writes.</p>
</details>

<details class="check">
<summary>A leader acknowledges 2,000 writes a second and ships them asynchronously. A follower is 150 ms behind when the leader's disk dies. Roughly how many acknowledged writes are lost on failover, and what setting would have made that zero?</summary>
<p>About 2,000 × 0.15 = 300 writes that clients were told had succeeded. Waiting for one follower before acknowledging (semi-synchronous) would have made it zero, provided that follower is the one promoted, at the price of adding one network round trip to every write.</p>
</details>

<details class="check">
<summary>A leader waits for all four of its followers before acknowledging. Each machine is up 99.9% of the time. Roughly how often can the system accept writes, compared with a single server?</summary>
<p>All five machines must be up: 0.999 to the fifth power is about 0.995. That is roughly 44 hours of write unavailability a year against about 9 for one server. Fully synchronous replication made durability better and availability worse.</p>
</details>
