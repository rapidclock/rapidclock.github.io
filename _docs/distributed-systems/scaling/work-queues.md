---
title: "Work Queues"
description: Write down what has to be done, say thank you, and let somebody else do it. How a job survives the death of a worker, why it is then sometimes done twice, and what to do with a job that nobody can do.
kind: concept
level: Intermediate
time: 95 min
prereqs:
  - /distributed-systems/foundations/retries-and-idempotency/
  - /distributed-systems/scaling/the-log/
next:
  - /distributed-systems/scaling/batch-and-stream/
  - /distributed-systems/transactions/sagas/
  - /distributed-systems/operations/overload/
papers:
  - gray-1995
---

## The problem

A customer presses "Order". Your program saves the order, which takes 10 ms. Then it makes an invoice as a PDF (3 s), sends a mail (2 s), tells the warehouse (1 s), and works out new recommendations (4 s). It does all of this in one function, one line after the other, and for ten seconds the customer looks at a turning wheel.

It gets worse.

- The mail server is down for ten minutes. The function fails halfway through. The order exists, but the customer sees an error and orders again.
- On the last Friday in November, 50 orders come in each second. Each one keeps a thread of your web server busy for ten seconds, so you would need 500 threads. You have 100. Now even people who only want to look at something can't get in.
- At two o'clock, the web server is restarted with a new version. Whatever was half done is gone. Nobody knows which invoices are missing.

Go through the list again, and ask of each line: *does the customer need this before they get an answer?* They need only the first one. Everything else has to be done reliably, but one minute later is just as good.

So save the order, write down what is left to do, and say "thank you". Somebody else does the rest. What you wrote down is a **job**, and the place where the jobs wait is a **work queue**. This page is about the word *reliably*.

## Building the idea

### Step 1: Write it down, and let somebody else do it

```text
web server           jobs           workers

save the order ---> 7 6 5 4 3 ---> A  B  C
"thank you!"
```

A job is a small note: "make the invoice for order 4711". A **worker** is a program that takes the next job, does it, and takes the next one, all day long.

That changes four things.

- The customer has an answer after 10 ms.
- If the mail server is down, the mails are late. The orders are not.
- A rush makes the line longer. It does not make errors.
- You can add workers without touching the web server.

The price is one word: "done" has become "*will be* done". Say it honestly: "Your invoice is on its way." If somebody is waiting for the result, give them a place where they can look. HTTP has an answer for exactly this, `202 Accepted`, together with an address that shows how far the job is.

### Step 2: A worker dies

In the simplest queue, a worker takes a job, and with that the job is deleted from the line. Then the worker dies in the middle of the work. There was a crash, or a restart, or no memory left. Where is the job now?

Nowhere. There is no error, no entry, and nobody who knows about it. Months later, somebody asks for the invoice of order 4711.

So the queue must not give a job away. It only **lends** it.

1. A worker borrows the job for a certain time, say 60 seconds. During this time, nobody else sees it.
2. When all the work is done, the worker **confirms**. Only now is the job deleted.
3. If no confirmation comes in time, the job is visible again. The next worker takes it.

Notice what you do *not* need. Nobody checks whether the worker is alive. Nobody reports the crash. The queue only looks at the clock. It is the idea of the [lease](/distributed-systems/consensus/locks-and-leases/): a right that ends by itself does not have to be taken away from anybody. In the settings, the time is called the **visibility timeout**, and the confirmation is an *acknowledgement*, or *ack*.

### Step 3: So a job can be done twice

Look at the moment *after* the mail has gone out and *before* the worker confirms. If it dies right there, the queue hears nothing. It lends the job out again, and the customer gets a second mail. How often does the mail go out?

| The worker dies | Deleted when taken | Lent, then confirmed |
| --- | --- | --- |
| before it takes the job | once | once |
| during the work | **never** | once |
| after the work, before it confirms | once | **twice** |
| later | once | once |

You can choose between "perhaps never" and "perhaps twice". There is no third kind of queue. You know this choice from [retries](/distributed-systems/foundations/retries-and-idempotency/) and from the [log](/distributed-systems/scaling/the-log/). For nearly every job, "perhaps twice" is better, because you can do something about it. Nobody can repair what nobody knows about.

What you do about it: make the work [idempotent](/distributed-systems/foundations/retries-and-idempotency/), so that the second time does no harm.

| The job | If it is done twice | What to do |
| --- | --- | --- |
| Set the order to "paid" | no harm | nothing |
| Make the invoice for order 4711 | no harm, if it is stored under the number of the order | the second one replaces the first |
| Convert a video into a file | two workers write into the same file at the same time, and the result is a mixture of both | each try writes a file with a name of its own. When it is finished, it gets the final name in one step: `os.replace` on a disk, or the upload itself in an object storage. Whoever comes second replaces a whole file by a whole file |
| Add 100 points | 200 points | save the points and the number of the job in one transaction |
| Charge the card | an angry customer | send the number of the job along, as the key for the payment company |
| Send a mail | a second mail | write "sent" right after sending. A few people a year will get two |

### Step 4: For how long is a job lent out?

If the time is long, a crash costs a long time. With one hour, the invoice comes an hour late.

If it is too short, something worse happens. The worker is not dead. It is only slower than you thought. Its time runs out, and the job is lent to a second worker *while the first one is still at it*. Here are 200 jobs that need 2 to 6 ticks, and four workers. Nobody ever crashes.

| Lent out for | Jobs finished | Mails sent |
| --- | --- | --- |
| 8 ticks | 200 | 200 |
| 6 | 199 | 527 |
| 5 | 198 | 994 |
| 4 | 44 | 1,010 |
| 3 | 11 | 1,067 |

With 4 ticks, all workers are busy all day, and most jobs are never finished. Every job that needs longer than its loan comes back again and again, and stands in front of the others. More workers would only send more mails.

The nasty part is how it begins. For months, everything is fine. Then one day the work gets a little slower, perhaps because the database is busy. The first jobs run out of time and are done twice, and that makes the database even busier.

So lend for clearly longer than the slowest normal job takes. And if some jobs take a minute and others an hour, don't lend for an hour. Let the worker say "**still at it**" from time to time, and extend the loan each time. A slow worker keeps its job, and a dead one loses it soon (exercise 2). [At work](#still-at-it-in-the-table) shows it with a table of jobs.

One question is left. What if the slow worker comes back late and confirms, while somebody else already has the job? If the queue listened, it would delete a job in the middle of somebody's work. So every loan has a **receipt**, and only the newest receipt counts.

### Step 5: A job that nobody can do

The address of order 4711 contains a character that makes your PDF program crash. The worker fails, and the job comes back. The next worker fails, too. This job will never go away.

One such job costs a little time. But look at 20 of them at the front of the line, with four workers and 180 good jobs behind them:

```text
no limit    0 of 180 good jobs done,  0 set aside
3 tries   180 of 180 good jobs done, 20 set aside
```

Without a limit, *not one* good job gets done. The workers are busy, and all alarms that look at busy workers are quiet. A job like this is called a **poison job**. Three rules help.

