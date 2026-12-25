---
title: Why Distribute, and What It Costs
description: The three reasons to spread a system over several machines, the new kind of failure you get in return, and how to tell whether more machines make you more reliable or less.
kind: concept
level: Beginner
time: 14 min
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

Suppose each machine is up 99.9% of the time (about 9 hours down a year). What about a system built from many of them? It depends on how the system uses them.

- **You need all of them** (a request passes through each one). Availability is `0.999` multiplied by itself once per machine. With 100 machines that is 90.5%, about 35 days down a year.
- **You need any one of them** (they are copies). The system is down only when every copy is down at once. With 3 copies that is one second in 30 years.

Same machines, opposite results. **Adding machines makes you less reliable by default. Redundancy is something you design.**

### Step 4: Redundancy needs agreement

Copies only help if they hold the same data. Keeping copies the same while machines fail halfway is the hard part, and many of the best solutions need "more than half of the machines" to be up. Remember that phrase. It comes back in [quorums](/distributed-systems/replication/quorums/) and in [consensus](/distributed-systems/consensus/the-problem/).

### Step 5: A working definition

A **distributed system** is a set of computers that share no memory, talk only by sending messages, and try to look like one system to their users. Leslie Lamport's version is less formal and more accurate: "A distributed system is one in which the failure of a computer you didn't even know existed can render your own computer unusable."

### Step 6: Eight things that are not true

In the 1990s Peter Deutsch and colleagues at Sun listed the assumptions that newcomers build into their code. All of them are false:

1. The network is reliable.
2. Latency is zero.
3. Bandwidth is infinite.
4. The network is secure.
5. Topology doesn't change.
6. There is one administrator.
7. Transport cost is zero.
8. The network is homogeneous.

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
2. Go to 20 machines with **need all**. The system is down whenever any dot is red.
3. Switch to **need any** with 3 machines. Try to catch an outage.
4. Try **need a majority** with 3, then 4, then 5 machines. Four is no better than three. You will see why on the consensus pages.

## Build it by hand

You will build a small availability calculator: three formulas, one per way of combining machines, and a table that compares them. Type it out. It takes ten minutes, and the numbers are more convincing when your own code prints them.

### Build 1: Decide what one machine is

One number describes a machine: `p`, the fraction of time it is up. 0.999 means it is down for about nine hours a year. Assume machines fail independently, which means one machine failing tells you nothing about the others. Real machines share racks, power and bugs, so this assumption flatters every result that follows.

### Build 2: Every machine is needed

A request that passes through ten services needs all ten. Each is up with probability `p`, and for independent events you multiply.

```python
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

```python
def need_majority(p: float, n: int) -> float:
    """More than half must be up. This is what consensus needs."""
    need = n // 2 + 1
    return sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(need, n + 1))
```

`comb(n, k)` counts the ways to choose which `k` machines are the ones that are up. Each such choice has probability `p**k * (1 - p)**(n - k)`: `k` machines up, the rest down. Note `n // 2 + 1`, which is 3 for both 4 and 5 machines. A fourth machine raises the bar without adding slack.

### Build 5: Make the numbers readable

A figure like 99.9997% means little to a person. Turn it into downtime per year and print a table.

```python
def downtime_per_year(availability: float) -> str:
    seconds = (1 - availability) * 365 * 24 * 3600
    if seconds >= 3600:
        return f"{seconds / 3600:7.1f} hours"
    if seconds >= 60:
        return f"{seconds / 60:7.1f} minutes"
    return f"{seconds:7.1f} seconds"
```

### Check it

- `need_all(p, 1)`, `need_any(p, 1)` and `need_majority(p, 1)` must all equal `p`.
- `need_majority(p, 3)` must be larger than `need_majority(p, 4)`.
- Break it on purpose: change `n // 2 + 1` to `n // 2`. Now 2 of 4 counts as a majority and the 4-machine line looks better than the 3-machine line. That "improvement" is the split-brain bug of the consensus pages: two halves of a cluster each believing they are the majority.

### Take it further

1. Replace the formulas with a simulation. Give each machine random outages over a simulated year and measure how often each rule holds. Your measurements should land close to the formulas.
2. Add correlated failure: with a small probability, a whole rack of machines goes down together. Watch "need any" lose most of its advantage.
3. Model a service that needs a majority of 3 database nodes and all of 4 services in front of it that hold no data of their own. Which part dominates the downtime?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
p = chance one machine is up

need all n:        p * p * ... * p            (n times)
need any of n:     1 - (chance all n are down)
                   = 1 - (1 - p)^n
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

A majority of 4 is slightly worse than a majority of 3: four machines still tolerate only one failure, and there are more machines to fail.

<div class="callout callout-warn" markdown="1">
**These numbers assume machines fail independently.** They don't. Machines share racks, power, software versions and deploys. One bad config push takes down every copy at once, which is how most large outages happen. Treat the formulas as the best case.
</div>

## Where it shows up

- **Any web app.** A browser, a load balancer, two app servers, a database and a cache are already a distributed system with five kinds of partial failure.
- **Databases with replicas.** PostgreSQL with a standby, MongoDB replica sets and MySQL with read replicas trade simplicity for availability and read scale.
- **Large fleets.** Google described clusters of thousands of machines where several fail every day. At that size failure is normal operation, and the software has to treat it that way.
- **Content delivery networks.** Cloudflare and Akamai put copies of content in hundreds of cities purely for latency.

## The paper

{% include paper.html id="waldo-1994" %}

## Limits

- **Distribution is a cost, not a feature.** If one machine can do the job, one machine is easier to build, test and debug. In 2026 a single server can have hundreds of cores and terabytes of memory. Many systems that were distributed in 2012 would fit on one today.
- **You cannot opt out of partial failure.** The moment there are two machines, every call between them can time out. Code that ignores this works in the demo and fails in production.
- **Failures are correlated.** Redundant copies protect against hardware faults far better than against bugs and bad deploys, which hit every copy.
- **Latency has a floor.** Light in fibre covers roughly 200 km per millisecond. A round trip from Sydney to Virginia cannot beat about 150 ms, whatever you build.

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
<summary>You add two more copies of a service and availability gets worse. What kind of failure would explain that?</summary>
<p>A correlated one. If the copies share a bug, a config file or a dependency, they fail together, and the extra copies only add more moving parts. The independence assumption behind "need any of n" was false.</p>
</details>

<details class="check">
<summary>A service keeps three copies and needs a majority. Each copy is up 99% of the time, independently. What is the availability, roughly, and how does it compare with one copy?</summary>
<p>It is down when two or three copies are down at once. Two down: 3 × 0.01 × 0.01 × 0.99, about 0.0003. Three down: 0.000001. So it is down about 0.03% of the time: 99.97% available, against 99% for one copy. That is about two and a half hours a year in place of three and a half days, provided the failures really are independent.</p>
</details>
