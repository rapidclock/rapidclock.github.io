---
title: Durable Execution
description: Write a long-running, multi-step process as ordinary code and have it survive crashes, by journaling every step and replaying the journal on restart. How it works, what it demands of your code, and why AI agents made it mainstream.
kind: concept
level: Intermediate
time: 20 min
as_of: 2026-12
prereqs:
  - /distributed-systems/transactions/sagas/
  - /distributed-systems/foundations/retries-and-idempotency/
next:
  - /distributed-systems/frontier/state-of-the-field/
papers:
  - burckhardt-2021
---

## The problem

A sign-up flow: charge the card, create the account, wait three days, send a follow-up email, and if the user has not logged in, send a reminder a week later.

As one function it is ten lines. But the process running it will not live for ten days. It will be redeployed, moved or crash, and the function's local variables and its position in the code go with it.

So teams take the function apart. Each step becomes a message handler. Progress goes in a `status` column. A scheduled job looks for rows that are stuck. Retries, timeouts and the [compensations](/distributed-systems/transactions/sagas/) for failures are written by hand in each place. The ten lines are now spread across five files and a database table, and nobody can read the flow any more.

**Durable execution** lets you keep the ten lines.

## Building the idea

### Step 1: The promise

You write the process as an ordinary function, called a **workflow**. The runtime guarantees that it runs to completion, exactly as written, even though the machines running it crash and restart along the way. Local variables, loops and `try`/`except` all work.

### Step 2: Journal every step

The workflow does not perform side effects directly. It asks the runtime to run each one as a **step** (also called an activity). The runtime:

1. runs the step,
2. writes the result to a durable **journal**, and only then
3. returns the result to the workflow.

The journal is an append-only [log](/distributed-systems/scaling/the-log/) of everything the workflow has done.

### Step 3: Recover by replaying

After a crash, a new process starts the workflow function **from the first line**. But now, each time the function asks for a step, the runtime looks in the journal first.

- The step is in the journal: return the recorded result at once. **Do not run it again.**
- The step is not in the journal: this is new ground. Run it for real and record it.

The function races through everything it did before, receiving the same results, and so arrives at the same point with the same local variables. Then it carries on. From the code's point of view the crash did not happen.

```text
first run:    charge -> journal    create account -> journal    CRASH
second run:   charge (from journal)   create account (from journal)   send email -> journal
```

This is [state machine replication](/distributed-systems/consensus/replicated-log/) applied to one function: the journal is the log, and replaying the log rebuilds the state.

### Step 4: The catch is determinism

Replay only works if the function makes the **same requests in the same order** every time. The workflow code must therefore be deterministic. Inside it you may not:

- read the clock or generate random numbers directly
- make network calls or read files outside a step
- branch on anything that is not a step result or an input

Use the runtime's versions of time and randomness, which are journaled like any other step.

Changing the code is the related trap. If you deploy a new version that adds a step in the middle while old executions are in flight, their journals no longer match the code. Runtimes provide versioning tools for this, and it is the main operational difficulty.

### Step 5: Steps are still at-least-once

The runtime can crash after a step ran and before its result reached the journal. On recovery the step is not in the journal, so it runs again. The runtime gives you exactly-once **recording** and at-least-once **execution**. Every step that touches the outside world still needs an [idempotency key](/distributed-systems/foundations/retries-and-idempotency/). The runtime usually supplies a stable one.

### Step 6: Waiting costs nothing

`sleep(3 days)` in a workflow is a journal entry and a timer in the runtime's database. No process is held and no thread is blocked. When the timer fires, some worker replays the journal and continues. Waiting for an outside event, such as a person's approval, works the same way. Workflows that last a year are normal.

### Step 7: Two families of implementation

- **Replay from an event history.** A separate service stores each execution's history and hands work to your worker processes. Temporal, its ancestor Cadence, Azure Durable Functions, Restate, Cloudflare Workflows and AWS Lambda durable functions work this way.
- **Checkpoints in your own database.** A library records each step's result in a table next to your application data, sometimes in the same transaction as your own writes. DBOS and Inngest are examples. It is less to operate and tied to your database.

### Step 8: Why it became mainstream in 2025 and 2026

The idea dates from around 2017. What made it a default was AI agents. An agent is a loop: ask a model, call a tool, look at the result, ask again, sometimes pausing for a person. It runs for minutes or hours, across dozens of calls that are slow, costly and unreliable.

