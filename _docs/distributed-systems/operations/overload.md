---
title: Overload, Retry Storms and Metastable Failures
description: A rush of five seconds, and an hour later the shop is still down, although nothing is broken. How impatient customers keep a system down, how you get out of it, and which protections you build first.
kind: concept
level: Intermediate
time: 100 min
as_of: 2026-12
prereqs:
  - /distributed-systems/foundations/retries-and-idempotency/
  - /distributed-systems/operations/waiting-and-capacity/
next:
  - /distributed-systems/operations/changing-a-running-system/
  - /distributed-systems/operations/testing/
  - /distributed-systems/frontier/state-of-the-field/
papers:
  - bronson-2021
  - huang-2022
  - dean-2013
---

## The problem

Your shop can answer 100 requests a second. On a normal evening, 80 come in. At eight o'clock, somebody famous posts a link to it. For five seconds, 400 requests a second come in. Then it is over, and there are 80 again, as on every other evening.

From [Waiting and Capacity](/distributed-systems/operations/waiting-and-capacity/), you know what to expect. The rush has left 1,500 requests in the line. In every second, 20 places are free for them. So after 75 seconds, all should be well again.

An hour later, not one customer has had an answer. 80 requests a second come in, and the shop could answer 100. The processor is at 100%. There is no bug, no broken machine and no attacker. You restart the server. For three seconds, everything works. Then the shop is down again.

