---
title: Locks, Leases and Fencing Tokens
description: How to make sure only one machine does a job at a time, why a lock with a timeout is not enough, and the token check that makes it safe. Also what Chubby, ZooKeeper and etcd are for.
kind: concept
level: Intermediate
time: 20 min
prereqs:
  - /distributed-systems/consensus/the-problem/
  - /distributed-systems/concurrency/locks-and-deadlock/
next:
  - /distributed-systems/consensus/byzantine-faults/
  - /distributed-systems/frontier/object-storage/
papers:
  - burrows-2006
  - hunt-2010
---

## The problem

A nightly job rebuilds a report file in shared storage. You run the job on two machines so that one can fail. Now you must make sure only one of them writes the file, or they will overwrite each other's work halfway through.

On one machine you would [take a lock](/distributed-systems/concurrency/locks-and-deadlock/). Across machines, a lock runs into every difficulty from the foundations stage. This page builds a distributed lock, breaks it twice and repairs it.

## Building the idea

### Step 1: Put the lock in a consensus-backed service

The lock's state, who holds it, lives in a small store replicated with [Raft](/distributed-systems/consensus/raft-log-replication/) or [Paxos](/distributed-systems/consensus/paxos/). That gives one agreed answer to "who holds the lock?", and the answer survives the failure of any single machine.

### Step 2: A lock holder can die

Client 1 takes the lock and crashes. On one machine, the crash would end the whole process. Here, client 2 waits forever for a release that will never come.

So the lock gets an expiry time. A lock with an expiry is a **lease**. The holder keeps it by renewing before it runs out. If the holder dies, the lease expires and someone else can take it.

### Step 3: A lock holder can pause

This is the subtle failure.

```text
client 1: takes the lease ... [paused 15 s by the garbage collector] ... writes the file
client 2:                       lease expired, takes it, writes the file
```

Client 1 was not dead. It was [paused](/distributed-systems/foundations/partial-failure/). The lease ran out, client 2 legitimately took it and started writing. Then client 1 woke up, still believing it held the lease, and wrote too.

Could client 1 check the lease right before writing? No. The pause can fall between the check and the write. **No check made by the client can close this gap**, because the client cannot know it was paused.

### Step 4: Fencing tokens

Stop trusting the client's belief. Make the storage decide.

Each time the lock service grants the lease, it hands out a number that only goes up: 33, then 34, then 35. This is the **fencing token**. The client sends the token with every write. The storage remembers the highest token it has seen and **rejects any write carrying a lower one**.

```text
client 1: gets token 33 ... [paused] ................. write(token 33) -> REJECTED
client 2:                    gets token 34, write(token 34) -> ok
```

Client 1's late write is harmless. The token is the same idea as a [term in Raft](/distributed-systems/consensus/raft-leader-election/) or a ballot in Paxos: a counter that lets everyone recognise and refuse the past.

### Step 5: Two reasons to take a lock

- **For efficiency.** To avoid doing the same work twice. If the lock occasionally fails, you waste some compute. A lease alone is fine.
- **For correctness.** To stop data being corrupted. If the lock fails once, you have a real problem. You need fencing, checked by the resource being protected.

Be clear which one you have. Most trouble comes from using an efficiency-grade lock for a correctness job.

### Step 6: The same building blocks do other jobs

A consensus-backed store with expiring keys, increasing version numbers and change notifications covers a family of needs:

- **Leader election.** Whoever holds the lease is the leader. The lease's version number is its fencing token.
- **Configuration.** Every reader sees the same settings, in the same order.
- **Service discovery.** A server registers itself with a lease. If it dies, the registration disappears.
- **Membership.** The current list of live nodes, agreed by everyone.

These are **coordination services**: Chubby inside Google, ZooKeeper, etcd and Consul everywhere else. They exist so that applications can borrow consensus without implementing it.

## What people get wrong

- **"I hold the lock" is a fact.** It is a belief about the past. The moment the lock service answered, the information started ageing, and a pause can make it arbitrarily old before you act on it.
- **"A long enough lease fixes pauses."** It makes the bad case rarer and recovery slower. A 30-second lease means 30 seconds of nothing after every real crash, and a 31-second pause still breaks it.
- **"Check the lease, then write."** The pause can fall between the check and the write. Only the resource being written can refuse a late write, which is what the fencing token lets it do.
- **"Fencing lives in the lock service."** The lock service only issues the number. The check must be made by the storage, the database or the API being protected. If that resource cannot compare tokens, you do not have a correctness-grade lock.
- **"A lock in a fast cache with a timeout is a distributed lock."** For efficiency, yes. For correctness it has no token the resource can check, and often no consensus behind it, so a failover can hand the same lock to two clients.
- **"Locks are for mutual exclusion only."** The same lease-and-version machinery is how clusters elect leaders, publish configuration and track which servers are alive.

## Try it yourself

{% include viz.html type="fencing" %}

A lock service, two clients and a storage server on a shared timeline.

