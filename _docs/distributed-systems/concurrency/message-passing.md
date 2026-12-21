---
title: "Message Passing: Actors and Channels"
description: Stop sharing the data and send messages to its one owner instead. Mailboxes, actors, channels, what this removes, what it leaves behind, and why it is the last stop before a distributed system.
kind: concept
level: Intermediate
time: 27 min
as_of: 2026-12
prereqs:
  - /distributed-systems/concurrency/waiting-and-signalling/
next:
  - /distributed-systems/foundations/why-distributed/
papers:
  - hoare-1978
  - armstrong-2003
---

## The problem

Every page in this stage so far has been about protecting data that several threads can reach: with a lock, with a condition variable, with compare-and-swap. Each tool works, and each one is a rule that every piece of code touching the data has to remember. One forgotten lock anywhere brings the bug back.

There is a different way out. A race needs two threads to reach the same data. What if only one thread could reach it at all?

## Building the idea

### Step 1: Give the data one owner

Take a bank account's balance. Instead of letting every thread read and write it under a lock, give it to a single thread. That thread is the only code in the program that ever touches the balance.

No other thread can cause a lost update, because no other thread has access. Nothing needs locking, because nothing is shared.

### Step 2: Everyone else sends a message

Other threads still need deposits to happen. So they ask. Each one puts a **message**, a small piece of data such as `("deposit", 20)`, into a queue that belongs to the owner. The queue is called the owner's **mailbox**.

The owner runs a simple loop: take one message, handle it completely, take the next.

```text
loop:
    message = mailbox.take()        waits if the mailbox is empty
    handle(message)                 runs start to finish before the next one
```

The mailbox is the [bounded buffer](/distributed-systems/concurrency/waiting-and-signalling/) from the previous page, so it is the one place where a lock still exists, hidden inside a library. Your own code has none.

Messages are handled one at a time, so the three steps of "read the balance, add, write it back" can never interleave with another deposit. The mailbox has turned many concurrent requests into a single line.

### Step 3: Actors

Make that pattern the unit a program is built from and you have the **actor model**, proposed by Carl Hewitt in 1973. An **actor** is:

- some private state that nothing else can see,
- a mailbox,
- a handler that processes one message at a time.

While handling a message an actor can do three things: change its own state, send messages to actors whose address it knows, and create new actors. Sending does not wait for an answer. If the sender needs a reply, the receiver sends one back as another message.

Erlang, and Elixir which runs on the same runtime, are built on this, and so is the Akka library for Java and Scala. A running Erlang system commonly has hundreds of thousands of actors, which it calls processes. They are far cheaper than operating system threads.

### Step 4: Channels

The other family names the queue instead of the receiver. A **channel** is a queue that any thread holding it can send to or receive from. The threads are anonymous; the channels are the things you pass around.

```text
results = new channel
start a worker that computes and does:   results.send(answer)
answer = results.receive()               waits until the worker has sent
```

An **unbuffered** channel has no storage: a send waits until a receiver is ready, and the two threads meet for a moment to hand the value over. A **buffered** channel holds up to N items, and a send waits only when it is full, which is backpressure again.

This style is called **CSP**, for communicating sequential processes, after the paper below. Go is the best-known language built on it, and its motto sums up this whole page: "Do not communicate by sharing memory; share memory by communicating."

Actors and channels differ in emphasis and solve the same problem. Pick whichever your language makes natural.

### Step 5: What you have gained

- **No data races on owned state, by construction.** It is not a rule to remember. The other threads simply cannot reach the data.
- **No lock ordering to get wrong.** Your code takes no locks.
- **Reasoning one message at a time.** Inside a handler you can think as if the program had one thread.
- **A natural place to see load.** The length of a mailbox tells you who is falling behind.

### Step 6: What has not gone away

Message passing removes data races. It does not remove concurrency bugs. They move from "which thread ran first" to "which message arrived first".

**Message-order races.** One sender deposits 50 into an empty account and another withdraws 50. If the deposit arrives first, both succeed. If the withdrawal arrives first, it is refused. No memory was corrupted, and the result still depends on timing.

