---
title: Transactions and Isolation Levels
description: What a transaction promises, the anomalies that appear when transactions overlap, and how snapshot isolation and serializability differ. The single-database groundwork for distributed transactions.
kind: concept
level: Intermediate
time: 22 min
prereqs:
  - /distributed-systems/concurrency/threads-and-races/
next:
  - /distributed-systems/transactions/two-phase-commit/
papers:
  - berenson-1995
  - cahill-2008
---

## The problem

Moving 100 from account A to account B takes two writes: subtract from A, add to B.

- If the database crashes between them, 100 has vanished.
- If another request sums all balances between them, the total is 100 short.

Both are versions of the [lost updates and races](/distributed-systems/concurrency/threads-and-races/) from the concurrency stage, now with a crash thrown in. A **transaction** groups several operations so that they behave as one. Before spreading transactions across machines, you need to know exactly what one database promises, because the promise comes in several strengths and the default is rarely the strongest.

## Building the idea

### Step 1: ACID in four lines

- **Atomicity.** All of the transaction's writes happen, or none do. A crash halfway leaves no trace.
- **Consistency.** The transaction moves the data from one valid state to another. This is mostly your application's job.
- **Isolation.** Transactions running at the same time do not interfere.
- **Durability.** Once committed, the data survives a crash.

Isolation is the subtle one, and the rest of this page is about it.

### Step 2: The ideal is serializability

**Serializable** isolation means: whatever actually happened, the result is the same as if the transactions had run one at a time, in some order. You can reason about each transaction as if it were alone.

It is also the most expensive level, so databases offer weaker ones, and most use a weaker one by default.

### Step 3: Read committed

A transaction only sees data that has been committed. You never read another transaction's half-finished work.

What can still go wrong: you read a balance of 100, someone else commits a change, you read it again and get 50. And two transactions that each read a value, compute and write back can still lose an update.

### Step 4: Snapshot isolation

Each transaction sees the database **as it was at the moment the transaction started**, as if it had a private photograph. Other transactions' later commits are invisible to it.

This is done with **multi-version concurrency control (MVCC)**. The database never overwrites a row. Each write adds a new version stamped with its commit time. A reader with start time `t` is given the newest version no later than `t`. Readers never block writers, and writers never block readers.

To prevent lost updates, when two overlapping transactions write the **same row**, the second to commit is aborted. First committer wins.

### Step 5: Write skew, the hole in snapshot isolation

Two doctors, Alice and Bob, are on call. The rule is that at least one doctor must be on call. Both feel ill and press "go off call" at the same moment.

```text
Alice's transaction:                 Bob's transaction:
  count doctors on call -> 2           count doctors on call -> 2
  2 >= 2, so allowed                   2 >= 2, so allowed
  set alice.on_call = false            set bob.on_call = false
  commit                               commit
```

Each read a consistent snapshot. Each wrote a **different row**, so there is no write-write conflict and both commit. Nobody is on call.

No serial order produces that result. Whoever went second would have counted 1 and been refused. This anomaly is **write skew**: two transactions read overlapping data, make decisions based on it, and write different rows.

### Step 6: Getting to serializable

Three techniques are in use:

- **Two-phase locking.** Readers lock what they read and writers lock what they write, and locks are held until commit. Correct and old. Readers and writers block each other, and [deadlocks](/distributed-systems/concurrency/locks-and-deadlock/) appear.
- **Serializable snapshot isolation (SSI).** Run under snapshot isolation, and also track what each transaction **read**. If a transaction's reads were made stale by a concurrent commit in a dangerous pattern, abort it. Optimistic: nobody waits, and some transactions retry.
- **Actually run one at a time.** If transactions are short and the data fits in memory, a single thread executing them in order is serializable by construction and surprisingly fast.

### Step 7: Two words, again

