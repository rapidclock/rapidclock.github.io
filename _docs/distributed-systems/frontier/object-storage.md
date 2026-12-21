---
title: Databases on Object Storage
description: Why so many systems built since 2020 keep their data in S3 and run almost nothing else that holds state. Separating compute from storage, and how one conditional write stands in for a consensus cluster.
kind: concept
level: Advanced
time: 21 min
as_of: 2026-12
prereqs:
  - /distributed-systems/consensus/locks-and-leases/
  - /distributed-systems/scaling/the-log/
next:
  - /distributed-systems/frontier/durable-execution/
  - /distributed-systems/frontier/state-of-the-field/
papers:
  - verbitski-2017
  - dageville-2016
  - armbrust-2020
---

## The problem

The classic distributed database is **shared-nothing**. Each node has its own disks, and the database software keeps three copies of everything, using the [replication](/distributed-systems/replication/leader-follower/) and [consensus](/distributed-systems/consensus/raft-in-production/) machinery from earlier stages. It works, and it has costs:

- Compute and storage grow together. More data means more machines, even when CPUs sit idle.
- Replacing a failed node means copying its data, which takes hours.
- You operate a stateful cluster. Upgrades, rebalancing and disk failures are yours.

Meanwhile every cloud already runs a storage service that keeps data safely across several data centers, has no capacity limit and costs little: **object storage**, such as Amazon S3. The question that reshaped data systems is why a database should replicate data itself when it can rent that.

## Building the idea

### Step 1: Separate compute from storage

Put the data in a shared storage service. Make the database nodes **stateless**: they hold caches, not the only copy of anything.

- Add compute for a heavy query and remove it afterwards.
- A crashed node is replaced in seconds. There is nothing to copy.
- Storage grows on its own, billed by the gigabyte.

Snowflake built an analytical database this way from 2012. Amazon Aurora did the same for transactional workloads, with a storage service designed for the purpose. Aurora's summary of its design: **the log is the database**. The database node ships only its log records to storage, and the storage layer builds the data pages from them. Aurora's storage keeps six copies across three zones and uses a [quorum](/distributed-systems/replication/quorums/): four of six to write, three of six to read.

### Step 2: Object storage has awkward manners

- **Each request is slow.** Tens of milliseconds, against microseconds for a local disk.
- **Each request costs money.** Millions of tiny writes are expensive.
- **Objects cannot be edited.** You replace the whole object or nothing. There is no append.

So systems on object storage all look alike in one respect. They **batch** many small writes into large immutable files, merge files in the background, and keep hot data in memory or on local disk as a cache.

### Step 3: The missing piece was coordination

Immutable files are easy to share. The difficulty is the metadata: the list of which files make up the current state. Two writers updating that list at once is the [lost update](/distributed-systems/concurrency/threads-and-races/) from the concurrency stage.

For years the answer was a separate coordination system beside the object store. Two changes to S3 removed the need:

- **December 2020.** S3 became strongly consistent. A read after a write always sees the write.
- **2024.** S3 added **conditional writes**: create this object only if it does not exist, and replace this object only if it is still the version I read.

A conditional write is [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/) on an object. As the page on [consensus after Raft](/distributed-systems/consensus/after-raft/) explained, compare-and-swap is enough for any number of processes to agree. The object store runs the consensus protocol inside, and you borrow its result with one HTTP header. Google's and Microsoft's object stores offered similar preconditions earlier.

### Step 4: The pattern

Nearly every system in this family commits the same way:

```text
1. write new data as new immutable files       nobody can see them yet
2. read the manifest (the list of live files) and its version
3. build a new manifest that adds the new files
4. replace the manifest only if its version is unchanged
5. if that fails, someone else committed first: go back to step 2
```

Step 4 is the commit. Before it, the new files are invisible. After it, they are part of the database, for every reader, at once. This is **optimistic concurrency control**: assume no conflict, check at the end, retry if wrong.

The same compare-and-swap gives leader election and [fencing](/distributed-systems/consensus/locks-and-leases/). A writer puts its epoch number in the manifest, and a deposed writer's next commit fails the version check.

### Step 5: What is built this way