**Check-then-act across messages.** An actor asks "what is the balance?", gets the reply "50", and then sends "withdraw 50". Another message may have been handled in between. The answer was already old when it arrived. The fix is to send one message that does the whole job: "withdraw 50 if you can".

**Deadlock.** Actor A sends a request to B and waits for the reply. B, while handling it, sends a request to A and waits. Neither will ever read its mailbox again. It is the [circular wait](/distributed-systems/concurrency/locks-and-deadlock/) with messages in place of locks.

**Mailboxes that grow without limit.** If messages arrive faster than the owner handles them, an unbounded mailbox grows until memory runs out. Bound it, and decide what a sender does when it is full.

### Step 7: When an actor fails

Shared-memory threads fail together: an error in one can leave shared data half-updated for all the others. An actor's state is private, so when it hits an error it can simply stop, and the damage stops with it.

Erlang turned this into a design rule known as **let it crash**. Do not write code for every possible error inside the actor. Let it die, and have another actor, its **supervisor**, notice and start a fresh one with clean state. The paper below explains why this produces more reliable systems than trying to handle every case.

### Step 8: One step from a distributed system

Look at what an actor program is: independent units with private state, which can only affect each other by sending messages. That is also a description of a set of servers on a network.

On one machine, three things are still quietly on your side.

1. **Messages are never lost.** A send puts the message in the mailbox, every time.
2. **Messages are not delayed for long,** and two messages from the same sender arrive in the order they were sent.
3. **Everything fails together.** If the process dies, every actor dies with it. No actor is left waiting for a reply from a partner that is gone, wondering whether it is dead or slow.

Put the actors on different machines and all three go. A message can be lost, or arrive seconds late, or arrive twice. One machine can die while the others keep running, and from outside a dead machine looks exactly like a slow one.

The rest of this track is about that world. Every tool from this stage returns in it with a new name: locks become [leases](/distributed-systems/consensus/locks-and-leases/), version checks become [fencing tokens](/distributed-systems/consensus/locks-and-leases/) and ballot numbers, "what can another thread see" becomes [consistency models](/distributed-systems/replication/consistency-models/), and the single owner with a mailbox becomes the [leader with a log](/distributed-systems/consensus/replicated-log/).

<div class="callout callout-warn" markdown="1">
**In Python.** Message passing is how Python has long worked around its global lock. `multiprocessing` runs separate processes that share no memory and talk through queues and pipes. `asyncio` runs many tasks on one thread, switching only at an `await`, which is the same idea as the `yield` in this stage's hand-made scheduler. With `asyncio` two tasks can never be in the middle of the same statement at once, but anything that spans an `await` can still be interleaved, so every bug in Step 6 is still possible. For more on the tools themselves, see [Concurrency](/languages/general/detailed-concurrency/) in the Languages track.
</div>

## Try it yourself

{% include viz.html type="actors" %}

An account actor in the middle with its mailbox drawn as a row of envelopes, and two sender actors on either side. You choose which waiting message is delivered next.

1. In **Deposits** mode, both tellers send deposits. Deliver them in any order you like. The balance is always the total.
2. Switch to **Deposit and withdraw**. Deliver the deposit first, then the withdrawal. Both succeed.
3. Reset and deliver the withdrawal first. It is refused. Nothing was corrupted, and the outcome still depended on order.
4. Load **Ask then act**. A sender asks for the balance and then withdraws, in two messages. Deliver the other sender's withdrawal in between.
5. Load **Waiting on each other**. Two actors each send a request and wait for the reply before reading their mailbox. Both mailboxes fill and nothing moves.
6. Set the sender speed above the account's handling speed with the mailbox **Unbounded**, and watch it grow. Then set a limit of 4.

## Build it by hand

You will build a small actor system in about 50 lines: actors with private state, a mailbox for each, a `send` function, and a scheduler that decides which message is delivered next. There are no threads and no locks in it.

