---
title: Locks, Leases and Fencing Tokens
description: How to make sure only one machine does a job at a time, why a lock with a timeout is not enough, and the token check that makes it safe. Also what Chubby, ZooKeeper and etcd are for.
kind: concept
level: Intermediate
time: 75 min
prereqs:
  - /distributed-systems/consensus/the-problem/
  - /distributed-systems/concurrency/locks-and-deadlock/
  - /distributed-systems/foundations/retries-and-idempotency/
next:
  - /distributed-systems/consensus/byzantine-faults/
  - /distributed-systems/frontier/object-storage/
papers:
  - burrows-2006
  - hunt-2010
---

## The problem

A nightly job rebuilds a report file in shared storage. You run the job on two machines so that one can fail. Now you must make sure only one of them writes the file, or they will overwrite each other's work halfway through.

On one machine you would [take a lock](/distributed-systems/concurrency/locks-and-deadlock/). Across machines, a lock runs into every difficulty from the foundations stage. This page builds a distributed lock, breaks it three times and repairs it.

## Building the idea

### Step 1: Put the lock in a consensus-backed service

The lock's state, who holds it, lives in a small store replicated with [Raft](/distributed-systems/consensus/raft-log-replication/) or [Paxos](/distributed-systems/consensus/paxos/). That gives one agreed answer to "who holds the lock?", and the answer survives the failure of any single machine.

### Step 2: A lock holder can die

Client 1 takes the lock and crashes. On one machine, the crash would end the whole process. Here, client 2 waits forever for a release that will never come.

So the lock gets an expiry time. A lock with an expiry is a **lease**. The holder keeps it by renewing before it runs out. If the holder dies, the lease expires and someone else can take it.

