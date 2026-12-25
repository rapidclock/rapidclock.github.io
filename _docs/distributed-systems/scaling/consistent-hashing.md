---
title: Consistent Hashing
description: Place keys and machines on a ring so that adding or removing a machine moves only a small share of the keys. Virtual nodes, replication around the ring, and simpler modern alternatives.
kind: concept
level: Intermediate
time: 70 min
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

Now every server owns many small arcs scattered around the ring. Some are long and some are short, and in a sum of two hundred they cancel out, just as heads and tails do in a long row of coin throws. When a server leaves, its arcs go to many different servers, each taking a little. A more powerful machine can be given more points.

### Step 5: Replicas come from the ring

To keep three copies of a key, walk clockwise from the key and take the first three **distinct physical servers**. That list is the key's **preference list**. This is how [Dynamo-style stores](/distributed-systems/replication/quorums/) choose where replicas live.

### Step 6: Which one, and when?

There are other ways to get the same result.

- **Rendezvous hashing.** For a key, compute `hash(server, key)` for every server and pick the highest score. No ring and no virtual nodes. If a server is gone, only the keys for which it had the highest score must move. It costs one hash per server on each lookup, which is fine for tens of servers.
- **Fixed slots**, from the page about [partitioning](/distributed-systems/scaling/partitioning/). A table says which server owns which slot.
- **Jump consistent hash.** A tiny function that maps a key to one of `N` numbered buckets using no memory. Buckets can only be added or removed at the end, so it suits numbered shards more than named servers.

The first two and the ring all move only what they must. So how do you choose? Ask **who has to know where a key lives**.

| Your situation | Take |
| --- | --- |
| A database or a queue. The data is large and stays for years, somebody is in charge of the map, and you want to decide yourself which part lies where | fixed slots |
| Caches, or proxies. Every client must find the right server alone, and all it has is a list of names | rendezvous for a few dozen servers, a ring for more |
| Shards with the numbers 0 to N - 1, and new ones only ever come at the end | jump consistent hash |

A table of slots can say "this slot is busy, put it on the big machine". A ring can't, because the hash decides. In return, the ring needs no table that everybody must have.

The third row needs a function that this page doesn't build, so here it is, complete. The idea is nicer than the code. Imagine that the shards were added one after the other. Whenever the new one is number `n`, each key moves over with a chance of 1 in `n`. That is exactly the share that the new shard should have. Each key throws its own dice, which always fall the same way for the same key. So you can replay the history of a key, and the function *jumps* from one move to the next.

```python
def jump(key: int, shards: int) -> int:
    home, following = -1, 0
    while following < shards:
        home = following
        key = (key * 2862933555777941757 + 1) % 2**64  # throw the dice
        following = int((home + 1) * 2**31 / ((key >> 33) + 1))  # the next move
    return home
```

With 20,000 keys, four shards get 4,974 to 5,056 each. With a fifth one, 20% of the keys move, all of them to the new shard. But if shard 2 dies, this function can't help you. It knows no names, only "0 to N - 1".

And one thing none of them can do. If a single key is very popular, its server is busy, however the keys are placed. A variant called **bounded loads** helps a little: each server may only take a little more than the average, and what is above that goes to the next server on the ring. In exercise 3 you build it.

## What people get wrong

- **"Consistent hashing balances load."** Its promise is about *movement*: a change disturbs only the keys it must. Balance comes from virtual nodes, and even then only on average and only across keys, not traffic.
- **"The ring is the network."** The ring is a number line with its ends joined. Neighbours on it have nothing to do with racks, regions or network distance, which is why replica placement usually adds its own rule for those.
- **"The hash here is the hash from my language's dictionary."** It must give the same value on every machine and in every run, for ever. Many built-in hashes are seeded per process, and changing hash function later moves every key.
- **"When a server leaves, its data is redistributed."** Only the *ownership* is. The data was on the departed machine. The new owners start empty for those keys unless replicas already hold them or something copies them over.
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

You will build a hash ring with virtual nodes in about twenty lines. Then a server dies, as in the story at the top, and you see who gets its keys. After that a new one joins. At the end you build the main alternative in one line.

### Build 1: Positions on a ring

Hash servers and keys with the same function. Think of the output range bent into a circle. A fixed hash function is needed for the same reason as on the [partitioning page](/distributed-systems/scaling/partitioning/): every client must compute the same positions.