### Build 1: What a message is

```python
Message = tuple[str, int]  # (what to do, amount)
Send = Callable[[str, Message], None]
```

A message is a pair: a word saying what to do, and an amount. `Send` is the type of the function an actor uses to send one: it takes the name of the receiving actor and the message.

### Build 2: An actor that owns a balance

```python
class Account:
    """An actor. Only its own handler ever touches `balance`."""

    def __init__(self, balance: int) -> None:
        self.balance = balance
        self.refused = 0

    def handle(self, message: Message, send: Send) -> None:
        kind, amount = message
        if kind == "deposit":
            self.balance += amount
        elif kind == "withdraw":
            if self.balance >= amount:
                self.balance -= amount
            else:
                self.refused += 1
```

`balance` is touched in exactly one place, `handle`, and `handle` deals with a single message. That is the whole safety argument. A withdrawal checks and subtracts inside the same call, so nothing can come between the check and the act.

### Build 3: An actor that sends requests

```python
class Teller:
    """An actor that sends its requests to the account one at a time."""

    def __init__(self, name: str, requests: list[Message]) -> None:
        self.name = name
        self.requests = requests

    def handle(self, message: Message, send: Send) -> None:
        if self.requests:
            send("account", self.requests.pop(0))
            send(self.name, ("continue", 0))  # an actor only acts on a message, so send myself one
```

An actor only runs when it receives a message. So to do a list of things one at a time, the teller sends one request to the account and then sends *itself* a note to continue. Between the two, other actors get a turn. This is how a long job is written without ever blocking.

### Build 4: Mailboxes and `send`

```python
def run(actors: dict[str, Account | Teller], seed: int) -> None:
    rng = random.Random(seed)
    mailboxes: dict[str, deque[Message]] = {name: deque() for name in actors}

    def send(to: str, message: Message) -> None:
        mailboxes[to].append(message)
```

One queue per actor. `send` only appends. It does not wait and it returns nothing, which is what "asynchronous" means for a message: the sender carries on without knowing when, or whether, the message is handled.

### Build 5: The scheduler

```python
    for name, actor in actors.items():
        if isinstance(actor, Teller):
            send(name, ("start", 0))  # wake each teller up
    while any(mailboxes.values()):
        name = rng.choice([n for n, box in mailboxes.items() if box])  # the scheduler's decision
        actors[name].handle(mailboxes[name].popleft(), send)  # one message, start to finish
```

Each teller gets a first message to wake it up. Then the loop runs for as long as any mailbox holds something: choose one actor that has mail, take its oldest message, and let it handle that message from start to finish. The random choice stands in for everything you do not control in a real system. Messages from one sender stay in order, because a mailbox is a queue. Messages from different senders can be handled in either order.

### Build 6: A hundred deposits

```python
balances: Counter[int] = Counter()
for seed in range(1000):
    account = Account(0)
    run({"account": account, "t1": Teller("t1", [("deposit", 1)] * 50), "t2": Teller("t2", [("deposit", 1)] * 50)}, seed)
    balances[account.balance] += 1
print("100 deposits from two tellers, 1000 schedules, final balances:", dict(balances))
```

### Build 7: The race that is left

```python
refusals: Counter[int] = Counter()
for seed in range(1000):
    account = Account(0)
    run({"account": account, "payer": Teller("payer", [("deposit", 50)]), "shopper": Teller("shopper", [("withdraw", 50)])}, seed)
    refusals[account.refused] += 1
print(f"deposit 50 and withdraw 50 from two senders: withdrawal refused in {refusals[1]} of 1000 schedules")
```

### Check it

- The balance is 100 in all 1,000 schedules of the first experiment.
- In the second, the withdrawal is refused in roughly half. Every run with the same seed gives the same result, so a failing schedule can be replayed.
- Break it on purpose: split the withdrawal into two messages. The shopper sends `("balance?", 0)`, the account replies with the balance, and the shopper sends `("withdraw", ...)` only if the reply was enough, with the account no longer checking. Add a second shopper and find a seed that drives the balance below zero.

