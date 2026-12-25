---
title: "Waiting and Capacity"
description: Four workers, 90% busy, and still people wait. How many are inside at the same time, why a line grows long before you are full, how much reserve is enough, and how to find the one place that holds everything up.
kind: concept
level: Intermediate
time: 95 min
prereqs:
  - /distributed-systems/scaling/work-queues/
next:
  - /distributed-systems/operations/overload/
papers:
  - little-1961
---

## The problem

Your shop gets 90 requests a second. Each of them keeps a worker busy for 40 ms. How many workers do you need?

That is easy. 90 times 0.04 seconds make 3.6 seconds of work in every second. So 3.6 workers are busy on average, and you take 4. They are 90% busy, and the other 10% are your reserve.

Then the first complaints come in, and you measure.

| Requests a second | Average wait | One in a hundred waits longer than |
| --- | --- | --- |
| 90, a normal day | 44 ms | 249 ms |
| 99, on Friday | **637 ms** | **2.7 s** |

Nothing is broken. There is no error, no crash, and no bug. On Friday, only ten percent more customers came. 99 times 0.04 is 3.96, so the work still fits into 4 workers. And yet a customer now spends nearly all of the time with you standing in a line.

You add a fifth worker. The average wait on Friday falls from 637 ms to 12 ms.

One more worker, and the wait is fifty times shorter. If that surprises you, this page is for you. It answers three questions, and you will ask them about threads, about database connections, about whole machines, and about people behind a counter.

1. How many are inside at the same time?
2. Why does anybody wait if there are enough workers?
3. How much more than "enough" is enough?

You need no more than multiplication, and one square root.

## Building the idea

### Step 1: How many are inside?

Two guests a minute walk into a café, and each of them stays for half an hour. You open the door at some moment and look around. How many people do you see?

Everybody who came during the last 30 minutes is still there. Everybody who came earlier has left. Two a minute for 30 minutes, that is 60 people. So the café needs 60 chairs.

```text
inside = how many come per second
         x how many seconds each stays
```

This is **Little's law**. It holds for guests in a café, requests in a server, jobs in a queue and patients in a hospital. It doesn't matter whether they come evenly or in bunches, or who is served first, as long as you take averages over a long time.

Why can you trust it? Draw each guest as a bar, as long as the stay.

```text
guest 1   ######
guest 2      ######
guest 3         ######
guest 4             ######
guest 5               ######
         ------------------------> time
```

Now count the ink in two ways. Row by row, it is the number of guests times the length of a stay. Column by column, it is the number of people inside, moment by moment. It is the same ink, so both ways must give the same number. Divide both by the length of the evening. On one side, that makes *guests per hour times stay*, and on the other side *people inside on average*. That is the whole proof.

You can use the law in three directions.

- **How many places do I need?** 3,000 requests a second that stay for 40 ms: 3,000 × 0.04 = 120 are inside at any moment. And 800 queries a second that take 5 ms keep 4 database connections busy, not 100.
- **How long will it take?** Divide: *stay = inside ÷ per second*. There are 12,000 jobs in the line, and the workers finish 200 a second. A new job has 60 seconds ahead of it.
- **How many can get through?** Divide the other way: *per second = places ÷ stay*. You have a pool of 50 connections to a payment company, and a call takes 100 ms. That makes 500 calls a second, and not one more.

The third direction has a nasty side. A chair is taken, whether its guest is eating or waiting for the bill. In the same way, a thread that waits for a database is **busy**, even if the processor has nothing to do. On this page, "busy" always means: *the place is taken*. So if somebody whom you call gets slow, your places fill up.

{% include drill.html id="ds-wait-little" %}

### Step 2: Why is exactly enough not enough?

One worker, and on average one customer a minute. Each customer needs one minute. On average, it fits.

```text
minute    0   1   2   3   4   5   6

like clockwork
  come    a   b   c   d   e   f
  served  a   b   c   d   e   f

by chance
  come    a       bcd e       f
  served  a   -   b   c   d   e   f
```

In the upper half, nobody waits. In the lower half, the same six people come during the same six minutes. But in minute 1 nobody came, and in minute 2 there were three at once. So c waits for one minute, d and e for two, and f for one.

Look at minute 1. The worker had nothing to do. Could they have served d in advance? No. d was not there yet. **A free minute can't be saved up.** Good luck is lost at once. Bad luck stays, as a line, and it only goes away if there is free time *later*.

With exactly enough workers, there is no free time later. f leaves one minute late, so the next customer waits for one minute too, and the one after that. Then the next bunch comes, and the line gets longer. It has no way to get short again.

You have met this on [Work Queues](/distributed-systems/scaling/work-queues/). By the sum, three workers were enough there. With three, some jobs waited for 153 ticks. With four, for 7.

### Step 3: How long does it take to make up for a lost minute?

The worker stood still for a minute, and now they are back. A line of one minute has formed. While they work on it, new customers keep coming.

If the worker is 90% busy on average, then each minute brings 54 seconds of new work. Only 6 seconds are left for the old line. The lost minute has left 54 seconds of work there. At 6 seconds a minute, that takes 9 minutes.

| Busy on average | New work per minute | Left for the line | A lost minute is made up after |
| --- | --- | --- | --- |
| 50% | 30 s | 30 s | 1 minute |
| 80% | 48 s | 12 s | 4 minutes |
| 90% | 54 s | 6 s | 9 minutes |
| 95% | 57 s | 3 s | 19 minutes |
| 99% | 59.4 s | 0.6 s | 99 minutes |

The last column is *busy ÷ free*: 90 ÷ 10 is 9.

Going from 50% to 80% looks like a big step, and it costs three minutes. Going from 95% to 99% looks like nothing, and it costs eighty. So **don't look at the part that is busy. Look at the part that is free.** From 90% to 95%, the free part is cut in half, and everything takes twice as long.

One night, somebody will ask you: "The queue stood still for ten minutes. When are we back to normal?" Now you can answer. At 80% busy, after 40 minutes. At 95%, after more than three hours.

And on a normal day, when nothing stands still? Then every small bunch of customers is a lost minute in miniature, and it has to be made up in the same way. So the same number says how long people wait on average:

```text
average wait = work x busy/free x chance
```

This is for one worker. "Chance" stands for how uneven everything is. It is 0 if everything runs like clockwork, about one half if people come by chance and all need about the same time, and it gets big if some of them need very long. The next step is about that. For your own service, you don't have to guess this number. Put your own measured times into `day` in the program [below](#build-it-by-hand), and let it count. The program on this page counted the following for one worker and requests of 20 to 60 ms.

| Busy | Average wait | One in a hundred waits longer than |
| --- | --- | --- |
| 50% | 22 ms | 151 ms |
| 80% | 87 ms | 470 ms |
| 90% | 197 ms | 1.0 s |
| 95% | 427 ms | 2.2 s |
| 99% | 2,570 ms | 10.9 s |

Check it: 40 ms × 90 ÷ 10 × ½ is 180 ms.

### Step 4: Chance makes the line

In the picture of Step 2, the clockwork customers never waited, although the worker was 100% busy. So a line has two causes: too little free time, and *chance*. You can work on both.

Here is one worker, always 80% busy, always with 40 ms of work on average.

| They come | They need | Average wait |
| --- | --- | --- |
| like clockwork | always 40 ms | 0 ms |
| by chance | always 40 ms | 81 ms |
| by chance | 20 to 60 ms | 87 ms |
| by chance | 99 need 20 ms, and one needs 2 s | **1,988 ms** |

Remember the last line. On average, the work is the same as in the others. But there is one elephant among a hundred mice, and now everybody waits for two seconds. While the elephant is served, 40 mice pile up behind it. So the average time of a request tells you little about the waiting. *The longest requests make the line.*

There are three things you can do.

