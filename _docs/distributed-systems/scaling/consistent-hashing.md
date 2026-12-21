---
title: Consistent Hashing
description: Place keys and machines on a ring so that adding or removing a machine moves only a small share of the keys. Virtual nodes, replication around the ring, and simpler modern alternatives.
kind: concept
level: Intermediate
time: 18 min
prereqs:
  - /distributed-systems/scaling/partitioning/
next:
  - /distributed-systems/scaling/gossip/
  - /distributed-systems/replication/quorums/
papers:
  - karger-1997
---

## The problem

Four cache servers sit in front of your database. A client chooses one with `hash(key) % 4`. One server dies. The client switches to `hash(key) % 3`, and three quarters of all keys now map to a different server, where they are not cached.

Every one of those requests falls through to the database at once. The cache was there to protect the database from exactly this load.

You want a scheme where losing one server of four disturbs about a quarter of the keys, the ones that were on the lost server, and leaves the rest alone.

## Building the idea

### Step 1: Hash the machines too

The scheme that does this is called **consistent hashing**. Picture the whole output range of the hash function bent into a circle. Hash each **server's name** to a point on the circle. Hash each **key** to a point on the same circle.

A key belongs to the first server found by walking clockwise from the key's point.

```text
            server A
          .          .
     key 1            key 2
       .                 .
   server C           server B
          .          .
             key 3
```

Key 2 walks clockwise and reaches B. Key 3 reaches C. Key 1 reaches A.

### Step 2: Change one server, move one arc

Remove server B. The only keys affected are those between B and the server before it. They now continue clockwise to the next server. Every other key keeps its server.

Add a server and the reverse happens: it takes over one arc from its clockwise neighbour. On average, a change moves `1 / N` of the keys, which is the minimum possible.

### Step 3: The ring is lumpy

With four servers at random points, the arcs are very unequal. One server may own half the circle. And when a server leaves, **all** its load lands on a single neighbour, which may then fail too.

### Step 4: Virtual nodes

Place each server on the ring many times, at a hundred or more points, by hashing `"A#1"`, `"A#2"` and so on. Each point is a **virtual node**.

Now every server owns many small arcs scattered around the ring. The shares even out, by the law of large numbers. When a server leaves, its arcs go to many different servers, each taking a little. A more powerful machine can be given more points.

### Step 5: Replicas come from the ring

To keep three copies of a key, walk clockwise from the key and take the first three **distinct physical servers**. That list is the key's **preference list**. This is how [Dynamo-style stores](/distributed-systems/replication/quorums/) choose where replicas live.

### Step 6: Alternatives worth knowing

- **Rendezvous hashing.** For a key, compute `hash(server, key)` for every server and pick the highest score. No ring and no virtual nodes, with the same minimal-movement property. It costs one hash per server on each lookup, which is fine for tens of servers.
- **Jump consistent hash.** A tiny function that maps a key to one of `N` buckets using no memory. Buckets can only be added or removed at the end, so it suits numbered shards more than named servers.
- **Bounded loads.** Plain consistent hashing can still overload a server with a popular key. This variant caps each server at a little above the average and sends overflow to the next one. Load balancers such as HAProxy offer it.

## What people get wrong

- **"Consistent hashing balances load."** Its promise is about *movement*: a change disturbs only the keys it must. Balance comes from virtual nodes, and even then only on average and only across keys, not traffic.
- **"The ring is the network."** The ring is a number line with its ends joined. Neighbours on it have nothing to do with racks, regions or network distance, which is why replica placement usually adds its own rule for those.
- **"The hash here is the hash from my language's dictionary."** It must give the same value on every machine and in every run, for ever. Many built-in hashes are seeded per process, and changing hash function later moves every key.
- **"When a server leaves, its keys are redistributed."** Its *ownership* is. The data was on the departed machine. The new owners start empty for those keys unless replicas already hold them or something copies them over.
- **"One point per server is the scheme, and virtual nodes are a tweak."** With one point each, shares are wildly uneven and a failure dumps a whole server's load on one neighbour. In practice the scheme without many points per server is not usable.
- **"Walking clockwise for three replicas gives three machines."** Three *points* may belong to one machine. The walk has to skip points whose server it has already taken.

## Try it yourself

{% include viz.html type="hash-ring" %}

A ring with servers as large dots and keys as small ones, coloured by owner.

1. With one point per server, look at how uneven the arcs are. The bar chart shows each server's share.
2. Press **Remove server**. Only one colour changes, and one neighbour takes all of it.
3. Raise **Virtual nodes** to 8, then 64. Watch the shares even out.
4. Remove a server again. Its keys now scatter among all the others.
5. Set **Replicas** to 3 and click a key to see its preference list. Notice that it skips repeated points of the same server.

## Build it by hand

You will build a hash ring with virtual nodes in about fifteen lines, measure how evenly it spreads keys and how few move when a server joins, and then build the main alternative in one line.

### Build 1: Positions on a ring