1. With **fencing off**, press **Pause client 1** after it takes the lease. Let the lease expire, let client 2 write, then resume client 1. Two writers.
2. Turn **fencing on** and repeat. Watch storage compare tokens and reject the late write.
3. Shorten the lease and see how easy the failure is to trigger. Lengthen it and see how long a crashed holder blocks everyone.
4. Try to fix the problem with **Check lease before write** and no fencing. Place the pause after the check.

## Build it by hand

You will build a lock service that hands out leases, a storage server, and a client that pauses at the worst moment. Then you will add one integer and one comparison that make the pause harmless.

### Build 1: A lock that expires

A **lease** is a lock with an expiry time, so that a crashed holder cannot block everyone forever. The service remembers who holds it and until when.

```python
class LockService:
    def __init__(self, lease_length: int) -> None:
        self.lease_length = lease_length
        self.holder: str | None = None
        self.expires = 0
        self.token = 0
```

`now` will be passed in by the caller instead of read from a real clock, so the test can place events at exact times.

### Build 2: Grant the lease, and number the grant

```python
    def acquire(self, client: str, now: int) -> int | None:
        if self.holder is not None and now < self.expires:
            return None  # someone holds a live lease
        self.holder, self.expires = client, now + self.lease_length
        self.token += 1  # a new, higher token for every grant
        return self.token
```

If a live lease exists, the caller is turned away. Otherwise the caller gets the lease, and `token` goes up by one. That counter is the **fencing token**: a number that is higher for every grant, so a later holder always has a larger one than an earlier holder. Adding it costs one line. In a real service this state lives in a consensus system, so the counter can never go backwards or be handed out twice.

### Build 3: A storage server that can check

The lock service cannot stop a client that wrongly believes it still holds the lease. Only the thing being protected can do that.

```python
class Storage:
    def __init__(self, fenced: bool) -> None:
        self.fenced = fenced
        self.highest_token = 0
        self.content = ""

    def write(self, client: str, data: str, token: int) -> str:
        if self.fenced and token < self.highest_token:
            return f"{client} write REJECTED (token {token} < {self.highest_token})"
        self.highest_token = max(self.highest_token, token)
        self.content = data
        return f"{client} write accepted (token {token})"
```

The storage server remembers the highest token it has seen. With fencing on, a write carrying a lower token is rejected: it comes from a holder that has since been replaced. `fenced` is a switch so that you can run the same scenario both ways.

### Build 4: The pause

```python
def run(fenced: bool) -> None:
    locks, storage = LockService(lease_length=10), Storage(fenced)
    token_1 = locks.acquire("client-1", now=0)
    # client-1 is paused by its garbage collector from t=1 to t=15
    token_2 = locks.acquire("client-2", now=11)  # the lease expired at t=10
    assert token_1 is not None and token_2 is not None
    print("  t=12", storage.write("client-2", "report, complete", token_2))
    print("  t=15", storage.write("client-1", "report, half written", token_1))
    print("  file now contains:", repr(storage.content))
```

`client-1` takes the lease at time 0 and gets token 1. Then it stops, as a process does when the garbage collector (the part of a language runtime that pauses the program to reclaim memory) runs, or when its virtual machine is frozen. The lease expires at 10. `client-2` takes it at 11 with token 2 and writes. At 15 `client-1` wakes up with no idea that time has passed, and writes.

```python
print("without fencing:")
run(fenced=False)
print("with fencing:")
run(fenced=True)
```

### Check it

- Without fencing, the file ends as "report, half written": the stale writer went last and won.
- With fencing, the second write is rejected with "token 1 < 2" and the file keeps "report, complete".
- Break it on purpose: have `client-1` check `now < expires` just before writing, and remove fencing. Place the pause between the check and the write. The check passes and the write is still late. No check made by the client can close this gap, because the client can always pause after the check.

### Take it further