```python
import bisect
import hashlib
from collections import Counter


def h(text: str) -> int:
    return int(hashlib.md5(text.encode()).hexdigest(), 16)
```

### Build 2: The ring's data

The ring is a sorted list of positions, plus a dictionary saying which server each position belongs to.

```python
class Ring:
    def __init__(self, vnodes: int, servers: str = "") -> None:
        self.vnodes = vnodes
        self.points: list[int] = []  # sorted positions on the ring
        self.owner: dict[int, str] = {}
        for server in servers:
            self.add(server)
```

Keeping the list sorted is what makes a lookup fast. `vnodes` is how many positions each server gets. Start by thinking of it as 1.

### Build 3: Servers come and go

```python
    def add(self, server: str) -> None:
        for i in range(self.vnodes):
            point = h(f"{server}#{i}")
            bisect.insort(self.points, point)
            self.owner[point] = server

    def remove(self, server: str) -> None:
        self.points = [p for p in self.points if self.owner[p] != server]
```

Each server is hashed several times under slightly different names, `A#0`, `A#1` and so on, which gives it several positions scattered around the ring. These are **virtual nodes**. `bisect.insort` inserts into a sorted list at the right place so that it stays sorted. `remove` only takes the points away. Nothing else happens on the ring.

### Build 4: Find a key's owner

A key belongs to the first server position at or after its own, going clockwise.

```python
    def lookup(self, key: str) -> str:
        i = bisect.bisect(self.points, h(key)) % len(self.points)  # wrap around
        return self.owner[self.points[i]]
```

`bisect.bisect` is a binary search: it returns the index where the key's hash would be inserted, which is the index of the next position clockwise. If the key hashes past the last position, that index equals the length of the list, and `% len(...)` wraps it round to position 0. That wrap is what makes the line a ring.

### Build 5: A server dies

Now the story from the top of the page. Write down the server of every key, remove `D`, and look which keys have a new server.

```python
def report(name: str, before: list[str], after: list[str]) -> None:
    """Which keys have a new server now, and which one?"""
    moved = [new for old, new in zip(before, after) if old != new]
    where = ", ".join(f"{s} {n}" for s, n in sorted(Counter(moved).items()))
    print(f"{name:17} {len(moved) / len(before):4.0%} of the keys move: {where}")

keys = [f"user:{i}" for i in range(20_000)]
print("Server D dies. Who gets its keys?")
report("hash % N", ["ABCD"[h(k) % 4] for k in keys], ["ABC"[h(k) % 3] for k in keys])
for vnodes in (1, 200):
    ring = Ring(vnodes, "ABCD")
    before = [ring.lookup(k) for k in keys]
    ring.remove("D")
    report(f"ring, {vnodes:3} each", before, [ring.lookup(k) for k in keys])
```

Compare the three lines.

- With `hash % N`, three quarters of all keys have a new server, although only a quarter lived on `D`.
- With one point per server, only the keys of `D` move, as promised. But they were more than half of all keys, and *all of them* go to `B`. `B` had 1% of the keys a moment ago, and now it has more than half. If `D` died of too much work, `B` is next.
- With 200 points each, the keys of `D` are spread over all three survivors.

### Build 6: A server joins

```python
print("Server E joins. What does it take, and from whom?")
for vnodes in (1, 200):
    ring = Ring(vnodes, "ABCD")
    before = [ring.lookup(k) for k in keys]
    shares = Counter(before)
    print(f"  shares before: {[round(100 * shares[s] / len(keys)) for s in 'ABCD']}%")
    ring.add("E")
    report(f"ring, {vnodes:3} each", before, [ring.lookup(k) for k in keys])
```

With one point per server the arcs are whatever the hash happened to produce, and the shares are wildly uneven. With 200 points each they are much closer to a quarter. In both cases the moved keys all go *to* `E`. Nothing moves between the old servers.

### Build 7: The one-line alternative

**Rendezvous hashing** needs no ring. For each key, score every server by hashing the server and key together, and pick the highest score.

```python
def rendezvous(key: str, servers: str) -> str:
    return max(servers, key=lambda server: h(f"{server}:{key}"))

before = [rendezvous(k, "ABCD") for k in keys]
report("rendezvous, +E", before, [rendezvous(k, "ABCDE") for k in keys])
report("rendezvous, -D", before, [rendezvous(k, "ABC") for k in keys])
```

