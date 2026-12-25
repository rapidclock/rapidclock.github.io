---
title: "Caches"
description: Keep an answer and give it out again. Five lines that take most of the work off a database, and the four ways in which they go wrong. Wrong prices, a stampede at eight o'clock, and a shop that never comes back after a restart.
kind: concept
level: Intermediate
time: 95 min
prereqs:
  - /distributed-systems/foundations/why-distributed/
  - /distributed-systems/concurrency/atomics-and-cas/
  - /distributed-systems/scaling/consistent-hashing/
next:
  - /distributed-systems/scaling/work-queues/
  - /distributed-systems/operations/overload/
papers:
  - nishtala-2013
---

## The problem

A shop has 2,000 product pages. To build one, the program asks the database, and that takes 50 ms. In the evening, 1,000 visitors come in a second. The database can answer 100 such questions a second.

Then somebody looks at what people ask for. Nearly everybody wants one of the same few hundred pages. The database works out the same answer again and again. So you keep it:

```python
def product_page(number):
    page = cache.get(number)
    if page is None:
        page = ask_the_database(number)
        cache.put(number, page, keep=60)  # good for 60 seconds
    return page
```

These lines are a **cache**. The database now gets about 30 questions a second instead of 1,000. No machine was bought, and most pages come faster than ever.

In the following months, four things happen.

- A price is changed. Some visitors still see the old one, and one of them has it in writing.
- A customer opens "My orders" and reads the address of somebody else.
- The start page expires at eight in the evening. In the same moment, 600 people ask the database for it.
- The machine with the cache is restarted. A few seconds later the database is at its limit, and there it stays. An hour later it is still there, although nothing is broken any more.

All four are hidden in the lines above, and each of them has happened to large companies. This page goes through them one after the other. They have the same root. There are now *two copies of the truth*, and a database that has got used to being left alone.

## Building the idea

### Step 1: Hits, misses, and the number that counts

If the answer is there, that is a **hit**. If not, it is a **miss**, and somebody has to ask the database. The **hit rate** says how many of 100 questions are hits. Here is what it does with 1,000 visitors a second, if a hit takes 1 ms and a miss 50 ms:

| Hit rate | Questions for the database | Average time | If the cache is gone |
| --- | --- | --- | --- |
| 0% | 1,000 a second | 50 ms | |
| 80% | 200 | 10.8 ms | 5 times the load |
| 90% | 100 | 5.9 ms | 10 times |
| 95% | 50 | 3.5 ms | 20 times |
| 99% | 10 | 1.5 ms | 100 times |

From 90% to 95% sounds like a small step. For the database it is half of the work. So look at the *misses*, never at the hits.

Then look at the last column. The better a cache works, the more it hurts when it is gone. Step 8 is about this column.

One thing a cache does not do: it does not make a slow answer fast. The slow answer is only needed less often. With a hit rate of 95%, one visitor in 20 waits as long as before. And if a page is put together from 30 such answers, four out of five visitors run into at least one slow one.

### Step 2: What belongs in the key?

You find an answer again by its **key**. The rule is short, and nothing on this page is more important. *The key must contain everything that the answer depends on.*

`product:42` is fine, as long as the page looks the same for everybody. Then the shop gets a French version, and the key must be `product:42:fr`. Then members get lower prices: `product:42:fr:member`. Forget one of them, and somebody gets an answer that was made for somebody else.