**Serializability** concerns groups of operations and allows any serial order. **[Linearizability](/distributed-systems/replication/consistency-models/)** concerns single operations and respects real time. A system offering both is **strictly serializable**: transactions appear to run one at a time, in an order consistent with the clock on the wall. That is the strongest guarantee you will meet, and the target of the [distributed SQL](/distributed-systems/transactions/distributed-sql/) databases.

## Try it yourself

{% include viz.html type="isolation" %}

Two transactions side by side, with the table of rows between them. You choose which transaction takes the next step.

1. Load **Lost update** under **read committed**. Interleave the steps to lose a write.
2. Switch to **snapshot isolation**. The second commit is now aborted.
3. Load **Doctors on call** under snapshot isolation. Step both transactions to commit and read the final table.
4. Switch to **serializable** and repeat. Watch the second transaction abort, with the reason shown.
5. Open the **versions** panel to see each row's history and which version each transaction reads.

## Build it by hand

You will build a small multi-version store and transactions that read from a snapshot, reproduce the two-doctors anomaly under snapshot isolation, and then stop it with one extra check at commit. This is the mechanism inside PostgreSQL and most modern databases, cut down to forty lines.

### Build 1: Keep every version

A normal dictionary overwrites. A **multi-version** store appends: each key holds a list of `(commit time, value)` pairs, oldest first. Nothing is ever changed in place.

```python
class Store:
    def __init__(self, data: dict[str, bool]) -> None:
        self.versions = {key: [(0, value)] for key, value in data.items()}  # (commit time, value)
        self.clock = 0
```

`clock` is a counter that goes up by one for each commit. It gives every commit a position in a single order.

### Build 2: Read as of a moment

With versions kept, you can ask what a key's value was at any past time.

```python
    def read(self, key: str, at: int) -> bool:
        return next(value for commit, value in reversed(self.versions[key]) if commit <= at)

    def latest(self) -> dict[str, bool]:
        return {key: versions[-1][1] for key, versions in self.versions.items()}
```

`read` walks the versions newest first and returns the first one committed at or before `at`. This one function is what a **snapshot** is: a view of the whole store as of one moment, however many commits happen afterwards.

### Build 3: A transaction

A transaction notes the clock when it starts, and that number is its snapshot. It also records which keys it read and holds its writes privately until commit.

```python
class Transaction:
    def __init__(self, store: Store) -> None:
        self.store = store
        self.start = store.clock  # my snapshot
        self.reads: set[str] = set()
        self.writes: dict[str, bool] = {}

    def read(self, key: str) -> bool:
        self.reads.add(key)
        return self.writes[key] if key in self.writes else self.store.read(key, self.start)

    def write(self, key: str, value: bool) -> None:
        self.writes[key] = value
```

Reads come from the snapshot, unless the transaction has itself written the key, in which case it sees its own write. Writes go into a private buffer and are invisible to everyone else. Recording `reads` costs almost nothing now and pays off in Build 5.

### Build 4: Commit under snapshot isolation

At commit, the transaction checks whether anyone else got in first.

```python
    def commit(self, serializable: bool) -> bool:
        to_check = set(self.writes) | (self.reads if serializable else set())
        if any(self.store.versions[key][-1][0] > self.start for key in to_check):
            return False  # something I depend on changed after my snapshot
        self.store.clock += 1
        for key, value in self.writes.items():
            self.store.versions[key].append((self.store.clock, value))
        return True
```

Ignore `serializable` for a moment and take it as False, so `to_check` is the keys this transaction wrote. `versions[key][-1][0]` is the commit time of the newest version of a key. If that is later than my start, another transaction changed something I am about to overwrite. I abort, and the first committer wins. Otherwise the clock advances and my writes become new versions, all with the same commit time, which is what makes them appear at once.

This catches lost updates: two transactions that write the *same* key.

### Build 5: The anomaly it misses

```python
def go_off_call(txn: Transaction, doctor: str) -> None:
    on_call = sum(txn.read(name) for name in ("alice", "bob"))
    if on_call >= 2:  # the rule: someone must stay on call
        txn.write(doctor, False)
```