- **Give the elephants a lane of their own.** Reports, exports and videos get their own workers. In [exercise 3](#take-it-further), ten workers serve both kinds, and the mice wait for 141 ms on average. With five workers for each kind, the mice wait for 12 ms. These are the same machines, and the same work.
- **Cut them into pieces.** An export of 100,000 rows can be a hundred jobs of 1,000 rows each.
- **Don't make the bunches yourself.** "Every hour, on the hour" lets a hundred programs start in the same second. So do a thousand entries in a cache that all expire at midnight. Add a few random minutes to each. You know this trick as *jitter* from [Retries and Idempotency](/distributed-systems/foundations/retries-and-idempotency/).

### Step 5: One line, or many?

In a supermarket, each checkout has a line of its own, and yours is always the slow one. At an airport, there is one line for all counters. Does it matter? Everybody is 90% busy here.

| Workers | One line for all | A line for each |
| --- | --- | --- |
| 1 | 197 ms | 197 ms |
| 2 | 94 ms | 198 ms |
| 4 | 44 ms | 203 ms |
| 16 | 9 ms | 192 ms |
| 100 | 0.6 ms | 190 ms |

In the right column, more workers don't help at all. A hundred shops with one worker each have the same trouble a hundred times. Somebody stands in a line, and two lines further on, a worker is bored. With one line for all, that can't happen. You only wait if *everybody* is busy.

Do you have a pool of your own, and want to know its wait without a program? Look up in Step 3 what one worker would do, and *divide by the number of workers in the line*. 197 ÷ 4 is 49 ms, and the table says 44. For 100 workers it says 2 ms, and the truth is 0.6. So you are always on the safe side. But one thing doesn't get smaller, and that is the time to make up for a lost minute from Step 3. It depends only on how busy you are, with one worker or with two hundred.

So share one line if you can: one pool of threads with one list of tasks, one work queue, one pool of connections for the whole program.

Often you can't. Each server behind a load balancer has its own line. If the balancer hands out the requests at random, you are in the right column. There is a cheap way out: *look at two servers, and take the one that has less to do.* With 16 servers, that brings 192 ms down to 33 ms (exercise 4). [Load Balancers](/networking/machines/load-balancers/) builds one.

And sometimes you pay on purpose. [The log](/distributed-systems/scaling/the-log/) has a line for each partition, because there the order of the records is worth more than the waiting.

### Step 6: Big is easier

3.6 busy workers were happy with 5. How many do you need if 100 are busy on average? Certainly not 101, but do you need 140?

If four people come in a minute on average, then a minute with eight, or with nobody, is nothing special. If four *hundred* come on average, you will hardly ever see a minute with fewer than 340 or more than 460. The number goes up and down by about its *square root*: 4 give or take 2, and 400 give or take 20. The first is half of everything. The second is a twentieth.

We let the program from below count ten hours of arrivals, minute by minute. With 4 a minute on average, there were minutes with 0 and one with 10, and in every fifth minute, it was no more than 1 or at least 7. With 400 a minute, the smallest number was 346 and the largest 457. For the workers, it isn't a minute that counts, but the last 40 ms, because whoever is busy now came in this short time. The square root works there in the same way.

So this much reserve is enough:

```text
workers = busy + 2 x root of busy
```

To see how good the rule is, we let the program search for the smallest number of workers with which 95 of 100 customers don't wait at all.

| Busy on average | Needed | The rule says | Then they are busy |
| --- | --- | --- | --- |
| 1 | 4 | 3 | 25% |
| 4 | 9 | 8 | 44% |
| 16 | 24 | 24 | 67% |
| 64 | 79 | 80 | 81% |
| 100 | 118 | 120 | 85% |
| 256 | 283 | 288 | 90% |

A big company can keep its machines 90% busy, and a small shop can't. If you are small and only 40% busy, you are not doing anything wrong. That is the price of being small.

It also tells you what splitting costs. Three teams have 4 busy workers each, so each of them needs 9, and that makes 27. If they share, 12 are busy, and 19 are enough. (But then they share their elephants, too.)

If a short wait does no harm, then *one* square root is enough.

### Step 7: The plan

With this, you can plan anything in six lines.

| Line | | Your shop |
| --- | --- | --- |
| 1 | How many per second, in the busiest hour, a year from now? | 135 |
| 2 | For how many seconds does each of them take a place? | 0.040 |
| 3 | Busy on average: line 1 × line 2 | 5.4 |
| 4 | Workers: line 3 + 2 square roots of it | 11 |
| 5 | Machines, with 4 workers on each | 3 |
| 6 | And one more, because one may be missing | 4 |

**Line 1** is where most plans go wrong. Your shop has 2.6 million requests a day. That is 30 a second on average. But at night, nobody comes, and in the evening there are three times as many, so take 90. You also want to sleep well next year. Say it grows by half, and take 135.

This is right for everything that must be served *at once*. For what *piles up*, take the average instead. The pictures that your customers upload in a month need a disk for 30 a second times the seconds of a month, and it doesn't matter in which hour they came.

**Line 6** is the one that people forget. Machines die. And each time you [put a new version on them](/distributed-systems/operations/changing-a-running-system/), one is missing as well. The others get its customers on top of their own.

| Machines, each 60% busy | One is gone. The others are |
| --- | --- |
| 2 | 120% busy |
| 3 | 90% busy |
| 4 | 80% busy |
| 10 | 67% busy |

Two machines that are both 60% busy look like a safe setup. But neither of them can do the work alone. So they are not two chances to survive. They are two chances to fail.

On a normal day, the four machines of the plan are 8% busy. Is that a waste? It pays for the evening, for next year, and for a dead machine. If it is too much for you, make line 2 smaller with faster requests, or line 1 with work that can wait until the night. Or rent machines by the minute, and let a program add some when they are needed. It takes a few minutes until they are up, so you still need a reserve for these minutes.

And one warning. This plan is made for customers who ask once and then wait. When they lose their patience and ask again, a shop that is 80% busy can fall over and not get up any more. The [next page](/distributed-systems/operations/overload/) shows how, and three protections against it. With them, this plan holds. Without them, stay below 100% ÷ the number of attempts.

### Step 8: The one narrow place

A request passes through several stations. Each one has a number of places, and therefore a limit: *places ÷ stay*.

| | Web workers | Connections | Payment |
| --- | --- | --- | --- |
| Places | 16 | 5 | 10 |
| Stay | 50 ms | 20 ms | 10 ms |
| At most, per second | 320 | **250** | 1,000 |

The whole thing can do 250 a second. The narrowest place decides, and it is called the **bottleneck**. Whatever you do elsewhere brings nothing. With twice as many web workers, it is still 250, and twice as many of them stand in front of the connections.

So before you buy anything, work out for each station how busy it is: *per second × stay ÷ places*. At 200 requests a second, that makes 62%, 80% and 20%. The highest number is your bottleneck.

Now you make the query twice as fast, 10 ms in place of 20. The connections can do 500 a second then. And because a web worker waits for its query, it is free after 40 ms and not after 50, so the 16 of them can do 16 ÷ 0.04 = 400. That is the new limit of the whole thing. The *web workers* are the bottleneck now. That is normal. There is always one. Just ask before each repair whether the next station can take what will come.

One trap is left. The 50 ms of a web worker *contain* the 20 ms of the query. If the database gets slow, the web workers wait for it, and their places fill up, too. Your screen says "web workers: 100% busy", and the processor has nothing to do. Don't add web workers. Go down the chain, station by station. **The last one that is full is the one to look at.** All those in front of it are only waiting for it.

**Whose places are they?** A pool belongs to *one copy* of your program. If each web server has its own 5 connections, then one more server brings 5 more connections, and the narrow place does get wider. It is the expensive way: a whole machine for five connections, which are one line in the settings. And it only moves the question to the next station, because the database has one limit for all copies together ([below](#how-many-database-connections)). The 250 stays 250 only where the places are shared, such as one pooler in front of the database, or the limit of the database itself. So write down for each station who owns its places, and multiply, before you say "more servers bring nothing".

**Close to the limit is slow already.** The limit is for requests that come evenly. Take 10 connections that are held for 30 ms each. That makes at most 333 a second. We sent 300 a second to them in a small program, so they were 90% busy. As long as it really is 300 in every second, a request waits 11 ms for its connection on average, and one in a hundred waits more than 71 ms. Nobody would call that slow. But the "300 a second" on your screen is the average of a minute. If it is another number between 240 and 360 every ten seconds, the wait is no longer one number, because it depends on which seconds are the full ones. We ran ten minutes of this 40 times. The average wait was between 66 and 340 ms, about 150 ms in the middle run, and in every run one request in a hundred waited more than 600 ms. That is Step 3 again. The seconds with 360 leave a line, and at 90% busy, only a tenth of the time is free to work it off. At 340 a second, more comes in than can go out, and the line grows without end. So a station is your bottleneck long before the screen says 100%. Plan it with the rule from Step 6: 9 busy connections want 9 + 2 × 3 = 15 places.

## What people get wrong

- **"We are 90% busy, so 10% is left."** Left for what? At 90%, each lost minute takes nine minutes to make up for.
- **"The average wait is only 44 ms."** One in a hundred waits for more than 249 ms. A page that makes 50 requests meets at least one of those in 4 cases out of 10. Look at the slow ones, not at the average.
- **"We are slow, so we need more workers."** Only if the workers are the bottleneck. Otherwise you make the line in front of the bottleneck longer.
- **"The processor is at 10%, so there is plenty of room."** All 50 places can be taken by requests that are waiting for somebody else.
- **"A longer line makes us safer."** A line evens out bunches. If there is too much work all day, a longer line only lets people wait longer. What to do then is on [the next page](/distributed-systems/operations/overload/).
- **"We need one number for the whole day."** You need the number for the busiest minute. Nobody is helped at eight in the evening by the free machines of four in the morning.

## Try it yourself

{% include viz.html type="waiting-line" %}

People come from the left and wait for a worker. One "work" is the time that one person needs on average. The curve on the right shows the average wait for these settings.

1. Press **Watch 5 works** a few times. The workers are 80% busy on average. Does it look like that?
2. Press **Let 2,000 works go by**. A dot appears. Now set the slider to 50%, 90%, 95% and 99%, and press it each time. Then press it a few more times at 99%.
3. Go back to 90%, and give each worker a line of their own. Watch it. What do you see now that you didn't see before?
4. One line for all again, still at 90%. Compare 1, 2, 4 and 8 workers.
5. Let people come **like clockwork**, at 99%. Where is the line? And what happens with a line for each worker?

<details class="check" markdown="1">
<summary>What you should see</summary>

1. No. Sometimes three of the four workers have nothing to do, and a moment later somebody is waiting. "80% on average" is a mixture of too much and too little.
2. About half a work at 80%, next to nothing at 50%, one at 90%, and two to three at 95%. At 99%, no two dots are alike. A line that is nearly full wanders up and down for a very long time, so a single test of ten minutes tells you little about it.
3. People wait while a worker has nothing to do. They stand in the wrong line. The curve jumps up, and the average wait is about four times as long as before.
4. About 4 to 5 works, then 2, then 1, then less than a half. All of them are 90% busy.
5. There is no line at all, even at 99%. With a line for each worker, there are long lines again, although people come like clockwork. Now it is the choice of the line that is left to chance.

</details>

## Build it by hand

You will build the counter with its line as a simulation. It is short, and it can answer questions for which nobody has a formula.

### Build 1: A day full of customers

```python
import heapq
import random
from bisect import bisect_right

Day = list[tuple[float, float]]  # for each customer: comes when, takes how long


def day(per_second: float, seconds: float, n: int = 200_000) -> Day:
    """Nobody plans when they come. On average, `per_second` do."""
    rnd = random.Random(1)
    now, customers = 0.0, []
    for _ in range(n):
        now += rnd.expovariate(per_second)
        customers.append((now, seconds * rnd.uniform(0.5, 1.5)))
    return customers
```

Each customer is a pair: when they come, and for how long they keep a worker busy.

What does "by chance" mean? In every moment, somebody is equally likely to walk in, no matter how long ago the last one came. `expovariate` draws the gap until the next customer in exactly this way. There are many short gaps and a few long ones, and that is what makes the bunches. (More on this in [Simulating Processes](/ai/monte-carlo/simulating-processes/).)

The work is somewhere between half and one and a half times the average.

### Build 2: One line for all

```python
def one_line(customers: Day, workers: int) -> list[float]:
    """Everybody stands in one line. Whoever is free first takes the next."""
    free_at = [0.0] * workers  # a heap: the earliest time comes first
    waits = []
    for comes, takes in customers:
        starts = max(comes, free_at[0])
        heapq.heapreplace(free_at, starts + takes)
        waits.append(starts - comes)
    return waits
```

There is no clock, and there are no objects for the workers. One number is enough for each of them: the time at which they are free again. A heap keeps the smallest number at the front, so `free_at[0]` is the worker who is free first.

`heapreplace` takes the smallest number out and puts a new one in, and the heap sorts itself. (If heaps are new to you, there is a [page about them](/data-structures/trees/heaps/). Here, `free_at` could just as well be a list, with `min` in every turn. It would only be slower.)

`max(comes, free_at[0])` is all of Step 2 in one line. If the worker is free *later* than the customer comes, the customer waits. If the worker is free *earlier*, the time in between is lost.

### Build 3: A line for each worker

```python
def own_lines(customers: Day, workers: int) -> list[float]:
    """Each worker has a line. A newcomer picks one without looking."""
    rnd = random.Random(2)
    free_at = [0.0] * workers
    waits = []
    for comes, takes in customers:
        mine = rnd.randrange(workers)
        starts = max(comes, free_at[mine])
        free_at[mine] = starts + takes
        waits.append(starts - comes)
    return waits
```

This is the same, but the customer takes a random worker, and doesn't look at the others.

### Build 4: Two numbers that sum it up

```python
def average(times: list[float]) -> float:
    return 1000 * sum(times) / len(times)  # in milliseconds


def slowest(times: list[float]) -> float:
    """99 of 100 wait less than this."""
    return 1000 * sorted(times)[len(times) * 99 // 100]
```

The average is what the formula speaks about. The second number is what your customers will tell their friends about.

### Build 5: Open the door and count

```python
def inside(customers: Day, waits: list[float], looks: int = 10_000) -> float:
    """Looks in at random moments and counts who is there. The average."""
    came = [comes for comes, _ in customers]
    left = sorted(comes + wait + takes
                  for (comes, takes), wait in zip(customers, waits))
    rnd, total = random.Random(3), 0
    for _ in range(looks):
        now = rnd.uniform(0, came[-1])
        total += bisect_right(came, now) - bisect_right(left, now)
    return total / looks
```

This is for Little's law. It opens the door at 10,000 random moments and counts: everybody who has come by then, minus everybody who has left by then. `bisect_right` finds these two numbers in a sorted list.

### Build 6: Run it

```python
work = 0.040  # a request takes 40 ms on average

print("the shop                average wait   99 of 100 below")
for workers in (4, 5):
    for per_second in (90, 99):
        waits = one_line(day(per_second, work), workers)
        print(f"{workers} workers, {per_second} a second",
              f"{average(waits):9.0f} ms {slowest(waits):14.0f} ms")

print("one worker              average wait   99 of 100 below")
for busy in (0.5, 0.8, 0.9, 0.95, 0.99):
    waits = one_line(day(busy / work, work), 1)
    print(f"{busy:.0%} busy {average(waits):23.0f} ms",
          f"{slowest(waits):14.0f} ms")

print("workers, 90% busy       one line for all   a line for each")
for workers in (1, 2, 4, 16, 100):
    customers = day(0.9 * workers / work, work)
    together = average(one_line(customers, workers))
    apart = average(own_lines(customers, workers))
    print(f"{workers:7} {together:27.1f} ms {apart:14.1f} ms")

customers = day(100, work)
waits = one_line(customers, 5)
stay = average(waits) / 1000 + work
print(f"counted at random moments: {inside(customers, waits):.1f} inside")
print(f"100 a second x {stay:.4f} seconds: {100 * stay:.1f} inside")
```

### Check it

- For one worker, the average waits must be about 22 ms times 1, 4, 9, 19 and 99. The last one is too high here. At 99%, even 200,000 customers are not enough to find the average.
- With one worker, both columns of the third table must be the same. One line for all and a line for each are then the same thing.
- The last two lines must agree. `inside` knows nothing of a formula. It only counts heads.
- Break it on purpose: in `one_line`, write `starts = free_at[0]`, and `waits.append(max(0, starts - comes))`. Now a worker can save up free time, and serve customers before they come. All waits in the column for one line become 0 ms, even at 99%. So the whole waiting on this page comes from the one thing that no worker can do.
- Break it again: in `own_lines`, let the workers take turns. Write `for n, (comes, takes) in enumerate(customers):`, and `mine = n % workers`. The averages of the right column become 197, 101, 55, 21 and 11 ms. That is much better than chance, and still worse than one line. Why does it not work as well if there is an elephant among the mice? Exercise 4 shows it.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **The same average, four different days.** Rebuild the table of Step 4. One worker is 80% busy, and the average work is always 40 ms. Let the customers come like clockwork, then by chance. Let all need the same time, then 20 to 60 ms, and then let 99 of 100 need 20 ms and one 2 seconds. (0, 81, 87 and 1,988 ms)
2. **How many workers?** Write `how_many(busy, share=0.05)`. It searches for the smallest number of workers with which at most 5 in 100 customers have to wait at all. Take days with 100,000 customers, and compare the reserve with two square roots. (4 busy ones need 9, 100 need 118, and 256 need 283)
3. **A lane for the elephants.** 100 requests a second, and one in a hundred is a report that takes 4 seconds. There are 10 workers. How long do the small requests wait? Then split the workers, 5 and 5, and 6 and 4. (141 ms in one line. 12 ms with five workers of their own, and 3 ms with six. But then the reports wait for 17 seconds. The elephants come by chance, so your numbers will differ. With other dice, we got 116 to 203 ms for the first number, and 11 to 59 seconds for the last one)
4. **Whom do I ask?** There are 16 workers, and each has a line. Compare three ways to choose one: at random, in turn, and the better one of two random lines. Then do it again with the elephants of exercise 3 and 10 workers. (192, 21 and 33 ms. With elephants, the small ones wait for 3.8, 3.8 and 0.5 seconds)
5. **The polite test.** A server needs 2 ms for each request, and stands still from second 50 to second 55. Test it for 100 seconds, with a request every 5 ms. One test waits for each answer before it sends the next request. The other one sends by the clock. How many requests take longer than 100 ms? (1 of 19,001, and 1,635 of 20,000)
6. **The narrow place.** Write a function that takes the stations of Step 8 and prints how busy each one is, and what the whole thing can do at most. Then double the web workers. Then make the query take 10 ms instead of 20. (250, 250 and 400 a second)
7. **A plan.** Turn the six lines of Step 7 into a function. What does it say if each request takes 80 ms? And for a hundred times as many customers, on machines with 64 workers each? (4, 6 and 11 machines)

<details class="check" markdown="1">
<summary>Hints for exercises 2 to 6</summary>

- **Exercise 2.** You need no new simulation. `one_line` returns all waits. Count how many of them are greater than 0, begin with `busy + 1` workers, and add one until few enough are left.
- **Exercise 3.** Make the day with `day(100, 0.040)`, and then replace the work of one customer in a hundred by 4.0. For the lanes, sort the customers into two lists, and call `one_line` for each of them.
- **Exercise 4.** Take `own_lines` and change only the line that chooses `mine`. `free_at[w]` tells you when line `w` will be done.
- **Exercise 5.** A function `finished(comes, free_at)` is enough for the server. If the start falls into the five seconds, it moves to their end. The two tests differ in one thing only: what time do they count from?
- **Exercise 6.** The stay of a web worker *contains* the stay at the database. What happens to the 50 ms if the query takes 10 ms less?

</details>

<details class="check" markdown="1">
<summary>Solution 1: the same average, four different days</summary>

```python
# Goes below the program from "In code".
def like_clockwork(per_second: float, seconds: float) -> Day:
    return [(i / per_second, seconds) for i in range(200_000)]


def always_the_same(customers: Day, seconds: float) -> Day:
    return [(comes, seconds) for comes, _ in customers]


def with_big_ones(customers: Day) -> Day:
    """99 of 100 take 20 ms, one takes 2 seconds. On average still 40 ms."""
    rnd = random.Random(5)
    return [(comes, 2.0 if rnd.random() < 0.01 else 0.0202)
            for comes, _ in customers]


if __name__ == "__main__":
    by_chance = day(20, 0.040)  # 20 a second x 40 ms: one worker, 80% busy
    for name, customers in (
        ("like clockwork, always 40 ms", like_clockwork(20, 0.040)),
        ("by chance, always 40 ms", always_the_same(by_chance, 0.040)),
        ("by chance, 20 to 60 ms", by_chance),
        ("by chance, 1 in 100 takes 2 s", with_big_ones(by_chance)),
    ):
        busy = sum(takes for _, takes in customers) / customers[-1][0]
        waits = average(one_line(customers, 1))
        print(f"{name:30} {busy:4.0%} busy, wait {waits:5.0f} ms")
```

```text
like clockwork, always 40 ms    80% busy, wait     0 ms
by chance, always 40 ms         80% busy, wait    81 ms
by chance, 20 to 60 ms          80% busy, wait    87 ms
by chance, 1 in 100 takes 2 s   81% busy, wait  1988 ms
```

The four days have the same number of customers and the same amount of work. Only chance is different.

In the last line, one customer in a hundred needs 2 seconds. During these two seconds, 40 others come, and all of them have to wait for the elephant to finish. So it hurts twice: a long job is in the way for a long time, and *therefore* it is in the way of many. That is why the wait grows with the square of a job's length, and why the average length says so little.

</details>

<details class="check" markdown="1">
<summary>Solution 2: how many workers?</summary>

```python
# Goes below the program from "In code".
from math import sqrt


def have_to_wait(customers: Day, workers: int) -> float:
    """The share of the customers that does not get a worker at once."""
    waits = one_line(customers, workers)
    return sum(wait > 0 for wait in waits) / len(waits)


def how_many(busy: int, share: float = 0.05) -> int:
    """The smallest number of workers with which only this share waits."""
    customers = day(busy / 0.040, 0.040, n=100_000)
    workers = busy + 1
    while have_to_wait(customers, workers) > share:
        workers += 1
    return workers


if __name__ == "__main__":
    print("busy   needed   reserve   2 x root   how busy they are then")
    for busy in (1, 4, 16, 64, 100, 256):
        needed = how_many(busy)
        print(f"{busy:4} {needed:8} {needed - busy:9} {2 * sqrt(busy):10.0f}",
              f"{busy / needed:15.0%}")
```

```text
busy   needed   reserve   2 x root   how busy they are then
   1        4         3          2             25%
   4        9         5          4             44%
  16       24         8          8             67%
  64       79        15         16             81%
 100      118        18         20             85%
 256      283        27         32             90%
```

The more there are, the smaller the reserve is in proportion. For one busy worker you need three more. For 256 you need 27 more, which is a tenth.

Try `share=0.2`, so that one in five may have to wait. Then about one square root is enough: 7, 21, 73, 111 and 273 workers for 4, 16, 64, 100 and 256 busy ones.

</details>

<details class="check" markdown="1">
<summary>Solution 3: a lane for the elephants</summary>

```python
# Goes below the program from "In code".
def with_elephants(per_second: float) -> Day:
    """One request in 100 is a big report that takes 4 seconds."""
    rnd = random.Random(4)
    return [(comes, 4.0 if rnd.random() < 0.01 else takes)
            for comes, takes in day(per_second, 0.040)]


def show(name: str, waits: list[float]) -> None:
    print(f"{name:34} {average(waits):6.0f} ms",
          f"{slowest(waits):7.0f} ms")


if __name__ == "__main__":
    customers = with_elephants(per_second=100)
    busy = sum(takes for _, takes in customers) / customers[-1][0]
    print(f"busy on average: {busy:.1f} workers. There are 10.")
    print("                                  average wait   99 of 100")

    waits = one_line(customers, 10)
    show("one line, the small ones", [
        wait for wait, (_, takes) in zip(waits, customers) if takes < 1])

    small = [c for c in customers if c[1] < 1]
    big = [c for c in customers if c[1] >= 1]
    for lane in (5, 6):
        show(f"{lane} for the small: the small ones", one_line(small, lane))
        show(f"{10 - lane} for the big: the big ones",
             one_line(big, 10 - lane))
```

```text
busy on average: 7.9 workers. There are 10.
                                  average wait   99 of 100
one line, the small ones              141 ms    1653 ms
5 for the small: the small ones        12 ms      83 ms
5 for the big: the big ones          1235 ms    7000 ms
6 for the small: the small ones         3 ms      36 ms
4 for the big: the big ones         16606 ms   39212 ms
```

Five workers for each kind are a good choice. The mice wait for a twelfth of the time. The big reports wait for one second more. They take four seconds anyway, so hardly anybody will notice.

Six and four are too greedy. The reports keep 4 workers busy all the time (one a second, four seconds each), so exactly enough is not enough, and their line grows. Compute both lanes with the six lines from Step 7 before you cut.

A lane has a price. While there are no reports, five workers stand around and can't help. If that hurts, let the lane for the reports lend its workers to the mice, but never the other way round.

</details>

<details class="check" markdown="1">
<summary>Solution 4: whom do I ask?</summary>

```python
# Goes below the program from "In code".
from typing import Callable

Choose = Callable[[int, list[float]], int]  # (number of the customer, lines)


def choosing(customers: Day, workers: int, choose: Choose) -> list[float]:
    free_at = [0.0] * workers
    waits = []
    for n, (comes, takes) in enumerate(customers):
        mine = choose(n, free_at)
        starts = max(comes, free_at[mine])
        free_at[mine] = starts + takes
        waits.append(starts - comes)
    return waits


rnd = random.Random(2)


def at_random(n: int, free_at: list[float]) -> int:
    return rnd.randrange(len(free_at))


def in_turn(n: int, free_at: list[float]) -> int:
    return n % len(free_at)


def better_of_two(n: int, free_at: list[float]) -> int:
    a, b = rnd.sample(range(len(free_at)), 2)
    return a if free_at[a] <= free_at[b] else b


if __name__ == "__main__":
    alike = day(0.9 * 16 / 0.040, 0.040)
    big = random.Random(4)
    mixed = [(comes, 4.0 if big.random() < 0.01 else takes)
             for comes, takes in day(100, 0.040)]

    print("                 all alike   with elephants, the small ones")
    results = {f.__name__: (choosing(alike, 16, f), choosing(mixed, 10, f))
               for f in (at_random, in_turn, better_of_two)}
    results["one_line"] = one_line(alike, 16), one_line(mixed, 10)
    for name, (first, second) in results.items():
        small = [w for w, (_, takes) in zip(second, mixed) if takes < 1]
        print(f"{name:14} {average(first):8.0f} ms {average(small):12.0f} ms")
```

```text
                 all alike   with elephants, the small ones
at_random           192 ms         3763 ms
in_turn              21 ms         3808 ms
better_of_two        33 ms          479 ms
one_line              8 ms          141 ms
```

If all requests are alike, taking turns is fine, and it needs no knowledge about the servers at all. That is why it is the normal setting of many load balancers.

But as soon as there are elephants, taking turns is no better than chance. It keeps sending mice into the line behind an elephant, one after the other, because it doesn't look. Whoever looks at two lines avoids most of that. Looking at *all* lines would be even better, but then every balancer would have to know at any moment how long every line is. Two are nearly as good, and cheap.

</details>

<details class="check" markdown="1">
<summary>Solution 5: the polite test</summary>

```python
# This one stands alone.
STALL = (50.0, 55.0)  # for these 5 seconds, the server does nothing at all


def finished(comes: float, free_at: float) -> float:
    """One worker. Each request takes 2 ms."""
    starts = max(comes, free_at)
    if STALL[0] <= starts < STALL[1]:
        starts = STALL[1]
    return starts + 0.002


def polite_test() -> list[float]:
    """Sends the next request when the last answer has come."""
    now, times = 0.0, []
    while now < 100:
        done = finished(now, 0)
        times.append(done - now)
        now = max(now + 0.005, done)
    return times


def honest_test() -> list[float]:
    """Sends a request every 5 ms, whatever happens. So do customers."""
    free_at, times = 0.0, []
    for n in range(20_000):
        planned = n * 0.005
        free_at = finished(planned, free_at)
        times.append(free_at - planned)
    return times


if __name__ == "__main__":
    for test in (polite_test, honest_test):
        times = sorted(test())
        slow = sum(t > 0.1 for t in times)
        most = 1000 * times[len(times) * 99 // 100]
        print(f"{test.__name__}: {slow} of {len(times)} took longer",
              f"than 100 ms, 99 of 100 were below {most:.0f} ms")
```

```text
polite_test: 1 of 19001 took longer than 100 ms, 99 of 100 were below 2 ms
honest_test: 1635 of 20000 took longer than 100 ms, 99 of 100 were below 4405 ms
```

Both tests looked at the same server on the same day. For the polite one, the five bad seconds are a single bad request out of 19,001, so you will never see them. The customers of the honest one keep coming: a thousand of them arrive during the five seconds, and 600 more come while the line is being worked off.

If a report about speed sounds too good, ask one question: "Does your test wait for an answer before it sends the next request?"

</details>

<details class="check" markdown="1">
<summary>Solution 6: the narrow place</summary>

```python
# This one stands alone.
Stations = dict[str, tuple[float, int]]  # name: (seconds each, how many)


def check(title: str, per_second: float, stations: Stations) -> None:
    print(title)
    most = {}
    for name, (seconds, places) in stations.items():
        busy = per_second * seconds / places
        most[name] = places / seconds
        print(f"    {name:12} {busy:4.0%} busy,",
              f"at most {most[name]:4.0f} a second")
    narrow = min(most, key=lambda name: most[name])
    print(f"    so at most {most[narrow]:.0f} a second, because of: {narrow}")


if __name__ == "__main__":
    today = {"web workers": (0.050, 16), "connections": (0.020, 5),
             "payment": (0.010, 10)}
    check("today", 200, today)
    check("twice as many web workers", 200,
          today | {"web workers": (0.050, 32)})
    check("a query that takes 10 ms instead of 20", 200,
          today | {"web workers": (0.040, 16), "connections": (0.010, 5)})
```

```text
today
    web workers   62% busy, at most  320 a second
    connections   80% busy, at most  250 a second
    payment       20% busy, at most 1000 a second
    so at most 250 a second, because of: connections
twice as many web workers
    web workers   31% busy, at most  640 a second
    connections   80% busy, at most  250 a second
    payment       20% busy, at most 1000 a second
    so at most 250 a second, because of: connections
a query that takes 10 ms instead of 20
    web workers   50% busy, at most  400 a second
    connections   40% busy, at most  500 a second
    payment       20% busy, at most 1000 a second
    so at most 400 a second, because of: web workers
```

Doubling the web workers brings nothing, because they are not the bottleneck. A faster query helps twice: more queries get through the 5 connections, and since a web worker waits for the query, it is free again earlier, too. Then the web workers are the narrowest place.

Now read the last block once more. At 400 requests a second, the payment company would get 400 calls a second instead of 250. Does it know?

</details>

<details class="check" markdown="1">
<summary>Solution 7: a plan</summary>

```python
# This one stands alone.
from math import ceil, sqrt


def plan(per_day: float, seconds: float, workers_each: int) -> None:
    normal = per_day / 86_400  # a day has 86,400 seconds
    per_second = normal * 3 * 1.5  # the busiest hour, a year from now
    busy = per_second * seconds
    workers = ceil(busy + 2 * sqrt(busy))
    machines = ceil(workers / workers_each) + 1  # one may be missing
    share = normal * seconds / (machines * workers_each)
    print(f"{per_second:6.0f} a second, {busy:5.1f} busy, {workers} workers,",
          f"{machines} machines, today {share:.0%} busy")


if __name__ == "__main__":
    plan(2_600_000, seconds=0.040, workers_each=4)
    plan(2_600_000, seconds=0.080, workers_each=4)
    plan(260_000_000, seconds=0.040, workers_each=64)
```

```text
   135 a second,   5.4 busy, 11 workers, 4 machines, today 8% busy
   135 a second,  10.8 busy, 18 workers, 6 machines, today 10% busy
 13542 a second, 541.7 busy, 589 workers, 11 machines, today 17% busy
```

If each request takes twice as long, you don't need twice as many machines, because the reserve grows more slowly than the work. And with a hundred times as many customers, 11 bigger machines do it, and even on a normal day, they are twice as busy as the four small ones.

The numbers 3 and 1.5 are guesses. Replace them by what you have measured. The largest mistake in such a plan is never in the formula. It is in the first line.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
one line for all
    for each worker, remember when they are free again (at first: now)
    for each customer, in the order in which they come
        take the worker who is free first
        start = the later one of: the customer comes, the worker is free
        this customer waits: start - comes
        this worker is free again at: start + the work

how many workers do I need?
    busy    = how many come per second x how many seconds each one takes
    workers = busy + 2 x square root of busy
    and enough of them must be left if one machine is missing
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
import random
from bisect import bisect_right

Day = list[tuple[float, float]]  # for each customer: comes when, takes how long


def day(per_second: float, seconds: float, n: int = 200_000) -> Day:
    """Nobody plans when they come. On average, `per_second` do."""
    rnd = random.Random(1)
    now, customers = 0.0, []
    for _ in range(n):
        now += rnd.expovariate(per_second)
        customers.append((now, seconds * rnd.uniform(0.5, 1.5)))
    return customers


def one_line(customers: Day, workers: int) -> list[float]:
    """Everybody stands in one line. Whoever is free first takes the next."""
    free_at = [0.0] * workers  # a heap: the earliest time comes first
    waits = []
    for comes, takes in customers:
        starts = max(comes, free_at[0])
        heapq.heapreplace(free_at, starts + takes)
        waits.append(starts - comes)
    return waits


def own_lines(customers: Day, workers: int) -> list[float]:
    """Each worker has a line. A newcomer picks one without looking."""
    rnd = random.Random(2)
    free_at = [0.0] * workers
    waits = []
    for comes, takes in customers:
        mine = rnd.randrange(workers)
        starts = max(comes, free_at[mine])
        free_at[mine] = starts + takes
        waits.append(starts - comes)
    return waits


def average(times: list[float]) -> float:
    return 1000 * sum(times) / len(times)  # in milliseconds


def slowest(times: list[float]) -> float:
    """99 of 100 wait less than this."""
    return 1000 * sorted(times)[len(times) * 99 // 100]


def inside(customers: Day, waits: list[float], looks: int = 10_000) -> float:
    """Looks in at random moments and counts who is there. The average."""
    came = [comes for comes, _ in customers]
    left = sorted(comes + wait + takes
                  for (comes, takes), wait in zip(customers, waits))
    rnd, total = random.Random(3), 0
    for _ in range(looks):
        now = rnd.uniform(0, came[-1])
        total += bisect_right(came, now) - bisect_right(left, now)
    return total / looks


if __name__ == "__main__":
    work = 0.040  # a request takes 40 ms on average

    print("the shop                average wait   99 of 100 below")
    for workers in (4, 5):
        for per_second in (90, 99):
            waits = one_line(day(per_second, work), workers)
            print(f"{workers} workers, {per_second} a second",
                  f"{average(waits):9.0f} ms {slowest(waits):14.0f} ms")

    print("one worker              average wait   99 of 100 below")
    for busy in (0.5, 0.8, 0.9, 0.95, 0.99):
        waits = one_line(day(busy / work, work), 1)
        print(f"{busy:.0%} busy {average(waits):23.0f} ms",
              f"{slowest(waits):14.0f} ms")

    print("workers, 90% busy       one line for all   a line for each")
    for workers in (1, 2, 4, 16, 100):
        customers = day(0.9 * workers / work, work)
        together = average(one_line(customers, workers))
        apart = average(own_lines(customers, workers))
        print(f"{workers:7} {together:27.1f} ms {apart:14.1f} ms")

    customers = day(100, work)
    waits = one_line(customers, 5)
    stay = average(waits) / 1000 + work
    print(f"counted at random moments: {inside(customers, waits):.1f} inside")
    print(f"100 a second x {stay:.4f} seconds: {100 * stay:.1f} inside")
```

</div>
</div>

Output:

```text
the shop                average wait   99 of 100 below
4 workers, 90 a second        44 ms            249 ms
4 workers, 99 a second       637 ms           2707 ms
5 workers, 90 a second         7 ms             57 ms
5 workers, 99 a second        12 ms             83 ms
one worker              average wait   99 of 100 below
50% busy                      22 ms            151 ms
80% busy                      87 ms            470 ms
90% busy                     197 ms           1021 ms
95% busy                     427 ms           2184 ms
99% busy                    2570 ms          10862 ms
workers, 90% busy       one line for all   a line for each
      1                       197.1 ms          197.1 ms
      2                        94.2 ms          197.5 ms
      4                        43.9 ms          202.7 ms
     16                         8.5 ms          191.7 ms
    100                         0.6 ms          189.7 ms
counted at random moments: 5.2 inside
100 a second x 0.0526 seconds: 5.3 inside
```

## At work: a meter around your code

For all of this, you need two numbers from your own program: how many come per second, and how long they stay. You can measure both with one small class. Put it around anything that has a limited number of places.

```python
# This one stands alone.
import random
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from contextlib import contextmanager


class Meter:
    """Put it around a piece of work: `with meter.visit(): ...`"""

    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.inside = 0  # how many are in there right now
        self.begins = 0.0  # when those came who are inside, added up
        self.finished = 0
        self.stayed = 0.0  # the stays of those who have left, added up
        self.opened = time.monotonic()

    @contextmanager
    def visit(self):
        begins = time.monotonic()
        with self.lock:
            self.inside += 1
            self.begins += begins
        try:
            yield
        finally:  # also when the work fails
            with self.lock:
                self.inside -= 1
                self.begins -= begins
                self.finished += 1
                self.stayed += time.monotonic() - begins

    def average_inside(self) -> float:
        with self.lock:
            now = time.monotonic()
            still_there = self.inside * now - self.begins  # their stays so far
            return (self.stayed + still_there) / (now - self.opened)

    def photo(self) -> tuple[float, float, int]:
        """The counters at this moment. Two photos tell what was in between."""
        with self.lock:
            now = time.monotonic()
            still_there = self.inside * now - self.begins
            return now, self.stayed + still_there, self.finished


def shop(workers: int, per_second: float, until: float) -> tuple[float, float]:
    """Real threads. The requests come by the clock, whoever is free."""
    meter, waits, rnd = Meter(), [], random.Random(8)

    def handle(planned: float, takes: float) -> None:
        waits.append(time.monotonic() - planned)
        with meter.visit():
            time.sleep(takes)  # in real life: a query, a call to a neighbor

    planned = begins = time.monotonic()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        while planned < begins + until:
            time.sleep(max(0.0, planned - time.monotonic()))
            pool.submit(handle, planned, 0.020 * rnd.uniform(0.5, 1.5))
            planned += rnd.expovariate(per_second)
        at_work = meter.average_inside()
    return at_work, 1000 * sum(waits) / len(waits)


if __name__ == "__main__":
    # 180 a second, 20 ms each: 3.6 should be at work at any moment.
    waits = {}
    for workers in (4, 5):
        at_work, waits[workers] = shop(workers, per_second=180, until=5)
        print(f"{workers} workers, between 3 and 4 at work: {3 < at_work < 4}")
    print("a fifth worker cuts the waiting to less than a third:",
          waits[5] < waits[4] / 3)
```

```text
4 workers, between 3 and 4 at work: True
5 workers, between 3 and 4 at work: True
a fifth worker cuts the waiting to less than a third: True
```

`average_inside` is the picture with the bars. It adds up all stays, which is the ink row by row, and divides by the time that has passed. So it says how many places were taken on average. Compare that with the number of places that you have.

`still_there` is important. If a neighbor hangs, nobody leaves. A meter that counts only finished visits would say "0 places taken" on exactly the evening on which all of them are.

The two numbers from the beginning are nearly in there as well. `stayed ÷ finished` is how long they stay. `finished ÷ time` is how many *get through* per second. On a good day, that is also how many come. On a bad evening it is less: when 285 a second came to four threads of 20 ms, the meter said 197, because no more than that fit through. So count those who come at the door, before they wait, with a counter of its own.

An average since last Tuesday doesn't tell you anything about now. But don't set the counters back to 0 for that. Whoever is inside at that moment would be counted wrongly: we tried it with four visits that hang, and half a second later the meter said "64 of 4 places". Take a photo of the counters once a minute instead, and subtract the photo of the minute before.

```python
# Goes below the program from "At work: a meter around your code".
def between(before: tuple, after: tuple) -> tuple[float, float]:
    """Two photos: places taken on average, and visits finished per second."""
    seconds = after[0] - before[0]
    return (after[1] - before[1]) / seconds, (after[2] - before[2]) / seconds


if __name__ == "__main__":
    meter = Meter()

    def hangs() -> None:
        with meter.visit():
            time.sleep(1.5)  # a neighbor that doesn't answer

    threads = [threading.Thread(target=hangs) for _ in range(4)]
    for thread in threads:
        thread.start()
    time.sleep(0.5)
    first = meter.photo()
    time.sleep(0.5)
    taken, per_second = between(first, meter.photo())
    print(f"the last half second: {taken:.1f} of 4 places taken,",
          f"{per_second:.0f} finished")
    for thread in threads:
        thread.join()
```

```text
the last half second: 4.0 of 4 places taken, 0 finished
```

Nobody has finished, and still the meter sees that all four places are taken. That is the evening on which you need it.

These are real threads, and here is what they said on our machine. With 4 threads, a request waited for 38 ms on average, with 5 for 5 ms, with 6 for 2 ms, and with 8 for 0.4 ms.

### What belongs on the screen

For each pool, four numbers are enough.

- **How many places are taken, out of how many.** That tells you how close you are.
- **How long the oldest one in the line has been waiting.** That is what the customer feels.
- **How long a place is taken, for the slowest one in a hundred.** That is where you see the elephants, and a neighbor who gets slow.
- **How many were turned away.** [The next page](/distributed-systems/operations/overload/) tells why there should be any.

How busy the *processor* is comes fifth. It is the right number only for work that keeps the processor busy.

### How many database connections?

Many people think: the more, the faster. So we measured it. A PostgreSQL on a machine with 4 cores gets a query that adds up 4,000 rows.

| Connections at work at the same time | Queries per second | One query takes |
| --- | --- | --- |
| 1 | 1,200 | 0.8 ms |
| 2 | 2,100 | 0.9 ms |
| 4 | 5,900 | 0.7 ms |
| 8 | 4,800 | 1.7 ms |
| 16 | 5,800 | 2.8 ms |
| 32 | 4,900 | 6.5 ms |
| 90 | 5,100 | 17.7 ms |

From 4 on, there is nothing more to gain. The database has four hands. If ninety people talk to it at the same time, it works for each of them a little, and all of them get their answer late. Multiply the second column by the third. You get the first one, every time. That is Little's law, at work inside a database.

And it is worse than waiting outside. Whoever waits *inside* the database holds memory in the meantime, and often locks that others need. Whoever waits in your program for a connection holds nothing.

So the plan is the one from Step 7. 800 queries a second of 5 ms each keep 4 connections busy, and with two roots on top, 8 are enough. If the queries often wait for a disk, the processor is free in the meantime, and some more will help. A well-known rule of thumb for PostgreSQL is twice the number of cores, plus the number of disks.

One mistake is made in nearly every team. The pool is set *in each copy of your program*. With 20 copies and a pool of 10, the database sees up to 200 connections. PostgreSQL allows 100 if you don't change it, and turns away the rest: `too many clients already`. It likes to happen in the middle of an update, when old and new copies run side by side. So multiply first.

### Test like a customer

Before a big day, you want to know what your system can take. So you write a small program that sends requests and measures the time. The obvious way to write it is a loop: send, wait for the answer, note the time, send the next one.

This test is *too polite*. If the server stands still for five seconds, the test waits for five seconds, too. It notes one slow request. Real customers don't wait for each other. They keep coming, hundreds of them, and each one gets a slow answer.

In exercise 5, both kinds of test look at the same server. The polite one reports "99 of 100 requests were below 2 ms". The honest one says 4.4 *seconds*. (The mistake has a name, *coordinated omission*.)

So send by the clock, whether answers have come or not, and count each time from the moment at which the request *should* have been sent. You don't have to write this yourself. In `k6`, it is the [arrival-rate executor](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/open-vs-closed/), and in PostgreSQL's `pgbench`, the option `--rate`. The function `shop` above does it, too.

### Practice: read the numbers

{% include drill.html id="ds-wait-catchup" %}

{% include drill.html id="ds-wait-lanes" %}

{% include drill.html id="ds-wait-two" %}

## Pitfalls at work

The steps above end in a plan with a reserve: one machine more, "because one may be missing". This section is about the two days for which that reserve was not made: more than one is missing, and more customers come than the plan knows. Each heading is a question that somebody with experience asks of any capacity plan. Ask it of your own first. Then read what it finds.

### What else is gone when this one is gone?

**It shows itself like this.** A shop has twelve machines in three rooms, each 60% busy. One evening a room loses its power while a release is under way. The eight machines that are left can carry the work, says the plan. Within minutes the line is longer than anybody has ever seen it, and it doesn't shrink.

Line 6 of [the plan](#step-7-the-plan) counts machines that fail one at a time, each for its own reason. Many things that look like twelve are one: the room they stand in, the release that visits them, and the setting that all of them read.

```python
# This one stands alone.
def rest_is_busy(machines: int, busy: float, gone: int) -> str:
    """The work stays the same. Fewer machines carry it."""
    left = machines - gone
    if left == 0:
        return "nothing is left"
    now = machines * busy / left
    if now >= 1:
        return f"{now:4.0%} busy: the line only grows"
    return f"{now:4.0%} busy: a lost minute takes {now / (1 - now):.0f} minutes"


if __name__ == "__main__":
    print("12 machines in 3 rooms, each 60% busy. What is gone?")
    for what, gone in (
        ("one machine", 1),
        ("two machines, for a release", 2),
        ("one room", 4),
        ("one room, during a release", 5),
        ("two rooms", 8),
        ("a wrong setting, on all", 12),
    ):
        print(f"  {what:28} {rest_is_busy(12, 0.60, gone)}")
```

```text
12 machines in 3 rooms, each 60% busy. What is gone?
  one machine                   65% busy: a lost minute takes 2 minutes
  two machines, for a release   72% busy: a lost minute takes 3 minutes
  one room                      90% busy: a lost minute takes 9 minutes
  one room, during a release   103% busy: the line only grows
  two rooms                    180% busy: the line only grows
  a wrong setting, on all      nothing is left
```

One room is a third of the machines, and the rest is at 90%. That is the line of [Step 3](#step-3-how-long-does-it-take-to-make-up-for-a-lost-minute) where every lost minute costs nine. The plan would have called this evening safe. It was one machine short, the one that the release had taken out in another room.

A reserve is only a reserve if it doesn't go away together with what it stands in for. So list what your machines share, and size the reserve for the *largest* thing on that list.

| They share | So they can be gone together |
| --- | --- |
| a room, a rack, a power line, a zone of the cloud | plan for the loss of the largest one |
| a release | never on all at once, and never more at a time than the reserve |
| a setting, a certificate, a flag | bring a change to a few first, like a release |
| something that they all call | when it is slow, all of them are full. That is [Step 8](#step-8-the-one-narrow-place) |
| the same heavy request | a second copy is slow on the same row for the same reason |

With rooms, the sum is short. Two rooms have to stay below 50% each, and three below 67%, before the reserve for anything else.

**The question:** "what is the largest group of my machines that one event can take away, and what are the others busy with then?"

### More come than the plan knows. How long is the line, and when is it gone?

**It shows itself like this.** A shop is mentioned on television at 20:15. For five minutes, three times as many people come as on the busiest evening. At 20:20 the rush is over. At 20:24 the pages are still slow, and somebody asks whether a machine is broken.

Step 3 works out what a *standstill* costs. A rush above what you can answer is the same thing with other numbers. Every second, the part that is too much goes into the line. Afterward, only the part that is *free* takes it away.

```python
# This one stands alone.
CAN, USUAL = 275, 135  # the shop of Step 7: 11 workers of 40 ms each


def rush(per_second: int, minutes: int) -> str:
    line = max(0, per_second - CAN) * minutes * 60
    if line == 0:
        return "no line"
    waits = line / CAN  # the last one in the line, when the rush ends
    gone = line / (CAN - USUAL)  # afterward, only what is free shrinks it
    return (f"line {line:6,}, the last waits {waits:3.0f} s, "
            f"gone after {gone:3.0f} s")


if __name__ == "__main__":
    print("a rush of five minutes, and then the usual 135 a second:")
    for per_second in (135, 250, 300, 400, 600):
        print(f"  {per_second} a second: {rush(per_second, 5)}")
```

```text
a rush of five minutes, and then the usual 135 a second:
  135 a second: no line
  250 a second: no line
  300 a second: line  7,500, the last waits  27 s, gone after  54 s
  400 a second: line 37,500, the last waits 136 s, gone after 268 s
  600 a second: line 97,500, the last waits 355 s, gone after 696 s
```

Up to 275 a second, nothing happens at all. That is the reserve of the plan at work. At 400 a second, 125 a second are too many. After five minutes that is a line of 37,500, and whoever comes last waits for more than two minutes. When the rush is over, 140 a second are free, so the line needs another four and a half minutes. The shop was slow for nearly twice as long as the rush lasted, and nothing was broken.

Now read the middle column again. Who waits for 136 seconds for a page? Nobody. Those customers left long ago, and their requests are still in the line and will be answered for nobody. So in a real shop this evening ends worse than the sum says, unless the shop refuses what it can't serve in time. The next page, [Overload](/distributed-systems/operations/overload/), is about that.

**What to do.** Do this sum for the plan before the evening comes: what is the largest rush that somebody could cause, such as a mail to all customers, an advertisement, or a job that starts on the hour for everybody? Spread what you cause yourself. For the rest, decide what the shop gives up first: the line has a longest length, and what doesn't fit gets a quick "not now". And if a program adds machines for you, count the minutes until they are up. They come after the line has formed.

**The question:** "what is too much per second, for how many seconds, and how much is free afterward to take it away?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**What does the rule that adds and removes servers measure: work, or fullness?** Eight servers with 20 places each serve 240 pages a second. Every page asks a partner for prices, which takes 0.2 of its 0.25 seconds. A rule removes a server when the processors are below 30%. One morning the partner needs 3 seconds, and within half an hour the rule has taken away six of the eight servers, in the middle of the outage.

On a normal day, 240 × 0.25 s = 60 places are in use. With pages of 3.05 seconds, 240 × 3.05 = 732 would be needed, and the 160 that exist give 160 / 3.05 = 52 answers a second. But the servers don't work. They wait. Each one finishes 6.6 pages a second where it used to finish 30, so its processor falls from 50% to about 11%. The rule reads "nothing to do" and stops a server, every five minutes. With fewer servers, each is just as full and just as idle, so the rule never stops by itself. When the partner is quick again, two servers are left, which can compute 120 pages a second at the most, and the rule adds one every five minutes.

The processor says how much is computed. It does not say how full the servers are. So a rule of this kind looks at the places in use, or at the wait, or at the line. It removes servers slowly, and never while requests wait or fail. It can add several at once. And it has a lowest number that carries a normal day.

The opposite reflex is no better. Forty servers would hold the 732 requests, and then about 730 of them would want the partner at the same moment, which takes 200. The site would pay for 40 servers and every page would still need 3 seconds. What helps is at the call: a time limit of half a second and the page without the partner's prices, and at most 60 calls to the partner at once from the whole site.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A program adds machines when the processors have been above 80% for five minutes, and a new machine needs three minutes to start. Every Monday at nine, when everybody opens the app, it is slow for twenty minutes. By the time the new machines are up, says the team, the worst is over.</summary>

*How long is the line, and when is it gone?* Eight minutes pass before any help arrives: five of watching and three of starting. Say the app can answer 300 a second, and at nine there are 400. Then 100 a second go into the line for 480 seconds: 48,000 requests. The new machines then have to carry the 400 *and* take the line away, with whatever they add above 400. Monday at nine is not a surprise. Add the machines at ten to nine by the calendar. Keep the rule for the surprises, and make it faster: watch the length of the line and not five minutes of processor.

</details>

<details class="check" markdown="1">
<summary>Twenty servers are 45% busy on average, and the screen is green. The customers of one large company get timeouts every afternoon.</summary>

Neither question above finds this. Ask what the number on the screen is an average *of*. Here it is an average over servers. If all requests of the large company go to one server, because they are spread by customer, that one is full in the afternoon and the nineteen others are at 42%. The average hides it, as it hid the slow hundredth in the page's first steps. Show the busiest server beside the average, and the slowest hundredth for each customer. Then spread the large customer over several servers, or give it machines of its own.

</details>

<details class="check" markdown="1">
<summary>A team keeps a second data center as a reserve. It gets no customers and has never been used. On the day when the first one fails, the second takes over, and is so slow for the first half hour that most customers give up.</summary>

*What else is gone when this one is gone?* The machines of the reserve were there. What went with the first data center was everything warm: full caches, open connections, programs that had run for weeks. A reserve that never works starts cold, and all customers arrive in the same second. Send a small share of the real traffic through the reserve all the time. Then its caches are warm, and you know every day that it works. And practise the switch on a quiet afternoon, not on that day.

</details>

## Where it shows up

- **Telephones.** This is where it all began. From 1909 on, A. K. Erlang worked out for the telephone company of Copenhagen how many lines an exchange needs, so that hardly any call has to wait. Call centers still plan with his formulas.
- **Every pool.** Threads of a web server, connections to a database, requests that may be under way to one neighbor. Each has a size that somebody typed in years ago. Now you can check it.
- **Machines that come and go.** The rules that add a machine "when the others are 60% busy" are Step 3. The other 40% are not waste. They keep the waiting short until the new machine is up.
- **Work queues and logs.** "We are 40,000 records behind" is no answer. Divided by the records per second, it is: "We are three minutes behind."
- **Your own list of tasks.** There are 60 tasks on it, and you finish 3 a day. A new one waits for 20 days. To get things done sooner without working faster, begin fewer of them at the same time. Teams that limit the number of open tasks do it for this reason.

## The paper

{% include paper.html id="little-1961" %}

## Limits

- **Real customers come in waves.** The square root holds if everybody decides alone when to come. If you send a message to all of them at noon, they come together. So measure the busiest minute that you have ever had, and don't trust the root alone.
- **Little's law speaks of long averages.** While a line grows without end, what comes in doesn't go out, and there is no average to speak of.
- **The formula of Step 3 is for one worker.** For several, or for lanes, or for special rules, simulate. It is 60 lines.
- **A plan is not a test.** A real server gets slower when it is full: memory runs short, threads get in each other's way, caches go cold. Send it real traffic, more and more, and see where it bends.
- **Everything here assumes that waiting makes no extra work.** But impatient customers press the button again. Then a line feeds itself, and the sums of this page don't hold any more. That is what [Overload](/distributed-systems/operations/overload/) is about.

## Check yourself

<details class="check">
<summary>A service answers 400 requests a second. You look inside, and see about 100 at any moment. How long does one of them stay?</summary>
<p>A quarter of a second. Stay = inside ÷ per second = 100 ÷ 400. If somebody shows you a chart that says "average 30 ms" for this service, then something is not counted there. Often it is the time in the line.</p>
</details>

<details class="check">
<summary>The work fits exactly into two workers. Why does the line not stay short?</summary>
<p>It fits only on average. In some moments, fewer customers come, and a worker has nothing to do. This time is lost, because nobody can be served in advance. In other moments more come, and leave a line. To make it shorter, somebody would need free time later, and with exactly enough workers there is none.</p>
</details>

<details class="check">
<summary>Your boss wants to go from 90% busy to 95%, to save money. "It's only five percent." What do you answer?</summary>
<p>That it cuts the free part in half, from 10% to 5%. So people wait twice as long on average, and after each breakdown, it takes 19 minutes for every lost minute instead of 9. If there is money to save, faster requests, a lane for the big ones, or one shared line instead of three will do it without harm.</p>
</details>

<details class="check">
<summary>All 200 threads of the web server are busy, the processor is at 5%, and the shop is dead. What has happened, and what would 200 more threads do?</summary>
<p>The threads are waiting for somebody, a database or another service. Their places are taken all the same. 200 more threads fill up in the same way within moments, and then twice as many requests wait for the same slow neighbor. Go down the chain to the last station that is full. And don't let a request wait there for minutes: give it a timeout.</p>
</details>

<details class="check">
<summary>Three servers are 70% busy each. One of them dies. How busy are the others?</summary>
<p>All three together have 210% of work. Two machines have to carry it now, so each one is at 105%. Both are overloaded, and the line grows without end. For three servers that may lose one, each must stay well below 67%, and better below 50%.</p>
</details>

<details class="check">
<summary>You split one pool of 40 threads into four pools of 10, one for each part of your program. What gets worse, and what gets better?</summary>
<p>Worse: a request can now wait although threads are free in another pool. Four small pools need more reserve than one big one. Better: if one part gets slow, it fills up its own ten threads, and the other three go on as if nothing had happened. You pay with a little waiting on every day for a much smaller damage on a bad one. For parts that can become elephants, that is a good deal.</p>
</details>