When a server is added, a key moves only if the new server's score beats its current best, which happens for about one key in five. When a server is lost, each of its keys goes to whoever came second for that key, and that is another one each time. The cost is that every lookup scores every server, so it suits small server lists.

### Check it

- Removing a server and adding it back must restore exactly the original assignment.
- Every moved key must end up on `E` when `E` joins, and must have come from `D` when `D` dies.
- With 200 virtual nodes, each server's share should be within a few points of 25%, and about 20% of keys should move to a fifth server.
- Break it on purpose: drop the `% len(self.points)`. With one point for each server, the program stops at once with an `IndexError`, because 578 of the 20,000 keys lie behind the last point. Now use only the ring with 200 points for each server. There, only 2 of 20,000 keys lie behind the last one. Such a mistake survives the tests, and waits for the night.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Three homes.** Write `preference_list(ring, key, n)`: walk clockwise from the key and collect the first `n` *distinct* servers. That list is where a Dynamo-style store puts its replicas. Take five servers and lists of three, and remove `C`. How many lists change, and how much of each? (62% of the lists contained `C`. There the two others stayed. No other list changed)
2. **Big and small.** Give `A` and `B` 100 points each, `C` 200 and `D` 400. Do the shares follow? (Yes, to within a few percent)
3. **Bounded loads.** Let 30% of all requests ask for the same key. Then give each server a limit: at most 1.25 times the average so far. If a server is full, walk on to the next one. What happens to the busiest server, and what happens to the other keys? (From about half of all requests down to 31%. But thousands of keys are now in more than one place)
4. **How many points?** Measure the largest share for 1, 5, 20, 100 and 500 points per server. Do it with ten rings and take the average. Why ten? (From half of all keys down to about 26%)

<details class="check" markdown="1">
<summary>Hint for exercise 3</summary>

The limit moves with the requests. After `n` of them, the average is `n / 4`, and a server is full at 1.25 times that. At the very first request, this limit is 0.31, and a server with one request would already be above it. So everybody would be full, and nobody could begin. Add 1 to the limit, and it works from the start.

</details>

<details class="check" markdown="1">
<summary>Solution 1: three homes for each key</summary>

```python
# Goes below the program from "In code".
def preference_list(ring: Ring, key: str, n: int) -> list[str]:
    start, homes = bisect.bisect(ring.points, h(key)), []
    for step in range(len(ring.points)):
        server = ring.owner[ring.points[(start + step) % len(ring.points)]]
        if server not in homes:
            homes.append(server)
        if len(homes) == n:
            break
    return homes


if __name__ == "__main__":
    ring = Ring(200, "ABCDE")
    keys = [f"user:{i}" for i in range(20_000)]
    before = {k: preference_list(ring, k, 3) for k in keys}
    twice = 0
    for k in keys:
        i = bisect.bisect(ring.points, h(k))
        first = [ring.owner[ring.points[(i + j) % 1000]] for j in range(3)]
        twice += len(set(first)) < 3
    print(f"a server twice in the first three points: {twice / len(keys):.0%}")

    ring.remove("C")
    had_c = kept = changed = 0
    for k, old in before.items():
        new = preference_list(ring, k, 3)
        if "C" in old:
            had_c += 1
            kept += [s for s in old if s != "C"] == new[:2]
        else:
            changed += new != old
    print(f"C was on {had_c / len(keys):.0%} of the lists.")
    print("There, the two others stayed:", kept == had_c)
    print("Other lists that changed:    ", changed)
```

```text
a server twice in the first three points: 57%
C was on 62% of the lists.
There, the two others stayed: True
Other lists that changed:     0
```

When a server is lost, each of its keys keeps two homes and gets one new one. The two that stayed have the data and can give it to the new home. So the ring does not only say who has the data now. It also says from whom to fetch it.

</details>

<details class="check" markdown="1">
<summary>Solution 2: big and small servers</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    points = {"A": 100, "B": 100, "C": 200, "D": 400}
    ring = Ring(0)
    for server, count in points.items():
        ring.vnodes = count
        ring.add(server)
    shares = Counter(ring.lookup(f"user:{i}") for i in range(20_000))
    for server, n in points.items():
        share = shares[server] / 20_000
        print(f"{server}: {n / 800:5.1%} of the points, {share:5.1%} of the keys")