### Take it further

1. Add replies. Let a message carry the sender's name, and have the account answer every request with `("ok", balance)` or `("refused", balance)`.
2. Bound the mailboxes. When the account's mailbox holds 4 messages, a teller's send must fail, and the teller should try again on its next turn. Check that the final balance is still right.
3. Build the deadlock: two actors that each send a request and then ignore everything except the reply. Make the scheduler report "no actor can make progress" when it happens.
4. Add a supervisor. Make the account raise an exception on a negative amount, catch it in the scheduler, tell the supervisor actor, and have it create a fresh account. Decide what should happen to the messages that were waiting in the old mailbox.
5. Now make the scheduler hostile: let it drop a message one time in ten, or deliver one twice. Watch the first experiment stop giving 100. Fixing that is the subject of the [next stage](/distributed-systems/foundations/retries-and-idempotency/).
6. Rewrite the program with `asyncio`, using an `asyncio.Queue` as each mailbox and one task per actor, or in Go with a goroutine and a channel per actor.

## In code

The program builds a tiny actor system: mailboxes, a `send` function and a scheduler that delivers one message at a time in random order. It runs 100 deposits from two tellers, then a deposit and a withdrawal from two senders, 1,000 schedules each.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
send(to, message):
    append message to to's mailbox

run:
    while any mailbox has a message:
        pick an actor with a waiting message       the scheduler's choice
        take the oldest message from its mailbox
        let the actor handle it, start to finish

account.handle(message):
    deposit:   balance = balance + amount
    withdraw:  if balance >= amount: balance = balance - amount
               otherwise count a refusal
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from collections import Counter, deque
from collections.abc import Callable

Message = tuple[str, int]  # (what to do, amount)
Send = Callable[[str, Message], None]


class Account:
    """An actor. Only its own handler ever touches `balance`."""

    def __init__(self, balance: int) -> None:
        self.balance = balance
        self.refused = 0

    def handle(self, message: Message, send: Send) -> None:
        kind, amount = message
        if kind == "deposit":
            self.balance += amount
        elif kind == "withdraw":
            if self.balance >= amount:
                self.balance -= amount
            else:
                self.refused += 1


class Teller:
    """An actor that sends its requests to the account one at a time."""

    def __init__(self, name: str, requests: list[Message]) -> None:
        self.name = name
        self.requests = requests

    def handle(self, message: Message, send: Send) -> None:
        if self.requests:
            send("account", self.requests.pop(0))
            send(self.name, ("continue", 0))  # an actor only acts on a message, so send myself one


def run(actors: dict[str, Account | Teller], seed: int) -> None:
    rng = random.Random(seed)
    mailboxes: dict[str, deque[Message]] = {name: deque() for name in actors}

    def send(to: str, message: Message) -> None:
        mailboxes[to].append(message)

    for name, actor in actors.items():
        if isinstance(actor, Teller):
            send(name, ("start", 0))  # wake each teller up
    while any(mailboxes.values()):
        name = rng.choice([n for n, box in mailboxes.items() if box])  # the scheduler's decision
        actors[name].handle(mailboxes[name].popleft(), send)  # one message, start to finish


if __name__ == "__main__":
    balances: Counter[int] = Counter()
    for seed in range(1000):
        account = Account(0)
        run({"account": account, "t1": Teller("t1", [("deposit", 1)] * 50), "t2": Teller("t2", [("deposit", 1)] * 50)}, seed)
        balances[account.balance] += 1
    print("100 deposits from two tellers, 1000 schedules, final balances:", dict(balances))

    refusals: Counter[int] = Counter()
    for seed in range(1000):
        account = Account(0)
        run({"account": account, "payer": Teller("payer", [("deposit", 50)]), "shopper": Teller("shopper", [("withdraw", 50)])}, seed)
        refusals[account.refused] += 1
    print(f"deposit 50 and withdraw 50 from two senders: withdrawal refused in {refusals[1]} of 1000 schedules")
