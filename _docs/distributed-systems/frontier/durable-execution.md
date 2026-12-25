---
title: Durable Execution
description: Write something that takes ten days as an ordinary function of seven lines, and let it survive every crash, restart and new version in between. How such an engine works, what it asks of your code, and when it is worth it.
kind: concept
level: Intermediate
time: 115 min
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

Somebody signs up for your service. You charge the card, create the account and wait for three days. Then you ask by mail how they like it. If they haven't logged in after another week, you send a reminder.

```python
def sign_up(customer):
    receipt = charge(customer)
    create_account(customer, receipt)
    sleep(days=3)
    mail(customer, "How do you like it?")
    if not wait_for_login(customer, days=7):
        mail(customer, "Are you still there?")
```

Anybody can read that. But who runs it? It takes ten days. On Thursday you deploy a new version, and all servers are started again. On Sunday one of them breaks. After each of these, the function is gone, and with it everything that it knew: which line it was at, the number of the receipt, and that the card has been charged already.

So people take it apart. There is a column `status` in a table. There is a job that looks every night for customers who have been waiting for three days, and another one for those who haven't logged in. After a year, the seven lines are spread over five files, and nobody can tell you any more what happens to a customer after the third day.

On this page, you build something that gives you the seven lines back. You write the function as if servers never broke, and it runs to its end, whatever happens to the servers. This is called **durable execution**, and such a function is called a **workflow**.

## Building the idea

### Step 1: A cook who forgets everything

Imagine a cook who forgets everything as soon as they sneeze. They have a recipe and a notebook. After every step, they write into the notebook what has come out of it.

The cook sneezes. They look around. There is a kitchen, a recipe and a notebook. So they begin at the first line of the recipe: "Break three eggs into a bowl." The notebook says: "1: done, blue bowl." So they don't do it, but now they know which bowl. "Weigh the flour." The notebook says: "2: done, 250 grams." Good. "Put the cake into the oven." There is no 3 in the notebook. This is new, so they do it.

After a few seconds of reading, they are exactly where they were before, and they know everything that they knew. It even works if somebody else comes in and goes on.

Where is the memory of this kitchen? It isn't in a head. It is in two things on the table. The recipe says what comes after what, and the notebook says how it went.

### Step 2: One gate and a journal

Now do the same with our function. The cook is a server, and the recipe is the function. The notebook is called the **journal**. And between the function and the world, there is a gate. Everything that does something out there has to go through this gate, as a *step*:

```python
receipt = ctx.step("charge", charge)
```

The gate has one simple rule:

1. If the journal already has an answer at this place, give it back, and do nothing.
2. If not, do the step, write the answer into the journal, and then give it back.

After a crash, somebody starts the function *again from its first line*, with the old journal:

| Step | First life | Second life |
| --- | --- | --- |
| charge | done, "receipt 17" | from the journal |
| account | done, "ok" | from the journal |
| mail | *the power fails* | done, "ok" |

In its second life, the function runs through everything that it has done before, in a few milliseconds. It gets the same answers, so `receipt` is "receipt 17" again. Every loop has counted as far as before, and every `if` has gone the same way. Then the function is where it was, and goes on. It has noticed nothing.

Nobody has saved the memory of the function. It is *made again* from the journal. You know this from the [replicated log](/distributed-systems/consensus/replicated-log/): the same start and the same entries lead to the same end. Playing the old entries again is called *replay*.

### Step 3: Same answers, same way

All of this hangs on one sentence: if the function gets the same answers, it must go the same way. When does it not?

- **It looks at the clock.** `if hour() < 12:` goes one way at eleven, and another way after the restart at noon.
- **It throws a coin.** `random.choice(...)` or `uuid4()` is different in every life.
- **It asks somebody without using the gate.** A price, a setting or a file can be another one tomorrow.
- **It runs over a set.** Python mixes the order of the strings in a `set` anew with every start.

In its second life, the function then asks for "trial", and at this place, the journal says "account". The engine can't know which one is right. So it compares the names, and if they don't fit, it stops. That is better than a wrong answer.

You don't have to learn a list of forbidden things. Ask one question for every line: **would I get the same answer tomorrow, on another server?** If not, put it into a step. Then the answer is written down once, and stays.

{% include drill.html id="ds-dur-gate" %}

### Step 4: Done, but not written down

Between "do the step" and "write it down", the power can fail. The card has been charged, and the journal doesn't know. In the next life, the gate does it again.

No engine can close this gap. The bank is one place, and the journal is another one. You have met this in [Retries and Idempotency](/distributed-systems/foundations/retries-and-idempotency/), and the way out is the same. Send a key along that is the same in every life, so that the bank knows the request again.

The engine has such a key for free: the name of the workflow and the *place in the journal*, for example `customer-17/0`. Don't take the name of the step. If a function asks five questions in a loop, all five steps are called "ask", and the other side would answer only the first one.

One condition hides in this key: the name has to belong to *one run*. A customer signs up once, so `customer-17` holds. But take a subscription that is charged every month under the name `sub-17`. If that workflow is ever started a second time under the same name, and Step 9 will do this on purpose, place 0 of the second run is `sub-17/0` again. The bank says "I have this one already", takes nothing, and answers yes. So every run gets a name of its own. For money there is a key that is safer still, because it says what may happen once: `sub-17/2027-01`.

So this is the honest promise: every answer is *written down* once. The step itself can be *done* more than once, and your key makes that harmless.

### Step 5: No is an answer, too

An order needs a guitar from the warehouse, money from the bank, and a courier. The courier says no, because the guitar is too long. Now the first two have to be taken back. You know this as a [saga](/distributed-systems/transactions/sagas/). With our gate, it is an ordinary function with `try` and `except`:

```python
way_back = []
try:
    ctx.step("reserve", reserve)
    way_back.append("release")
    ctx.step("charge", charge)
    way_back.append("refund")
    ctx.step("courier", courier)
except Refused:
    for name in reversed(way_back):
        ctx.step(name, ...)
```

The list `way_back` is only a variable in memory. But that is fine, because after a crash it is made again, like everything else.

It only works if the gate writes down the no as well, and throws it again in the next life. The function must get to hear *everything* a second time, also what it didn't like.

And if there is no answer at all? You know from the saga that silence isn't a no. The gate asks again, with the same key, and waits a little longer each time. The function doesn't notice any of this. Only if the gate gives up, after ten tries or after an hour, does it write something down.

But it must not write a no. A no means "nothing has happened", and nobody knows that here. Perhaps the bank took the money at the first try, and only its answers got lost. Now look at the function above. After a no from `charge`, there is no `refund` on the list, so the customer would pay for a guitar that goes back on the shelf. Giving up is a third answer: ***I don't know***. The gate writes that down, and the function has to take this step back as well.

A plain refund is not enough for that. If no money was taken, the refund changes nothing. Then the first request, which was only slow, arrives after it, and the customer has paid. So the function asks the bank to make the key *void*: whatever has happened under this key, or still will, doesn't count. [Sagas](/distributed-systems/transactions/sagas/#step-3-there-are-three-answers) plays this late charge in its exercise 5. In the function it is one more branch:

```python
except NoAnswer as gave_up:  # the gate has given up on one step
    ctx.step("void " + gave_up.step, ...)  # counts if it arrives late
    for name in reversed(way_back):
        ctx.step(name, ...)
```