```

```text
A: 12.5% of the points, 12.3% of the keys
B: 12.5% of the points, 13.3% of the keys
C: 25.0% of the points, 27.7% of the keys
D: 50.0% of the points, 46.7% of the keys
```

</details>

<details class="check" markdown="1">
<summary>Solution 3: nobody takes much more than the average</summary>

```python
# Goes below the program from "In code".
import random


def bounded(ring: Ring, key: str, load: Counter, limit: float) -> str:
    start = bisect.bisect(ring.points, h(key))
    for step in range(len(ring.points)):
        server = ring.owner[ring.points[(start + step) % len(ring.points)]]
        if load[server] < limit:
            return server
    raise RuntimeError("all servers are full")


if __name__ == "__main__":
    ring, rng = Ring(200, "ABCD"), random.Random(1)
    wanted = [
        "star" if rng.random() < 0.3 else f"user:{rng.randrange(20_000)}"
        for _ in range(100_000)
    ]
    for name, factor in (("plain ring", 100), ("at most 1.25 x average", 1.25)):
        load, homes = Counter(), {}
        for count, key in enumerate(wanted, start=1):
            server = bounded(ring, key, load, factor * count / 4 + 1)
            load[server] += 1
            homes.setdefault(key, set()).add(server)
        shares = [round(load[s] / 1000) for s in "ABCD"]
        several = sum(len(where) > 1 for where in homes.values())
        print(f"{name}: {shares}% of the requests")
        print(f"   {several} keys are on several servers")
```

```text
plain ring: [19, 19, 48, 15]% of the requests
   0 keys are on several servers
at most 1.25 x average: [31, 21, 31, 16]% of the requests
   3391 keys are on several servers
```

No server gets more than 31% now, although one key alone makes 30% of all requests. But look at the last number. Thousands of ordinary keys whose server was full went elsewhere for a while, and are in two places now. In a cache that is only a second copy. In a database it would be wrong, because then nobody could say where the row is.

</details>

<details class="check" markdown="1">
<summary>Solution 4: how many points?</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    keys = [f"user:{i}" for i in range(2000)]
    print("points  largest share, average of 10 rings, worst of 10")
    for vnodes in (1, 5, 20, 100, 500):
        largest = []
        for number in range(10):
            ring = Ring(vnodes)
            for server in "ABCD":
                ring.add(f"{server}{number}")
            shares = Counter(ring.lookup(k) for k in keys)
            largest.append(max(shares.values()) / len(keys))
        print(f"{vnodes:6} {sum(largest) / 10:14.0%} {max(largest):25.0%}")
```

```text
points  largest share, average of 10 rings, worst of 10
     1            51%                       80%
     5            35%                       41%
    20            31%                       34%
   100            28%                       32%
   500            26%                       27%
```

Between 1 and 20 points you gain a lot, after 100 hardly anything. If you try it with one ring only, the curve may even go up in places. That is luck, and the average of ten rings shows the real line.

</details>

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
    def __init__(self, vnodes: int, servers: str = "") -> None:
        self.vnodes = vnodes
        self.points: list[int] = []  # sorted positions on the ring
        self.owner: dict[int, str] = {}
        for server in servers:
            self.add(server)

    def add(self, server: str) -> None:
        for i in range(self.vnodes):
            point = h(f"{server}#{i}")
            bisect.insort(self.points, point)
            self.owner[point] = server

    def remove(self, server: str) -> None:
        self.points = [p for p in self.points if self.owner[p] != server]

    def lookup(self, key: str) -> str:
        i = bisect.bisect(self.points, h(key)) % len(self.points)  # wrap around
        return self.owner[self.points[i]]


def rendezvous(key: str, servers: str) -> str:
    return max(servers, key=lambda server: h(f"{server}:{key}"))


def report(name: str, before: list[str], after: list[str]) -> None:
    """Which keys have a new server now, and which one?"""
    moved = [new for old, new in zip(before, after) if old != new]
    where = ", ".join(f"{s} {n}" for s, n in sorted(Counter(moved).items()))
    print(f"{name:17} {len(moved) / len(before):4.0%} of the keys move: {where}")


