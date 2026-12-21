---
title: Overload, Retry Storms and Metastable Failures
description: Why a system can stay down after the fault that knocked it over is gone. Queues, retries as a feedback loop, the defences that work, and a real outage read with this track's vocabulary.
kind: concept
level: Intermediate
time: 23 min
as_of: 2026-12
prereqs:
  - /distributed-systems/foundations/retries-and-idempotency/
next:
  - /distributed-systems/operations/testing/
  - /distributed-systems/frontier/state-of-the-field/
papers:
  - bronson-2021
  - huang-2022
  - dean-2013
---

## The problem

A service handles 80 requests a second and has capacity for 100. A dependency hiccups for five seconds and traffic backs up. The dependency recovers.

The service does not. An hour later it is still answering nothing, at full CPU, with the original fault long gone. Restarting it does not help. Operators eventually fix it by turning most of the traffic away and letting it back in slowly.

Nothing is broken in the usual sense. No bug, no dead machine. The system has moved into a bad state that **sustains itself**. This is the most common shape of large outages in 2026, and it is built from parts you already know: queues, timeouts and retries.

## Building the idea

### Step 1: A queue hides overload, then multiplies it

When requests arrive faster than they are served, they wait in a queue. Waiting time is queue length divided by service rate. A queue of 1,000 at 100 per second means ten seconds of waiting for whoever joins now.

A short queue smooths out bursts. An unbounded queue turns a brief overload into long latency for everyone, well after the burst has passed.

### Step 2: Timeouts turn slowness into wasted work

Clients give up after their timeout, say three seconds. The server does not know. It still takes each request off the queue and does the work, for a client that left long ago.

Once the queue holds more than three seconds of work, **every** request the server completes is already abandoned. The server is at 100% utilisation and its useful output, its **goodput**, is zero.

### Step 3: Retries turn failures into load

Each client that timed out [retries](/distributed-systems/foundations/retries-and-idempotency/). With three attempts, 80 requests a second becomes up to 240. The server could handle 80 and cannot handle 240. So the queue never drains, every request times out, and every timeout produces more retries.

```text
overload -> long queue -> timeouts -> retries -> more load -> overload
```

That loop is the whole mechanism, and a flood of retries like this is called a **retry storm**. The original trigger is no longer part of it.

### Step 4: Metastable failure

The system has two stable states under the **same** external load:

- **Healthy.** 80 arrive, 80 are served, the queue is empty.
- **Collapsed.** 80 arrive, they all time out and retry, 240 are offered, nothing useful is served.

A **trigger** (a spike, a slow dependency, a deploy) pushes it from the first to the second. A **sustaining feedback loop** keeps it there. This is a **metastable failure**. Recovery needs load pushed far below normal, to drain the queue and break the loop, and then raised carefully.

### Step 5: Defences on the client

- **Backoff and jitter.** Space retries out and randomise them.
- **Retry budgets.** Allow retries to add at most, say, 10% to normal traffic. When everything is failing, more retries cannot help, and a budget stops them from multiplying the load.
- **Deadlines.** Send the remaining time with the request, so that servers can skip work nobody is waiting for.
- **Circuit breakers.** After repeated failures, stop calling for a while and fail fast.

### Step 6: Defences on the server

- **Bound every queue.** When it is full, reject new work immediately. A fast "no" is better than a slow timeout: it costs almost nothing and tells the client the truth.
- **Drop expired work.** Check the deadline before starting.
- **Shed load by priority.** Under pressure, keep checkout running and drop recommendations.
- **Push back.** Tell callers to slow down, and have them listen.

The aim is that goodput stays near capacity when demand exceeds it, in place of falling to zero.

### Step 7: The tail is the common case

Even without overload, large systems are slowed by their slowest parts. The slowest few responses are called the tail, and how long they take is the **tail latency**. A page that calls 100 backends, each fast 99% of the time, hits at least one slow backend on 63% of page loads. The standard trick is a **hedged request**: if a reply is slow, send a second copy elsewhere and take whichever answers first. It is a retry sent before the failure, so it needs a budget too.

### Step 8: Limit how far a failure spreads

- **Cells.** Run many independent copies of the whole stack, each serving a slice of customers. A collapse stays inside one cell.
- **Static stability.** Keep serving with what you already know when a dependency disappears. The data path should not need the control path to be up.
- **Cold caches.** A cache that makes the system ten times faster is load-bearing. Restarting it cold can itself be a trigger.

### A real one: AWS, October 2025

On 19 and 20 October 2025, a failure in Amazon's Northern Virginia region disrupted a large part of the internet for most of a day. Amazon's published summary reads like an index to this track.

