---
title: "Partitioning: Splitting Data Across Machines"
description: When the data or the write load outgrows one machine, split it. Range and hash partitioning, why hash-mod-N is a trap, hot keys, routing, and what gets harder once data is split.
kind: concept
level: Intermediate
time: 85 min
prereqs:
  - /distributed-systems/replication/leader-follower/
next:
  - /distributed-systems/scaling/consistent-hashing/
  - /distributed-systems/scaling/the-log/
papers:
  - chang-2006
---

## The problem

[Replication](/distributed-systems/replication/leader-follower/) puts the same data on every machine. That helps availability and read load. It does nothing when the data set is larger than one disk, or when writes arrive faster than one machine can take them, because every replica must still hold everything and apply every write.

To grow past one machine you split the data so that each machine holds a part. Each part is a **partition**, and splitting data this way is called **partitioning** or **sharding**. You will also see a part called a shard, range, region, tablet or vnode. They mean the same thing. (On the page about [CAP](/distributed-systems/replication/cap-and-pacelc/), a partition was a cut in the network. That is another meaning of the same word, and here it plays no part.)

Partitioning and replication are combined: each partition is itself replicated on a few machines.

## Building the idea

### Step 1: You need a rule from key to partition

Given a key, such as a user id, which partition holds it? Everything follows from this one function. There are two families.

### Step 2: Partition by key range

Sort the keys and cut the sorted order into ranges, like volumes of an encyclopedia: A to F, G to M, N to Z.

- **Good:** keys that are close stay together, so a range scan ("all orders from March") reads one partition.
- **Bad:** load follows the data. If keys are timestamps, every new write lands in the last range. One partition is overloaded and the others sit idle. This is a **hot spot**.

Range-partitioned stores split a range in two when it grows too large and merge small neighbours.

### Step 3: Partition by hash

Run each key through a hash function and use the result to choose a partition. A good hash scatters even very similar keys evenly.

- **Good:** load spreads evenly, whatever the keys look like.
- **Bad:** neighbouring keys end up far apart. A range scan must ask every partition.

### Step 4: Both, with a key in two parts

You do not have to give up one for the other. Build the key from two parts. The first part is hashed and picks the machine. The second part sorts the rows *inside* that machine.

```text
a chat:   key = (room, time)

machine 7      room 12   09:01   hi
               room 12   09:02   hello
               room 12   09:07   lunch?
               room 88   08:30   good morning
machine 3      room 13   09:02   where are you?
```

"The last fifty messages in room 12" goes to one machine, and there it is one stretch of neighbouring rows. Still, today's messages do not pile up in one place, because the rooms are scattered. Many systems have a name for the two parts: the first is the **partition key**, the second the *sort key*.

### Step 5: The modulo trap

The obvious hash rule is `partition = hash(key) % N`, with `N` machines. It works until `N` changes.

Go from 4 machines to 5. Which of the numbers from 0 to 19 have the same remainder for 4 and for 5? Only 0, 1, 2 and 3. From 20 on it begins anew. So 4 out of 20 keys stay where they are and 16 out of 20, that is 80%, have to move. Nearly all your data travels, right when you were short of capacity.

Two standard fixes:

- **Fixed slots.** Create many more partitions than machines, say 1,024 or 16,384, with `slot = hash(key) % 16384`. That mapping never changes. Machines own sets of slots. To add a machine, hand it some slots from each existing machine. Only those slots move.
- **Consistent hashing.** Covered on the [next page](/distributed-systems/scaling/consistent-hashing/).

What if `% 12` is already in use, with 12 machines full of data? Then choose a number of slots that 12 divides, and give slot `s` to machine `s % 12`. The remainder of a remainder is the same as before, so on the day of the change *nothing* moves. We tried it with 6,000 keys. With 1,200 slots, all of them stay. With 1,024 slots, 4,001 of them would have to travel. From then on, you move slot by slot, whenever you like.

How many slots? At least ten for each machine that you will ever have, so that the shares come out about even. In Redis a slot is only a line in a table, and thousands cost nothing. In other systems every partition has its own files and its own group of replicas. There, a few dozen on each machine are better than thousands.

### Step 6: Choose the key from the questions

Which column should be the key? This is the most important decision on this page, because it is so hard to change later. You cannot read it off the data. You read it off the *questions* that will be asked.

Take the chat. A message has a time, a number, a user and a room. There are twenty machines, and two questions:

- Somebody opens a room and wants *the last 50 messages of this room*. That happens thousands of times a second.
- Somebody has complained, and a moderator wants *everything this user wrote in the last week*. That happens a few times a day.

So there are four candidates for the key. For each of them, count two things. On how many machines do the wanted rows lie? And do today's writes all go to the same place? Build 6 counts it:

| Cut by | One room, last 50 | One user, one week | Busiest machine takes |
| --- | --- | --- | --- |
| time (range) | on 5.5 machines | on 1.4 | **100%** of today's writes |
| message number (hash) | **on 18.4** | on 2.9 | 6% |
| user (hash) | on 9.8 | on 1.0 | 8% |
| room (hash) | **on 1.0** | on 1.6 | 7% |

(It is even worse than the table looks. Whoever asks does not know *which* of the machines have something. Cut by message number, they must ask all twenty.)

*Room* wins, because the frequent question becomes cheap, and the writes are spread as well. The rare question now has to go to all machines, and a few times a day that is fine. If you had started from "messages have a number, so the number is the key", you would have had the worst design of the four.

Here is the way to do it for any problem.

1. **Write down the questions**, and next to each one how often it is asked.
2. **Take the most frequent question.** What does the asker know at that moment? "Of this *room*." That is your first candidate.
3. **Count machines** for each question. The frequent ones should touch one.
4. **Look at the next hour's writes.** Do they all go to one place?
5. **Look for the giant.** How big can one single value become? If a room can outgrow a machine, make the key finer, for example room and month.

### Step 7: Finding rows by something else

The chat is cut by room now. The moderator knows only a user. An **index** is a second table that is sorted by something else and says where the rows are, like the index at the end of a book. An index on a column that is not the key is called a **secondary index**. Across many machines, there are two ways to build one.

- **Each machine has an index of its own rows.** Writing stays cheap: row and index entry are on the same machine. But every question goes to all machines.
- **One index for all, cut by the other column.** It is a table of its own, *user and time → room and message*. A question goes to one machine. But now every message is two writes on two machines, and if the second one fails, the index is wrong. How you make both happen follows right below.