if __name__ == "__main__":
    keys = [f"user:{i}" for i in range(20_000)]
    print("Server D dies. Who gets its keys?")
    report("hash % N", ["ABCD"[h(k) % 4] for k in keys], ["ABC"[h(k) % 3] for k in keys])
    for vnodes in (1, 200):
        ring = Ring(vnodes, "ABCD")
        before = [ring.lookup(k) for k in keys]
        ring.remove("D")
        report(f"ring, {vnodes:3} each", before, [ring.lookup(k) for k in keys])

    print("Server E joins. What does it take, and from whom?")
    for vnodes in (1, 200):
        ring = Ring(vnodes, "ABCD")
        before = [ring.lookup(k) for k in keys]
        shares = Counter(before)
        print(f"  shares before: {[round(100 * shares[s] / len(keys)) for s in 'ABCD']}%")
        ring.add("E")
        report(f"ring, {vnodes:3} each", before, [ring.lookup(k) for k in keys])

    before = [rendezvous(k, "ABCD") for k in keys]
    report("rendezvous, +E", before, [rendezvous(k, "ABCDE") for k in keys])
    report("rendezvous, -D", before, [rendezvous(k, "ABC") for k in keys])
```

</div>
</div>

Output:

```text
Server D dies. Who gets its keys?
hash % N           75% of the keys move: A 5040, B 5050, C 4898
ring,   1 each     55% of the keys move: B 11054
ring, 200 each     21% of the keys move: A 986, B 1938, C 1211
Server E joins. What does it take, and from whom?
  shares before: [3, 1, 40, 55]%
ring,   1 each     17% of the keys move: E 3422
  shares before: [27, 27, 26, 21]%
ring, 200 each     18% of the keys move: E 3664
rendezvous, +E     20% of the keys move: E 3963
rendezvous, -D     25% of the keys move: A 1626, B 1668, C 1626
```

## At work: a cache server dies

What does all this mean for the database behind the caches? Let us measure it. There are 100,000 articles and four cache servers. In every second, 5,000 readers want an article, and a few articles are far more popular than the rest. What is not in the cache has to come from the database. After 30 seconds, one cache server dies.

```python
# Goes below the program from "In code".
import itertools
import random


def database_load(find) -> list[int]:
    """Reads that reach the database, in each second. D dies after 30."""
    rng, load = random.Random(1), []
    caches: dict[str, set[int]] = {server: set() for server in "ABCD"}
    # article 0 counts 1, article 1 counts 1/2, and so on. `choices` wants the sums
    popular = list(itertools.accumulate(1 / (rank + 1) for rank in range(100_000)))
    for second in range(60):
        alive = "ABCD" if second < 30 else "ABC"
        reads = 0
        for article in rng.choices(range(100_000), cum_weights=popular, k=5000):
            cache = caches[find(f"article:{article}", alive)]
            if article not in cache:
                reads += 1
                cache.add(article)
        load.append(reads)
    return load


if __name__ == "__main__":
    rings = {servers: Ring(200, servers) for servers in ("ABCD", "ABC")}
    ways = {
        "hash % N": lambda key, alive: alive[h(key) % len(alive)],
        "ring": lambda key, alive: rings[alive].lookup(key),
    }
    print("database reads in second   28   29 |  30   31   32   35   40   50")
    for name, find in ways.items():
        load = database_load(find)
        before = " ".join(f"{load[s]:4}" for s in (28, 29))
        after = " ".join(f"{load[s]:4}" for s in (30, 31, 32, 35, 40, 50))
        print(f"{name:24} {before} |{after}")