That is a long-running, multi-step process with expensive side effects and human waits. Lose the process at step 30 without a journal and you pay for the first 29 model calls again, and may repeat actions that already happened. With a journal you resume at step 30. In late 2025 the large serverless platforms added durable execution as a built-in feature, largely for this workload.

## What people get wrong

- **"The runtime saves the function's memory."** Nothing is snapshotted. The function is run again from its first line and fed the recorded results, and its local variables come out the same because the code is deterministic.
- **"Steps run exactly once."** Their *results are recorded* exactly once. A step that finished just before a crash and was not yet journaled runs again, so anything that touches the outside world still needs an idempotency key.
- **"Workflow code is ordinary code."** It is ordinary code under one hard rule: the same inputs must produce the same sequence of requests. One direct call to the clock or a random number, and a replay can take a different path from the journal.
- **"Deploying a fix is just a deploy."** Executions already in flight have journals written by the old code. Insert or reorder a step and their replays no longer match. Changing workflow code needs versioning, and it is the main operational cost of the model.
- **"This replaces a queue and a database."** It is built from them. The journal is a log in a database, and steps are dispatched through queues. What you are spared is writing that machinery again for every flow.
- **"Long workflows are expensive because they run for days."** A workflow that is waiting is a row in a table. The cost is in the steps it runs and the history it accumulates, which is why very long loops are periodically restarted with a fresh journal.

## Try it yourself

{% include viz.html type="durable-replay" %}

A workflow's code on the left with a marker on the current line, the journal in the middle, and the outside world's side effects on the right.

1. Press **Run**. Each step executes, appears in the journal and produces its side effect.
2. Reset, then press **Crash after step 2** and **Restart**. Watch the marker run through the first two steps without any new side effects, then execute step 3.
3. Crash at different points and count the side effects. Each happens once.
4. Use **Crash between effect and journal**. Step 2's side effect happens twice. Turn on **idempotent steps** and try again.
5. Turn on **Non-deterministic code**, which branches on the real clock. Restart after a crash and watch the replay fail when the code asks for a step the journal does not expect.

## Build it by hand

You will build a durable execution engine in seventeen lines: a `step` function that records each result in a journal and, after a crash, replays the journal so that work already done is not done again. Then you will crash a three-step workflow in the middle and resume it.

### Build 1: A way to crash

The test needs to kill the workflow at a chosen point. An exception stands in for the process dying.

```python
class Crash(Exception):
    pass
```

### Build 2: The context

A workflow does not perform its steps directly. It asks a **context** object to perform them, and the context is where the durability lives.

```python
class Context:
    def __init__(self, journal: list[tuple[str, str]], crash_after: int | None) -> None:
        self.journal = journal  # survives crashes; a database table in real life
        self.position = 0
        self.crash_after = crash_after
```

`journal` is the durable part: the ordered list of steps that have finished, each with its result. It is passed in from outside because it must outlive the process. In a real engine it is a database table. `position` counts how many steps the current run has passed. `crash_after` is test equipment.

### Build 3: One step, two modes

```python
    def step(self, name: str, action: Callable[[], str]) -> str:
        if self.position < len(self.journal):  # replay: this step already ran
            recorded_name, result = self.journal[self.position]
            assert recorded_name == name, "workflow code is not deterministic"
        else:
            result = action()  # first time: really do it
            self.journal.append((name, result))  # and record the result
            if self.crash_after == len(self.journal):
                raise Crash(f"process died after '{name}'")
        self.position += 1
        return result
```

Everything is in the `if`. When `position` is still inside the journal, this step ran in an earlier life of the workflow. The context does not call `action`. It returns the recorded result, and the code calling it cannot tell the difference. This is **replay**.

When `position` is past the end of the journal, the step is new. Call the action, append its result to the journal, and carry on.

The `assert` protects the main assumption. On replay the code must ask for the same steps in the same order as the first time. If it asks for a step with a different name, the code took a different path, and the journal no longer describes what this run is doing.

### Build 4: A workflow written as ordinary code

```python
effects: list[str] = []  # what the outside world saw

def do(what: str) -> str:
    effects.append(what)
    return f"{what}: ok"

def signup(ctx: Context) -> str:
    receipt = ctx.step("charge", lambda: do("charge card"))
    account = ctx.step("account", lambda: do("create account"))
    ctx.step("email", lambda: do("send welcome email"))
    return f"done ({receipt}; {account})"
```