Hash servers and keys with the same function. Think of the output range bent into a circle. A fixed hash function is needed for the same reason as on the [partitioning page](/distributed-systems/scaling/partitioning/): every client must compute the same positions.

```python
def h(text: str) -> int:
    return int(hashlib.md5(text.encode()).hexdigest(), 16)
```

### Build 2: The ring's data

The ring is a sorted list of positions, plus a dictionary saying which server each position belongs to.

```python
class Ring:
    def __init__(self, vnodes: int) -> None:
        self.vnodes = vnodes
        self.points: list[int] = []  # sorted positions on the ring
        self.owner: dict[int, str] = {}
```

Keeping the list sorted is what makes a lookup fast. `vnodes` is how many positions each server gets. Start by thinking of it as 1.

### Build 3: Add a server

```python
    def add(self, server: str) -> None:
        for i in range(self.vnodes):
            point = h(f"{server}#{i}")
            bisect.insort(self.points, point)
            self.owner[point] = server
```

Each server is hashed several times under slightly different names, `A#0`, `A#1` and so on, which gives it several positions scattered around the ring. These are **virtual nodes**. `bisect.insort` inserts into a sorted list at the right place so that it stays sorted.

### Build 4: Find a key's owner

A key belongs to the first server position at or after its own, going clockwise.

```python
    def lookup(self, key: str) -> str:
        i = bisect.bisect(self.points, h(key)) % len(self.points)  # wrap around
        return self.owner[self.points[i]]
```

`bisect.bisect` is a binary search: it returns the index where the key's hash would be inserted, which is the index of the next position clockwise. If the key hashes past the last position, that index equals the length of the list, and `% len(...)` wraps it round to position 0. That wrap is what makes the line a ring.

### Build 5: Measure balance and movement

```python
keys = [f"user:{i}" for i in range(20_000)]
servers = ["A", "B", "C", "D"]

for vnodes in (1, 200):
    ring = Ring(vnodes)
    for server in servers:
        ring.add(server)
    before = {k: ring.lookup(k) for k in keys}
    shares = Counter(before.values())
    ring.add("E")
    moved = [k for k in keys if ring.lookup(k) != before[k]]
    went_to_new = all(ring.lookup(k) == "E" for k in moved)
    print(
        f"{vnodes:3} point(s) per server: shares {[shares[s] * 100 // len(keys) for s in servers]}%, "
        f"adding E moves {len(moved) / len(keys):.0%}, all of them to E: {went_to_new}"
    )
```

For each setting the program records every key's owner, adds a fifth server, and looks at which keys changed owner. Three things to read off: how even the shares were before, what fraction of keys moved, and whether every moved key went to the new server.

With one point per server the arcs are whatever the hash happened to produce, and the shares are wildly uneven. With 200 points each the law of averages evens them out. In both cases only keys that the new server now owns have moved. Nothing shuffles between old servers.

### Build 6: The one-line alternative

**Rendezvous hashing** needs no ring. For each key, score every server by hashing the server and key together, and pick the highest score.

```python
def rendezvous(key: str, servers: list[str]) -> str:
    return max(servers, key=lambda server: h(f"{server}:{key}"))

moved = sum(rendezvous(k, [*servers, "E"]) != before[k] for k in keys)
print(f"rendezvous hashing: adding E moves {moved / len(keys):.0%}")
```

When a server is added, a key moves only if the new server's score beats its current best, which happens for about one key in five. The cost is that every lookup scores every server, so it suits small server lists.

### Check it

- Every moved key must end up on `E`.
- With 200 virtual nodes, each server's share should be within a few points of 25%, and about 20% of keys should move.
- Removing a server and adding it back must restore exactly the original assignment.
- Break it on purpose: drop the `% len(self.points)`. Keys that hash past the last point raise `IndexError`. Then "fix" it by clamping to the last index and see one server's share jump.

### Take it further

1. Add `remove(server)` and `preference_list(key, n)`: walk clockwise from the key and collect the first `n` *distinct* servers, skipping further virtual nodes of servers already chosen. That list is where a Dynamo-style store puts its replicas.
2. Give servers different weights by giving them different numbers of virtual nodes, and check that shares follow the weights.
3. Implement jump consistent hash from the 2014 Google paper. It needs no memory at all and about five lines, and it only supports numbering servers 0 to n - 1.
4. Plot the largest server's share against the number of virtual nodes, from 1 to 1000, to see how many you need for a given evenness.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
add(server):
    for i in 1..vnodes:
        place point hash(server + "#" + i) on the ring, owned by server

lookup(key):
    p = hash(key)
    return the owner of the first point clockwise from p
           (wrap around to the first point if you pass the end)

rendezvous(key, servers):
    return the server with the highest hash(server, key)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import bisect
import hashlib
from collections import Counter


def h(text: str) -> int:
    return int(hashlib.md5(text.encode()).hexdigest(), 16)