```

```text
database reads in second   28   29 |  30   31   32   35   40   50
hash % N                  683  698 |2068 1556 1413 1158  898  676
ring                      683  698 |1038  915  826  764  638  508
```

In both cases a quarter of what was in the caches is gone, and nothing can change that. But with `hash % N`, most of what the *other three* had is worthless too, because nobody looks for it in the right place any more. The database gets three times as many reads as a second before, and needs about twenty seconds to get back to normal. With the ring it gets half as many again, and five seconds later the worst is over. With more servers the difference grows: when one of twenty dies, `% N` moves 95% of the keys and the ring 5%.

A database that was busy before does not survive three times the load. How that ends is told on the page about [overload](/distributed-systems/operations/overload/).

You rarely write this yourself, because a line in a configuration will do. In nginx it is the word `consistent`:

```text
upstream image_caches {
    hash $request_uri consistent;
    server 10.0.0.1;
    server 10.0.0.2;
    server 10.0.0.3;
}
```

What you do have to think about is the **list of servers**. Three rules.

1. **All clients need the same list.** If one program has four names and another has three, they look for the same key in different places. One of them updates an entry, and the other goes on reading an old one.
2. **Slow is not dead.** If a client drops a server after a single late answer, its keys move away, and a minute later they move back. Wait for several failures in a row before you change the list.
3. **A server that comes back has old values.** While it was away, others took its keys, and those were changed there. The day it returns, it serves what it knew an hour ago. So empty it before it goes back on the list.

### Practice: a ring, or something else?

{% include drill.html id="ds-ring-which" %}

{% include drill.html id="ds-ring-back" %}

## Pitfalls at work

The steps above promise that a change disturbs only the keys that it must. This section is about what "disturbs" means for those keys, and about changes that are not on the list of the gentle ones. Each heading is a question that somebody with experience asks of a ring in use. Ask it of your own first. Then read what it finds.

### A key has a new owner. What does that owner say when it is asked?

**It shows itself like this.** Before a busy weekend, a fifth server is added to the ring that holds the sessions. Within the next minute, one user in five is asked to log in again, and some baskets are empty.

The page says that only the *ownership* moves, and that the new owners start empty. For a cache, an empty answer is harmless: the value is fetched once more from the database. For anything that is *stored* on the ring, "I don't have it" is a wrong answer, because the former owner still has it.

```python
# Goes below the program from "In code".
def logged_out(ask_former_owner: bool) -> int:
    """5,000 sessions on four servers. Server E joins. Everybody comes back."""
    users = [f"user:{i}" for i in range(5000)]
    old, new = Ring(200, "ABCD"), Ring(200, "ABCDE")
    stores: dict[str, set[str]] = {server: set() for server in "ABCDE"}
    for user in users:
        stores[old.lookup(user)].add(user)
    out = 0
    for user in users:
        home, former = new.lookup(user), old.lookup(user)
        if user in stores[home]:
            continue
        if ask_former_owner and user in stores[former]:
            stores[home].add(user)  # found: now it lives at its new home
        else:
            out += 1  # "please log in again"
    return out


if __name__ == "__main__":
    print("the new owner says 'no such session':", logged_out(False))
    print("it asks the former owner first:      ", logged_out(True))
```

```text
the new owner says 'no such session': 912
it asks the former owner first:       0
```

The ring did what it promised: about a fifth of the keys moved, and no more. Each of these users met a server that had never heard of them.

**What to do.** While data is moving, keep the old ring next to the new one.

- A server that doesn't find a key asks the **former owner** before it says "there is none". What it finds, it stores, and from then on the key lives at its new home.
- A background job copies the rest. The copy **never overwrites** something that is already at the new home, because that is newer.
- The old ring is dropped only when the copy is complete and has been compared.

This is the order of the page about [partitioning](/distributed-systems/scaling/partitioning/#the-key-was-wrong-in-which-order-do-readers-writers-and-the-old-rows-move), applied to a ring. And if replicas hold each key, as in Step 5, a read that asks all homes of the key meets at least one that has it.

**The question:** "for a key that has just moved: who is asked, who has it, and how do the two find each other?"

### Which changes move almost everything?

**It shows itself like this.** A team reads Step 4 and gives its ten cache servers 200 points each, in place of one. The change is one number in a settings file. For twenty minutes the database carries nearly all reads alone, which is the outage from the top of this page.

A ring is gentle when a server joins or leaves. It is not gentle when the *ring itself* changes: the number of points, the names of the servers, the hash.

```python
# Goes below the program from "In code".
def moves(before: Ring, after: Ring) -> str:
    """The share of keys whose machine is another one afterward."""
    keys = [f"user:{i}" for i in range(50_000)]
    moved = sum(before.lookup(k) != after.lookup(k).upper() for k in keys)
    return f"{moved / len(keys):4.0%} of the keys move"


if __name__ == "__main__":
    ten = "ABCDEFGHIJ"
    ring = Ring(200, ten)
    print("one server more:                ", moves(ring, Ring(200, ten + "K")))
    print("from 1 point each to 200:       ", moves(Ring(1, ten), ring))
    print("from 200 points each to 300:    ", moves(ring, Ring(300, ten)))
    renamed = Ring(200, ten.lower())  # the same machines, called a to j
    print("every server gets a new name:   ", moves(ring, renamed))