This happens to the best. For [a study from 2022](#the-papers), researchers read the public reports about large outages. They found 22 of exactly this kind, at 11 organizations. Of 15 major outages of Amazon's cloud in ten years, at least 4 were like this.

What keeps such a shop down? How do you get it back? And what do you build, so that it never happens to you?

## Building the idea

### Step 1: Too late is as good as never

The server takes the oldest request first. There are 1,500 in the line, so whoever comes now has their turn in 15 seconds.

Nobody waits for 15 seconds. After 3, the program at the other end gives up. It has a *timeout*. But nobody tells the server. Twelve seconds later, it takes this request out of the line, does all the work, and sends the answer to somebody who left long ago.

```text
in --> waits gone gone gone --> server
                                at 100%
```

So there are two different questions. How much does the server *do*? 100 answers a second. How much of that is of use to anybody? Nothing. The second number is called **goodput**. A server can be at 100% and have a goodput of zero.

When does this begin? When the line gets longer than what the server can do while its customers are patient.

```text
longest useful line
    = answers per second x patience
    = 100 x 3 = 300
```

Whoever stands behind number 300 has already lost when they join the line. Remember this number. You will need it twice.

### Step 2: Whoever gets no answer asks again

If it ended there, all would be well after 75 seconds. But somebody who gets no answer tries once more. They press the button again, or a program does it for them. You have built in such [retries](/distributed-systems/foundations/retries-and-idempotency/) yourself. Three attempts are usual.

So each customer now sends three requests instead of one. That makes 240 a second, and the server can answer 100. The line doesn't get shorter. It *grows*, by 140 a second. So nobody gets an answer in time, and so everybody asks again.

```text
the line is too long --> no answer
        ^                    |
        |                    v
  more requests  <--  all ask again
```

This is the whole mechanism, and the flood is called a **retry storm**. Look at what is missing in this circle: the rush. It was needed only to start it. From then on, the circle feeds on perfectly normal customers.

### Step 3: Two valleys

At the same 80 customers a second, the shop has two states, and it can stay in both of them for ever.

- **Healthy.** 80 customers send 80 requests. All of them get an answer, so nobody has a reason to ask again.
- **Down.** 80 customers send 240 requests. Nobody gets an answer in time, so everybody asks again.

Think of a ball in a landscape with two valleys.

```text
\               __              /
 \             /  \            /
  \    o      /    \          /
   \_________/      \________/
     healthy           down
   80 requests     240 requests
```

A small push, and the ball rolls back. That happens many times a day, and you never notice. But a big push takes it over the hill. Now it lies in the other valley, and stays there, although nobody is pushing any more. An outage that holds itself up in this way is called a **metastable failure**.

It hardly matters who pushed. A rush, a slow disk, an empty cache, a new version. After an outage, people look for the push, find it, and repair it. The next time, it is another one. *The second valley is what you have to get rid of.*

So when is there a second valley? Suppose that only 30 customers a second come. Then even in the worst case, with three attempts each, there are 90 requests. The server can do that. The line shrinks, and everything gets well by itself. The border is at 100 ÷ 3.

```text
new requests a second

0 ---- 33 -------------- 100 --->
 always    two valleys:      too
 comes     fine, until       much
 back      somebody pushes
```

So a server that is 80% busy is not safe. It just hasn't been pushed yet. And with every additional attempt, the safe part gets smaller. With 6 attempts, it ends at 17.

How high is the hill? In the program on this page, the shop goes down for ever after *one single second* with 400 requests.

### Step 4: A line with a limit

The first protection is the number from Step 1. Behind place 300, nobody has a chance. So don't let anybody stand there. Give the line a limit, and if it is full, say **no** at once. This is called **load shedding**.

That sounds unfriendly. But whoever stands behind place 300 gets no answer anyway. With a quick no, they know it after a millisecond and not after 3 seconds, and the server wastes no work on them. The 300 in front get their answer. Without a limit, *nobody* does.

The border is real. With a limit of 300, the shop in our program survives the rush. With 350, it is down for ever. In practice, stay far below, because the work and the way back take time, too. A good rule: **answers per second × half of the patience.** Here, that is 150. (It doesn't have to be exact. The program on this page takes 200, and does well with it.)

"But my program has no line." It has several. You haven't written them, so you don't see them, and most of them have no limit.

- **Connections that no worker has taken yet.** The operating system keeps them in a list, the *backlog*.
- **The list of tasks of a thread pool.** Python's `ThreadPoolExecutor` takes any number, without a word.
- **Requests that wait for a free database connection.** Many libraries let them wait for 30 seconds.
- **Your [work queue](/distributed-systems/scaling/work-queues/).**

{% include drill.html id="ds-over-limit" %}

### Step 5: Look at the clock before you begin

The second protection: tell the server for how long you will wait. The client sends this along with each request, "I have 2.4 seconds left", and it is called a *deadline*. Before the server begins with a request, it looks. If the time is over, it throws the request away and takes the next one. If it calls somebody else for this request, it passes on what is left of the time.

So the dead are out of the line at nearly no cost, and the server does work only for people who are still there.

If you can't pass on a deadline, there is a trick that needs no clock at all. When the line is long, take the *newest* request first. The oldest ones have probably left. (Exercise 2 tries it. It works amazingly well.)

### Step 6: A budget for retries

A retry is a good thing if one request had bad luck. If *everything* fails, it is poison. How can a client know which of the two it is? It looks at itself. It may send one retry for every ten new requests, and no more. That is a **retry budget**. After a small mishap, everybody gets a second attempt. If everything fails, the budget is used up at once, and 10% more requests come in instead of 200% more.

Work out the second valley once more. In the worst case, each customer now sends 1.1 requests. 100 ÷ 1.1 is 91. So up to 91 customers a second, *there is no second valley any more*. The other two protections clear up behind the storm. This one takes away its cause.

Ten percent is not a law. It follows from this sum: customers × (1 + budget) has to stay below what the server can answer. At 80 customers a second, any budget below 25% will do. At 95, ten percent is already too much, because 95 × 1.1 is more than 100.

Are longer and longer pauses between the attempts not enough? You know them as *backoff*. No, they are not. They spread the requests, but don't make them fewer. In the program, the peak falls from 800 to 453 requests a second, and the shop goes down for ever all the same (exercise 4). You need both: the budget, so that there are few of them, and random pauses, so that those few don't come all at once.

And try again *in one place only*.

{% include drill.html id="ds-over-layers" %}

### Step 7: Which one is enough?

The program on this page sends the same rush through five shops.

| Protection | Useful answers in second 20 | Well again |
| --- | --- | --- |
| None | 0 | never |
| A limit for the line (200) | 100 | always fine |
| Skip those who have left | 100 | always fine |
| A budget for retries | 0 | second 133 |
| All three | 100 | always fine |

"Always fine" means that at least 80 people got their answer in every single second.

So the limit alone saves the evening, and so does the look at the clock. The budget alone doesn't. It stops the storm, but it leaves the dead in the line, and it takes nearly two minutes to work through them.

Then why do you need it? Because in this little world, a "no" costs nothing. In real life, somebody has to take the connection, read the request and write the answer. Let us say that a "no" costs half as much as an answer. Now the limit alone fails, the look at the clock alone fails, and *even both together* fail. The server is so busy with saying no that it has no time to say yes. Only the shops with a budget come back, and the one with all three is well two seconds after the rush (exercise 5).

So the three belong together. The budget keeps most requests away, the limit turns away the rest, and the clock saves work on those that are inside.

### Step 8: One slow neighbor

So far, your own server was too slow. More often, it is somebody whom you call.

Your shop has 50 places. One in five pages asks another service for recommendations. One evening, this service doesn't fail. It *hangs*, and gives no answer for 30 seconds.

After a few seconds, all 50 places are taken by requests that wait for recommendations. Now nobody can buy anything, although your shop, your database and the payment company are all fine. In exercise 6, 97 of 100 customers get a slow page or none. And these are the customers *who don't need any recommendations at all*.

Little's law tells you why. At 100 pages a second, 20 ask this neighbor. 20 a second × 30 seconds need 600 places, and you have 50. There are three things that you can do.

- **Be impatient.** With a timeout of 1 second, 20 places are taken, and the shop lives. With 5 seconds, it would need 100 places, and it is as dead as before. So a timeout isn't a matter of taste. *Places ÷ requests to this neighbor per second* is the border. Here, it is 50 ÷ 20 = 2.5 seconds, and *at* the border, every place is taken and nothing is left for the others. Stay at half of it, or less.
- **Give each neighbor a limit.** At most 10 of the 50 places may wait for recommendations. Whoever comes as number 11 does without them. Then the neighbor may hang for as long as it likes. This is called a **bulkhead**, after the walls in a ship that keep a leak in one room.
- **Stop asking.** After some failures in a row, a **circuit breaker** opens, like the one in your house. For the next seconds, it answers "no" to everybody by itself. Then it lets one request through as a test. The customers don't have to wait for the timeout, and the neighbor has time to get up again.

And think *before that evening* what the page looks like without recommendations. A shop without them still sells.

### Step 9: The way out

It has happened. The rush is long over, and the shop is down. What do you do now? The program has tried it out. All of this happens in second 20.

| You … | Well again |
| --- | --- |
| wait | never |
| restart the server | never. There are three good seconds, and then it is down again |
| let in 40 customers a second instead of 80 | never |
| let in 20 a second, until the line is empty | after 132 seconds |
| let in nobody, until the line is empty | after 56 seconds |
| restart, *and* let in 20 a second until the line is empty | **after 6 seconds** |

- **A restart alone doesn't help.** The line is gone. But 1,680 requests were still waiting for an answer, and they all fail at the same moment. For most of them, it was the third attempt, so they give up. The other 480 knock again together, in the same second as 80 new customers. That is the next rush.
- **Half of the traffic is still too much.** You have to get below the second valley. Here, that is below 33.
- **Both together** need a few seconds.

So on that evening, you need a *switch* that turns away 80 or 90 of 100 customers. It belongs at the front door, in the load balancer, or in the first lines of your own service. [Below](#two-more-protections-in-real-code), you can see both. You must have tried it before. Afterwards, open up step by step: 40, 60, 80, and then all of them.

And the switch must work *while the shop is down*. Ask of everything that you need for the way out: does it run on what it is meant to repair? A page for the switch that is served by the overloaded servers can't be opened on that evening. A setting that is handed out by a service behind the same full line never arrives. A login that asks the same database lets nobody in. In October 2021, Facebook was gone for six hours. One reason was that the tools for the repair needed the very network that was down. People had to travel to the data centers and work on the machines by hand. So keep the switch somewhere else: on the load balancer, in a small file on each server, or in a tool that runs in another place. Then practise the way there, on a normal Tuesday.

And if there is no switch tonight? Then close the shop for a short time. Stop all servers, and wait until the clients have used up their attempts. With 3 attempts of 3 seconds each, that is 10 seconds. Then start all of them at once, not one after the other. In our program, this works as well, and the shop is fine from the first second. Real people are more stubborn than programs and press "reload" for longer, so be ready to do it a second time with a longer break.

### Step 10: Keep the damage small

- **Cells.** Don't build one big system for all customers. Build ten small ones next to each other, each with its own servers and its own database. If one goes down, nine of ten customers don't notice. A small table at the door says which customer lives in which cell. That is [partitioning](/distributed-systems/scaling/partitioning/), but for the whole system and not only for the data. And a new version goes to one cell first.
- **Throw out what matters least.** When the line is half full, take only orders. No recommendations, no statistics, no pictures of cats. In exercise 9, a rush brings four times as many requests as the shop can answer. With one limit for all, 25 of 100 orders get through. With this rule, it is 98.
- **Go on with what you know.** A service hands out the settings to all others, and now it is down. Then work with the settings of this morning. The part that does the work should not need the part that *decides* how the work is done. The books call the first one the *data path*, and the second one the *control path*. A system that goes on like this is **statically stable**.
- **Mind the cache.** If your database can carry the load only with a full cache, then an empty cache is a push over the hill. [Caches](/distributed-systems/scaling/caches/#step-8-when-the-cache-is-gone) shows this, with four remedies.

Even on a good day, some answers are slow. Of 100 requests, one may take ten times as long as the others. This slow end is called the **tail latency**. It looks harmless. But a page that asks 100 services and waits for all of them meets a slow one in 63 of 100 cases. One trick against it is the **hedged request**: if an answer is late, ask a second server, and take whoever answers first. In exercise 8, one more request for every hundred brings the 63 slow pages down to 1. That sum holds if the second server is slow only by bad luck of its own. [The first pitfall](#these-two-are-slow-at-the-same-moment-what-do-they-have-in-common) shows what is left of it when the two are slow for the same reason. And it is a retry before the failure. So it needs a budget, too.

### Which of all this do you build first?

1. **A timeout for every call to somebody else.** Without it, nothing else here works.
2. **A limit for each line, and a quick "no".**
3. **Retries in one place, with a budget and random pauses.**
4. **A limit for each neighbor.**
5. **The switch** that turns customers away, tried out on a quiet day.
6. Then deadlines that are passed on, circuit breakers, priorities and cells, when you need them.

### Find the loop

Retries are only one of these circles. One question finds them all, and it is worth asking about every system that you build: ***When this gets slow, who does more work because of it?***

| The circle | When it is slow … | What breaks it |
| --- | --- | --- |
| Retries | everybody asks again | a budget |
| An [empty cache](/distributed-systems/scaling/caches/) | the cache isn't filled, so everybody asks the database | one asks for all of them, and a limit |
| Health checks | full servers count as dead, and the others get their customers | never take out more than a few (see below) |
| Database connections | every request opens one more, and all of them get slower | a small pool |
| Coming back | thousands lose their connection, and all return at the same moment | random pauses |

{% include drill.html id="ds-over-loop" %}

The third row is worth a second look, because the remedy is a setting that you can check today. A health check can't tell "this server is broken" from "all servers are full". In the second case, taking servers out is the push over the hill: 10 servers at 90% become 9 at 100%, the next one fails its check, and so on. So good load balancers stop believing their own checks when too many fail. Envoy calls it the *panic threshold*: if fewer than half of the servers count as healthy, it sends to all of them again. Amazon's load balancers do the same when every server fails its check. Look for this setting in yours. And make the check itself cheap: it should ask "does the program run?", and not "is the database fast right now?", or one slow database takes out every server at once.

### A real one: Amazon, October 2025

Shortly before midnight on October 19, 2025, a large part of the internet stopped working, and it took until the next afternoon to get everything back. [Amazon's report](https://aws.amazon.com/message/101925/) reads like the table of contents of this track.

- **A race.** The address of DynamoDB, a large database service, is kept up to date by programs. One of them makes plans, and several others carry them out. One of those was held up, and carried out a very old plan. At the same moment, another one was cleaning up old plans, and deleted the one that had just been carried out. What was left was an *empty* entry. The database had no address any more. That is a [race condition](/distributed-systems/concurrency/threads-and-races/).
- **A look that was too old.** The slow program had made sure that its plan was newer than the last one. But that was before it was held up. It is the client that fell asleep from [Locks and Leases](/distributed-systems/consensus/locks-and-leases/), without a fencing token.
- **People had to help.** The programs could not repair the entry by themselves. After nearly three hours, the address was back.
- **And then the second valley.** Meanwhile, the service that looks after Amazon's machines had lost its leases on many of them. Now it tried to renew all of them at once. That took so long that the first leases ran out before the last ones were done, and it had to begin again. Nothing was broken any more, and still nothing got better. Amazon calls it *congestive collapse*. The engineers did what you have seen in Step 9. They let in less work, and restarted the servers one after the other.
- **And a loop in the health checks.** New machines were running before their network was ready. The load balancers took them for dead, then for alive, then for dead again, and took away servers that were needed.

What pushed was a tiny race. What people noticed was everything that came after it.

## What people get wrong

- **"The server is at 100%, so it does what it can."** It works hard, for nobody. Look at the goodput: how many answers reach somebody who still wants them?
- **"A longer line makes us safer."** Behind the border, everything in the line is dead already. A longer line only means more dead work.
- **"Retries make us more reliable."** For one lost packet, yes. If the failure comes *from the load*, each retry is more of the cause.
- **"We have found the reason and repaired it."** You have found the push. The hill is as low as before, and the valley behind it is as deep.
- **"New machines start by themselves when it gets full."** They take minutes, and they come up with empty caches. And a quarter more of them is not enough. To get out of the second valley, you need nearly three times as many. That can work. It can also be the next push, for the database behind them.
- **"Every 'no' is a failure."** Every "no" that comes at once is the reason why somebody else gets a "yes".

## Try it yourself

{% include viz.html type="retry-storm" %}

The line is drawn with the oldest requests on the right, where the server takes them. Red are those whose clients have left. In the chart, the green line is the one that counts.

1. Press **Run 10 seconds**, then the **Rush**, and then **Run 10 seconds** twice. When does the last useful answer arrive? Where does the red line in the chart stay?
2. Now try to get out. **Restart the server**, and let it run for 10 seconds.
3. Set the new requests to 40 a second, and run 60 seconds twice. Then set them to 20, and do the same.
4. **Reset**, send the rush again, and let it run for 10 seconds. Set the requests to 20, restart, run 10 seconds, and go back to 80.
5. **Reset**, and switch on one protection at a time before the rush. Which one is slow, and why? Look at the red part of the line.

<details class="check" markdown="1">
<summary>What you should see</summary>

1. In the third second of the rush. From second 13 on, everything that the server takes from the line is red. The number of requests stays at 240 a second, long after the rush: 80 new ones, and 160 that ask again.
2. Three seconds with 100 answers each, and then nothing. The restart has made everybody who was waiting ask again at once.
3. At 40, the line still grows. 40 customers with 3 attempts make 120 requests. At 20, there are only 60, and the line shrinks by 40 a second. It takes minutes, because 5,000 dead requests are worked through one by one.
4. After 10 seconds, all is well, and it stays well when you go back to 80.
5. The budget. No more storm comes in, but the red ones are still in the line and must be served. The limit never lets them in, and skipping throws them out.

</details>

## Build it by hand

You will build the shop, its impatient customers and the rush. One step of the loop is one second.

### Build 1: A request, and a server with a line

```python
from collections import deque
from dataclasses import dataclass
from typing import Callable


@dataclass(slots=True)
class Request:
    came: int  # in which second
    attempt: int = 1
    given_up: bool = False  # has its client left?


class Server:
    """Gives 100 answers a second, to the oldest requests first."""

    def __init__(self, limit: int | None = None, looks: bool = False) -> None:
        self.line: deque[Request] = deque()
        self.limit = limit  # so many may stand in the line. None: no limit
        self.looks = looks  # does it look whether somebody still waits?

    def accept(self, request: Request) -> bool:
        if self.limit is not None and len(self.line) >= self.limit:
            return False  # a "no", at once
        self.line.append(request)
        return True

    def work(self) -> int:
        """One second. Returns how many answers were still of use."""
        answers = useful = 0
        while self.line and answers < 100:
            request = self.line.popleft()
            if request.given_up and self.looks:
                continue  # nobody waits for this one, so skip it
            answers += 1
            useful += not request.given_up
        return useful
```

`answers` counts what the server does, and `useful` what somebody was waiting for. That is Step 1 in two variables. A server without `looks` works through the dead requests like all the others. A server with it skips them, and has time for the next one.

### Build 2: Customers who give up and try again

```python
class Clients:
    """Each one waits for 3 seconds, and then tries again."""

    def __init__(self, attempts: int = 3, budget: float | None = None) -> None:
        self.attempts = attempts
        self.budget = budget  # retries, as a share of the new requests
        self.allowed = 0.0
        self.again: list[Request] = []

    def send(self, now: int, new: int) -> list[Request]:
        requests = [Request(now) for _ in range(new)] + self.again
        self.again = []
        if self.budget is not None:
            self.allowed = self.budget * new
        return requests

    def failed(self, request: Request, now: int) -> None:
        """No answer, or a "no". Try again in the next second?"""
        if request.attempt == self.attempts:
            return
        if self.budget is not None:
            if self.allowed < 1:
                return
            self.allowed -= 1
        self.again.append(Request(now + 1, request.attempt + 1))
```

`failed` is called in two cases: a client has waited for 3 seconds, or the server has said no. Either way, the request comes back in the next second as a new one, with the next number.

With a budget, only so many of them may come back in each second. For 80 new requests and a budget of 0.1, these are 8.

### Build 3: One evening

```python
def evening(now: int) -> int:
    """80 new requests a second, and for 5 seconds 400."""
    return 400 if 10 <= now < 15 else 80


def run(server: Server, clients: Clients,
        new: Callable[[int], int] = evening, seconds: int = 200) -> list[int]:
    useful = []
    for now in range(seconds):
        for request in clients.send(now, new(now)):
            if not server.accept(request):
                clients.failed(request, now)
        useful.append(server.work())
        for request in server.line:  # who has been waiting for 3 seconds?
            if now - request.came < 2:
                break  # all those behind this one came later
            if not request.given_up:
                request.given_up = True
                clients.failed(request, now)
    return useful
```

In each second, requests arrive, the server works, and then some clients lose their patience. The line is in the order in which people came. So the loop over it can stop at the first one who hasn't waited long enough, because all those behind have waited for an even shorter time. Why does it say `< 2`, if the patience is 3 seconds? Whoever comes in second 10 waits through the seconds 10, 11 and 12. That makes three, and 12 − 10 is 2.

### Build 4: When is it well again?

```python
def well_again(useful: list[int], enough: int = 80) -> str:
    """From which second on do enough people get their answer in time?"""
    bad = [now for now, n in enumerate(useful) if n < enough]
    if not bad:
        return "always fine"
    return "never" if bad[-1] == len(useful) - 1 else f"second {bad[-1] + 1}"
```

### Build 5: Five shops, the same rush

```python
print("answers in time, in second    5   12   20  199   well again")
for name, server, clients in (
    ("no protection", Server(), Clients()),
    ("a limit for the line", Server(limit=200), Clients()),
    ("skip those who have left", Server(looks=True), Clients()),
    ("a budget for retries", Server(), Clients(budget=0.1)),
    ("all three", Server(200, looks=True), Clients(budget=0.1)),
):
    useful = run(server, clients)
    numbers = "".join(f"{useful[now]:5}" for now in (5, 12, 20, 199))
    print(f"{name:25}{numbers}   {well_again(useful)}")
```

### Check it

- Without protection: 80, 100, 0, 0. With all three: 80, 100, 100, 80.
- Print `len(server.line)` at the end. Without protection, more than 30,000 requests are waiting, and nearly all of their clients have left.
- Leave out the rush, with `run(server, clients, new=lambda now: 80)`. All five shops are always fine. You would never see the difference in a normal week.
- Look for the border of Step 4. Set the limit to 300, and then to 350. The first shop is always fine, and the second one never gets well again.
- Break it on purpose: let the rush last for only one second, `400 if now == 10 else 80`. The first shop is still down for ever.
- How big may the budget be? By the rule of Step 6, 80 customers a second allow 100 ÷ 80 = 1.25 requests for each. Try 0.2, and then 0.3. (Second 393 if you let it run for 1,000 seconds, and never.)

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **The way out.** Rebuild the table of Step 9. From second 20 on, let in only 0, 20, 30 or 40 new requests a second until the line is empty. Then add a restart: the line is thrown away, and everybody who was still waiting sees an error. The restart comes in second 20, after the requests of this second. (Second 76, 152, 533 and never. The restart alone: never. With 20 a second: second 26)
2. **The newest first.** Let the server take the newest request from the line, and leave out all protections. Count the answers in time. (16,700 in 200 seconds. Without protection there are 1,100, and with all three 16,228)
3. **A circuit breaker.** Put a fuse in front of the server without protection. After 2 seconds in which no answer was in time, it refuses everything for 5 seconds. (It opens five times. The shop is well again in second 48)
4. **Longer and longer pauses.** Let each client wait for a random time before it asks again: up to 1, 2, 4 or 8 seconds before the first retry, and twice as long before the second one. How high is the peak? Does the shop recover? Then add the budget. (The peak falls from 800 to 659, 525 and 453. It never recovers. With the budget, in about second 133)
5. **A "no" has a price.** Let a refused request and a skipped one cost half as much work as an answer. Which shops of Step 7 survive now? (Only those with a budget: in second 133 with the budget alone, and in second 17 with all three)
6. **One slow neighbor.** Play Step 8. There are 50 places and 100 requests a second of 40 ms. One in five also asks a neighbor, who takes 60 ms, and from second 10 on 30 seconds. The evening ends at second 70. How many of the *others* get no answer within a second? Try a timeout of 5 seconds, one of 1 second, and a limit of 10 places. (97%, 97%, 0% and 0%)
7. **Where does the second valley begin?** After the rush, let less than 80 requests a second come. Give it 300 seconds. Up to which number does the shop without protection recover by itself, with 1, 2, 3 and 6 attempts? And with 3 attempts and the budget? (94, 44, 28, 11, and 86)
8. **A second request.** A page asks 100 services and waits for all of them. Each one answers after 10 ms, but in one of 100 cases after 1,000 ms. How many pages take longer than 100 ms? Now ask a second server if there is no answer after 30 ms, and take whichever comes first. How many pages are slow now, and how many requests do you pay for it? Then comes a bad evening, and 30 of 100 answers are slow. (63 of 100 pages, then 1 of 100, for 1 request more. On the bad evening, every page is slow either way, and you send 30% more to servers that are already in trouble)
9. **Orders first.** For 60 seconds, 400 requests a second come to a server that can answer 100. Every fifth one is an order. The line holds 200. How many of the orders are answered? Now take the others only while the line is less than half full. Leave out the retries. (25%, and 98%. Of the others, 25% and 7%)

<details class="check" markdown="1">
<summary>Hints: where does each change belong?</summary>

- **Exercise 1.** `run` takes a function `new` that says how many come in each second. Let it look at `server.line`. For the restart, override `work` in a subclass of `Server`. In second 20, it clears the line, and calls `clients.failed` for all who had not given up yet.
- **Exercise 2.** Only `work` changes.
- **Exercise 3.** A subclass of `Server` that stands in front of the real one. `accept` says no while the breaker is open. `work` counts how many seconds have been silent.
- **Exercise 4.** Only `send` changes. It gets the requests that have failed in `self.again`. Don't send them now, but put each one into a list together with the second in which it is due.
- **Exercise 5.** `accept` and `work` add to a common number, `self.spent`. The second is over when it reaches 100.
- **Exercise 6.** This is a new program. A heap with 50 times, as on [Waiting and Capacity](/distributed-systems/operations/waiting-and-capacity/), is enough for the places.
- **Exercise 7.** Halve the range again and again, as in binary search. `Clients` takes the number of attempts.
- **Exercise 8.** With a second request, an answer takes 30 ms plus the time of the second server, or the time of the first one. The smaller of the two counts.
- **Exercise 9.** This is a small new program. The line only has to remember who is an order.

</details>

<details class="check" markdown="1">
<summary>Solution 1: the way out</summary>

```python
# Goes below the program from "In code".
class Restarted(Server):
    """In second 20, the line is thrown away. All who wait see an error."""

    def __init__(self, clients: Clients) -> None:
        super().__init__()
        self.now, self.clients = 0, clients

    def work(self) -> int:
        if self.now == 20:
            waiting = [r for r in self.line if not r.given_up]
            self.line.clear()
            for request in waiting:
                self.clients.failed(request, self.now)
        self.now += 1
        return super().work()


def turn_down(server: Server, to: int) -> Callable[[int], int]:
    """From second 20 on, let in only so many, until the line is empty."""
    over = False

    def new(now: int) -> int:
        nonlocal over
        over = over or (now > 21 and not server.line)
        return to if now >= 20 and not over else evening(now)
    return new


if __name__ == "__main__":
    print("just wait:                  ", well_again(run(Server(), Clients())))
    for to in (0, 20, 30, 40):
        server = Server()
        useful = run(server, Clients(), turn_down(server, to), 1000)
        print(f"let in {to:2} a second:         ", well_again(useful))
    clients = Clients()
    useful = run(Restarted(clients), clients)
    print("restart:                    ", well_again(useful), useful[20:26])
    for to in (0, 20, 40):
        clients = Clients()
        server = Restarted(clients)
        useful = run(server, clients, turn_down(server, to))
        print(f"restart, let in {to:2} a second:", well_again(useful))
```

```text
just wait:                   never
let in  0 a second:          second 76
let in 20 a second:          second 152
let in 30 a second:          second 533
let in 40 a second:          never
restart:                     never [0, 100, 100, 100, 0, 0]
restart, let in  0 a second: second 25
restart, let in 20 a second: second 26
restart, let in 40 a second: second 28
```

With 30 a second, it takes more than eight minutes. 90 requests come in and 100 are answered, so the line gets shorter by 10 a second, and there are thousands in it. With 40, it never ends. That is the border from Step 3, seen from the other side.

After the restart, even 40 a second are fine. The line is empty now, so there is no storm that could go on.

</details>

<details class="check" markdown="1">
<summary>Solution 2: the newest first</summary>

```python
# Goes below the program from "In code".
class NewestFirst(Server):
    def work(self) -> int:
        answers = useful = 0
        while self.line and answers < 100:
            request = self.line.pop()  # from the other end
            answers += 1
            useful += not request.given_up
        return useful


if __name__ == "__main__":
    for name, server, clients in (
        ("no protection", Server(), Clients()),
        ("newest first", NewestFirst(), Clients()),
        ("all three", Server(200, True), Clients(budget=0.1)),
    ):
        useful = run(server, clients)
        print(f"{name:14} {sum(useful):6} answers in time,", well_again(useful))
```

```text
no protection    1100 answers in time, never
newest first    16700 answers in time, always fine
all three       16228 answers in time, always fine
```

With one word, `pop` for `popleft`, the shop never goes down. The newest request has not waited yet, so it nearly always gets its answer in time. It even beats the three protections, because it never says no to somebody whom it could still have served.

What is the price? The old ones are never served, and they stay in the line for ever. It is also unfair: whoever comes first may go home without an answer. So use it only while the line is too long, and throw away the old end from time to time. Facebook has described this in an article with the title *Fail at Scale*: on normal days, the oldest request goes first, and under overload, the newest.

</details>

<details class="check" markdown="1">
<summary>Solution 3: a circuit breaker</summary>

```python
# Goes below the program from "In code".
class WithBreaker(Server):
    """A fuse in front of the server. If nobody gets a useful answer for
    2 seconds, it lets nothing through for the next 5."""

    def __init__(self) -> None:
        super().__init__()
        self.now = self.silent = self.closed_again = self.refused = 0

    def accept(self, request: Request) -> bool:
        if self.now < self.closed_again:
            self.refused += 1
            return False
        return super().accept(request)

    def work(self) -> int:
        useful = super().work()
        if self.now >= self.closed_again:
            self.silent = 0 if useful else self.silent + 1
        self.now += 1
        if self.silent == 2:
            self.closed_again, self.silent = self.now + 5, 0
            print(f"    second {self.now}: opens, {len(self.line)} in the line")
        return useful


if __name__ == "__main__":
    server = WithBreaker()
    useful = run(server, Clients())
    print("answers in time, in second 5, 12, 20, 199:",
          [useful[now] for now in (5, 12, 20, 199)])
    print(f"well again: {well_again(useful)},",
          f"refused by the breaker: {server.refused}")
```

```text
    second 15: opens, 2000 in the line
    second 22: opens, 1620 in the line
    second 29: opens, 1240 in the line
    second 36: opens, 860 in the line
    second 43: opens, 480 in the line
answers in time, in second 5, 12, 20, 199: [80, 100, 0, 80]
well again: second 48, refused by the breaker: 9300
```

While the breaker is open, the server works through 500 old requests without getting new ones. Then the breaker closes for two seconds, sees that nothing useful comes back, and opens again. After five times, the line is short enough.

That works, but slowly, and 9,300 requests get a "no", far more than with a limit for the line. A breaker is made for a neighbor that is *down*. It saves you from waiting for it. For a server that is only too full, it is a rather coarse tool.

</details>

<details class="check" markdown="1">
<summary>Solution 4: longer and longer pauses</summary>

```python
# Goes below the program from "In code".
import random


class Patient(Clients):
    """Waits for a random time before each retry, up to twice as long
    as before the one before it."""

    def __init__(self, first: int, budget: float | None = None) -> None:
        super().__init__(budget=budget)
        self.first, self.rnd = first, random.Random(1)
        self.later: list[tuple[int, Request]] = []
        self.most = 0

    def send(self, now: int, new: int) -> list[Request]:
        for request in self.again:  # these have just failed
            longest = self.first * 2 ** (request.attempt - 2)
            self.later.append((now + self.rnd.randrange(longest), request))
        self.again = [r for due, r in self.later if due <= now]
        self.later = [(due, r) for due, r in self.later if due > now]
        for request in self.again:
            request.came = now
        requests = super().send(now, new)
        self.most = max(self.most, len(requests))
        return requests


if __name__ == "__main__":
    for budget in (None, 0.1):
        print("without a budget" if budget is None else "with a budget")
        for first in (1, 2, 4, 8):
            clients = Patient(first, budget)
            useful = run(Server(), clients)
            print(f"    first retry within {first} s:",
                  f"at most {clients.most} requests a second,",
                  f"well again: {well_again(useful)}")
```

```text
without a budget
    first retry within 1 s: at most 800 requests a second, well again: never
    first retry within 2 s: at most 659 requests a second, well again: never
    first retry within 4 s: at most 525 requests a second, well again: never
    first retry within 8 s: at most 453 requests a second, well again: never
with a budget
    first retry within 1 s: at most 440 requests a second, well again: second 133
    first retry within 2 s: at most 436 requests a second, well again: second 133
    first retry within 4 s: at most 415 requests a second, well again: second 133
    first retry within 8 s: at most 409 requests a second, well again: second 131
```

The peak gets lower and lower, and the shop stays down. The pauses move the requests to a later time, but every customer still sends three of them, and 240 a second are too many, however they are spread.

With the budget, the shop recovers, and the pauses add little to that here. What they are good for, you have seen on [Retries and Idempotency](/distributed-systems/foundations/retries-and-idempotency/): a thousand clients that lose their connection in the same moment.

</details>

<details class="check" markdown="1">
<summary>Solution 5: a "no" has a price</summary>

```python
# Goes below the program from "In code".
class NoHasAPrice(Server):
    """A "no" costs half as much work as an answer. So does skipping."""

    spent = 0.0

    def accept(self, request: Request) -> bool:
        accepted = super().accept(request)
        self.spent += 0 if accepted else 0.5
        return accepted

    def work(self) -> int:
        useful = 0
        while self.line and self.spent < 100:
            request = self.line.popleft()
            if request.given_up and self.looks:
                self.spent += 0.5
                continue
            self.spent += 1
            useful += not request.given_up
        self.spent = 0.0
        return useful


if __name__ == "__main__":
    for name, limit, looks, budget in (
        ("a limit for the line", 200, False, None),
        ("skip those who have left", None, True, None),
        ("both of them", 200, True, None),
        ("a budget for retries", None, False, 0.1),
        ("all three", 200, True, 0.1),
    ):
        useful = run(NoHasAPrice(limit, looks), Clients(budget=budget))
        print(f"{name:25} {well_again(useful)}")
```

```text
a limit for the line      never
skip those who have left  never
both of them              never
a budget for retries      second 133
all three                 second 17
```

In the second of the rush, 400 requests come in. If the line is full and each "no" costs half an answer, then 200 of them use up the whole second. The server says no all the time and has nothing left for a yes. Then everybody asks again, and more has to be refused.

So keep the "no" cheap. Say it as early as possible, before you have read the request, asked the database who the customer is, or opened a transaction. Best of all, let the load balancer say it. And have fewer to say it to. That is what the budget is for.

</details>

<details class="check" markdown="1">
<summary>Solution 6: one slow neighbor</summary>

```python
# This one stands alone.
import heapq
import random


def shop(patience: float, places_for_it: int = 50) -> tuple[float, float]:
    """50 places, 100 requests a second, 40 ms each. One in five also asks
    for recommendations. That takes 60 ms, and from second 10 on, 30 s."""
    rnd = random.Random(1)
    free_at = [0.0] * 50  # a heap: when is each of the 50 places free?
    asking: list[float] = []  # until when do requests wait for the neighbor?
    now, others, slow_or_lost = 0.0, 0, 0
    while now < 70:
        now += rnd.expovariate(100)
        starts = max(now, free_at[0])
        takes = 0.040
        asks = rnd.random() < 0.2
        if asks:
            while asking and asking[0] <= starts:
                heapq.heappop(asking)
            if len(asking) < places_for_it:
                answer = 0.060 if starts < 10 else 30.0
                takes += min(answer, patience)
                heapq.heappush(asking, starts + takes)
        heapq.heapreplace(free_at, starts + takes)
        if not asks and now > 10:  # those who don't need the neighbor at all
            others += 1
            slow_or_lost += starts + takes - now > 1
    return others, slow_or_lost / others


if __name__ == "__main__":
    for name, patience, places in (
        ("waits as long as it takes", 60, 50),
        ("waits for 5 seconds at most", 5, 50),
        ("waits for 1 second at most", 1, 50),
        ("5 seconds, and in 10 places at most", 5, 10),
        ("as long as it takes, in 10 places", 60, 10),
    ):
        others, bad = shop(patience, places)
        print(f"{name:36} {bad:4.0%} of the others are slow or lost")
```

```text
waits as long as it takes             97% of the others are slow or lost
waits for 5 seconds at most           97% of the others are slow or lost
waits for 1 second at most             0% of the others are slow or lost
5 seconds, and in 10 places at most    0% of the others are slow or lost
as long as it takes, in 10 places      0% of the others are slow or lost
```

With 5 seconds, it is as bad as without any timeout. 20 requests a second × 5 seconds need 100 places, and there are 50. With 1 second, they need 20, and there is room for everybody else.

The last line is the strongest one. With a limit of 10 places for this neighbor, you may even have forgotten the timeout, and the shop still works. A timeout protects one request. A limit protects all the others.

</details>

<details class="check" markdown="1">
<summary>Solution 7: where does the second valley begin?</summary>

```python
# Goes below the program from "In code".
def comes_back(level: int, attempts: int, budget: float | None) -> bool:
    """After the rush, does the server recover at this traffic?"""
    useful = run(Server(), Clients(attempts, budget),
                 lambda now: 400 if 10 <= now < 15 else level, seconds=300)
    return useful[-1] == level


if __name__ == "__main__":
    print("attempts   comes back up to   100 / attempts")
    for attempts, budget in ((1, None), (2, None), (3, None), (6, None), (3, 0.1)):
        low, high = 0, 100  # it does at `low`, and it doesn't at `high`
        while high - low > 1:
            middle = (low + high) // 2
            if comes_back(middle, attempts, budget):
                low = middle
            else:
                high = middle
        most = 1 + budget if budget else attempts  # requests for each customer
        print(f"{most:8} {low:18} {100 / most:16.0f}")
```

```text
attempts   comes back up to   100 / attempts
       1                 94              100
       2                 44               50
       3                 28               33
       6                 11               17
     1.1                 86               91
```

The rule *answers ÷ attempts* fits. The measured numbers are a little lower, because the program gives the shop only 300 seconds. Just below the border, the line does get shorter, but so slowly that nobody would wait for it.

Now do it for a system of your own. How many answers a second can it give? How many attempts are there, counted through all layers? Divide. If your normal evening is above that number, you are living in the first valley, next to a second one.

</details>

<details class="check" markdown="1">
<summary>Solution 8: a second request</summary>

```python
# This one stands alone.
import random


def page(rnd: random.Random, slow: float, second_after: float | None):
    """Ask 100 services, wait for all. Returns (ms, how many requests)."""
    longest, requests = 0.0, 0
    for _ in range(100):
        takes = 1000.0 if rnd.random() < slow else 10.0
        requests += 1
        if second_after is not None and takes > second_after:
            again = 1000.0 if rnd.random() < slow else 10.0
            requests += 1
            takes = min(takes, second_after + again)
        longest = max(longest, takes)
    return longest, requests


if __name__ == "__main__":
    print("slow answers   second request   slow pages   requests")
    for slow in (0.01, 0.3):
        for second_after in (None, 30.0):
            rnd = random.Random(1)
            pages = [page(rnd, slow, second_after) for _ in range(10_000)]
            bad = sum(ms > 100 for ms, _ in pages) / len(pages)
            sent = sum(n for _, n in pages) / len(pages)
            when = "after 30 ms" if second_after else "never"
            print(f"{slow:12.0%}   {when:14} {bad:12.1%} {sent:10.0f}")
```

```text
slow answers   second request   slow pages   requests
          1%   never                 62.9%        100
          1%   after 30 ms            1.0%        101
         30%   never                100.0%        100
         30%   after 30 ms          100.0%        130
```

Two slow answers at the same place are needed now, and that happens in 1 of 10,000 cases. A page asks 100 times, so 1 of 100 pages is still slow. All that for one request more.

The bad evening shows the other side. If a third of all answers is slow, then it isn't bad luck any more, but a server in trouble. The second request doesn't help anybody then, and makes the trouble worse. So give it a budget: at most 2 second requests for every 100 first ones.

And think of [idempotency](/distributed-systems/foundations/retries-and-idempotency/). Both servers may do the work. For a question, that doesn't matter. For a payment, it does.

</details>

<details class="check" markdown="1">
<summary>Solution 9: orders first</summary>

```python
# This one stands alone.
from collections import deque


def rush(limit_for_others: int, seconds: int = 60) -> tuple[float, float]:
    """400 requests a second, every fifth is an order. 100 answers."""
    line: deque[bool] = deque()  # True: an order
    served = {True: 0, False: 0}
    for _ in range(seconds):
        for number in range(400):
            order = number % 5 == 0
            if len(line) < (200 if order else limit_for_others):
                line.append(order)
        for _ in range(100):
            served[line.popleft()] += 1
    return served[True] / (80 * seconds), served[False] / (320 * seconds)


if __name__ == "__main__":
    for name, limit in ("one limit for all", 200), ("half full: only orders", 100):
        orders, others = rush(limit)
        print(f"{name:24} orders: {orders:4.0%}, others: {others:4.0%}")
```

```text
one limit for all        orders:  25%, others:  25%
half full: only orders   orders:  98%, others:   7%
```

The server does the same 100 answers a second in both cases. It only does other ones. As soon as the line is half full, 80 orders a second come in and 100 requests are answered, so the line gets shorter, until there is room for the others again. Not one order is refused. The missing 2% are still standing in the line when the minute is over.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
the server, for each request that comes in
    is the line full?        say no, at once
    otherwise                put it at the end of the line

the server, when it is free
    take the oldest request
    has its deadline passed?     throw it away, take the next one
    otherwise                    do the work, send the answer

the client
    after a new request:         put a tenth of a coin into the budget
    no answer in time, or a no:
        was that the third attempt?     give up
        no whole coin in the budget?    give up
        otherwise                       pay one coin, wait a random time,
                                        ask again
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque
from dataclasses import dataclass
from typing import Callable


@dataclass(slots=True)
class Request:
    came: int  # in which second
    attempt: int = 1
    given_up: bool = False  # has its client left?


class Server:
    """Gives 100 answers a second, to the oldest requests first."""

    def __init__(self, limit: int | None = None, looks: bool = False) -> None:
        self.line: deque[Request] = deque()
        self.limit = limit  # so many may stand in the line. None: no limit
        self.looks = looks  # does it look whether somebody still waits?

    def accept(self, request: Request) -> bool:
        if self.limit is not None and len(self.line) >= self.limit:
            return False  # a "no", at once
        self.line.append(request)
        return True

    def work(self) -> int:
        """One second. Returns how many answers were still of use."""
        answers = useful = 0
        while self.line and answers < 100:
            request = self.line.popleft()
            if request.given_up and self.looks:
                continue  # nobody waits for this one, so skip it
            answers += 1
            useful += not request.given_up
        return useful


class Clients:
    """Each one waits for 3 seconds, and then tries again."""

    def __init__(self, attempts: int = 3, budget: float | None = None) -> None:
        self.attempts = attempts
        self.budget = budget  # retries, as a share of the new requests
        self.allowed = 0.0
        self.again: list[Request] = []

    def send(self, now: int, new: int) -> list[Request]:
        requests = [Request(now) for _ in range(new)] + self.again
        self.again = []
        if self.budget is not None:
            self.allowed = self.budget * new
        return requests

    def failed(self, request: Request, now: int) -> None:
        """No answer, or a "no". Try again in the next second?"""
        if request.attempt == self.attempts:
            return
        if self.budget is not None:
            if self.allowed < 1:
                return
            self.allowed -= 1
        self.again.append(Request(now + 1, request.attempt + 1))


def evening(now: int) -> int:
    """80 new requests a second, and for 5 seconds 400."""
    return 400 if 10 <= now < 15 else 80


def run(server: Server, clients: Clients,
        new: Callable[[int], int] = evening, seconds: int = 200) -> list[int]:
    useful = []
    for now in range(seconds):
        for request in clients.send(now, new(now)):
            if not server.accept(request):
                clients.failed(request, now)
        useful.append(server.work())
        for request in server.line:  # who has been waiting for 3 seconds?
            if now - request.came < 2:
                break  # all those behind this one came later
            if not request.given_up:
                request.given_up = True
                clients.failed(request, now)
    return useful


def well_again(useful: list[int], enough: int = 80) -> str:
    """From which second on do enough people get their answer in time?"""
    bad = [now for now, n in enumerate(useful) if n < enough]
    if not bad:
        return "always fine"
    return "never" if bad[-1] == len(useful) - 1 else f"second {bad[-1] + 1}"


if __name__ == "__main__":
    print("answers in time, in second    5   12   20  199   well again")
    for name, server, clients in (
        ("no protection", Server(), Clients()),
        ("a limit for the line", Server(limit=200), Clients()),
        ("skip those who have left", Server(looks=True), Clients()),
        ("a budget for retries", Server(), Clients(budget=0.1)),
        ("all three", Server(200, looks=True), Clients(budget=0.1)),
    ):
        useful = run(server, clients)
        numbers = "".join(f"{useful[now]:5}" for now in (5, 12, 20, 199))
        print(f"{name:25}{numbers}   {well_again(useful)}")
```

</div>
</div>

Output:

```text
answers in time, in second    5   12   20  199   well again
no protection               80  100    0    0   never
a limit for the line        80  100  100   80   always fine
skip those who have left    80  100  100   80   always fine
a budget for retries        80  100    0   80   second 133
all three                   80  100  100   80   always fine
```

## At work: a real outage in fifteen seconds

Until now, a second was one turn of a loop. This program uses real time. Two workers need 20 ms for each request, so the service gives 100 answers a second. 60 customers a second ask it, each one waits for 0.3 seconds and tries 3 times. Then there is a rush, for one second. Run it on your machine. You can watch a healthy service die, and not get up again.

```python
# This one stands alone.
import asyncio
import random

TRIES, PATIENCE = 3, 0.3  # each customer waits for 0.3 s, and tries 3 times


class Busy(Exception):
    """A quick "no". On the web, this is the answer 503."""


class Service:
    """2 workers, 20 ms for each request. So 100 answers a second."""

    def __init__(self, limit: int, looks: bool) -> None:
        self.line: asyncio.Queue = asyncio.Queue(maxsize=limit)  # 0: no limit
        self.looks = looks
        self.workers = [asyncio.create_task(self.work()) for _ in range(2)]

    async def work(self) -> None:
        while True:
            answer, deadline = await self.line.get()
            if self.looks and asyncio.get_running_loop().time() > deadline:
                continue  # nobody waits for this one any more
            await asyncio.sleep(0.020)  # the real work
            if not answer.done():
                answer.set_result("here you are")

    async def ask(self, deadline: float) -> str:
        answer = asyncio.get_running_loop().create_future()
        try:
            self.line.put_nowait((answer, deadline))
        except asyncio.QueueFull:
            raise Busy from None
        async with asyncio.timeout_at(deadline):
            return await answer


class Budget:
    """Ten new requests pay for one retry. At most ten retries are saved up."""

    def __init__(self) -> None:
        self.saved = 10.0

    def new_request(self) -> None:
        self.saved = min(10.0, self.saved + 0.1)

    def may_retry(self) -> bool:
        if self.saved < 1:
            return False
        self.saved -= 1
        return True


async def customer(service: Service, budget: Budget | None) -> bool:
    if budget:
        budget.new_request()
    for attempt in range(TRIES):
        if attempt:
            if budget and not budget.may_retry():
                return False
            await asyncio.sleep(random.uniform(0, 0.1 * 2 ** attempt))
        try:
            await service.ask(asyncio.get_running_loop().time() + PATIENCE)
            return True
        except (Busy, TimeoutError):
            pass
    return False


async def evening(service: Service, budget: Budget | None) -> list[str]:
    """60 customers a second, and for one second 400."""
    clock, words = asyncio.get_running_loop().time, []
    planned, groups = clock(), []
    for per_second, seconds in ((60, 1), (400, 1), (60, 2), (60, 3)):
        groups.append([])
        for _ in range(per_second * seconds):
            planned += 1 / per_second
            await asyncio.sleep(max(0, planned - clock()))
            groups[-1].append(asyncio.create_task(customer(service, budget)))
    for group in groups:
        happy = sum(await asyncio.gather(*group)) / len(group)
        words.append("nobody" if happy < 0.05 else
                     "everybody" if happy > 0.95 else "some")
    return words


async def main() -> None:
    print("who gets an answer?  before     rush     after it   later")
    for name, limit, looks, budget in (
        ("no protection", 0, False, None),
        ("three protections", 15, True, Budget()),
    ):
        words = await evening(Service(limit, looks), budget)
        print(f"{name:20}", " ".join(f"{word:9}" for word in words).rstrip())


if __name__ == "__main__":
    asyncio.run(main())
```

```text
who gets an answer?  before     rush     after it   later
no protection        everybody some      nobody    nobody
three protections    everybody some      everybody everybody
```

There are four places in it that you can take over into your own programs.

- **`asyncio.Queue(maxsize=limit)`** and `put_nowait`. If the line is full, there is an error at once. 15 requests of 10 ms each are 0.15 seconds, which is half of the patience. Set the limit to 60, and leave out the other two protections. The service dies again. With threads, `queue.Queue(maxsize=…)` does the same.
- **The deadline is in the line, next to the request.** So the worker can look at the clock before it begins.
- **`Budget`** is a purse. Each new request puts in a tenth of a coin, and each retry takes out a whole one. It holds ten coins at most, so that a quiet hour doesn't pay for a storm. If your program works with threads, put a lock around its two methods.
- **`random.uniform(0, 0.1 * 2 ** attempt)`** is the random pause before a retry. It gets longer with each attempt. You can see in the first line of the output that it doesn't save the service alone.

### Two more protections, in real code

A limit for each neighbor is a [semaphore](/distributed-systems/concurrency/waiting-and-signalling/) that nobody waits for. And the switch is one line at the front door. Here are both, with real threads.

```python
# This one stands alone.
import threading
import time
import zlib
from concurrent.futures import ThreadPoolExecutor


class Neighbor:
    """Only so many requests may wait for it. All others go on without it."""

    def __init__(self, places: int) -> None:
        self.free = threading.Semaphore(places)

    def ask(self, question, otherwise):
        if not self.free.acquire(blocking=False):
            return otherwise  # its places are full
        try:
            return question()
        except (TimeoutError, OSError):
            return otherwise
        finally:
            self.free.release()


class Door:
    """The switch. At work, `percent` is read from a table every few seconds."""

    def __init__(self) -> None:
        self.percent = 100

    def lets_in(self, customer: str) -> bool:
        return zlib.crc32(customer.encode()) % 100 < self.percent


def evening(places: int) -> int:
    """100 pages a second, 10 threads. One in five asks a neighbor, who hangs."""
    recommendations, late = Neighbor(places), []

    def hangs() -> list[str]:
        time.sleep(1)  # and then our timeout strikes
        raise TimeoutError

    def page(number: int, planned: float) -> None:
        if number % 5 == 0:
            recommendations.ask(hangs, otherwise=[])
        time.sleep(0.010)  # the page itself
        if number % 5:
            late.append(time.monotonic() - planned > 0.3)

    begins = time.monotonic()
    with ThreadPoolExecutor(10) as pool:
        for number in range(300):
            planned = begins + number / 100
            time.sleep(max(0.0, planned - time.monotonic()))
            pool.submit(page, number, planned)
    return 100 * sum(late) // len(late)


if __name__ == "__main__":
    for places in (10, 3):
        late = evening(places)
        words = "most are late" if late > 50 else f"{late} of 100 are late"
        print(f"{places:2} places for the neighbor: of the others, {words}")
    door, customers = Door(), [f"customer-{n}" for n in range(10_000)]
    inside = {}
    for door.percent in (20, 40):
        inside[door.percent] = {c for c in customers if door.lets_in(c)}
        print(f"{door.percent}%: {len(inside[door.percent])} of 10000 customers come in")
    print("whoever was in at 20% is still in at 40%:", inside[20] <= inside[40])
```

```text
10 places for the neighbor: of the others, most are late
 3 places for the neighbor: of the others, 0 of 100 are late
20%: 2072 of 10000 customers come in
40%: 4085 of 10000 customers come in
whoever was in at 20% is still in at 40%: True
```

The pool has 10 threads. If the neighbor may take all 10, then nearly everybody is late, although only one page in five wants anything from it. With 3 places for the neighbor, nobody is.

- **`acquire(blocking=False)`** says no at once if all places are taken. With a plain `acquire()`, the pages would wait for a place, and hold a thread while they do. Then you have gained nothing.
- **`otherwise`** is what the page shows without the neighbor. Because it is a parameter, everybody who writes such a call must think about it.
- **`crc32`** turns each name into a number, always the same one. So it is not a new throw of the dice for each request. The *same* customers are let in every time, and they can finish their orders. When you go from 20 to 40, all those who were in stay in. If you let in one request in five by chance, nobody would get through a shop with five pages.
- **`percent`** must not be in the program. Put it into a table or a small file, and let each server read it every few seconds. In an outage, nobody wants to wait for a new version. And if the table can't be read, go on with the last number.

A web server in front can do the same. For nginx, it looks like this. We tried it with 1,000 addresses: 223 came in, and after a change to 60%, those 223 and 219 more.

```nginx
split_clients "$remote_addr" $turned_away {
    80%     1;
    *       0;
}

server {
    if ($turned_away) { return 503; }
    # … the rest of your server
}
```

`nginx -s reload` brings a change into effect, without a break.

One of the lines without an end from [Step 4](#step-4-a-line-with-a-limit) is in the program above: the list of tasks of the `ThreadPoolExecutor`. Here it gets an end. The pool has 2 workers, 3 more may wait, and everybody else hears "no" at once.

```python
# This one stands alone.
import threading
import time
from concurrent.futures import ThreadPoolExecutor


class Full(Exception):
    pass


class LimitedPool:
    """A thread pool whose line has an end."""

    def __init__(self, workers: int, may_wait: int):
        self.pool = ThreadPoolExecutor(workers)
        self.places = threading.BoundedSemaphore(workers + may_wait)

    def submit(self, work, *args):
        if not self.places.acquire(blocking=False):
            raise Full                      # say no now, not in 30 seconds
        future = self.pool.submit(work, *args)
        future.add_done_callback(lambda _: self.places.release())
        return future


def page(number: int) -> int:
    time.sleep(0.1)
    return number


pool = LimitedPool(workers=2, may_wait=3)
taken, turned_away = [], 0
for number in range(10):                    # ten come in the same moment
    try:
        taken.append(pool.submit(page, number))
    except Full:
        turned_away += 1
print("taken:", [f.result() for f in taken], " turned away:", turned_away)
print("later:", pool.submit(page, 99).result())
```

```text
taken: [0, 1, 2, 3, 4]  turned away: 5
later: 99
```

`add_done_callback` gives the place back when the task is over, whether it worked or not. How many may wait? Take the rule from Step 4: no more than the workers get through in half of the customer's patience.

### How do you say "no" on the web?

```text
HTTP/1.1 503 Service Unavailable
Retry-After: 5
```

**503** means "I can't at the moment". **429** means "*you* ask too often", and is for a single client that takes more than its share. `Retry-After` says how many seconds the client should wait. This is how a server pushes back: it tells the others to slow down. It only works if they listen, so look for this line in the clients that you write, and add a little random time to it.

**And the clients that don't listen?** Some clients are not yours to change, for example an old app on 400,000 phones. It fetches a timetable at every full hour, and after an error it tries again after exactly 60 seconds. Your servers can answer 300 a second. Then each "no" that you send at once comes back in the same second, one minute later. We let a program play it: after an hour, 18,000 of the 400,000 phones have their timetable. Three things help, and none of them needs a new app.

- **Spread them yourself.** Hold back each "no" for a random time between 0 and 60 seconds. The phones wait their 60 seconds after that, so they come back spread over a minute. In the program, the largest second then has 6,800 requests and not 399,700, and all phones are served after 24 minutes. The price is one open connection for each phone that waits. A server with one thread for each connection can't pay it. A server with one loop for all of them can (that is `asyncio`, as on [Message Passing](/distributed-systems/concurrency/message-passing/#at-work-an-owner-in-asyncio)).
- **Make the answer cheap.** 6,800 a second is still much more than 300. So the "no" must cost almost nothing: give it at the front door, before your program does any work. And if everybody asks for the *same* thing, as with a timetable, put it into a [cache](/distributed-systems/scaling/caches/) in front, and the wave isn't a problem any more.
- **Use what the old app reads.** If the answer has a field like "next check at", give each phone another time. Then the app spreads itself, and no new version is needed.

In the new app, each phone then picks its own random second of the hour, once, and waits a random and growing time after an error. But the old one stays in the field for years (see [the oldest thing that can still turn up](/distributed-systems/operations/changing-a-running-system/#step-7-what-is-the-oldest-thing-that-can-still-turn-up)).

### You don't have to build everything yourself

- **Timeouts.** In Python, `asyncio.timeout(1)` is enough. But be careful with `requests`, which many programs use for calls over HTTP. If you don't write `timeout=…`, it waits for ever. Go through your code and look for calls without it. That is the cheapest repair on this page.
- **Budgets.** The libraries for [Amazon's cloud](https://docs.aws.amazon.com/sdkref/latest/guide/feature-retry-behavior.html) have one built in. The purse holds 500 coins. A retry costs 14 of them, and each call that succeeds at once brings back one. In Envoy, a proxy that many companies put in front of each service, the setting is called `retry_budget`.
- **Limits.** Envoy also has `max_pending_requests`, which is the longest line that it allows for each service. If you say nothing, it is 1,024. Is that right for *your* service? You know the rule now.
- **Deadlines.** gRPC, a library for calls between services, passes on the rest of the time from call to call.

### Practice: a night on duty

{% include drill.html id="ds-over-night" %}

## Carry it through: the shop learns to say no

This is practice in [carrying a repair through](/distributed-systems/foundations/carrying-it-through/). The repair comes from this page. The work is in the three looks.

> The ticket shop of this page has eight servers now. Each of them answers 100 requests a second, and a customer waits for 3 seconds. Last Friday a concert went on sale. 2,000 requests a second came, and for forty minutes nobody could buy. The repair is decided: each server gets a limit of 150 places for its line and says "no" at once when the line is full, with a 503 and `Retry-After`.

Write down what each of the three looks finds. In this case the third look finds that the number 150 is right on some days only. Then open the boxes.

<details class="check" markdown="1">
<summary>What is here already?</summary>

**What is already wrong?** Friday left something behind. Customers pressed "buy" and got no answer, and some of these requests were worked on after the customer had left. So there are seats that are paid by people who believe that they have none, and people who bought again later and have the same seats twice. *Find them:* two orders of one customer for one concert on that evening. *Repair them:* write to them, and give money back as a new row. No order is deleted.

**What can't I change?** Three will hear the "no", and none of them is yours to change this week.

- *The old app.* After an error it asks again at once, up to three times. Until now a failure took three seconds, so the second try came three seconds later. A quick "no" comes back in the same second, and 2,000 requests a second can become 6,000. The remedy is [above](#how-do-you-say-no-on-the-web): for those who don't listen, hold the "no" back for a random time.
- *The load balancer.* Every five seconds it asks each server "are you well?", through the same door as the customers. A full server says "no" to that question too. The balancer takes it for sick and sends its customers to the other seven, which are full a moment later. So the limit switches the shop off, server by server. The question needs a door of its own, and "full" must not sound like "sick".
- *The partner.* The ticket site of another company asks your shop for seats, and its program reads every error as "sold out". With the limit, its customers read "sold out" for a concert that has 5,000 seats left. Call them before the limit comes. Until their program can tell "full" from "sold out", their requests get a small line of their own, so that a rush of your customers doesn't become "sold out" on their site.

</details>

<details class="check" markdown="1">
<summary>How do I get there?</summary>

| Step | The way back |
| --- | --- |
| 1. each server only counts: "here I would have said no". Nobody is turned away | none needed |
| 2. the door for the balancer, the line for the partner, and "no" is counted apart from errors | none needed |
| 3. the limit, with 300 places, on one server, then on all | a switch |
| 4. down to 150 places | the same switch |
| 5. a new app that waits as `Retry-After` says, plus a random time | none. The old one stays on phones for years |

**Why count first?** A limit also hits people on quiet days, and you don't know them yet. A week of counting may show that a program of the accounting department fetches all orders of the day before each morning at six, 500 requests in one second. From step 3 on, it would have been refused every morning, and nobody would have connected that with your change.

**Why 300 first?** At place 300 nobody gets an answer in time anyway, as [Step 4](#step-4-a-line-with-a-limit) said. So a limit of 300 can't take an answer away from anybody who would have got one. Step 3 can only help, and that makes it a good first step. The 150 can cost something, so it comes later, with the numbers of step 3 in your hand.

**The way back** is a switch that needs no release, and you have tried it on a quiet day. Decide one more thing before. On the evening when the limit turns half of the customers away, somebody important will ask you to switch it off. That is the evening on which it works. So agree now on the number that shows it: answers in time, per second. If that number stands at 800 while the "no" goes up, the limit is doing its job.

</details>

<details class="check" markdown="1">
<summary>What happens to it at work?</summary>

**Attack it.** *Pull the plug:* one of the eight servers dies in the middle of the rush, and its customers go to the other seven. They have their limits, turn more people away and go on with 700 answers a second. Without limits, seven longer lines would have fallen one after the other. *Twice:* whoever hears "no" asks again. That is harmless only if a "no" is never given after the work has begun. So the limit stands at the door, before a seat is touched. *Asleep:* a request gets in, waits for 1.4 seconds, and then the payment company needs 2 seconds. The customer has left after 3 and buys again. A limit on the line says nothing about the time behind the line. The key from [Retries and Idempotency](/distributed-systems/foundations/retries-and-idempotency/) and the look at the clock from [Step 5](#step-5-look-at-the-clock-before-you-begin) cover that.

**What does it lean on?** "A server answers 100 a second." 150 places are 1.5 seconds *at that speed*. On a day when the database is slow, an answer takes 30 milliseconds and not 10, and the same 150 places are 4.5 seconds. In a rush the line is always full, so everybody enters at its end, and *everybody* waits for 4.5 seconds. Here is one minute of a rush at one server, with three rules for "full":

```python
# This one stands alone.
from collections import deque

PATIENCE, EVERY = 3000, 5  # in milliseconds. Somebody comes every 5 ms


def evening(work, full, seconds=60):
    """One server in a rush. How many a second get an answer in time?"""
    line, done, in_time, free_at = deque(), deque(), 0, 0
    for now in range(seconds * 1000):
        while done and done[0] <= now - 1000:
            done.popleft()  # keeps the answers of the last second
        if now % EVERY == 0 and not full(line, now, len(done)):
            line.append(now)
        if line and free_at <= now:  # the server takes the next one
            came = line.popleft()
            free_at = now + work
            done.append(free_at)
            in_time += free_at - came <= PATIENCE
    return in_time / seconds


def places(line, now, speed):
    return len(line) >= 150


def oldest(line, now, speed):
    return bool(line) and now - line[0] > 1500


def my_wait(line, now, speed):
    return len(line) > 1.5 * speed  # places in front ÷ answers a second


if __name__ == "__main__":
    for full in (places, oldest, my_wait):
        for work in (10, 30):  # milliseconds for one answer
            print(f"{full.__name__:>7}, an answer takes {work} ms:"
                  f" {evening(work, full):>3.0f} a second in time")
```

```text
 places, an answer takes 10 ms: 100 a second in time
 places, an answer takes 30 ms:   2 a second in time
 oldest, an answer takes 10 ms: 100 a second in time
 oldest, an answer takes 30 ms:  12 a second in time
my_wait, an answer takes 10 ms: 100 a second in time
my_wait, an answer takes 30 ms:  33 a second in time
```

- **`places`** is the limit of the plan. On the slow day, 2 a second get their answer in time. These are the first hundred of the evening, and after them there is nobody.
- **`oldest`** is the first idea for a repair: turn people away as long as the oldest in the line has waited for more than 1.5 seconds. It is better, and still bad. The oldest one tells you about the past. When it has waited for 1.5 seconds, 300 others stand behind it already.
- **`my_wait`** works out what the one at the door will have to wait: the places in front, divided by the answers of the last second. That holds at both speeds. 33 a second is all that this server can do on such a day.

So the plan changes: the limit is a time, and the server works out the places from its own speed. If your server only takes a number of places, take the number for the slow day, which is 50. On a good day that is half a second of line, and the server still gives its 100 answers a second.

**Which number decides?** What a "no" costs. 2,000 a second came, and the eight servers answer 800. Suppose that a "no" costs half as much as an answer, as in [Step 7](#step-7-which-one-is-enough). Then saying "no" to *everybody* costs as much as 1,000 answers a second, and the shop has 800. It can't even refuse them all. So this "no" can't come from your program. It has to be given in front of it, by the proxy at the door, where it costs nearly nothing. Measure that before the next concert: send the door 2,000 requests a second on a quiet morning, and look at what is left for the buyers.

</details>

## Pitfalls at work

The steps above give each server three protections and each client a budget. This section is about what happens *between* them: two copies that are slow together, and layers whose patience doesn't fit into each other. Each heading is a question that somebody with experience asks of any chain of services. Ask it of your own first. Then read what it finds.

### These two are slow at the same moment. What do they have in common?

**It shows itself like this.** A team adds the second request of [Step 10](#step-10-keep-the-damage-small) to its search page. The sum promised that slow pages would fall from 63 in 100 to 1. They fall to 11. Nothing is wrong with the code, and the dice were not unlucky.

The sum multiplies: one slow answer in a hundred, times one in a hundred for the second copy, is one in ten thousand. Multiplying is only allowed if the second copy is slow *for a reason of its own*.

```python
# This one stands alone.
import random


def slow_pages(shared: float, pages: int = 20_000) -> float:
    """A page asks 100 services and waits for all of them. Each answer is
    slow one time in a hundred. A slow one gets a second request, to another
    copy. `shared` is the chance that the second copy is slow for the same
    reason as the first. How many pages of 100 are slow?"""
    rng, slow = random.Random(1), 0
    for _ in range(pages):
        for _ in range(100):
            if rng.random() < 0.01:  # the first copy is slow
                same_reason = rng.random() < shared
                bad_luck = rng.random() < 0.01
                if same_reason or bad_luck:
                    slow += 1
                    break
    return 100 * slow / pages


if __name__ == "__main__":
    print("slow for the same reason    slow pages of 100")
    for shared in (0, 0.1, 0.5, 1):
        print(f"{shared:14.0%} {slow_pages(shared):24.0f}")
```

```text
slow for the same reason    slow pages of 100
            0%                        1
           10%                       11
           50%                       40
          100%                       63
```

If one slow answer in ten has a cause that the second copy shares, the result is eleven times worse than the sum. If the cause is always shared, the second request buys nothing at all, and it doubles the work for exactly the requests that were heavy already.

What do two copies share? Most of all, the request itself. A search for a very common word is slow on every copy. So is a customer with ten thousand orders, and so is the row that everybody wants. Then come the things from the [page before](/distributed-systems/operations/waiting-and-capacity/#what-else-is-gone-when-this-one-is-gone): the same full disk behind both, the same nightly job, the same release, the same neighbor that both of them call.

**What to do.** When a result is much worse than the sum, don't look for a mistake in the sum. Look for what the two have in common. Sort the slow requests by *what was asked* and not by who answered. If the same few requests are slow everywhere, a second copy is the wrong tool: make that request cheaper, keep its answer, or give it a lane of its own. This holds wherever chances are multiplied: two copies, a spare machine, two data centers, a retry. The sum is right for bad luck, and wrong for causes.

**The question:** "if this one is slow or gone, is the other one more likely to be slow or gone too, and why?"

### Who waits for how long, and does everything below fit into it?

**It shows itself like this.** The database is slow for one hour in the afternoon. No more customers come than usual. The database sees three times its normal load, then nine times, and falls over. Each team says that its settings are sensible: wait for two seconds, try three times.

The [click exercise](#step-6-a-budget-for-retries) of Step 6 has the number: three layers that each try three times make 27 queries out of one tap. A colleague will answer that they have measured it, and that retries add 11%. Both are right.

```python
# This one stands alone.
def queries(fail: float, layers: int = 3, tries: int = 3) -> float:
    """Queries at the database for one tap on a phone, if each query fails
    with this chance and every layer tries up to three times."""
    cost = 1.0
    for _ in range(layers):
        cost *= sum(fail**n for n in range(tries))
        fail = fail**tries  # this layer fails only if all its tries fail
    return cost


def nest(layers: list[tuple[str, float, int]]) -> None:
    """From the inside to the outside: (who, patience for one try, tries).
    A caller has to wait longer than everything below it can take."""
    below = 0.0
    for who, patience, tries in layers:
        verdict = "fits" if patience > below else "GIVES UP while they work"
        print(f"  {who:8} waits {patience:3} s,", end=" ")
        print(f"below it up to {below:3.1f} s: {verdict}")
        below = patience * tries


if __name__ == "__main__":
    for fail in (0.01, 0.1, 0.5, 0.9, 1.0):
        cost = queries(fail)
        print(f"{fail:4.0%} of the queries fail: {cost:5.2f} for a tap")
    print("everybody waits 2 seconds and tries 3 times:")
    nest([("service", 2, 3), ("gateway", 2, 3), ("app", 2, 3)])
    print("one place tries again, and the patience grows outward:")
    nest([("service", 0.5, 2), ("gateway", 1.2, 1), ("app", 1.5, 1)])
```

```text
  1% of the queries fail:  1.01 for a tap
 10% of the queries fail:  1.11 for a tap
 50% of the queries fail:  2.00 for a tap
 90% of the queries fail:  9.42 for a tap
100% of the queries fail: 27.00 for a tap
everybody waits 2 seconds and tries 3 times:
  service  waits   2 s, below it up to 0.0 s: fits
  gateway  waits   2 s, below it up to 6.0 s: GIVES UP while they work
  app      waits   2 s, below it up to 6.0 s: GIVES UP while they work
one place tries again, and the patience grows outward:
  service  waits 0.5 s, below it up to 0.0 s: fits
  gateway  waits 1.2 s, below it up to 1.0 s: fits
  app      waits 1.5 s, below it up to 1.2 s: fits
```

On a normal day, one query in a hundred fails, and the retries cost 1%. Nobody will find this setup by measuring it on a good day. The cost is not a property of the setup. It depends on how many queries fail, and it is highest when the database can least afford it.

The lower half is a second mistake in the same settings. The gateway waits for two seconds, and below it the service may be busy for six. So the gateway gives up, and asks again, while the service is still working on the first try. Now two trees of work are running for one customer, and soon three. The work that was given up is not stopped. It is only no longer waited for.

**What to do.**

1. **Try again in one place**, as Step 6 says, and give that place a budget.
2. **Let the patience grow outward.** Whoever calls has to wait longer than everything below it can take, with all tries and pauses. Write the numbers of all layers on one page. Nobody has ever seen them side by side, because each team knows only its own.
3. **Better: hand down the time that is left**, as in [Step 5](#step-5-look-at-the-clock-before-you-begin). Then nobody below works for a caller who has gone, and no table of settings has to be kept in step.
4. **Test it on a bad day.** Let half of the queries fail in a test, and count what arrives at the bottom.

**The question:** "when the bottom layer gets slow, how many requests does it get for one customer, and who is still waiting for them?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**A customer needs six answers in a row. Whom do I refuse?** A shop sells shirts on one evening. Its servers can give 1,000 answers a second, 400 people a second begin an order of six steps, and the limit refuses one request in four, whichever it is. The servers are busy all evening, and few orders get through.

An order needs six times "yes". With three in four each time, that is 0.75 to the power of 6, which is 18%: 71 orders a second. The servers could have carried 1,000 / 6 = 166 whole orders. Of their 1,000 answers a second, 71 × 6 = 426 went to orders that were finished, and more than half went to people who were then turned away at a later step, with nothing.

The mistake is not that the shop says "no". It says it to anybody, at any step. **Say no at the first step only.** Let about 150 people a second begin, give each of them a mark, and always answer a request that carries the mark. Everybody else hears at once "not now, come back at 20:15". The mark has to run out after some minutes without a request, or the places fill up with people who have left.

Then ask who else comes through the same door. The bank's report "this order is paid" was refused like any other request, one time in four, and the bank sends it only once. Those customers were charged and have no order. Such a report gets a door of its own that is never closed, and a job looks up every order that has waited for its payment for some minutes in the bank's list, because a report can get lost in other ways as well.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A service keeps every row on three copies and reads from the one that answers first. One read in a thousand is still very slow. The slow ones come in groups, a few times a day, for some minutes.</summary>

*What do they have in common?* The time. If three copies are slow in the same minutes, something that all three share is busy in those minutes: a job that tidies up the storage on all of them at the same hour, a backup, or one disk system behind all three. Asking a second and a third copy can't help against that. Find the job, and let it run on one copy at a time. Then two copies are always fast, and "the one that answers first" works again.

</details>

<details class="check" markdown="1">
<summary>A team has copied "a budget of 10% for retries" from an article. Their service runs at 47 requests a second and can answer 50. After a short hiccup, the line never goes away again.</summary>

Neither question above finds this. The sum of [Step 6](#step-6-a-budget-for-retries) does. In the worst case every customer sends 1.1 requests, and 47 × 1.1 is 51.7, which is more than 50. So the second valley is still there. Ten percent is not a law. The budget has to be smaller than *what the server can answer ÷ what comes on a normal day*, minus one: here 50 ÷ 47 is 1.06, so 6% at most, and less to be safe. The honest finding is another one, though. A service at 94% has no room for any protection, and needs more workers.

</details>

<details class="check" markdown="1">
<summary>An app waits 10 seconds for an answer. The gateway waits 3 seconds and tries twice. The order service waits 5 seconds for the payment service. Customers sometimes see "failed" and find the order paid.</summary>

*Does everything below fit into it?* The gateway waits 3 seconds, and below it the order service may wait 5. So the gateway gives up while the payment is still under way, and says "failed", or tries again and starts a second order. The payment of the first try finishes a second later, for nobody. Make the order service's patience shorter than the gateway's, or hand down the time that is left. And this is a payment, so a try that was given up is not a no. It is [the third answer](/distributed-systems/transactions/sagas/#step-3-there-are-three-answers): ask what became of it, under the same key, before anybody says "failed".

</details>

## Where it shows up

- **After a power cut.** The electricity company doesn't switch on all districts at the same time. During the cut, every refrigerator has become warm, so all of them start at once. The load is far higher than before, and the lights would go out again. So one district after the other gets its power back. Step 9 is older than computers.
- **Slack, February 2022.** A cache lost its entries, the database got slow, so the cache was not filled again. The shop on the page about [caches](/distributed-systems/scaling/caches/) goes down in the same way.
- **In every library that calls something over a network.** Look at the settings with the words *timeout*, *retries*, *max connections* and *pool*. They have been set by somebody who doesn't know your system.
- **In your own day.** The more mail lies unanswered, the more people write a second time: "Did you get my mail?"

## The papers

{% include paper.html id="bronson-2021" %}

{% include paper.html id="huang-2022" %}

{% include paper.html id="dean-2013" %}

## Limits

- **A "no" is a lost customer.** Protection doesn't make capacity. It decides who gets an error. If you say no every evening, you need more workers, not more protection.
- **Limits get old.** They were right for last year's server and last year's requests. Look at them again after every big change.
- **Real servers behave worse than ours.** This one gives 100 answers a second, no matter what. A real one gets slower when it is full, because memory runs short and everything gets in the way of everything else. So the valley is deeper than on this page.
- **You can't see the second valley from the first one.** A test that goes up to the limit and stops there will not find it. Go over the limit for a minute, go back to normal, and see whether the system comes back. [Testing](/distributed-systems/operations/testing/) has more of this.

## Check yourself

<details class="check">
<summary>A server is at 100%, and its clients see nothing but timeouts. How can both be true?</summary>
<p>There is more work in the line than the server can do while its clients are patient. So each request that it takes has already been given up. The server does its full work, and all of it is for people who have left. Its goodput is zero.</p>
</details>

<details class="check">
<summary>The rush is over, and the shop stays down. What keeps it down?</summary>
<p>A circle. The line is too long, so there is no answer in time, so everybody asks again, so more requests come in than the server can answer, so the line stays too long. This circle needs only the normal customers. The rush was needed to start it, and for nothing else.</p>
</details>

<details class="check">
<summary>A service can answer 1,000 requests a second. Its clients try twice at most. Up to what traffic does it always get well by itself? And with a budget of 10%?</summary>
<p>Without a budget: 1,000 ÷ 2 = 500 a second. Below that, even two attempts from everybody are not too much, so the line gets shorter. With a budget of 10%: 1,000 ÷ 1.1, which is about 900 a second.</p>
</details>

<details class="check">
<summary>The line of a server holds up to 500 requests, and it gives 100 answers a second. Clients wait for 3 seconds. What happens under overload, and what limit would you set?</summary>
<p>Whoever joins a full line has their turn after 5 seconds. They have been gone for 2 seconds by then. Once the line is full, all work is wasted. The border is 300. Set about 150, so that there is time left for the work and for the way back, and say no to everybody else at once.</p>
</details>

<details class="check">
<summary>Your page asks a slow neighbor in every second request. 200 requests a second come in, and you have 80 places. What is the longest timeout that you can afford for this neighbor?</summary>
<p>100 requests a second ask it. Places ÷ per second = 80 ÷ 100 = 0.8 seconds, and then all places are taken, and nothing is left for the others. So take clearly less, half a second for example. And give this neighbor a limit of its own, say 40 places, so that even a wrong timeout can't take everything.</p>
</details>

<details class="check">
<summary>Why does a restart not help, although it empties the line?</summary>
<p>All the people who were waiting see an error at the same moment, and ask again at once. That is a new rush, and with the normal customers, it is enough to get over the hill. First turn the traffic down, then restart, and then open up slowly.</p>
</details>

<details class="check">
<summary>A page asks 50 services at the same time. Each of them is fast in 99 of 100 cases. How many pages have to wait for at least one slow answer?</summary>
<p>The chance that all 50 are fast is 0.99 multiplied by itself 50 times, about 61%. So 39 of 100 pages meet a slow one. What is rare for one service is normal for a page that asks many.</p>
</details>