```

</div>
</div>

Output:

```text
100 deposits from two tellers, 1000 schedules, final balances: {100: 1000}
deposit 50 and withdraw 50 from two senders: withdrawal refused in 497 of 1000 schedules
```

A hundred deposits give 100 in every schedule, with no lock in the program. The second line is the race that remains: about half the time the withdrawal arrives before the money does.

## The papers

{% include paper.html id="hoare-1978" %}

Hoare proposed that input and output between processes should be a basic building block of programming, as fundamental as assignment or a loop. A program is a set of sequential processes with no shared variables. They interact only by one sending and another receiving, and both wait until the other is ready. He showed that the classic problems of the time, including the bounded buffer and the dining philosophers, come out short and clear in this style. Go's channels and `select` statement follow it closely, forty years later. Notice that this is the same Hoare who wrote the monitors paper four years earlier: he had worked on both sides of the shared-memory question.

{% include paper.html id="armstrong-2003" %}

Joe Armstrong's thesis explains the thinking behind Erlang, built at Ericsson for telephone exchanges that were not allowed to stop. Its starting point is that software will always contain errors, so a reliable system must keep working when part of it fails. From that he derives the rules: processes share nothing, so one cannot corrupt another; they communicate only by messages; a process that hits an error should die at once; and other processes, arranged in a tree of supervisors, detect the death and restart it. He reports on a production switch of over a million lines of Erlang built this way. The thesis is long but very readable, and chapters 2 and 4 carry the argument.

## Where it shows up

- **Erlang and Elixir systems,** including WhatsApp's servers and the RabbitMQ message broker.
- **Go services,** where goroutines connected by channels are the standard way to structure a program.
- **User interfaces and JavaScript.** One thread owns the screen, and everything else posts events to its queue. A browser's event loop is a mailbox.
- **Redis** handles commands on a single thread, one after another, which is why its operations need no locks.
- **Microservices.** Services that own their data and talk through requests or a message queue are actors at a larger size, with all of Step 6's problems.
- **The replicated state machine** at the centre of [Paxos and Raft](/distributed-systems/consensus/replicated-log/) is one owner applying one message at a time.

## Limits

- **Copying costs.** A message is usually copied from sender to receiver. For large data, sharing memory under a lock can be much faster.
- **A reply is no longer a return value.** Asking a question and getting the answer takes two messages and some bookkeeping to match them up.
- **Harder to follow.** The path of one request is spread across several handlers and mailboxes, and a debugger's call stack shows only the current one.
- **Order between senders is not defined.** Two messages from the same sender stay in order. Messages from different senders can arrive either way round.
- **One owner is one bottleneck.** Everything that touches the account waits in a single line. Going faster means splitting the data between several owners, which is [partitioning](/distributed-systems/scaling/partitioning/).

## Check yourself

<details class="check">
<summary>Why can two tellers sending deposits to an account actor never lose an update, with no lock in the program?</summary>
<p>Only the account's handler touches the balance, and it handles one message completely before taking the next. The read, add and write of one deposit cannot interleave with another's.</p>
</details>

<details class="check">
<summary>An actor asks for the balance, receives 50, then sends "withdraw 50", and the withdrawal is refused. What happened, and how should the request be redesigned?</summary>
<p>Another withdrawal was handled between the two messages, so the answer was out of date. Send a single message that checks and acts inside one handler: "withdraw 50 if the balance allows".</p>
</details>

<details class="check">
<summary>Two actors each send the other a request and wait for the reply before handling anything else. What happens?</summary>
<p>Deadlock. Each is waiting for a reply that the other will only send after handling the request sitting in its mailbox, which it will not read while it waits.</p>
</details>

<details class="check">
<summary>Name the three things a single machine guarantees about messages between actors that a network does not.</summary>
<p>A sent message is always delivered. It arrives promptly and in order from any one sender. And all the actors fail together, so none is left waiting on a dead partner. Across machines, messages can be lost, late or duplicated, and one machine can die alone.</p>
</details>