With a language, that is embarrassing. With "My orders" it is a disaster. On Christmas Day 2015, the game shop Steam showed people [pages that were made for others](https://store.steampowered.com/news/19852), some with addresses and purchase histories. Pages of about 34,000 customers were affected. Nobody had broken in. After a wrong setting, a cache kept pages that belonged to one person, and gave them to the next one who asked.

So whatever belongs to a person either has the person in its key, or stays out of the cache. And there is a second side to it. The more stands in the key, the fewer people share an entry, and the fewer hits you get. The way out is to cut the page in two. The product is the same for all. "Hello Ann, 3 things in your basket" is not, and it is added at the end.

### Step 3: A small cache is enough, if people have favourites

Memory is limited. How much of the shop has to fit in?

In nearly every shop, a few things are wanted by everybody, and most things by hardly anyone. Say the favourite is wanted twice as often as the second, three times as often as the third, and so on. With 10,000 pages, the program below gets this:

| Room for | Hit rate, with favourites | Hit rate, all pages wanted alike |
| --- | --- | --- |
| 10 pages | 13% | 0% |
| 100 | 39% | 1% |
| 1,000 | 67% | 10% |
| 5,000 | 89% | 49% |

With favourites, one page in a hundred is enough to answer 39 of 100 questions. Without favourites, you get what you pay for, and no more.

So before you build a cache, ask: **will somebody else soon ask for the same?** A report that takes 40 seconds, and that each customer reads once a year, gains nothing at all, however slow it is.

When the cache is full, something has to go. The usual choice is the entry that nobody has used for the longest time. The page on the [LRU cache](/data-structures/hashing/lru-cache/) shows how to find it without searching.

### Step 4: How old may it be?

An entry is a copy, and copies grow old. So each one gets an **expiry time**, after which it no longer counts. In settings you will find it as *TTL*, for "time to live".

How long should it be? No engineer can answer that alone. The question is: *what happens if somebody sees a value that is this old?*

| What | How old may it be? | Because |
| --- | --- | --- |
| Text and pictures of a product | an hour | nobody is harmed |
| The price on the product page | a minute | the right one is shown before people pay |
| "3 left in stock" | some seconds | it is a hint for people |
| "May this person still come in?" | some seconds | for this long, somebody who was fired this morning can still get in |
| Price and stock at the moment of the sale | not at all | something is decided here |

The last line contains the rule that saves you most of the trouble: **show from the cache, decide with the database.**

The expiry time also puts a ceiling on the work. No page is fetched more often than once per expiry time, if only one asks (Step 7). With 2,000 pages and 60 seconds, that is at most 33 questions a second, *no matter how many visitors come*. With 5 seconds, it would be up to 400.

### Step 5: Something changes: write, then delete

Ann changes a price. You don't want to wait until the entry expires, so the program that writes to the database takes care of the cache as well. There are three ways that come to mind.

**Write the new value into both.** Ann sets the price to 12, and a moment later Ben sets it to 14.

```text
Ann:  database = 12
              Ben:  database = 14
              Ben:  cache = 14
Ann:  cache = 12
```

The database says 14 and the cache says 12. Both programs did everything right. One was only a little slower. The wrong price stays until the entry expires.

**Delete the entry, then write.** Deletes cannot get into each other's way like this, because deleting twice is the same as deleting once. It is [idempotent](/distributed-systems/foundations/retries-and-idempotency/). But now there is a gap. After the delete and before the write, a visitor comes, finds nothing, reads the *old* price from the database, and stores it.

**Write, then delete.** Whoever comes after the delete reads the new price. This is the one to use. And whoever deletes does not have to know how a page is made from a price.

One word is missing in this rule, and it matters: *commit*. The write only counts when its transaction is finished. If you put both lines into one transaction, because you have learned to keep things together, then in truth the delete comes first. A visitor who comes after the delete and before the commit still reads the old price from the database, and stores it again. So it is: write, commit, and then delete. The same hole opens if the visitors read from a [follower](/distributed-systems/replication/leader-follower/) that is a moment behind. Then delete a second time, a little later, or give the entry a short expiry time.

The delete itself is one line. Two questions around it are harder.

*Which entries have to go?* The price of product 42 stands on its own page, in the list of its category, in some search results, and perhaps on the start page. The program that changes it must know all their keys. The more you put together into one entry, the harder this gets. So keep small entries with clear names, and give lists a short expiry time instead of hunting for them.

*What if the program dies after the write and before the delete?* Then the old entry stays, and nobody knows. For a price, the expiry time is enough to catch that. If it is not enough, take the deletes from the database's own [list of changes](/distributed-systems/scaling/the-log/#step-7-how-does-a-change-get-into-the-log). What stands there is not forgotten.

### Step 6: The old price that comes back

"Write, then delete" has one hole left. The entry has just expired. A visitor finds nothing and asks the database.

```text
visitor:  looks into the cache: nothing
visitor:  reads the database: 10
          Ann:  database = 12
          Ann:  delete (nothing there)
visitor:  cache = 10
```

The old price comes back *after* the delete, and stays for a whole expiry time. For that, the visitor must be slower than both of Ann's steps together. This is rare. But with 1,000 visitors a second, rare things happen every day.

You know the repair from [version numbers](/distributed-systems/concurrency/atomics-and-cas/), and from the numbers that protect a [lease](/distributed-systems/consensus/locks-and-leases/). Whoever finds nothing gets a **ticket**. A delete makes all older tickets for this entry worthless. And only a good ticket lets you store something. Our visitor comes back with the 10 and an old ticket, and the cache says no. The next one reads 12.

There is a small trap in it. The delete must count even *when there is nothing to delete*. In the picture above, there was nothing.

### Step 7: Six hundred ask at once

It takes two seconds to work out the start page, and 300 visitors a second want it. At eight o'clock it expires. The first one finds nothing and asks the database. So does everybody else who comes in the next two seconds, because the answer is not there yet. The database works out the same page 600 times at the same time. That makes it slower, so even more people come before the first answer is there. This is a **stampede**, also called a *thundering herd*.

The remedy is a note on the door: **one asks, the others wait.** The first one leaves the note "I am asking already". Whoever finds the note waits for that answer. 600 questions become one.

Two refinements are worth knowing.

- *Nobody has to wait.* When a page has expired, give out the old one for a few seconds more, and let one request fetch the new one meanwhile. This is called **stale-while-revalidate**, and many tools have a setting for it.
- *Not everything at once.* If a program fills in 2,000 pages in one go, they all expire in the same second as well. So add some chance to the expiry time: 60 seconds, plus or minus 12. You know this as [jitter](/distributed-systems/foundations/retries-and-idempotency/).

### Step 8: When the cache is gone

The machine with the cache is restarted. All entries are gone. Nothing is lost, because the database has everything. And yet this is the moment at which shops go down for hours. Here is our shop in the five minutes after a restart, as the program below plays it:

```text
                            served in time, minute by minute  waiting
a normal day               100% 100% 100% 100% 100%               0
empty, everybody asks       87%  56%  62%  66%  49%           78099
empty, one asks             97% 100% 100% 100% 100%               0
empty, at most 100 wait     96% 100% 100% 100% 100%               0
empty, both                 98% 100% 100% 100% 100%               0
500 favourites filled in    81%  60%  43%  45%  47%          105286
1000 favourites filled in  100% 100% 100% 100% 100%               0
```

Look at the second line. In the first minute, most visitors get their pages. After 50 seconds, 97 of 100 are served again, and you would go home. Then the shop falls down, and this time it stays there.

What has happened? When the cache was empty, everybody asked for themselves, and thousands of questions piled up at the database. Most of them ask for the same few pages, so their answers bring nothing new. But the database doesn't know that, and works through them all, one after the other. After a minute, the pages that were fetched first expire. A new question now has to wait behind the old ones for half a minute. So the favourites are missing for half a minute, and in this time everybody asks for them. The pile grows faster than it shrinks.

The traffic is the same as on a normal day, and so is the database. On a normal day, this shop would run for years. After a restart, it doesn't come back on its own. It has two states, a good one and a bad one, and it holds itself in either. That is called [metastable](/distributed-systems/operations/overload/), and the page on overload explains it for all kinds of systems.

The other lines show what helps.

- **One asks, the others wait.** No question stands in the line twice, so each answer fills a gap.
- **A limit.** At most 100 questions may wait. Everybody else hears "not now" at once. That sounds hard, but look at the numbers: the few who get through fill the cache for all the others.
- **Fill in the favourites first**, before visitors are let in. But work out how many! 500 favourites answer 83 of 100 visitors. The other 17 of 100 are 170 questions a second, and the database can do 100. So this shop falls down, too. With 1,000 favourites, 85 questions a second are left, and it survives.
- **Several cache servers**, so that a restart costs only a part of the entries. [Consistent hashing](/distributed-systems/scaling/consistent-hashing/) keeps the rest in place.

Ask one question before it happens: *what does our database do if the cache is switched off now?* When the answer is "it dies", the cache is no longer an extra. It is a part of the system that needs the same care as the database: several machines, an alarm on the hit rate, and restarts one machine at a time, with a break in between. [How many at a time, and how long the break is](#how-many-cache-servers-may-be-empty-at-the-same-time), is a sum further down.

### Step 9: Where do you put it?

| Where | Who shares it | How far away | Deleting an entry |
| --- | --- | --- | --- |
| In the visitor's browser | one person | not at all | impossible. What it has, it has |
| Near the visitor, in a content delivery network (CDN) | everybody in that region | some ms | with a command to the provider |
| In the memory of your program | all requests of this *one* server | below a thousandth of a ms | on this server. The 19 others still have their copy |
| On a cache server, such as Valkey, Redis or Memcached | all your servers | about half a ms | one delete, and it is gone for all |

Start with the cache server, because there one delete reaches everybody. Your program's own memory is for the few things that everybody wants all the time, and that may be some seconds old. Exercise 5 measures what it brings.

In the browser and in a CDN, put things that never change *under this name*. When the logo changes, it gets a new name, `logo-8f3a.png`, and the page that uses it says so. Then an entry may be kept for a year, because it can't become wrong.

## What people get wrong

- **"It is slow, so we need a cache."** First ask why it is slow. If an index turns two seconds into two milliseconds, you need no second copy of anything. A cache doesn't repair a slow question. It hides it, until the cache is empty.
- **"We write to the database and to the cache at the same time."** There is no "at the same time" on two machines. One comes first, and something can happen in between.
- **"If the cache fails, we just ask the database."** That is true on the day you build it. The traffic grows, the database doesn't, and one day it is no longer true. Nobody tells you which day that was.
- **"The longer we keep things, the better for the database."** Yes, and every mistake lives as long as the entry. The expiry time catches whatever goes wrong in Steps 5 and 6. Never leave it out.
- **"Our prices change twice a day, so this race will never happen."** It needs one change that meets one slow reader. The visitors decide how often there is a reader, not the prices.
- **"The hit rate is 99%, all is well."** Which one is the other percent? If it is always the same page, that page is always slow.

## Try it yourself

### Find the wrong price

{% include viz.html type="cache-race" %}

You decide who takes the next step.

1. With **write, then update the cache**, make the cache say 12 and the database 14.
2. Choose **delete from the cache, then write**, and bring the old price back into the cache.
3. Choose **write, then delete from the cache**. There is only one bad order left. Find it before you press **Try every order**.
4. Now with tickets. Play the same order again, and see where it is stopped.

### Restart the cache

{% include viz.html type="cache-load" %}

This is the shop of Step 8. The red line shows the questions that reach the database, and the dashed line shows how many it can answer.

1. Press **Run 10 seconds** six times. This is a normal day.
2. Press **Empty the cache**, and run it for two minutes. Watch the green line come back, and fall.
3. Press **Reset**. Choose **one asks, the others wait**, and do the same.
4. **Reset**, and go back to **everybody asks**. Now shorten the time for which a page is good. At which value does the shop fall down without any restart?
5. **Reset**, set the time back to 60 seconds, and give the cache less room. How little is enough?

<details class="check" markdown="1">
<summary>What you should see for 4 and 5</summary>

With 30 seconds, the shop runs well. With 20, it holds for a while and then falls down. With 5 seconds, it falls at once, because up to 2,000 pages every 5 seconds are far more than 100 questions a second.

With room for 1,500 pages, all is well. With 1,200, the red line touches the dashed one. The shop runs for some minutes, until a bad moment comes, and then it never recovers. That is what "just enough" means. With 1,000 or fewer, it falls in the first minute.

</details>

## Build it by hand

You will build a cache with a clock that you can turn, and measure how much room it needs. Then you play a change of price in every possible order. And at the end you restart the cache of a whole shop.

### Build 1: A table with a clock and a limit

```python
import random
from collections import OrderedDict, deque
from itertools import accumulate, combinations


class Cache:
    """A table with an expiry time and a limit. `now` is handed in, so we can turn the clock."""

    def __init__(self, room: int, keep: float) -> None:
        self.room, self.keep = room, keep
        self.entries: OrderedDict = OrderedDict()  # key -> (value, good until)

    def get(self, key, now: float):
        value, until = self.entries.get(key, (None, 0))
        if now >= until:
            return None  # never stored, or too old
        self.entries.move_to_end(key)  # used just now, so it is the last one to go
        return value

    def put(self, key, value, now: float) -> None:
        self.entries[key] = (value, now + self.keep)
        self.entries.move_to_end(key)
        if len(self.entries) > self.room:
            self.entries.popitem(last=False)  # the one that nobody has used for the longest time
```

An `OrderedDict` remembers in which order its keys were put in. Whatever is used moves to the end, so the front is always the entry that nobody has used for the longest time. And the time is handed in as `now`. In the test we turn the clock as we like, and nobody has to wait for 60 seconds.

### Build 2: How much room does it need?

```python
def visits(pages: int, how_many: int, favourites: bool = True) -> list[int]:
    """With favourites, page 0 is wanted twice as often as page 1, and so on."""
    weights = [1 / (n + 1) if favourites else 1 for n in range(pages)]
    return random.Random(1).choices(range(pages), weights, k=how_many)


def hit_rate(room: int, wanted: list[int]) -> float:
    cache, hits = Cache(room, keep=float("inf")), 0
    for page in wanted:
        if cache.get(page, now=0):
            hits += 1
        else:
            cache.put(page, "the page", now=0)
    return hits / len(wanted)
```

`visits` invents a list of wanted pages, once with favourites and once without. `hit_rate` sends the list through a cache that keeps everything as long as there is room.

### Build 3: Everything that can happen to a price

```python
class World:
    """What both people see. Until now, the price was 10."""

    def __init__(self, cached) -> None:
        self.database, self.cache, self.deletes = 10, cached, 0


def write(w, me):
    w.database = me["price"]


def update(w, me):
    w.cache = me["price"]


def delete(w, me):
    w.cache = None
    w.deletes += 1


def look(w, me):
    me["found"] = w.cache
    me["ticket"] = w.deletes


def read(w, me):
    me["price"] = w.database


def store(w, me):
    if me["found"] is None:
        w.cache = me["price"]
```

Each of these small functions is *one step* that nobody can interrupt. Between two steps, anything may happen. `w` is the world that both see, and `me` is what one of the two has in hand. When Ann changes a price, she does `write` and then `delete`. A visitor does `look`, `read` and `store`.

### Build 4: The ticket

```python
def store_with_ticket(w, me):
    if me["found"] is None and me["ticket"] == w.deletes:
        w.cache = me["price"]
```

The ticket is a number: how many deletes there have been when I looked. If it has changed, somebody has deleted something since, and what I have in hand may be old. A real cache counts this for each key.

### Build 5: Every possible order

```python
def wrong_orders(a: list, b: list, cached) -> str:
    """Mix the steps of two people in every possible way. How often is the cache wrong then?"""
    turns = len(a) + len(b)
    orders = wrong = 0
    for turns_of_a in combinations(range(turns), len(a)):
        w, left, right = World(cached), {"price": 12}, {"price": 14}
        steps_a, steps_b = iter(a), iter(b)
        for turn in range(turns):
            if turn in turns_of_a:
                next(steps_a)(w, left)
            else:
                next(steps_b)(w, right)
        orders += 1
        wrong += w.cache is not None and w.cache != w.database
    return f"{wrong} of {orders}"
```

You know this trick from [threads](/distributed-systems/concurrency/threads-and-races/). `combinations` chooses which turns belong to the first person. For each choice, the program starts with a fresh world, plays the steps, and looks whether the cache is wrong in the end. An empty cache is never wrong.

### Build 6: A shop with 1,000 visitors a second

```python
PAGES, VISITORS, ANSWERS = 2000, 100, 10  # per tick of 0.1 s: 100 visitors, 10 answers
KEEP, PATIENCE = 600, 30  # a page is good for 60 s, and a visitor leaves after 3 s
POPULAR = list(accumulate(1 / (n + 1) for n in range(PAGES)))


def shop(filled: int, one_asks=False, limit=float("inf"), minutes=5):
    """At the start, the `filled` favourites are in the cache, some old and some new.
    Returns how many of 100 visitors were served in time, minute by minute,
    and how many questions are still waiting at the end."""
    rng = random.Random(4)
    good_until = {page: rng.randrange(KEEP) for page in range(filled)}
    queue: deque = deque()  # questions at the database: (page, when its visitors came)
    under_way: dict[int, list[int]] = {}  # page -> the visitors who wait for this answer
    served = [0] * minutes
    for now in range(minutes * 600):
        for page in rng.choices(range(PAGES), cum_weights=POPULAR, k=VISITORS):
            if good_until.get(page, 0) > now:
                served[now // 600] += 1
            elif one_asks and page in under_way:
                under_way[page].append(now)  # somebody has asked already: wait with them
            elif len(queue) < limit:
                under_way[page] = [now]
                queue.append((page, under_way[page]))
        for _ in range(min(ANSWERS, len(queue))):
            page, came = queue.popleft()
            under_way.pop(page, None)
            good_until[page] = now + KEEP * rng.uniform(0.8, 1.2)
            served[now // 600] += sum(now - t < PATIENCE for t in came)
    return [round(n / 600) for n in served], len(queue)
```

`POPULAR` says how popular the pages are: the first one counts 1, the second 1/2, the third 1/3, and so on. `accumulate` adds them up step by step, because `rng.choices` wants these sums.

Time goes in ticks of a tenth of a second. In each tick, 100 visitors come. Whoever finds a good page is served. The others put a question into the queue of the database, or join somebody who has asked already. Then the database answers ten questions, and each answer is good for 48 to 72 seconds. A visitor who has waited for more than three seconds is gone. The question stays in the queue all the same, because nobody tells the database.

### Build 7: Run it

```python
favourites = visits(10_000, 200_000)
all_alike = visits(10_000, 200_000, favourites=False)
print("room for   with favourites   all alike")
for room in (10, 100, 1000, 5000):
    print(f"{room:>8} {hit_rate(room, favourites):>14.0%} {hit_rate(room, all_alike):>13.0%}")
print()
print("orders that leave a wrong price in the cache")
visitor = [look, read, store]
print("  write, then update:     ", wrong_orders([write, update], [write, update], cached=10))
print("  delete, then write:     ", wrong_orders([delete, write], visitor, cached=None))
print("  write, then delete:     ", wrong_orders([write, delete], visitor, cached=None))
visitor = [look, read, store_with_ticket]
print("  the same, with tickets: ", wrong_orders([write, delete], visitor, cached=None))
print()
print("                            served in time, minute by minute  waiting")
for name, setting in [
    ("a normal day", dict(filled=2000)),
    ("empty, everybody asks", dict(filled=0)),
    ("empty, one asks", dict(filled=0, one_asks=True)),
    ("empty, at most 100 wait", dict(filled=0, limit=100)),
    ("empty, both", dict(filled=0, one_asks=True, limit=100)),
    ("500 favourites filled in", dict(filled=500)),
    ("1000 favourites filled in", dict(filled=1000)),
]:
    served, waiting = shop(**setting)
    print(f"{name:26}", " ".join(f"{n:>3}%" for n in served), f"{waiting:>15}")
```

### Check it

- With favourites, room for 100 of 10,000 pages must give about 39%. If all pages are wanted alike, it must be 1%, which is just the share of the pages that fit in.
- The four lines about orders are exact, not measured. There are only 6 or 10 orders, and the program tries them all. With `cached=None` the entry has just expired, which is the dangerous moment. With `cached=10`, *delete, then write* goes wrong in 2 of 10 orders, and *write, then delete* in none.
- A normal day must have 100% in every minute, also with `minutes=60`. The shop as such is healthy.
- Break it on purpose: in `delete`, count only if there is something to delete (`if w.cache is not None: w.deletes += 1`, before the entry is removed). The last line says "1 of 10" again, because in the bad order there *is* nothing to delete.
- Break it again: remove the line with `move_to_end` from `get`. Now the oldest entry has to go, and it doesn't matter whether anybody uses it. With room for 100, the hit rate falls from 39% to 34%.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **A robot comes by.** After each visitor, a robot asks for the next page of the shop, one after the other, all 10,000 of them. What does that do to the hit rate of the people? Then find a rule that keeps the robot's pages out. (With room for 100: from 39% down to 30%, and with a simple rule up to 49%)
2. **All at once.** Fill in all 2,000 pages at the same moment, and let them be good for exactly 60 seconds. How many questions reach the database in the busiest second? Now add chance to the expiry time. (419, and with plus or minus 20% only 83)
3. **There is no such page.** One visitor in five follows an old link to one of 300 pages that are gone. Count the questions to the database, once if only real pages are stored, and once if "there is no such page" is stored as well. (234 a second against 37)
4. **Nobody waits.** Give out an expired page for some more seconds, while one request fetches the new one. How many of 100 visitors still wait? How old can a page get? (From 3 of 100 down to 1 of 1,000 with 30 seconds. At most 90 seconds, plus the time it takes to fetch it)
5. **Two caches, one behind the other.** 10,000 visitors a second come to 20 servers, which share one cache server. Give each server a memory of its own, in which a page is good for one second. How often is the cache server asked for the favourite page, before and after? (About 1,200 times a second, and then 20 times)

<details class="check" markdown="1">
<summary>Hints for exercises 1 and 5</summary>

**Exercise 1.** What is the difference between a robot's page and a favourite? Only the favourite is asked for a second time. So remember the *number* of a page at the first visit, which costs hardly any memory, and store the page at the second.

**Exercise 5.** You need no new class. `Cache` takes `keep`, so 20 of them with `keep=10` ticks are the 20 memories. For each visitor choose one of the servers by chance.

</details>

<details class="check" markdown="1">
<summary>Solution 1: a visitor who reads everything once</summary>

```python
# Goes below the program from "In code".
def with_a_robot(cache: Cache, wanted: list[int]) -> float:
    """After each visitor, a robot asks for the next page in the list."""
    hits = 0
    for n, page in enumerate(wanted):
        hits += cache.get(page, now=0) is not None
        for asked in (page, n % 10_000):
            if cache.get(asked, now=0) is None:
                cache.put(asked, "the page", now=0)
    return hits / len(wanted)


class Doorman(Cache):
    """Stores a page only if it is asked for a second time."""

    def __init__(self, room: int, keep: float) -> None:
        super().__init__(room, keep)
        self.seen_once = Cache(room, keep)  # remembers numbers only, no pages

    def put(self, key, value, now: float) -> None:
        if key in self.entries or self.seen_once.get(key, now):
            super().put(key, value, now)
        else:
            self.seen_once.put(key, True, now)


if __name__ == "__main__":
    wanted = visits(10_000, 200_000)
    for room in (100, 1000):
        alone = hit_rate(room, wanted)
        robot = with_a_robot(Cache(room, float("inf")), wanted)
        doorman = with_a_robot(Doorman(room, float("inf")), wanted)
        print(f"room for {room:>4}: people alone {alone:.0%}, ", end="")
        print(f"with the robot {robot:.0%}, with a doorman {doorman:.0%}")
```

```text
room for  100: people alone 39%, with the robot 30%, with a doorman 49%
room for 1000: people alone 67%, with the robot 58%, with a doorman 71%
```

The robot never asks for a page twice, so it gains nothing. But each of its pages takes a place in the cache and pushes out something that people wanted. The doorman lets a page in only when somebody asks for it a second time. That keeps out the robot, and also the pages that people want once in a blue moon. So the hit rate is now even better than it was before the robot came. Real caches use the same idea in several forms, because one-time visitors are everywhere: search engines, backups, a report that reads a whole table.

</details>

<details class="check" markdown="1">
<summary>Solution 2: all at once, or spread out</summary>

```python
# Goes below the program from "In code".
def busiest_second(spread: float) -> int:
    """All pages are filled in at the same moment. Then three minutes go by."""
    rng, asked = random.Random(1), [0] * 180

    def some_time() -> float:
        return KEEP * rng.uniform(1 - spread, 1 + spread)

    good_until = {page: some_time() for page in range(PAGES)}
    for now in range(1800):
        for page in rng.choices(range(PAGES), cum_weights=POPULAR, k=VISITORS):
            if good_until[page] <= now:
                good_until[page] = now + some_time()
                asked[now // 10] += 1
    return max(asked)


if __name__ == "__main__":
    for spread in (0, 0.05, 0.1, 0.2, 0.5):
        low, high = 60 * (1 - spread), 60 * (1 + spread)
        most = busiest_second(spread)
        print(f"{low:.0f} to {high:.0f} s: {most:>3} in the busiest second")
```

```text
60 to 60 s: 419 in the busiest second
57 to 63 s: 185 in the busiest second
54 to 66 s: 138 in the busiest second
48 to 72 s:  83 in the busiest second
30 to 90 s:  44 in the busiest second
```

The work of a whole minute is about the same in every line. Without chance in it, every fifth page is asked for in one and the same second. With a spread of 20%, the database stays below its 100, and nobody notices anything. This is one of the cheapest repairs there is: one line.

</details>

<details class="check" markdown="1">
<summary>Solution 3: "there is no such page" is an answer, too</summary>

```python
# Goes below the program from "In code".
def questions(remember_nothing: bool) -> float:
    """One visitor in five follows an old link to a page that is gone."""
    rng, good_until, asked = random.Random(1), {}, 0
    for now in range(1200):
        for page in rng.choices(range(PAGES), cum_weights=POPULAR, k=VISITORS):
            if rng.random() < 0.2:
                page = f"gone:{rng.randrange(300)}"
            if good_until.get(page, 0) > now:
                continue
            asked += now >= 600  # the first minute is for filling up
            if remember_nothing or isinstance(page, int):
                good_until[page] = now + KEEP
    return asked / 60


if __name__ == "__main__":
    print(f"only pages are stored:      {questions(False):.0f} questions a second")
    print(f"'no such page' is, as well:  {questions(True):.0f} questions a second")
```

```text
only pages are stored:      234 questions a second
'no such page' is, as well:  37 questions a second
```

Without it, every visitor with an old link asks the database, and the shop is over its limit of 100 although the cache is full. So store "nothing there" like any other answer. In `Cache`, that needs a value of its own, such as `NOTHING = object()`, because `None` already means "I don't know".

And now the trap. When somebody creates the page, the entry "nothing there" is wrong. So creating something must delete the entry, too, exactly like changing it. Many people forget that, since "there was nothing to delete". Give these entries a short expiry time as well.

</details>

<details class="check" markdown="1">
<summary>Solution 4: nobody has to wait</summary>

```python
# Goes below the program from "In code".
def day(grace: int) -> tuple[float, float]:
    """An old page is given out for `grace` ticks more, while one request fetches
    the new one. Of 100 visitors, how many wait, and how many see an old page?"""
    rng = random.Random(1)
    good_until = {page: rng.randrange(KEEP) for page in range(PAGES)}
    wait = old = 0
    for now in range(3000):
        for page in rng.choices(range(PAGES), cum_weights=POPULAR, k=VISITORS):
            if good_until[page] > now:
                continue
            if good_until[page] + grace > now:
                old += 1
            else:
                wait += 1
            good_until[page] = now + KEEP
    return wait / 3000, old / 3000


if __name__ == "__main__":
    for grace in (0, 10, 30, 60):
        wait, old = day(grace * 10)
        print(f"{grace:>2} s: {wait:.2f} of 100 wait, {old:.2f} see an old page")
```

```text
 0 s: 2.92 of 100 wait, 0.00 see an old page
10 s: 0.71 of 100 wait, 2.21 see an old page
30 s: 0.11 of 100 wait, 2.81 see an old page
60 s: 0.01 of 100 wait, 2.92 see an old page
```

Without it, 3 of 100 visitors wait for the database. With 30 seconds, it is 1 in 1,000. The price: a page can now be up to 90 seconds old instead of 60. It is still a promise that you can put into words, "never older than 90 seconds", and most people would choose it at once if you asked them.

Those who still wait want the pages that nobody has asked for in a long time. For these, there is no old copy that could be given out.

</details>

<details class="check" markdown="1">
<summary>Solution 5: a second in the server's own memory</summary>

```python
# Goes below the program from "In code".
def trips(own_seconds: int, servers: int = 20) -> tuple[float, float]:
    """10,000 visitors a second on 20 servers. The cache server has every page."""
    rng = random.Random(1)
    own = [Cache(room=1000, keep=own_seconds * 10) for _ in range(servers)]
    all_trips = favourite = 0
    for now in range(600):
        for page in rng.choices(range(PAGES), cum_weights=POPULAR, k=1000):
            memory = rng.choice(own)
            if memory.get(page, now) is None:
                memory.put(page, "the page", now)
                all_trips += 1
                favourite += page == 0
    return all_trips / 60, favourite / 60


if __name__ == "__main__":
    print("own memory   trips to the cache server   for the favourite")
    for seconds in (0, 1, 5):
        every, first = trips(seconds)
        print(f"{seconds:>8} s {every:>20,.0f} a second {first:>12,.0f} a second")
```

```text
own memory   trips to the cache server   for the favourite
       0 s               10,000 a second        1,221 a second
       1 s                4,353 a second           20 a second
       5 s                2,522 a second            4 a second
```

Look at the last column. Each of the 20 servers asks for the favourite once a second, however many visitors come. So this is the remedy for a **hot key**: a single entry that is wanted so often that one cache server cannot keep up, while the others have nothing to do. More cache servers would not help here, because the key lives on one of them.

The price is the usual one. A page can be one second older than before, and a delete on the cache server does not reach the 20 memories. That is why this second copy is kept for one second, and not for a minute.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
get an answer(key):
    entry = cache[key]
    if there is one, and it has not expired:   return it
    if somebody is already asking for key:     wait for their answer
    note: "I am asking for key", and take the ticket
    answer = ask the database
    if the ticket is still good:
        cache[key] = answer, good for 60 s, plus or minus some chance
    remove the note, give the answer to everybody who waits

change something(key):
    write it into the database
    delete cache[key], and make all older tickets for key worthless
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from collections import OrderedDict, deque
from itertools import accumulate, combinations


class Cache:
    """A table with an expiry time and a limit. `now` is handed in, so we can turn the clock."""

    def __init__(self, room: int, keep: float) -> None:
        self.room, self.keep = room, keep
        self.entries: OrderedDict = OrderedDict()  # key -> (value, good until)

    def get(self, key, now: float):
        value, until = self.entries.get(key, (None, 0))
        if now >= until:
            return None  # never stored, or too old
        self.entries.move_to_end(key)  # used just now, so it is the last one to go
        return value

    def put(self, key, value, now: float) -> None:
        self.entries[key] = (value, now + self.keep)
        self.entries.move_to_end(key)
        if len(self.entries) > self.room:
            self.entries.popitem(last=False)  # the one that nobody has used for the longest time


def visits(pages: int, how_many: int, favourites: bool = True) -> list[int]:
    """With favourites, page 0 is wanted twice as often as page 1, and so on."""
    weights = [1 / (n + 1) if favourites else 1 for n in range(pages)]
    return random.Random(1).choices(range(pages), weights, k=how_many)


def hit_rate(room: int, wanted: list[int]) -> float:
    cache, hits = Cache(room, keep=float("inf")), 0
    for page in wanted:
        if cache.get(page, now=0):
            hits += 1
        else:
            cache.put(page, "the page", now=0)
    return hits / len(wanted)


class World:
    """What both people see. Until now, the price was 10."""

    def __init__(self, cached) -> None:
        self.database, self.cache, self.deletes = 10, cached, 0


def write(w, me):
    w.database = me["price"]


def update(w, me):
    w.cache = me["price"]


def delete(w, me):
    w.cache = None
    w.deletes += 1


def look(w, me):
    me["found"] = w.cache
    me["ticket"] = w.deletes


def read(w, me):
    me["price"] = w.database


def store(w, me):
    if me["found"] is None:
        w.cache = me["price"]


def store_with_ticket(w, me):
    if me["found"] is None and me["ticket"] == w.deletes:
        w.cache = me["price"]


def wrong_orders(a: list, b: list, cached) -> str:
    """Mix the steps of two people in every possible way. How often is the cache wrong then?"""
    turns = len(a) + len(b)
    orders = wrong = 0
    for turns_of_a in combinations(range(turns), len(a)):
        w, left, right = World(cached), {"price": 12}, {"price": 14}
        steps_a, steps_b = iter(a), iter(b)
        for turn in range(turns):
            if turn in turns_of_a:
                next(steps_a)(w, left)
            else:
                next(steps_b)(w, right)
        orders += 1
        wrong += w.cache is not None and w.cache != w.database
    return f"{wrong} of {orders}"


PAGES, VISITORS, ANSWERS = 2000, 100, 10  # per tick of 0.1 s: 100 visitors, 10 answers
KEEP, PATIENCE = 600, 30  # a page is good for 60 s, and a visitor leaves after 3 s
POPULAR = list(accumulate(1 / (n + 1) for n in range(PAGES)))


def shop(filled: int, one_asks=False, limit=float("inf"), minutes=5):
    """At the start, the `filled` favourites are in the cache, some old and some new.
    Returns how many of 100 visitors were served in time, minute by minute,
    and how many questions are still waiting at the end."""
    rng = random.Random(4)
    good_until = {page: rng.randrange(KEEP) for page in range(filled)}
    queue: deque = deque()  # questions at the database: (page, when its visitors came)
    under_way: dict[int, list[int]] = {}  # page -> the visitors who wait for this answer
    served = [0] * minutes
    for now in range(minutes * 600):
        for page in rng.choices(range(PAGES), cum_weights=POPULAR, k=VISITORS):
            if good_until.get(page, 0) > now:
                served[now // 600] += 1
            elif one_asks and page in under_way:
                under_way[page].append(now)  # somebody has asked already: wait with them
            elif len(queue) < limit:
                under_way[page] = [now]
                queue.append((page, under_way[page]))
        for _ in range(min(ANSWERS, len(queue))):
            page, came = queue.popleft()
            under_way.pop(page, None)
            good_until[page] = now + KEEP * rng.uniform(0.8, 1.2)
            served[now // 600] += sum(now - t < PATIENCE for t in came)
    return [round(n / 600) for n in served], len(queue)


if __name__ == "__main__":
    favourites = visits(10_000, 200_000)
    all_alike = visits(10_000, 200_000, favourites=False)
    print("room for   with favourites   all alike")
    for room in (10, 100, 1000, 5000):
        print(f"{room:>8} {hit_rate(room, favourites):>14.0%} {hit_rate(room, all_alike):>13.0%}")
    print()
    print("orders that leave a wrong price in the cache")
    visitor = [look, read, store]
    print("  write, then update:     ", wrong_orders([write, update], [write, update], cached=10))
    print("  delete, then write:     ", wrong_orders([delete, write], visitor, cached=None))
    print("  write, then delete:     ", wrong_orders([write, delete], visitor, cached=None))
    visitor = [look, read, store_with_ticket]
    print("  the same, with tickets: ", wrong_orders([write, delete], visitor, cached=None))
    print()
    print("                            served in time, minute by minute  waiting")
    for name, setting in [
        ("a normal day", dict(filled=2000)),
        ("empty, everybody asks", dict(filled=0)),
        ("empty, one asks", dict(filled=0, one_asks=True)),
        ("empty, at most 100 wait", dict(filled=0, limit=100)),
        ("empty, both", dict(filled=0, one_asks=True, limit=100)),
        ("500 favourites filled in", dict(filled=500)),
        ("1000 favourites filled in", dict(filled=1000)),
    ]:
        served, waiting = shop(**setting)
        print(f"{name:26}", " ".join(f"{n:>3}%" for n in served), f"{waiting:>15}")
```

</div>
</div>

Output:

```text
room for   with favourites   all alike
      10            13%            0%
     100            39%            1%
    1000            67%           10%
    5000            89%           49%

orders that leave a wrong price in the cache
  write, then update:      2 of 6
  delete, then write:      6 of 10
  write, then delete:      1 of 10
  the same, with tickets:  0 of 10

                            served in time, minute by minute  waiting
a normal day               100% 100% 100% 100% 100%               0
empty, everybody asks       87%  56%  62%  66%  49%           78099
empty, one asks             97% 100% 100% 100% 100%               0
empty, at most 100 wait     96% 100% 100% 100% 100%               0
empty, both                 98% 100% 100% 100% 100%               0
500 favourites filled in    81%  60%  43%  45%  47%          105286
1000 favourites filled in  100% 100% 100% 100% 100%               0
```

## At work: one asks, the others wait

Python has a cache built in: put `@functools.lru_cache` above a function, and it remembers its answers. It is perfect for a pure calculation. For questions to a database it has three gaps. Its entries never expire. Every process of your server has a cache of its own. And when 50 threads ask for the same thing at the same moment, all 50 go to the database, because nothing is stored yet.

Here is a class that closes the first and the last of them. It is short enough to be copied, and worth being understood line by line. The second gap stays: `delete` clears the memory of *this one process*. If your server runs several, and most do, use this class only for things that may be old for a while, and the cache server below for the rest.

```python
# This one stands alone.
import functools
import threading
import time
from concurrent.futures import Future, ThreadPoolExecutor

price, questions = 10, 0


def ask_the_database(product: str) -> str:
    global questions
    questions += 1
    answer = f"{product} costs {price}"
    time.sleep(0.1)  # the answer needs a moment to get here
    return answer


class SharedCache:
    """For many threads. One asks, the others wait. What was asked before a delete is not stored."""

    def __init__(self, load, keep: float, room: int = 10_000) -> None:
        self.load, self.keep, self.room = load, keep, room
        self.lock = threading.Lock()
        self.entries: dict = {}  # key -> (value, good until)
        self.under_way: dict = {}  # key -> the answer that will come. This note is the ticket

    def get(self, key):
        with self.lock:
            value, until = self.entries.get(key, (None, 0))
            if time.monotonic() < until:
                return value
            answer = self.under_way.get(key)
            i_ask = answer is None
            if i_ask:
                answer = self.under_way[key] = Future()
        if not i_ask:
            return answer.result(timeout=5)  # wait for the one who asks
        try:
            value = self.load(key)  # slow, so without the lock
        except Exception as error:
            self.finish(key, answer)
            answer.set_exception(error)  # all who wait hear about it, and the next one asks again
            raise
        self.finish(key, answer, (value, time.monotonic() + self.keep))
        answer.set_result(value)
        return value

    def finish(self, key, answer, entry=None) -> None:
        with self.lock:
            if self.under_way.get(key) is answer:  # is my note still there?
                del self.under_way[key]
                if entry:
                    self.entries.pop(key, None)
                    self.entries[key] = entry  # now it is the last one in the dict
                    if len(self.entries) > self.room:
                        del self.entries[next(iter(self.entries))]  # the first one, the oldest

    def delete(self, key) -> None:
        with self.lock:
            self.entries.pop(key, None)
            self.under_way.pop(key, None)  # whoever is asking now has a worthless ticket


if __name__ == "__main__":
    remembered = functools.lru_cache(maxsize=1000)(ask_the_database)
    with ThreadPoolExecutor(50) as people:
        list(people.map(remembered, ["tea"] * 50))
    print("50 ask at once, functools.lru_cache:", questions, "questions")

    questions = 0
    cache = SharedCache(ask_the_database, keep=60)
    with ThreadPoolExecutor(50) as people:
        list(people.map(cache.get, ["tea"] * 50))
    print("50 ask at once, SharedCache:        ", questions, "question")

    cache.delete("tea")
    slow = threading.Thread(target=cache.get, args=["tea"])
    slow.start()
    time.sleep(0.05)  # the slow visitor has read the old price, and is on the way back
    price = 12
    cache.delete("tea")
    print("after the change:  ", cache.get("tea"))
    slow.join()
    print("a moment later:    ", cache.get("tea"))
```

```text
50 ask at once, functools.lru_cache: 50 questions
50 ask at once, SharedCache:         1 question
after the change:   tea costs 12
a moment later:     tea costs 12
```

Read `get` once more, and look at what is done under the lock and what is not. Looking up, leaving the note and storing are quick, so they hold the lock. Asking the database is slow, and it happens [outside](/distributed-systems/concurrency/locks-and-deadlock/). If not, a visitor who wants *coffee* would have to wait for *tea*.

The note does two jobs. It tells the others that somebody is asking already. And it is the ticket. `delete` takes the note away. When the slow visitor comes back with the old price, their note is gone, so nothing is stored. In the last two lines, the price stays at 12.

Don't leave out the limit `room`. Entries that have expired are not removed by themselves, they only no longer count. Without a limit, a cache with a key for each customer grows until the server has no memory left.

### The same on a cache server

If your program runs on 20 servers, one such memory is not enough: a `delete` on one of them leaves 19 old copies. On a cache server, there is only one copy. This is the same class once more, for Valkey or Redis. (`pip install redis`. The library works for both.)

```python
import time
import uuid

import redis

cache = redis.Redis(host="cache.internal", socket_timeout=0.5, decode_responses=True)
STORE = cache.register_script("""
    if redis.call('GET', KEYS[2]) == ARGV[1] then  -- is my note still there?
        redis.call('SET', KEYS[1], ARGV[2], 'EX', ARGV[3])
        redis.call('DEL', KEYS[2])
    end""")
DROP = cache.register_script("""
    if redis.call('GET', KEYS[1]) == ARGV[1] then  -- only my own note
        redis.call('DEL', KEYS[1])
    end""")


def get(key: str, load, keep: int = 60) -> str:
    note, my_name = f"{key}:asking", uuid.uuid4().hex
    for _ in range(80):  # 80 looks are 4 seconds: longer than a note lives
        value = cache.get(key)
        if value is not None:
            return value
        if cache.set(note, my_name, nx=True, px=3000):  # only if there is no note yet
            try:
                value = load(key)  # ask the database
            except Exception:
                DROP(keys=[note], args=[my_name])  # let the next one ask
                raise
            STORE(keys=[key, note], args=[my_name, value, keep])
            return value
        time.sleep(0.05)  # somebody is asking already. Look again
    raise TimeoutError(key)


def delete(key: str) -> None:  # after the database has committed it
    cache.delete(key, f"{key}:asking")
```

Read it next to the class above. `cache.get` and the expiry time `EX` replace the dictionary, and the cache server does the cleaning up. The note is now a second entry, `price:tea:asking`. `nx=True` means "only if there is none yet", so exactly one of all servers gets it. And `delete` takes away both, the price and the note. So the note is the ticket here, too: whoever comes back with an old price finds no note with their name, and stores nothing. The small script in `STORE` is needed because "look at the note, then store" must be *one* step.

We ran it with four processes of 25 threads each, all of which want `price:tea` at the same moment: 100 answers, 1 question to the database.

Three numbers in it are decisions. If the one who asks dies, the note must go away by itself, here after `px=3000` milliseconds. It is a [lease](/distributed-systems/consensus/locks-and-leases/). So `load` must be done in 3 seconds. The others look for 4 seconds, which is on purpose longer than the note lives: if they gave up at the very moment when the note ends, nobody would be left to take over from one who died. (We tried it: with the first one dead, the others had their answer after 3.03 seconds.) And if `load` fails, the one who asked takes its own note away, so that the next one can ask at once and the others don't wait three seconds for nothing. And `socket_timeout` says how long you wait for the cache itself. What do you do if it doesn't answer at all? Look at Step 8 before you write "then we ask the database".

### The same idea in the tools

Other tools have the same two ideas under other names:

| Where | One asks, the others wait | An old answer is not stored |
| --- | --- | --- |
| Memcached | `mg tea v c N30`: the first one gets `W` ("you have won"), the others get `Z` | `v c` also returns a number. Hand it in when you store: `ms tea 14 C<number> T60` (14 is the length of the new entry, in bytes) |
| Valkey, Redis | `SET tea:asking <my name> NX PX 3000`: who gets `OK` asks, the others look again after some ms | store only if the note still has your name, as above |
| nginx | `proxy_cache_lock on;` | only the expiry time |
| nginx, CDNs | give out the old one meanwhile: `proxy_cache_use_stale updating;`, or the header below | only the expiry time |

For browsers and CDNs, your server says it with the answer, in the header `Cache-Control`. The page on [HTTP](/networking/services/http/) shows how to look at it.

| What you write | What it means |
| --- | --- |
| `no-store` | nobody keeps this. For everything personal that must not lie around |
| `private, max-age=60` | the browser may keep it for a minute, and nobody in between. For "My orders" |
| `public, max-age=60, stale-while-revalidate=30` | everybody may keep it for a minute, and give out the old one for 30 s more while one fetches the new one |
| `public, max-age=31536000, immutable` | for a year. Only for names that change together with the content, such as `logo-8f3a.png` |

### Practice: may it come from the cache?

{% include drill.html id="ds-cache-worth" %}

{% include drill.html id="ds-cache-where" %}

{% include drill.html id="ds-cache-peak" %}

{% include drill.html id="ds-cache-back" %}

## Pitfalls at work

The steps above count what goes wrong between one cache and one database. At work there is seldom one cache. This section is about copies that nobody counted, and about the one sum to do before a cache is restarted. Each heading is a question that somebody with experience asks of a system with a cache. Ask it of your own first. Then read what it finds.

### How many copies of this entry are there, and who tells each of them?

**It shows itself like this.** A price is changed. The person who changed it reloads the page and sees the new price. Then the old one. Then the new one again. An hour of looking finds nothing wrong in the database or in the cache server.

The table in Step 9 has it in one cell: a copy in the memory of your program is deleted "on this server. The 19 others still have their copy." Here is what a customer sees then.

```python
# This one stands alone.
import random


def reloads(tell_all: bool, seed: int = 1) -> str:
    """20 web servers. Each keeps the price in its own memory for 60 s.
    At second 100 the price changes. A customer reloads every 2 seconds."""
    rng = random.Random(seed)
    # When each server last fetched the price. Server 0 made the change,
    # and it deleted its own copy.
    fetched = [100.0] + [rng.uniform(40, 100) for _ in range(19)]
    if tell_all:
        fetched = [100.0] * 20  # a message made every server delete its copy
    seen = ""
    for reload in range(12):
        now = 101 + 2 * reload
        server = rng.randrange(20)  # each reload lands on some server
        if now - fetched[server] >= 60:
            fetched[server] = now  # its copy has run out: it asks the database
        seen += "N" if fetched[server] >= 100 else "o"
    return seen


if __name__ == "__main__":
    print("twelve reloads. o: the old price, N: the new one")
    print("   the server that wrote deletes its copy:", reloads(tell_all=False))
    print("   a message tells all 20 to delete:      ", reloads(tell_all=True))
```

```text
twelve reloads. o: the old price, N: the new one
   the server that wrote deletes its copy: NNNoNoooNooN
   a message tells all 20 to delete:       NNNNNNNNNNNN
```

Each reload lands on another of the 20 servers. One of them has deleted its copy, some have fetched a fresh one because theirs ran out, and the rest answer with the old price until their minute is over. No single server is wrong. Each one is at most 60 seconds old, as designed. The customer sees them one after another, and that looks like a price that jumps.

**What to do.** First count the copies: the memory of each program, the cache server, the servers at the edge of the network, the browser. Then choose, for each kind of entry.

| Way | Price |
| --- | --- |
| One shared cache, and no copy in the programs | Every read costs a trip to the cache server |
| A message tells all 20 to delete | One more thing that can be lost. Keep the expiry time as the net below it |
| A short time in the programs, such as 5 seconds | More questions to the cache behind. The jumping lasts 5 seconds |
| Leave it | Right for what may be old: a list of categories, a picture |

Sending a user always to the same server makes the jumping invisible to that user. Two people who compare their screens still see two prices.

**The question:** "where are all the copies of this value, and how does each one learn of a change?"

### How many cache servers may be empty at the same time?

**It shows itself like this.** A new version of the cache software is rolled out to the ten cache servers, two at a time, with a minute between. At the second pair, the database stops answering, and the shop is down for twenty minutes.

Step 8 says to restart one machine at a time, with a break. How many is safe, and how long the break must be, is a sum with three numbers that you have.

```python
# This one stands alone.
SERVERS, READS, HIT_RATE = 10, 20_000, 0.98


def database_load(empty: int) -> float:
    """Reads a second that reach the database while some of the cache
    servers have just been restarted and know nothing yet."""
    each = READS / SERVERS
    warm = (SERVERS - empty) * each * (1 - HIT_RATE)
    return warm + empty * each  # an empty one passes everything on


if __name__ == "__main__":
    limit = 3000  # what the database can answer in a second
    for empty in range(4):
        load = database_load(empty)
        verdict = "fine" if load <= limit else "TOO MUCH"
        print(f"{empty} of 10 are empty: {load:5.0f} reads a second",
              f"reach the database: {verdict}")
```

```text
0 of 10 are empty:   400 reads a second reach the database: fine
1 of 10 are empty:  2360 reads a second reach the database: fine
2 of 10 are empty:  4320 reads a second reach the database: TOO MUCH
3 of 10 are empty:  6280 reads a second reach the database: TOO MUCH
```

An empty cache server passes on everything that it is asked, and a warm one passes on 2 in 100. So one empty server sends more to the database than nine warm ones together. One at a time fits under the limit here, and two don't.

The break is the other half. After a minute, a restarted server may know the hundred most popular pages and still pass on a third of its reads. If the next one is emptied then, the sum is the same as for two at once.

**What to do.** Do the sum with your own numbers, for the busiest hour, before the first restart. Then make the break a condition and not a time: go on when the hit rate of the restarted server is back near its old value, or when the database's load is back to normal. If even one empty server is too much, fill it before it takes traffic, or let it take a small share first.

**The question:** "what reaches the database while this many are empty, and what tells me that the last one is warm again?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**Does the cache remember "there is no such thing"?** A shop's cache answers 97 of 100 questions for products. Then somebody asks for article numbers that were deleted, 1,000 times a second, and the database is at its limit. Doubling the cache's memory changes almost nothing.

The five lines at the top of this page keep an answer only if there is one. A question for something that doesn't exist reaches the database every single time. In numbers: 3% of the 4,000 normal questions are 120 a second, plus all 1,000 for deleted numbers: 1,120. Twice the memory brings the 3% down to 1.5%, which saves 60. The trouble isn't the size.

Keep the answer "doesn't exist" as well, for ten minutes. If the 1,000 questions go to 30,000 different numbers, that is at most 30,000 / 600 = 50 questions a second. Then watch for the two ways in which this note bites back:

- **The thing comes into being.** Somebody looks at article 70001 two minutes before it is added, and for ten minutes the shop says that it doesn't exist. Adding an article has to delete its note, after the write to the database, like every other change. And keep such notes for a shorter time than real answers.
- **Every question is new.** Somebody asks for random numbers, 2,000 a second. No note is ever used twice, so all of them reach the database. And 2,000 new notes a second fill a cache of 200,000 places in 100 seconds and push out the real products. Stop these before they reach the memory: check the number against a list of the numbers that exist, or against its form. Limit the questions of one sender. And give "doesn't exist" a small memory of its own, so that it can't push out anything else.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A feature is switched off in the admin page at 10:00. Until 10:05, some requests still use it and some don't, "at random".</summary>

*How many copies are there?* Each web server keeps the switches in its own memory for five minutes, and each fetched them at another moment. So for five minutes the answer depends on the server that a request reaches. For a switch that must take hold at once, such as turning off something broken, five minutes of "at random" is the wrong contract. Send a message to all servers on a change, and keep the five minutes as the net for a server that missed it.

</details>

<details class="check" markdown="1">
<summary>The cache servers get more memory. The plan: stop all of them at three in the night, when traffic is a tenth of the day's, change the settings, start them. At six the site is slow, and at eight it is down.</summary>

*How many may be empty at once?* At three, all of them could be: a tenth of the traffic fits the database even without any cache. But an empty cache fills only with what is asked for, and at night little is asked. At six the morning traffic met caches that knew only the night's few pages. The sum has to be done for the hour in which the caches are still cold, and that is the morning and not the moment of the restart. Restart one at a time during the day, or fill each one with the popular keys before morning.

</details>

<details class="check" markdown="1">
<summary>After a product's name is corrected, the product page shows the new name and the search results show the old one, for a day.</summary>

Another copy that nobody counted. The search index is a cache, too: a second form of the same data, filled from the database at some time. Nothing deletes or renews its entry when the product changes, and it is rebuilt every night. Count it among the copies. Then it gets what every copy needs: a way to learn of a change, here a message for each changed product, and a longest age if that message is lost.

</details>

## Where it shows up

- **Slack** went down for hours on [22 February 2022](https://slack.engineering/slacks-incident-on-2-22-22/). Cache machines were being replaced one after the other during an update, and each new one came back empty. The hit rate fell, and one question that was nearly always answered by the cache had to ask *all* parts of the database. The database got so slow that the cache could not be filled again. They got out by the remedies of Step 8: they let fewer people in, made that one question cheaper, and opened the door again step by step.
- **Content delivery networks** are caches near the visitors. When 1,000 people ask for a page that has just expired, [Cloudflare sends one of them](https://developers.cloudflare.com/cache/concepts/revalidation/) to your server and gives the old page to the other 999.
- **DNS**, the phone book of the internet, is one big cache in layers. Every answer carries its own expiry time. That is why a changed address takes hours to arrive everywhere. See [Finding a name](/networking/services/dns/).
- **Your database** has a cache as well: the parts of the disk that it keeps in memory. After a restart, it is slow for the same reason as our shop.
- **Your processor** has several. When two of its cores have different copies of the same value, we are back at [Memory Visibility](/distributed-systems/concurrency/memory-visibility/).

## The paper

{% include paper.html id="nishtala-2013" %}

## Limits

- **It helps with reading, not with writing.** Every change still goes to the database, and makes one more delete. If a value changes more often than it is read, the cache is only extra work.
- **An entry can always be old.** Tickets close one gap. The way from the write to the delete is still there, and a crash in between. If old values are not allowed, ask the database.
- **Entries don't fit together.** The list says "3 orders", and the page shows four, because the two were stored at different times. If two things must fit together, store them as one entry.
- **It hides trouble.** A slow question, a missing index, or a database that is too small are invisible as long as the cache is full.
- **It is one more thing that can fail.** For 50 questions a second, a database with a good index needs no cache at all.

## Check yourself

<details class="check">
<summary>The hit rate goes up from 98% to 99%. What does the database notice?</summary>
<p>Its work is cut in half: 1 question in 100 reaches it instead of 2. And from now on, it would get 100 times its usual load if the cache were gone, instead of 50 times.</p>
</details>

<details class="check">
<summary>A program changes a price in the database, and then writes the new price into the cache. What is wrong with that, and why is it better to delete?</summary>
<p>Two people who change the price at nearly the same time can overtake each other. Then the older price stands in the cache and the newer one in the database, until the entry expires. Two deletes can overtake each other without harm. The next visitor reads the database, which knows the last word.</p>
</details>

<details class="check">
<summary>"Write, then delete" is right. How can the old price still end up in the cache, and which two things protect you?</summary>
<p>A visitor has read the old price just before the write, and stores it just after the delete. The first is a ticket: a delete makes older tickets worthless, so this visitor may not store anything. The second is the expiry time, which ends every mistake of this kind, also the ones that nobody has thought of.</p>
</details>

<details class="check">
<summary>Visitors in France now and then see a page in German. The database is right. Where do you look?</summary>
<p>At the key. It probably contains the number of the page and not the language, so whoever asks first decides which language everybody gets. Then ask at once: what else does the answer depend on? If a page shows anything personal, and the person is not in the key, turn this cache off now, and think afterwards.</p>
</details>

<details class="check">
<summary>After a restart of the cache, the database has been at its limit for an hour, although the traffic is normal. Would it help to wait? What do you do?</summary>
<p>Waiting does not help. The line at the database is full of old questions, so every answer comes too late, and the favourites expire faster than they can be fetched. Take load away until the line is empty: turn most visitors away, or throw the waiting questions out. Then let people in again step by step, so that the cache can fill up. For the next time, build in "one asks, the others wait" and a limit.</p>
</details>

<details class="check">
<summary>A colleague wants to keep "Is this user allowed to do that?" in a cache for ten minutes, because this question makes up half of all database load. What do you ask them?</summary>
<p>What happens in the ten minutes after somebody has lost their rights? If the answer is "they can still read the weather", it is fine. If they can still transfer money, it is not. A good middle way is a short expiry time, a delete whenever rights change, and a look into the database for the few actions that really matter: show from the cache, decide with the database.</p>
</details>

<details class="check">
<summary>A report takes 30 seconds, and each of 5,000 customers reads their own report about once a month. Will a cache help?</summary>
<p>Hardly. Nobody else asks for the same key, so nearly every request is a miss. Better questions are: can it be made faster, or worked out at night, before it is needed? The second one is a job for a <a href="/distributed-systems/scaling/work-queues/">work queue</a>.</p>
</details>