`signup` reads like a normal function: three calls, a return value, local variables flowing from one line to the next. There is no state machine and no status column in sight. `effects` stands for the outside world, so that we can count how many times each thing really happened.

### Build 5: Crash it

```python
journal: list[tuple[str, str]] = []
try:
    signup(Context(journal, crash_after=2))
except Crash as crash:
    print("first run: ", crash)
print("journal:   ", [name for name, _ in journal])
```

The first run charges the card, creates the account and dies. The journal holds two entries. The local variables `receipt` and `account` are gone with the process.

### Build 6: Run it again from the top

```python
print("second run:", signup(Context(journal, crash_after=None)))
print("journal:   ", [name for name, _ in journal])
print("side effects in the outside world:", effects)
```

Recovery is nothing more than calling the function again with the same journal. It starts at line 1. The first two steps find their results in the journal and return at once, which rebuilds `receipt` and `account` exactly as they were. The third step is new and runs for real. Each side effect appears once.

### Check it

- Journal after the crash: charge, account. After the second run: charge, account, email.
- `effects` has exactly three entries, one per step.
- Run it a third time with the same journal. It must return the same result and add no effects.
- Break it on purpose: make `signup` branch on `random.random()` between two different second steps. Crash and replay until the assertion fires. Then fix it the way real engines do, by putting the random choice inside a step so that its result is journaled.

### Take it further

1. The crash here happens after the journal write. Move it to between `action()` and the append. The action now runs twice across the crash. This gap cannot be closed from inside the engine, which is why steps must be idempotent. Pass each action a key built from the workflow id and step name.
2. Add `ctx.sleep(seconds)`: journal the wake-up time and exit. A scheduler restarts the workflow when the time comes, and replay skips past the sleep. A workflow can then wait a month while using no process at all.
3. Add `ctx.wait_for_signal(name)` so that a workflow can pause until a human approves something.
4. Store the journal in SQLite, keyed by workflow id, and write a worker that picks up unfinished workflows on start-up.
5. Version your workflows. Change `signup` to add a step in the middle while an old journal exists, watch replay fail, and design a way for old and new runs to coexist.

## In code

A complete durable execution engine in thirty lines. The journal is a list here. In a real system it is a database.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
step(name, action):
    if the journal has an entry at my current position:
        check that it is for `name`            else the code is not deterministic
        result = the recorded result           replay: do not run the action
    else:
        result = action()                      first time: really do it
        append (name, result) to the journal   durably
    position = position + 1
    return result

recover:
    run the workflow function again from its first line, with the same journal
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Callable


class Crash(Exception):
    pass


class Context:
    def __init__(self, journal: list[tuple[str, str]], crash_after: int | None) -> None:
        self.journal = journal  # survives crashes; a database table in real life
        self.position = 0
        self.crash_after = crash_after

    def step(self, name: str, action: Callable[[], str]) -> str:
        if self.position < len(self.journal):  # replay: this step already ran
            recorded_name, result = self.journal[self.position]
            assert recorded_name == name, "workflow code is not deterministic"
        else:
            result = action()  # first time: really do it
            self.journal.append((name, result))  # and record the result
            if self.crash_after == len(self.journal):
                raise Crash(f"process died after '{name}'")
        self.position += 1
        return result


if __name__ == "__main__":
    effects: list[str] = []  # what the outside world saw

    def do(what: str) -> str:
        effects.append(what)
        return f"{what}: ok"

    def signup(ctx: Context) -> str:
        receipt = ctx.step("charge", lambda: do("charge card"))
        account = ctx.step("account", lambda: do("create account"))
        ctx.step("email", lambda: do("send welcome email"))
        return f"done ({receipt}; {account})"

    journal: list[tuple[str, str]] = []
    try:
        signup(Context(journal, crash_after=2))
    except Crash as crash:
        print("first run: ", crash)
    print("journal:   ", [name for name, _ in journal])

    print("second run:", signup(Context(journal, crash_after=None)))
    print("journal:   ", [name for name, _ in journal])
    print("side effects in the outside world:", effects)
