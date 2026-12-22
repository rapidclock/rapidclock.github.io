---
title: Sagas and the Outbox Pattern
description: How to keep several services consistent without a distributed transaction. A chain of local transactions with compensating actions, and a reliable way to update a database and publish an event together.
kind: concept
level: Intermediate
time: 19 min
prereqs:
  - /distributed-systems/transactions/two-phase-commit/
  - /distributed-systems/foundations/retries-and-idempotency/
next:
  - /distributed-systems/transactions/distributed-sql/
  - /distributed-systems/frontier/durable-execution/
papers:
  - garcia-molina-1987
  - helland-2007
---

## The problem

Placing an order touches three services, each with its own database: **inventory** reserves the stock, **payments** charges the card through an outside provider, and **shipping** books a courier.

[Two-phase commit](/distributed-systems/transactions/two-phase-commit/) is not available. The payment provider has no "prepare" call. And you would not want it if it were: locks would be held in three systems for the seconds an external call takes, and all three would have to be up for any order to go through.

You still need the business outcome to be all or nothing. Either the order is reserved, paid and shipped, or the customer is not charged and the stock is back on the shelf.

## Building the idea

### Step 1: A chain of local transactions

A **saga** breaks the big transaction into steps. Each step is an ordinary local transaction in one service, committed at once. For each step you also write a **compensating action** that undoes its effect in business terms.

| Step | Action | Compensation |
| --- | --- | --- |
| 1 | reserve stock | release the stock |
| 2 | charge the card | refund the card |
| 3 | book a courier | cancel the booking |

Run the steps in order. If step 3 fails, run the compensations for the steps already done, in reverse: refund, then release.

### Step 2: What you give up

A saga gives atomicity in the end. It gives **no isolation**. Between steps, the world can see the intermediate state: stock reserved, card not yet charged. Another request may read it or act on it.

So make the intermediate states explicit and honest. An order is `PENDING` until the saga finishes. The stock is `RESERVED`, not `SOLD`. Other code must know what those states mean.

A compensation also is not a rollback. The charge did happen, and the refund is a second event. The customer may see both on a statement.

### Step 3: Rules for steps and compensations

- **Every step is retried, so every step must be [idempotent](/distributed-systems/foundations/retries-and-idempotency/).** Use an idempotency key per saga step.
- **Compensations must not fail for good.** If the refund call fails, retry it until it works. There is nothing further to fall back to.
- **Put the steps that cannot be undone last.** You cannot unsend an email or recall a parcel. Do the reversible steps first, so that the irreversible one runs only once everything else has succeeded.

### Step 4: Who drives the saga

- **Orchestration.** One component, the orchestrator, calls each step in turn and records progress. The flow is in one place and is easy to follow and to debug.
- **Choreography.** No central driver. Each service publishes an event when it finishes ("stock reserved"), and the next service reacts to it. Loosely coupled, and hard to see as a whole. "Where is my order stuck?" has no single place to look.

### Step 5: The dual-write problem

Each step must do two things: update its own database, and tell the outside world by publishing an event or sending a message. These are two systems. Do the database first and crash, and the event is never sent. Send the event first and crash, and the event describes something that never happened.

This is the **dual-write problem**, and it catches nearly every team once.

### Step 6: The outbox

Use the one tool you do have: a local transaction.

1. In the **same local transaction** as the business change, insert a row describing the event into an `outbox` table.
2. A separate relay process reads new outbox rows and publishes them to [the log](/distributed-systems/scaling/the-log/), marking each as sent.

The business change and the intent to publish now commit or fail together. The relay may publish an event twice if it crashes between sending and marking, so delivery is at least once, and consumers must ignore repeats. Many teams drop the relay and read the database's own [replication log](/distributed-systems/replication/leader-follower/), a technique called change data capture.

### Step 7: You rarely write this by hand now

An orchestrated saga needs durable progress tracking, retries with backoff, timeouts and recovery after a crash. That is a general problem, and [durable execution](/distributed-systems/frontier/durable-execution/) engines solve it once. With one of those, a saga is a plain function with a `try` and an `except`.

## What people get wrong

- **"A saga is a distributed transaction."** It keeps one of the four properties. Atomicity arrives eventually, isolation not at all. Anything that reads between steps sees a half-finished order.
- **"A compensation is a rollback."** A rollback makes it as if nothing happened. A compensation is a second real event. The customer sees a charge and a refund, and someone may have acted on the stock while it was reserved.
- **"If a step fails, compensate."** First decide whether the failure is final. A timeout from the payment provider does not mean the charge failed. Retry the step with the same idempotency key until you get a definite answer, and compensate only on a definite no.
- **"Compensations can fail like any other step."** If a compensation gives up, the saga is stuck half-done with nothing left to try. Compensations must be retried until they succeed, and designed so that they can.
- **"Update the database, then publish the event. It nearly always works."** Nearly always is the problem. The crash between the two leaves no trace and no error, only an order that never ships.
- **"Choreography is simpler because there is no orchestrator."** There is less code in one place and the same logic spread over every service. The flow still exists. It is just no longer written down anywhere.