1. **Count the tries.** After the third or the fifth, the job is set aside, into a line of its own. This is the **dead-letter queue**.
2. **Wait longer after each try.** When the mail server is down for ten minutes, five tries in five seconds are worth nothing. Wait longer each time, as you do with [retries](/distributed-systems/foundations/retries-and-idempotency/). And do the sum: **the pauses have to add up to more than an outage takes.** With five tries there are four pauses. 10, 20, 40 and 80 seconds add up to 150 seconds, which is far too little for ten minutes. One minute, then 2, 4 and 8 add up to 15 minutes, and that is enough. Otherwise a short outage puts thousands of healthy jobs aside (exercise 3).
3. **Tell a person.** A dead-letter queue that nobody looks at is a slow way of deleting things. Let the first entry ring an alarm. When the cause is repaired, the jobs go back into the line, but [look at them first](#these-jobs-were-set-aside-last-night-are-they-still-true).

### Step 6: The order is gone

Job 1 says "change Ann's address", and job 2 says "send Ann's parcel". Two workers take them at the same moment. Which one is first? Nobody knows. And if job 1 fails once, it even comes back *behind* job 2. With several workers, a queue promises no order, however neat the line looks.

There are three ways out. Take the first one that fits.

- **Say where to look, not what was true.** Don't write "send the parcel to 5 Harbour Street". Write "look after the parcel of order 4711". The worker reads the order in the database, finds the newest address, and does what is missing. Now it doesn't matter which job comes first. A job that comes twice finds that nothing is left to do. As an extra, the jobs stay small, and no addresses lie around in your queue.
- **One job puts in the next one.** The last thing that "pack the parcel" does is to put in "call the courier".
- **One at a time for each customer.** The queue holds back the jobs of a customer while an older one of the *same* customer is under way (exercise 5). Many queues can do that. Look for *message groups* or *keys* in the documentation. A slow job then holds up only its own customer.

And if some jobs are urgent? Don't try to sort one line. Take two lines, one of them for urgent jobs, each with workers of its own, and watch the oldest job of *each* line. Otherwise, on the first of the month, 50,000 invoices stand in front of every mail for a forgotten password.

### Step 7: How many workers?

Count the work, not the jobs. 50 orders a second, and 3 seconds for each invoice, make 150 seconds of work in every second. So 150 workers are busy without a break. With 140, the line grows for ever.

With exactly 150 it grows, too. Jobs don't come evenly, and a second in which a worker had nothing to do never comes back. You need a reserve. How big it must be, and why, is the subject of [Waiting and Capacity](/distributed-systems/operations/waiting-and-capacity/).

If the rush lasts for only ten minutes, you need far fewer. That is what a queue is good at. It carries work from a bad minute into a good one. *It can't help if every minute is bad.*

And what do you watch? Not the number of waiting jobs. 10,000 jobs that take a millisecond are gone in ten seconds, and ten videos need an hour. Watch the **age of the oldest job**. It says what the customer feels: "this is how late we are". If it grows from hour to hour, you need more workers or less work.

### Step 8: How does the job get into the line?

The order is in your database, and the queue is another system. Save the order, then put in the job. If the program dies in between, there is an order without an invoice. Do it the other way round, and there may be an invoice for an order that doesn't exist.

You have seen this gap [on the page about the log](/distributed-systems/scaling/the-log/#step-7-how-does-a-change-get-into-the-log), and the way out is the same. **Write the job into the same database, in the same transaction as the order.** Then there are both or neither.

From there, two roads lead on. A small program can read this table and hand the jobs over to the queue. That is the *outbox*. Or the workers take their jobs directly from the table, and you don't need a second system at all. For up to some hundred jobs a second, this is the simplest queue there is. You will see it in [At work](#at-work-a-table-of-jobs).

### Step 9: Queue, log, or a direct call?

| | Direct call | Work queue | Log |
| --- | --- | --- | --- |
| You say | "Tell me …" | "Do this, some time soon" | "This has happened" |
| Who acts | the one you call | *one* of the workers | *every* group of readers |
| Afterwards | nothing is left | the job is deleted | the record stays, and can be read again |
| If the other side is down | you get an error, now | the job waits | the record waits |
| Example | is this card good? | make this invoice | order 4711 was placed |

The sentence in the first line decides nearly every case. If you need the answer to go on, call. If somebody has to do something, put in a job. If you only report something, and don't want to care who listens, write it into a [log](/distributed-systems/scaling/the-log/).

## What people get wrong

- **"It is in the queue, so it is done."** It is written down, and that is all. If all workers have been dead since Tuesday, the web server still says "thank you!" to everybody. So watch the age of the oldest job.
- **"Our queue delivers exactly once."** Read closely what is promised. Usually it is: a job that was *confirmed* is not lent out again, and the same job put in twice within some minutes is stored once. The moment between the mail and the confirmation is still yours.
- **"We have a queue, so we can't be overloaded."** The line only hides it for a while. It grows for hours, and in the end every job in it comes too late. Give it a limit, and decide what happens at the limit: [say no](/distributed-systems/operations/overload/), or leave out the less important jobs.
- **"To be on the safe side, we lend for a day."** Then every crash costs a day.
- **"The job should contain everything that the worker needs."** Everything in it is a copy, and copies grow old while they wait. Put in the number, and let the worker look.
- **"Everything that is slow goes into a queue."** Whether the card is good must be known *before* you say "thank you". A queue there would only move the bad news into a mail.

## Try it yourself

{% include viz.html type="work-queue" %}

Three workers send mails. Below the line you see what became of each job.

1. A job **is deleted** when it is taken. Press **One tick** three times, and then **Crash worker A**. Where is job 1?
2. Choose **it is lent out**, and do the same. When does job 1 come back, and how did the queue find out?
3. **Reset**, and press **One tick** five times, until A has finished job 1. Crash it now, before it confirms. What does the customer get?
4. **Reset**, set the loan to 2 ticks, and press **Ten ticks** a few times. Nobody crashes. What goes wrong?
5. **Reset**, set the loan to 8 again, and put in **A broken job**. Run it for a while, and then allow only 3 tries.

<details class="check" markdown="1">
<summary>What you should see</summary>

1. Under "lost". No worker has it, and it is not in the line. The queue will never mention it again.
2. In tick 9, when its 8 ticks are over. The queue never found out. It only saw that nobody confirmed. Look at the bar of a lent job: it is green while somebody works on it, and red when nobody does.
3. Two mails.
4. Every job needs at least 3 ticks, so every loan runs out. Four jobs get through all the same. Nobody else was free to borrow them in the meantime, and so the confirmation still counts. Job 3 has no such luck. It needs 5 ticks, and by then, somebody else always has it. The three workers pass it around for ever. By tick 40, its mail has gone out 13 times, and everybody looks busy.
5. Without a limit it comes back every 8 ticks, for ever. With a limit, it is set aside after the third try, where a person can look at it.

</details>

## Build it by hand

You will build a queue that lends its jobs out, and one that gives them away. Then you let a worker die at every possible moment, lend for too short a time, and put 20 poison jobs in front of the line.

### Build 1: A job, and a queue that lends it out

```python
import random
from collections import Counter
from dataclasses import dataclass


@dataclass(eq=False)  # two jobs that look alike are still two jobs
class Job:
    name: str
    takes: int  # ticks of work
    broken: bool = False  # nobody can ever do it
    hidden_until: int = 0  # until then, nobody else sees it
    tries: int = 0


class Queue:
    """Lends jobs out. Whoever does not confirm in time loses the job to somebody else."""

    def __init__(self, loan: int, max_tries: float = float("inf")) -> None:
        self.loan, self.max_tries = loan, max_tries
        self.jobs: list[Job] = []  # not finished, the oldest first
        self.set_aside: list[Job] = []

    def put(self, job: Job) -> None:
        self.jobs.append(job)

    def take(self, now: int):
        for job in list(self.jobs):
            if job.hidden_until > now:
                continue  # somebody has it
            if job.tries >= self.max_tries:
                self.jobs.remove(job)
                self.set_aside.append(job)
                continue
            job.tries += 1
            job.hidden_until = now + self.loan
            return job, job.tries  # the number of this try is the receipt
        return None

    def confirm(self, job: Job, receipt: int) -> None:
        if job in self.jobs and job.tries == receipt:
            self.jobs.remove(job)
```

`hidden_until` is all there is to the lending. Nobody has to give a job back. When the time is over, `take` simply sees it again. And the number of the try is a perfect receipt, because it goes up with each loan. `confirm` deletes the job only for the newest one.

### Build 2: A queue that gives jobs away

```python
class DeletingQueue(Queue):
    """Deletes a job as soon as somebody takes it."""

    def take(self, now: int):
        return (self.jobs.pop(0), 0) if self.jobs else None
```

It is shorter. That is probably why so many people build this one first.

### Build 3: A worker that can die

```python
class Worker:
    def __init__(self, queue: Queue, done: Counter) -> None:
        self.queue, self.done = queue, done
        self.has = None  # the job and its receipt
        self.left = 0  # ticks of work that are left

    def tick(self, now: int) -> None:
        """In each tick, a worker takes a job, or works, or confirms."""
        if self.has is None:
            self.has = self.queue.take(now)
            if self.has:
                self.left = self.has[0].takes
            return
        job, receipt = self.has
        if self.left > 0:
            self.left -= 1
            if self.left == 0 and not job.broken:
                self.done[job.name] += 1  # now the mail is out
        else:
            if not job.broken:
                self.queue.confirm(job, receipt)
            self.has = None

    def crash(self) -> None:
        self.has = None
```

A worker does one thing in each tick: it takes a job, or works, or confirms. So we can stop it between any two of these things. After a crash it remembers nothing, just like a real program. `done` counts the mails that have gone out. It is the world outside, and a crash changes nothing there.

### Build 4: Let it die at every moment

```python
def one_crash(queue: Queue, at: int) -> int:
    """One job of 3 ticks. The first worker dies at this tick, and a second one carries on."""
    done: Counter = Counter()
    first, second = Worker(queue, done), Worker(queue, done)
    queue.put(Job("mail", takes=3))
    for now in range(40):
        (first if now < at else second).tick(now)
    return done["mail"]
```

The first worker gets the ticks before the crash, and the second one all that come after it. Since a job of 3 ticks has only a few moments, we can try them all.

### Build 5: A whole day

```python
def a_day(queue: Queue, workers: int = 4, jobs: int = 200, broken: int = 0) -> Counter:
    """Every second tick a job of 2 to 6 ticks comes in. The first ones may be broken."""
    rng, done = random.Random(1), Counter()
    crew = [Worker(queue, done) for _ in range(workers)]
    for now in range(2000):
        if now % 2 == 0 and now // 2 < jobs:
            n = now // 2
            queue.put(Job(f"job {n}", rng.randint(2, 6), broken=n < broken))
        for worker in crew:
            worker.tick(now)
    return done
```

A new job comes every second tick. The first ones may be broken, so that they stand at the front.

### Build 6: Run it

```python
print("one mail. The worker dies at tick  0 1 2 3 4 5. The mail goes out")
for name, kind in (("deleted when taken", DeletingQueue), ("lent and confirmed", Queue)):
    print(f"  {name:32}", *[one_crash(kind(8), at) for at in range(6)], " times")
print()
print("200 jobs of 2 to 6 ticks, 4 workers, and nobody crashes")
print("  lent for   finished   mails sent")
for loan in (3, 4, 5, 6, 8, 20):
    queue = Queue(loan)
    done = a_day(queue)
    print(f"  {loan:>5} ticks {200 - len(queue.jobs):>8} {done.total():>12}")
print()
print("the same, but the first 20 jobs are broken")
for name, limit in (("no limit", float("inf")), ("3 tries", 3)):
    queue = Queue(8, max_tries=limit)
    good, aside = len(a_day(queue, broken=20)), len(queue.set_aside)
    print(f"  {name:9} {good:>3} of 180 good jobs done, {aside:>2} set aside")
```

### Check it

- The two lines with the crash must differ in exactly three places in the middle, and in one behind it: never, never, never, and then twice.
- A job of 6 ticks is borrowed in one tick and confirmed 7 ticks later. So 8 ticks are the first loan that is always long enough. With 7, there are still 214 mails for 200 jobs. Try it.
- Break it on purpose: let `confirm` ignore the receipt. With a loan of 3 ticks, all 200 jobs get "finished" now, which looks like a repair. But 359 mails have gone out, and 142 jobs were deleted while somebody else was still working on them. If one of those workers dies, its job is lost.
- Break it again: put a job that comes back at the *end* of the line. In `take`, that is `self.jobs.remove(job); self.jobs.append(job)` before you lend it out. The 20 poison jobs no longer block everything. Now all 180 good jobs get done, even without a limit. Why is a limit still a good idea? (The poison jobs come back for ever, and keep the workers busy.)

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Done twice, felt once.** Lend for only 5 ticks, and let the worker look whether a job has been done already. Try two moments: when it takes the job, and in the very tick in which the mail goes out. How many mails go out now? Then think about a crash: sending a mail and noting "sent" are two steps. Try both orders, with a crash after each step. (236 and 200 mails instead of 994. One order may send two, the other one none. Only as a single step, it is always one)
2. **Still at it.** 200 jobs come, one every third tick. Every twentieth is now a video that needs 60 ticks. Add `extend` to the queue, and let the worker call it in every tick. Compare it with a loan of 8 and one of 65 ticks. (With 8 ticks, only 16 of 200 jobs get finished. With 65 all of them, but after a crash nothing happens for 60 ticks. With `extend`, all of them, and 7 ticks)
3. **The mail server is down** from tick 100 to tick 300, and five tries are allowed. How many healthy jobs are set aside if the next try comes at once? Which pauses save them all? (28 of 200. 20, 40, 80 and 160 ticks save them all)
4. **One customer fills the line.** At tick 0, one customer puts in 1,000 jobs. All others come with a single job now and then. How long does it take until such a job is finished? Let the customers take turns. (About 1,050 ticks, and then 5)
5. **In order, for each customer.** Don't lend out a job while an older one of the same customer is unfinished. How many jobs were overtaken before, with 20 customers? What does it cost if there is only one customer? (8 of 400, and then none. With a single customer, it takes 2,113 ticks instead of 800)
6. **How many workers?** In each tick, a job comes with a chance of one half. It needs 4 ticks on average, and 2 for taking and confirming. How many workers do you need by this sum? Try one fewer and some more, and look at the oldest job. (Three. With two, the line never ends. With three, the oldest job waits up to 153 ticks, with four 7)

<details class="check" markdown="1">
<summary>Hints for exercises 3 and 5</summary>

**Exercise 3.** You don't need a second line for jobs that wait. A job that must not be tried before tick 340 is simply hidden until tick 340. `hidden_until` can already do that. It is also how "remind me in three days" works.

**Exercise 5.** Go through the line from the front, and keep a set of the customers that you have met. The first job of each customer is their oldest one. If it is hidden, somebody is working on it, and all later ones of this customer have to wait.

</details>

<details class="check" markdown="1">
<summary>Solution 1: done twice, felt once</summary>

```python
# Goes below the program from "In code".
class EarlyLook(Worker):
    """Looks when it takes a job whether it has been done already."""

    def tick(self, now: int) -> None:
        was_free = self.has is None
        super().tick(now)
        if was_free and self.has and self.has[0].name in self.done:
            self.left = 0  # nothing to do, just confirm


class LateLook(Worker):
    """Looks in the tick in which the mail goes out."""

    def tick(self, now: int) -> None:
        if self.has and self.left == 1 and self.has[0].name in self.done:
            self.left = 0  # nothing to do any more, just confirm
        else:
            super().tick(now)


def two_tries(steps: list[str], dies_after: int) -> int:
    """The first try dies after so many steps. How many mails go out?"""
    mails, noted = 0, False
    for one_try in (steps[:dies_after], steps):
        if noted:
            break
        for step in one_try:
            mails += "send" in step
            noted = noted or "note" in step
    return mails


if __name__ == "__main__":
    for kind in (Worker, EarlyLook, LateLook):
        queue, done = Queue(5), Counter()
        crew, rng = [kind(queue, done) for _ in range(4)], random.Random(1)
        for now in range(2000):
            if now % 2 == 0 and now < 400:
                queue.put(Job(f"job {now // 2}", rng.randint(2, 6)))
            for worker in crew:
                worker.tick(now)
        print(f"{kind.__name__:9} {done.total()} mails for 200 jobs")
    print()
    for steps in (["send", "note"], ["note", "send"], ["send and note"]):
        mails = [two_tries(steps, n) for n in range(len(steps) + 1)]
        print(f"{', then '.join(steps):18} dies after 0, 1, ... steps:", mails)
```

```text
Worker    994 mails for 200 jobs
EarlyLook 236 mails for 200 jobs
LateLook  200 mails for 200 jobs

send, then note    dies after 0, 1, ... steps: [1, 2, 1]
note, then send    dies after 0, 1, ... steps: [1, 0, 1]
send and note      dies after 0, 1, ... steps: [1, 1]
```

Looking early is not enough. Two workers can have the same job in their hands at the same time, and when the second one took it, the first was not ready yet. That is the gap from [threads](/distributed-systems/concurrency/threads-and-races/) once more: look, then wait, then act. So look in the same step in which you act.

Then exactly 200 mails go out. But the second part shows what is left. Sending and noting are two steps, and a crash fits in between. *Send, then note* may send two mails. *Note, then send* may send none. Only if both are *one* step, it is always exactly one.

When are both one step? When the result and the note live in the same database, in one transaction: points, invoices, the state of an order. A mail is not in your database. There you choose, and for most mails "perhaps two" is better than "perhaps none". For a payment, you hand the note over to the other side: the number of the job goes along as the key, and the payment company looks.

</details>

<details class="check" markdown="1">
<summary>Solution 2: still at it</summary>

```python
# Goes below the program from "In code".
class PatientQueue(Queue):
    def extend(self, job: Job, receipt: int, now: int) -> bool:
        if job not in self.jobs or job.tries != receipt:
            return False  # too late, somebody else has it
        job.hidden_until = now + self.loan
        return True


class ActiveWorker(Worker):
    def tick(self, now: int) -> None:
        if self.has and not self.queue.extend(*self.has, now):
            self.has = None  # stop at once, this is no longer my job
        else:
            super().tick(now)


def videos(kind: type, loan: int) -> tuple[int, int]:
    """200 jobs of 2 to 6 ticks, but every twentieth is a video and needs 60."""
    queue, done, rng = PatientQueue(loan), Counter(), random.Random(1)
    crew = [kind(queue, done) for _ in range(4)]
    for now in range(3000):
        if now % 3 == 0 and now < 600:
            n = now // 3
            takes = 60 if n % 20 == 10 else rng.randint(2, 6)
            queue.put(Job(f"job {n}", takes))
        for worker in crew:
            worker.tick(now)
    return 200 - len(queue.jobs), done.total()


def pause_after_a_crash(kind: type, loan: int) -> int:
    queue, done = PatientQueue(loan), Counter()
    first, second = kind(queue, done), kind(queue, done)
    queue.put(Job("video", 60))
    for now in range(500):
        (first if now < 5 else second).tick(now)
        if second.has:
            return now - 5
    return 500


if __name__ == "__main__":
    for name, kind, loan in [
        ("lent for 8 ticks", Worker, 8),
        ("lent for 65 ticks", Worker, 65),
        ("lent for 8, 'still at it'", ActiveWorker, 8),
    ]:
        finished, results = videos(kind, loan)
        pause = pause_after_a_crash(kind, loan)
        print(f"{name:25} {finished:>3} finished, {results} mails, ", end="")
        print(f"{pause:>2} ticks idle after a crash")
```

```text
lent for 8 ticks           16 finished, 204 mails,  3 ticks idle after a crash
lent for 65 ticks         200 finished, 200 mails, 60 ticks idle after a crash
lent for 8, 'still at it' 200 finished, 200 mails,  7 ticks idle after a crash
```

A long loan is safe and slow: after a crash, the video lies around for 60 ticks. A short one is a disaster for the videos. With "still at it", both are good. The loan now has nothing to do with how long a job takes. It only says how long a worker may be silent before we give up on it.

There is a trap here. The word "still at it" must come from the work itself, for example after every tenth of the video. If a second thread says it every 10 seconds, whatever happens, then a worker that hangs for ever keeps its job for ever.

And look at the comment in `ActiveWorker`. If the answer is "too late", stop at once, and don't send the result. Somebody else is at it.

</details>

<details class="check" markdown="1">
<summary>Solution 3: the mail server is down</summary>

```python
# Goes below the program from "In code".
def outage(pause, tries: int = 5) -> tuple[int, int]:
    """From tick 100 to 300, every try fails. `pause(n)` is the time after try n."""
    queue, done, rng = Queue(8, max_tries=tries), Counter(), random.Random(1)
    crew = [Worker(queue, done) for _ in range(4)]
    for now in range(3000):
        if now % 2 == 0 and now < 400:
            queue.put(Job(f"job {now // 2}", rng.randint(2, 6)))
        for worker in crew:
            if worker.has and worker.left == 1 and 100 <= now < 300:
                job, _ = worker.has
                job.hidden_until = now + pause(job.tries)  # back, but not at once
                worker.has = None
            else:
                worker.tick(now)
    return len(done), len(queue.set_aside)


if __name__ == "__main__":
    for name, pause in [
        ("at once", lambda n: 0),
        ("always 10 ticks", lambda n: 10),
        ("10, 20, 40, 80 ticks", lambda n: 10 * 2 ** (n - 1)),
        ("20, 40, 80, 160 ticks", lambda n: 20 * 2 ** (n - 1)),
    ]:
        good, aside = outage(pause)
        print(f"next try after {name:22} {good} mails, {aside:>2} jobs set aside")
```

```text
next try after at once                172 mails, 28 jobs set aside
next try after always 10 ticks        176 mails, 24 jobs set aside
next try after 10, 20, 40, 80 ticks   189 mails, 11 jobs set aside
next try after 20, 40, 80, 160 ticks  200 mails,  0 jobs set aside
```

Nothing is wrong with any of these jobs. With quick tries, all five are used up while the mail server is down, and healthy jobs end up in the dead-letter queue. The pauses have to add up to more than an outage takes. 10 + 20 + 40 + 80 are 150 ticks, which is not enough for 200. With 20 + 40 + 80 + 160 it is.

A worker can also tell two kinds of failure apart. "The mail server doesn't answer" says nothing about the job, so it need not count as a try at all. "There is no such address" will be just as wrong tomorrow. Such a job can be set aside after the first try.

</details>

<details class="check" markdown="1">
<summary>Solution 4: taking turns</summary>

```python
# Goes below the program from "In code".
def customer(job: Job) -> str:
    return job.name.split()[0]


class FairQueue(Queue):
    """The next job is from the customer whose last turn is longest ago."""

    def __init__(self, loan: int) -> None:
        super().__init__(loan)
        self.last_turn: dict[str, int] = {}

    def take(self, now: int):
        free = [job for job in self.jobs if job.hidden_until <= now]
        if not free:
            return None
        job = min(free, key=lambda job: self.last_turn.get(customer(job), -1))
        self.last_turn[customer(job)] = now
        job.tries += 1
        job.hidden_until = now + self.loan
        return job, job.tries


def waiting(queue: Queue) -> tuple[float, int]:
    """At tick 0, one customer puts in 1,000 jobs. Others have one now and then."""
    rng, done, came, ready = random.Random(1), Counter(), {}, {}
    crew = [Worker(queue, done) for _ in range(4)]
    for now in range(3000):
        new = [f"big {n}" for n in range(1000)] if now == 0 else []
        if now % 20 == 5 and now < 1000:
            new = [f"small{now % 7} {now}"]
        for name in new:
            came[name] = now
            queue.put(Job(name, rng.randint(2, 6)))
        for worker in crew:
            worker.tick(now)
        for name in done:
            ready.setdefault(name, now)
    small = [ready[name] - came[name] for name in came if "small" in name]
    return sum(small) / len(small), max(ready[f"big {n}"] for n in range(1000))


if __name__ == "__main__":
    for name, kind in (("one line for all", Queue), ("taking turns", FairQueue)):
        small, big = waiting(kind(8))
        print(f"{name:17} small customers wait {small:>5.0f} ticks, ", end="")
        print(f"the big one is ready at {big}")
```

```text
one line for all  small customers wait  1054 ticks, the big one is ready at 1511
taking turns      small customers wait     5 ticks, the big one is ready at 1586
```

In one line, fifty small customers wait because of a big one, for a thousand ticks. When everybody takes turns, they wait for five, and the big customer hardly notices. That is why services with many customers never put all of them into one plain line. A common way to build it is one line for each customer, or two lines, one for urgent jobs and one for large amounts.

</details>

<details class="check" markdown="1">
<summary>Solution 5: one at a time for each customer</summary>

```python
# Goes below the program from "In code".
class OrderlyQueue(Queue):
    """Holds a job back while an older one of the same customer is unfinished."""

    def take(self, now: int):
        seen = set()
        for job in self.jobs:
            customer = job.name.split()[0]
            if customer in seen:
                continue
            seen.add(customer)
            if job.hidden_until <= now:
                job.tries += 1
                job.hidden_until = now + self.loan
                return job, job.tries
        return None


def overtaken(queue: Queue, customers: int) -> tuple[int, int]:
    """400 jobs. How many are done after a younger one of the same customer?"""
    rng, done = random.Random(1), Counter()
    crew, number, end = [Worker(queue, done) for _ in range(4)], Counter(), 0
    for now in range(3000):
        if now % 2 == 0 and now < 800:
            who = f"customer{rng.randrange(customers)}"
            number[who] += 1
            queue.put(Job(f"{who} {number[who]}", rng.randint(2, 6)))
        for worker in crew:
            worker.tick(now)
        end = now if queue.jobs else end
    late, newest = 0, Counter()
    for name in done:  # in the order in which they were done
        who, n = name.split()
        late += int(n) < newest[who]
        newest[who] = max(newest[who], int(n))
    return late, end


if __name__ == "__main__":
    print("             any order          one at a time")
    for customers in (100, 20, 5, 1):
        late, end = overtaken(Queue(8), customers)
        late2, end2 = overtaken(OrderlyQueue(8), customers)
        print(f"{customers:>3} customers: {late:>2} late, ready {end}   ", end="")
        print(f"{late2} late, ready {end2:>4}")
```

```text
             any order          one at a time
100 customers:  1 late, ready 802   0 late, ready  802
 20 customers:  8 late, ready 801   0 late, ready  801
  5 customers: 14 late, ready 801   0 late, ready  803
  1 customers: 61 late, ready 800   0 late, ready 2113
```

Nothing is overtaken any more, also when jobs fail and come back. With 20 customers, that costs no time at all, because there is always somebody else whose turn it is. With a single customer it takes much longer, since three of the four workers have nothing to do. So the key decides how much can be done at the same time. It is the question from [Partitioning](/distributed-systems/scaling/partitioning/) again.

</details>

<details class="check" markdown="1">
<summary>Solution 6: how many workers?</summary>

```python
# Goes below the program from "In code".
def line(workers: int, ticks: int = 4000) -> tuple[int, float]:
    """A job comes in every second tick on average. How old does the oldest one get?"""
    queue, done, rng = Queue(8), Counter(), random.Random(1)
    crew = [Worker(queue, done) for _ in range(workers)]
    came, ages = {}, []
    for now in range(ticks):
        if rng.random() < 0.5:
            came[f"job {now}"] = now
            queue.put(Job(f"job {now}", rng.randint(2, 6)))
        for worker in crew:
            worker.tick(now)
        free = [job for job in queue.jobs if job.hidden_until <= now]
        ages.append(max((now - came[job.name] for job in free), default=0))
    return max(ages), sum(ages) / ticks


if __name__ == "__main__":
    print("age of the oldest job   on average   at worst")
    for workers in (2, 3, 4, 5):
        oldest, usual = line(workers)
        print(f"{workers:>13} workers {usual:>13.1f} {oldest:>10}")
```

```text
age of the oldest job   on average   at worst
            2 workers         649.3       1367
            3 workers          60.1        153
            4 workers           0.2          7
            5 workers           0.0          2
```

The sum says three: half a job in each tick, times 4 ticks of work and 2 for taking and confirming. With two workers, the line grows as long as you let it run. With three, it works out on paper, and yet jobs wait for up to 153 ticks. Four are enough, and a fifth one brings almost nothing.

So "exactly enough" is not enough, and "a little more" is. Where this comes from is the subject of [Waiting and Capacity](/distributed-systems/operations/waiting-and-capacity/).

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
the queue
    take:      find the oldest job that is not hidden
               tried too often?   set it aside, look for the next one
               tries = tries + 1
               hide it until now + loan
               return the job, and the number of this try as receipt
    confirm:   is this the newest receipt?   delete the job
    extend:    is this the newest receipt?   hide it until now + loan

a worker, for ever
    take a job. None there?   wait a moment
    do it
    in one step: has its number been noted already?   forget the result
                 otherwise   note the number together with the result
    confirm
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from collections import Counter
from dataclasses import dataclass


@dataclass(eq=False)  # two jobs that look alike are still two jobs
class Job:
    name: str
    takes: int  # ticks of work
    broken: bool = False  # nobody can ever do it
    hidden_until: int = 0  # until then, nobody else sees it
    tries: int = 0


class Queue:
    """Lends jobs out. Whoever does not confirm in time loses the job to somebody else."""

    def __init__(self, loan: int, max_tries: float = float("inf")) -> None:
        self.loan, self.max_tries = loan, max_tries
        self.jobs: list[Job] = []  # not finished, the oldest first
        self.set_aside: list[Job] = []

    def put(self, job: Job) -> None:
        self.jobs.append(job)

    def take(self, now: int):
        for job in list(self.jobs):
            if job.hidden_until > now:
                continue  # somebody has it
            if job.tries >= self.max_tries:
                self.jobs.remove(job)
                self.set_aside.append(job)
                continue
            job.tries += 1
            job.hidden_until = now + self.loan
            return job, job.tries  # the number of this try is the receipt
        return None

    def confirm(self, job: Job, receipt: int) -> None:
        if job in self.jobs and job.tries == receipt:
            self.jobs.remove(job)


class DeletingQueue(Queue):
    """Deletes a job as soon as somebody takes it."""

    def take(self, now: int):
        return (self.jobs.pop(0), 0) if self.jobs else None


class Worker:
    def __init__(self, queue: Queue, done: Counter) -> None:
        self.queue, self.done = queue, done
        self.has = None  # the job and its receipt
        self.left = 0  # ticks of work that are left

    def tick(self, now: int) -> None:
        """In each tick, a worker takes a job, or works, or confirms."""
        if self.has is None:
            self.has = self.queue.take(now)
            if self.has:
                self.left = self.has[0].takes
            return
        job, receipt = self.has
        if self.left > 0:
            self.left -= 1
            if self.left == 0 and not job.broken:
                self.done[job.name] += 1  # now the mail is out
        else:
            if not job.broken:
                self.queue.confirm(job, receipt)
            self.has = None

    def crash(self) -> None:
        self.has = None


def one_crash(queue: Queue, at: int) -> int:
    """One job of 3 ticks. The first worker dies at this tick, and a second one carries on."""
    done: Counter = Counter()
    first, second = Worker(queue, done), Worker(queue, done)
    queue.put(Job("mail", takes=3))
    for now in range(40):
        (first if now < at else second).tick(now)
    return done["mail"]


def a_day(queue: Queue, workers: int = 4, jobs: int = 200, broken: int = 0) -> Counter:
    """Every second tick a job of 2 to 6 ticks comes in. The first ones may be broken."""
    rng, done = random.Random(1), Counter()
    crew = [Worker(queue, done) for _ in range(workers)]
    for now in range(2000):
        if now % 2 == 0 and now // 2 < jobs:
            n = now // 2
            queue.put(Job(f"job {n}", rng.randint(2, 6), broken=n < broken))
        for worker in crew:
            worker.tick(now)
    return done


if __name__ == "__main__":
    print("one mail. The worker dies at tick  0 1 2 3 4 5. The mail goes out")
    for name, kind in (("deleted when taken", DeletingQueue), ("lent and confirmed", Queue)):
        print(f"  {name:32}", *[one_crash(kind(8), at) for at in range(6)], " times")
    print()
    print("200 jobs of 2 to 6 ticks, 4 workers, and nobody crashes")
    print("  lent for   finished   mails sent")
    for loan in (3, 4, 5, 6, 8, 20):
        queue = Queue(loan)
        done = a_day(queue)
        print(f"  {loan:>5} ticks {200 - len(queue.jobs):>8} {done.total():>12}")
    print()
    print("the same, but the first 20 jobs are broken")
    for name, limit in (("no limit", float("inf")), ("3 tries", 3)):
        queue = Queue(8, max_tries=limit)
        good, aside = len(a_day(queue, broken=20)), len(queue.set_aside)
        print(f"  {name:9} {good:>3} of 180 good jobs done, {aside:>2} set aside")
```

</div>
</div>

Output:

```text
one mail. The worker dies at tick  0 1 2 3 4 5. The mail goes out
  deleted when taken               1 0 0 0 1 1  times
  lent and confirmed               1 1 1 1 2 1  times

200 jobs of 2 to 6 ticks, 4 workers, and nobody crashes
  lent for   finished   mails sent
      3 ticks       11         1067
      4 ticks       44         1010
      5 ticks      198          994
      6 ticks      199          527
      8 ticks      200          200
     20 ticks      200          200

the same, but the first 20 jobs are broken
  no limit    0 of 180 good jobs done,  0 set aside
  3 tries   180 of 180 good jobs done, 20 set aside
```

## At work: a table of jobs

You need no new system for a work queue. A table in the database that you already have is enough. This is the whole of it, with real processes. One of them gets killed in the middle of a job. And one customer has a name that the PDF program can't print.

```python
# This one stands alone.
import multiprocessing
import sqlite3
import tempfile
import time

TABLES = """
PRAGMA journal_mode = WAL;
CREATE TABLE orders (id INTEGER PRIMARY KEY, customer TEXT);
CREATE TABLE invoices (order_id INTEGER PRIMARY KEY, made_by TEXT);
CREATE TABLE jobs (
    id INTEGER PRIMARY KEY, kind TEXT, order_id INTEGER, created REAL,
    state TEXT DEFAULT 'waiting', tries INTEGER DEFAULT 0,
    not_before REAL DEFAULT 0, trouble TEXT);
"""
TAKE = """
UPDATE jobs SET tries = tries + 1, not_before = :now + :loan
WHERE id = (SELECT id FROM jobs WHERE state = 'waiting' AND not_before <= :now
            ORDER BY id LIMIT 1)
RETURNING id, order_id, tries
"""
CONFIRM = "UPDATE jobs SET state = 'done' WHERE id = ? AND tries = ?"
TRY_LATER = "UPDATE jobs SET not_before = ?, trouble = ? WHERE id = ? AND tries = ?"
SET_ASIDE = "UPDATE jobs SET state = 'set aside' WHERE id = ?"


def place_order(db: sqlite3.Connection, customer: str) -> int:
    with db:  # both lines or neither: no order without its job
        order = db.execute("INSERT INTO orders (customer) VALUES (?)", [customer]).lastrowid
        db.execute("INSERT INTO jobs (kind, order_id, created) VALUES ('invoice', ?, ?)",
                   [order, time.time()])
    return order


def make_invoice(db: sqlite3.Connection, order: int, worker: str) -> None:
    customer = db.execute("SELECT customer FROM orders WHERE id = ?", [order]).fetchone()[0]
    if not customer.isascii():
        raise ValueError("a letter that the PDF program doesn't know")
    time.sleep(0.05)
    db.execute("INSERT OR IGNORE INTO invoices VALUES (?, ?)", [order, worker])


def work(path: str, name: str, third_job) -> None:
    db = sqlite3.connect(path, timeout=10, isolation_level=None)
    finished = 0
    while db.execute("SELECT 1 FROM jobs WHERE state = 'waiting'").fetchone():
        job = db.execute(TAKE, {"now": time.time(), "loan": 1.0}).fetchall()
        if not job:
            time.sleep(0.05)  # all that is left is hidden
            continue
        number, order, tries = job[0]
        if tries > 3:
            db.execute(SET_ASIDE, [number])  # and tell a person
            continue
        if name == "A" and finished == 2:
            third_job.set()  # now, says A, and gets killed in the middle of its third job
        try:
            make_invoice(db, order, name)
            db.execute(CONFIRM, [number, tries])
            finished += 1
        except Exception as error:  # this job has failed, but the worker lives on
            pause = 0.1 * 2**tries
            db.execute(TRY_LATER, [time.time() + pause, str(error), number, tries])


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        path = f"{folder}/shop.db"
        db = sqlite3.connect(path, timeout=10)
        db.executescript(TABLES)
        for n in range(20):
            place_order(db, "Łukasz" if n == 5 else f"customer {n}")
        third_job = multiprocessing.Event()
        crew = {}
        for name in "ABC":
            crew[name] = multiprocessing.Process(target=work, args=(path, name, third_job))
        crew["A"].start()  # A begins alone, so that its third job is sure to come
        third_job.wait()
        crew["A"].kill()
        crew["B"].start()
        crew["C"].start()
        for process in crew.values():
            process.join()

        def one(question: str):
            return db.execute(question).fetchone()[0]

        print("orders:                  ", one("SELECT count(*) FROM orders"))
        print("invoices:                ", one("SELECT count(*) FROM invoices"))
        print("made by A before it died:", one("SELECT count(*) FROM invoices WHERE made_by = 'A'"))
        print("jobs that needed 2 tries:", one("SELECT count(*) FROM jobs WHERE tries = 2"))
        print("jobs still waiting:      ", one("SELECT count(*) FROM jobs WHERE state = 'waiting'"))
        for order, trouble in db.execute(
            "SELECT order_id, trouble FROM jobs WHERE state = 'set aside'"
        ):
            print(f"set aside: order {order}, {trouble}")
        db.close()
```

```text
orders:                   20
invoices:                 19
made by A before it died: 2
jobs that needed 2 tries: 1
jobs still waiting:       0
set aside: order 6, a letter that the PDF program doesn't know
```

Five places are worth a second look.

- **`place_order`** writes the order and the job in one transaction. This is the end of the question in Step 8.
- **`TAKE`** finds a free job, counts the try and hides the job, all in *one* statement. If it were a `SELECT` followed by an `UPDATE`, two workers could find the same job. You know this gap from [threads](/distributed-systems/concurrency/threads-and-races/).
- **`INSERT OR IGNORE`** makes the work repeatable. The table allows one invoice for each order. Whoever comes second changes nothing.
- **`except Exception`** keeps the worker alive when a job fails. Leave it out, and Łukasz stops the whole shop, because each worker that picks up his job dies of it. With 200 orders, A is killed as before, B and C die of his job one after the other, and after one second nobody works any more. 176 jobs were still waiting. (Without the kill of A it takes two seconds, and 135 are left.) With it, the job waits 0.2 seconds, then 0.4, then 0.8, and then it is set aside. In your program, take seconds or minutes. The column `trouble` tells the person who looks at it what went wrong.
- **`tries > 3`** stands *before* the work, not in the `except`. Some jobs don't raise an error, they kill the process, for example because they need too much memory. Then no `except` runs any more. But the try has already been counted.

A was killed with a job in its hands. Nobody told the queue. One second later, the loan was over, and B or C took the job.

The column `created` is there for the number that you should watch, the age of the oldest job. With it, that is one line: `SELECT min(created) FROM jobs WHERE state = 'waiting'`, and the clock minus that time is how late you are.

### "Still at it", in the table

The loan above is one second for every job. For a job that can take ten minutes, the worker has to say that it is still there. It is one more statement.

```python
# Goes below the program from "At work: a table of jobs".
EXTEND = """
UPDATE jobs SET not_before = ? WHERE id = ? AND tries = ? AND state = 'waiting'
"""


def still_at_it(db, number: int, tries: int, loan: float) -> bool:
    """Call it between two pieces of a long job. False: no longer yours."""
    changed = db.execute(EXTEND, [time.time() + loan, number, tries]).rowcount
    return changed == 1


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        db = sqlite3.connect(f"{folder}/shop.db", isolation_level=None)
        db.executescript(TABLES)
        place_order(db, "customer 1")

        def take() -> list:
            lend = {"now": time.time(), "loan": 0.2}
            return db.execute(TAKE, lend).fetchall()

        number, _, tries = take()[0]
        for piece in (1, 2, 3):  # 0.45 seconds of work, lent for 0.2
            time.sleep(0.15)
            mine = still_at_it(db, number, tries, loan=0.2)
            print(f"piece {piece} is done. Still mine: {mine}")
        print("can somebody else take it?", bool(take()))
        time.sleep(0.5)  # now the worker stands still for too long
        print("and now?", bool(take()))
        print("the first worker wakes up. Still mine:",
              still_at_it(db, number, tries, loan=0.2))
        db.close()
```

```text
piece 1 is done. Still mine: True
piece 2 is done. Still mine: True
piece 3 is done. Still mine: True
can somebody else take it? False
and now? True
the first worker wakes up. Still mine: False
```

`EXTEND` asks for the same `tries` as `CONFIRM` does. So it does two things at once. It moves the end of the loan, and it tells the worker whether the job is still its own. Look at the last line. The worker was away for too long, somebody else has taken the job, and the statement changes no row. A worker that sees this stops, and throws away what it has made. It must not publish a result, because the other one is now at work.

Call it from the place that does the work: after each tenth of the video, and not from a second thread that ticks whatever happens. Otherwise a worker that hangs holds its job for ever.

### The same in PostgreSQL

SQLite lets only one process write at a time. In PostgreSQL, MySQL and Oracle many workers take jobs at the same moment, and there you need two more words:

```sql
UPDATE jobs SET tries = tries + 1, not_before = now() + interval '60 seconds'
WHERE id = (
    SELECT id FROM jobs
    WHERE state = 'waiting' AND not_before <= now()
    ORDER BY id
    LIMIT 1
    FOR UPDATE SKIP LOCKED)
RETURNING id, order_id, tries;
```

`FOR UPDATE` locks the row that was found. Without the last two words, all the other workers would find the same row, and wait until it is free again. `SKIP LOCKED` tells them: if somebody is just taking this one, look at the next.

### What it is called elsewhere

| On this page | Amazon SQS | RabbitMQ | Celery (Python) |
| --- | --- | --- | --- |
| borrow | `ReceiveMessage` | a delivery | the worker gets a task |
| the loan | visibility timeout, 30 s if you say nothing | until the connection breaks, but [30 minutes at most](https://docs.aws.amazon.com/amazon-mq/latest/developer-guide/configurable-values.html) if you say nothing | depends on the queue behind it |
| confirm | `DeleteMessage`, with the receipt handle | `basic.ack` | `task_acks_late = True`, see below |
| still at it | `ChangeMessageVisibility` | doesn't exist. For longer jobs, raise `consumer_timeout` | doesn't exist |
| set aside | a redrive policy | a delivery limit and a dead-letter exchange | `max_retries`, then your own code |

Look closely at the last column. Celery, the best-known tool for Python, [confirms a job just *before* it begins](https://docs.celeryq.dev/en/stable/glossary.html), unless you set `task_acks_late`. With the normal settings, a crash loses the job. That is Step 2, in a tool that thousands of teams use. It is not a mistake of its authors. They can't know whether your jobs may be done twice. You do.

And there is a second switch. If the *process* of a job gets killed, for example because the machine has no memory left, Celery [confirms the job even with `task_acks_late`](https://docs.celeryq.dev/en/stable/userguide/tasks.html), so that a job that eats all the memory doesn't come back for ever. If you want such jobs back, set `task_reject_on_worker_lost` as well, and count the tries.

### Practice: a line, or something else?

{% include drill.html id="ds-queue-what" %}

{% include drill.html id="ds-queue-twice" %}

{% include drill.html id="ds-queue-busy" %}

{% include drill.html id="ds-queue-order" %}

## Carry it through: small pictures get a line

This is practice in [carrying a repair through](/distributed-systems/foundations/carrying-it-through/). The repair comes from this page. The work is in the three looks.

> A photo site. When somebody uploads a picture, the web server makes the three small versions itself, before it answers. That takes 6 seconds. If the server is restarted in those seconds, the picture stays without small versions for ever, and 40,000 pictures are like that by now. On a normal day there is one upload in three seconds. Between eight and ten in the evening there are two a second. The repair is decided: an upload only writes a job, and four workers make the small pictures, with the table of jobs from [above](#at-work-a-table-of-jobs).

Write down what each of the three looks finds. This case has three sums, and two of them change the plan. Then open the boxes.

<details class="check" markdown="1">
<summary>What is here already?</summary>

**What is already wrong?** 40,000 pictures without small versions. *Find them:* pictures that have no row in the table of small versions. Keep that question, because it becomes the nightly watch: "pictures older than an hour without small versions" must be zero. *Repair them:* a job for each. Nothing has to be marked here, because no record says anything false.

Now do the sum before you write 40,000 jobs. They take 40,000 × 6 seconds of work. Four workers do that in 60,000 seconds, which is almost 17 hours. If the old pictures stand in the same line as the new ones, everybody who uploads in those 17 hours waits behind them. So the old ones get a line of their own, and a worker takes from it only when the first line is empty.

**What can't I change?** The app on the phones. It shows the small version right after the upload has answered. Until today the small version was there at that moment. From tomorrow it comes a few seconds later, and the app shows a broken picture. The server has to carry the old apps: as long as a small version is missing, its address answers with the large picture, and the phone makes it small.

**Work that is on its way.** A job can wait in the line for hours. If the next release changes what a job looks like, the new workers will still find old jobs. A worker must always be able to read last week's jobs.

</details>

<details class="check" markdown="1">
<summary>How do I get there?</summary>

There are two programs here, the workers and the web servers. Write down both orders.

*Web servers first.* Jobs are written and nobody takes them. Pictures are uploaded, and no small versions appear until the workers come.

*Workers first.* They find an empty line, and wait. Nothing changes for anybody.

So **those who do the new work come before those who hand it out.** Then the web servers follow, one after the other. In between, an old server makes the small pictures itself, a new one writes a job, and both are fine.

One thing has to be there before all of that: the answer for a missing small version, from the first box. An old app asks for the small picture right after its upload, and that request can land on *any* web server, not only on the one that took the upload. If that one doesn't know the new answer yet, the app shows a broken picture. So the order has three steps.

| Step | The way back |
| --- | --- |
| 1. all web servers answer with the large picture where a small one is missing | none needed. It changes nothing as long as every small version is there |
| 2. the four workers | stop them. The line is empty |
| 3. the web servers write jobs, one server after the other | see below |

**The way back.** The web servers go back to making small pictures themselves. But the line isn't empty at that moment. So the workers stay until it is. Going back means: first nobody writes jobs any more, then the line runs empty, and only then do the workers go.

</details>

<details class="check" markdown="1">
<summary>What happens to it at work?</summary>

**Attack it.** *Twice:* a job that is done twice writes the same three files under the same names, and that is harmless. Check it for each kind of job that joins this line later. *Pull the plug* between saving the picture and writing the job. Then there is a picture that no job knows. So both are written in one transaction, as in [Step 8](#step-8-how-does-the-job-get-into-the-line), and the nightly watch finds what slips through. *Asleep:* a panorama needs 90 seconds, and a job is lent out for 30. Three workers make it at the same time, and it is never finished. That is the table in [Step 4](#step-4-for-how-long-is-a-job-lent-out). And one broken file that crashes the picture library is the poison job of Step 5.

**What does it lean on?** "The workers are running." Until today, a broken picture library made uploads fail, and everybody saw it within a minute. From tomorrow the uploads succeed, the line grows, and nothing looks wrong. The repair has turned a loud failure into a silent one. So it needs an alarm that it didn't need before: the age of the oldest job that is waiting.

**Which number decides?** Workers needed = jobs a second × seconds for each job.

- On a normal day: a third of a job a second × 6 seconds = 2 workers. Four are plenty.
- In the evening: 2 × 6 = 12 workers. Four of them finish two jobs in three seconds, and six come in during that time. From eight to ten the line grows by 9,600 jobs. After ten, the four workers gain one job on the line every three seconds, so it is empty eight hours later, at six in the morning.
- But nobody who uploads asks when the line is empty. They ask: *when is my picture ready?* That is another sum: jobs ahead of me ÷ jobs that the workers finish. Four workers finish 2,400 jobs an hour. Whoever uploads at nine finds 4,800 ahead and sees small pictures at eleven. The worst moment is just before ten: 9,600 ahead, so four hours, until two in the morning. "Empty at six" and "four hours at the worst" are two different numbers, and the plan needs both.

So "four workers" was a number that nobody had worked out. The plan needs 12 workers in the evening and a few to spare, or the web servers go on making the small pictures themselves whenever the line is long.

</details>

## Pitfalls at work

The steps above bring a job to a worker, and back into the line when the worker fails. This section is about what the *job* has become by then: older than its reason, or half done. Each heading is a question that somebody with experience asks of any line of jobs. Ask it of your own first. Then read what it finds.

### These jobs were set aside last night. Are they still true?

**It shows itself like this.** The payment company was down for ten minutes at two in the morning. At nine, somebody finds 3,000 jobs in the dead-letter queue, sees that the payment company is back, and puts them into the line again. By ten, support has a customer who was charged for an order that she cancelled at half past seven, and another whose address is the old one again.

[Step 5](#step-5-a-job-that-nobody-can-do) ends with "the jobs go back into the line". A job is a note from the past. It says what somebody wanted at ten past two. Seven hours later, the world has gone on.

```python
# This one stands alone.
from dataclasses import dataclass


@dataclass
class Job:
    kind: str
    about: str  # which order or which customer
    written: int  # minutes after midnight
    good_for: int = 10**6  # minutes. After that, nobody wants it any more


NOW = 9 * 60  # it is 09:00. The outage was at 02:10
STATE = {"order 11": "open", "order 12": "cancelled", "order 16": "open"}
CHANGED = {"customer 7": 8 * 60}  # this row was last changed at 08:00
PILE = [
    Job("charge", "order 11", 130),
    Job("charge", "order 12", 130),
    Job("sign-in code", "customer 3", 131, good_for=10),
    Job("new address", "customer 7", 132),
    Job("invoice", "order 16", 133),
]


def reason_to_drop(job: Job) -> str | None:
    if NOW - job.written > job.good_for:
        return f"{NOW - job.written} minutes old, good for {job.good_for}"
    if STATE.get(job.about) == "cancelled":
        return "cancelled in the meantime"
    if CHANGED.get(job.about, 0) > job.written:
        return "the row is newer than the job"
    return None


if __name__ == "__main__":
    for look_first in (False, True):
        print("look first:" if look_first else "as the notes say:")
        for job in PILE:
            why = reason_to_drop(job) if look_first else None
            what = f"dropped, {why}" if why else "done"
            print(f"  {job.kind:12} {job.about:11} {what}")
```

```text
as the notes say:
  charge       order 11    done
  charge       order 12    done
  sign-in code customer 3  done
  new address  customer 7  done
  invoice      order 16    done
look first:
  charge       order 11    done
  charge       order 12    dropped, cancelled in the meantime
  sign-in code customer 3  dropped, 409 minutes old, good for 10
  new address  customer 7  dropped, the row is newer than the job
  invoice      order 16    done
```

Three of the five notes were no longer true. No retry setting and no key helps here, because each job is done exactly once. It is just done too late. So the worker has to ask three things of the present before it acts on the past.

| Ask | How the worker can tell |
| --- | --- |
| Is it still wanted? | The job reads the state of its order *now*. "Cancelled" ends it |
| Is it too old to be worth anything? | Each kind of job has a time that it is good for. A sign-in code is good for ten minutes, an invoice for a year |
| Has something newer passed it? | The row has a time or a version. A job that is older than the row doesn't write |

The best place for these checks is the worker itself and not the person at nine o'clock. A job that waits for an hour in a full line needs them as much as one from the pile.

**What to do**, when you stand in front of the pile.

1. **Is the cause gone?** Put ten jobs back and watch them. If you put back all of them and the cause is still there, they use up their tries once more.
2. **Count the tries from zero.** A job that comes back with four tries on its counter is set aside again by the first worker that takes it.
3. **Go slowly.** 3,000 jobs at once stand in front of everything that customers do now. And the service that has just come back gets the whole night in one minute.
4. **Don't take the pile for the list of what is missing.** It holds what the queue knows. Requests that failed before a job was written are not in it. Ask the data: "orders older than an hour without an invoice" finds them all, whatever the reason.

**The question:** "if this job runs a day late, what does it do, and who would want that?"

### How much of this job is done when it fails in the middle?

**It shows itself like this.** The newsletter goes out as one job, "send issue 41 to all subscribers". On Tuesday some readers get it three times, and most get nothing. The job is in the dead-letter queue with the note "no @ in the address".

[Step 3](#step-3-so-a-job-can-be-done-twice) made the work safe to repeat. That was said of a job that does one thing. This job does 80,000 things, and "try again" means all of them.

```python
# This one stands alone.
from collections import Counter

BAD = "customer 7"  # an address that makes the mail program raise an error


def send(to: str, sent: Counter) -> None:
    if to == BAD:
        raise ValueError("no @ in the address")
    sent[to] += 1


def one_big_job(people: list[str], tries: int) -> Counter:
    sent: Counter = Counter()
    for _ in range(tries):
        try:
            for person in people:  # from the start, each time
                send(person, sent)
            break
        except ValueError:
            pass  # the queue lends the job out again
    return sent


def one_job_each(people: list[str], tries: int) -> Counter:
    sent: Counter = Counter()
    for person in people:  # each person is a job of their own
        for _ in range(tries):
            try:
                send(person, sent)
                break
            except ValueError:
                pass
    return sent


if __name__ == "__main__":
    people = [f"customer {n}" for n in range(1, 11)]
    print("mails to customer   1 2 3 4 5 6 7 8 9 10")
    for plan in (one_big_job, one_job_each):
        sent = plan(people, tries=3)
        print(f"{plan.__name__:19}", " ".join(str(sent[p]) for p in people))
```

```text
mails to customer   1 2 3 4 5 6 7 8 9 10
one_big_job         3 3 3 3 3 3 0 0 0 0
one_job_each        1 1 1 1 1 1 0 1 1 1
```

The big job was tried three times, and each time it began at the top. Six people got three mails. The three people behind the bad address got none, and they never will, because the job is set aside as a whole. With a job for each person, the bad address is a problem of one job. It is set aside alone, with its reason, and nobody else notices.

**What to do.** There are two shapes, and both are in use.

- **One job for each part.** The big job only writes the small ones, and it writes them so that a second run adds nothing: a table of jobs with a unique rule on (issue, subscriber) is enough. Now each part has its own tries and its own place in the pile.
- **One job that notes where it is.** When the parts belong together, such as the rows of one export file, the job writes "done up to row 40,000" after each piece, in the same step as the piece where that is possible. A second run reads the note and goes on from there.

Then the question of the person on call, "can I just run it again?", has the answer yes. If you can't give that answer for a job, the job is not finished.

**The question:** "if this job dies at any line, what has it already done, and what does the next try do with that?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**How many jobs does one worker hold in its hand?** Ten workers make small pictures, about a second each. To save trips to the queue, each worker takes 20 jobs at once. One morning a film of twelve minutes is among them, and 19 customers wait for twelve minutes for their pictures, while nine workers are idle.

The 19 pictures are not in the line, where a free worker could take them. They are in the hand of the worker that is busy with the film. More workers change nothing. And it gets worse when the loan of ten minutes runs out: all 20 jobs go back, a free worker takes all 20, and begins with the film. The film and the 19 pictures are made twice.

Count what taking 20 at once saves. One trip for each job costs 5 ms, and one trip for 20 costs 0.25 ms for each. For jobs of one second that is half a percent. For jobs of 2 ms it is 7 ms against 2.25 ms, three times as fast. So taking many at once is right for many very short jobs of about the same length, and wrong everywhere else. For the pictures: one at a time.

The film needs two more things. It takes longer than the loan, so its worker has to say "still at it" every minute, or films get a line of their own with a longer loan. And ten films at once would keep all ten workers busy for twelve minutes. So films also get workers of their own, three of the ten, and somebody accepts that ten films then take about 48 minutes.

**One worker fails within a moment. How many of the jobs does it get?** Ten workers read letters, ten seconds for each. A letter that has failed three times is set aside as hopeless. One morning the screen looks better than ever: the line is gone, a run takes 4.3 seconds on average, and the processors are at 72% where they were at 93%. In fact, more than one letter in five is being thrown out.

One of the ten workers is broken, with a full disk, and fails on every letter within a tenth of a second. A healthy worker is busy for ten seconds with each letter. The broken one is free again at once, so whenever a letter arrives, the broken one is nearly always among the free ones. A failed letter goes back into the line, where the broken one is again the first to have time.

```python
# This one stands alone.
import random

BROKEN = 7  # this worker fails on every letter, within a tenth of a second


def hour(stop_after: int | None) -> str:
    rnd = random.Random(1)
    line: list[int] = []  # for each waiting letter: how often it has failed
    busy: dict[int, tuple[int, int]] = {}  # worker: (free again at, fails)
    came = read = aside = runs = broken_runs = in_a_row = 0
    for tick in range(36_000):  # an hour in steps of 0.1 s
        if rnd.random() < 56 / 600:  # 56 letters a minute
            line.append(0)
            came += 1
        for worker in [w for w in busy if busy[w][0] <= tick]:
            fails = busy.pop(worker)[1]
            runs += 1
            if worker != BROKEN:
                read += 1
            else:
                broken_runs += 1
                in_a_row += 1
                if fails == 2:
                    aside += 1  # failed three times: "hopeless"
                else:
                    line.append(fails + 1)
        stopped = stop_after is not None and in_a_row >= stop_after
        free = [w for w in range(10) if w not in busy]
        free = [w for w in free if not (w == BROKEN and stopped)]
        rnd.shuffle(free)
        for worker in free[: len(line)]:
            needs = 1 if worker == BROKEN else 100
            busy[worker] = (tick + needs, line.pop(0))
    share = broken_runs / runs
    return (f"{came} came, {read} read, {aside} set aside, "
            f"{share:.0%} of all runs failed")


if __name__ == "__main__":
    print("now: ", hour(None))
    print("rule:", hour(5))  # a worker stops after 5 failures in a row
```

```text
now:  3386 came, 2576 read, 801 set aside, 57% of all runs failed
rule: 3419 came, 3227 read, 0 set aside, 0% of all runs failed
```

A tenth of the workers takes more than half of the runs and spoils nearly a quarter of the letters, each of which was healthy. The second line is the same hour with one rule: a worker that fails five times in a row stops taking letters and calls for help.

Three things follow. A letter is "hopeless" only after it has failed on *different* workers. The screen counts read letters and failures apart, with the failures by worker, and there is an alarm on the number that is set aside. And when all workers begin to fail, the cause is something that they share, such as a new version. Then they must not go through the line and set everything aside. They stop, leave the letters where they are without counting failures, call a person, and try a single letter now and then.

The letters are not lost. They are in the table of those set aside, with the reason. Put back the ones that failed only because of the broken worker, with their count at zero, after that worker is out, and little by little: nine workers read 54 letters a minute while 56 arrive, so the line is growing again, and that is the honest number.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>The company that sends text messages was down for an hour in the evening. In the morning an operator put 20,000 set-aside jobs back. Customers got sign-in codes from last night, and the company blocked the account for sending too fast.</summary>

*Are they still true?* A sign-in code is good for ten minutes. Nobody wants one twelve hours later, and it frightens people who didn't ask for one just now. Give each kind of job the time that it is good for, and let the worker drop what is older, with a count that somebody sees. The block is the other half: 20,000 jobs at once are a rush that you made yourself. Put them back at a rate that the other side has agreed to, behind the jobs of today.

</details>

<details class="check" markdown="1">
<summary>The job "close the month" works out 3,000 invoices, charges each customer, and mails each invoice. It stopped at customer 1,811 with a timeout. It is four in the morning, and the person on call asks whether it can simply be started again.</summary>

*How much is done when it fails in the middle?* Find out what a second run does with the first 1,810. If an invoice has a unique rule on (customer, month), if each charge goes out with that pair as its key, and if a table knows which mails have left, the second run passes over all of them and goes on at 1,811. Then the answer is yes. If one of the three is missing, that part happens twice, and for the charge that is not acceptable. Then run only the customers who have no invoice yet, and build the three guards before next month.

</details>

<details class="check" markdown="1">
<summary>To clear a backlog of 2 million jobs, a team went from 4 workers to 40. The backlog shrank nicely. The pages of the shop took ten seconds, and orders were lost.</summary>

Neither question above finds this one. A third does: *what do the workers lean on that others need too?* Here it is the database. Say it carries 2,000 queries a second, and the pages need 1,200. A worker at full speed asks 50 a second. Four workers ask 200, and nobody notices. Forty ask 2,000, and the pages wait behind them. The room that is left is 800, which is 16 workers, and 10 if you keep a reserve. With five queries a job, ten workers clear 100 jobs a second, and 2 million jobs in five and a half hours. The backlog could wait that long. The customers could not. Count the workers by what the shared thing can carry, not by how many jobs are waiting.

</details>

## Where it shows up

- **Amazon SQS** is this page as a service. It lends a message for [30 seconds, unless you ask for something else, and for 12 hours at most](https://docs.aws.amazon.com/AWSSimpleQueueService/latest/SQSDeveloperGuide/sqs-visibility-timeout.html). It was one of the first services of Amazon's cloud.
- **Slack** does nearly everything behind a message by jobs: notifications, previews of links, bills. Once, the database got slow, so the workers got slow, and the jobs piled up until the memory of the queue was full. Now no job could be put in. And because taking one out needed a little memory as well, the queue stayed stuck after the database had recovered. People had to free it by hand. [Slack's report](https://slack.engineering/scaling-slacks-job-queue/) tells what they built then. Give your line a limit, and make sure that it can be emptied when it is full.
- **Kafka** is a log, and has learned to be a queue. Since version 4.2, [share groups](/distributed-systems/scaling/the-log/) lend out single records and count the tries.
- **Printers.** You press "print", and go on working. The word *spooling* is from the 1960s, and it means this page.

## The paper

{% include paper.html id="gray-1995" %}

## Limits

- **Nobody gets an answer.** A queue is for work where "later" is good enough.
- **Errors show up elsewhere.** The web server says "thank you", and ten minutes later a worker fails on another machine. Write the number of the order into every line of every log, or you will never put the two together.
- **It makes no capacity.** A rush is spread over the following hour. A lack of workers stays a lack of workers.
- **Twice stays possible**, whatever the brochure says. The work itself has to bear it.
- **A table of jobs has limits, too.** Each job is written three times: put in, lent out, confirmed. With thousands of jobs a second, that load belongs on a system of its own. And delete the finished jobs now and then, or the table gets slow.

## Check yourself

<details class="check">
<summary>A worker takes a job, and its machine loses power. Which line of the queue's program notices that?</summary>
<p>None. The queue doesn't know that workers exist. It only knows that this job is hidden until a certain time. When the time is over and nobody has confirmed, the job is visible again, and the next worker who asks gets it.</p>
</details>

<details class="check">
<summary>Your boss asks for a queue in which nothing is ever lost and nothing is ever done twice. What do you answer?</summary>
<p>The queue alone can't do that. Between the work and the confirmation there is always a moment in which the worker can die. Then the queue has to decide: lend it out again, and it may be done twice, or don't, and it may never be done. But the two of us can do it: a queue that lends again, and work for which twice does no harm, because each result is saved together with the number of its job.</p>
</details>

<details class="check">
<summary>All workers are at 100%, the line grows, and customers get the same mail up to six times. Nobody has crashed. What is going on, and why would more workers not help?</summary>
<p>The loan is shorter than the work. Each job comes back while somebody is still working on it, so several workers do the same job, and few confirmations count. More workers do the same jobs even more often. Lend for longer, or let the workers extend the loan while they work.</p>
</details>

<details class="check">
<summary>For ten minutes, the payment company answers nothing. In the morning there are 3,000 jobs in the dead-letter queue. What was wrong with the settings, and what do you do now?</summary>
<p>The tries came too fast one after the other. Five tries within a few seconds are over long before an outage of ten minutes is. The pauses should grow, so that the last try comes after an hour or so. Now: check that the payment company is back, and put the 3,000 jobs back into the line, slowly. If they carry the number of the job as a key, nobody is charged twice.</p>
</details>

<details class="check">
<summary>The line holds 40,000 jobs. Is that bad?</summary>
<p>You can't tell from this number. If a job takes a millisecond and there are ten workers, it is four seconds of work. If it takes a minute, it is nearly three days. Ask how old the oldest job is, and whether it is getting older.</p>
</details>

<details class="check">
<summary>A program saves an order, and then puts a job into a queue on another machine. Once a week, an invoice is missing. Where does it get lost, and what is the smallest repair?</summary>
<p>Between the two lines. The program dies or the queue doesn't answer, after the order has been saved. The smallest repair: write the job into a table of the same database, in the same transaction as the order. A small program hands the jobs over to the queue, again and again until the queue says yes. Then an invoice may be made twice, so it must be stored under the number of the order.</p>
</details>

<details class="check">
<summary>Is this a job, a record in a log, or a direct call? (a) "The temperature in hall 3 was 71 degrees at 10:04." (b) "Is there a free table at eight?" (c) "Delete all data of customer 88."</summary>
<p>(a) A record in a log. It says what has happened, and several programs may want it: the alarm, the statistics, one that nobody has written yet. (b) A direct call, because the person is waiting for the answer. (c) A job. One worker does it, it may take a while, and twice does no harm. But somebody should check that it was done, and tell the customer.</p>
</details>