- **A [race condition](/distributed-systems/concurrency/threads-and-races/).** DynamoDB's DNS records were managed by automation: a planner that produced plans, and several independent workers that applied them. One worker was delayed and applied a very old plan. At the same moment another worker, having applied a newer plan, deleted old plans as part of clean-up, including the one just applied. The result was an **empty DNS record** for the regional DynamoDB endpoint.
- **A check that went stale.** The delayed worker had checked that its plan was current before the delay, and acted on that check afterwards. It is the paused client from [locks and leases](/distributed-systems/consensus/locks-and-leases/), without a fencing token.
- **No self-repair.** The automation was left in a state it could not recover from, and engineers had to fix the record by hand. That took about three hours.
- **Then the metastable part.** Systems that depended on DynamoDB had fallen behind. When it returned, the service that manages EC2's physical hosts tried to re-establish its leases with all of them at once. The work arrived faster than it could be completed, the leases timed out again, and the system entered what Amazon called congestive collapse. Recovery needed throttling and restarts. Load balancer health checks then misfired on servers whose network setup was still in the backlog, removing healthy capacity. Full recovery took over half a day more.

The trigger was a small race in a control system. The outage was the feedback loops that followed.

## What people get wrong

- **"The server is at 100% CPU, so it is working as hard as it can."** Utilisation measures effort. Goodput measures results. A collapsed server is at full effort producing nothing anyone is waiting for.
- **"A bigger queue makes us more resilient."** A bigger queue is a longer wait. Once the wait exceeds the client's timeout, everything in the queue is already dead, and a larger queue only means more dead work to get through.
- **"Retries make the system more reliable."** For an isolated failure, yes. When the cause of failure is load, each retry is more of the cause. The same mechanism that hides small faults turns a large one into a collapse.
- **"Fix the trigger and the outage ends."** In a metastable failure the trigger is gone within minutes and the outage lasts hours. The thing to break is the feedback loop, usually by shedding load well below normal.
- **"Autoscaling will absorb it."** New capacity arrives in minutes and arrives cold, with empty caches and no connections, into a system whose retry load is three times normal. It can help, and it can also be the next trigger.
- **"Rejecting requests is a failure."** Rejecting some requests quickly is how the rest get served. The alternative is accepting them all and serving none.

## Try it yourself

{% include viz.html type="retry-storm" %}

A queue feeding a server, with clients on the left and a live chart of offered load and goodput.

1. Run at normal load. Goodput equals demand and the queue is empty.
2. Press **Spike** for five seconds, with **naive retries**. Watch the queue fill, goodput fall to zero, and stay there after the spike ends.
3. Try to recover by waiting. Then drag **incoming traffic** down until the system recovers. Note how far below normal you had to go.
4. Reset. Turn on **bounded queue** and **drop expired**, and repeat the spike.
5. Add a **retry budget**. Compare the offered-load line with step 2.

## Build it by hand

You will build a simulation of one service with a queue, clients that time out and retry, and a traffic spike. With no protection it goes down and stays down after the spike has gone. With three small defences it rides the same spike out. Time moves in **ticks**, one loop iteration each.

### Build 1: The service and its limits

```python
def simulate(protect: bool, ticks: int = 60) -> list[int]:
    """One service. Returns the number of requests answered in time, per tick."""
    capacity, timeout, max_attempts, queue_limit = 100, 3, 3, 200
    queue: deque[list[int]] = deque()  # each request: [arrival tick, attempt, client gave up?]
    retries: list[int] = []  # attempt numbers to send at the start of the next tick
    goodput = []
```

The server can answer 100 requests per tick. A client waits 3 ticks and then gives up. Each request is tried at most 3 times. Every request in the queue is a small list: when it arrived, which attempt it is, and whether its client has already given up on it.

`goodput` is the measure that matters: answers that reached a client still waiting for them. A server can be busy every tick and have a goodput of zero.

### Build 2: Traffic, with a spike

```python
    for tick in range(ticks):
        fresh = 400 if 10 <= tick < 15 else 80  # a five-tick spike
        arriving = [1] * fresh + retries
        retries = []
        budget = fresh // 10  # protected clients add at most 10% in retries
```

Normal demand is 80 new requests per tick, comfortably under capacity. For five ticks it jumps to 400. Every tick also receives the retries generated during the previous one. `budget` is set here and used in the next step.

### Build 3: The retry decision

```python
        def maybe_retry(attempt: int) -> None:
            nonlocal budget
            if attempt >= max_attempts:
                return
            if protect:
                if budget == 0:
                    return
                budget -= 1
            retries.append(attempt + 1)
```

A request that has used up its attempts is abandoned. An unprotected client always retries otherwise. A protected client has a **retry budget**: retries may add at most 10% on top of new traffic in any tick, and once the budget is spent, failures are simply reported as failures. `nonlocal budget` lets this inner function change the variable that belongs to the enclosing loop.