```

</div>
</div>

Output:

```text
first run:  process died after 'account'
journal:    ['charge', 'account']
second run: done (charge card: ok; create account: ok)
journal:    ['charge', 'account', 'email']
side effects in the outside world: ['charge card', 'create account', 'send welcome email']
```

The second run started `signup` again from the top. The charge and the account creation were answered from the journal, and only the email was actually performed. Each side effect happened once.

## Where it shows up

- **Payments, orders and sign-ups.** Any business process with several steps and partial failure, in place of hand-built sagas.
- **Infrastructure automation.** Provisioning a database or rolling out a deployment is a long workflow with waits and rollbacks.
- **AI agents.** Each model call and tool call is a journaled step, and a pause for human review is a durable wait.
- **Scheduled and recurring jobs.** A workflow that loops with a durable sleep replaces a scheduler and a status table.
- **The platforms.** Temporal, Restate, DBOS, Inngest, Azure Durable Functions, AWS Step Functions and Lambda durable functions, Cloudflare Workflows, and others.

## The paper

Durable execution grew out of industry practice, and this paper is the most careful account of what it means.

{% include paper.html id="burckhardt-2021" %}

The lineage is worth knowing. Amazon's Simple Workflow Service came first, around 2012. Engineers who had worked on it built Cadence at Uber and Durable Functions at Microsoft, both around 2017, and Cadence's authors then started Temporal. The roots go back to [sagas](/distributed-systems/transactions/sagas/) and to event sourcing, the practice of storing every change as an event and deriving state by replay.

## Limits

- **Determinism is easy to break.** A stray call to the clock, a random id, or iteration over an unordered collection inside workflow code causes replay failures that are confusing to diagnose.
- **Versioning in-flight executions is hard.** Changing workflow code while old executions are running needs care and tooling.
- **Journals grow.** A workflow with a million steps has a million entries to replay. Long-running workflows periodically restart themselves with a fresh journal and carried-over state.
- **Steps must be idempotent.** The runtime cannot make an outside call happen once. It can only tell you when it is retrying.
- **Not for the hot path.** Each step is a durable write. That is appropriate for a process measured in seconds to months, and wrong for a request that must answer in a millisecond.

## Check yourself

<details class="check">
<summary>A workflow has completed steps A and B and crashes during C. On restart, which steps actually execute?</summary>
<p>The function starts from the top. A and B are found in the journal, so their recorded results are returned without running them. C is not in the journal, so it runs. If C had finished its side effect before the crash but was not yet recorded, that side effect happens twice.</p>
</details>

<details class="check">
<summary>Workflow code contains `if datetime.now().hour < 12:` followed by different steps on each branch. What goes wrong?</summary>
<p>The first run may take one branch and a replay, hours later, the other. The replay then asks for a step that does not match the next journal entry, and the runtime cannot continue. Time must be obtained through the runtime, so that the value is journaled and replayed.</p>
</details>

<details class="check">
<summary>Why is `sleep(30 days)` cheap in a durable workflow and impractical in an ordinary process?</summary>
<p>An ordinary process must stay alive for thirty days holding its state in memory, and loses everything if it restarts. A durable workflow records a timer and exits. When the timer fires, any worker rebuilds the state by replaying the journal and continues.</p>
</details>

<details class="check">
<summary>Why do AI agents fit this model so well?</summary>
<p>An agent run is a long sequence of slow, costly, failure-prone calls to models and tools, sometimes waiting for a person. Journaling each call means a crash resumes from the last completed call, with no repeated cost and no repeated actions, and waiting for a person holds no resources.</p>
</details>

<details class="check">
<summary>An agent workflow has made 29 model calls costing about 40 cents each and crashes during the 30th. What does recovery cost with a journal, and without one?</summary>
<p>With a journal, the 29 results are read back from it in milliseconds and only the 30th call is made again: about 40 cents. Without one, the run starts over and repeats all 29 calls, about 12 dollars, and any of those calls that acted on the world, sending a message or creating a ticket, acts again.</p>
</details>

<details class="check">
<summary>Version 1 of a workflow runs steps A, B, C. Version 2 inserts a new step X between A and B. An execution that had journaled A and B under version 1 is replayed by version 2. What happens?</summary>
<p>The replay asks for A and gets it from the journal. It then asks for X, and the next journal entry is B. The request does not match the history, so the runtime stops with a non-determinism error. The fix is the runtime's versioning mechanism: old executions keep following the old path, and only new ones take the path with X.</p>
</details>