- **Table formats.** Apache Iceberg and Delta Lake define a table as data files plus a metadata pointer that is swapped atomically. Any engine can read and write the same tables.
- **Logs.** WarpStream, and Kafka's own "diskless topics" proposal accepted in March 2026, write record batches to object storage. Brokers hold no data, and a small coordinator assigns offsets. This removes the cost of replicating between zones, a large part of a Kafka bill.
- **Storage engines.** SlateDB is a log-structured key-value store that lives entirely in object storage, meant to be embedded in other systems.
- **Search.** turbopuffer and similar engines serve vector and text search from indexes in object storage, with caches in front.
- **Transactional databases.** Neon runs PostgreSQL over a custom storage layer backed by object storage, with compute that scales to zero.

### Step 6: The trade

You gain elasticity, low cost and far less to operate. You pay in **latency**: a durable write waits for an object store request, typically tens to a few hundred milliseconds unless writes are grouped or a low-latency storage class is used. That is fine for logs, analytics and search. For a database that must commit in a millisecond, it is not, and those systems keep a fast replicated log in front of the object store.

## What people get wrong

- **"Object storage is a slow disk."** A disk lets you change a block in place and costs nothing per operation. An object store replaces whole objects, charges per request and takes tens of milliseconds. Designs that treat it as a disk are slow and expensive. Designs that batch into large immutable files are neither.
- **"Stateless compute means no state."** It means no state that cannot be rebuilt. The caches on those nodes are what make the system fast, and a fleet restarted cold can be too slow to serve.
- **"The data files are the table."** The manifest is the table. A file that no manifest points to is not part of anything, however much data it holds, which is what makes the swap of one small object an atomic commit.
- **"Conditional writes are a convenience."** They are the coordination mechanism. Without them, two writers silently overwrite each other's manifest and data disappears with no error.
- **"Optimistic concurrency scales to any number of writers."** Every commit to one table races for the same manifest. With many writers most attempts fail and retry, so systems funnel commits through a single writer or batch them.
- **"Separating compute and storage removes replication and consensus."** It moves them into the storage service, which runs both for you. What you have stopped doing is operating them.

## Try it yourself

{% include viz.html type="cas-manifest" %}

Two writers and an object store holding data files and one manifest with a version number.

1. With **conditional writes off**, have both writers read the manifest, then both commit. One writer's file is missing from the final manifest though it exists in the bucket.
2. Turn **conditional writes on** and repeat. The second commit is refused, the writer re-reads and tries again, and both files end up listed.
3. Start a reader in the middle of a commit. It sees the old manifest or the new one, never a mixture.
4. Run the **zombie writer** scenario: a writer pauses, a new one takes over with a higher epoch, and the old one's commit fails.

## Build it by hand

You will build an object store with conditional writes, and on top of it a table whose list of data files lives in one small object, the manifest. Two writers will commit at the same moment. Without the conditional write one of them loses its work without any error. With it, both succeed.

### Build 1: A bucket

An object store maps names to blobs of bytes. The one feature that matters here: every object has an **etag**, a version marker that changes on each write.

```python
class ObjectStore:
    """A bucket. Every object has an etag that changes on each write."""

    def __init__(self) -> None:
        self.objects: dict[str, tuple[int, list[str]]] = {}  # key -> (etag, body)

    def get(self, key: str) -> tuple[int, list[str]]:
        return self.objects.get(key, (0, []))
```

A missing object reads as etag 0 with an empty body, which keeps the code short.

### Build 2: A write with a condition

```python
    def put(self, key: str, body: list[str], if_match: int | None = None) -> bool:
        etag, _ = self.get(key)
        if if_match is not None and if_match != etag:
            return False  # 412 Precondition Failed: it changed since you read it
        self.objects[key] = (etag + 1, body)
        return True
```

A plain `put` always overwrites. With `if_match` the caller says: write this only if the object's etag is still the one I read. If it has changed, the store refuses, and the caller knows someone else got there first. This is compare-and-swap offered by the storage service, the same primitive as on the [after Raft page](/distributed-systems/consensus/after-raft/). Real stores answer a failed condition with HTTP status 412.

The check and the write must be atomic inside the store. Here that is trivially true. In S3 it is the provider's job, and its arrival in 2024 is what made this whole design practical.

### Build 3: The commit protocol

A table is a set of data files plus a **manifest**, an object listing which files belong to the table. Readers read the manifest first, then the files it names.

