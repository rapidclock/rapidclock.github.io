---
title: Why Distribute, and What It Costs
description: The three reasons to spread a system over several machines, the new kind of failure you get in return, and how to tell whether more machines make you more reliable or less.
kind: concept
level: Beginner
time: 46 min
next:
  - /distributed-systems/foundations/partial-failure/
papers:
  - waldo-1994
---

## The problem

Your shop's backend runs on one server. It is simple and it works, until one of three things happens:

- **The machine dies at 2 a.m.** The disk fails or the power supply goes. The shop is closed until someone fixes it.
- **Black Friday needs more than one machine can give.** You can buy a bigger server only so many times.
- **Customers in Sydney wait on a server in Virginia.** Every round trip costs about 200 ms, and no amount of code tuning makes light go faster.

These are the three reasons anyone distributes a system: **availability**, **scale** and **latency**. The fix for all three is the same: more machines, in more places, working together. Each machine taking part is called a **node**. This track is about what "working together" costs.

## Building the idea

### Step 1: One machine fails as a unit

A single server is either up or down. When it is down, nothing runs, so nothing can go wrong in a confusing way. Your program never has to ask "did the other half of me finish?".

### Step 2: Two machines can fail halfway

Add a second server and new states appear:

- One is up and one is down.
- Both are up but the cable between them is cut.
- Both are up, and each believes the other one is dead.

This is **partial failure**: part of the system is broken, the rest keeps running, and the running part cannot be sure which part is broken. Almost every idea in this track exists to cope with it.

### Step 3: More machines means more failures

Suppose each machine is up 99.9% of the time, which people call "three nines". That is about 9 hours down a year. What about a system built from many of them? It depends on how the system uses them.

- **You need all of them** (a request passes through each one). Availability is `0.999` multiplied by itself once per machine. With 100 machines that is 90.5%, about 35 days down a year.
- **You need any one of them** (they are copies). The system is down only when every copy is down at once. With 3 copies that is one second in 30 years.

Same machines, opposite results. **Adding machines makes you less reliable by default. Redundancy is something you design.**

A chain that is too long can also be made shorter. Ask of every machine in it: is it needed *at the moment of the request*? The confirmation email does not have to be sent before the order page appears. Put a note into a queue, and the mail server may be down for an hour without a customer noticing. A price that changes once a day can be read from a copy. Every part that you take out of the moment is one factor less in the product. (So write the note where the request writes anyway, for example into a table of the same database. A queue on a machine of its own is a new factor in the place of the old one.)

### Step 4: Redundancy needs agreement

Copies only help if they hold the same data. Keeping copies the same while machines fail halfway is the hard part, and many of the best solutions need "more than half of the machines" to be up. The reason is short: any two groups that are each more than half of the machines have at least one machine in common. So whatever one majority has decided, somebody in the next majority remembers. Keep that sentence. It comes back in [quorums](/distributed-systems/replication/quorums/) and in [consensus](/distributed-systems/consensus/the-problem/).

### Step 5: How long things take, and how much one machine can do

You cannot judge whether you need a second machine without a feeling for a few sizes. Nobody needs the exact figures. What matters is how many zeros they have.

| What happens | About how long | Fits into one second |
| --- | --- | --- |
| Read something from memory | 100 nanoseconds | 10,000,000 times |
| Read something from an SSD | 100 microseconds | 10,000 times |
| Ask another machine in the same data centre | 500 microseconds | 2,000 times |
| Ask a machine on the other side of a continent | 60 milliseconds | 16 times |
| Ask a machine on the other side of the world | 200 milliseconds | 5 times |

Asking the machine next door takes thousands of times longer than looking into your own memory. So a function that made 200 quick lookups in memory becomes a disaster when each lookup becomes a call to another service: 200 calls in a row, half a millisecond each, are a tenth of a second.

Now the other half: how much work is there? Take the number of people, multiply by what each does in a day, and divide by the 86,400 seconds of a day. At busy times it is several times the average, so multiply by 5 or 10.