Each doctor's transaction reads both rows, checks the rule, and writes only its own row.

```python
for serializable in (False, True):
    store = Store({"alice": True, "bob": True})
    t1, t2 = Transaction(store), Transaction(store)  # both start from the same snapshot
    go_off_call(t1, "alice")
    go_off_call(t2, "bob")
    results = [t1.commit(serializable), t2.commit(serializable)]
    level = "serializable" if serializable else "snapshot isolation"
    print(f"{level:18} commits: {results}  on call now: {store.latest()}")
```

Under snapshot isolation both read "two on call", both pass the check, and they write *different* keys. Neither write conflicts with the other, both commit, and nobody is on call. Each transaction was correct on its own snapshot. Together they broke a rule that each one checked. That is **write skew**.

### Build 6: Close the gap

Now read the `serializable` branch of `commit`. It adds the keys the transaction *read* to the check. The second doctor's transaction read alice's row, which the first has since changed, so the decision it made is based on stale facts and it aborts. On retry it would see one doctor on call and refuse.

One extra set in the comparison is the difference between the two isolation levels.

### Check it

- Snapshot isolation: commits `[True, True]`, nobody on call. Serializable: `[True, False]`, one doctor on call.
- Start a transaction, commit a change from another, then read in the first. It must still see the old value.
- Break it on purpose: make `Transaction.read` call `store.read(key, store.clock)`, the latest value instead of the snapshot. Read the same key twice in one transaction with a commit in between and get two different answers. That is the non-repeatable read of the weaker "read committed" level.

### Take it further

1. Reproduce a lost update: two transactions read a balance, add 10 and write it back. Run it with the conflict check removed, then restored.
2. Add a retry loop around a transaction body, since under these schemes aborting and retrying is normal operation, not an error.
3. The serializable check here aborts more than it needs to. Read Cahill's paper and track the two kinds of read-write dependency it describes, aborting only when one transaction has both.
4. Add garbage collection: versions older than the oldest running transaction's snapshot can be deleted, keeping one. Work out why a single long-running transaction makes the store grow.

## In code

A small multi-version store. Under snapshot isolation it checks only the rows a transaction wrote. In serializable mode it also checks the rows the transaction read.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
begin:   start = current commit counter

read(key):
    remember key in my read set
    return the newest version of key with commit time <= start

write(key, value):
    keep it in my private write set

commit:
    check = my write set                      (snapshot isolation)
            plus my read set                  (serializable)
    if any key in check has a version newer than start: abort
    commit counter += 1
    add my writes as new versions stamped with the counter
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Store:
    def __init__(self, data: dict[str, bool]) -> None:
        self.versions = {key: [(0, value)] for key, value in data.items()}  # (commit time, value)
        self.clock = 0

    def read(self, key: str, at: int) -> bool:
        return next(value for commit, value in reversed(self.versions[key]) if commit <= at)

    def latest(self) -> dict[str, bool]:
        return {key: versions[-1][1] for key, versions in self.versions.items()}


class Transaction:
    def __init__(self, store: Store) -> None:
        self.store = store
        self.start = store.clock  # my snapshot
        self.reads: set[str] = set()
        self.writes: dict[str, bool] = {}

    def read(self, key: str) -> bool:
        self.reads.add(key)
        return self.writes[key] if key in self.writes else self.store.read(key, self.start)

    def write(self, key: str, value: bool) -> None:
        self.writes[key] = value

    def commit(self, serializable: bool) -> bool:
        to_check = set(self.writes) | (self.reads if serializable else set())
        if any(self.store.versions[key][-1][0] > self.start for key in to_check):
            return False  # something I depend on changed after my snapshot
        self.store.clock += 1
        for key, value in self.writes.items():
            self.store.versions[key].append((self.store.clock, value))
        return True


def go_off_call(txn: Transaction, doctor: str) -> None:
    on_call = sum(txn.read(name) for name in ("alice", "bob"))
    if on_call >= 2:  # the rule: someone must stay on call
        txn.write(doctor, False)