## Try it yourself

{% include viz.html type="saga" %}

Three services in a row, each with its own small database, and an orchestrator above them.

1. Run the **happy path** and watch each local transaction commit in turn.
2. Set **Fail at step 3**. Watch the compensations run backwards.
3. While the saga is between steps, press **Read order status** from another client. It sees `PENDING`.
4. Make the **refund fail twice**. The orchestrator keeps retrying until it succeeds.
5. Switch to the **Outbox** scenario. Crash the service between its database write and its publish, with the outbox off and then on.

## Build it by hand

You will build a saga runner in fourteen lines: it performs a list of steps in order and, when one fails, undoes the completed ones in reverse. Then you will run an order through it that fails at the last step.

### Build 1: What a step is

A step has a name, an action that does the work, and a **compensation** that undoes it. The compensation is ordinary business logic written by you, not a database rollback. A refund is a compensation for a charge.

```python
Step = tuple[str, Callable[[], None], Callable[[], None]]  # (name, action, compensation)
```

`Callable[[], None]` is the type of a function that takes no arguments and returns nothing.

### Build 2: Run forward and remember

```python
def run_saga(steps: list[Step], journal: list[str]) -> bool:
    done: list[tuple[str, Callable[[], None]]] = []
    for name, action, compensate in steps:
        try:
            action()
            journal.append(f"done: {name}")
            done.append((name, compensate))
```

Each action that succeeds is recorded twice. `journal` is a human-readable record of what happened. `done` is the list of compensations that would be needed to undo the work so far, in the order the work was done.

Each `action()` stands for a complete local transaction in one service. It has committed by the time it returns. Other parts of the system can already see its effect.

### Build 3: Fail, and undo backwards

```python
        except RuntimeError as err:
            journal.append(f"FAILED: {name} ({err})")
            for earlier, undo in reversed(done):
                undo()
                journal.append(f"compensated: {earlier}")
            return False
    return True
```

When an action raises, the steps already completed are compensated in reverse order. Reverse matters for the same reason you take off your shoes before your socks: later steps were built on earlier ones.

The failed step itself is not compensated. It did not complete, so there is nothing to undo. This assumes a failed action left no partial effect, which is something you must make true when you write real steps.

### Build 4: An order with three steps

```python
world = {"stock": 5, "reserved": 0, "charged": 0, "refunded": 0, "couriers_free": 0}

def reserve() -> None:
    world["stock"] -= 1
    world["reserved"] += 1

def release() -> None:
    world["stock"] += 1
    world["reserved"] -= 1

def charge() -> None:
    world["charged"] += 50

def refund() -> None:
    world["refunded"] += 50

def book_courier() -> None:
    if world["couriers_free"] == 0:
        raise RuntimeError("no courier available")
    world["couriers_free"] -= 1

def cancel_courier() -> None:
    world["couriers_free"] += 1
```

`world` stands in for three separate services' databases. Each action and its compensation are a matched pair. No courier is free, so the third step will fail.

Look at `refund`. It does not subtract from `charged`. It adds to `refunded`. The customer's statement really does show a charge and then a refund. Compensations add new facts. They do not erase history.

### Build 5: Run it

```python
journal: list[str] = []
ok = run_saga(
    [("reserve stock", reserve, release), ("charge card", charge, refund), ("book courier", book_courier, cancel_courier)],
    journal,
)
for line in journal:
    print(line)
print("order placed:", ok)
print("world:", world)
```

The journal reads forwards and then backwards: stock reserved, card charged, courier failed, charge compensated, reservation compensated.

### Check it

- Final world: stock back to 5, nothing reserved, 50 charged and 50 refunded.
- Set `couriers_free` to 1. The saga returns True and no compensation runs.
- Between the charge and its refund, the customer's card is charged for an order that will not exist. Print `world` inside `book_courier` to see that intermediate state. A saga has no isolation, and this window is what you trade for not holding locks across services.
- Break it on purpose: compensate in forward order. With these three steps the result is the same. Then add a reasonable business rule, that `release` refuses to run while a charge is still outstanding (`charged > refunded`). Forward order now fails and reverse order still works.

### Take it further

1. Make it survive a crash. Write each journal line to a file before moving on, and write a `resume` function that reads the file after a restart and either continues forward or continues compensating. This is the heart of a workflow engine, and the [durable execution page](/distributed-systems/frontier/durable-execution/) builds one.
2. Compensations can fail too. Add retries with a limit, and decide what happens when the limit is reached. Real systems page a human.
3. Make every action and compensation idempotent by passing a key derived from the saga's id and the step name, so that a retried step cannot double-charge.
4. Build the outbox. A service writes its data and an "event to publish" row in one local transaction. A separate loop reads unpublished rows, publishes them and marks them sent. Crash it between publishing and marking, and confirm the event is sent twice and never zero times.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
run_saga(steps):
    done = []
    for (action, compensation) in steps:
        try:
            action()                       retried until it succeeds or fails for good
            record "done" durably
            done.append(compensation)
        on permanent failure:
            for compensation in reverse(done):
                compensation()             retried until it succeeds
            return failed
    return succeeded