A million people who open 20 pages a day make 20,000,000 / 86,400, or about 230 pages a second. Call it 2,000 at the busiest moment. That is within reach of a single good server, because one database on one machine can look up tens of thousands of rows a second. [At work](#at-work-is-one-machine-enough) lets you measure your own computer.

So most systems do not need a second machine for the *amount* of work. They need it for the first and the third reason at the top of this page: a machine can die, and the world is large.

### Step 6: A working definition

A **distributed system** is a set of computers that share no memory, talk only by sending messages, and try to look like one system to their users. Leslie Lamport's version is less formal and more accurate: "A distributed system is one in which the failure of a computer you didn't even know existed can render your own computer unusable."

### Step 7: Eight things that are not true

In the 1990s Peter Deutsch and colleagues at Sun listed the assumptions that newcomers build into their code. All of them are false:

1. The network is reliable.
2. Latency is zero.
3. Bandwidth is infinite.
4. The network is secure.
5. Topology (which machine is connected to which) doesn't change.
6. There is one administrator.
7. Transport cost is zero.
8. The network is homogeneous (the same kind of equipment everywhere).

The first two cause most of the bugs. The next two pages take them apart.

## What people get wrong

- **"More machines, more reliable."** Only where they are copies. Where a request needs all of them, every machine added is another way for the request to fail.
- **"Three nines per machine means three nines for the system."** A request through ten such machines in a row gets about two nines. Availability multiplies along a chain, and nobody sees it happen because each team's own dashboard still says 99.9%.
- **"Redundant copies fail independently."** The arithmetic of "any one of three" assumes so. Copies that share a bug, a configuration push, a power feed or a dependency fail together, and that is how redundant systems actually go down.
- **"Distribution is for scale."** Most systems that are distributed could fit on one machine. They are distributed so that a dead machine is not an outage, or so that the data is near its users.
- **"A remote call is a function call that takes longer."** A function call cannot half-happen. A remote call can succeed, fail, or leave you not knowing which, and code that ignores the third outcome is wrong.
- **"We will add fault tolerance later."** Partial failure is not a feature to add. It decides what your interfaces must look like: what is safe to retry, what carries a timeout, who holds the truth.

## Try it yourself

{% include viz.html type="availability" %}

Set the number of machines and how reliable each one is, then switch between **need all**, **need any** and **need a majority**. Watch a simulated year go by.

1. Start with 1 machine at 99.9%. Note the downtime.
2. Go to 20 machines with **need all**. A dashed, empty circle is a machine that had an outage in that week. The system is down whenever there is one.
3. Switch to **need any** with 3 machines. Try to catch an outage: **Run another year** draws a new one each time. You won't find any. With 2 machines of 99%, the first one comes in year 4.
4. Go back to 99.9% and try **need a majority** with 3, then 4, then 5 machines. Compare "Expected downtime a year": four is no better than three. Build 4 shows why.

## Build it by hand

You will build a small availability calculator: three formulas, one per way of combining machines, and a table that compares them. Type it out. It takes ten minutes, and the numbers are more convincing when your own code prints them.

### Build 1: Decide what one machine is

One number describes a machine: `p`, the fraction of time it is up. 0.999 means it is down for about nine hours a year. Assume machines fail independently, which means one machine failing tells you nothing about the others. Real machines share racks, power and bugs, so this assumption flatters every result about copies (Builds 3 and 4). For a chain (Build 2) it is the other way around: parts that fail together cost you one outage, and not several.

### Build 2: Every machine is needed

A request that passes through ten services needs all ten. Each is up with probability `p`, and for independent events you multiply. (The import is for Build 4.)

```python
from math import comb


def need_all(p: float, n: int) -> float:
    """Every one of n machines must be up, like links in a chain."""
    return p**n
```

Multiplying numbers below 1 only ever shrinks them. That one line is why long call chains are fragile.

### Build 3: Any one machine will do

With copies, the system is down only when every copy is down at the same moment. Work out that unlucky case and subtract it from 1.

```python
def need_any(p: float, n: int) -> float:
    """At least one of n copies must be up."""
    return 1 - (1 - p) ** n
```

`1 - p` is the chance that one machine is down. Raising it to the power `n` gives the chance that all are down together.

### Build 4: A majority is needed

"More than half" sits between the two. The system is up when exactly 3 of 5 are up, or exactly 4, or all 5, so add those cases.

Do it by hand once, with three machines that are each up 90% of the time. A majority is two.

- All three are up: 0.9 × 0.9 × 0.9 = 0.729.
- Exactly two are up, and one is down: 0.9 × 0.9 × 0.1 = 0.081. But this can happen in three ways, because the one that is down can be the first, the second or the third. That makes 3 × 0.081 = 0.243.
- Together: 0.729 + 0.243 = 0.972.

The function does the same for any number. "In how many ways" is what `comb` counts.

```python
def need_majority(p: float, n: int) -> float:
    """More than half must be up. This is what consensus needs."""
    need = n // 2 + 1
    return sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(need, n + 1))
```

`comb(n, k)` counts the ways to choose which `k` machines are the ones that are up. Each such choice has probability `p**k * (1 - p)**(n - k)`: `k` machines up, the rest down. Note `n // 2 + 1`, which is 3 for both 4 and 5 machines. A fourth machine raises the bar without adding slack.

### Build 5: Make the numbers readable

A figure like 99.9997% means little to a person. Turn it into downtime per year.

```python
def downtime_per_year(availability: float) -> str:
    seconds = (1 - availability) * 365 * 24 * 3600
    if seconds >= 3600:
        return f"{seconds / 3600:7.1f} hours"
    if seconds >= 60:
        return f"{seconds / 60:7.1f} minutes"
    return f"{seconds:7.1f} seconds"
```

### Build 6: The table

```python
p = 0.999
rows = [
    ("1 machine", p),
    ("need all of 10", need_all(p, 10)),
    ("need all of 100", need_all(p, 100)),
    ("need any of 2", need_any(p, 2)),
    ("need any of 3", need_any(p, 3)),
    ("need majority of 3", need_majority(p, 3)),
    ("need majority of 4", need_majority(p, 4)),
    ("need majority of 5", need_majority(p, 5)),
]
for label, a in rows:
    print(f"{label:20} {a * 100:11.7f}%  down {downtime_per_year(a)} a year")
```

Read it from top to bottom. The same machine, 99.9% available, gives you anything from 834 hours to a fraction of a second of downtime a year. What decides is how the machines are used together, and not how good each one is.

### Check it

- `need_all(p, 1)`, `need_any(p, 1)` and `need_majority(p, 1)` must all equal `p`.
- `need_majority(p, 3)` must be larger than `need_majority(p, 4)`.
- Break it on purpose: change `n // 2 + 1` to `(n + 1) // 2`. Now 2 of 4 counts as enough, and the line for 4 machines shows 0.1 seconds a year where 3 machines have 1.6 minutes. That "improvement" is a bug, and it is called split brain. If the network splits four machines into two and two, both halves believe that they may go on. (What they do then stands in [Leader and Follower Replication](/distributed-systems/replication/leader-follower/#step-5-how-failover-goes-wrong).)

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Measure it.** Replace the formulas with a simulation of 200,000 hours, in which each of 3 machines is down at random. Use `p = 0.9`. With 0.999, outages are so rare that your result depends on luck. (All: about 0.73. A majority: 0.97. Any: 0.999. The formulas say 0.7290, 0.9720 and 0.9990)
2. **A whole rack fails.** With a probability of 0.0001, all the machines go down together. What does "need any of 3" at `p = 0.999` still promise? (52.6 minutes a year in place of a fraction of a second)
3. **Which part decides?** A request needs four services, one after the other, and then a majority of 3 database machines. Everything is up 99.9% of the time. Which part causes the downtime, and what is the cheapest repair? (The database 1.6 minutes a year, the services 35 hours. Two copies of each service bring the whole down to 3.7 minutes)
4. **Back of an envelope.** A photo service has 3 million users. Each looks at 40 photos a day and uploads one a week. A photo is 2 MB. At the busiest moment there are five times as many as on average. How many views and uploads a second is that, and how much new storage in a year? Which of the three reasons for more machines applies? (1,400 views and 5 uploads a second on average, and five times as many at the busiest moment. 310 TB a year. One of the three reasons decides, and only for one part of the system. No program needed)

<details class="check" markdown="1">
<summary>Solutions 1 and 2: a simulated year, and a rack that fails</summary>

```python
# Goes below the program from "In code".
import random

HOURS = 200_000


def measure(p: float, n: int, rack_down: float = 0) -> dict[str, float]:
    rng = random.Random(1)
    held = {"all": 0, "majority": 0, "any": 0}
    for _ in range(HOURS):
        up = sum(rng.random() < p for _ in range(n))
        if rng.random() < rack_down:
            up = 0  # the whole rack loses its power
        held["all"] += up == n
        held["majority"] += up > n // 2
        held["any"] += up >= 1
    return {rule: hours / HOURS for rule, hours in held.items()}


if __name__ == "__main__":
    p = 0.9
    print("measured:", measure(p, 3))
    formulas = need_all(p, 3), need_majority(p, 3), need_any(p, 3)
    print("formulas:", *(f"{a:.4f}" for a in formulas))
    for rack_down in (0, 0.0001):
        up = need_any(0.999, 3) * (1 - rack_down)
        print(f"rack down {rack_down}: any of 3 down {downtime_per_year(up)}")
```

```text
measured: {'all': 0.728645, 'majority': 0.971665, 'any': 0.999075}
formulas: 0.7290 0.9720 0.9990
rack down 0: any of 3 down     0.0 seconds
rack down 0.0001: any of 3 down    52.6 minutes
```

One failure that hits all the copies at once, in one hour out of 10,000, turns a fraction of a second into almost an hour a year. After that, a fourth and a fifth copy in the same rack change nothing. Put the copies in different places, and roll out changes to one of them at a time.

</details>

<details class="check" markdown="1">
<summary>Solution 3: which part decides?</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    database = need_majority(0.999, 3)
    services = need_all(0.999, 4)
    print("database:      ", downtime_per_year(database))
    print("four services: ", downtime_per_year(services))
    print("both together: ", downtime_per_year(database * services))
    pairs = need_any(0.999, 2) ** 4
    print("two of each:   ", downtime_per_year(database * pairs))
```

```text
database:           1.6 minutes
four services:     35.0 hours
both together:     35.0 hours
two of each:        3.7 minutes
```

The database is the part that everybody worries about, and it is not the problem. The four services in front of it, which hold no data, cause nearly all the downtime. They are also the easiest to repair: a second copy of each brings 35 hours down to under four minutes. Always look for the weakest link before you strengthen anything.

One thing is missing in this sum: somebody has to choose between the two copies. If that is one machine in front of each service, and it is up 99.9% of the time as well, the sum is 35.0 hours again, and nothing is won. So whoever chooses needs a second copy, too, or the caller has to know both addresses.

</details>

<details class="check" markdown="1">
<summary>Solution 4: back of an envelope</summary>

- **Views:** 3,000,000 × 40 = 120 million a day. Divided by 86,400 that is about 1,400 a second, and 7,000 at the busiest moment.
- **Uploads:** 3,000,000 / 7 is about 430,000 a day, or 5 a second, and 25 at the busiest moment.
- **Storage:** 430,000 × 2 MB is 860 GB a day, and about 310 TB a year.
- **Network:** 7,000 views × 2 MB is 14 GB a second. This is the surprising one.

Looking up 7,000 entries a second is nothing special for one database, and 25 uploads even less. But 14 GB a second is 112 Gbit/s, about ten times what the network line of an ordinary server carries, and the disks have to take 310 TB more every year. (There are special machines for this. Netflix has sent 800 Gbit/s from a single one. But then everything hangs on one machine in one place.) So the photos themselves go to a storage service with copies near the users, and the list of who owns which photo can stay in one ordinary database, with a second machine ready in case the first one dies.

So the reason is **scale**, and for the photos only. Copies near the users also bring latency down, and they survive the death of one machine. That comes on top. And that is the use of such a sum. It does not only say "more machines". It says for which part.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
p = chance one machine is up

need all n:        p * p * ... * p            (n times)
need any of n:     1 - (chance all n are down)
                   = 1 - (1 - p) to the power of n
need a majority:   add up the chance of every case
                   where more than n/2 are up
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from math import comb


def need_all(p: float, n: int) -> float:
    """Every one of n machines must be up, like links in a chain."""
    return p**n


def need_any(p: float, n: int) -> float:
    """At least one of n copies must be up."""
    return 1 - (1 - p) ** n


def need_majority(p: float, n: int) -> float:
    """More than half must be up. This is what consensus needs."""
    need = n // 2 + 1
    return sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(need, n + 1))


def downtime_per_year(availability: float) -> str:
    seconds = (1 - availability) * 365 * 24 * 3600
    if seconds >= 3600:
        return f"{seconds / 3600:7.1f} hours"
    if seconds >= 60:
        return f"{seconds / 60:7.1f} minutes"
    return f"{seconds:7.1f} seconds"


if __name__ == "__main__":
    p = 0.999
    rows = [
        ("1 machine", p),
        ("need all of 10", need_all(p, 10)),
        ("need all of 100", need_all(p, 100)),
        ("need any of 2", need_any(p, 2)),
        ("need any of 3", need_any(p, 3)),
        ("need majority of 3", need_majority(p, 3)),
        ("need majority of 4", need_majority(p, 4)),
        ("need majority of 5", need_majority(p, 5)),
    ]
    for label, a in rows:
        print(f"{label:20} {a * 100:11.7f}%  down {downtime_per_year(a)} a year")
```

</div>
</div>

Output:

```text
1 machine             99.9000000%  down     8.8 hours a year
need all of 10        99.0044880%  down    87.2 hours a year
need all of 100       90.4792147%  down   834.0 hours a year
need any of 2         99.9999000%  down    31.5 seconds a year
need any of 3         99.9999999%  down     0.0 seconds a year
need majority of 3    99.9997002%  down     1.6 minutes a year
need majority of 4    99.9994008%  down     3.1 minutes a year
need majority of 5    99.9999990%  down     0.3 seconds a year
```

All of these are averages. "8.8 hours a year" does not mean 44 minutes in every month. It means nothing at all for a year, and then nine hours on a Saturday. So before you promise a customer "never more than one hour a month", ask how long a single outage lasts, and not only how much they add up to.

A majority of 4 is down twice as long as a majority of 3: four machines still tolerate only one failure, and among four there are six pairs that can fail together, where three have only three.

<div class="callout callout-warn" markdown="1">
**These numbers assume machines fail independently.** They don't. Machines share racks, power, software versions and deploys. One bad config push takes down every copy at once, which is how most large outages happen. For copies, treat the formulas as the best case. (For a chain they are close to the worst case: when its parts fail together, that is one outage in place of several.)
</div>

## At work: is one machine enough?

Somebody says: "We expect half a million customers, so we need a cluster." (A **cluster** is a group of machines that work as one system.) Before anybody buys anything, do two sums.

**What will be asked of it?** This is a sum on the back of an envelope, and it is allowed to be wrong by a factor of two.

**What can one machine do?** Measure it. This program does so with SQLite, the small database that comes with Python. Run it on your own computer and look at the numbers it prints when you take the comparisons out.

```python
import os
import random
import sqlite3
import tempfile
import time


def per_second(count: int, work) -> float:
    start = time.perf_counter()
    for n in range(count):
        work(n)
    return count / (time.perf_counter() - start)


def busiest_second(people: int, actions_per_day: float, peak: float = 10) -> float:
    return people * actions_per_day / 86_400 * peak


if __name__ == "__main__":
    pages = busiest_second(500_000, actions_per_day=5)
    reads_needed = 5 * pages  # our page asks the database five times
    print(f"at the busiest moment: {pages:.0f} pages, {reads_needed:.0f} reads a second")

    db = sqlite3.connect(os.path.join(tempfile.mkdtemp(), "shop.db"))
    db.execute("CREATE TABLE product (id INTEGER PRIMARY KEY, price INTEGER)")
    db.executemany("INSERT INTO product VALUES (?, 1)", ((n,) for n in range(100_000)))
    db.commit()

    def read(_: int) -> None:
        wanted = random.randrange(100_000)
        db.execute("SELECT price FROM product WHERE id = ?", (wanted,)).fetchone()

    def write(n: int) -> None:
        db.execute("UPDATE product SET price = price + 1 WHERE id = ?", (n,))

    def write_and_save(n: int) -> None:
        write(n)
        db.commit()  # returns when the change is safe on disk

    reads = per_second(20_000, read)
    saves = per_second(300, write_and_save)

    start = time.perf_counter()
    for n in range(20_000):
        write(n)
    db.commit()  # all of them saved with one wait
    writes = 20_000 / (time.perf_counter() - start)
    print("this machine can do ten times as many:", reads > 10 * reads_needed)
    print("saving after every write is over 10 times slower:", saves < writes / 10)
```

```text
at the busiest moment: 289 pages, 1447 reads a second
this machine can do ten times as many: True
saving after every write is over 10 times slower: True
```

On the computer that checked this page it was about 190,000 reads a second, and 1,300 writes that were each saved to disk. Written together and saved once, it was 260,000. (If yours saves 40,000 a second, it hasn't asked a disk. On Fedora and on Debian 13, the folder for temporary files lives in memory: write `tempfile.mkdtemp(dir=".")`. On a Mac, SQLite doesn't wait for the drive unless you begin with `db.execute("PRAGMA fullfsync = ON")`.) That difference is worth remembering. Waiting for the disk costs far more than the work itself, and doing many things with one wait, called **batching**, will come up again and again in this track.

So the answer to the half million customers is: one machine is enough for the work. It is still not enough for the shop, because at 2 a.m. it may die. That is a different reason, and it leads to a different design: a second machine that stands ready with a copy of the data, and not a cluster that shares out the load.

Before you add machines for load, try the cheap things in this order: an **index** for the slow query, a [cache](/distributed-systems/scaling/caches/) for what is read again and again, a bigger machine, and [copies for reading](/distributed-systems/replication/leader-follower/). Splitting the data over [several machines](/distributed-systems/scaling/partitioning/) comes last.

An index is a second, sorted list that the database keeps for you, like the one at the back of a book. Without it, the question "which products cost 389?" makes the database read the whole table. Try it at the end of the program above:

```python
import sqlite3
import time

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE product (id INTEGER PRIMARY KEY, price INTEGER)")
rows = ((n, n * 7919 % 100_000) for n in range(100_000))
db.executemany("INSERT INTO product VALUES (?, ?)", rows)


def answers_per_second(count: int) -> float:
    start = time.perf_counter()
    for price in range(count):
        db.execute("SELECT id FROM product WHERE price = ?", (price,)).fetchall()
    return count / (time.perf_counter() - start)


if __name__ == "__main__":
    without = answers_per_second(200)
    db.execute("CREATE INDEX by_price ON product (price)")
    print("over 100 times faster with an index:", answers_per_second(20_000) > 100 * without)
```

```text
over 100 times faster with an index: True
```

Here it went from about 400 answers a second to more than 400,000, with one line of SQL. It has a price: every write now has to update the list as well. To find the query that needs one, put `EXPLAIN QUERY PLAN` in front of it (in PostgreSQL and MySQL it is `EXPLAIN`). The sign that everything is read is `SCAN` in SQLite, `Seq Scan` in PostgreSQL, and `ALL` in the column `type` in MySQL. (An `Index Scan` in PostgreSQL is the good one.)

## Pitfalls at work

The steps above show the sums while they hold. This section is about the days when they don't. Each heading is a question that somebody with experience asks when a team says "we made it redundant". Ask it of your own system first. Then read what it finds.

### Which part costs the most minutes?

**It shows itself like this.** A team spends a quarter on a third copy of the database. The next quarter has as many outages as the one before.

Everybody worries about the part that holds the data. So that part gets the work, whether it is the weakest or not. Do the sum for each part before anybody builds anything, and do it in minutes a month, because nobody feels the difference between 99.9% and 99.99%.

```python
# This one stands alone.
MINUTES_IN_A_MONTH = 30 * 24 * 60


def down(parts: dict[str, float]) -> float:
    """Minutes a month in which a request fails, if it needs every part."""
    up = 1.0
    for share in parts.values():
        up *= share
    return (1 - up) * MINUTES_IN_A_MONTH


if __name__ == "__main__":
    parts = {
        "the address book of the internet (DNS)": 0.9999,
        "one load balancer": 0.999,
        "web servers, any of three": 0.999999,
        "one settings service": 0.998,
        "database, two of three": 0.99999,
    }
    print(f"today: {down(parts):.0f} minutes a month")
    for name in parts:
        better = dict(parts)
        better[name] = 1 - (1 - parts[name]) / 10  # ten times as good
        print(f"  {down(better):4.0f} with a better part: {name}")
```

```text
today: 134 minutes a month
   130 with a better part: the address book of the internet (DNS)
    95 with a better part: one load balancer
   134 with a better part: web servers, any of three
    57 with a better part: one settings service
   134 with a better part: database, two of three
```

A request needs all five parts, so the chances multiply, as in [Step 3](#step-3-more-machines-means-more-failures). Making the database or the web servers ten times better changes nothing that anybody could measure. The settings service, which nobody thinks about because it holds no customer data, costs more than half of all the minutes.

**What to do.** List every part that a request passes, also the boring ones: the name lookup, the balancer, the login, the settings, the certificate. Give each a number, even a rough one from last year's incidents. Then repair the largest. Then do the sum again, because now another part is the largest.

**The question:** "which part costs the most minutes?" If the answer is a feeling, nobody has done the sum.

### What do the copies have in common?

**It shows itself like this.** Three copies of a service, each up 99% of the time. On paper, at least one of them is up 99.9999% of the time, which is half a minute of darkness a year. In the real year, all three were down together for an hour, on the day of a bad release.

"Any one of three" multiplies three chances, and that is only allowed if the three fail *for different reasons*. One shared hour a year is more than a hundred times the half minute that the three copies were bought for. The shared causes decide, and the sum on paper never sees them.

**What to do.** Write down what all copies share, and expect the list to be long:

- the same version of the program, and so the same bug, on the same day
- the same settings, pushed to all of them by one command
- the same room, power line and network switch
- the same certificate, which runs out on all of them in the same minute
- the same database or service behind them
- the same clock, the same full disk of logs, the same customer who sends the one request that crashes it

For each line, ask whether the copies can be made to differ. The cheapest and strongest answer is time: **never change all copies at once.** New versions and new settings go to one copy first, and to the others when that one has run for a while. [Changing a Running System](/distributed-systems/operations/changing-a-running-system/) is about that. Different rooms cost money. Different days cost nothing.

**The question:** "what could take all of them down in the same minute?" Every answer is a part of the chain that has no copy.

### Has the spare ever done the job?

**It shows itself like this.** The main database fails. There is a standby, and the plan says that it takes over in a minute. It takes four hours. The standby had an old certificate, its settings were from last spring, and the script that switches over wanted to log in to the machine that had just died.

A copy that has never worked is a hope, and its availability belongs into the sum as a question mark. What decides is not that a spare exists, but how long the switch takes: four failures a year with a switch of five minutes are 20 minutes of darkness. Four failures with four hours each are 16 hours.

**What to do.** Switch on purpose, on a quiet Tuesday, with everybody at their desks, and measure how long it takes. Do it again every few months, because settings drift. The same holds for the backup: a backup counts from the day on which somebody has restored it and read the data, and not before.

**The question:** "when did we last switch over on purpose, and how long did it take?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**Is it the width of the line, or its length?** A warehouse program moves its database to a data center 14 ms away. A page that took 60 ms now takes 1.7 seconds. Somebody proposes a line with ten times the bandwidth, and somebody else a database server that is twice as fast.

Do the sum for one question first. Its 1,000 bytes are 8,000 bits. On a line with 100 Mbit/s they pass in 0.08 ms, and on one with 1,000 Mbit/s in 0.008 ms. The work in the database is 0.1 ms. The way there and back is 14 ms, and neither proposal touches it. A wider line carries *more at once*. It does not carry anything *sooner*. The page asks 121 questions, one after the other: 121 × 14.1 ms = 1.7 seconds. The wider line saves 9 ms of that, and the faster server 6 ms.

So count the trips, since they are what the distance multiplies. All 120 shipments in one question make two trips where there were 121: about 40 ms. A report with 45,000 questions goes from 22 seconds to more than 10 minutes, and belongs next to the database, or asks for a thousand rows at a time.

Look for one more thing after such a move: **a lock that is held over several trips.** A booking locks the row of a truck, asks 15 questions and writes. That was 15 × 0.5 ms = 7.5 ms, so up to 133 bookings a second for one truck. It is now 15 × 14.1 ms = 212 ms, and one row carries at most 1 / 0.212 = 4.7 bookings a second. If 8 come in, the line grows all afternoon. Ask what you can before you take the lock, and then check and write in one statement ("only if the truck still has room").

### Find it yourself

Three complaints. For each, say which question finds it and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A shop runs its web servers in two data centers "for safety". One night both are down for forty minutes. Each had answered every request with an error since the same minute.</summary>

*What do the copies have in common?* Two rooms protect against fire and a broken cable. Both rooms ran the same program with the same settings, and a change to the settings was pushed to all servers at once. The rooms differed, and the day didn't. Send every change to one room first, wait, look, and then to the other. Then the second room is a real copy for the commonest cause of all, which is yourselves.

</details>

<details class="check" markdown="1">
<summary>An application and its database move from one room into two regions that are 20 milliseconds apart, so that a region can fail. Nothing else changes. Since the move, the page with the list of orders takes four seconds, and it used to take a quarter of a second.</summary>

This one is [Step 5](#step-5-how-long-things-take-and-how-much-one-machine-can-do), and the sum finds it. The page asks the database once for the list and then once more for each of 200 orders. In one room, 200 questions of half a millisecond are a tenth of a second. With 20 milliseconds for each, they are four seconds. Nothing is broken, and no faster machine helps. Count the trips for a page before the distance grows, and ask for all 200 orders with one question.

</details>

<details class="check" markdown="1">
<summary>A company takes a backup of its database every night and has done so for three years. When a disk dies, the newest backup can't be read, and neither can the one before. The newest one that works is five weeks old.</summary>

*Has the spare ever done the job?* For three years, nobody restored one. The backup program had written files every night, and since a change five weeks ago they were cut off after the first gigabyte. A backup is the same kind of copy as a standby, and it is proven in the same way. Restore one every week into an empty database, by a program, and let that program count the rows and compare them with yesterday's. Send an alarm when the restore fails, and not only when the backup does.

</details>

## Where it shows up

- **Any web app.** A browser, a **load balancer** (the machine in front that hands each request to one of the servers, and leaves out those that don't answer), two app servers, a database and a cache are already a distributed system with five kinds of partial failure.
- **Databases with replicas.** PostgreSQL with a standby, MongoDB replica sets and MySQL with read replicas trade simplicity for availability and read scale.
- **Large fleets.** Google described clusters of thousands of machines where several fail every day. At that size failure is normal operation, and the software has to treat it that way.
- **Content delivery networks.** Cloudflare and Akamai put copies of content in hundreds of cities. That is done for latency, since the way to the reader gets short, and for scale, since most requests never reach the original server.

## The paper

{% include paper.html id="waldo-1994" %}

## Limits

- **Distribution is a cost, not a feature.** If one machine can do the job, one machine is easier to build, test and debug. In 2026 a single server can have hundreds of cores and terabytes of memory. Many systems that were distributed in 2012 would fit on one today.
- **You cannot opt out of partial failure.** The moment there are two machines, every call between them can time out. Code that ignores this works in the demo and fails in production.
- **Failures are correlated.** Redundant copies protect against hardware faults far better than against bugs and bad deploys, which hit every copy.
- **Latency has a floor.** Light in fibre covers roughly 200 km per millisecond. A round trip from Sydney to Virginia through fibre cannot beat about 150 ms, whatever you build.

## Check yourself

<details class="check">
<summary>A request passes through a load balancer, an app server and a database, each 99.9% available. What is the availability of the request path, roughly?</summary>
<p>All three are needed, so multiply: 0.999 × 0.999 × 0.999 ≈ 99.7%. That is about 26 hours down a year, three times worse than any single part.</p>
</details>

<details class="check">
<summary>Why is a cluster that needs a majority no more fault tolerant with four machines than with three?</summary>
<p>A majority of three is two, so one machine may fail. A majority of four is three, so still only one may fail. The fourth machine adds another thing that can break without adding tolerance.</p>
</details>

<details class="check">
<summary>You add two more copies of a service, and availability gets worse. How can that be?</summary>
<p>Look at how they are used. If a request needs all three copies, for example because every write waits for each of them, then every copy is one more thing that can be down. With "need any" it cannot get worse. It can only fail to get better, and then the copies share something that takes them all down together: a bug, a configuration file, a power supply.</p>
</details>

<details class="check">
<summary>A service keeps three copies and needs a majority. Each copy is up 99% of the time, independently. What is the availability, roughly, and how does it compare with one copy?</summary>
<p>It is down when two or three copies are down at once. Two down: 3 × 0.01 × 0.01 × 0.99, about 0.0003. Three down: 0.000001. So it is down about 0.03% of the time: 99.97% available, against 99% for one copy. That is about two and a half hours a year in place of three and a half days, provided the failures really are independent.</p>
</details>
