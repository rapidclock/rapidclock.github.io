---
title: "Message Passing: Actors and Channels"
description: Stop sharing the data and send messages to its one owner instead. Mailboxes, actors, channels, what this removes, what it leaves behind, and why it is the last stop before a distributed system.
kind: concept
level: Intermediate
time: 68 min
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

The mailbox is the [bounded buffer](/distributed-systems/concurrency/waiting-and-signalling/) from earlier in this stage, with or without the bound, so it is the one place where a lock still exists, hidden inside a library. Your own code has none.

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

This style is called **CSP**, for communicating sequential processes, after the paper below. (In the paper, the processes still call each other by name, and channels are mentioned as an alternative.) Go is the best-known language built on it, and its motto sums up this whole page: "Do not communicate by sharing memory; instead, share memory by communicating."

Actors and channels differ in emphasis and solve the same problem. Pick whichever your language makes natural. When to use either of them in place of a lock is a different question, and Step 8 is about it.

### Step 5: What you have gained

- **No data races on owned state.** The other threads simply cannot reach the data. In Erlang, the language sees to it. In Go, Java and Python, one rule is left to remember: [what you have sent is no longer yours](#more-pitfalls-in-short).
- **No lock ordering to get wrong.** Your code takes no locks.
- **Reasoning one message at a time.** Inside a handler you can think as if the program had one thread.
- **A natural place to see load.** The length of a mailbox tells you who is falling behind.

### Step 6: What has not gone away

Message passing removes data races. It does not remove concurrency bugs. They move from "which thread ran first" to "which message arrived first".

**Message-order races.** One sender deposits 50 into an empty account and another withdraws 50. If the deposit arrives first, both succeed. If the withdrawal arrives first, it is refused. No memory was corrupted, and the result still depends on timing.

**Check-then-act across messages.** An actor asks "what is the balance?", gets the reply "50", and then sends "withdraw 50". Another message may have been handled in between. The answer was already old when it arrived. The fix is to send one message that does the whole job: "withdraw 50 if you can".

**Deadlock.** Actor A sends a request to B and waits for the reply. B, while handling it, sends a request to A and waits. Neither will ever read its mailbox again. It is the [circular wait](/distributed-systems/concurrency/locks-and-deadlock/) with messages in place of locks.

**Mailboxes that grow without limit.** If messages arrive faster than the owner handles them, an unbounded mailbox grows until memory runs out. (Erlang's mailboxes have no bound, and Akka's have none by default.) Bound it, and decide what a sender does when it is full. If it waits, look for circles: two actors that write into each other's full mailboxes stand still for ever, and neither has asked the other anything.

### Step 7: When an actor fails

Shared-memory threads fail together: an error in one can leave shared data half-updated for all the others. An actor's state is private, so when it hits an error it can simply stop, and the damage stops with it.

Erlang turned this into a design rule known as **let it crash**. Do not write code for every possible error inside the actor. Let it die, and have another actor, its **supervisor**, notice and start a fresh one with clean state. The paper below explains why this produces more reliable systems than trying to handle every case.

"Clean state" has a price. A fresh account actor starts with a balance of 0, and nobody wants to explain that to a customer. So what must survive a crash does not live only inside the actor. It is written down outside, in a database or in a log of everything that happened, and the new actor reads it before it begins to work. Exercise 4 does this.

### Step 8: Lock, version, queue or owner?

This stage has shown four large ways to keep threads from hurting each other, and a few small ones. Before you choose one, ask whether you need any. Data that never changes needs no protection, and neither does data that only one thread can see. If each worker can collect its own results and somebody adds them up at the end, that is the best design of all.

If the data has to be shared, look at how it is used:

| What you see | Take | Because |
| --- | --- | --- |
| A few quick lines read and change it, inside one program | a [lock](/distributed-systems/concurrency/locks-and-deadlock/) | It is the simplest tool, and everybody can read it. |
| A person, a slow call or another machine stands between the read and the write, or the data is in a database | a check at the moment of writing: a [version number](/distributed-systems/concurrency/atomics-and-cas/), or one statement that tests and changes, such as `UPDATE ... WHERE free > 0` | Nobody waits while somebody thinks. A collision is noticed and repaired. |
| One part produces work and another part does it | a [bounded queue](/distributed-systems/concurrency/waiting-and-signalling/) | Each works at its own speed, and a full queue slows the faster one down. |
| Many rules guard one piece of state, or the thing itself can do only one job at a time, such as a printer or a connection | an owner with a mailbox | All the rules stand in one place, in one handler, in order. |
| Everybody only adds to a number | an atomic add, or a counter for each thread | There is nothing to check. |
| At most so many may do it at once: five calls to a supplier, ten connections | a [semaphore](/distributed-systems/concurrency/waiting-and-signalling/#step-6-semaphores) | It counts free places, and whoever finds none waits. |
| Many read a table that changes now and then | a finished object, [published with one assignment](/distributed-systems/concurrency/memory-visibility/#at-work-a-stop-flag-and-settings-that-change) | The readers need no lock. |
| One thread has to tell the others "stop" or "it is ready" | an `Event`, on the same page | It is a flag with the waiting built in. |
| If it is running already, the second one should go away | a lock that is [asked without waiting](/distributed-systems/concurrency/locks-and-deadlock/#if-it-is-running-already-do-i-wait-or-do-i-go-away) | A plain lock can only wait. |

When two of the first four fit, take the one higher up in the table. A lock around three quick lines is not a mistake, and turning it into an actor makes the program longer without making it safer.

Now choose yourself. Every one of these programs has more than one thread, and none of them tells you what it needs.

{% include drill.html id="ds-con-which" %}

### Step 9: One step from a distributed system

Look at what an actor program is: independent units with private state, which can only affect each other by sending messages. That is also a description of a set of servers on a network.

On one machine, three things are still quietly on your side.

1. **No message is lost on the way.** A send puts it in the mailbox, as long as the receiver is alive and has room.
2. **Messages are not delayed for long,** and two messages from the same sender arrive in the order they were sent.
3. **A failure is never a mystery.** If one actor dies, the runtime knows it, and tells its supervisor and everybody who has asked to be told. If the whole process dies, every actor dies with it. Whoever waits for a reply can find out whether the partner is dead or only slow.

Put the actors on different machines and all three go. A message can be lost, or arrive seconds late, or arrive twice. One machine can die while the others keep running, and from outside a dead machine looks exactly like a slow one.

The rest of this track is about that world. Every tool from this stage returns in it with a new name: locks become [leases](/distributed-systems/consensus/locks-and-leases/), version checks become [fencing tokens](/distributed-systems/consensus/locks-and-leases/) and ballot numbers, "what can another thread see" becomes [consistency models](/distributed-systems/replication/consistency-models/), and the single owner with a mailbox becomes the [leader with a log](/distributed-systems/consensus/replicated-log/).

<div class="callout callout-warn" markdown="1">
**In Python.** Message passing is how Python has long worked around its global lock. `multiprocessing` runs separate processes that share no memory and talk through queues and pipes. `asyncio` runs many tasks on one thread, switching only at an `await`, which is the same idea as the `yield` in this stage's hand-made scheduler. Between two `await`s nobody interrupts a task. Across an `await` anything can happen, even inside a single statement: when 2,000 tasks each ran `total += await f()`, and `f` waited for something, the total was 1 at the end instead of 2,000. All of them had read the old total, a zero, before the wait. So every bug in Step 6 is still possible, and [At work](#at-work-an-owner-in-asyncio) shows the usual one with its repair. For more on the tools themselves, see [Concurrency](/languages/general/detailed-concurrency/) in the Languages track.
</div>

## What people get wrong

- **"No shared memory means no race conditions."** It means no *data* races. An answer that is out of date by the time you act on it is still a race, and "ask for the balance, then withdraw" has one however the messages are sent.
- **"Actors cannot deadlock."** Two actors that each wait for the other's reply before reading their mailbox are deadlocked exactly as two threads with two locks are.
- **"A mailbox can absorb any amount of work."** An unbounded mailbox is an unbounded queue, with the same failure: a slow actor accumulates messages until memory runs out. Bounded channels push back, and unbounded mailboxes need another form of flow control.
- **"Message passing is slower than locks, so use locks."** Copying a message costs something. So does every thread queueing on one lock. The useful question is which design you can still reason about when it has grown.
- **"Catch every error and carry on."** A process in an unknown state does more damage than a dead one. Letting it die and having a supervisor restart it from a known state is simpler and, in practice, more reliable.
- **"Actors on one machine are already a distributed system."** One step short. On one machine a message to a living actor always arrives, in order, and the runtime knows at once when an actor has died. Take those three guarantees away and you have the rest of this track.

## Try it yourself

{% include viz.html type="actors" %}

An account actor in the middle with its mailbox drawn as a row of envelopes, and two sender actors on either side. You choose which waiting message is delivered next.

1. In **Deposits** mode, both tellers send deposits. Deliver them in any order you like. The balance is always the total.
2. Switch to **Deposit and withdraw**. Deliver the deposit first, then the withdrawal. Both succeed.
3. Reset and deliver the withdrawal first. It is refused. Nothing was corrupted, and the outcome still depended on order.
4. Load **Ask then act**. A sender asks for the balance and then withdraws, in two messages. Deliver the other sender's withdrawal in between.
5. Load **Waiting on each other**. Two actors each send a request and wait for the reply before reading their mailbox. Both mailboxes fill and nothing moves.
6. Go back to **Deposits** and set the sender speed to 2 or more, with the mailbox **Unbounded**. Deliver one message, then press **Handle next message** a few times, and watch the mailbox grow. Then set a limit of 4 and do the same.

## Build it by hand

You will build a small actor system: actors with private state, a mailbox for each, a `send` function, and a scheduler that decides whose message is handled next. There are no threads and no locks in it.

### Build 1: What a message is

```python
import random
from collections import Counter, deque
from collections.abc import Callable
from typing import NamedTuple


class Message(NamedTuple):
    what: str
    amount: int = 0
    sender: str = ""  # who gets the answer


Send = Callable[[str, Message], None]
```

A message says what to do, with an amount, and carries the name of its sender if the sender wants an answer. `Send` is the type of the function that an actor uses to send one: it takes the name of the receiving actor and the message.

### Build 2: An actor that owns a balance

```python
class Account:
    """An actor. Only its own handler ever touches `balance`."""

    def __init__(self, balance: int) -> None:
        self.balance = balance
        self.refused = 0

    def handle(self, message: Message, send: Send) -> None:
        if message.what == "deposit":
            self.balance += message.amount
        elif message.what == "withdraw":
            if self.balance >= message.amount:
                self.balance -= message.amount
            else:
                self.refused += 1
        elif message.what == "balance?":
            send(message.sender, Message("balance", self.balance))
```

`balance` is touched in exactly one place, `handle`, and `handle` deals with a single message. That is the whole safety argument. A withdrawal checks and subtracts inside the same call, so nothing can come between the check and the act. A question is answered with a message of its own.

### Build 3: An actor that sends requests

```python
class Teller:
    """An actor that sends its requests to the account one at a time."""

    def __init__(self, name: str, requests: list[Message]) -> None:
        self.name = name
        self.requests = list(requests)

    def handle(self, message: Message, send: Send) -> None:
        if self.requests:
            send("account", self.requests.pop(0))
            send(self.name, Message("continue"))  # a note to myself, so that I get another turn
```

An actor only runs when it receives a message. So to do a list of things one at a time, the teller sends one request to the account and then sends *itself* a note to continue. Between the two, other actors get a turn. This is how a long job is written without ever blocking.

### Build 4: An actor that asks first

```python
class Shopper:
    """An actor that asks for the balance first, and withdraws only if it was enough."""

    def __init__(self, name: str) -> None:
        self.name = name

    def handle(self, message: Message, send: Send) -> None:
        if message.what == "start":
            send("account", Message("balance?", sender=self.name))
        elif message.what == "balance" and message.amount >= 50:
            send("account", Message("withdraw", 50))
```

This one looks careful. It asks for the balance, waits for the answer, and withdraws only if the money is there. Step 6 has already told you what is wrong with it.

### Build 5: Mailboxes and the scheduler

```python
def run(actors: dict, seed: int) -> None:
    rng = random.Random(seed)
    mailboxes = {name: deque([Message("start")]) for name in actors}

    def send(to: str, message: Message) -> None:
        mailboxes[to].append(message)

    while any(mailboxes.values()):
        name = rng.choice([n for n, box in mailboxes.items() if box])  # the scheduler's decision
        actors[name].handle(mailboxes[name].popleft(), send)  # one message, start to finish
```

Each actor has a mailbox, a queue that is a `deque`: a list that is quick at both ends. Every mailbox begins with a "start" message to wake its actor up. The account ignores it.

`send` only appends. It does not wait and it returns nothing, which is what "asynchronous" means for a message: the sender carries on without knowing when, or whether, the message is handled.

Then the loop runs for as long as any mailbox holds something. It chooses one actor that has mail, takes its oldest message, and lets it handle that message from start to finish. The random choice stands in for everything you do not control in a real system. Messages from one sender stay in order, because a mailbox is a queue. Messages from different senders can be handled in either order.

### Build 6: A hundred deposits

```python
finals = Counter()
for seed in range(1000):
    account, ones = Account(0), [Message("deposit", 1)] * 50
    run({"account": account, "t1": Teller("t1", ones), "t2": Teller("t2", ones)}, seed)
    finals[account.balance] += 1
print("100 deposits from two tellers, final balances:", dict(finals))
```

### Build 7: The two races that are left

```python
refused = 0
for seed in range(1000):
    account = Account(0)
    payer = Teller("payer", [Message("deposit", 50)])
    buyer = Teller("buyer", [Message("withdraw", 50)])
    run({"account": account, "payer": payer, "buyer": buyer}, seed)
    refused += account.refused
print(f"deposit 50 and withdraw 50: refused in {refused} of 1000 schedules")
```

```python
refused = 0
for seed in range(1000):
    account = Account(50)
    run({"account": account, "ann": Shopper("ann"), "ben": Shopper("ben")}, seed)
    refused += account.refused
print(f"told that 50 are there, and refused all the same: {refused} of 1000 schedules")
```

### Check it

- The balance is 100 in all 1,000 schedules of the first experiment.
- In the second, the withdrawal is refused in roughly half. Every run with the same seed gives the same result, so a failing schedule can be replayed.
- In the third, both shoppers were told that 50 are there in most schedules, and only one of them gets the money. The account still checks, so nothing worse happens than a disappointed shopper.
- Break it on purpose: let the account trust the shopper, who has checked already. Replace the `if` and `else` under "withdraw" by the single line `self.balance -= message.amount`. Now the balance goes below zero in 840 of 1,000 schedules, without a data race anywhere. The check has to stand where the data is.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Which answer belongs to which question?** A customer sends three withdrawals of 10, 20 and 30 at once to an account that holds 40, and wants to know what became of each. Another customer withdraws 10 in between. Let the account answer, and find a way to match the answers to the wishes. (In all 1,000 schedules: 10 ok, 20 ok, 30 refused)
2. **A mailbox with a limit.** The account's mailbox holds at most 4 messages. `send` returns `False` when it is full. What does a teller have to do then? (If it tries again on its next turn: always 100. If it does not: between 29 and 75)
3. **Two actors that wait for each other.** Each is told to start, notes that down, and on its next turn sends a request to the other. From then on it reads nothing but the reply. Let the scheduler report when no actor can go on. (Stuck in four to five of ten schedules, depending on how your scheduler picks the next message. When they keep answering while they wait: never)
4. **A supervisor.** Let the account fail with an error on a negative amount. Catch it in the scheduler, and put a fresh account in its place. Where does the money go, and how do you save it? (100 good deposits, and a bad one in the middle of one teller's list, leave 25 to 67. With a journal outside the actor, always 100)
5. **A hostile network.** Let each deposit be lost one time in ten, then arrive twice one time in ten, then both. (On average 90, 110 and 100. But with both, exactly 100 only in about one run of ten.) Repairing this is the subject of the [next stage](/distributed-systems/foundations/retries-and-idempotency/)
6. **Repairs in asyncio.** Repair `withdraw` from [At work](#at-work-an-owner-in-asyncio) in two more ways, by reserving first and with an `asyncio.Lock`. Then find out what a `threading.Lock` does there. Use `lock.acquire(timeout=1)`, or your program will hang. (10 payments and 0 left, both times. With the wrong lock, the second task waits a full second for nothing)

<details class="check" markdown="1">
<summary>Hints for 3 and 4</summary>

- **3:** If the waiting actor simply takes other messages out and ignores them, the mailboxes run empty and `run` ends without a word. So give each actor a method `accepts(message)`, let the scheduler choose only among accepted messages, and leave the rest in their mailboxes. If there are messages and none is accepted, nobody can go on.
- **4:** Put the call of `handle` into `try` and `except ValueError`. For the second half, let the account write every good deposit into a list that belongs to somebody else, before it changes its balance.

</details>

<details class="check" markdown="1">
<summary>Solution 1: which answer belongs to which question?</summary>

```python
# Goes below the program from "In code".
class NumberedMessage(NamedTuple):
    what: str
    amount: int = 0
    sender: str = ""
    number: int = 0  # chosen by the sender, and sent back with the answer


class AnsweringAccount:
    def __init__(self, balance: int) -> None:
        self.balance = balance

    def handle(self, m, send: Send) -> None:
        if m.what == "withdraw":
            enough = self.balance >= m.amount
            if enough:
                self.balance -= m.amount
            answer = "ok" if enough else "refused"
            send(m.sender, NumberedMessage(answer, number=m.number))


class Customer:
    def __init__(self, name: str, wishes: list[int]) -> None:
        self.name, self.open = name, dict(enumerate(wishes))
        self.answers: dict[int, str] = {}  # amount -> what became of it

    def handle(self, m, send: Send) -> None:
        if m.what == "start":
            for number, amount in self.open.items():
                wish = NumberedMessage("withdraw", amount, self.name, number)
                send("account", wish)
        else:
            self.answers[self.open.pop(m.number)] = m.what


if __name__ == "__main__":
    outcomes = Counter()
    for seed in range(1000):
        ann, ben = Customer("ann", [10, 20, 30]), Customer("ben", [10])
        run({"account": AnsweringAccount(40), "ann": ann, "ben": ben}, seed)
        outcomes[str(ann.answers)] += 1
    for answers, times in outcomes.most_common():
        print(times, answers)
```

```text
1000 {10: 'ok', 20: 'ok', 30: 'refused'}
```

Ann always learns what became of each wish. Ben's withdrawal comes at any point among hers, but 40 is enough for his 10 and her first two in every order. Her 30 never fits.

The number that is chosen by the sender and comes back with the answer returns in the next stage. On a network it will also be the way to recognise a request that arrives [twice](/distributed-systems/foundations/retries-and-idempotency/).

</details>

<details class="check" markdown="1">
<summary>Solution 2: a mailbox with a limit</summary>

```python
# Goes below the program from "In code".
class PatientTeller:
    def __init__(self, name: str, todo: int, again: bool) -> None:
        self.name, self.todo, self.again = name, todo, again

    def handle(self, message: Message, send) -> None:
        if self.todo:
            if send("account", Message("deposit", 1)) or not self.again:
                self.todo -= 1
            send(self.name, Message("continue"))


def run_bounded(actors: dict, seed: int, limit: int) -> int:
    rng, fullest = random.Random(seed), 0
    boxes = {name: deque([Message("start")]) for name in actors}

    def send(to: str, message: Message) -> bool:
        nonlocal fullest
        if to == "account" and len(boxes[to]) >= limit:
            return False
        boxes[to].append(message)
        fullest = max(fullest, len(boxes["account"]))
        return True

    while any(boxes.values()):
        name = rng.choice([n for n, box in boxes.items() if box])
        actors[name].handle(boxes[name].popleft(), send)
    return fullest


if __name__ == "__main__":
    for limit, again in ((10_000, True), (4, True), (4, False)):
        finals, fullest = [], 0
        for seed in range(1000):
            account = Account(0)
            team = {n: PatientTeller(n, 50, again) for n in ("t1", "t2")}
            used = run_bounded({"account": account, **team}, seed, limit)
            fullest = max(fullest, used)
            finals.append(account.balance)
        print(f"limit {limit:6}, try again {again!s:5}: up to {fullest} waiting, "
              f"balance {min(finals)} to {max(finals)}")
```

```text
limit  10000, try again True : up to 75 waiting, balance 100 to 100
limit      4, try again True : up to 4 waiting, balance 100 to 100
limit      4, try again False: up to 4 waiting, balance 29 to 75
```

A limit alone loses deposits. The sender has to look at the answer of `send` and act on it. Trying again on the next turn is right for a teller. Somebody else might tell the customer, or drop the least important message. (`nonlocal fullest` tells Python that the inner function changes the variable `fullest` of the function around it, and doesn't make a new one of its own.)

</details>

<details class="check" markdown="1">
<summary>Solution 3: two actors that wait for each other</summary>

```python
# Goes below the program from "In code".
class Partner:
    def __init__(self, name: str, other: str, stubborn: bool) -> None:
        self.name, self.other, self.stubborn = name, other, stubborn
        self.waiting = self.done = False

    def accepts(self, message: Message) -> bool:
        """A stubborn partner reads nothing but the reply it waits for."""
        return not (self.stubborn and self.waiting) or message.what == "reply"

    def handle(self, message: Message, send: Send) -> None:
        if message.what == "start":
            send(self.name, Message("ask"))  # a note to itself: on my next turn
        elif message.what == "ask":
            self.waiting = True
            send(self.other, Message("request", sender=self.name))
        elif message.what == "request":
            send(message.sender, Message("reply"))
        elif message.what == "reply":
            self.waiting, self.done = False, True


def run_choosy(actors: dict, seed: int) -> str:
    rng = random.Random(seed)
    boxes = {name: [Message("start")] for name in actors}
    while any(boxes.values()):
        ready = [
            (name, message)
            for name, box in boxes.items()
            for message in box
            if actors[name].accepts(message)
        ]
        if not ready:
            return "no actor can make progress"
        name, message = rng.choice(ready)
        boxes[name].remove(message)
        actors[name].handle(message, lambda to, m: boxes[to].append(m))
    return "both done" if all(a.done for a in actors.values()) else "?"


if __name__ == "__main__":
    for stubborn in (True, False):
        ends = Counter()
        for seed in range(1000):
            a, b = Partner("a", "b", stubborn), Partner("b", "a", stubborn)
            ends[run_choosy({"a": a, "b": b}, seed)] += 1
        print(f"stubborn {stubborn!s:5}:", dict(ends))
```

```text
stubborn True : {'no actor can make progress': 385, 'both done': 615}
stubborn False: {'both done': 1000}
```

The stubborn pair is stuck in only part of the runs. If one partner answers before it has asked anything itself, all goes well, and that makes such a bug hard to find. (Did yours get stuck every time? Then your actors send the request at once when they start, and there is no moment in between.) The cure is the second line: go on answering requests while you wait for your own reply. In a real system you would also give the wait a time limit.

</details>

<details class="check" markdown="1">
<summary>Solution 4: a supervisor, and what must survive</summary>

```python
# Goes below the program from "In code".
class FragileAccount(Account):
    """Dies of a bad message. Notes every deposit in a journal outside."""

    def __init__(self, journal: list[int], replay: bool) -> None:
        super().__init__(sum(journal) if replay else 0)
        self.journal = journal

    def handle(self, message: Message, send: Send) -> None:
        if message.what == "deposit":
            if message.amount < 0:
                raise ValueError("negative amount")
            self.journal.append(message.amount)
        super().handle(message, send)


def run_supervised(seed: int, replay: bool) -> int:
    rng, journal = random.Random(seed), []
    good, bad = [Message("deposit", 1)] * 25, [Message("deposit", -5)]
    actors = {
        "account": FragileAccount(journal, replay),
        "t1": Teller("t1", good + bad + good),
        "t2": Teller("t2", good + good),
    }
    boxes = {name: deque([Message("start")]) for name in actors}
    while any(boxes.values()):
        name = rng.choice([n for n, box in boxes.items() if box])
        message = boxes[name].popleft()
        try:
            actors[name].handle(message, lambda to, m: boxes[to].append(m))
        except ValueError:  # the supervisor: put a fresh actor in its place
            actors[name] = FragileAccount(journal, replay)
    return actors["account"].balance


if __name__ == "__main__":
    for replay in (False, True):
        ends = [run_supervised(seed, replay) for seed in range(1000)]
        print(f"new account reads the journal {replay!s:5}: "
              f"balance {min(ends)} to {max(ends)}, should be 100")
```

```text
new account reads the journal False: balance 25 to 67, should be 100
new account reads the journal True : balance 100 to 100, should be 100
```

The bad message was taken out of the mailbox before the crash, so it is gone, and the others wait for the new actor. (Akka does it like this. In Erlang, the mailbox dies with the actor, and the messages that were waiting are lost as well. There, a sender who must be sure asks for an answer.) Would you have put it back? Then the new account would die of it too, and the next one, for ever. A message that kills whoever reads it is called a poison message, and real queues move it aside after a few attempts.

The journal is the seed of a big idea. Keep the list of what happened, and you can rebuild the state from it at any time. The stage on consensus calls it a [replicated log](/distributed-systems/consensus/replicated-log/).

</details>

<details class="check" markdown="1">
<summary>Solution 5: a hostile network</summary>

```python
# Goes below the program from "In code".
def run_hostile(seed: int, lose: float, repeat: float) -> int:
    rng, account = random.Random(seed), Account(0)
    ones = [Message("deposit", 1)] * 50
    tellers = {name: Teller(name, ones) for name in ("t1", "t2")}
    actors = {"account": account, **tellers}
    boxes = {name: deque([Message("start")]) for name in actors}
    while any(boxes.values()):
        name = rng.choice([n for n, box in boxes.items() if box])
        message, times = boxes[name].popleft(), 1
        if message.what == "deposit":  # only these travel over the network
            times = 0 if rng.random() < lose else 1
            times += rng.random() < repeat
        for _ in range(times):
            actors[name].handle(message, lambda to, m: boxes[to].append(m))
    return account.balance


if __name__ == "__main__":
    for lose, repeat in ((0.1, 0), (0, 0.1), (0.1, 0.1)):
        ends = [run_hostile(seed, lose, repeat) for seed in range(1000)]
        print(f"lost {lose:.0%}, twice {repeat:.0%}: "
              f"average {sum(ends) / 1000:.0f}, exactly 100 in {ends.count(100)}")
```

```text
lost 10%, twice 0%: average 90, exactly 100 in 0
lost 0%, twice 10%: average 110, exactly 100 in 0
lost 10%, twice 10%: average 100, exactly 100 in 104
```

The last line is the worst one. The average looks right, and the balance is wrong in nine of ten runs. Nobody notices this by looking at totals.

</details>

<details class="check" markdown="1">
<summary>Solution 6: two more repairs, and one that freezes</summary>

```python
import asyncio
import threading


class Bank:
    def __init__(self) -> None:
        self.balance, self.lock = 500, asyncio.Lock()

    async def reserve_first(self) -> bool:
        if self.balance < 50:
            return False
        self.balance -= 50  # no await between the check and this line
        try:
            await asyncio.sleep(0.001)
        except Exception:
            self.balance += 50  # the transfer failed: give it back
            raise
        return True

    async def locked(self) -> bool:
        async with self.lock:
            if self.balance < 50:
                return False
            await asyncio.sleep(0.001)
            self.balance -= 50
            return True


async def frozen() -> bool:
    lock = threading.Lock()

    async def hold() -> None:
        lock.acquire()
        await asyncio.sleep(0.01)  # "the others may go on"
        lock.release()

    async def want() -> bool:
        return lock.acquire(timeout=1)  # stops the only thread there is

    _, got_it = await asyncio.gather(hold(), want())
    return got_it


async def main() -> None:
    for way in ("reserve_first", "locked"):
        bank = Bank()
        paid = await asyncio.gather(*(getattr(bank, way)() for _ in range(20)))
        print(f"{way:13} paid {sum(paid)} times, left {bank.balance}")
    got_it = await frozen()
    print("a threading.Lock across an await, got it within a second:", got_it)


if __name__ == "__main__":
    asyncio.run(main())
```

```text
reserve_first paid 10 times, left 0
locked        paid 10 times, left 0
a threading.Lock across an await, got it within a second: False
```

`hold` wanted to sleep for a hundredth of a second. While `want` waits for the lock, nothing else in the program runs, so `hold` never gets to give it back. Without the `timeout`, the program would hang for ever.

One case is open in `reserve_first`. A time limit ends the wait with `asyncio.CancelledError`, which `except Exception` does not catch, so the 50 stay reserved. That is the careful side, because the money may have gone out. But somebody has to hear of it: catch that error too, write it down, and raise it again.

</details>

## In code

The program builds a tiny actor system: mailboxes, a `send` function, and a scheduler that lets one actor handle one message at a time, in random order. Two tellers make 100 deposits, then a deposit meets a withdrawal, and then two shoppers ask before they buy. Each story runs under 1,000 schedules.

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
    balance?:  send the balance to whoever asked
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from collections import Counter, deque
from collections.abc import Callable
from typing import NamedTuple


class Message(NamedTuple):
    what: str
    amount: int = 0
    sender: str = ""  # who gets the answer


Send = Callable[[str, Message], None]


class Account:
    """An actor. Only its own handler ever touches `balance`."""

    def __init__(self, balance: int) -> None:
        self.balance = balance
        self.refused = 0

    def handle(self, message: Message, send: Send) -> None:
        if message.what == "deposit":
            self.balance += message.amount
        elif message.what == "withdraw":
            if self.balance >= message.amount:
                self.balance -= message.amount
            else:
                self.refused += 1
        elif message.what == "balance?":
            send(message.sender, Message("balance", self.balance))


class Teller:
    """An actor that sends its requests to the account one at a time."""

    def __init__(self, name: str, requests: list[Message]) -> None:
        self.name = name
        self.requests = list(requests)

    def handle(self, message: Message, send: Send) -> None:
        if self.requests:
            send("account", self.requests.pop(0))
            send(self.name, Message("continue"))  # a note to myself, so that I get another turn


class Shopper:
    """An actor that asks for the balance first, and withdraws only if it was enough."""

    def __init__(self, name: str) -> None:
        self.name = name

    def handle(self, message: Message, send: Send) -> None:
        if message.what == "start":
            send("account", Message("balance?", sender=self.name))
        elif message.what == "balance" and message.amount >= 50:
            send("account", Message("withdraw", 50))


def run(actors: dict, seed: int) -> None:
    rng = random.Random(seed)
    mailboxes = {name: deque([Message("start")]) for name in actors}

    def send(to: str, message: Message) -> None:
        mailboxes[to].append(message)

    while any(mailboxes.values()):
        name = rng.choice([n for n, box in mailboxes.items() if box])  # the scheduler's decision
        actors[name].handle(mailboxes[name].popleft(), send)  # one message, start to finish


if __name__ == "__main__":
    finals = Counter()
    for seed in range(1000):
        account, ones = Account(0), [Message("deposit", 1)] * 50
        run({"account": account, "t1": Teller("t1", ones), "t2": Teller("t2", ones)}, seed)
        finals[account.balance] += 1
    print("100 deposits from two tellers, final balances:", dict(finals))

    refused = 0
    for seed in range(1000):
        account = Account(0)
        payer = Teller("payer", [Message("deposit", 50)])
        buyer = Teller("buyer", [Message("withdraw", 50)])
        run({"account": account, "payer": payer, "buyer": buyer}, seed)
        refused += account.refused
    print(f"deposit 50 and withdraw 50: refused in {refused} of 1000 schedules")

    refused = 0
    for seed in range(1000):
        account = Account(50)
        run({"account": account, "ann": Shopper("ann"), "ben": Shopper("ben")}, seed)
        refused += account.refused
    print(f"told that 50 are there, and refused all the same: {refused} of 1000 schedules")
```

</div>
</div>

Output:

```text
100 deposits from two tellers, final balances: {100: 1000}
deposit 50 and withdraw 50: refused in 506 of 1000 schedules
told that 50 are there, and refused all the same: 840 of 1000 schedules
```

A hundred deposits give 100 in every schedule, with no lock in the program. The other two lines are the races that remain. About half the time the withdrawal arrives before the money does. And an answer can be out of date before anybody acts on it.

## At work: an owner in asyncio

In Python you will meet this pattern most often in a program built on `asyncio`, such as a web server that handles many requests on one thread. An `async def` function is a task that can pause. At an `await` it may have to wait, and then the others go on.

That sentence has a second half, and it is the most frequent mistake in such programs. **A task pauses only at an `await`,** or at an `async with` or `async for`, which have one inside. Everything between two of them runs without a break, on the only thread there is. So a slow call without `await` stops *everybody*. Here is a clock that ticks ten times a second, and two requests that each ask a slow service.

```python
# This one stands alone.
import asyncio
import time


async def clock(ticks: list[float]) -> None:
    while True:
        ticks.append(time.monotonic())
        await asyncio.sleep(0.1)  # it pauses here, and the others go on


def ask_a_service() -> str:
    time.sleep(0.4)  # stands for requests.get(...), an ordinary slow call
    return "an answer"


async def stops_everybody() -> None:
    ask_a_service()  # no await: the only thread is busy for 0.4 seconds


async def in_a_thread() -> None:
    await asyncio.to_thread(ask_a_service)  # another thread does the waiting


async def main() -> None:
    for handler in (stops_everybody, in_a_thread):
        ticks: list[float] = []
        ticking = asyncio.create_task(clock(ticks))  # start it, don't wait
        await asyncio.sleep(0.21)
        await asyncio.gather(handler(), handler())  # two at once, wait for both
        await asyncio.sleep(0.21)
        ticking.cancel()
        gap = max(later - earlier for earlier, later in zip(ticks, ticks[1:]))
        print(f"{handler.__name__:16} the clock stood still for {gap:.1f} s")


if __name__ == "__main__":
    asyncio.run(main())
```

```text
stops_everybody  the clock stood still for 0.8 s
in_a_thread      the clock stood still for 0.1 s
```

- **`create_task`** starts a task and comes back at once. The clock now runs next to everything else.
- **`gather`** starts several tasks, and waits until all of them are finished.
- **`stops_everybody`** makes an ordinary call. Python can't pause in the middle of it, so the clock, and every other task on this server, stands still until both calls are through. `time.sleep`, `requests.get`, a query with an ordinary database driver and a long loop all do this.
- **`asyncio.to_thread`** hands the call to another thread and pauses the task until the answer is there. For `time.sleep`, write `await asyncio.sleep` instead. For calls over the network, there are libraries that are made for `asyncio`, such as `httpx`, `aiohttp` and `asyncpg`.

So when somebody says "`asyncio` does many things at once", answer: yes, at each `await`, `async with` and `async for`, and nowhere else. This is also the good news. Between two `await`s, nobody can come in between, so `total += 1` is safe here. `total += await f()` is not.

The program below pays from an account twice. First every task touches the balance itself. Then the balance gets an owner.

```python
import asyncio
from typing import NamedTuple

balance = 500


async def bank_transfer() -> None:
    await asyncio.sleep(0.001)  # a slow call over the network


async def withdraw(amount: int) -> bool:
    global balance
    if balance >= amount:  # check
        await bank_transfer()  # the others run here, and they check as well
        balance -= amount  # act
        return True
    return False


class Request(NamedTuple):
    amount: int
    reply: asyncio.Future  # the owner puts its answer in here


async def owner(mailbox: asyncio.Queue) -> None:
    mine = 500  # nobody else can reach it
    while (request := await mailbox.get()) is not None:
        try:
            enough = mine >= request.amount
            if enough:
                await bank_transfer()  # nobody touches `mine` meanwhile
                mine -= request.amount
            if not request.reply.done():  # the asker may have given up
                request.reply.set_result(enough)
        except Exception as error:  # the asker gets it, the owner lives on
            if not request.reply.done():
                request.reply.set_exception(error)
    print("with an owner: left", mine)


async def ask(mailbox: asyncio.Queue, amount: int) -> bool:
    reply = asyncio.get_running_loop().create_future()
    await mailbox.put(Request(amount, reply))  # waits if the mailbox is full
    return await reply


async def main() -> None:
    paid = await asyncio.gather(*(withdraw(50) for _ in range(20)))
    print("no owner:      paid", sum(paid), "times")
    print("no owner:      left", balance)

    mailbox: asyncio.Queue = asyncio.Queue(maxsize=100)
    account = asyncio.create_task(owner(mailbox))
    paid = await asyncio.gather(*(ask(mailbox, 50) for _ in range(20)))
    print("with an owner: paid", sum(paid), "times")
    await mailbox.put(None)  # nothing more will come
    await account


if __name__ == "__main__":
    asyncio.run(main())
```

```text
no owner:      paid 20 times
no owner:      left -500
with an owner: paid 10 times
with an owner: left 0
```

There is only one thread here, and still 20 withdrawals of 50 went through on an account that held 500. The check and the act stand on two sides of an `await`. That is the whole bug, and it is the other frequent one in `asyncio` programs. Look for it like this: read a value, `await` or `async with`, use the value.

`request := await mailbox.get()` takes a message, gives it the name `request`, and compares it with `None` in the same line.

A **future** is an empty box that will be filled later. It turns two messages back into something that looks like a function call: `await ask(mailbox, 50)` sends the request and waits for the answer.

**Why the `try`?** Because one owner serves everybody. If the bank gives an error at the third request and nothing catches it, the owner is gone. This asker and the 17 behind it wait for an answer that nobody will ever write. With the `try`, the error goes into the box of the one who asked, and the owner takes the next request.

**Why the two `if`s?** Somebody who asks with a time limit may have given up already. Then `asyncio` has cancelled the future, and writing into a cancelled future is an error that would end the owner as well.

One question stays open, and no `try` answers it. When a transfer fails with an error, has the money gone out or not? The [first page of the next stage](/distributed-systems/foundations/partial-failure/) is about nothing else.

### The same with threads

A program with threads does it in the same way. The mailbox is a `queue.Queue`, and the empty box for the answer is a queue with a single place:

```python
import queue
import threading


def owner(mailbox: queue.Queue) -> None:
    mine = 500  # only this thread can reach it
    while (request := mailbox.get()) is not None:
        amount, reply = request
        enough = mine >= amount
        if enough:
            mine -= amount
        reply.put(enough)
    print("left", mine)


def ask(mailbox: queue.Queue, amount: int) -> bool:
    reply: queue.Queue = queue.Queue(maxsize=1)
    mailbox.put((amount, reply))
    return reply.get(timeout=5)  # queue.Empty, if the owner is silent


if __name__ == "__main__":
    mailbox: queue.Queue = queue.Queue(maxsize=100)
    account = threading.Thread(target=owner, args=(mailbox,))
    account.start()
    answers: list[bool] = []
    askers = [
        threading.Thread(target=lambda: answers.append(ask(mailbox, 50)))
        for _ in range(20)
    ]
    for thread in askers:
        thread.start()
    for thread in askers:
        thread.join()
    mailbox.put(None)
    account.join()
    print("paid", sum(answers), "times")
```

```text
left 0
paid 10 times
```

For a balance alone, that is too much. A lock around three lines does it, says the table in Step 8. The owner pays off when it holds something that only one can use at a time, such as a printer, a serial port or the one connection to an old system.

An owner is one of three repairs. The other two are often shorter:

- **Reserve first.** Subtract before the `await`, and give back if the transfer fails. It is the rule of the [locks page](/distributed-systems/concurrency/locks-and-deadlock/).
- **`async with lock:`** with an `asyncio.Lock` around the check and the act. Then all withdrawals queue up behind one slow transfer. The owner above has the same price, because it awaits the transfer inside its loop. Only reserving avoids it, and [a program below](#what-stands-in-the-owners-line-behind-a-slow-request) measures the difference.

Do not use a `threading.Lock` here. The task that holds it goes to sleep at the `await`, and the next task stops the only thread there is while it waits for the lock. The whole program stands still. Exercise 6 shows it.

## Pitfalls at work

The steps above show owners and mailboxes while they work. This section is about the days when they don't. Each heading is a question that somebody with experience asks when they read code that sends messages. Ask it of your own program first. Then read what it finds.

### If one receiver is slow, who waits?

**It shows itself like this.** A chat room with forty people works well. Then one of them walks into a lift, and for half a minute every message in the room arrives late for *everybody*. Or, in the version with a queue: nothing is late, and the server's memory grows all day until it is restarted.

The first version sends each message to all phones and waits until all of them have it. "Waits until all of them are finished" is what `gather` does, and so the slowest phone sets the speed of the room.

```python
# This one stands alone.
import asyncio
import time


class Phone:
    def __init__(self, name: str, seconds: float) -> None:
        self.name, self.seconds = name, seconds  # seconds for one message
        self.got: list[str] = []

    async def send(self, text: str) -> None:
        await asyncio.sleep(self.seconds)  # the way to this phone
        self.got.append(text)


async def room_v1(phones: list[Phone], messages: list[str]) -> None:
    for text in messages:
        await asyncio.gather(*(phone.send(text) for phone in phones))


async def writer(phone: Phone, mailbox: asyncio.Queue) -> None:
    while (text := await mailbox.get()) is not None:
        await phone.send(text)


async def room_v2(phones: list[Phone], messages: list[str]) -> None:
    boxes = {phone: asyncio.Queue(maxsize=2) for phone in phones}
    tasks = {p: asyncio.create_task(writer(p, box)) for p, box in boxes.items()}
    for text in messages:
        for phone in list(boxes):
            try:
                boxes[phone].put_nowait(text)  # never wait for a phone
            except asyncio.QueueFull:
                print(f"   {phone.name} is too far behind: hung up")
                tasks.pop(phone).cancel()
                del boxes[phone]
        await asyncio.sleep(0.05)  # the next message is written
    for box in boxes.values():
        await box.put(None)  # nothing more will come
    await asyncio.gather(*tasks.values())


async def main() -> None:
    messages = [f"message {n}" for n in range(1, 7)]
    for room in (room_v1, room_v2):
        phones = [Phone("ann", 0.01), Phone("ben", 0.01), Phone("cy", 0.5)]
        start = time.monotonic()
        await room(phones, messages)
        took = time.monotonic() - start
        got = ", ".join(f"{p.name} has {len(p.got)}" for p in phones)
        print(f"{room.__name__}: all six sent after {took:.1f} s. {got}")


if __name__ == "__main__":
    asyncio.run(main())
```

```text
room_v1: all six sent after 3.0 s. ann has 6, ben has 6, cy has 6
   cy is too far behind: hung up
room_v2: all six sent after 0.3 s. ann has 6, ben has 6, cy has 0
```

`room_v2` gives every phone **a mailbox of its own and a writer of its own**. The room only drops the message into each box and goes on. A slow phone now fills its own box and hurts nobody else. This is not backpressure, which would slow down the sender and with it the whole room. Here the pressure stays with the one who causes it.

The box has a bound, and that forces the decision that the first version hid. What happens when it is full? There are three honest answers, and you have to pick one for each kind of news:

- **Hang up,** as here. The phone connects again and asks for what it missed. This fits a chat, where nothing may be left out.
- **Throw away the oldest.** This fits positions and prices, where only the newest counts.
- **Make the sender wait,** with `await box.put(text)`. This is backpressure, and it fits only when there is one receiver, or when all of them really must keep up.

The fourth answer, a box without a bound, is the memory that grows all day.

**The question:** draw the receivers. For each one, ask where its unsent messages are right now, how many there can be, and who else stands still while they wait.

### How long does this line wait at the most?

**It shows itself like this.** A page that collects answers from twelve services takes 30 seconds once a day, when one of them hangs. Or a payment is reported as failed, and the customer is charged all the same.

`await` has no time limit of its own, and `gather` has two habits that surprise people.

```python
# This one stands alone.
import asyncio

log: list[str] = []


async def service(name: str, seconds: float, fails: bool = False) -> str:
    await asyncio.sleep(seconds)
    if fails:
        raise ConnectionError(f"{name} is down")
    log.append(f"{name} did its work")
    return f"{name}: ok"


async def limited(name: str, seconds: float) -> str:
    try:
        async with asyncio.timeout(0.5):  # at most half a second
            return await service(name, seconds)
    except TimeoutError:
        return f"{name}: no answer in time"


async def main() -> None:
    try:
        await asyncio.gather(
            service("mail", 0.1, fails=True), service("payment", 0.2)
        )
    except ConnectionError as error:
        print("the caller hears:", error)
    await asyncio.sleep(0.2)
    print("and a moment later:", log)

    answers = await asyncio.gather(limited("search", 0.1), limited("ads", 60))
    print(answers)


if __name__ == "__main__":
    asyncio.run(main())
```

```text
the caller hears: mail is down
and a moment later: ['payment did its work']
['search: ok', 'ads: no answer in time']
```

Read the first two lines of the output. The mail service failed, `gather` handed that error to the caller at once, and the caller gave up. But `gather` did not stop the other task. The payment went on and did its work, for a caller who had already told the customer "failed". An error in one of several tasks says nothing about the others.

The last line shows a limit. `async with asyncio.timeout(0.5):` ends whatever is waiting inside after half a second, with a `TimeoutError`. (It is there since Python 3.11. Before that, write `await asyncio.wait_for(service(...), timeout=0.5)`.) Each call has its own limit here, so the page shows the search results and leaves the place for the ads empty.

Two things to know about such a limit. It works by *cancelling* the task, which raises `asyncio.CancelledError` at the `await` where the task is waiting. So clean up in a `finally`, and never swallow that error with a bare `except:`. And a limit only ends *your waiting*. Whether the other side has done the work, you don't know. That question has its own page, [Partial Failure](/distributed-systems/foundations/partial-failure/).

**What to do.** Give every `await` that leaves your program a limit. When several tasks belong together, decide what one failure means for the rest. If the rest is useless after one failure, use `async with asyncio.TaskGroup() as group:` and `group.create_task(...)`, which cancels the others when one fails. It takes nothing back: a payment that was faster than the error has gone out. If each stands alone, catch the error inside each task, as `limited` does.

**The question:** for each `await`, how long can it take in the worst case, and who notices? For each `gather`, what are the others doing after the first error?

### What stands in the owner's line behind a slow request?

**It shows itself like this.** An account got an owner, as this page taught, and every balance is right. But on the first busy day, payments take ten seconds. The processor is idle.

The owner handles one message at a time, and that is why it is safe. So whatever it waits for inside a message, everybody behind waits for as well. The page said this of the `asyncio.Lock`. It is just as true of the owner.

```python
# This one stands alone.
import asyncio
import time


async def bank_transfer() -> None:
    await asyncio.sleep(0.1)  # a slow call over the network


async def owner_v1(mailbox: asyncio.Queue) -> None:
    mine = 500
    while (request := await mailbox.get()) is not None:
        amount, reply = request
        enough = mine >= amount
        if enough:
            await bank_transfer()  # everybody else waits behind this
            mine -= amount
        reply.set_result(enough)


async def owner_v2(mailbox: asyncio.Queue) -> None:
    mine = 500
    while (request := await mailbox.get()) is not None:
        amount, reply = request
        enough = mine >= amount
        if enough:
            mine -= amount  # reserve: quick, and no await in it
        reply.set_result(enough)


async def pay_v1(mailbox: asyncio.Queue, amount: int) -> bool:
    reply = asyncio.get_running_loop().create_future()
    await mailbox.put((amount, reply))
    return await reply


async def pay_v2(mailbox: asyncio.Queue, amount: int) -> bool:
    enough = await pay_v1(mailbox, amount)  # has the owner reserved it?
    if enough:
        await bank_transfer()  # the slow part, outside the line
    return enough


async def main() -> None:
    for owner, pay in ((owner_v1, pay_v1), (owner_v2, pay_v2)):
        mailbox: asyncio.Queue = asyncio.Queue(maxsize=100)
        account = asyncio.create_task(owner(mailbox))
        start = time.monotonic()
        await asyncio.gather(*(pay(mailbox, 50) for _ in range(10)))
        took = time.monotonic() - start
        print(f"{owner.__name__}: ten payments in {took:.1f} s")
        await mailbox.put(None)
        await account


if __name__ == "__main__":
    asyncio.run(main())
```

```text
owner_v1: ten payments in 1.0 s
owner_v2: ten payments in 0.1 s
```

`owner_v1` awaits the bank inside its loop. Ten payments of a tenth of a second each stand in a line, and the last one waits a second. `owner_v2` only *reserves*: it subtracts and answers, without an `await` in between. The slow call is made by the one who asked, after a yes and outside the line, and all ten run side by side.

If the transfer then fails, the asker sends one more message, "give 50 back". This is the reserving step of the [page about locks](/distributed-systems/concurrency/locks-and-deadlock/#step-5-when-the-slow-part-is-in-the-middle) again, and it has the same price: for a moment, money is held that may come back.

**The question:** read the owner's loop and mark every `await` and every slow call. Each one is a place where the whole line stands. Can the owner decide quickly and leave the waiting to somebody else?

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**Did I send the thing, or a copy of it?** An import reads a file of 1,050 prices and hands them to a writer thread in packs of 100. The table ends up with the last 50 prices, eleven times. No error is raised.

Between two machines a message is copied, because it travels as bytes. Inside one program it is not. `box.put(batch)` puts the list itself into the queue, and the sender still holds it.

```python
# This one stands alone.
import queue


def packs(fresh_list: bool) -> list[list[int]]:
    box: queue.Queue = queue.Queue()
    batch: list[int] = []
    for row in range(1, 8):
        batch.append(row)
        if len(batch) == 3:
            box.put(batch)
            if fresh_list:
                batch = []  # the old list now belongs to the receiver
            else:
                batch.clear()  # empties the list that lies in the queue
    box.put(batch)
    return [box.get() for _ in range(3)]


if __name__ == "__main__":
    print("batch.clear():", packs(fresh_list=False))
    print("batch = []:   ", packs(fresh_list=True))
```

```text
batch.clear(): [[7], [7], [7]]
batch = []:    [[1, 2, 3], [4, 5, 6], [7]]
```

With `clear()`, all three entries of the queue are one and the same list, and they show whatever the sender did to it last. A lock around the list does not help: the sender still empties it before the receiver's turn. The rule that helps is about ownership. **What has been put into a queue belongs to the receiver.** The sender makes a new list, or sends a copy (`box.put(list(batch))`), or sends something that can't be changed, such as a tuple.

When a fault like this has run for weeks, the repair of the code is half of the work. The rows that were never written are still missing. Read the old files in again, in the order of their dates, in a way that can't add doubles (one row for each product, or remove the rows of those imports first), and compare the number of rows with the number of lines after every import from now on. That is the first look of [Carrying It Through](/distributed-systems/foundations/carrying-it-through/): what is here already?

### Find it yourself

Three complaints. For each, say which question finds it and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A server pushes the position of 2,000 delivery vans to a map in the browser, once a second for each van. Each browser has a queue on the server. On a slow hotel network, a browser shows vans where they were ten minutes ago, and the server's memory grows.</summary>

*If one receiver is slow, who waits?* Nobody waits, and that is the trouble: the queue for the slow browser has no bound, so it holds ten minutes of positions that nobody wants any more. Give the box a bound, and choose the rule for a full box. For positions, only the newest counts. So throw away the oldest, or better, keep one place for each van and overwrite it. Then the browser is at most one message behind for each van, however slow it is.

</details>

<details class="check" markdown="1">
<summary>A web shop built on <code>asyncio</code> asks three services for each page with <code>gather</code>: prices, stock and recommendations. When the recommendations are slow, every page is slow. When they fail, the page shows an error, although prices and stock were fine.</summary>

*How long does this line wait at the most?* The page waits for the slowest of the three, without a limit, and one error becomes the answer for all. Decide what each part is worth. Prices and stock are needed, so they get a limit and an error page if it runs out. Recommendations are a decoration: give them a short limit of their own, catch the error inside that task, and show the page without them.

</details>

<details class="check" markdown="1">
<summary>A program has one task that owns the connection to a label printer. Requests go into its mailbox. Printing a label takes two seconds. People who only want to know whether the printer has paper wait for minutes on busy days.</summary>

*What stands in the owner's line behind a slow request?* The question about the paper is quick, and it stands behind thirty labels. The printer itself can only do one thing at a time, so here the owner is right, and the line of labels can't be avoided. But what the owner *knows* need not wait in it. Let the owner publish its state, "paper: yes, labels waiting: 30", as a finished object after every message, as on the page about [memory](/distributed-systems/concurrency/memory-visibility/#at-work-a-stop-flag-and-settings-that-change). Then anybody can read it without asking.

</details>

## Where it shows up

- **Erlang and Elixir systems,** including WhatsApp's servers and the RabbitMQ message broker.
- **Go services,** where goroutines connected by channels are the standard way to structure a program.
- **User interfaces and JavaScript.** One thread owns the screen, and everything else posts events to its queue. A browser's event loop is a mailbox.
- **Redis** handles commands on a single thread, one after another, which is why its operations need no locks.
- **Microservices.** Services that own their data and talk through requests or a message queue are actors at a larger size, with all of Step 6's problems.
- **The replicated state machine** at the centre of [Paxos and Raft](/distributed-systems/consensus/replicated-log/) is one owner applying one message at a time.

## The papers

{% include paper.html id="hoare-1978" %}

{% include paper.html id="armstrong-2003" %}

## Limits

- **Copying costs.** Between processes and machines, a message is copied from sender to receiver. For large data, sharing memory under a lock can be much faster. Inside one program, a queue hands over the object itself, and the sender has to let go of it: see [Did I send the thing, or a copy of it?](#more-pitfalls-in-short)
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
<p>A message to a living actor is always delivered. It arrives promptly and in order from any one sender. And when an actor dies, the runtime knows it, so nobody has to guess whether a partner is dead or only slow. Across machines, messages can be lost, late or duplicated, and one machine can die alone.</p>
</details>