if __name__ == "__main__":
    for serializable in (False, True):
        store = Store({"alice": True, "bob": True})
        t1, t2 = Transaction(store), Transaction(store)  # both start from the same snapshot
        go_off_call(t1, "alice")
        go_off_call(t2, "bob")
        results = [t1.commit(serializable), t2.commit(serializable)]
        level = "serializable" if serializable else "snapshot isolation"
        print(f"{level:18} commits: {results}  on call now: {store.latest()}")
```

</div>
</div>

Output:

```text
snapshot isolation commits: [True, True]  on call now: {'alice': False, 'bob': False}
serializable       commits: [True, False]  on call now: {'alice': False, 'bob': True}
```

Under snapshot isolation both transactions commit and nobody is on call. In serializable mode the second sees that a row it read has changed, and aborts. The application retries it, and on the retry it counts one doctor and refuses.

## The papers

{% include paper.html id="berenson-1995" %}

The SQL standard of 1992 defined isolation levels by listing three anomalies that each level forbids. This paper, by a group that included Jim Gray, showed that the definitions were ambiguous and incomplete. It gives precise ones, names anomalies the standard missed, including write skew, and defines **snapshot isolation**, which several products already implemented under misleading names. The table in section 4 that lines up every level against every anomaly is the most useful single page. It is still the best way to see why "repeatable read" means different things in different databases.

{% include paper.html id="cahill-2008" %}

For years the choice was between snapshot isolation, which is fast with anomalies, and locking, which is correct and slow. Michael Cahill's paper showed a third way. Every snapshot isolation anomaly involves a particular pattern of two consecutive read-write dependencies between concurrent transactions. Detect that pattern at run time and abort one of the transactions, and you get full serializability with most of the speed. PostgreSQL adopted the technique in version 9.1, in 2011.

## Where it shows up

- **PostgreSQL** defaults to read committed. Its "repeatable read" is snapshot isolation, and its "serializable" is SSI.
- **MySQL (InnoDB)** defaults to repeatable read, with its own mixture of snapshots and locks.
- **Oracle**'s "serializable" level is snapshot isolation, so write skew is possible.
- **CockroachDB** defaults to serializable. **Google Spanner** and **FoundationDB** are strictly serializable.
- **Redis** and **VoltDB** execute commands or transactions one at a time on a single thread.

## Limits

- **The default level is probably weaker than you assume.** Check it. Most applications run at read committed and contain races nobody has noticed yet.
- **Read-modify-write in application code is a lost update waiting to happen.** Loading an object, changing it and saving it, as object-relational mappers encourage, is unsafe at read committed. Use an atomic update, a version check, or `SELECT ... FOR UPDATE`.
- **Serializable means retries.** Optimistic schemes abort transactions under contention. Your code must catch the serialization failure and run the transaction again.
- **Long transactions hurt everyone.** They hold locks or keep old versions alive, and they are the ones most likely to be aborted.
- **Isolation stops at the database.** A transaction cannot cover an email sent or an HTTP call made in the middle of it.

## Check yourself

<details class="check">
<summary>Under snapshot isolation, two transactions each read the same row and then write that row. What happens at commit?</summary>
<p>The first to commit succeeds. The second is aborted, because the row it wrote has a newer committed version than its snapshot. That prevents a lost update.</p>
</details>

<details class="check">
<summary>Why does snapshot isolation not catch the two doctors?</summary>
<p>The transactions write different rows, so the write-write check finds no conflict. The conflict is between what each one read and what the other wrote, and snapshot isolation does not look at reads.</p>
</details>

<details class="check">
<summary>A seat-booking transaction checks that no booking exists for seat 14C, then inserts one. Two customers do this at once under snapshot isolation. What happens, and name one fix.</summary>
<p>Both see no booking and both insert a new row. Different rows, so both commit and the seat is double-booked. This is write skew. Fixes: run at serializable, or give the database something to conflict on, such as a unique constraint on (flight, seat).</p>
</details>