1. Add `release(client, token)` and `renew(client, token, now)`. Both must check that the caller is the current holder with the current token.
2. Make `Storage.write` atomic with the token check when several writes arrive at once. Use the [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/) idea: "write only if highest_token is still what I read".
3. Build leader election on top: three nodes loop trying to acquire the lease, and the holder renews it. Kill the leader and measure how long the cluster has no leader, as a function of lease length.
4. Protect something that cannot check tokens, such as an email being sent. Work out why you cannot, and what you would do in its place. (An idempotency key in the request is one answer.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
lock service:
    acquire(client):
        if a lease is held and not expired: refuse
        token = token + 1
        holder = client; expiry = now + lease length
        return token

storage:
    write(data, token):
        if token < highest token seen: reject
        highest token seen = token
        store data
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
class LockService:
    def __init__(self, lease_length: int) -> None:
        self.lease_length = lease_length
        self.holder: str | None = None
        self.expires = 0
        self.token = 0

    def acquire(self, client: str, now: int) -> int | None:
        if self.holder is not None and now < self.expires:
            return None  # someone holds a live lease
        self.holder, self.expires = client, now + self.lease_length
        self.token += 1  # a new, higher token for every grant
        return self.token


class Storage:
    def __init__(self, fenced: bool) -> None:
        self.fenced = fenced
        self.highest_token = 0
        self.content = ""

    def write(self, client: str, data: str, token: int) -> str:
        if self.fenced and token < self.highest_token:
            return f"{client} write REJECTED (token {token} < {self.highest_token})"
        self.highest_token = max(self.highest_token, token)
        self.content = data
        return f"{client} write accepted (token {token})"


def run(fenced: bool) -> None:
    locks, storage = LockService(lease_length=10), Storage(fenced)
    token_1 = locks.acquire("client-1", now=0)
    # client-1 is paused by its garbage collector from t=1 to t=15
    token_2 = locks.acquire("client-2", now=11)  # the lease expired at t=10
    assert token_1 is not None and token_2 is not None
    print("  t=12", storage.write("client-2", "report, complete", token_2))
    print("  t=15", storage.write("client-1", "report, half written", token_1))
    print("  file now contains:", repr(storage.content))


if __name__ == "__main__":
    print("without fencing:")
    run(fenced=False)
    print("with fencing:")
    run(fenced=True)
```

</div>
</div>

Output:

```text
without fencing:
  t=12 client-2 write accepted (token 2)
  t=15 client-1 write accepted (token 1)
  file now contains: 'report, half written'
with fencing:
  t=12 client-2 write accepted (token 2)
  t=15 client-1 write REJECTED (token 1 < 2)
  file now contains: 'report, complete'
```

## Where it shows up

- **Kubernetes** controllers elect a leader by holding a `Lease` object in etcd.
- **etcd** gives every key a revision number that only increases, which serves as a fencing token, and offers compare-and-swap transactions.
- **Apache Kafka** stamps controller requests with an epoch so that brokers ignore a deposed controller.
- **HDFS** high availability uses ZooKeeper to choose the active NameNode and fences the old one before the new one starts.
- **Object stores.** A conditional write, "replace this object only if it is unchanged", is fencing built into storage. See [databases on object storage](/distributed-systems/frontier/object-storage/).

## The papers

{% include paper.html id="burrows-2006" %}

{% include paper.html id="hunt-2010" %}

Martin Kleppmann's 2016 article "How to do distributed locking" is the standard explanation of fencing tokens and of why a lock built on Redis timeouts alone is not safe for correctness. It is the source of the diagram this page's visual is based on.

## Limits

- **The resource must cooperate.** Fencing works only if the thing being protected checks tokens. If it cannot, such as a third-party API or a printer, you have an efficiency lock, whatever the lock service promises.
- **"Exactly one leader at this instant" is not achievable.** You can guarantee that an old leader's actions are rejected. You cannot guarantee that the old leader knows it is old.
- **Lease length is a trade.** Short leases recover quickly from crashes and expire during ordinary pauses. Long leases are stable and leave the system leaderless for longer after a crash.
- **Coordination services are for small data.** They hold kilobytes of metadata and handle thousands of writes a second, not millions. Keep application data elsewhere.
- **Clock assumptions hide in leases.** The holder and the service must roughly agree on how fast time passes. A lock that relies on timing alone, with no fencing, is only as safe as the clocks.

## Check yourself

<details class="check">
<summary>A client checks "do I still hold the lease?" immediately before each write, and uses no fencing token. Why can two clients still write at once?</summary>
<p>The client can be paused after the check and before the write. During the pause the lease expires and another client takes it. When the first client resumes it performs the write it had already decided on, with no way to know time has passed.</p>
</details>

<details class="check">
<summary>Storage has seen token 34. Writes arrive with tokens 33, 34 and 35. Which are accepted?</summary>
<p>33 is rejected as older than the highest seen. 34 is accepted: it is the current holder. 35 is accepted and becomes the new highest, after which 34 would be rejected.</p>
</details>

<details class="check">
<summary>You use a lease so that only one worker sends the daily summary email. Is fencing needed?</summary>
<p>It would be needed for correctness, but an email server cannot check tokens. So this is an efficiency lock: occasionally two emails may go out. If that is unacceptable, make the send idempotent with a key such as the date, which the mail system, or a table of sent messages of your own, can use to drop the duplicate.</p>
</details>

<details class="check">
<summary>A lease lasts 10 seconds and the holder renews every 3. The holder's process freezes for 12 seconds straight after a renewal. Walk through what the lock service, a second client and the storage each see, with fencing in place.</summary>
<p>The lock service sees no renewal for 10 seconds and expires the lease. The second client takes it and receives the next token, say 8 where the first had 7, and writes with 8. The storage records 8 as the highest seen. At 12 seconds the first client wakes and writes with token 7. The storage rejects it. The first client learns from the rejection that it lost the lease.</p>
</details>

<details class="check">
<summary>Why must fencing tokens only ever increase, even across restarts of the lock service?</summary>
<p>The storage's whole test is "reject anything lower than the highest I have seen". If a restarted lock service began again at 1, every new and legitimate holder would be rejected, or, if the storage were also reset, an old holder with a high token would beat the new one. This is why tokens come from a consensus-backed counter, such as a log index or a version number.</p>
</details>