```python
def commit(store: ObjectStore, new_file: str, conditional: bool, stale_read: tuple[int, list[str]] | None = None) -> int:
    """Add a data file to the table. Returns the number of attempts."""
    store.put(f"data/{new_file}", ["rows"])  # written, and not yet visible
    attempts = 0
    while True:
        attempts += 1
        etag, files = stale_read or store.get("manifest")
        stale_read = None  # after a failed attempt, read again
        if store.put("manifest", [*files, new_file], if_match=etag if conditional else None):
            return attempts
```

Two phases. First the data file is uploaded under a new name. Nothing refers to it yet, so no reader can see it. Then the writer reads the manifest, adds its file to the list and writes the manifest back. That single manifest write is the commit: the instant at which the new file becomes part of the table.

The loop is what makes it safe. If the conditional write is refused, another writer committed in between. Read the manifest again, which now includes their file, add yours and try again.

`stale_read` lets the test hand a writer a manifest it read earlier, to create the race.

### Build 4: Two writers race

```python
for conditional in (False, True):
    store = ObjectStore()
    store.put("manifest", ["file-0"])
    snapshot = store.get("manifest")  # writers A and B both read the manifest now
    tries_a = commit(store, "file-A", conditional, stale_read=snapshot)
    tries_b = commit(store, "file-B", conditional, stale_read=snapshot)
    mode = "conditional put" if conditional else "plain put"
    print(f"{mode:16} A: {tries_a} attempt(s), B: {tries_b} attempt(s), manifest: {store.get('manifest')[1]}")
```

Both writers read the manifest when it lists only `file-0`. With plain writes, A writes `[file-0, file-A]` and then B writes `[file-0, file-B]` over it. A's data file still sits in the bucket, but no manifest names it, so for every reader it does not exist. A was told its commit succeeded.

With conditional writes, B's first attempt is refused because the etag moved. B reads again, sees A's file, and writes `[file-0, file-A, file-B]`.

### Check it

- Plain: the manifest ends without `file-A`. Conditional: all three files, and B took 2 attempts.
- A reader that calls `get("manifest")` at any moment sees a complete list, the old or the new, never a partial one.
- Break it on purpose: implement the conditional put on the client side, as `get`, compare, then plain `put`. Interleave two writers between the compare and the put and the lost update is back. The check has to happen inside the store.

### Take it further

1. Add a reader that takes a snapshot: read the manifest once and read only the files it lists, however long the query runs. Commit during the read and confirm the reader's view does not change. That is [snapshot isolation](/distributed-systems/transactions/isolation/) built from immutable files.
2. Add an epoch to the manifest for fencing a zombie writer. A new writer bumps the epoch, and a writer that finds a higher epoch than its own stops for good.
3. Garbage-collect orphans: data files that no manifest names, left behind by writers that crashed before committing. Decide how old a file must be before it is safe to delete, and why.
4. The manifest grows with every commit. Split it into a small root object pointing at immutable manifest pieces, which is roughly how Apache Iceberg and Delta Lake stay fast.
5. Run it against real storage: S3 with `If-Match` and `If-None-Match`, or a local MinIO server.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
commit(new_file):
    put new_file                                   invisible until listed
    loop:
        (manifest, etag) = get("manifest")
        new_manifest = manifest + [new_file]
        ok = put("manifest", new_manifest, if_match = etag)
        if ok: return
        otherwise someone else committed first: go round again
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
class ObjectStore:
    """A bucket. Every object has an etag that changes on each write."""

    def __init__(self) -> None:
        self.objects: dict[str, tuple[int, list[str]]] = {}  # key -> (etag, body)

    def get(self, key: str) -> tuple[int, list[str]]:
        return self.objects.get(key, (0, []))

    def put(self, key: str, body: list[str], if_match: int | None = None) -> bool:
        etag, _ = self.get(key)
        if if_match is not None and if_match != etag:
            return False  # 412 Precondition Failed: it changed since you read it
        self.objects[key] = (etag + 1, body)
        return True


def commit(store: ObjectStore, new_file: str, conditional: bool, stale_read: tuple[int, list[str]] | None = None) -> int:
    """Add a data file to the table. Returns the number of attempts."""
    store.put(f"data/{new_file}", ["rows"])  # written, and not yet visible
    attempts = 0
    while True:
        attempts += 1
        etag, files = stale_read or store.get("manifest")
        stale_read = None  # after a failed attempt, read again
        if store.put("manifest", [*files, new_file], if_match=etag if conditional else None):
            return attempts