```

```text
one server more:                  10% of the keys move
from 1 point each to 200:         89% of the keys move
from 200 points each to 300:      31% of the keys move
every server gets a new name:     91% of the keys move
```

A point on the ring is the hash of a name and a number. Change the count of points, and many points appear between the old ones. Change the names, and every point is somewhere else, although no machine has changed. Names change more easily than one thinks: a server that is called by its address gets a new address, and a container gets a new name at every release.

**What to do.** Treat three things as a stored format that every client must share and that can't be changed in place: the hash, the number of points for each server, and the names. Give each server a name that stays, such as "cache-3", whatever machine is behind it. Choose the number of points on the first day. If one of the three must change, it is a move from an old ring to a new one, done with the steps of the first question. For a cache, warm the new ring before the old one is switched off, a part of the traffic at a time.

And when a stronger machine should get more, turn points into a share before you type them: 400 points among 2,400 in all are a sixth of the keys.

**The question:** "does this change add or remove one server, or does it change what a point *is*?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**A machine left and came back. What is still on the ones that stood in for it?** A cache machine is cut off on Tuesday for forty minutes. The script that empties a machine when it comes back runs as planned. On Thursday the same machine is away again for a moment, and customers see prices from Tuesday.

While the machine was away, its keys lived on the others, and those copies stayed there when it came back. Nobody asks for them, so nobody notices. A price that changed on Wednesday was deleted where it lives, on the owner. On Thursday the same keys went to the same stand-ins, and there lay the copies from Tuesday.

So a change in the group leaves two holes: the machine that comes back, and what is left on the stand-ins. Emptying the one that returns closes the first only. Remedies that close both: give every entry an end, such as ten minutes, so that nothing old lives longer than that, whatever has happened. Or delete on *all* machines at every change. Or put a number into the name of every entry that goes up whenever the group changes, so that old entries are never found again. That last one makes the whole cache cold at each change, and the database has to bear that.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A cache runs in containers. After every release, the site is slow for a quarter of an hour, although the cache servers keep their memory during the release.</summary>

*Which changes move almost everything?* The containers get new names at a release, and the clients build the ring from the names. So every point lands somewhere else, and each key is looked for on a server that doesn't have it. The data is all there, in the wrong places. Give each cache server a name that survives a release, and build the ring from those.

</details>

<details class="check" markdown="1">
<summary>Half of the web servers have got a new version of the client library. Since then, the share of cache misses has doubled, and it stays there.</summary>

Two rings are in use. The new library places the points a little differently, with another default number or another way to write "name#number". Each half of the web servers fills the cache at its own places and misses at the other half's. Limits says that the members of the ring must be agreed. The same holds for everything a point is made from. Pin the hash, the count and the format in your own settings, and don't leave them to a library's default.

</details>

<details class="check" markdown="1">
<summary>A store of uploaded files on a ring gets two more servers. For some hours, a part of the files answers "not found". Then they are all back.</summary>

*What does the new owner say when it is asked?* "Not found", until the background copy has reached that file. Nothing was lost, and for some hours the store gave a wrong answer. A new owner asks the former one before it says no. Or the two new servers take no reads until the copy for their part is complete, and are put on the readers' ring only then.

</details>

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

<details class="check">
<summary>A cache server was cut off for an hour and is back. All clients put it on their list again at once. A customer now sees a price from an hour ago. How can that be, and what was forgotten?</summary>
<p>While the server was away, its keys belonged to others. The price was changed there, and the old entry on the server that was cut off never heard of it. When it returned, it got its keys back and served what it still had. It should have been emptied before it went on the list again. Entries that expire after a few minutes would have limited the damage.</p>
</details>

<details class="check">
<summary>A team keeps its order database on a ring. One customer is far too big for the server that the hash has chosen. Why is this easier with fixed slots?</summary>
<p>On the ring, the hash decides who owns a key, and nobody can overrule it. With slots there is a table, and the table can say "slot 511 lies on the big machine". That is why databases mostly use tables of slots or ranges, and why rings are mostly found where every client has to find the place alone.</p>
</details>