**Two writes on two machines: how do they stay in step?** Take a login. The users lie on 20 machines, by their number, and people log in with their mail address. So there is a second table, *address → number of the user*, cut by the address. A new user is now two writes, and the program can stop between them.

```python
# This one stands alone.
import random


def mail(n: int) -> str:
    return f"user{n}@example.com"


def register(n: int, first: str, crash: bool, users: dict, by_mail: dict):
    """Two writes on two machines. A crash stops the program between them."""
    if first == "the user":
        users[n] = mail(n)
        if not crash:
            by_mail[mail(n)] = n
    else:
        by_mail[mail(n)] = n
        if not crash:
            users[n] = mail(n)


def login(address: str, users: dict, by_mail: dict) -> bool:
    n = by_mail.get(address)
    return n is not None and users.get(n) == address  # the user's row decides


if __name__ == "__main__":
    for first in ("the user", "the entry"):
        rng, users, by_mail = random.Random(1), {}, {}
        for n in range(10_000):
            register(n, first, rng.random() < 0.01, users, by_mail)
        locked_out = sum(not login(a, users, by_mail) for a in users.values())
        left_over = sum(n not in users for n in by_mail.values())
        print(f"{first} first: {len(users):6,} users, {locked_out:3} can't"
              f" log in, {left_over:3} entries point at nobody")
```

```text
the user first: 10,000 users, 111 can't log in,   0 entries point at nobody
the entry first:  9,889 users,   0 can't log in, 111 entries point at nobody
```

- **Write the entry first.** If the user comes first, a crash leaves a user who exists and can never log in, and nobody notices. If the entry comes first, a crash leaves an entry that points at nobody. A login treats it as "no such user", which is true. So of the two halves, do the harmless one first.
- **Clear up what is left over.** A helper deletes entries that have pointed at nobody for some minutes. Until then, the address is taken. So let a new registration take over such an entry, or the person who was cut off can't try again.
- **The same address twice.** Two people register one address in the same second. The address is the `PRIMARY KEY` of the second table, and all writes for one address go to one machine. So the second one is turned away there, before a user row exists. That is the other reason to write the entry first.
- **A change of address** is three steps: the new entry, then the user's row, then delete the old entry. If it stops in between, two entries point at the same user for a while. That does no harm as long as `login` compares the address with the one in the user's row, as the last line of the function does. The old address stops working at the second step.
- **Every step is "make it so".** Setting an entry to a number twice changes nothing, so each step may be tried again.