class Ring:
    def __init__(self, vnodes: int) -> None:
        self.vnodes = vnodes
        self.points: list[int] = []  # sorted positions on the ring
        self.owner: dict[int, str] = {}

    def add(self, server: str) -> None:
        for i in range(self.vnodes):
            point = h(f"{server}#{i}")
            bisect.insort(self.points, point)
            self.owner[point] = server

    def lookup(self, key: str) -> str:
        i = bisect.bisect(self.points, h(key)) % len(self.points)  # wrap around
        return self.owner[self.points[i]]


def rendezvous(key: str, servers: list[str]) -> str:
    return max(servers, key=lambda server: h(f"{server}:{key}"))


if __name__ == "__main__":
    keys = [f"user:{i}" for i in range(20_000)]
    servers = ["A", "B", "C", "D"]

    for vnodes in (1, 200):
        ring = Ring(vnodes)
        for server in servers:
            ring.add(server)
        before = {k: ring.lookup(k) for k in keys}
        shares = Counter(before.values())
        ring.add("E")
        moved = [k for k in keys if ring.lookup(k) != before[k]]
        went_to_new = all(ring.lookup(k) == "E" for k in moved)
        print(
            f"{vnodes:3} point(s) per server: shares {[shares[s] * 100 // len(keys) for s in servers]}%, "
            f"adding E moves {len(moved) / len(keys):.0%}, all of them to E: {went_to_new}"
        )

    before = {k: rendezvous(k, servers) for k in keys}
    moved = sum(rendezvous(k, [*servers, "E"]) != before[k] for k in keys)
    print(f"rendezvous hashing: adding E moves {moved / len(keys):.0%}")
```

</div>
</div>

Output:

```text
  1 point(s) per server: shares [3, 1, 40, 55]%, adding E moves 17%, all of them to E: True
200 point(s) per server: shares [26, 26, 26, 20]%, adding E moves 18%, all of them to E: True
rendezvous hashing: adding E moves 20%
```

With one point per server the shares are badly uneven. With 200 points they are much closer to a quarter each, and a fifth server takes about a fifth of the keys.

## Where it shows up

- **Cassandra, ScyllaDB and Riak** place data on a token ring with virtual nodes.
- **Memcached client libraries** use a ring ("ketama") so that losing a cache server costs only that server's keys.
- **Load balancers.** Google's Maglev, Envoy and HAProxy use consistent hashing to keep each connection, or each user, on the same backend as the backends change.
- **Content delivery networks** map content to cache servers this way.
- **Rendezvous hashing** is used where the server list is short, for example to pick which replica holds an object in some storage systems.

## The paper

{% include paper.html id="karger-1997" %}

## Limits

- **It balances keys, not load.** Equal numbers of keys do not mean equal traffic. One popular key can swamp its server. Use the bounded-loads variant, or handle hot keys separately.
- **Too few virtual nodes gives uneven shares.** Too many makes the ring table large and rebalancing fine-grained to the point of being slow.
- **The ring membership must be agreed.** If two clients have different lists of servers, they send the same key to different places. The list is spread by [gossip](/distributed-systems/scaling/gossip/) or kept in a [coordination service](/distributed-systems/consensus/locks-and-leases/).
- **Moving data still takes time.** Minimal movement means less to copy, not nothing. A new server is not useful until its arcs have been filled.
- **No range scans.** Like any hash scheme, neighbouring keys are scattered.

## Check yourself

<details class="check">
<summary>A ring has servers at positions 10, 40 and 75 (out of 100). Which server owns a key that hashes to 80? To 41?</summary>
<p>Walk clockwise. From 80 the next server is past the end, so wrap to the server at 10. From 41 the next server is at 75.</p>
</details>

<details class="check">
<summary>Without virtual nodes, what is the problem when a server fails, beyond the keys that move?</summary>
<p>All of the failed server's load goes to its one clockwise neighbour, which may double that neighbour's traffic and push it over too. With virtual nodes the load is split among many servers.</p>
</details>

<details class="check">
<summary>You need three replicas of each key. Walking clockwise you meet points owned by A, A, B, A, C. Which servers hold the key?</summary>
<p>A, B and C. Repeated points for the same physical server are skipped, because three copies on one machine would all be lost together.</p>
</details>

<details class="check">
<summary>A cache cluster of 20 servers loses one. Under hash % N, and under consistent hashing, roughly what share of keys now miss the cache, and why does that difference matter to the database behind it?</summary>
<p>Under modulo, going from 20 to 19 remaps about 95% of keys, so nearly every request misses at once and falls through to the database. Under consistent hashing only the dead server's keys move, about 5%. The first is an outage caused by losing one cache. The second is a small rise in load.</p>
</details>

<details class="check">
<summary>Four equal servers have one point each on the ring and the arcs happen to be 50%, 25%, 15% and 10% of the circle. What does virtual nodes with 200 points each change, and what does it leave alone?</summary>
<p>Each server's share becomes the sum of 200 small arcs, and those sums cluster tightly around 25%. If a server fails, its 200 arcs fall to many different neighbours. It leaves alone the case where one key is very popular: that key still lives on one server.</p>
</details>