### Build 4: Arrivals and load shedding

```python
        for attempt in arriving:
            if protect and len(queue) >= queue_limit:
                maybe_retry(attempt)  # load shedding: say no at once
            else:
                queue.append([tick, attempt, 0])
```

The unprotected server queues everything, with no limit. The protected one has a bounded queue: once it holds 200 requests, new arrivals are refused at once. That is **load shedding**. A fast "no" costs almost nothing, and the client learns immediately instead of after a timeout.

### Build 5: Serving

```python
        served = good = 0
        while queue and served < capacity:
            _, _, gave_up = queue.popleft()
            if gave_up and protect:
                continue  # past its deadline: drop it without doing the work
            served += 1  # an unprotected server does the work regardless
            good += not gave_up
        goodput.append(good)
```

The server takes requests from the front of the queue, oldest first, up to its capacity. Here is the heart of the failure. If a request's client has already given up, the unprotected server does the work anyway, and nobody is listening for the answer. The protected server checks first and drops such requests without spending capacity on them.

`good += not gave_up` adds 1 only for answers someone was still waiting for.

### Build 6: Timeouts feed the loop

```python
        for request in queue:  # clients that have waited `timeout` ticks give up
            if not request[2] and tick - request[0] >= timeout - 1:
                request[2] = 1
                maybe_retry(request[1])
    return goodput
```

Any request that has waited too long is marked as given up, and its client may retry. This is the feedback loop. Slow answers cause timeouts, timeouts cause retries, retries make the queue longer, and a longer queue makes answers slower.

### Build 7: Compare

```python
print(f"{'':27} before  spike  just after  much later")
for protect in (False, True):
    g = simulate(protect)
    label = "shedding + retry budget" if protect else "naive retries"
    print(f"{label:27} {g[5]:6} {g[12]:6} {g[20]:11} {g[59]:11}")
```

Before the spike both versions serve all 80. During it both serve the maximum of 100. Afterwards, the unprotected service answers zero requests in time and is still at zero forty ticks later, under the same 80 per tick it handled easily before. The queue is so long that every request times out before it reaches the front, so all the capacity goes to dead requests, and their retries keep the queue long. This self-sustaining state is a **metastable failure**. The protected service clears its backlog and returns to normal.

### Check it

- Naive: 80, 100, 0, 0. Protected: 80, 100, 100, 80.
- Print `len(queue)` each tick for both. The naive queue should grow and never shrink.
- Remove the spike. Both versions must sit at 80 indefinitely. The system is stable until something pushes it.
- Break it on purpose, one defence at a time: keep the bounded queue and deadline check but remove the retry budget, then the reverse. Find which single defence is enough here, and whether it still is when you double `max_attempts`.

### Take it further

1. Recover the naive system by hand. After the spike, cut `fresh` to a fraction of normal for a few ticks and find how low you must go before goodput returns. Operators do exactly this during real incidents.
2. Serve the queue newest first during overload. Old requests are the ones most likely to have timed out already, so serving the newest raises goodput. Measure it.
3. Add a circuit breaker on the client: after a run of failures, stop sending for a while, then let a single test request through.
4. Add exponential backoff with jitter to retries (each retry waits a random time that grows with the attempt number) and compare the peak offered load with immediate retries.

## In code

A simulation in whole ticks. The server handles 100 requests per tick. Normal traffic is 80. Clients give up after 3 ticks and try up to 3 times.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
every tick:
    arriving = new requests + retries from last tick
    for each arriving request:
        if protected and queue is full: reject now (client may retry, within budget)
        else: add to queue
    serve up to `capacity` requests from the front of the queue:
        if its client already gave up:
            protected:   drop it for free
            unprotected: do the work anyway (wasted)
        else: count it as goodput
    every request still queued after `timeout` ticks:
        its client gives up and may retry
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


def simulate(protect: bool, ticks: int = 60) -> list[int]:
    """One service. Returns the number of requests answered in time, per tick."""
    capacity, timeout, max_attempts, queue_limit = 100, 3, 3, 200
    queue: deque[list[int]] = deque()  # each request: [arrival tick, attempt, client gave up?]
    retries: list[int] = []  # attempt numbers to send at the start of the next tick
    goodput = []
    for tick in range(ticks):
        fresh = 400 if 10 <= tick < 15 else 80  # a five-tick spike
        arriving = [1] * fresh + retries
        retries = []
        budget = fresh // 10  # protected clients add at most 10% in retries

        def maybe_retry(attempt: int) -> None:
            nonlocal budget
            if attempt >= max_attempts:
                return
            if protect:
                if budget == 0:
                    return
                budget -= 1
            retries.append(attempt + 1)

        for attempt in arriving:
            if protect and len(queue) >= queue_limit:
                maybe_retry(attempt)  # load shedding: say no at once
            else:
                queue.append([tick, attempt, 0])

        served = good = 0
        while queue and served < capacity:
            _, _, gave_up = queue.popleft()
            if gave_up and protect:
                continue  # past its deadline: drop it without doing the work
            served += 1  # an unprotected server does the work regardless
            good += not gave_up
        goodput.append(good)

        for request in queue:  # clients that have waited `timeout` ticks give up
            if not request[2] and tick - request[0] >= timeout - 1:
                request[2] = 1
                maybe_retry(request[1])
    return goodput