If the bank has no such request, go on asking about the charge until there is an answer, and only then take it back. If nothing gets an answer, the order is set aside, and a person is called. (The small gate that you build below doesn't ask again, because in its little world everybody answers. The engine under "At work" does.)

{% include drill.html id="ds-dur-no" %}

### Step 6: Three days of sleep

`ctx.sleep(days=3)` sounds as if somebody had to wait. But nobody does:

{% include drill.html id="ds-dur-sleep" %}

A function that sleeps is one line in a table, with a time. A million of them can sleep, and it costs you nothing but a little disk space.

Waiting for a person works in the same way. "Kim has seven days to say yes" is a sleep that can end earlier, when a letter arrives. There is one trap in it. On day 7, nobody has answered, so the function gives the money back. Then the power fails. On day 8, Kim says yes after all. In its next life, the function looks for a letter, *finds* one, and goes the other way. So "nobody has answered" is also an answer, and it goes into the journal.

### Step 7: Who starts it again?

Any server that has the program and can reach the journals. It looks for a workflow that is due, takes it for a while, and starts it from its first line. This is exactly the [table of jobs](/distributed-systems/scaling/work-queues/#at-work-a-table-of-jobs) from the page about work queues. If the server dies, the time runs out, and somebody else takes the workflow.

But a server that is only slow comes back. Now two of them work on the same function. Is that bad?

Look at the journal. It is a table, and each place in it can be written *only once*. The faster one writes place 4. The slower one wants to write place 4 as well and gets an error. So it knows that it isn't needed any more, and stops. It is the same condition as on the [last page](/distributed-systems/frontier/object-storage/): only if nobody has written it before me. Whoever runs the function, it can go only one way.

### Step 8: The function changes on Monday

{% include drill.html id="ds-dur-monday" %}

This is the hardest part in real life. There are three ways, and most teams use all of them:

- **Let the old version finish.** Servers with the old program take the old workflows, and servers with the new program take the new ones. This is the cleanest way, if a workflow takes an hour. If it takes three months, you will soon have twenty old programs.
- **Ask in the function.** `if ctx.changed("with address"):` writes into the journal whether this workflow is old or new. Later, when all the old ones have ended, you take the question out.
- **Try it before.** Take a few hundred real journals and run the *new* function against them, without doing anything in the world. If it gets stuck on one of them, you know it now, and not on Monday night.

All three are about a journal that doesn't fit the new function. A release can also change what a step *sends*, with no new step at all. That one is [the first pitfall](#the-new-version-sends-something-else-for-a-step-who-has-already-sent-the-old-one).

### Step 9: Journals get long

A workflow sends a report every morning, for ten years. These are 7,300 lines, and every morning, the function runs through all of them again. The usual way out is to end the workflow after 100 days, and to let it start a fresh one, which gets what it needs as its input. The fresh one needs **a name of its own**, such as `report-17/2`. Under the old name, every key of [Step 4](#step-4-done-but-not-written-down) would come a second time, and the partners would answer from their memory and do nothing. (Temporal, the best-known engine, [stops a workflow](https://docs.temporal.io/workflow-execution/limits) at 51,200 entries.)

For the same reason, nothing large belongs into a journal. Put a picture into a [bucket](/distributed-systems/frontier/object-storage/), and write its name into the journal.

### Step 10: Why everybody talks about it now

The idea is old. But since 2025, there is a new kind of program that needs it badly: the AI agent. An agent asks a model, uses a tool, looks at the result and asks again. It does this for hours, and every question costs money.

Suppose that a question costs 40 cents, and that after one question in fifty, the program dies. Then this is what you pay, on average:

| Questions | With a journal | Without one |
| --- | ---: | ---: |
| 10 | $4 | $4 |
| 30 | $12 | $17 |
| 100 | $41 | $131 |
| 300 | $122 | $8,554 |

Without a journal, every crash means that all begins again. For ten questions, nobody notices. For 300, the agent hardly ever gets to the end. And money isn't even the worst part. If the agent has sent mails on its way, it sends them again.

### Step 11: Do you need an engine?

| What you have | What you take |
| --- | --- |
| all of it in one database | a transaction |
| one thing, to be done later | a [work queue](/distributed-systems/scaling/work-queues/) |
| the same four steps, always | a [saga in one table](/distributed-systems/transactions/sagas/#at-work-a-saga-in-one-table) |
| many steps, days of waiting, loops, people | an engine |

If you need one, there are two kinds.

- **A library** that puts its journals into *your* database. There is nothing new to run, and every server that has your program can go on with every workflow. It has one more advantage. If a step only changes something in this same database, then the change and the line in the journal can be one transaction, and the gap from Step 4 is gone.
- **A server of its own**, which keeps the journals and the clocks for all your services. They can be written in different languages. You have one more system to run, or to rent.

{% include drill.html id="ds-dur-which" %}

## What people get wrong

- **"The engine saves the memory of the function."** It saves only the answers. The memory is made again, by running the function from its first line.
- **"Every step is done exactly once."** It is *written down* once. If the power fails before that, it is done again, and only a key makes that harmless.
- **"My function doesn't use random numbers, so it is fine."** Look for clocks, settings, prices, and loops over a set. And look at the libraries that you call.
- **"The key is the name and the place, so it is new every time."** Only within one run. A second run under the same name begins at place 0 again and repeats every key. The bank answers yes to each of them and takes no money. Give each run its own name, or make the key from what may happen once.
- **"I got no answer, so I ask for a refund."** A refund for money that was never taken changes nothing, and the slow charge can still arrive after it. Ask for the key to be made void.
- **"There was an exception, so nothing has to be written down."** The function has heard it and has gone another way because of it. So it belongs into the journal.
- **"It is only a small new step, so I just deploy it."** The workflows that are asleep will wake up in the new function, with a journal from the old one.
- **"Such a workflow is expensive, because it runs for months."** It hardly ever runs. It sleeps, and a line in a table costs nothing.

## Try it yourself

{% include viz.html type="durable-replay" %}

You take every step, and you decide when the power fails.

1. Take the sign-up, with rule 1. Press **Next** four times, then **Pull the plug** and **Start again**. Go on to the end. What happens to the first two steps in the second life?
2. **Reset**, and pull the plug at the worst moment that you can find. What does the customer see on their bank statement? Then do the same with rule 2.
3. Take the sign-up that looks at the clock. Pull the plug after the account is in the journal, and start again.
4. Take the order, with rules 1 and 2. Go on until the money is back and written down. Now pull the plug. Then do the same with all three rules.

<details class="check" markdown="1">
<summary>What you should see</summary>

- **Step 1.** The function begins at its first line. "charge" and "account" get their answers from the journal, and nothing happens in the world. Only "mail" is really done.
- **Step 2.** The worst moment is after one press of **Next**: the card is charged, and the journal is still empty. In the second life, it is charged again. With the key, the bank knows the request and only gives its old answer.
- **Step 3.** The first life began at eleven, and the second one begins at twelve. So the function wants "trial", the journal says "account", and it is stuck.
- **Step 4.** With two rules, the function is stuck. It wants the courier, but at this place, the journal says "refund". The guitar stays reserved forever. With the third rule, the no is in the journal. The function hears it again and goes on with "release".

</details>

## Build it by hand

You will build the gate, a little world that can count, and an order with a way back. Then you let the power fail at every possible moment, once and also twice, and take away one rule after the other.

### Build 1: What can go wrong

```python
from collections import Counter
from collections.abc import Callable
from itertools import combinations


class Crash(Exception):
    """The power is gone. The journal is all that is left."""


class Refused(Exception):
    """A step has said no."""


class Stuck(Exception):
    """The function asks for something else than the journal says."""


class Power:
    """Fails at the chosen moments."""

    def __init__(self, fails_at: tuple = ()) -> None:
        self.fails_at = fails_at
        self.moments = 0

    def moment(self) -> None:
        self.moments += 1
        if self.moments in self.fails_at:
            raise Crash
```

There are three exceptions, and they mean very different things. `Crash` ends a life. `Refused` is an answer, and the function may catch it. `Stuck` means that the function and its journal don't fit together.

`Power` counts the moments at which something could go wrong, and fails at those that you choose. You know this trick from the page about [testing](/distributed-systems/operations/testing/).

### Build 2: The gate

```python
class Context:
    """The only gate between the function and the world, with a journal behind it."""

    def __init__(self, workflow: str, journal: list[tuple], power: Power) -> None:
        self.workflow, self.journal, self.power = workflow, journal, power
        self.place = 0

    def step(self, name: str, action: Callable[[str], str]) -> str:
        place, self.place = self.place, self.place + 1
        if place < len(self.journal):  # it was done in an earlier life
            written, kind, value = self.journal[place]
            if written != name:
                raise Stuck(f"place {place} is {written!r}, not {name!r}")
        else:
            kind, value = "yes", None
            try:
                value = action(self.key(place))
            except Refused as no:
                kind, value = "no", str(no)
            self.power.moment()  # it is done, but not written down
            self.write(name, kind, value)
            self.power.moment()
        if kind == "no":
            raise Refused(value)
        return value

    def key(self, place: int) -> str:
        return f"{self.workflow}/{place}"

    def write(self, name: str, kind: str, value: str | None) -> None:
        self.journal.append((name, kind, value))
```

`self.place` counts the steps of *this* life. If the journal is longer than that, the step was done in an earlier life. The gate compares the names and gives back what is written.

If not, the step is really done. A no from the other side is caught here and becomes a line in the journal, like a yes. Only at the very end does it become an exception again. So the function hears it in the same way in every life.

Look at the two calls of `moment`. The first one is the gap from Step 4: done, but not written down.

Try the gate. In the second life, the bank isn't asked again:

```python
# Try what you have so far.
journal = []
first_life = Context("order-17", journal, Power())
print(first_life.step("charge", lambda key: f"receipt for {key}"))
second_life = Context("order-17", journal, Power())
print(second_life.step("charge", lambda key: "the bank is asked again!"))
print(journal)
```

```text
receipt for order-17/0
receipt for order-17/0
[('charge', 'yes', 'receipt for order-17/0')]
```

### Build 3: The world

```python
class World:
    """Bank, warehouse and courier. They know each request again by its key."""

    def __init__(self, says_no: str = "courier") -> None:
        self.says_no = says_no
        self.happened: list[str] = []
        self.answers: dict[str, str] = {}

    def do(self, what: str) -> Callable[[str], str]:
        def action(key: str) -> str:
            if what == self.says_no:
                raise Refused(f"the {what} says no")
            if key not in self.answers:
                self.happened.append(what)
                self.answers[key] = f"{what} is done"
            return self.answers[key]

        return action
```

`happened` is what the bank, the warehouse and the courier would tell you if you asked them. If a key comes for the second time, nothing happens, and they give their old answer.

### Build 4: An ordinary function

```python
def order(ctx: Context, world: World) -> str:
    """An order over three services, as a plain function."""
    way_back = []
    try:
        ctx.step("reserve", world.do("reserve"))
        way_back.append("release")
        ctx.step("charge", world.do("charge"))
        way_back.append("refund")
        ctx.step("courier", world.do("courier"))
    except Refused as no:
        for name in reversed(way_back):
            ctx.step(name, world.do(name))
        return f"cancelled, {no}"
    return "on its way"


def run(function: Callable, engine: type, fails_at: tuple = ()) -> tuple:
    """Starts the function from its first line, until it ends or gets stuck."""
    world, journal, power = World(), [], Power(fails_at)
    while True:
        try:
            end = function(engine("order-17", journal, power), world)
        except Crash:
            continue
        except Stuck:
            end = "stuck"
        return end, world, journal, power.moments
```

There is no status in `order`, and no word about crashes. It is just what should happen.

`run` is the server. After a crash, it starts the function from its first line, with the same journal and the same world, but with a new `Context`. More isn't needed.

### Build 5: Every moment, and two rules less

```python
class NoKey(Context):
    def key(self, place: int) -> str:
        return f"request {self.power.moments}"  # a new one each time


class ForgetsNo(Context):
    def write(self, name: str, kind: str, value: str | None) -> None:
        if kind == "yes":
            super().write(name, kind, value)
```

One engine makes a new key every time. The other one writes down only what has worked. Now let the power fail at each of the first twelve moments, and at each pair of them:

```python
end, world, journal, _ = run(order, Context, fails_at=(3, 7))
print("answer: ", end)
print("journal:", ", ".join(f"{name} {kind}" for name, kind, _ in journal))
print("world:  ", ", ".join(world.happened))

print("\nengine       runs   fine   twice   stuck")
for engine in Context, NoKey, ForgetsNo:
    n = Counter()
    for fails_at in [(a,) for a in range(1, 13)] + [*combinations(range(1, 13), 2)]:
        end, world, _, moments = run(order, engine, fails_at)
        if moments < max(fails_at):
            continue  # it was over before the power failed
        twice = len(world.happened) > len(set(world.happened))
        n["twice" if twice else "stuck" if end == "stuck" else "fine"] += 1
    print(f"{engine.__name__:10}{n.total():7}{n['fine']:7}{n['twice']:8}{n['stuck']:8}")
```

### Check it

- The first order was hit by two power cuts, and still, each thing has happened once. The journal has five lines, and one of them is a no.
- With the whole engine, all 60 runs are fine.
- Without a fixed key, something happens twice in 38 of 60 runs.
- Without the no in the journal, 23 of 59 runs get stuck. In each of these, a guitar stays reserved that nobody will ever buy.
- Break it on purpose: let `order` throw a coin before it charges, with `if random.random() < 0.5: ctx.step("gift wrap", world.do("gift wrap"))`. Now some runs get stuck with the whole engine, too, and in some, a thing even happens twice. How can that be, with a key? The key is the *place* in the journal, "step 1". In the first life, "gift wrap" stood at this place, and in the second one "charge" does. A key protects you only as long as the same step always stands at the same place. Then put the coin itself into a step.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **The function that looks at the clock.** A sign-up before noon gets an account, and later only a trial. Everything takes an hour, and the first life begins at ten. So the hour is ten plus the number of things that have happened in the world so far, `10 + len(world.happened)`. Let the power fail at each of the six moments. How many end well? Then put the choice into a step. (Two are fine, three are stuck, and one is wrong without a sign. Then all eight are fine)
2. **Five questions in a loop.** An agent asks a model five questions, and each step has the name "ask". Take the name of the step as the key, and count what the model really gets. Then take the place. (1 question, then 5)
3. **Three days that end.** Write `sleep` for this engine. All servers are started again every night at three o'clock. When does the mail go out? What happens if the hour isn't in the journal, and every life counts three days from its own beginning? (After 72 hours and 5 starts. Without the hour, never)
4. **Kim says yes, but too late.** Write `wait_for` with a limit of seven days. On day 7, nobody has answered, and the money goes back. The power fails, and on day 8, Kim says yes. (Stuck, if "nobody has answered" isn't in the journal. "given back", if it is)
5. **One more step on Tuesday.** A workflow has three steps: "charge", "account" and "mail". Add a step "check address" after "charge". On Monday, four customers have come as far as 0, 1, 2 and 3 steps. Which ones get stuck on Tuesday? Then write `ctx.changed`, so that old ones stay on their old way. (Two of four, then none)
6. **The loop that mixes.** Start Python ten times and let it run over a `set` with five names. In how many different orders does it go? How do you repair a workflow that does this? (10, and with one word)
7. **A report for ten years.** A workflow sends a report every morning and then sleeps until the next one. Each morning, it runs through its whole journal. How many lines does it read in ten years? And with a new journal every 30 days? Count two lines a day, and each morning the lines of the days before. (13,318,850 and 105,650)
8. **What a journal is worth.** An agent asks 300 questions at 40 cents, and it dies after one question in fifty. What does it cost on average, with a journal and without one? (122 and 8,554 dollars)

<details class="check" markdown="1">
<summary>Hints: where do you begin?</summary>

- **Exercise 1.** You don't need a real clock. `10 + len(world.happened)` is enough: everything that has happened took an hour. To find the wrong one, compare the journal with `world.happened`.
- **Exercise 2.** Write a small class that takes `Context` and only changes the key.
- **Exercise 3.** `sleep` is a step whose answer is an hour. If this hour isn't over, throw an exception `Pause`. Whoever started the function catches it, and starts the function again at the next night or at that hour, whichever comes first.
- **Exercise 4.** Look for the letter inside a step. If none has come and there is still time, throw `Pause` from inside. Then nothing is written down.
- **Exercise 5.** A crash at moment 4 leaves exactly two lines in the journal. `changed` has to look at the journal *before* it calls `step`.
- **Exercise 6.** With `PYTHONHASHSEED=1` in the environment, a start always has the same order. Use the numbers 1 to 10, so that your result doesn't change.
- **Exercise 8.** Let E be the number of questions that it takes to finish 5 of them in one go. How many does it take for 6?

</details>

<details class="check" markdown="1">
<summary>Solution 1: the function that looks at the clock</summary>

```python
# Goes below the program from "In code".
def hour(world: World) -> int:
    return 10 + len(world.happened)  # everything takes an hour


def sign_up(ctx: Context, world: World) -> str:
    ctx.step("charge", world.do("charge"))
    kind = "account" if hour(world) < 12 else "trial"
    ctx.step(kind, world.do(kind))
    ctx.step("mail", world.do("mail"))
    return "done"


def careful(ctx: Context, world: World) -> str:
    ctx.step("charge", world.do("charge"))
    kind = ctx.step("kind", lambda key: "account" if hour(world) < 12 else "trial")
    ctx.step(kind, world.do(kind))
    ctx.step("mail", world.do("mail"))
    return "done"


if __name__ == "__main__":
    for function, moments in (sign_up, 6), (careful, 8):
        ends = Counter()
        for fails_at in range(1, moments + 1):
            end, world, journal, _ = run(function, Context, (fails_at,))
            written = {name for name, _, _ in journal}
            wrong = end == "done" and not written >= set(world.happened)
            ends["wrong" if wrong else end] += 1
        print(f"{function.__name__}:", dict(ends))
```

```text
sign_up: {'done': 2, 'wrong': 1, 'stuck': 3}
careful: {'done': 8}
```

Only two of six are really fine. Three get stuck. And one is worse, because it looks good: the account was created, but its line was lost with the power. After the restart, it is noon. The function asks for a trial, *with the same key*, and gets the old answer. So the journal says "trial", and the customer has an account. A key protects you only if the same key always means the same thing.

With the choice in a step, the function goes the same way in every life. Everything that is decided before the first crash stays decided.

</details>

<details class="check" markdown="1">
<summary>Solution 2: five questions in a loop</summary>

```python
# Goes below the program from "In code".
class NameAsKey(Context):
    def step(self, name: str, action: Callable[[str], str]) -> str:
        return super().step(name, lambda key: action(f"{self.workflow}/{name}"))


def agent(ctx: Context, world: World) -> str:
    """Asks a model five questions, one after the other."""
    return ", ".join(ctx.step("ask", world.do("ask")) for _ in range(5))


if __name__ == "__main__":
    for engine in NameAsKey, Context:
        _, world, journal, _ = run(agent, engine)
        asked = len(world.happened)
        print(f"{engine.__name__}: {len(journal)} answers for {asked} questions")
```

```text
NameAsKey: 5 answers for 1 questions
Context: 5 answers for 5 questions
```

With the name as the key, all five questions have the same one: `order-17/ask`. The world answers the first and takes the others for repetitions. The agent gets five answers, all the same, and nobody sees an error.

The place in the journal is different for each of them, and still the same in every life. It is just what a key has to be.

</details>

<details class="check" markdown="1">
<summary>Solution 3: three days that end</summary>

```python
# Goes below the program from "In code".
class Pause(Exception):
    """There is nothing to do before this hour."""


def sleep(ctx: Context, now: int, hours: int) -> None:
    wake = ctx.step("wake me at", lambda key: now + hours)
    if now < wake:
        raise Pause(wake)


def sleep_again(ctx: Context, now: int, hours: int) -> None:
    raise Pause(now + hours)  # three days from now, whenever "now" is


def sign_up(sleep: Callable) -> str:
    """Begins at ten o'clock. Every night at three, all servers are started again."""
    now, starts, journal, world = 10, 0, [], World()
    while now < 60 * 24:
        starts += 1
        ctx = Context("customer-1", journal, Power())
        try:
            ctx.step("charge", world.do("charge"))
            sleep(ctx, now, hours=72)
            ctx.step("mail", world.do("mail"))
            return f"a mail after {now - 10} hours, {starts} starts"
        except Pause as pause:
            next_night = (now - 3) // 24 * 24 + 24 + 3
            now = min(pause.args[0], next_night)
    return f"no mail in 60 days, {starts} starts"


if __name__ == "__main__":
    print("without a journal:", sign_up(sleep_again))
    print("with a journal:   ", sign_up(sleep))
```

```text
without a journal: no mail in 60 days, 60 starts
with a journal:    a mail after 72 hours, 5 starts
```

Without a journal, the function waits for three days *from now*, and every night, "now" is another day. It would never end. In a real system, you would find this out after a week, because the customers don't get their mail.

With the journal, the first life writes down Thursday, ten o'clock. All the others only compare. The function has been started five times: at the beginning, after three nights, and at the end.

</details>

<details class="check" markdown="1">
<summary>Solution 4: Kim says yes, but too late</summary>

```python
# Goes below the program from "In code".
class Pause(Exception):
    """There is nothing to do before this day."""


def wait_for(ctx: Context, letters: dict, name: str, days: int, careful: bool):
    until = ctx.step(f"{name} until", lambda key: letters["today"] + days)

    def look(key: str = ""):
        if name not in letters and letters["today"] < until:
            raise Pause(until)
        return letters.get(name)

    return ctx.step(name, look) if careful else look()


def expense(ctx: Context, world: World, letters: dict, careful: bool) -> str:
    """Kim has seven days to say yes. Then the money goes back."""
    if wait_for(ctx, letters, "yes from Kim", 7, careful):
        ctx.step("pay", world.do("pay"))
        ctx.step("mail", world.do("mail"))
        return "paid"
    ctx.step("give back", world.do("give back"))
    ctx.step("mail", world.do("mail"))
    return "given back"


def story(answer_on: int, careful: bool, fails_at: tuple = ()) -> str:
    world, journal, power, letters = World(), [], Power(fails_at), {}
    for letters["today"] in range(30):
        if letters["today"] == answer_on:
            letters["yes from Kim"] = "yes"
        try:
            return expense(Context("trip-5", journal, power), world, letters, careful)
        except Stuck as why:
            return f"stuck, {why}"
        except (Pause, Crash):
            pass  # tomorrow, somebody starts it again
    return "never ends"


if __name__ == "__main__":
    print("Kim says yes on day 2: ", story(2, careful=True))
    print("Kim says nothing:      ", story(99, careful=True))
    print("On day 7, the money goes back. The power fails. On day 8, Kim says yes:")
    print("  not written down:    ", story(8, careful=False, fails_at=(4,)))
    print("  written down:        ", story(8, careful=True, fails_at=(6,)))
```

```text
Kim says yes on day 2:  paid
Kim says nothing:       given back
On day 7, the money goes back. The power fails. On day 8, Kim says yes:
  not written down:     stuck, place 1 is 'give back', not 'pay'
  written down:         given back
```

In the careless engine, only the steps "until" and "give back" are in the journal. On day 8, the function looks for a letter and finds one. It wants to pay, but at this place, the journal says "give back".

In the careful one, there is a line "yes from Kim: nobody has answered" in between. The letter comes too late for this workflow, and that is right. If you want something to happen with it, then that is a new decision, and a new workflow.

</details>

<details class="check" markdown="1">
<summary>Solution 5: one more step on Tuesday</summary>

```python
# Goes below the program from "In code".
class Newer(Context):
    def changed(self, name: str) -> bool:
        """Did this workflow come here after the change? The answer is written down."""
        if self.place < len(self.journal) and self.journal[self.place][0] != name:
            return False  # it came past this line before there was a change
        return self.step(name, lambda key: "new") == "new"


def monday(ctx: Context, world: World) -> str:
    for name in ("charge", "account", "mail"):
        ctx.step(name, world.do(name))
    return "done"


def tuesday(ctx: Context, world: World) -> str:
    for name in ("charge", "check address", "account", "mail"):
        ctx.step(name, world.do(name))
    return "done"


def careful_tuesday(ctx: Newer, world: World) -> str:
    ctx.step("charge", world.do("charge"))
    if ctx.changed("with address"):
        ctx.step("check address", world.do("check address"))
    ctx.step("account", world.do("account"))
    ctx.step("mail", world.do("mail"))
    return "done"


if __name__ == "__main__":
    for function in tuesday, careful_tuesday:
        for steps in range(4):
            world, journal = World(), []
            if steps:  # on Monday, it comes as far as this
                try:
                    monday(Newer("customer-1", journal, Power((2 * steps,))), world)
                except Crash:
                    pass
            try:
                end = function(Newer("customer-1", journal, Power()), world)
            except Stuck as why:
                end = f"stuck, {why}"
            print(f"{function.__name__}, {steps} steps on Monday: {end}")
```

```text
tuesday, 0 steps on Monday: done
tuesday, 1 steps on Monday: done
tuesday, 2 steps on Monday: stuck, place 1 is 'account', not 'check address'
tuesday, 3 steps on Monday: stuck, place 1 is 'account', not 'check address'
careful_tuesday, 0 steps on Monday: done
careful_tuesday, 1 steps on Monday: done
careful_tuesday, 2 steps on Monday: done
careful_tuesday, 3 steps on Monday: done
```

If you only try it with a fresh sign-up, or with one that has done a single step, everything looks fine. The two others get stuck. The one with three steps was even done, and only had to write down its end.

`changed` looks into the journal. If there is already something else at this place, then this workflow has been here before the change, and goes its old way. If the journal has nothing at this place, the workflow comes here for the first time. It writes down that it is a new one, and does the new step. Compare the second line of the output with the third: the customer with one step gets the check, and the one with two steps doesn't.

</details>

<details class="check" markdown="1">
<summary>Solution 6: the loop that mixes</summary>

```python
# This one stands alone.
import os
import subprocess
import sys

PROGRAM = "print(*{what}({'Ann', 'Bob', 'Cem', 'Dana', 'Eve'}))"


def orders(what: str) -> int:
    """Starts Python ten times. In how many different orders does the loop run?"""
    seen = set()
    for seed in range(1, 11):
        code = PROGRAM.replace("{what}", what)
        env = {**os.environ, "PYTHONHASHSEED": str(seed)}
        start = [sys.executable, "-c", code]
        seen.add(subprocess.run(start, env=env, capture_output=True).stdout)
    return len(seen)


if __name__ == "__main__":
    print("a loop over the set:   ", orders("list"), "orders in 10 starts")
    print("a loop over sorted(…): ", orders("sorted"), "order in 10 starts")
```

```text
a loop over the set:    10 orders in 10 starts
a loop over sorted(…):  1 order in 10 starts
```

Ten starts, ten orders. Within one start, the order stays the same, so you never see it in a small test. It only happens after a restart, and then the function asks for "mail to Dana" where the journal says "mail to Bob".

`sorted` is enough. A list or a `dict` is fine, too, because they keep the order in which they were filled.

</details>

<details class="check" markdown="1">
<summary>Solution 7: a report for ten years</summary>

```python
# This one stands alone.
def lines_read(days: int, new_journal_after: int) -> int:
    """Two lines a day: "sleep" and "report". Each morning, the function starts again."""
    read = lines = 0
    for day in range(1, days + 1):
        read += lines  # everything that is in the journal by now
        lines += 2
        if day % new_journal_after == 0:
            lines = 0
    return read


if __name__ == "__main__":
    print("new journal after    lines read in ten years")
    for days in (3_650, 365, 30, 1):
        print(f"{days:12} days{lines_read(3_650, days):27,}")
```

```text
new journal after    lines read in ten years
        3650 days                 13,318,850
         365 days                  1,328,600
          30 days                    105,650
           1 days                          0
```

Every morning, the function reads everything that is already there. After ten years, these are 13 million lines, for 3,650 reports. It is the same sum as for the long list on the [last page](/distributed-systems/frontier/object-storage/): if you read or write everything again each time, the work grows with the square.

With a new journal every month, it is 126 times less. The new workflow gets what it needs as its input, for example the number of the next report.

</details>

<details class="check" markdown="1">
<summary>Solution 8: what a journal is worth</summary>

```python
# This one stands alone.
PRICE = 0.40  # dollars for one question to the model
CRASH = 0.02  # after each question


def from_the_beginning(steps: int) -> float:
    """How many questions does it take, if every crash means that all begins again?"""
    asked = 0.0
    for _ in range(steps):
        asked = (asked + 1) / (1 - CRASH)
    return asked


def with_a_journal(steps: int) -> float:
    return steps / (1 - CRASH)  # only the last question is asked again


if __name__ == "__main__":
    print("questions   with a journal   without one")
    for steps in (10, 30, 100, 300):
        one, other = PRICE * with_a_journal(steps), PRICE * from_the_beginning(steps)
        print(f"{steps:9}{one:15,.0f} ${other:12,.0f} $")
```

```text
questions   with a journal   without one
       10              4 $           4 $
       30             12 $          17 $
      100             41 $         131 $
      300            122 $       8,554 $
```

Without a journal, you have to come through all questions in one go. To finish question 5, you must have finished question 4, and then ask once more. With a chance of 2 in 100, all of it was for nothing, and you begin again. That is the line `(asked + 1) / (1 - CRASH)`.

For few questions, there is hardly a difference. But it doesn't grow in a straight line. Each time you add 35 questions, the price about doubles. So the question isn't "how often does it crash?", but "how long is the way that I have to go in one go?".

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
step(name, action)
    place = number of steps so far in this life
    the journal has a line at this place?
        its name is another one?      stop, the function is stuck
    else
        do the action, with the key "workflow/place"
        write name and answer into the journal, a yes or a no
    the answer is a no?               throw it into the function
    give the answer back

after a crash
    start the function from its first line, with the same journal
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter
from collections.abc import Callable
from itertools import combinations


class Crash(Exception):
    """The power is gone. The journal is all that is left."""


class Refused(Exception):
    """A step has said no."""


class Stuck(Exception):
    """The function asks for something else than the journal says."""


class Power:
    """Fails at the chosen moments."""

    def __init__(self, fails_at: tuple = ()) -> None:
        self.fails_at = fails_at
        self.moments = 0

    def moment(self) -> None:
        self.moments += 1
        if self.moments in self.fails_at:
            raise Crash


class Context:
    """The only gate between the function and the world, with a journal behind it."""

    def __init__(self, workflow: str, journal: list[tuple], power: Power) -> None:
        self.workflow, self.journal, self.power = workflow, journal, power
        self.place = 0

    def step(self, name: str, action: Callable[[str], str]) -> str:
        place, self.place = self.place, self.place + 1
        if place < len(self.journal):  # it was done in an earlier life
            written, kind, value = self.journal[place]
            if written != name:
                raise Stuck(f"place {place} is {written!r}, not {name!r}")
        else:
            kind, value = "yes", None
            try:
                value = action(self.key(place))
            except Refused as no:
                kind, value = "no", str(no)
            self.power.moment()  # it is done, but not written down
            self.write(name, kind, value)
            self.power.moment()
        if kind == "no":
            raise Refused(value)
        return value

    def key(self, place: int) -> str:
        return f"{self.workflow}/{place}"

    def write(self, name: str, kind: str, value: str | None) -> None:
        self.journal.append((name, kind, value))


class World:
    """Bank, warehouse and courier. They know each request again by its key."""

    def __init__(self, says_no: str = "courier") -> None:
        self.says_no = says_no
        self.happened: list[str] = []
        self.answers: dict[str, str] = {}

    def do(self, what: str) -> Callable[[str], str]:
        def action(key: str) -> str:
            if what == self.says_no:
                raise Refused(f"the {what} says no")
            if key not in self.answers:
                self.happened.append(what)
                self.answers[key] = f"{what} is done"
            return self.answers[key]

        return action


def order(ctx: Context, world: World) -> str:
    """An order over three services, as a plain function."""
    way_back = []
    try:
        ctx.step("reserve", world.do("reserve"))
        way_back.append("release")
        ctx.step("charge", world.do("charge"))
        way_back.append("refund")
        ctx.step("courier", world.do("courier"))
    except Refused as no:
        for name in reversed(way_back):
            ctx.step(name, world.do(name))
        return f"cancelled, {no}"
    return "on its way"


def run(function: Callable, engine: type, fails_at: tuple = ()) -> tuple:
    """Starts the function from its first line, until it ends or gets stuck."""
    world, journal, power = World(), [], Power(fails_at)
    while True:
        try:
            end = function(engine("order-17", journal, power), world)
        except Crash:
            continue
        except Stuck:
            end = "stuck"
        return end, world, journal, power.moments


class NoKey(Context):
    def key(self, place: int) -> str:
        return f"request {self.power.moments}"  # a new one each time


class ForgetsNo(Context):
    def write(self, name: str, kind: str, value: str | None) -> None:
        if kind == "yes":
            super().write(name, kind, value)


if __name__ == "__main__":
    end, world, journal, _ = run(order, Context, fails_at=(3, 7))
    print("answer: ", end)
    print("journal:", ", ".join(f"{name} {kind}" for name, kind, _ in journal))
    print("world:  ", ", ".join(world.happened))

    print("\nengine       runs   fine   twice   stuck")
    for engine in Context, NoKey, ForgetsNo:
        n = Counter()
        for fails_at in [(a,) for a in range(1, 13)] + [*combinations(range(1, 13), 2)]:
            end, world, _, moments = run(order, engine, fails_at)
            if moments < max(fails_at):
                continue  # it was over before the power failed
            twice = len(world.happened) > len(set(world.happened))
            n["twice" if twice else "stuck" if end == "stuck" else "fine"] += 1
        print(f"{engine.__name__:10}{n.total():7}{n['fine']:7}{n['twice']:8}{n['stuck']:8}")
```

</div>
</div>

Output:

```text
answer:  cancelled, the courier says no
journal: reserve yes, charge yes, courier no, refund yes, release yes
world:   reserve, charge, refund, release

engine       runs   fine   twice   stuck
Context        60     60       0       0
NoKey          60     22      38       0
ForgetsNo      59     36       0      23
```

## At work: an engine for many servers

Our first engine lives in the memory of one program. This one keeps its journals in a database file, so any number of programs can work with it. It can sleep, and it can wait for a letter.

```python
"""A small engine for functions that run for days. One database file is enough."""
import json
import multiprocessing
import os
import random
import sqlite3
import tempfile
import time
from collections.abc import Callable

LOAN = 1.0  # seconds, then a worker is taken for dead
TABLES = """
CREATE TABLE workflow (id TEXT PRIMARY KEY, function TEXT, due REAL, answer TEXT,
                       tries INTEGER DEFAULT 0, trouble TEXT);
CREATE TABLE journal (workflow TEXT, place INTEGER, name TEXT, kind TEXT, value TEXT,
                      PRIMARY KEY (workflow, place));
CREATE TABLE letter (workflow TEXT, name TEXT, value TEXT, PRIMARY KEY (workflow, name));
CREATE TABLE world (key TEXT PRIMARY KEY, what TEXT, asked INTEGER);
"""
TAKE = """
UPDATE workflow SET due = :now + :loan, tries = tries + 1
WHERE id = (SELECT id FROM workflow WHERE due <= :now ORDER BY due LIMIT 1)
RETURNING id, function, due, tries
"""


class Refused(Exception):
    """A step has said no."""


class Pause(Exception):
    """There is nothing to do before this time."""


class Context:
    def __init__(self, db: sqlite3.Connection, workflow: str) -> None:
        self.db, self.workflow, self.place = db, workflow, 0

    def step(self, name: str, action: Callable[[str], object]) -> object:
        place, self.place = self.place, self.place + 1
        row = self.db.execute(
            "SELECT name, kind, value FROM journal WHERE workflow = ? AND place = ?",
            (self.workflow, place)).fetchone()
        if row is None:
            kind, value = "yes", None
            try:
                value = action(f"{self.workflow}/{place}")
            except Refused as no:
                kind, value = "no", str(no)
            row = (name, kind, json.dumps(value))
            self.db.execute("INSERT INTO journal VALUES (?, ?, ?, ?, ?)",
                            (self.workflow, place, *row))
        if row[0] != name:
            raise RuntimeError(f"{self.workflow}: place {place} is {row[0]}, not {name}")
        if row[1] == "no":
            raise Refused(json.loads(row[2]))
        return json.loads(row[2])

    def sleep(self, seconds: float) -> None:
        wake = self.step("sleep until", lambda key: time.time() + seconds)
        if time.time() < wake:
            raise Pause(wake)

    def wait_for(self, name: str, seconds: float) -> str | None:
        """Waits for a letter, but not forever. That none has come is an answer, too."""
        until = self.step(f"{name} until", lambda key: time.time() + seconds)

        def look(key: str) -> str | None:
            row = self.db.execute(
                "SELECT value FROM letter WHERE workflow = ? AND name = ?",
                (self.workflow, name)).fetchone()
            if row is None and time.time() < until:
                raise Pause(until)
            return row and row[0]

        return self.step(name, look)

    def call(self, what: str) -> str:
        """Stands for the bank and all the others. They know a request by its key."""
        def action(key: str) -> str:
            self.db.execute("INSERT INTO world VALUES (?, ?, 1) "
                            "ON CONFLICT DO UPDATE SET asked = asked + 1", (key, what))
            time.sleep(0.01)  # it is done, but the answer is still on its way
            if random.random() < 0.2:
                raise TimeoutError(f"{what}: no answer")  # and never arrives
            return "done"

        return self.step(what, action)


def sign_up(ctx: Context) -> str:
    ctx.call("charge the card")
    ctx.call("create the account")
    ctx.sleep(0.5)  # three days
    ctx.call("send a mail")
    if ctx.wait_for("login", 2.0) is None:  # a week
        ctx.call("send a reminder")
        return "got a reminder"
    return "have logged in"


FUNCTIONS = {"sign_up": sign_up}


def connect(path: str) -> sqlite3.Connection:
    return sqlite3.connect(path, timeout=30, isolation_level=None)


def start(db: sqlite3.Connection, workflow: str, function: str) -> None:
    db.execute("INSERT OR IGNORE INTO workflow (id, function, due) VALUES (?, ?, ?)",
               (workflow, function, time.time()))


def send(db: sqlite3.Connection, workflow: str, name: str, value: str) -> None:
    db.execute("INSERT OR IGNORE INTO letter VALUES (?, ?, ?)", (workflow, name, value))
    db.execute("UPDATE workflow SET due = ? WHERE id = ? AND due IS NOT NULL",
               (time.time(), workflow))


def worker(path: str) -> None:
    """Takes what is due, and starts the function from its first line."""
    db = connect(path)
    while True:
        row = db.execute(TAKE, {"now": time.time(), "loan": LOAN}).fetchone()
        if row is None:
            time.sleep(0.02)
            continue
        workflow, function, mine, tries = row
        try:
            answer = FUNCTIONS[function](Context(db, workflow))
        except Pause as pause:
            db.execute("UPDATE workflow SET due = ?, tries = 0 WHERE id = ? AND due = ?",
                       (pause.args[0], workflow, mine))
        except sqlite3.IntegrityError:
            pass  # somebody else has written this place, so leave the rest to them
        except Exception as error:  # no answer. Ask again, and wait longer each time
            again = time.time() + min(0.01 * 2**tries, 1.0)  # at work: 1 s up to 1 hour
            db.execute("UPDATE workflow SET due = ?, trouble = ? WHERE id = ? AND due = ?",
                       (again, str(error), workflow, mine))
        else:
            db.execute("UPDATE workflow SET due = NULL, answer = ? WHERE id = ?",
                       (answer, workflow))


if __name__ == "__main__":
    path = os.path.join(tempfile.mkdtemp(), "engine.db")
    db = connect(path)
    db.executescript("PRAGMA journal_mode = WAL;" + TABLES)
    for n in range(40):
        start(db, f"customer-{n}", "sign_up")

    workers, logins = [], list(range(0, 40, 2))
    while db.execute("SELECT count(due) FROM workflow").fetchone()[0]:
        while len(workers) < 4:
            workers.append(multiprocessing.Process(target=worker, args=(path,)))
            workers[-1].start()
        time.sleep(0.05)
        if logins:
            send(db, f"customer-{logins.pop()}", "login", "hello")
        victim = workers.pop(random.randrange(4))
        victim.kill()  # without a goodbye, as in a power cut
        victim.join()
    for one in workers:
        one.kill()

    for answer, count in db.execute("SELECT answer, count(*) FROM workflow GROUP BY 1"):
        print(f"{count} customers {answer}")
    for what, count in db.execute("SELECT what, count(*) FROM world GROUP BY 1"):
        print(f"{what:20}{count:3} times")
```

Output:

```text
20 customers got a reminder
20 customers have logged in
charge the card      40 times
create the account   40 times
send a mail          40 times
send a reminder      20 times
```

There are 40 sign-ups and four worker processes. Every 50 milliseconds, one of the four is killed without a warning, and a new one is started, in the middle of whatever they were doing. And the bank and the others leave one request in five without an answer. 140 requests would have been enough. In our runs, between 184 and 195 were sent, one of them seven times, and the keys took care of that. In the end, everybody had an account, had paid once, and only those who hadn't logged in got a reminder.

Four places in this program are worth a second look:

- **`PRIMARY KEY (workflow, place)`** is the condition from Step 7. If two workers have the same workflow, only one of them can write place 4. The other one gets an `IntegrityError` and lets go.
- **`wait_for`** looks for the letter *inside* a step. So "nobody has answered" is written down, and a letter that comes too late doesn't change the way any more.
- **`except Exception`** in `worker` is for silence, and for mistakes in the function. Nothing goes into the journal, `trouble` says what has happened, and the workflow is due again a little later, each time twice as late. Without these lines, the first bank that doesn't answer would kill the first worker, and then the next one, until all are dead.
- **`AND due = ?`** closes a tiny gap. The worker has looked and found no letter. Before it writes "wake me on Sunday", the letter comes, and `send` writes "due now". Without this condition, the worker would overwrite that, and the letter would lie there until Sunday. This is the lost wake-up from [Waiting and Signalling](/distributed-systems/concurrency/waiting-and-signalling/). We have made the gap five milliseconds longer and sent 600 letters. One of them was only found at the end of the waiting time.

For real work, some things are missing. A step that takes longer than the loan has to renew it. A workflow that is still in trouble after twenty tries needs a person: `SELECT id, trouble FROM workflow WHERE tries > 20` belongs into an alarm, and such a workflow should no longer be taken. Both are on the page about [work queues](/distributed-systems/scaling/work-queues/). And somebody has to delete the journals of last year.

## At work: with a library

You will hardly write your own engine for real money. This is the sign-up with [DBOS](https://docs.dbos.dev/), a library for Python and some other languages. Install it with `pip install dbos`:

```python
from dbos import DBOS, SetWorkflowID

DBOS(config={"name": "shop", "system_database_url": "sqlite:///shop.sqlite"})


@DBOS.step(retries_allowed=True, max_attempts=5)
def charge(customer: str) -> str:
    key = f"{DBOS.workflow_id}/{DBOS.step_id}"
    print("the bank gets a request with the key", key)
    return "receipt 17"


@DBOS.step()
def mail(customer: str, text: str) -> None:
    print("mail to", customer + ":", text)


@DBOS.workflow()
def sign_up(customer: str) -> str:
    receipt = charge(customer)
    DBOS.sleep(5)  # three days
    mail(customer, "How do you like it?")
    if DBOS.recv("login", timeout_seconds=5) is None:  # a week
        mail(customer, "Are you still there?")
        return f"{receipt}, reminded"
    return f"{receipt}, has logged in"


def main() -> None:
    DBOS.launch()  # goes on with everything that isn't finished
    with SetWorkflowID("customer-ann"):
        run = DBOS.start_workflow(sign_up, "Ann")
    print(run.get_result())
    DBOS.destroy()


main()
```

Start it, and kill it during the first five seconds. Then start it again. The bank doesn't get a second request, and the mails arrive. If you kill it *inside* `charge`, the bank gets the request again, with the same key `customer-ann/1`.

And `max_attempts=5`? If `charge` fails five times, DBOS raises `DBOSMaxStepRetriesExceeded` in `sign_up`. That is the "I don't know" of Step 5, and not a no. Whoever catches it has to make the key void at the bank, so that a charge that arrives late doesn't count, or call a person.

And the name? We let a workflow charge three months as `sub-17`. Then we started a second one under the same name for the next three months, and a third one as `sub-17/2` (DBOS 3.9.0):

```text
the bank gets a request with the key sub-17/1
the bank gets a request with the key sub-17/2
the bank gets a request with the key sub-17/3
run 1: receipt for month 1, receipt for month 2, receipt for month 3
same name: receipt for month 1, receipt for month 2, receipt for month 3
the bank gets a request with the key sub-17/2/1
the bank gets a request with the key sub-17/2/2
the bank gets a request with the key sub-17/2/3
new name: receipt for month 4, receipt for month 5, receipt for month 6
```

The second start did nothing at all. DBOS knew the name and handed back the result of the first run. That is the name doing its work: it makes *starting* safe to repeat, which you want when a click comes twice. But months 4 to 6 were not charged, and no line said so. Our small engine fails in another way with the same end: it runs the second function, and the bank answers each old key with an old yes. Whichever engine you use, try once what it does with a name that it knows.

For a first try, a file for SQLite is enough. For real work, the makers recommend PostgreSQL.

Now change something in `sign_up`, and start the program while Ann's sign-up is still asleep. Nothing happens to it. DBOS writes the version of the program next to every workflow, and goes on only with those of its own version. That is the first way from Step 8. For the second one, there is `DBOS.patch`.

The names are different in every engine, but the parts are the same:

| Here | DBOS | Temporal |
| --- | --- | --- |
| `step` | `@DBOS.step()` | an *activity* |
| `sleep` | `DBOS.sleep` | `workflow.sleep` |
| `wait_for` | `DBOS.recv` | a *signal* |
| `send` | `DBOS.send` | `handle.signal` |
| `changed` | `DBOS.patch` | `workflow.patched` |

Whichever you take, look up four things first: What is the key of a step? How often does it try again, and what happens then? What does it do when the function has changed? How long may a journal get?

## Carry it through: the sign-up moves into the engine

This is practice in [carrying a repair through](/distributed-systems/foundations/carrying-it-through/). The repair comes from this page. The work is in the three looks.

> The sign-up from the top of this page, in the form that it has in most companies: a column `status`, a job at night that looks for customers who have waited for three days, and another one for those who haven't logged in. 400 customers sign up each day. The payment company takes a key with each request, and the mail service takes none. A support tool shows the `status` of a customer, and a monthly report counts the rows with `status = 'active'`. The repair is decided: the seven lines become a workflow, with a library that keeps its journals in your database.

Write down what each of the three looks finds. Then open the boxes.

<details class="check" markdown="1">
<summary>What is here already?</summary>

**Work that is on its way.** Here this is the biggest part. A sign-up takes up to ten days, so 400 × 10 = 4,000 customers are somewhere in the middle at every moment. They have a `status` and no journal.

It is tempting to write a journal for each of them, so that the new function can take over: "charge: receipt 81", "account: done", "sleep: until Thursday". Don't. A journal says exactly which steps are done. A `status` is less exact. Does `mailed` mean that the mail is out, or that the job was about to send it when it wrote the word? That depends on the order of two lines in a job that somebody wrote three years ago, and it never mattered until today. A made-up journal that is wrong by one line sends a mail twice or never, or charges a card again.

So the old customers finish in the old way. Each customer belongs to one world from the first day to the last, and a column says which one.

**What is already wrong?** What the old way has left behind: customers who are charged and have no account, because a job died between two lines. *Find them:* `status = 'charged'` for more than an hour. Somebody finishes them by hand, and now is the time. The plan below waits until the old world is empty, and these customers would keep it from ever getting there.

**What can't I change?** Two partners and two readers.

- *The payment company* takes a key, and [Step 4](#step-4-done-but-not-written-down) gave you one: the name of the workflow and the place in the journal.
- *The mail service* takes none. So a mail can go out twice when the power fails at the wrong moment. For "How do you like it?" you can live with that. Write it into the plan, so that nobody finds it later as a surprise.
- *The support tool* shows the `status` of a customer, and *the monthly report* counts the rows with `status = 'active'`. A customer of the new world has a journal and no `status`. So the report would show that sign-ups fell to zero on the day of the change. As long as anybody reads the column, the workflow writes it, in a step of its own.

</details>

<details class="check" markdown="1">
<summary>How do I get there?</summary>

The job at night asks: "Who was charged three days ago and has had no mail?" A customer of the new world fits that question. So the job writes to them, and the workflow writes to them too. Before the first workflow starts, the old jobs have to learn to leave the new customers alone.

| Step | Running after it | The way back |
| --- | --- | --- |
| 1. the tables for the journals, and a column `world` that says `old` in every row | the jobs | none needed |
| 2. the jobs take only rows with `world = 'old'` | the jobs | none needed |
| 3. the workflow: for the sign-ups of your colleagues, then for one customer in a hundred, then for all. It writes `world = 'new'` | both, each for its own customers | see below |
| 4. when no unfinished row with `world = 'old'` is left, the jobs go | the engine | none. That is why you wait |

"One customer in a hundred" is decided once for each customer, at the sign-up, and written into the row. A rule that throws a coin at every look would put a customer into both worlds.

**The way back from step 3** is a switch: new sign-ups go the old way again. The customers who are in the engine stay there and finish there, for the reason from the first look, turned around: no job can read a journal. So after a way back, the engine runs for ten more days. You have seen this in [Work Queues](/distributed-systems/scaling/work-queues/) and in [Sagas](/distributed-systems/transactions/sagas/): the line runs empty before those who serve it leave.

</details>

<details class="check" markdown="1">
<summary>What happens to it at work?</summary>

**Attack it.** *Pull the plug* between the charge and its line in the journal. The next life charges again with the same key, and the bank knows the request. That holds only if the key is the same in every life, so there is no `uuid4()` in the function ([Step 3](#step-3-same-answers-same-way)). *Let two come at once:* a slow server comes back and works on a workflow that another one has taken. Each place in the journal is written once ([Step 7](#step-7-who-starts-it-again)), so only one of them goes on. But both may have sent the mail.

*Asleep.* This attack is new here, and it is the hardest. The workflow itself sleeps, for days, and in that time you release a new version. Say that it sends a welcome present before the sleep. The 4,000 customers in the middle wake up in the new function. Each of them starts at the first line again, and its journal has "sleep" at the place where the function now asks for "present". [Step 8](#step-8-the-function-changes-on-monday) has the three ways out. For the plan, something else matters. Until today, a release changed tonight's job for everybody, and that was all. From now on, every release comes with a question that it never had: who is in the middle of this function?

**What does it lean on?** "Somebody takes the workflows that are due." If the workers of the engine are down, no mail goes out on day 3, and nothing fails loudly. The sign-up page works, cards are charged, and accounts are there. So it needs the alarm of the work queues: the age of the oldest workflow that is due and that nobody has taken. The jobs at night had the same weakness, and moving is a good moment to close it.

**Which number decides?** How long both worlds run. That is the longest time that a sign-up can take: 3 days of sleep and 7 days of waiting are 10, and a few more for mails that had to be tried again. Say 14. So step 4 comes two weeks after step 3 at the earliest, and a count decides it, not the calendar: zero unfinished rows with `world = 'old'`.

Now change one number in the story. The workflow is a subscription, and it is renewed after a year. Then the two worlds would live side by side for a year, and the made-up journal that you refused above becomes worth its risk. You would write it for a hundred customers first, and run the new function against these journals without doing anything in the world, as in Step 8. The same question gets another answer when one number changes. So that number, how long the longest one takes, is the first one to ask for.

</details>

## Pitfalls at work

The steps above make a function survive any crash, as long as the journal and the function stay what they were. This section is about the two days on which one of them changes: a release, and a restore. Each heading is a question that somebody with experience asks of any workflow that lives longer than a day. Ask it of your own first. Then read what it finds.

### The new version sends something else for a step. Who has already sent the old one?

**It shows itself like this.** On Monday a small release adds one step in front of the charge: it checks the address. The test that plays old journals against the new function passes. By Tuesday, three customers have been charged twice. All three signed up on Monday, during the minutes of the release.

[Step 8](#step-8-the-function-changes-on-monday) is about a journal that no longer fits the function. These three had a journal that was *shorter* than the world. Their charge was done and not yet written down, as in [Step 4](#step-4-done-but-not-written-down), when the servers were restarted with the new program.

```python
# This one stands alone.
class PowerCut(Exception):
    pass


class Bank:
    def __init__(self) -> None:
        self.charges: dict[str, int] = {}  # key -> euros

    def charge(self, key: str, euros: int) -> str:
        self.charges.setdefault(key, euros)  # a known key changes nothing
        return f"receipt for {key}"


class Gate:
    """The gate of this page: an answer from the journal, or do it and write."""

    def __init__(self, name: str, journal: list, dies_in: str = "") -> None:
        self.name, self.journal, self.dies_in = name, journal, dies_in
        self.place = 0

    def step(self, step: str, do) -> str:
        key = f"{self.name}/{self.place}"  # the key that the engine gives
        if self.place == len(self.journal):
            answer = do(key)
            if step == self.dies_in:
                raise PowerCut  # done, but not written down
            self.journal.append(answer)
        self.place += 1
        return self.journal[self.place - 1]


def charge(gate: Gate, bank: Bank, own_key: bool):
    def do(key: str) -> str:
        if own_key:
            key = f"{gate.name}/first charge"  # names what may happen once
        return bank.charge(key, 50)

    return do


def old(gate: Gate, bank: Bank, own_key: bool) -> None:
    gate.step("charge", charge(gate, bank, own_key))
    gate.step("account", lambda key: "ok")


def new(gate: Gate, bank: Bank, own_key: bool) -> None:
    gate.step("check the address", lambda key: "ok")  # Monday's new step
    gate.step("charge", charge(gate, bank, own_key))
    gate.step("account", lambda key: "ok")


def two_lives(second, own_key: bool) -> int:
    bank, journal = Bank(), []
    try:
        old(Gate("customer-17", journal, dies_in="charge"), bank, own_key)
    except PowerCut:
        pass
    second(Gate("customer-17", journal), bank, own_key)  # after the release
    return len(bank.charges)


if __name__ == "__main__":
    print("the old function goes on:", two_lives(old, False), "charge")
    print("the new function goes on:", two_lives(new, False), "charges")
    print("the new one, and the charge has a name of its own:",
          two_lives(new, True), "charge")
```

```text
the old function goes on: 1 charge
the new function goes on: 2 charges
the new one, and the charge has a name of its own: 1 charge
```

With the old function, the second life sends the charge under the key `customer-17/0`, the bank knows it, and nothing happens. With the new function, the charge is the *second* step. Its key is `customer-17/1`, and to the bank that is a new request. The journal could not warn anybody. It was empty, so there was no line that didn't fit.

The key "name and place" is only as stable as the places are. A key that names the thing which may happen once, "the first charge of customer 17", doesn't move when the function changes around it. And the key is only one part of what a step sends. A release that changes the *amount*, from 50 to 59.50 with tax, sends a different request under the same key. Some banks refuse that, and the workflow is stuck. Others give back the old receipt, and your books say 59.50 where 50 was taken.

**What to do.**

- **Give a name of its own to everything that costs money or can't be taken back.** The place in the journal is good enough for a question that may be asked twice.
- **Work out what you will send in one step, and send it in the next.** Then the amount is in the journal before the charge leaves, and a new version reads 50 from there.
- **Treat a change of a key or of an input like a new step.** Old workflows keep the old way, with `ctx.changed(...)` from Step 8.
- **Let the test compare what is sent.** "Try it before" finds a function that asks for another step. It doesn't find one that asks for the same step with another key, unless it compares the requests as well.
- **Know your engine.** Some write a line "about to charge, with this key" *before* the step runs. Then the new function meets a line that doesn't fit, and stops.

**The question:** "for a workflow that is in the middle of this step right now, does the new version send exactly what the old one sent?"

### The engine's database was put back from a backup. What has the world done that the journals no longer know?

**It shows itself like this.** A disk fails on Tuesday, and the database with the journals is restored from Monday's backup. Everything looks healthy. In the following days, some customers get their welcome mail a second time. A few write that they have paid and never heard from the company again. No workflow can be found for them.

The journal is the memory of every function. A backup is an older memory, and the world outside has not gone back with it.

```python
# This one stands alone.
class World:
    """What has really happened. A restore of the engine doesn't change it."""

    def __init__(self) -> None:
        self.charges: dict[str, int] = {}
        self.mails: list[str] = []

    def charge(self, key: str) -> str:
        self.charges.setdefault(key, 50)  # the bank takes a key
        return "receipt"

    def mail(self, text: str) -> str:
        self.mails.append(text)  # the mail service takes none
        return "sent"


def go_on(name: str, journal: list, world: World, steps: int = 3) -> None:
    """The gate in three lines: an answer from the journal, or do and write."""
    todo = [
        lambda: world.charge(f"{name}/first charge"),
        lambda: world.mail(f"{name}: welcome"),
        lambda: world.mail(f"{name}: how do you like it?"),  # three days later
    ]
    for place in range(len(journal), steps):
        journal.append(todo[place]())


if __name__ == "__main__":
    world = World()
    journals: dict[str, list] = {"ann": []}
    go_on("ann", journals["ann"], world, steps=1)  # Monday 10:00: charged
    backup = {name: list(lines) for name, lines in journals.items()}  # 10:01
    go_on("ann", journals["ann"], world, steps=2)  # 10:02, her welcome mail
    journals["ben"] = []
    go_on("ben", journals["ben"], world, steps=2)  # 11:00, Ben signs up

    journals = backup  # Tuesday: the engine's database is lost and put back
    for name, journal in journals.items():  # it goes on with what it has
        go_on(name, journal, world)

    print("the engine knows:", ", ".join(journals))
    charged = [key.split("/")[0] for key in world.charges]
    print("the bank has charged:", ", ".join(charged))
    for mail in sorted(set(world.mails)):
        print(f"   {world.mails.count(mail)} x {mail}")
```

```text
the engine knows: ann
the bank has charged: ann, ben
   1 x ann: how do you like it?
   2 x ann: welcome
   1 x ben: welcome
```

There are two kinds of damage, and the second is the bad one.

*Ann's workflow has forgotten a step.* Her journal ends after the charge, so the welcome mail goes out again. A step with a key would have been harmless, as long as the partner [still knows the key](/distributed-systems/transactions/sagas/#for-how-long-does-the-other-side-remember-my-key).

*Ben's workflow doesn't exist.* He signed up after the backup. The bank has his money, the mail service has sent his welcome, and the engine has never heard of him. Nothing will ever go on for him, and nothing will fail either. He is invisible to every alarm that looks at workflows.

**What to do.** Before the engine is started on a restored database, find out the time of the backup. Everything that the world did after that time is not in the journals. Find the forgotten workflows in what *others* know: the bank's list of charges since that time, compared with the workflows that exist. Start those again by hand, under their old names, and their keys will keep the bank from charging twice. Go through the steps without a key and decide which may happen twice. And then make the gap small: the journals deserve the same care as the [database behind a leader](/distributed-systems/replication/leader-follower/), with a copy that is seconds behind, not a day.

**The question:** "if the journals went back by a day, which steps would be done twice, and which customers would have no workflow at all?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**The answer in the journal is three weeks old. Is it a promise, or a state of the world?** A subscription reads the customer, sleeps for three weeks, sends a box and charges. The box goes to an address that the customer changed two weeks ago, and one goes to a customer who has cancelled.

After the sleep, the function goes on with the answers that the journal holds from day 0. That is exactly what the journal is for, and it is right for one kind of answer and wrong for another. The price was promised on day 0, so the old one in the journal is the right one. The address and "still a customer?" describe the world, and they must be as they are on the day when the box is sent. So for every answer that is used after a long sleep, ask which kind it is. A state of the world is read again, in a new step after the sleep, and the function checks it before it acts.

Adding that step is a change to a function with sleepers, so the rules of Step 9 hold. One tempting way around them is to read the address *outside* of any step, so that all names in the journal still fit. Nobody is stopped. But the answer is then not in the journal, and after a restart the function reads again and may get another one. If it asks "cancelled?" in this way, a box can be sent, the server restarts, the customer has cancelled in the meantime, and the function ends before it reaches "charge". Whatever decides which way the function goes has to stand in the journal.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>The dashboard counts 1,600 sign-ups a day. The table of customers grows by 400 a day. The counter is one line at the top of the sign-up workflow, and it has no bug.</summary>

Neither question above finds this. [Step 2](#step-2-one-gate-and-a-journal) does: the function is started *from its first line* in every life. This workflow sleeps three times, so it lives four times, and the line at the top runs four times. Everything outside a step is done again at each replay: counters, log lines, a mail that somebody sent directly. Put the counter into a step. Then it is written down once, and the later lives read it from the journal.

</details>

<details class="check" markdown="1">
<summary>Since Monday's release, which added tax to the price, twelve workflows are stuck. The payment company answers each of them with "this key was used with a different request".</summary>

*Does the new version send exactly what the old one sent?* No. The twelve were in the middle of their charge during the release. The old function had sent 50 under their key, and the new one sends 59.50 under the same key. Be glad about this partner. It refused, where another one would have given back the old receipt without a word. The twelve go on in the old way: let the function ask `ctx.changed("with tax")`, which is false for them. For next time, work out the amount in a step of its own, so that it is in the journal before the charge.

</details>

<details class="check" markdown="1">
<summary>The engine was down for six hours. When it comes back, 40,000 workflows whose sleep has ended wake up in the same minute. The mail service blocks the account for sending too fast, and the payment company answers slowly for an hour.</summary>

Nothing was lost, and every workflow is right by itself. Together they are a rush that the engine has made. A sleep says "not before", and it never said "all at once". Let the engine wake a limited number a second, the oldest first, at a rate that the partners have agreed to. The page about [overload](/distributed-systems/operations/overload/) has the same story for requests, and the one about [work queues](/distributed-systems/scaling/work-queues/#these-jobs-were-set-aside-last-night-are-they-still-true) for jobs that are put back. And look at what the sleepers wanted. A reminder that is six hours late is fine. An offer that ended at noon should not be sent at four.

</details>

## Where it shows up

- **Orders, sign-ups and claims.** Everything that takes days, and has a way back.
- **Machines that set up machines.** To create a database in the cloud takes twenty steps and ten minutes. If the program dies after step 12, nobody wants to have half a database.
- **AI agents.** Every question and every tool is a step, and "a person has to agree" is a letter.
- **As a server of its own:** Temporal, Restate, and [Inngest](https://github.com/inngest/inngest). In the large clouds, it is built in: Durable Functions at Microsoft, Workflows at Cloudflare, and [durable functions in AWS Lambda](https://docs.aws.amazon.com/lambda/latest/dg/durable-functions.html) since December 2025, which may sleep for up to a year.

## The paper

Engines of this kind were built by people who were tired of status columns, and not by researchers. Amazon had a service for it around 2012. People who had worked on it later built Durable Functions at Microsoft and Cadence at Uber, and then Temporal. This paper came afterwards, and it says most clearly what such an engine promises.

{% include paper.html id="burckhardt-2021" %}

## Limits

- **It isn't fast.** Every step is a write to a database, so it takes milliseconds. For something that takes days, that is nothing. For a page that has to be there in 200 milliseconds, it is too much.
- **Your function has to obey.** One look at the clock in the wrong place, and a workflow gets stuck weeks later. Some engines run the function in a sandbox that forbids the most common mistakes, but it can't find all of them.
- **New versions need care,** for as long as the oldest workflow sleeps.
- **The journal knows everything.** Every answer is written down and kept: names, addresses, perhaps a password. Decide before you begin what may be in it, and when it is deleted.
- **It doesn't answer questions.** "How many customers are waiting for their third day?" is easy to ask of a status column, and hard to ask of 4,000 journals. Many teams let the workflow write such things into an ordinary table, as a step.

## Check yourself

<details class="check">
<summary>A workflow has done steps A and B, and crashes in the middle of C. What is done after the restart, and what isn't?</summary>
<p>The function starts from its first line. A and B get their answers from the journal. C isn't in the journal, so it is done. If C had already happened in the world before the crash, it happens a second time, unless the other side knows its key.</p>
</details>

<details class="check">
<summary>Why does the engine start the function from its first line? Couldn't it just jump to the line where it stopped?</summary>
<p>The line alone isn't enough. The function also needs its variables: the receipt, the counter of the loop, the list for the way back. To make them again, somebody has to do all the lines before, with the same answers.</p>
</details>

<details class="check">
<summary>An agent has asked 29 questions for 40 cents each, and the program dies during the 30th. What does it cost to go on, with a journal and without one?</summary>
<p>With a journal: 40 cents, for the 30th question. Without one: 12 dollars, because all 30 are asked again. And whatever the agent has done on its way, such as sending mails, it does again.</p>
</details>

<details class="check">
<summary>A colleague writes <code>key = str(uuid4())</code> in the first line of a workflow, and sends this key to the bank. What is wrong, and what is the smallest repair?</summary>
<p>In every life, it is another key, so the bank takes every request for a new one. Put it into a step: <code>key = ctx.step("key", lambda _: str(uuid4()))</code>. Then the first one is written down and stays. Or use the key that the engine gives you.</p>
</details>

<details class="check">
<summary>A step checks whether 300 files are there, and takes twenty minutes. The loan is five minutes. What happens?</summary>
<p>After five minutes, a second worker takes the workflow and starts the same step, and after ten minutes a third one. If it only reads, that is a waste, but no harm. One of them writes the answer first, and the others stop. Better: let the worker renew its loan while it works, or cut the step into smaller ones.</p>
</details>

<details class="check">
<summary>Version 2 of a workflow has a new step X between A and B. A journal has A, B and C from version 1, and version 2 goes on with it. What happens? What if the journal has only A?</summary>
<p>With A, B and C, the function wants X at the second place, the journal says B, and it is stuck. With only A, everything is fine: X is simply the next new step. So a test with a single journal can look good. Try journals of every length.</p>
</details>