a service step, with an outbox:
    begin local transaction
        change my data
        insert the event into my outbox table
    commit
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Callable

Step = tuple[str, Callable[[], None], Callable[[], None]]  # (name, action, compensation)


def run_saga(steps: list[Step], journal: list[str]) -> bool:
    done: list[tuple[str, Callable[[], None]]] = []
    for name, action, compensate in steps:
        try:
            action()
            journal.append(f"done: {name}")
            done.append((name, compensate))
        except RuntimeError as err:
            journal.append(f"FAILED: {name} ({err})")
            for earlier, undo in reversed(done):
                undo()
                journal.append(f"compensated: {earlier}")
            return False
    return True


if __name__ == "__main__":
    world = {"stock": 5, "reserved": 0, "charged": 0, "refunded": 0, "couriers_free": 0}

    def reserve() -> None:
        world["stock"] -= 1
        world["reserved"] += 1

    def release() -> None:
        world["stock"] += 1
        world["reserved"] -= 1

    def charge() -> None:
        world["charged"] += 50

    def refund() -> None:
        world["refunded"] += 50

    def book_courier() -> None:
        if world["couriers_free"] == 0:
            raise RuntimeError("no courier available")
        world["couriers_free"] -= 1

    def cancel_courier() -> None:
        world["couriers_free"] += 1

    journal: list[str] = []
    ok = run_saga(
        [("reserve stock", reserve, release), ("charge card", charge, refund), ("book courier", book_courier, cancel_courier)],
        journal,
    )
    for line in journal:
        print(line)
    print("order placed:", ok)
    print("world:", world)
```

</div>
</div>

Output:

```text
done: reserve stock
done: charge card
FAILED: book courier (no courier available)
compensated: charge card
compensated: reserve stock
order placed: False
world: {'stock': 5, 'reserved': 0, 'charged': 50, 'refunded': 50, 'couriers_free': 0}
```

The stock is back and the customer's net payment is zero, but the charge and the refund both happened and both are on record.

## Where it shows up

- **E-commerce checkout, travel booking and money transfers between institutions** have always been sagas. A hotel "hold" and a card "authorisation" are reservations waiting for confirmation or release.
- **Workflow engines.** AWS Step Functions, Temporal and similar systems run orchestrated sagas.
- **Change data capture.** Debezium reading a database's log and publishing to Kafka is the standard way to get an outbox without writing a relay.
- **Try-confirm-cancel.** A common variant in which every service exposes those three operations, and "try" makes a reservation that expires on its own if never confirmed.

## The papers

{% include paper.html id="garcia-molina-1987" %}

{% include paper.html id="helland-2007" %}

## Limits

- **No isolation.** Other transactions see, and can act on, the half-finished state. Design the states so that acting on them is safe.
- **Compensations are code, and code has bugs.** They run rarely and so are tested rarely. A broken compensation is found during an incident.
- **Not everything can be compensated.** Some effects are permanent. Order the steps accordingly and accept that a person may have to step in.
- **Choreographed sagas are hard to observe.** Without a central record, you need good tracing to find a stuck saga.
- **Without an outbox, events go missing.** Publishing after commit loses events on a crash. Publishing before commit sends events for changes that never happened.

## Check yourself

<details class="check">
<summary>A saga has run "reserve stock" and "charge card", and "book courier" fails. Which compensations run, and in what order?</summary>
<p>Refund the card, then release the stock: the compensations of the completed steps, in reverse order. The failed step itself needs no compensation because it did not take effect.</p>
</details>

<details class="check">
<summary>A service commits its database change and then publishes an event to Kafka. It crashes between the two. What is the result, and how does an outbox prevent it?</summary>
<p>The change is saved and the event is never sent, so other services never learn of it. With an outbox, the event is written as a row in the same local transaction as the change. A relay publishes it later, retrying until it succeeds.</p>
</details>

<details class="check">
<summary>Why should "send the confirmation email" be the last step of a saga?</summary>
<p>An email cannot be unsent, so it has no real compensation. Placing it last means it runs only after every step that could fail has succeeded.</p>
</details>

<details class="check">
<summary>The "charge card" step times out. The orchestrator does not know whether the charge happened. What should it do, and what makes that safe?</summary>
<p>Retry the same charge with the same idempotency key. If the first attempt did go through, the provider recognises the key and returns the original result without charging again. Only a definite refusal should start the compensations. Compensating on a timeout could refund a charge that never happened, or leave one that did.</p>
</details>

<details class="check">
<summary>The outbox relay publishes an event, then crashes before marking the row as sent. What does the consumer see, and what must it do?</summary>
<p>After the relay restarts it publishes the same event again, so the consumer sees it twice. The consumer must be idempotent: it records the event's id, or the saga step's key, and ignores a repeat. At-least-once delivery plus idempotent consumers gives the effect of exactly once.</p>
</details>