if __name__ == "__main__":
    print(f"{'':27} before  spike  just after  much later")
    for protect in (False, True):
        g = simulate(protect)
        label = "shedding + retry budget" if protect else "naive retries"
        print(f"{label:27} {g[5]:6} {g[12]:6} {g[20]:11} {g[59]:11}")
```

</div>
</div>

Output:

```text
                            before  spike  just after  much later
naive retries                   80    100           0           0
shedding + retry budget         80    100         100          80
```

The spike ends at tick 15. With naive retries the service is still answering nothing at tick 59, under the same 80 requests per tick it handled easily before. With a bounded queue, dropped expired work and a retry budget, it serves at full capacity through the spike, clears the backlog and returns to normal.

## Where it shows up

- **Every large outage review.** Read public post-incident reports from Amazon, Google, Cloudflare and others with the trigger-and-loop model in mind, and most fit.
- **Client libraries.** gRPC, the AWS SDKs and service meshes such as Envoy implement retry budgets, deadlines and circuit breaking so that applications don't have to.
- **Load shedding in servers.** Mature services measure their own queue time and reject early when it grows.
- **Cell-based architecture.** AWS and others publish detailed guidance on running many small isolated cells so that one bad one stays small.

## The papers

{% include paper.html id="bronson-2021" %}

{% include paper.html id="huang-2022" %}

{% include paper.html id="dean-2013" %}

## Limits

- **Protection has a cost.** Rejected requests are failures too. Shedding load chooses who gets an error. It does not avoid errors.
- **Thresholds are hard to set.** A queue limit or a circuit breaker tuned for yesterday's traffic may trip on today's ordinary peak.
- **Retries at every layer multiply.** Budgets must apply end to end. Three layers retrying three times each is twenty-seven attempts.
- **Health checks can make it worse.** A check that removes slow servers during overload shrinks capacity exactly when it is short, as in the incident above.
- **You find these in production.** Metastable states are hard to predict from design reviews. Load tests that push past capacity and then release, to see whether the system comes back, are the best available probe.

## Check yourself

<details class="check">
<summary>A server is at 100% CPU and its clients see nothing but timeouts. Explain how both can be true.</summary>
<p>The queue holds more work than the client timeout allows. Every request the server finishes was abandoned by its client before the work began. The server is fully busy and its useful output is zero.</p>
</details>

<details class="check">
<summary>Why does a metastable failure not clear when the trigger goes away?</summary>
<p>The trigger only moved the system into the bad state. What keeps it there is a feedback loop, such as timeouts causing retries that keep the queue full. The loop feeds on normal traffic and does not need the trigger.</p>
</details>

<details class="check">
<summary>A page load fans out to 50 services, each of which answers within one second 99% of the time and takes longer for the other 1%. What share of page loads take at least one second?</summary>
<p>The chance that all 50 are fast is 0.99 to the power 50, about 61%. So about 39% of page loads include at least one slow call.</p>
</details>

<details class="check">
<summary>When a service is overloaded, why is rejecting a request immediately better than accepting it into a long queue?</summary>
<p>A rejection costs almost nothing and tells the client the truth at once, so the client can back off or go elsewhere. A queued request consumes memory, waits past its timeout and is then processed for nobody, which takes capacity away from requests that could still succeed.</p>
</details>

<details class="check">
<summary>A service's normal traffic is 1,000 requests a second and clients may retry twice. Compare the worst-case load during a total outage with and without a 10% retry budget.</summary>
<p>Without a budget every request is tried three times: 3,000 a second, on a service that was already failing. With a budget, retries may add at most 10% of normal traffic: 1,100 a second. The budget changes the outcome from "load triples exactly when capacity is lowest" to "load barely moves".</p>
</details>

<details class="check">
<summary>A queue holds 500 requests and the server completes 100 a second. Clients time out after 3 seconds. What share of the server's work is wasted, and what bound on the queue would prevent that?</summary>
<p>A request joining now waits 5 seconds, so its client has gone before it is served. In steady state every completed request is abandoned work: goodput is zero. The queue must hold no more than what can be served within the timeout, here under 300 requests, and in practice much less, with anything beyond that rejected at once.</p>
</details>