If nothing has to be unique, as with the index of the chat, there is a second way: write the row and a note in one transaction, and let a small program carry the note over. That is the outbox on [The Log](/distributed-systems/scaling/the-log/#step-7-how-does-a-change-get-into-the-log), and the second table is then a moment behind.

Rare question: the first way. Frequent question: the second. And what is rare? Don't guess, multiply. *Questions a minute times machines asked* is the number of calls. The moderator asks ten times a day, and twenty machines answer. That makes 200 calls a day, which is nothing, compared with a second write for each of millions of messages. If the same question came a thousand times a second, it would be 20,000 calls a second, and the second table is the cheaper way.

### Step 8: Hot keys

Even a perfect hash cannot split a single key. A star with fifty million followers is one key, and everything about that star lands on one machine. First measure which keys are hot. Then ask what kind of heat it is.

| What is hot | What helps |
| --- | --- |
| Very many people *read* the same thing | a [cache](/distributed-systems/scaling/caches/) in front, or followers |
| One customer is much bigger than all others, but would fit on one machine | give this customer's slot a machine of its own. With fixed slots or ranges that is easy. First add up what its machine carries: [it is often less than you fear](#one-key-is-much-hotter-than-the-others-is-its-machine) |
| So many *writes* to one key that no machine can take them | split the key: write to one of 32 rows, `likes:17#0` to `likes:17#31`, chosen at random. Whoever reads has to add up all 32 |

The last one is not free. A write gets cheaper, and every read costs 32 times as much. So do it only for the few keys that need it.

### Step 9: Someone has to know the map

A request arrives for key K. Three common ways to find its partition:

- **Smart client.** The client library holds the map and goes straight to the right node.
- **Proxy.** A routing tier holds the map and forwards.
- **Any node.** Ask any node. It forwards if the key is not its own.

There must be one place that *decides* what the map is, such as a [store that is backed by consensus](/distributed-systems/consensus/locks-and-leases/). From there it may be *spread* in any way you like, also by [gossip](/distributed-systems/scaling/gossip/). So the copies of the map, in every client, are sometimes old. So the map has a number that goes up with each change, and *the machine has the last word*. If a client with an old map turns up at the wrong machine, that machine must refuse: "not mine any more, ask machine 5". It must never simply take the write. The row would lie where nobody will ever look for it.

### Step 10: Moving a slot while it is in use

Machine 5 is new and shall get slot 12 from machine 1. Copying takes ten minutes, and meanwhile the customers go on ordering.

- *Copy, then change the map?* The orders from these ten minutes are on machine 1. After the change, nobody looks there any more. They are lost.
- *Change the map, then copy?* New orders go to the right place at once. But for ten minutes, nobody finds the old ones.

What works has four steps. You have seen the idea when a [Raft follower](/distributed-systems/consensus/raft-in-production/) that was away for long catches up: first a snapshot, then everything that has happened since.

1. **Copy** all rows, while the writes go on.
2. **Catch up.** Copy what has changed in the meantime. While you do that, a little more has changed. Repeat. Each time, less is left.
3. **Stop** the writes to this slot, for a moment. Copy the last few changes.
4. **Change the map.** From now on the old machine answers "not mine, ask machine 5".

The stop lasts milliseconds, because only a handful of rows is left. A client that comes in this moment hears "try again", and does.

### Step 11: What partitioning costs

Operations inside one partition stay simple. Anything that spans several gets harder:

- **Sums over everything**, such as "all orders of today", must ask every machine and add up the answers.
- **Joins** put rows of two tables next to each other, such as every order with the name of its customer. If you cut *both* tables by customer, the two rows lie on the same machine and all is well. Otherwise, rows have to travel.
- **Transactions** that touch two partitions need a protocol to commit on both or neither. That is the [transactions stage](/distributed-systems/transactions/two-phase-commit/).

## What people get wrong

- **"Sharding and replication are alternatives."** They answer different questions. Replication keeps copies of the same data for safety. Partitioning splits different data for capacity. Real systems do both: each partition is replicated.
- **"Hashing spreads the load evenly."** It spreads *keys* evenly. If one key takes a tenth of the traffic, one partition takes a tenth of the traffic, whatever the hash.
- **"We can always add machines later."** With `hash % N`, adding one moves almost everything. Whether growing is cheap is decided on day one by the mapping you chose.
- **"Pick the partition key from the data model."** Pick it from the queries. The right key is the one that lets your most frequent operation touch a single partition, and it is often not the primary key you would have chosen on one machine.
- **"A query across partitions is just a slower query."** It is as slow as the slowest partition it asks, and it fails if any one of them fails. Ask 100 partitions that each answer slowly 1% of the time, and most queries hit a slow one.
- **"The partition map is configuration."** It is replicated state that changes while requests are in flight. A client with an old map sends a write to a node that no longer owns the key, and that node must know to refuse.

## Try it yourself

{% include viz.html type="partitioning" %}

A stream of keys falling into four buckets.

1. Choose **Range** with timestamp keys. Watch one bucket fill while the others stay empty.
2. Switch to **Hash**. The same keys spread evenly.
3. With `hash % N`, press **Add a node**. The keys that must move are highlighted. Count them.
4. Switch to **Fixed slots** and add a node again. Compare.
5. Turn on **One hot key** and see what hashing can and cannot fix.

## Build it by hand

You will build the two standard ways of assigning keys to machines and feed both the worst input for range partitioning. Then you measure how many keys move when a machine is added. At the end you choose a key for the chat, by counting.

### Build 1: A hash function you can trust

Python's built-in `hash()` gives different results for strings each time the interpreter starts, to protect against certain attacks. Partitioning needs the opposite: every machine, today and after a restart, must compute the same number for the same key. So take the first step of every real system and use a fixed function.

```python
import hashlib
import random
from collections import Counter

MACHINES = 20


def h(key: str) -> int:
    return int(hashlib.md5(key.encode()).hexdigest(), 16)
```

A **hash function** turns any input into a number that looks random but is always the same for the same input. MD5 is fine for spreading keys. It is not fine for security, which is not what we are using it for.

### Build 2: Range against hash, on timestamps

```python
def spread(counts: Counter[int], partitions: int) -> list[int]:
    return [counts[p] for p in range(partitions)]


# One day of events in a store that has one range for each quarter.
stamps = [f"2026-12-21T{m // 60:02}:{m % 60:02}" for m in range(24 * 60)]
by_range = Counter((int(s[5:7]) - 1) // 3 for s in stamps)
by_hash = Counter(h(s) % 4 for s in stamps)
print("timestamp keys by range:", spread(by_range, 4))
print("timestamp keys by hash: ", spread(by_hash, 4))
```

`by_range` assigns each key to a quarter of the year, which is what a range-partitioned store with one range per quarter does. All of today's keys fall in December, so every one lands in the last partition. `by_hash` scatters the same keys and comes out nearly even.

The first result is a **hot spot**: one partition taking all the traffic while the others sit idle. It is the standard failure of range partitioning on keys that only increase.

### Build 3: The modulo trap

The obvious way to turn a hash into a machine number is the remainder after dividing by the number of machines. Measure what happens when that number changes.

```python
def moved_with_modulo(keys: list[str], nodes: int) -> float:
    """Share of keys that change machine when one node is added, using hash % N."""
    return sum(h(k) % nodes != h(k) % (nodes + 1) for k in keys) / len(keys)
```

For each key, compare its machine under 4 nodes with its machine under 5. A key stays put only if both remainders happen to agree, which is rare. Each `!=` is True or False, and `sum` counts the Trues.

### Build 4: Fixed slots

The fix is a level of indirection. Hash keys into a fixed number of **slots** that never changes, and keep a small table saying which node owns each slot. Adding a node means handing it some slots. The key-to-slot mapping is untouched.

```python
def moved_with_slots(keys: list[str], nodes: int, slots: int = 1024) -> float:
    """The same with fixed slots. The new node takes some from each old node."""
    owner = [slot % nodes for slot in range(slots)]
    new_owner = list(owner)
    seen: Counter[int] = Counter()
    for slot, node in enumerate(owner):
        seen[node] += 1
        if seen[node] % (nodes + 1) == 0:  # every (nodes+1)-th slot of each node
            new_owner[slot] = nodes
    return sum(owner[h(k) % slots] != new_owner[h(k) % slots] for k in keys) / len(keys)
```

`owner` deals the 1024 slots out evenly to the existing nodes. The loop then gives every fifth slot of each old node to the new one, so the new node ends up with about a fifth of everything, taken evenly from all. A key moves only if its slot moved.

### Build 5: Compare

```python
keys = [f"user:{i}" for i in range(10_000)]
print(f"add a 5th node, hash % N:    {moved_with_modulo(keys, 4):.0%} of keys move")
print(f"add a 5th node, fixed slots: {moved_with_slots(keys, 4):.0%} of keys move")
```

About 80% of keys move with modulo and about 20% with slots. 20% is the least you can move when a fifth node takes its fair share.

### Build 6: Choose a key by counting

First, invent the chat. There are 500 rooms with 2 to 100 members each, and 1,000 messages a day for 100 days.

```python
def chat() -> list[tuple]:
    """100 days of messages: (day, number, user, room)."""
    rng = random.Random(1)
    sizes = [rng.choice([2, 5, 20, 100]) for _ in range(500)]
    members = [rng.sample(range(3000), size) for size in sizes]
    rows = []
    for number in range(100_000):
        room = rng.randrange(500)
        rows.append((number / 1000, number, rng.choice(members[room]), room))
    return rows
```

A candidate for the key is a function from a row to a machine. Here are the four from Step 6.

```python
CHAT_KEYS = {
    "time": lambda day, number, user, room: int(day) * MACHINES // 100,
    "number": lambda day, number, user, room: h(f"message {number}") % MACHINES,
    "user": lambda day, number, user, room: h(f"user {user}") % MACHINES,
    "room": lambda day, number, user, room: h(f"room {room}") % MACHINES,
}
```

Now the two things to count.

```python
def machines(answers: list[list[tuple]], key) -> float:
    """On how many machines do the rows of one answer lie, on average?"""
    # key(*row) is key(row[0], row[1], ...)
    counts = [len({key(*row) for row in rows}) for rows in answers if rows]
    return sum(counts) / len(counts)


def busiest(rows: list[tuple], key) -> float:
    """Share of these writes that goes to the busiest machine."""
    return max(Counter(key(*row) for row in rows).values()) / len(rows)

rows = chat()
opened = [[r for r in rows if r[3] == room][-50:] for room in range(100)]
wrote = [[r for r in rows if r[2] == user and r[0] >= 93] for user in range(100)]
today = [r for r in rows if r[0] >= 99]
print("cut by   one room  one user  busiest")
for name, key in CHAT_KEYS.items():
    room, user = machines(opened, key), machines(wrote, key)
    print(f"{name:8} {room:8.1f} {user:9.1f} {busiest(today, key):8.0%}")
```

`opened` holds the answers to the first question for 100 rooms, `wrote` those to the second question for 100 users. `machines` looks where the rows of each answer lie. The result is the table of Step 6.

These twenty lines are worth more than they look. You can do the same with your own tables, *before* anything is cut. Take a day of real rows and your real questions, write down the candidates and count.

### Check it

- Range on timestamps: all 1440 keys in one partition. Hash: each partition near 360.
- `moved_with_modulo(keys, 4)` should be close to 0.8 and `moved_with_slots(keys, 4)` close to 0.2.
- Every key that moves under slots must move *to* the new node, never between old ones. Add a check for that.
- Cut by room: the first question touches exactly one machine. Cut by time: one machine takes all of today's writes.
- Break it on purpose: use Python's `hash()` in place of `h`, print the partitions of `"user:1"` to `"user:5"`, and run the program twice. The two runs disagree. A machine that restarts would look for its own rows in the wrong place.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **A store that splits itself.** Build a range-partitioned store. When a partition holds more than 100 keys, cut it at its middle key. Feed it the 1,440 timestamps in order, and then the same ones mixed. Where do the splits happen, and is the hot spot gone? (In order: all 27 splits in the last partition. Mixed: only about 5 of 20, depending on how you mix)
2. **One hot key.** Let 30% of 100,000 writes go to one key. Then give this key one of 100 suffixes, chosen at random. Count the writes per machine in both cases, and check that reading still finds everything. (One of four machines had nearly half of all writes. Afterwards, each has about a quarter)
3. **An old map.** Build the map from slot to node with a number. The client has an old copy, and nodes answer "not mine" together with the current map. Move three slots to a fifth node and write 200 keys. How many calls does it take? And what is the number good for? (201 calls)
4. **Choose the key yourself.** A parcel service. Each parcel is scanned at six depots within three days. One of the 200 depots is a giant and does 30% of all scans. 100,000 times a minute somebody asks "where is my parcel?". Once a minute, each of the 200 depots asks "what has arrived here today?". Write down the candidates and count, as in Build 6. (One candidate wins clearly for the first question. For the second one, look at the busiest machine before you decide)

<details class="check" markdown="1">
<summary>Solution 1: a store that splits itself</summary>

```python
# Goes below the program from "In code".
import bisect


class Store:
    def __init__(self) -> None:
        self.starts = [""]  # where each partition begins
        self.parts: list[list[str]] = [[]]
        self.splits: list[bool] = []  # was it the last partition?

    def put(self, key: str) -> None:
        i = bisect.bisect_right(self.starts, key) - 1
        part = self.parts[i]
        bisect.insort(part, key)
        if len(part) > 100:
            middle = len(part) // 2
            self.splits.append(i == len(self.parts) - 1)
            self.parts[i : i + 1] = [part[:middle], part[middle:]]
            self.starts.insert(i + 1, part[middle])


if __name__ == "__main__":
    stamps = [f"2026-12-21T{m // 60:02}:{m % 60:02}" for m in range(24 * 60)]
    mixed = random.Random(1).sample(stamps, len(stamps))
    for name, keys in (("in order", stamps), ("mixed", mixed)):
        store = Store()
        for key in keys:
            store.put(key)
        sizes = [len(part) for part in store.parts]
        print(f"{name}: {len(sizes)} partitions of {min(sizes)} to {max(sizes)} keys")
        last, all_splits = sum(store.splits), len(store.splits)
        print(f"   {last} of {all_splits} splits in the last partition")
```

```text
in order: 28 partitions of 50 to 90 keys
   27 of 27 splits in the last partition
mixed: 21 partitions of 50 to 98 keys
   5 of 20 splits in the last partition
```

The store grows nicely in both cases. But with the timestamps in order, every single write still goes to the last partition. Splitting cures partitions that are too *large*. It does not cure one that is too *busy*.

</details>

<details class="check" markdown="1">
<summary>Solution 2: one hot key in a hundred rows</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    rng = random.Random(1)
    wanted = [
        "star" if rng.random() < 0.3 else f"user:{rng.randrange(10_000)}"
        for _ in range(100_000)
    ]
    for name in ("one key ", "suffixes"):
        nodes = [Counter() for _ in range(4)]
        for key in wanted:
            if name == "suffixes" and key == "star":
                key = f"star#{rng.randrange(100)}"
            nodes[h(key) % 4][key] += 1
        print(name, "writes per machine:", [sum(n.values()) for n in nodes])
    parts = [f"star#{i}" for i in range(100)]
    total = sum(nodes[h(part) % 4][part] for part in parts)
    asked = len({h(part) % 4 for part in parts})
    print(f"reading it: {len(parts)} rows on {asked} machines, sum {total}")
    print("written:   ", wanted.count("star"))
```

```text
one key  writes per machine: [17452, 17857, 17738, 46953]
suffixes writes per machine: [26585, 23542, 24235, 25638]
reading it: 100 rows on 4 machines, sum 30142
written:    30142
```

The writes are even now, and nothing is lost. The price is on the last lines: one read of the star's row has become a hundred. For a number that many people look at, somebody should add up the parts once a second and store the sum.

</details>

<details class="check" markdown="1">
<summary>Solution 3: an old map does no harm</summary>

```python
# Goes below the program from "In code".
SLOTS = 16


class Map:
    def __init__(self, owner: list[int], number: int = 1) -> None:
        self.owner, self.number = list(owner), number


class Node:
    def __init__(self, name: int, current: Map) -> None:
        self.name, self.map, self.data = name, current, {}

    def put(self, key: str, value: int) -> tuple[str, Map]:
        if self.map.owner[h(key) % SLOTS] != self.name:
            return "not mine", self.map  # and here is a newer map
        self.data[key] = value
        return "ok", self.map


if __name__ == "__main__":
    current = Map([slot % 4 for slot in range(SLOTS)])
    client = Map(current.owner, current.number)  # the client's own copy
    nodes = [Node(name, current) for name in range(5)]
    for slot in (3, 6, 9):  # a fifth node gets three slots
        current.owner[slot], current.number = 4, current.number + 1
    calls = refused = 0
    for i in range(200):
        answer = ""
        while answer != "ok":
            target = client.owner[h(f"user:{i}") % SLOTS]
            answer, theirs = nodes[target].put(f"user:{i}", i)
            calls += 1
            if answer != "ok":
                refused += 1
                if theirs.number > client.number:  # only ever a newer one
                    client = Map(theirs.owner, theirs.number)
    print(f"200 writes, {calls} calls, {refused} refused")
    print("keys on each node:", [len(node.data) for node in nodes])
```

```text
200 writes, 201 calls, 1 refused
keys on each node: [44, 39, 40, 40, 37]
```

One refusal, and the client has the new map. The number is there for the case that two maps meet. The higher one wins, as with the terms of a leader. Without it, a client could take an old map from a node that has been asleep, and undo what it had learned.

</details>

<details class="check" markdown="1">
<summary>Solution 4: the parcels</summary>

```python
# Goes below the program from "In code".
def scans() -> list[tuple]:
    """(day, parcel, depot). Each parcel passes six depots in three days."""
    rng, rows = random.Random(2), []
    for parcel in range(10_000):
        start = rng.random() * 27
        for step in range(6):
            depot = 0 if rng.random() < 0.3 else rng.randrange(1, 200)
            rows.append((start + step / 2, parcel, depot))
    return sorted(rows)


PARCEL_KEYS = {
    "day": lambda day, parcel, depot: int(day) * MACHINES // 30,
    "parcel": lambda day, parcel, depot: h(f"parcel {parcel}") % MACHINES,
    "depot": lambda day, parcel, depot: h(f"depot {depot}") % MACHINES,
    "depot+day": lambda day, parcel, depot: h(f"{depot}/{int(day)}") % MACHINES,
}

if __name__ == "__main__":
    rows = scans()
    parcels = [[r for r in rows if r[1] == parcel] for parcel in range(100)]
    today = [r for r in rows if 20 <= r[0] < 21]
    now = [[r for r in today if r[2] == depot] for depot in range(100)]
    print("cut by      one parcel  one depot, one day  busiest")
    for name, key in PARCEL_KEYS.items():
        one, two = machines(parcels, key), machines(now, key)
        print(f"{name:10} {one:11.1f} {two:19.1f} {busiest(today, key):8.0%}")
```

```text
cut by      one parcel  one depot, one day  busiest
day                2.7                 1.0     100%
parcel             1.0                 6.5       5%
depot              4.6                 1.0      33%
depot+day          5.2                 1.0      35%
```

Cut by parcel. The question that is asked 100,000 times a minute then touches one machine, and the writes are even. That leaves the depots. Multiply, as in Step 7. If each of them asks all 20 machines once a minute, that is 200 x 20 = 4,000 calls a minute, next to 100,000 for the parcels. So the cheap way will do: every machine keeps an index of its own rows, by depot and time, and nothing is written twice.

When would you choose a second table, cut by depot and day? If the depots looked every second. Then it would be 240,000 calls a minute. But look at the last column first. The big depot 0 gets a third of all scans, and with *depot* in the key, one machine has to take them all. So this second table needs a finer key for the giant, such as depot, day and hall.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
range:        partition = the range whose bounds contain key
two parts:    partition by the first part, sort by the second
hash mod N:   partition = hash(key) % N               (N = number of machines)
fixed slots:  slot = hash(key) % 1024                 (never changes)
              partition = owner[slot]                 (a small table that does)

choose the key:
    write down the questions and how often each is asked
    for each candidate: how many machines does each question touch?
                        do the next hour's writes go to one place?
                        how big can one single value become?

move a slot while it is in use:
    copy, copy what has changed, repeat until little is left
    stop the writes, copy the rest, change the map
    the old owner refuses from now on
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import hashlib
import random
from collections import Counter

MACHINES = 20


def h(key: str) -> int:
    return int(hashlib.md5(key.encode()).hexdigest(), 16)


def spread(counts: Counter[int], partitions: int) -> list[int]:
    return [counts[p] for p in range(partitions)]


def moved_with_modulo(keys: list[str], nodes: int) -> float:
    """Share of keys that change machine when one node is added, using hash % N."""
    return sum(h(k) % nodes != h(k) % (nodes + 1) for k in keys) / len(keys)


def moved_with_slots(keys: list[str], nodes: int, slots: int = 1024) -> float:
    """The same with fixed slots. The new node takes some from each old node."""
    owner = [slot % nodes for slot in range(slots)]
    new_owner = list(owner)
    seen: Counter[int] = Counter()
    for slot, node in enumerate(owner):
        seen[node] += 1
        if seen[node] % (nodes + 1) == 0:  # every (nodes+1)-th slot of each node
            new_owner[slot] = nodes
    return sum(owner[h(k) % slots] != new_owner[h(k) % slots] for k in keys) / len(keys)


def chat() -> list[tuple]:
    """100 days of messages: (day, number, user, room)."""
    rng = random.Random(1)
    sizes = [rng.choice([2, 5, 20, 100]) for _ in range(500)]
    members = [rng.sample(range(3000), size) for size in sizes]
    rows = []
    for number in range(100_000):
        room = rng.randrange(500)
        rows.append((number / 1000, number, rng.choice(members[room]), room))
    return rows


CHAT_KEYS = {
    "time": lambda day, number, user, room: int(day) * MACHINES // 100,
    "number": lambda day, number, user, room: h(f"message {number}") % MACHINES,
    "user": lambda day, number, user, room: h(f"user {user}") % MACHINES,
    "room": lambda day, number, user, room: h(f"room {room}") % MACHINES,
}


def machines(answers: list[list[tuple]], key) -> float:
    """On how many machines do the rows of one answer lie, on average?"""
    # key(*row) is key(row[0], row[1], ...)
    counts = [len({key(*row) for row in rows}) for rows in answers if rows]
    return sum(counts) / len(counts)


def busiest(rows: list[tuple], key) -> float:
    """Share of these writes that goes to the busiest machine."""
    return max(Counter(key(*row) for row in rows).values()) / len(rows)


if __name__ == "__main__":
    # One day of events in a store that has one range for each quarter.
    stamps = [f"2026-12-21T{m // 60:02}:{m % 60:02}" for m in range(24 * 60)]
    by_range = Counter((int(s[5:7]) - 1) // 3 for s in stamps)
    by_hash = Counter(h(s) % 4 for s in stamps)
    print("timestamp keys by range:", spread(by_range, 4))
    print("timestamp keys by hash: ", spread(by_hash, 4))

    keys = [f"user:{i}" for i in range(10_000)]
    print(f"add a 5th node, hash % N:    {moved_with_modulo(keys, 4):.0%} of keys move")
    print(f"add a 5th node, fixed slots: {moved_with_slots(keys, 4):.0%} of keys move")

    rows = chat()
    opened = [[r for r in rows if r[3] == room][-50:] for room in range(100)]
    wrote = [[r for r in rows if r[2] == user and r[0] >= 93] for user in range(100)]
    today = [r for r in rows if r[0] >= 99]
    print("cut by   one room  one user  busiest")
    for name, key in CHAT_KEYS.items():
        room, user = machines(opened, key), machines(wrote, key)
        print(f"{name:8} {room:8.1f} {user:9.1f} {busiest(today, key):8.0%}")
```

</div>
</div>

Output:

```text
timestamp keys by range: [0, 0, 0, 1440]
timestamp keys by hash:  [358, 352, 374, 356]
add a 5th node, hash % N:    80% of keys move
add a 5th node, fixed slots: 20% of keys move
cut by   one room  one user  busiest
time          5.5       1.4     100%
number       18.4       2.9       6%
user          9.8       1.0       8%
room          1.0       1.6       7%
```

A fifth node should take a fifth of the data. Fixed slots move about that much. Modulo moves four times as much.

## At work: do you need this, and with which key?

Splitting the data is expensive. Every program that touches it has to change, and you can hardly go back. A single database server today can hold several terabytes and handle thousands of writes a second. So first find out what really hurts, and try what is cheaper.

| What hurts | Try this first |
| --- | --- |
| Reads are slow | an index, a [cache](/distributed-systems/scaling/caches/), [followers](/distributed-systems/replication/leader-follower/) |
| One table is huge, and most of it is old | move the old rows to another table or to cheap storage |
| One table gets most of the writes | give this table a database of its own |
| Too many small writes | collect them, and write a hundred at a time |
| All of that is done, or you know that it will not last for a year | now split, by a key |

And then with which key? Practise the choice. In each of these cases, one answer is clearly better than the others.

{% include drill.html id="ds-key-shops" %}

{% include drill.html id="ds-key-sensors" %}

{% include drill.html id="ds-key-login" %}

{% include drill.html id="ds-key-likes" %}

## At work: move the data while people use it

Here is Step 10 with a real database. Two machines, each with its own SQLite tables. Slot 12 moves from the first to the second, and between two portions of the copy, customers place new orders and change old ones.

Look at one detail first, because it makes everything simple. Each machine counts its changes, and writes the number next to the row that was changed. Then "copy everything" and "copy what has changed since" are the *same* question: *all rows of this slot with a number above N, in the order of the numbers.*

```python
import random
import sqlite3

SLOT = 12
UPSERT = """INSERT INTO orders VALUES (?, ?, ?, ?) ON CONFLICT (id)
            DO UPDATE SET state = excluded.state, change = excluded.change"""


class Machine:
    def __init__(self, name: str, slots: set[int]) -> None:
        self.name, self.mine, self.elsewhere = name, slots, {}
        self.db = sqlite3.connect(":memory:")
        self.db.execute("CREATE TABLE orders (id PRIMARY KEY, slot, state, change)")
        self.changes = 0

    def write(self, slot: int, order: int, state: str) -> str:
        if slot not in self.mine:  # the machine has the last word
            return self.elsewhere.get(slot, "try again")
        self.changes += 1
        with self.db:
            self.db.execute(UPSERT, (order, slot, state, self.changes))
        return "ok"

    def changed(self, slot: int, after: int, limit: int) -> list[tuple]:
        question = "SELECT * FROM orders WHERE slot = ? AND change > ? ORDER BY change"
        return self.db.execute(question, (slot, after)).fetchmany(limit)

    def take(self, rows: list[tuple]) -> None:
        with self.db:
            self.db.executemany(UPSERT, rows)
        # My own next change must get a higher number than all copied ones.
        # Otherwise the *next* move of this slot would not find it.
        self.changes = max([self.changes, *(row[3] for row in rows)])


def careless(old: Machine, new: Machine):
    rows = old.changed(SLOT, 0, 10**9)  # all that is there now
    for start in range(0, len(rows), 100):
        new.take(rows[start : start + 100])
        yield  # meanwhile, customers write
    old.mine.remove(SLOT)
    old.elsewhere[SLOT] = new.name
    new.mine.add(SLOT)


def careful(old: Machine, new: Machine):
    done = 0
    while len(rows := old.changed(SLOT, done, 100)) > 20:
        new.take(rows)  # copying and catching up are the same step
        done = rows[-1][3]
        yield
    old.mine.remove(SLOT)  # stop. Whoever comes now hears "try again"
    yield
    new.take(old.changed(SLOT, done, 10**9))  # the last few
    old.elsewhere[SLOT] = new.name
    new.mine.add(SLOT)


def trial(move) -> None:
    rng = random.Random(4)
    machines = {"m1": Machine("m1", {SLOT}), "m5": Machine("m5", set())}
    truth, client, refused = {}, "m1", 0  # `client` is the client's own old map

    def customers(count: int) -> None:
        nonlocal client, refused  # these two belong to `trial`
        for _ in range(count):
            order = len(truth)
            if truth and rng.random() < 0.5:
                order = rng.randrange(len(truth))
            state = "changed" if order in truth else "new"
            answer = machines[client].write(SLOT, order, state)
            if answer in machines:  # "not mine, ask m5"
                client = answer
                answer = machines[client].write(SLOT, order, state)
            if answer == "ok":
                truth[order] = state
            else:
                refused += 1

    customers(4000)
    for _ in move(machines["m1"], machines["m5"]):
        customers(10)
    customers(1000)
    there = {row[0]: row[2] for row in machines["m5"].changed(SLOT, 0, 10**9)}
    missing = sum(order not in there for order in truth)
    outdated = sum(there.get(order, state) != state for order, state in truth.items())
    print(f"{move.__name__}: {len(truth)} orders, {missing} missing,", end=" ")
    print(f"{outdated} outdated, 'try again' {refused} times")


if __name__ == "__main__":
    trial(careless)
    trial(careful)
```

```text
careless: 2612 orders, 84 missing, 31 outdated, 'try again' 0 times
careful: 2619 orders, 0 missing, 0 outdated, 'try again' 10 times
```

The careless version is what most people write first, and it does not give any error. The orders are simply not there, and you find out when customers call.

Four things to take with you.

- **A row may be copied twice.** `UPSERT` writes a new row or replaces the old one, so a second copy does no harm.
- **Deleted rows leave no trace.** A query for changed rows can't find a row that is gone. While a move is running, mark rows as deleted and remove them later.
- **In PostgreSQL, a number can appear late.** Here, the numbers become visible in their order. In a database where many transactions run at the same time, change 41 may be committed *after* change 42. If the copy is at 42 by then, 41 is lost, without any error. The page about [the log](/distributed-systems/scaling/the-log/) has the whole story, and the SQL. One more step makes the move safe in any case. After the stop, wait until all transactions that began before it have ended. Then compare number and change of *every* row of the slot on both sides, and copy what differs. That also finds the deleted ones.
- **You will need this more often than partitioning.** An old database is replaced by a new one. One table moves into a service of its own. It is always the same problem, and always the same four steps: copy, catch up, stop for a moment, change over. The page about [changing a running system](/distributed-systems/operations/changing-a-running-system/) comes back to it.

## Pitfalls at work

The steps above choose a key, and move one slot from one machine to another. This section is about the day when the key itself turns out to be wrong, and about a cure that is applied before anybody has done the sum. Each heading is a question that somebody with experience asks of data that is spread over machines. Ask it of your own first. Then read what it finds.

### The key was wrong. In which order do readers, writers and the old rows move?

**It shows itself like this.** A table of sensor readings is cut by month. Every question is "the last day of sensor 4711", and each one has to ask all the parts. The team builds the new layout, cut by sensor, copies everything over on a weekend, and switches on Monday. On Tuesday, readings from the weekend are missing.

Limits says that a poor key is hard to undo: all the data must be written again. Step 10 shows the order for one slot. For a whole table and a new key, the order is the same idea with one more step, and it is the order that goes wrong.

```python
# This one stands alone.
def missed(steps: list[str]) -> list[int]:
    """A table moves from an old layout to a new one while 100 rows are
    written during every step. How many rows does a reader fail to find?"""
    tables: dict[str, set[int]] = {"old": set(), "new": set()}
    read_from, write_to = ["old"], "old"
    written: list[int] = []
    result = []
    for step in steps:
        if step == "readers: both":
            read_from = ["old", "new"]
        elif step == "writers: new":
            write_to = "new"
        elif step == "copy":
            tables["new"] |= tables["old"]
        elif step == "readers: new":
            read_from = ["new"]
        elif step == "delete old":
            tables["old"] = set()
        for _ in range(100):  # the customers don't wait for us
            written.append(len(written))
            tables[write_to].add(written[-1])
        found = set().union(*(tables[name] for name in read_from))
        result.append(len(written) - len(found))
    return result


if __name__ == "__main__":
    plans = {
        "copy first": ["copy", "writers: new", "readers: new", "delete old"],
        "writers first": ["writers: new", "copy", "readers: new", "delete old"],
        "readers first": ["readers: both", "writers: new", "copy",
                          "readers: new", "delete old"],
    }
    for name, steps in plans.items():
        print(f"{name:14} rows not found after each step: {missed(steps)}")
```

```text
copy first     rows not found after each step: [0, 100, 100, 100]
writers first  rows not found after each step: [100, 200, 0, 0]
readers first  rows not found after each step: [0, 0, 0, 0, 0]
```

"Copy first" is the weekend plan. The rows that were written to the old layout after the copy never reach the new one, and after the last step they are gone. "Writers first" loses nothing in the end, but for two steps the readers look where the new rows are not. Only the last plan has a zero after every step: readers learn to look in both layouts *before* any writer moves, the writers switch, and only then is the old part copied, because now it no longer changes.

**What to do.** Five steps, each one live for a while before the next.

1. Readers look in both layouts. A row that is in both counts once.
2. Writers write to the new layout.
3. Copy the old rows over. They are finished, so nothing can overtake the copy. A row that is already in the new layout is never overwritten by the copy.
4. Compare: count the rows, and their sums, on both sides. Then let readers look in the new layout only.
5. Delete the old layout last, some days later. Until then there is a way back.

This is the general shape of the page about [changing a running system](/distributed-systems/operations/changing-a-running-system/): first everybody can live with the new, then the new begins.

**The question:** "at every step of this move, is there a row that a reader looks for in a place where it isn't?"

### One key is much hotter than the others. Is its machine?

**It shows itself like this.** A team learns that one customer makes a thousand times the requests of an ordinary one, spends two weeks on splitting that customer's key into a hundred parts, and makes "all orders of this customer" a hundred times as expensive. The machine that held the customer was never in trouble.

Step 8 has three cures for a hot key. Each of them costs something for ever. So do the sum first: a machine carries its share of all ordinary keys, and the hot key on top of that.

```python
# This one stands alone.
KEYS, MACHINES = 50_000, 24


def hot_machine(times_the_load: int) -> float:
    """One key carries many times the load of an ordinary key. How much
    does its machine carry, compared with an average machine?"""
    total = KEYS - 1 + times_the_load
    average = total / MACHINES
    its_machine = (KEYS - 1) / MACHINES + times_the_load
    return its_machine / average


if __name__ == "__main__":
    for times in (100, 1000, 10_000, 100_000):
        machine = hot_machine(times)
        print(f"the key has {times:7,} times the load of others,",
              f"its machine {machine:4.1f} times")
```

```text
the key has     100 times the load of others, its machine  1.0 times
the key has   1,000 times the load of others, its machine  1.5 times
the key has  10,000 times the load of others, its machine  4.8 times
the key has 100,000 times the load of others, its machine 16.3 times
```

A key that is a thousand times as busy as its neighbors makes its machine half again as busy as the others. That is worth watching, and no reason for surgery. At ten thousand times, the machine carries five times the average, and now the key should get a machine of its own. At a hundred thousand, ask whether one machine can carry this key at all. If it can't, the key must be split.

**What to do.** Measure the load of each machine, and of the busiest keys on it. Compare a machine with the average and with what one machine can carry. Then take the mildest cure that is enough: nothing, a machine of its own, or a split. A split key changes every question that needs the whole of it, so look at those questions first, as in Step 6.

**The question:** "what does the machine of this key carry in all, compared with the others and with its limit?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**Do two rules sort by the same thing?** A photo service has four machines with eight disks each. The machine is chosen by `n % 4` and the disk by `n % 8`, where n is the customer's number. Two disks of every machine are full, and six are empty.

```python
# This one stands alone.
from collections import Counter

MACHINES, DISKS, CUSTOMERS = 4, 8, 80_000


def used(disk_rule) -> str:
    on = Counter((n % MACHINES, disk_rule(n)) for n in range(CUSTOMERS))
    disks = sorted(disk for machine, disk in on if machine == 0)
    sizes = sorted({on[0, disk] for disk in disks})
    return f"machine 0 uses disks {disks}, with {sizes} customers on each"


if __name__ == "__main__":
    print("n % 8:       ", used(lambda n: n % DISKS))
    print("(n // 4) % 8:", used(lambda n: (n // MACHINES) % DISKS))
```

```text
n % 8:        machine 0 uses disks [0, 4], with [10000] customers on each
(n // 4) % 8: machine 0 uses disks [0, 1, 2, 3, 4, 5, 6, 7], with [2500] customers on each
```

Everybody on machine 0 has a number that can be divided by 4, so `n % 8` can only be 0 or 4. The first rule has used up what the second one wanted to sort by. A good hash in place of the number changes nothing as long as both rules use the *same* hash, because 4 still divides 8. Each level needs something of its own to sort by: what is left of the number after the first rule took its part, as in the second line, or a second, different hash.

The same trap is in every stack of two layers: a load balancer and a partition rule that both hash the customer, or shards and the threads inside a shard. Whenever two rules sit on top of each other, count how many of the lower places one upper place really uses.

Getting there is its own piece of work. With the new rule, seven of eight customers change their disk, though not their machine. New pictures go by the new rule. A picture is looked for in the new place and then in the old one, until everything has been copied. The old copy is deleted last, after a comparison.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>User accounts were moved from one database to eight, cut by user id. Each of the eight still has its rule "an email address may exist only once". A month later, support finds addresses with two accounts.</summary>

The rule is checked by each database for its own rows, and two accounts with one address can lie on two machines. The key is the user id, and the address is "something else", as in [Step 7](#step-7-finding-rows-by-something-else). A rule about the whole needs one place that sees the whole: a small table of its own, cut by email address, into which the address is written first, with the unique rule there. Before that goes live, the pairs that exist already have to be found and merged.

</details>

<details class="check" markdown="1">
<summary>A team moves a table to a new layout. The copy job runs for three days. The new layout already takes all writes, and readers look in both. After the copy, some rows show values from three days ago.</summary>

*In which order?* The order was right, and step 3 was not: the copy overwrote. A row that a customer changed on the second day stood in the new layout with its new value, and on the third day the copy job arrived with the old one. The copy may only add what is missing. In SQL, that is an `INSERT` that does nothing when the row is there. Or each row carries a version, and the higher one stays.

</details>

<details class="check" markdown="1">
<summary>A chat system is cut by room. One room, the company's "general" room with 40,000 members, makes its machine slow at nine every morning. Somebody suggests more machines.</summary>

*Is its machine hot?* Yes, and more machines do nothing for it, because one key lives on one machine whatever their number is. Do the sum: what does this room need at nine, and can one machine alone carry it? If yes, give it a machine of its own. If not, the room has to be split, and then "the last 50 messages of the room" must still be answered from one place, so split by time within the room and not at random.

</details>

## Where it shows up

- **Redis Cluster** uses 16,384 fixed hash slots. A node that does not own the slot answers `MOVED` and names the node that does.
- **Apache Kafka** splits each topic into a fixed number of partitions and picks one by hashing the message key.
- **Cassandra** and **DynamoDB** hash the partition key. DynamoDB also splits partitions that run hot.
- **Bigtable, HBase, Spanner, CockroachDB and TiKV** partition by key range and split automatically.
- **Vitess** (for MySQL) and **Citus** (for PostgreSQL) add sharding on top of an existing single-node database.

## The paper

{% include paper.html id="chang-2006" %}

## Limits

- **A poor partition key is hard to undo.** Changing it means rewriting all the data. [The order in which to do it](#the-key-was-wrong-in-which-order-do-readers-writers-and-the-old-rows-move) is above.
- **Hot keys defeat every scheme.** Partitioning spreads many keys. It cannot spread one.
- **Rebalancing is real work.** Moving a partition copies gigabytes while the system is serving traffic. Copy slowly and on purpose, or the cure hurts more than the overload. And begin before the machines are full.
- **Cross-partition queries are slow.** A query that asks every partition is as slow as the slowest one and uses the whole cluster for one request.
- **More partitions is not always better.** Each partition has overhead: files, memory and a replication group. Thousands of near-empty partitions waste resources.

## Check yourself

<details class="check">
<summary>An events table is range-partitioned on the event timestamp. Writes are slow and one machine is at 100% while the others are idle. Why, and what would you change?</summary>
<p>New events all have recent timestamps, so they all fall in the last range and one partition takes every write. Partition on something that spreads writes, such as a hash of the device id, or put the device id first in a compound key so that each device's events still sort by time.</p>
</details>

<details class="check">
<summary>With hash % N, going from 10 to 11 machines moves roughly what share of keys? What share would be ideal?</summary>
<p>About 10 in 11, or 91%. A key stays put only if its hash gives the same remainder for both divisors. Ideally only the new machine's fair share moves: 1 in 11, about 9%.</p>
</details>

<details class="check">
<summary>Users are partitioned by user id. The product needs "log in by email address". Why is that expensive, and what are the two usual answers?</summary>
<p>The email does not tell you which partition the user is in, so a lookup would have to ask all of them, and each one would need an index on email to answer quickly. Either accept that, or keep a second table from email to user id, partitioned by email. Then a login touches two machines, but every change of an email is two writes that must both happen.</p>
</details>

<details class="check">
<summary>A cluster uses 16,384 fixed slots on 4 machines and adds a fifth. How many slots does each machine own before and after, and how many slots move in total?</summary>
<p>Before: 4,096 each. After: about 3,277 each. Each old machine hands about 819 slots to the new one, so about 3,277 slots move, a fifth of the data, and every one of them moves to the new machine. No key's slot number changed.</p>
</details>

<details class="check">
<summary>A query must ask all 100 partitions and wait for every answer. Each partition answers within 10 ms 99% of the time and takes a second otherwise. How often does the whole query take a second?</summary>
<p>It is fast only if all 100 are fast: 0.99 to the power 100 is about 0.37. So about 63% of queries take a second. Rare slowness in each part becomes the normal case for anything that fans out, which is the strongest reason to design keys so that common operations touch one partition.</p>
</details>

<details class="check">
<summary>A colleague wants to move a customer's data to another machine at night: copy all rows, then change the map. "At night nobody orders anything." What do you say?</summary>
<p>"Nobody" is a guess, and one order is enough. Between the copy and the change of the map, every write to the old machine is lost, without any error message. After the copy, copy once more what has changed since it began, then stop the writes for this customer for a moment, copy the last changes, and only then change the map. And from then on the old machine must refuse this customer, because somebody may still have the old map.</p>
</details>