From when does the holder count its ten seconds? From the moment *before* it sent the request, not from the moment the answer came in. The answer may have been on its way for a while, and the service has been counting all that time. [A small sum further down](#from-which-moment-do-i-count-my-lease) shows what the other choice costs.

### Step 3: A lock holder can pause

This is the subtle failure.

```text
client 1: takes the lease ... [paused for 15 s] ........... writes
client 2:                 lease expired, takes it, writes
```

Client 1 was not dead. It was [paused](/distributed-systems/foundations/partial-failure/). The lease ran out, client 2 legitimately took it and started writing. Then client 1 woke up, still believing it held the lease, and wrote too.

Could client 1 check the lease right before writing? No. The pause can fall between the check and the write. **No check made by the client can close this gap**, because the client cannot know it was paused.

### Step 4: Fencing tokens

Stop trusting the client's belief. Make the storage decide.

Each time the lock service grants the lease, it hands out a number that only goes up: 33, then 34, then 35. This is the **fencing token**. The client sends the token with every write. The storage remembers the highest token it has seen and **rejects any write carrying a lower one**.

```text
client 1: gets 33 ... [paused] ................ write(33) -> REFUSED
client 2:                 gets 34, write(34) -> ok
```

Client 1's late write is harmless. The token is the same idea as a [term in Raft](/distributed-systems/consensus/raft-leader-election/) or a ballot in Paxos: a counter that lets everyone recognize and refuse the past.

One detail is easy to miss. The storage can only refuse 33 once it has *seen* 34. Suppose client 2 gets the lease, first reads the file, thinks for a second and then writes. If client 1 wakes up during that second, its write is accepted, because no 34 has come by yet. Then client 2 writes what it made from the old content, and client 1's write is lost, or the two are mixed. So a new holder **first shows its token to the storage, and only then reads**. From that moment on, the past is locked out.

### Step 5: A token does not undo what is done

Now a job that consists of many small steps: every night, charge 1,000 customers. Client 1 has the lease with token 33. It has charged ten of them when it is paused. Client 2 takes over with token 34, and starts the job. Client 1's next write is refused. The token works perfectly.

And ten customers are charged twice.

Of course they are. Client 2 starts at the beginning, and nobody has told it what was already done. The token keeps the *old holder* out. It says nothing about the *work*. For that you need a second tool: **give each piece of work a name**, such as `2026-12 / customer 17`, and write down in the same step that it is done. Whoever comes to customer 17 again finds the name and goes on. This is the [idempotency key](/distributed-systems/foundations/retries-and-idempotency/) that you know from retries. A new holder is nothing but a retry on another machine.

So ask two questions about every such job. Who may do it now? That is the lease with its token. What has already been done? That is the list of names. With a good answer to the second one, you can often live with a bad answer to the first.

### Step 6: Two reasons to take a lock

- **For efficiency.** To avoid doing the same work twice. If the lock occasionally fails, you waste some compute. A lease alone is fine.
- **For correctness.** To stop data being corrupted. If the lock fails once, you have a real problem. You need fencing, checked by the resource being protected, or a name for each piece of work.

Be clear which one you have. Most trouble comes from using an efficiency-grade lock for a correctness job.

### Step 7: The same building blocks do other jobs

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
- **"With a token, the job is done exactly once."** The token keeps the old holder from writing any further. What it had already done stays done, and the new holder does it again, unless each piece of work has a name.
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

You will build a lock service that hands out leases, a storage server, and a client that pauses at the worst moment. Then one integer and one comparison make the pause harmless, and one more line closes the gap that is left.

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
    def __init__(self, fenced: bool, content: str = "") -> None:
        self.fenced = fenced
        self.highest_token = 0
        self.content = content

    def check(self, token: int) -> bool:
        if self.fenced and token < self.highest_token:
            return False  # somebody newer has been here
        self.highest_token = max(self.highest_token, token)
        return True
```

The storage server remembers the highest token it has seen. With fencing on, a lower token is refused: it comes from a holder that has since been replaced. `fenced` is a switch so that you can run the same scenario both ways.

```python
    def read(self, token: int | None = None) -> str:
        if token is not None:
            self.check(token)  # a new holder shows its token before it reads
        return self.content

    def write(self, client: str, data: str, token: int) -> None:
        accepted = self.check(token)
        if accepted:
            self.content = data
        print(f"  {client} writes with token {token}:", "ok" if accepted else "REFUSED")
```

Both reading and writing can show a token. That will matter in Build 5.

One thing this small class leaves out. The storage must not forget its highest number when it restarts, or the first old token after the restart gets through. So in a real storage, the number is saved together with the data, in the same write.

### Build 4: The pause

```python
def pause(fenced: bool) -> None:
    """client-1 sleeps from t=1 to t=15. Its lease ends at t=10."""
    locks, storage = LockService(lease_length=10), Storage(fenced)
    token_1 = locks.acquire("client-1", now=0)
    token_2 = locks.acquire("client-2", now=11)
    storage.write("client-2", "report, complete", token_2)
    storage.write("client-1", "report, half written", token_1)
    print("  the file:", repr(storage.content))

print("without fencing:")
pause(fenced=False)
print("with fencing:")
pause(fenced=True)
```

`client-1` takes the lease at time 0 and gets token 1. Then it stops, as a process does when the garbage collector (the part of a language runtime that pauses the program to reclaim memory) runs, or when its virtual machine is frozen. The lease expires at 10. `client-2` takes it at 11 with token 2 and writes. At 15 `client-1` wakes up with no idea that time has passed, and writes.

### Build 5: It wakes up a little earlier

```python
def early(show_token: bool) -> None:
    """client-1 wakes up between client-2's reading and its writing."""
    locks, storage = LockService(lease_length=10), Storage(True, "Monday")
    token_1 = locks.acquire("client-1", now=0)
    token_2 = locks.acquire("client-2", now=11)
    seen = storage.read(token_2 if show_token else None)
    storage.write("client-1", "Monday, Tuesday", token_1)
    storage.write("client-2", seen + ", Wednesday", token_2)
    print("  the file:", repr(storage.content))

print("with fencing, but client-2 reads without showing its token:")
early(show_token=False)
print("client-2 shows its token before it reads:")
early(show_token=True)
```

Now each client *adds* something to the file, so it has to read first. `client-1` wakes up when `client-2` has the lease and has read the file, but has not written yet. Fencing is on. Still, `client-1` gets its "ok", because the storage has never heard of token 2. Then `client-2` writes over it, and Tuesday is gone, although the storage said "ok" to it.

With `show_token=True`, `client-2` brings its token along when it reads. Now the late write is refused. `client-1` is told that it failed, and can act on that.

### Check it

- Without fencing, the file ends as "report, half written": the stale writer went last and won.
- With fencing, that write is refused and the file keeps "report, complete".
- In the last run, Tuesday is missing from the file too. The difference is that `client-1` knows.
- Break it on purpose: have `client-1` check `now < expires` just before writing, and remove fencing. Place the pause between the check and the write. The check passes and the write is still late. No check made by the client can close this gap, because the client can always pause after the check.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Give it back, and keep it.** Add `renew(client, token, now)` and `release(client, token, now)`. Both must check that the caller is still the holder. Let `client-1` give back a lease that `client-2` has had for a while. (The late `release` is refused. After `client-2` has given its lease back, the next one gets token 3)
2. **Every order of two writers.** `Storage.write` looks at the highest token, compares, and writes. Write it as a generator with a `yield` between the steps, and try all 70 orders in which an old and a new writer can take four steps each. Then do the comparing and writing in one step. (In steps, the old content wins in 31 of 70 orders. In one step, in none)
3. **How long is nobody in charge?** Three nodes try to get the lease in every tick. The holder renews it every third of the lease, and dies at a random moment. Measure how long nobody leads, for leases of 5, 10, 30 and 60 ticks. (Between two thirds of the lease and the whole lease)
4. **A door that cannot count.** Send 100 emails. After each one, note down that it has been sent. The program crashes with a chance of 2 in 100 after every step, and starts again from the list. How many people get their email twice, how many never? And if you note it down first and send then? (About 2 twice and none never. The other way round it is none twice and about 2 never)
5. **The report from the top of the page.** A shared disk compares no numbers. Two machines each write a report of six parts. Machine 1 stands still after the third part, machine 2 gets the lease and writes all six, and then machine 1 goes on. What do readers find if both write into `report`? Then give each its own file, and let one step in the lease service say which one counts. (Half of each. Then six parts from machine 2, and machine 1 is refused)

<details class="check" markdown="1">
<summary>Solution 1: give it back, and keep it</summary>

```python
# Goes below the program from "In code".
class FullLockService(LockService):
    def is_holder(self, client: str, token: int, now: int) -> bool:
        mine = self.holder == client and self.token == token
        return mine and now < self.expires

    def renew(self, client: str, token: int, now: int) -> bool:
        if not self.is_holder(client, token, now):
            return False  # too late: it may already belong to somebody else
        self.expires = now + self.lease_length
        return True

    def release(self, client: str, token: int, now: int) -> bool:
        if not self.is_holder(client, token, now):
            return False
        self.holder = None  # the token stays, it must never go back
        return True


if __name__ == "__main__":
    locks = FullLockService(lease_length=10)
    first = locks.acquire("client-1", now=0)
    print("renewed at 8:", locks.renew("client-1", first, now=8))
    print("client-2 at 12:", locks.acquire("client-2", now=12))
    second = locks.acquire("client-2", now=19)
    print("client-2 at 19: token", second)
    late = locks.release("client-1", first, now=20)
    print("client-1 gives back what it no longer has:", late)
    print("client-2 gives it back:", locks.release("client-2", second, now=21))
    print("client-3 at 22: token", locks.acquire("client-3", now=22))
```

```text
renewed at 8: True
client-2 at 12: None
client-2 at 19: token 2
client-1 gives back what it no longer has: False
client-2 gives it back: True
client-3 at 22: token 3
```

Without the check, the late `release` of `client-1` would throw `client-2` out of its own lease. This is a real and common mistake with locks in Redis: `DEL lock` deletes the lock, whoever holds it by now.

</details>

<details class="check" markdown="1">
<summary>Solution 2: every order of two writers</summary>

```python
from collections.abc import Iterator
from itertools import combinations


class Shelf:
    def __init__(self) -> None:
        self.token, self.content = 0, ""


def in_steps(shelf: Shelf, token: int, data: str) -> Iterator[None]:
    """Look, compare, write: other clients can come in between."""
    seen = shelf.token
    yield
    if token < seen:
        return
    yield
    shelf.token = token
    yield
    shelf.content = data


def in_one_step(shelf: Shelf, token: int, data: str) -> Iterator[None]:
    """Everything is prepared, and then one step compares and writes."""
    seen = shelf.token
    yield
    while token >= seen:
        if shelf.token == seen:  # compare-and-swap: this block is one step
            shelf.token, shelf.content = token, data
            return
        seen = shelf.token
        yield


def wrong_orders(write) -> tuple[int, int]:
    wrong = orders = 0
    for old_steps in combinations(range(8), 4):
        shelf = Shelf()
        writers = {True: write(shelf, 1, "old"), False: write(shelf, 2, "new")}
        for step in range(8):
            next(writers[step in old_steps], None)
        orders += 1
        wrong += shelf.content != "new"
    return wrong, orders


if __name__ == "__main__":
    for write in (in_steps, in_one_step):
        wrong, orders = wrong_orders(write)
        print(f"{write.__name__:11} wrong in {wrong} of {orders} orders")
```

```text
in_steps    wrong in 31 of 70 orders
in_one_step wrong in 0 of 70 orders
```

In a database you get the one step from `UPDATE … WHERE token <= ?`, or from a transaction that locks the row it has looked at. In a server of your own, from a lock around the whole of `write`.

</details>

<details class="check" markdown="1">
<summary>Solution 3: how long is nobody in charge?</summary>

```python
# Goes below the program from "In code".
import random


def gap(lease: int, rng: random.Random) -> int:
    """The holder of the lease dies. For how many ticks does nobody lead?"""
    locks = LockService(lease)
    renew_every = max(1, lease // 3)
    dies, leader = 100 + rng.randint(0, lease), None
    for now in range(1000):
        if now == dies:
            dead, leader = leader, None
        if leader is not None:
            if now % renew_every == 0:
                locks.expires = now + lease
            continue
        for node in ("n1", "n2", "n3"):
            if (now < dies or node != dead) and locks.acquire(node, now):
                if now >= dies:
                    return now - dies
                leader = node
                break
    raise AssertionError("nobody took over")


if __name__ == "__main__":
    rng = random.Random(1)
    for lease in (5, 10, 30, 60):
        gaps = [gap(lease, rng) for _ in range(200)]
        print(f"lease {lease:2}: between {min(gaps):2} and {max(gaps):2} ticks")
```

```text
lease  5: between  4 and  4 ticks
lease 10: between  7 and  9 ticks
lease 30: between 20 and 29 ticks
lease 60: between 40 and 59 ticks
```

The gap lies between two thirds of the lease and the whole of it, because the last renewal was at most a third of the lease ago. So when you choose the length of a lease, you choose how long nobody is in charge after a crash. That is why nobody uses leases of an hour.

</details>

<details class="check" markdown="1">
<summary>Solution 4: a door that cannot count</summary>

```python
import random


def evening(steps: list[str], rng: random.Random) -> tuple[int, int]:
    """100 emails, and a crash now and then. How many go out twice, or never?"""
    sent, noted = [], set()
    for _ in range(50):  # after each crash, the job starts again
        for person in range(100):
            if person in noted:
                continue
            for step in steps:
                if step == "send":
                    sent.append(person)
                else:
                    noted.add(person)
                if rng.random() < 0.02:
                    break  # a crash, between the two steps or after them
            else:
                continue
            break
        else:
            break
    twice = len(sent) - len(set(sent))
    return twice, 100 - len(set(sent))


if __name__ == "__main__":
    for steps in (["send", "note"], ["note", "send"]):
        rng = random.Random(7)
        results = [evening(steps, rng) for _ in range(100)]
        twice = sum(t for t, _ in results) / 100
        never = sum(n for _, n in results) / 100
        print(f"first {steps[0]}: twice {twice:.1f}, never {never:.1f} (average)")
```

```text
first send: twice 2.0, never 0.0 (average)
first note: twice 0.0, never 2.0 (average)
```

An email cannot be taken back, and the mail server does not know your tokens. So there is no order that is right. You can only choose which mistake you prefer. For a reminder, twice is better. For "your account has been closed", perhaps never, together with a list for a human to look at. If the mail provider accepts a key with each message, use the name of the work as that key, and both mistakes disappear.

</details>

<details class="check" markdown="1">
<summary>Solution 5: a report on a disk that compares nothing</summary>

```python
class LeaseService:
    """Hands out tokens, and remembers which file counts."""

    def __init__(self) -> None:
        self.token, self.counts, self.file = 0, 0, "yesterday's report"

    def next_holder(self) -> int:
        self.token += 1
        return self.token

    def publish(self, token: int, file: str) -> bool:  # one step
        if token <= self.counts:
            return False
        self.counts, self.file = token, file
        return True


def night(own_files: bool) -> None:
    service, disk = LeaseService(), {}

    def write(token: int, parts: range) -> str:
        file = f"report-{token}" if own_files else "report"
        for part in parts:
            disk.setdefault(file, ["-"] * 6)[part] = str(token)
        return file

    one = service.next_holder()
    write(one, range(3))  # and now machine 1 stands still
    two = service.next_holder()
    file = write(two, range(6))
    print("  machine 2 publishes:", service.publish(two, file))
    file = write(one, range(3, 6))  # machine 1 wakes up and goes on
    print("  machine 1 publishes:", service.publish(one, file))
    print("  readers find:", "".join(disk[service.file]))


if __name__ == "__main__":
    print("both write into one file:")
    night(own_files=False)
    print("each has its own file:")
    night(own_files=True)
```

```text
both write into one file:
  machine 2 publishes: True
  machine 1 publishes: False
  readers find: 222111
each has its own file:
  machine 2 publishes: True
  machine 1 publishes: False
  readers find: 222222
```

In the first run, machine 1 is refused as well, and it does not help. The damage was done on the disk, where nobody checks. In the second run, machine 1 can write as long as it likes. Nobody will ever read its file. Throw such files away after a day, when no machine can still be working on them.

This is the general way to protect something that cannot compare: do the work in a place of your own, and make it count in *one* small step, in a place that can compare. You will meet it again as a table on [object storage](/distributed-systems/frontier/object-storage/).

</details>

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
    read(token):
        highest token seen = max(highest token seen, token)
        return data

a new holder:
    token = acquire()
    read(token)                 first show it, then look
    for each piece of work:
        if its name is on the list of finished work: skip it
        do it and write its name down, in one step, with the token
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
    def __init__(self, fenced: bool, content: str = "") -> None:
        self.fenced = fenced
        self.highest_token = 0
        self.content = content

    def check(self, token: int) -> bool:
        if self.fenced and token < self.highest_token:
            return False  # somebody newer has been here
        self.highest_token = max(self.highest_token, token)
        return True

    def read(self, token: int | None = None) -> str:
        if token is not None:
            self.check(token)  # a new holder shows its token before it reads
        return self.content

    def write(self, client: str, data: str, token: int) -> None:
        accepted = self.check(token)
        if accepted:
            self.content = data
        print(f"  {client} writes with token {token}:", "ok" if accepted else "REFUSED")


def pause(fenced: bool) -> None:
    """client-1 sleeps from t=1 to t=15. Its lease ends at t=10."""
    locks, storage = LockService(lease_length=10), Storage(fenced)
    token_1 = locks.acquire("client-1", now=0)
    token_2 = locks.acquire("client-2", now=11)
    storage.write("client-2", "report, complete", token_2)
    storage.write("client-1", "report, half written", token_1)
    print("  the file:", repr(storage.content))


def early(show_token: bool) -> None:
    """client-1 wakes up between client-2's reading and its writing."""
    locks, storage = LockService(lease_length=10), Storage(True, "Monday")
    token_1 = locks.acquire("client-1", now=0)
    token_2 = locks.acquire("client-2", now=11)
    seen = storage.read(token_2 if show_token else None)
    storage.write("client-1", "Monday, Tuesday", token_1)
    storage.write("client-2", seen + ", Wednesday", token_2)
    print("  the file:", repr(storage.content))


if __name__ == "__main__":
    print("without fencing:")
    pause(fenced=False)
    print("with fencing:")
    pause(fenced=True)
    print("with fencing, but client-2 reads without showing its token:")
    early(show_token=False)
    print("client-2 shows its token before it reads:")
    early(show_token=True)
```

</div>
</div>

Output:

```text
without fencing:
  client-2 writes with token 2: ok
  client-1 writes with token 1: ok
  the file: 'report, half written'
with fencing:
  client-2 writes with token 2: ok
  client-1 writes with token 1: REFUSED
  the file: 'report, complete'
with fencing, but client-2 reads without showing its token:
  client-1 writes with token 1: ok
  client-2 writes with token 2: ok
  the file: 'Monday, Wednesday'
client-2 shows its token before it reads:
  client-1 writes with token 1: REFUSED
  client-2 writes with token 2: ok
  the file: 'Monday, Wednesday'
```

## At work: a lease in the database you already have

You do not need to install anything for a lease. If your machines share a database, that database can hold the lease, and it can compare tokens too, because the data that you want to protect is in it. It takes three statements: get the lease, renew it, and use it. Here is the monthly billing job of Step 5, with [`sqlite3`](https://docs.python.org/3/library/sqlite3.html).

**Whose clock counts?** Only one, the clock of the database. If machine 1 wrote down "good until 02:10:20", and machine 2 compared that with its own clock, a clock that is 15 seconds fast would take the lease away from a healthy machine. So `now()` stands *inside* the statements. (SQLite lets you define functions, so here `now()` is a clock that we can turn by hand.)

```python
import sqlite3
from collections.abc import Iterable

clock = [0]  # the clock of the DATABASE, in seconds


def open_database() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.create_function("now", 0, lambda: clock[0])
    db.execute("CREATE TABLE lease (job TEXT, holder TEXT, token INT, expires INT)")
    db.execute("INSERT INTO lease VALUES ('billing', '', 0, 0)")
    db.execute("CREATE TABLE charge (name TEXT UNIQUE, customer INT)")
    return db


def acquire(db: sqlite3.Connection, me: str) -> int | None:
    """One statement decides: only one machine can find the lease expired."""
    row = db.execute(
        "UPDATE lease SET holder = ?, token = token + 1, expires = now() + 10"
        " WHERE job = 'billing' AND expires <= now() RETURNING token",
        (me,),
    ).fetchone()
    return row and row[0]


def renew(db: sqlite3.Connection, token: int) -> bool:
    """False: somebody else has a newer token, so stop working."""
    result = db.execute(
        "UPDATE lease SET expires = now() + 10 WHERE job = 'billing' AND token = ?",
        (token,),
    )
    return result.rowcount == 1


def charge(db: sqlite3.Connection, customer: int, token: int, name: str) -> bool:
    """Writes only if the token is still the newest one, and the name is new."""
    db.execute("BEGIN IMMEDIATE")  # from here on, nobody else can write
    newest = db.execute("SELECT token FROM lease WHERE job = 'billing'").fetchone()[0]
    if token == newest:
        db.execute(
            "INSERT INTO charge VALUES (?, ?) ON CONFLICT DO NOTHING", (name, customer)
        )
    db.execute("COMMIT")
    return token == newest


def work(
    db: sqlite3.Connection, me: str, token: int, customers: Iterable, with_names: bool
) -> str:
    for customer in customers:
        if customer % 3 == 0 and not renew(db, token):
            return "I have lost the lease"
        clock[0] += 1  # one charge takes a second
        name = f"2026-12/{customer}" if with_names else f"{me}/{customer}"
        if not charge(db, customer, token, name):
            return f"my token {token} is out of date"
    return "finished"


def night(with_names: bool) -> None:
    db = open_database()
    first = acquire(db, "machine 1")
    work(db, "machine 1", first, range(10), with_names)
    print("  machine 2 looks:   ", acquire(db, "machine 2"))
    clock[0] += 11  # machine 1 is paused, right between two charges
    second = acquire(db, "machine 2")
    print("  machine 2 later:   ", second)
    print("  machine 2 works:   ", work(db, "machine 2", second, range(100), with_names))
    print("  machine 1 wakes up:", work(db, "machine 1", first, range(10, 100), with_names))
    rows = db.execute("SELECT customer FROM charge").fetchall()
    print(f"  {len(rows)} charges for {len(set(rows))} customers")


if __name__ == "__main__":
    print("lease and token:")
    night(with_names=False)
    print("lease, token and a name for each charge:")
    night(with_names=True)
```

```text
lease and token:
  machine 2 looks:    None
  machine 2 later:    2
  machine 2 works:    finished
  machine 1 wakes up: my token 1 is out of date
  110 charges for 100 customers
lease, token and a name for each charge:
  machine 2 looks:    None
  machine 2 later:    2
  machine 2 works:    finished
  machine 1 wakes up: my token 1 is out of date
  100 charges for 100 customers
```

In both runs the token keeps machine 1 out when it wakes up. Only the name keeps ten people from paying twice.

- **`RETURNING token`** gives back the new token in the same step. If the lease is still good, no row fits, and the answer is `None`.
- **Who renews?** The one who works, between two pieces of work. The job takes 100 seconds and the lease only 10, so without `renew`, machine 2 would lose it in the middle although it is healthy. You can also leave the renewing to a second thread. But then the lease stays alive even if the work is stuck, and nobody ever takes over.
- **And `charge` still checks.** `renew` said yes a moment ago, and a moment is enough for a pause. The token is compared and the charge is written *in one transaction*, or the old gap is open again. If the charge is made by a payment service and not in your database, the name goes along as its [idempotency key](/distributed-systems/foundations/retries-and-idempotency/).

**In PostgreSQL**, two things look different. A length of time is an `interval`. And `BEGIN IMMEDIATE` is SQLite's way of shutting everybody else out. A plain `BEGIN` shuts out nobody: machine 2 could take the lease right between your `SELECT` and your `INSERT`. So lock the row that you have looked at, with `FOR UPDATE`:

```sql
UPDATE lease SET holder = 'machine 2', token = token + 1,
                 expires = now() + interval '10 seconds'
 WHERE job = 'billing' AND expires <= now() RETURNING token;

BEGIN;
SELECT token FROM lease WHERE job = 'billing' FOR UPDATE;
-- nobody can take the lease until COMMIT. Is it still my token? Then:
INSERT INTO charge VALUES ('2026-12/17', 17) ON CONFLICT DO NOTHING;
COMMIT;
```

The page about [isolation](/distributed-systems/transactions/isolation/) explains why this is so.

What you can do depends on what you want to protect.

| You protect | What can refuse a late write |
| --- | --- |
| rows in a database | the token in the same transaction, as above. Or `WHERE version = ?`, as on the page about [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/) |
| a file in an object store | a conditional write: "replace it only if it is still the version I have read". See [databases on object storage](/distributed-systems/frontier/object-storage/) |
| a plain file on a shared disk | nothing: a disk compares no numbers. So never let two machines write the same file. Each writes its own, with its token in the name, such as `report-34.csv`. Then one statement in the database says which file counts: `UPDATE report SET file = 'report-34.csv', token = 34 WHERE token < 34`. Whoever wants the report asks the database for its name (exercise 5) |
| an object in Kubernetes | its `resourceVersion`: an update with an old one is refused |
| the interface of another company | nothing, usually. Send a name with each piece of work |
| an email, a printer, a door | nothing. Keep your own list of what has been done, and decide what is worse: twice, or never |

**How long should a lease be?** Write down two numbers: how long you can wait after a crash, and how long a healthy machine may pause. The lease lies between them. A usual choice is to renew after a third of the time, so that two renewals may fail before anything happens. Ten to thirty seconds with a renewal every three to ten is common. And if the job would survive being done twice, stop there. You need no token at all.

## Carry it through: the billing job gets its lease

This is practice in [carrying a repair through](/distributed-systems/foundations/carrying-it-through/). The repair comes from this page. The work is in the three looks.

> A company bills 12,000 customers on the first of each month, 29 euros each. To be safe, the job is installed on two machines, and a timer starts it on the one that is "up". On December 1 the network between the two was cut for a minute. Each thought that the other was down, and both ran. Every customer was charged twice. The charges go to a payment company, over its interface.

**The repair is decided:** the lease in the database, the token, and a name for each charge, as [above](#at-work-a-lease-in-the-database-you-already-have). Write down what each of the three looks finds. In one place, this case turns a rule from the practice page around. Then open the boxes.

<details class="check" markdown="1">
<summary>What is here already?</summary>

**What is already wrong?** 12,000 charges too many. *Find them:* two charges for the same customer and month. *Repair them, and the records stay true:* a charge can't be deleted, because the money has moved and the bank has it in its books. The repair is a new row, a refund that points at the charge that it takes back. The double is marked as a repeat and stays. *Who else has a copy?* 12,000 bank statements, and the tax records. Accounting needs the list on the same day.

Now the sum that shows what kind of work this is. 12,000 × 29 euros are 348,000 euros that have to go back. That is 12,000 calls to the payment company. So the repair of the damage is a job of its own, and it needs everything that the billing job needs: a name for each refund, so that it can be started twice, and a person who looks at ten of them before the rest go out.

**What can't I change?** The payment company. Its interface compares no tokens, and you can't make it. The table above says what is left: send a name with each charge. Ask them today if they keep such names and for how long. If they don't, your own table of names decides before each call, and you choose between twice and never. For money, choose never, and give the unclear ones to a person.

And the charges that are there from the old job have no name. The new rule, one charge for each customer and month, has to know them. So the names of this month's charges are filled in from the old rows before the new job runs once.

</details>

<details class="check" markdown="1">
<summary>How do I get there?</summary>

Two things come: the rule in the database (one charge for each customer and month, among those that aren't marked), and the new job with its lease on both machines.

**The cheapest step comes first.** This job runs once a month. So take it off the timer of machine 2 today. One line in a settings file ends the double run, and it costs this: if machine 1 is down on the first, the bills are late, and somebody must be told. You can live with that for a few weeks. Ask this question first with every repair: *what can I switch off today?*

On the practice page the order was: first all can live with the rule, then the rule comes. Don't repeat that here without asking the question behind it. **What does the state in between do?** An old job with the rule runs into a refused row and stops with an error. With the parcels, a customer read that error for a parcel that was on its way. Here a timer job reads it and stops. That is the outcome you want. So here **the rule comes first**, today, and the new job can follow in a quiet week.

But how much has the old job done by the time it stops? That depends on two things that you have to look up. The program plays all four answers, with two old jobs and five customers.

```python
# This one stands alone.
import sqlite3


def two_old_jobs(rule_on: str, old_job: str) -> int:
    """Both machines run the old job. How many charges are too many?"""
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE charge (customer INT, month TEXT, name TEXT)")
    db.execute(f"CREATE UNIQUE INDEX one_charge ON charge ({rule_on})")
    charged = []  # what the payment company has taken
    row = "INSERT INTO charge (customer, month) VALUES (?, '2026-12')"
    for machine in (1, 2):
        try:
            for customer in range(5):
                if old_job == "calls first":
                    charged.append(customer)
                    db.execute(row, (customer,))
                else:
                    db.execute(row, (customer,))
                    charged.append(customer)
        except sqlite3.IntegrityError:
            pass  # the rule refused a row, and the job stops with an error
    return len(charged) - 5


if __name__ == "__main__":
    for rule_on in ("name", "customer, month"):
        for old_job in ("calls first", "writes first"):
            n = two_old_jobs(rule_on, old_job)
            print(f"rule on {rule_on:16} old job {old_job:13} {n} too many")
```

```text
rule on name             old job calls first   5 too many
rule on name             old job writes first  5 too many
rule on customer, month  old job calls first   1 too many
rule on customer, month  old job writes first  0 too many
```

*Which columns does the rule stand on?* On the customer and the month, two columns that the old job fills. A rule on the name looks just as good on paper and protects nothing here. The old job writes no name, and a unique index lets through any number of rows whose name is empty.

*Which line of the old job comes first, the call or the row?* If it writes the row first, it stops before anybody has paid twice. If it calls the payment company first, one customer has paid twice by the time the row is refused. One is far better than 12,000, and it is not none. So open the old program and read those two lines before you promise anything.

| Step | The way back |
| --- | --- |
| 1. take the old job off the timer of machine 2 | put it back |
| 2. mark the doubles, fill in the names, switch the rule on, in one go | drop the rule. But why would you? |
| 3. the new job with the lease, on machine 1, then on machine 2 | the old job, on machine 1 only. The rule still protects |
| 4. the refunds, as a job with names | none. A person looks first |

Why does step 1 stay in the plan when the rule is there? Without it, between the two halves of step 3, one machine asks for the lease and the other doesn't know what a lease is. A lease protects only if *everybody* asks for it. Then the rule would be all that stands between you and December 1, and you have just seen that the rule can let one charge through.

</details>

<details class="check" markdown="1">
<summary>What happens to it at work?</summary>

**Attack it.** *Asleep:* machine 1 stops for a minute in the middle of the job, loses the lease, and wakes up. The token and the names keep it out, as the program above shows. *Pull the plug* between the payment company's "ok" and the row in your table. After the restart, the job asks again with the same name, and the company answers "you have this one already". That only works if they keep names. *Twice:* somebody starts the job by hand on the third. The lease says no, and if it didn't, every name is taken.

**What does it lean on?** "The database is there on the first." The lease lives in the same database as the charges. If it is down, nobody can take the lease, and nobody can write a charge either. So the bills come a day late, and no customer pays twice. Late is the outcome to choose here, and somebody must be told when it happens. And the lease leans on one clock, the database's own, which the page explained.

**Which number decides?** The length of the lease. Write down the two numbers from above: how long you can wait after a crash, and how long a healthy machine may stand still. On December 1, a network that was cut for one minute was enough for the old setup. A lease of thirty seconds would have changed hands in that minute, and that is fine, because the token shuts the first machine out when it comes back.

</details>

## Pitfalls at work

The steps above give a job one holder, an end date and a token that the storage checks. This section is about three places where that is not enough: work that is done outside, a clock that is read at the wrong moment, and a lease that is renewed for nobody. Each heading is a question that somebody with experience asks of a job behind a lease. Ask it of your own first. Then read what it finds.

### The work happens outside, where nobody checks my token. What is left behind?

**It shows itself like this.** The billing job died at 02:14, and another machine took over at 02:15, as planned. Next day, one customer was charged twice and another not at all.

Limits says that a token works only if the protected thing checks it. A payment company, a printer and a mail server don't. Step 5 says that a token doesn't undo what is done. So for every piece of work outside, the holder leaves a trail that the next holder can read: write down what you are about to do, do it, write down that it is done.

```python
# This one stands alone.
import sqlite3


class Bank:
    """The payment company. It keeps every key, and it can be asked."""

    def __init__(self) -> None:
        self.charged: dict[str, int] = {}

    def charge(self, key: str, cents: int) -> None:
        self.charged.setdefault(key, cents)  # a known key changes nothing


def pay(db: sqlite3.Connection, bank: Bank, key: str, cents: int,
        dies: str = "") -> None:
    with db:  # 1. write down what you are about to do
        db.execute("INSERT INTO charges VALUES (?, ?, 'paying')", (key, cents))
    if dies == "before the call":
        return
    bank.charge(key, cents)  # 2. do it, outside
    if dies == "after the call":
        return
    with db:  # 3. write down that it is done
        db.execute("UPDATE charges SET state = 'paid' WHERE key = ?", (key,))


def tidy_up(db: sqlite3.Connection, bank: Bank) -> None:
    """The next holder of the lease runs this before anything new."""
    open_ones = "SELECT key, cents FROM charges WHERE state = 'paying'"
    for key, cents in db.execute(open_ones).fetchall():
        known = key in bank.charged
        found = "the bank has it" if known else "the bank has nothing"
        bank.charge(key, cents)  # with the same key: safe in both cases
        done = "UPDATE charges SET state = 'paid' WHERE key = ?"
        with db:
            db.execute(done, (key,))
        print(f"   {key}: {found}. Now it is paid, once")


if __name__ == "__main__":
    db, bank = sqlite3.connect(":memory:"), Bank()
    db.execute("CREATE TABLE charges (key PRIMARY KEY, cents, state)")
    pay(db, bank, "ann/2027-01", 900)
    pay(db, bank, "ben/2027-01", 900, dies="after the call")
    pay(db, bank, "cid/2027-01", 900, dies="before the call")
    print("left on 'paying' by the holder that died:")
    tidy_up(db, bank)
    print("charges at the bank:", len(bank.charged), "for 3 customers")
```

```text
left on 'paying' by the holder that died:
   ben/2027-01: the bank has it. Now it is paid, once
   cid/2027-01: the bank has nothing. Now it is paid, once
charges at the bank: 3 for 3 customers
```

Ben was charged, and the holder died before it could note that. Cid was noted, and the holder died before the call. From inside, the two look the same: a row that says "paying". The next holder can't tell them apart, and it doesn't have to. It sends each of them again under its old key. For Ben, the bank knows the key and does nothing. For Cid, it charges.

Three things carry this, and each is needed.

- **The row is written before the call.** Without it, nobody knows about Ben at all.
- **The key is in the row, and it names the work, not the attempt:** this customer, this month. The page about [retries](/distributed-systems/foundations/retries-and-idempotency/) has the reasons.
- **The next holder cleans up first.** It begins with what stayed on "paying", before it starts anything new.

If the outside can't take a key, ask it first whether the thing happened, where it can say so. Where it can't even do that, as with a printer, the row decides what you prefer: note "done" before the call and risk a label that is never printed, or after it and risk one that is printed twice.

**The question:** "if the holder dies right after this call, what does the next holder find, and what does it do with it?"

### From which moment do I count my lease?

**It shows itself like this.** Two workers wrote the same report. The lease was for ten seconds, each worker checked its own clock before every write, and both were sure that the lease was theirs.

Step 2 says: count from the moment *before* you sent the request. Here is the sum behind that sentence.

```python
# This one stands alone.
LEASE = 10.0  # seconds


def mine_until(sent_at: float, answer_at: float, count_from: str) -> float:
    """Up to when does the holder believe that the lease is its own?"""
    start = sent_at if count_from == "before I asked" else answer_at
    return start + LEASE


if __name__ == "__main__":
    # The request leaves at 100.0. The service handles it at 100.3 and counts
    # from there. Its answer is slow, and arrives at 100.8.
    service_until = 100.3 + LEASE
    for count_from in ("when the answer came", "before I asked"):
        holder_until = mine_until(100.0, 100.8, count_from)
        gap = holder_until - service_until
        if gap > 0:
            verdict = f"writes for {gap:.1f} s after the end"
        else:
            verdict = f"stops {-gap:.1f} s early: safe"
        print(f"counting from {count_from:21} {verdict}")
```

```text
counting from when the answer came  writes for 0.5 s after the end
counting from before I asked        stops 0.3 s early: safe
```

The service starts counting when it handles the request. The holder can't know that moment. It only knows two others: when it sent the request, which is certainly earlier, and when the answer came, which is certainly later. Whoever counts from the later one keeps writing for half a second into the next holder's lease, on every slow answer.

**What to do.** Read the clock *before* you ask, and count from there. Use the clock that only goes forward, as on the page about [physical clocks](/distributed-systems/time/physical-clocks/). Stop a little before the end, because the two clocks may run at different speeds. And remember that even this is a belief: a pause can fall between the check and the write, and only the token at the storage is certain.

**The question:** "which reading of my clock is surely earlier than the moment when the service began to count?"

### Who renews the lease, and does that one know whether the work goes on?

**It shows itself like this.** The nightly import has not run since Tuesday. No machine is down. The lease has a holder, and it is renewed punctually every three seconds.

A long job renews its lease as it goes. The easy way is a small thread that does nothing else. Then the lease says "this *process* is alive". It was meant to say "this *work* is going on". On Tuesday, the import got stuck on a connection that will never answer. The thread next to it knows nothing of that and renews. No other machine may take over, because the holder is alive.

**What to do.** Tie the renewal to progress. The worker renews at its own steps: after every hundred rows, after every file. If it gets stuck, the renewals stop, the lease runs out, and somebody else takes over. That one needs the trail from the first question. And give every job a longest time for the whole of it, after which the holder gives up by itself and raises an alarm.

This is the heartbeat of [Partial Failure](/distributed-systems/foundations/partial-failure/) once more: a signal proves only what the one who sends it knows.

**The question:** "what does the renewal prove: that a process is alive, or that the work moves?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**The work is stuck. Who ends it, and who sees it from outside?** Tying the renewal to progress, as above, lets the lease run out. Two things are still missing. The stuck request is still there, and hours later it may go on, with a lease that somebody else holds by then. So when the sign of progress is missing, the program does more than stop renewing: it **ends itself**. Give every single request a time limit as well, a few seconds, after which it is tried again.

And measure the result, not the process. "The lease is renewed" and "the server is up" were both true all night. What was not true is that alarms went out. So watch the age of the oldest alarm that has not been sent, and ring after a minute. On a quiet night nothing would show at all, so send a test alarm every few minutes and check that it arrived.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A worker takes a lock in a cache with a time limit of 30 seconds, does its work, and deletes the lock in a <code>finally</code> block. Usually the work takes two seconds. On a slow day, three workers were inside at the same time.</summary>

The first worker needed 40 seconds. After 30, its lock ran out, and a second worker took it. Then the first one finished and deleted "the lock", which was the second worker's. So a third came in. Giving a lock back must name *whose* lock it is: delete it only if it still carries my token, in one step. Exercise 1 builds exactly this. And for anything where three inside do damage, the storage has to check the token, because the first worker's late writes went through as well.

</details>

<details class="check" markdown="1">
<summary>A job prints shipping labels and holds a lease with a token. The printer knows nothing about tokens. After a failover, a dozen parcels have two labels, and both labels were used.</summary>

*The work happens outside. What is left behind?* Nothing was left behind here: the job printed, and noted afterward, in one batch at the end. The new holder had no trail and began the batch again. Note each label before it is printed, and mark it after. A printer can't be asked what it printed. So the rows that stayed on "printing" go to a person, a dozen at most, and not back to the printer.

</details>

<details class="check" markdown="1">
<summary>A team renews the lease of a long video job from a separate thread, "so that the work is not disturbed". A job that normally takes an hour has been running for four days. Everything looks healthy.</summary>

*Who renews the lease, and does that one know whether the work goes on?* The thread renews, and it knows nothing. The work is stuck, and the lease protects it from the only thing that could help, which is another machine taking over. Renew from the work itself, at each finished piece, and set a longest time for the whole job.

</details>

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
<p>The lock service sees no renewal for 10 seconds and expires the lease. The second client takes it and receives the next token, say 8 where the first had 7. It shows its 8 to the storage before it does anything else, and the storage records 8 as the highest seen. At 12 seconds the first client wakes and writes with token 7. The storage rejects it. The first client learns from the rejection that it lost the lease.</p>
</details>

<details class="check">
<summary>Why must fencing tokens only ever increase, even across restarts of the lock service?</summary>
<p>The storage's whole test is "reject anything lower than the highest I have seen". If a restarted lock service began again at 1, every new and legitimate holder would be rejected, or, if the storage were also reset, an old holder with a high token would beat the new one. This is why tokens come from a consensus-backed counter, such as a log index or a version number.</p>
</details>

<details class="check">
<summary>A job that sends 5,000 invoices holds a lease with a fencing token, and the token is checked everywhere. A machine pauses in the middle, and another one takes over. Which customers get two invoices, and what is missing?</summary>
<p>All those who had got theirs before the pause. The token keeps the first machine from going on. It does not tell the second machine what has already been done. Each invoice needs a name, such as month and customer, that is written down in the same step in which the invoice is made. Then the second machine skips it.</p>
</details>