if __name__ == "__main__":
    for conditional in (False, True):
        store = ObjectStore()
        store.put("manifest", ["file-0"])
        snapshot = store.get("manifest")  # writers A and B both read the manifest now
        tries_a = commit(store, "file-A", conditional, stale_read=snapshot)
        tries_b = commit(store, "file-B", conditional, stale_read=snapshot)
        mode = "conditional put" if conditional else "plain put"
        print(f"{mode:16} A: {tries_a} attempt(s), B: {tries_b} attempt(s), manifest: {store.get('manifest')[1]}")
```

</div>
</div>

Output:

```text
plain put        A: 1 attempt(s), B: 1 attempt(s), manifest: ['file-0', 'file-B']
conditional put  A: 1 attempt(s), B: 2 attempt(s), manifest: ['file-0', 'file-A', 'file-B']
```

With a plain put, writer B overwrites the manifest using what it read earlier, and `file-A` drops out of the table while still sitting in the bucket. With a conditional put, B's first attempt is refused, it reads the current manifest and its second attempt succeeds.

## Where it shows up

- **Analytics.** Snowflake, BigQuery, Databricks and the open lakehouse stack of Iceberg or Delta tables read by Spark, Flink, Trino or DuckDB.
- **Streaming.** WarpStream, Confluent's and Redpanda's object-storage tiers, and upstream Kafka's diskless topics.
- **Operational databases.** Aurora, Neon and other "serverless" databases that scale compute to zero.
- **Search and vectors.** Engines that keep indexes in object storage and bring them into cache on demand.
- **Managed table services.** Cloud providers now offer table and vector storage as features of the object store itself.

## The papers

{% include paper.html id="verbitski-2017" %}

{% include paper.html id="dageville-2016" %}

{% include paper.html id="armbrust-2020" %}

## Limits

- **Latency.** A commit is at least one object store round trip. Low-latency systems still need a replicated log on fast disks in front.
- **Request pricing.** Costs are per request as well as per gigabyte. Designs that issue many small reads or writes get expensive quickly, so batching matters.
- **Garbage.** Files written by commits that lost the race, or made obsolete by merges, must be found and deleted without removing anything a slow reader still needs.
- **Cold caches.** A fresh compute node has an empty cache and is slow until it warms. After a large failover that can become an [overload trigger](/distributed-systems/operations/overload/).
- **One dependency.** Your availability is now at most that of the object store and its region.

## Check yourself

<details class="check">
<summary>Two writers each add a file to a table by reading the manifest and writing it back with a plain put. Which earlier page's bug is this, and what is lost?</summary>
<p>It is the lost update from the first concurrency page: read, modify, write, with another writer in between. The second writer's manifest does not list the first writer's file, so that data is silently missing from the table.</p>
</details>

<details class="check">
<summary>A writer has uploaded its data files and then crashes before swapping the manifest. What do readers see, and what is left behind?</summary>
<p>Readers see the table exactly as it was. The commit never happened, because the manifest swap is the commit point. The uploaded files remain in the bucket as unreferenced garbage for a clean-up job to remove.</p>
</details>

<details class="check">
<summary>Why can a system built this way run with no consensus cluster of its own?</summary>
<p>The conditional write is a compare-and-swap, which is enough to decide a single winner among any number of writers. The object store implements that operation with its own internal replication and consensus, so the system above inherits the agreement without running the protocol.</p>
</details>

<details class="check">
<summary>A service writes 2,000 small records a second. Compare storing each as its own object with batching one second of records per object, if each write request takes 50 ms and requests are billed individually.</summary>
<p>One object per record is 2,000 billed requests a second, about 170 million a day, and each record still waits 50 ms. Batching is one request a second, 86,400 a day, two thousand times fewer. The cost is latency: a record may wait up to a second for its batch before it is durable. Every system on object storage makes some version of this trade.</p>
</details>

<details class="check">
<summary>Aurora's storage keeps six copies across three zones, needing four to write and three to read. A whole zone fails, and then one more storage node. Can it still read? Can it still write?</summary>
<p>A zone holds two copies, so after the zone failure four remain: writes and reads both continue. After one more node, three remain. Reads still have their quorum of three, so no data is lost and the missing copies can be rebuilt, and writes pause until a fourth copy is restored. The numbers were chosen for exactly this case.</p>
</details>
