---
title: Testing Distributed Systems
description: A mistake that shows up once in three months never shows up on your laptop. How to find it in less than a second, how to see it again as often as you like, and how to know whether your test can see anything at all.
kind: concept
level: Intermediate
time: 105 min
as_of: 2026-12
prereqs:
  - /distributed-systems/replication/consistency-models/
  - /distributed-systems/concurrency/threads-and-races/
  - /distributed-systems/foundations/retries-and-idempotency/
next:
  - /distributed-systems/frontier/object-storage/
  - /distributed-systems/frontier/state-of-the-field/
papers:
  - yuan-2014
  - newcombe-2015
  - zhou-2021
---

## The problem

A customer writes: "You have charged my card twice." You look it up, and it is true. One order, two payments of 50 dollars.

You try it out on your laptop. One order, one payment. You try it twenty times, and it is always one payment. All tests are green. After an hour, you write "can't reproduce it" and give the money back.

Three months later, the next customer writes.

The mistake is in the program on every single day. But it only comes out when something rare happens at the wrong moment, and on your laptop, nothing rare ever happens. More tries won't help. On this page, you will find this mistake in less than a second, see it again as often as you like, and find out which of three repairs is a real one.

## Building the idea

### Step 1: Where would you hide?

If you were a mistake, where would you hide? Not in the lines that run a hundred times a day. Somebody would have noticed you on the first afternoon. You would hide in the lines that almost never run.

```python
try:
    save(order)
except OSError as error:
    log(error)
return "Thank you for your order!"
```

When has the line with `log` last run? Perhaps never. And it hides something bad: when the disk is full, this shop thanks the customer for an order that it has just lost.

Researchers have gone through [198 failures](#the-papers) of five big storage systems. They looked at the worst ones, in which data was lost or nothing worked any more. In 92 of 100 of them, *the program had noticed some smaller error itself, and had then dealt with it in the wrong way.* Often it was as simple as above. The handler was empty, or it only wrote a line into a log, or there was a comment in it that said `TODO`.

### Step 2: Let every step fail once

You can't wait until the disk is full. So make it full.

[SQLite](https://sqlite.org/testing.html) is the small database in every phone. Its makers have a wonderfully simple way to test all handlers. They take one operation, for example "save an order", and look at everything that it asks the computer for: open a file, write, write again, close. In the first run, the first of these requests fails. In the second run, the second one fails, and so on.

```text
       open write write close
run 1   ✗
run 2   ✓    ✗
run 3   ✓    ✓     ✗
run 4   ✓    ✓     ✓     ✗
run 5   ✓    ✓     ✓     ✓
```

After every run, they ask the same two questions. Does the program say what is true? And is the old data still there? Nobody has to know in advance which step is the dangerous one. You just try them all, and when a run gets through to the end, you know that you have.

[At work](#at-work-a-disk-that-is-full) does this with a real file. There are three ways to save it, and the most common one loses everything. Right after it, you find [the same for everything that isn't a file](#every-call-fails-once), in 15 lines that you can take along.

### Step 3: Why it never happens to you

So far, one step fails in one program. The double charge is harder. Nothing in it is broken. Something only comes *late*.

An order needs four messages:

```text
shop       payments        bank
 |--- 1 pay --->|            |
 |              |-2 charge ->|
 |              |<-3 charged-|
 |<-- 4 paid ---|            |
```

Say that one message in 10,000 gets lost, or comes so late that nobody is waiting for it any more. Three kinds of trouble lead to a double charge: message 2 is slow, message 3 is slow, or message 3 gets lost. (You will see why in Step 7.) If half of the trouble is "slow" and the other half "lost", then each of the three hits one order in 20,000. Together, that is one in 6,700. With 80 orders a day, it is one in three months.

And your twenty tries? To see something with some certainty that happens once in *n* tries, you need about 3 × *n* tries. You know this number from the [canary](/distributed-systems/operations/changing-a-running-system/#step-9-a-few-customers-first). So you would need 20,000 orders. At one a minute, that is two weeks, day and night.

On your laptop, it is even worse. Between two programs on the same machine, no message ever gets lost. You could go on trying for a hundred years.

### Step 4: Be the bad luck

If trouble is too rare, make some. Let one message in five go wrong instead of one in 10,000. To cause trouble on purpose, so that you can see what the program does, is called **fault injection**. You can do it with a real network: put a small program between two others that swallows some of what passes through. In [exercise 7](#take-it-further), you build one.

Now the double charge shows up quickly. At 11:20, the log says: order 317, charged twice. Good! You repair something and run it again. This time, 1,000 orders go through without a double charge.

Is it repaired? Or did the messages just get lost at other moments this time? You can't know. The evening at 11:20 never comes back. What you need is trouble that you can *repeat*.

### Step 5: Where does the chance come from?

A program that sees the same things does the same things. So what was different at 11:20? Go through everything that comes to a program from the outside, and ask what the test could hand in instead:

| From the outside | What the test hands in |
| --- | --- |
| the clock | a number that the test turns forward |
| the network: what arrives, when, and in which order | a note that says so |
| dice, such as `random` | dice that always fall in the same way |
| the disk: full or slow | the same note |
| which thread runs next | one single thread, and the test says what is next |

If you take all of them into your own hands, then nothing is left to chance. A whole evening in the shop depends on one small note, the *plan*:

```python
{3: "lost", 7: "slow"}
```

Message 3 gets lost, message 7 is slow, and everything else is as usual. The same program with the same plan gives the same evening, down to the last tenth of a second.

If you don't want to write plans yourself, throw dice for them. A computer's dice start from a number, the **seed**, and with the same seed, they always fall in the same way. So one number is enough to name an evening. "Look at seed 2!", you write to your colleague, and your colleague sees exactly what you have seen.

This is **deterministic simulation testing**. *Deterministic* only means: what goes in decides what comes out.

### Step 6: Time costs nothing

In the shop, somebody waits for a second and then asks again. In the test, nobody has to wait. The test keeps a list of what is due, and when:

```text
1.0  shop: still no answer?
1.1  a message for payments
2.6  a slow message for the bank
```

Take the first line from the list. Turn the clock to its time. Do it, and write what follows from it into the list. If nothing is due between 1.1 and 2.6, then the clock simply jumps.

So an evening takes as long as its computing takes, and that is a hundred-thousandth of a second. The makers of TigerBeetle, a database for payments, say that [one minute in their simulator](https://docs.tigerbeetle.com/about/vopr) is worth days of testing in real time. And [FoundationDB](https://apple.github.io/foundationdb/testing.html) goes through tens of thousands of such simulations every night.

### Step 7: The first find

Our program finds a double charge at seed 2. Its plan has three faults, and its story has 14 messages. That is a lot to read. Is all of it needed?

There are two ways to a short story. You can take away one fault after the other and look whether it still goes wrong. This is called **shrinking**. (For seed 2, one of the three faults is enough.) Or you begin with the short plans: first no fault, then every plan with one, then every plan with two. Then the first find is also the shortest story. Here it is, with the plan `{2: "slow"}`:

```text
0.0   1  shop -> payments: pay 42
0.1   2  payments -> bank: charge  SLOW
1.0   3  shop -> payments: pay 42
1.1   4  payments -> bank: charge
1.2   5  bank -> payments: charged
1.3   6  payments -> shop: paid
2.6   7  bank -> payments: charged
2.7   8  payments -> shop: paid
```

Read it slowly. It is the letter of the customer.

- Message 2, the request to the bank, is slow. It is still on its way when a second is over.
- The shop has heard nothing, so it asks again. Payments looks into its notes: nothing about order 42. Of course not! It only writes something down when the bank has answered. So it asks the bank a second time, and the bank takes 50.
- At 2.6 seconds, the slow message arrives at last. The bank takes 50 again.

You know this mistake. Look, then act, and in between comes somebody else. On the [first page about threads](/distributed-systems/concurrency/threads-and-races/), the gap was a few nanoseconds long. Here it is as long as the way to the bank and back.

### Step 8: Three repairs

The note comes too late. So write it down *first*, and then ask the bank. One line moves up. You let the search run again, over all 2,049 plans with up to three faults. Not a single double charge. Done?

Look at what the search has been asked: "Is anybody charged twice?" Now take the evening in which message 2 gets lost. Payments has written down order 42, and the bank never hears of it. The shop asks again. "Paid already", says payments. The goods go out, and nobody has paid for them. In 243 of the 2,049 evenings, it ends like this. The search has seen every one of them and has said nothing, because nobody had asked.

**A search finds only what you ask for.** So ask three questions. Is a customer charged twice? Do the goods go out for nothing? Does the shop get no answer at all? And try three repairs:

1. **Write first.** Make the note before you ask the bank.
2. **One at a time.** While a request for an order is under way, a second one does nothing.
3. **Tell the bank.** Give it the number of the order, and let *it* look into *its* list.

| | charged twice | for nothing | no answer |
| --- | --- | --- | --- |
| as it is | 689 | 0 | 0 |
| repair 1 | 0 | 243 | 0 |
| repair 2 | 0 | 0 | 474 |
| repair 3 | 0 | 0 | 0 |

With repair 2, one lost message is enough. The first request stays "under way" for ever, so the shop asks and asks, and never gets an answer.

Why is the third one right? Because now, looking and acting happen in the same place and in one step. No message has to travel in between, so nobody can come in between. It is the key from [Retries and Idempotency](/distributed-systems/foundations/retries-and-idempotency/#step-6-effects-that-no-transaction-can-reach), passed along to the one who does the work.

{% include drill.html id="ds-test-green" %}

### Step 9: What must always be true?

A sentence that must hold in every evening, whatever goes wrong, is an **invariant**. The whole search depends on these sentences, and no tool finds them for you. Where do they come from?

Don't look at the code. Look at what somebody would complain about, or at what the accountant counts. These six questions bring up nearly everything:

| Ask | In the shop | Elsewhere |
| --- | --- | --- |
| What must never be there twice? | two charges for one order | two people on one seat, two leaders in one term |
| What must add up? | money taken = orders paid × price | in the store + sold = delivered |
| What have we promised? | "paid" means that the bank has the money | "saved" means that it is still there after a crash |
| What only goes forward? | a shipped order never becomes "new" again | version numbers, the end of a log |
| What must be the same in two places? | our notes and the list of the bank | a copy and its original, a fast program and a slow, simple one |
| What must happen in the end? | every order gets an answer | every job gets done, every lock becomes free |

For the last two, wait until it is calm. While messages are still on their way, a copy may lag behind. So stop the trouble, let the clock run on for a while, and then look. (For a line that grows, do the same: [go over the limit, go back, and see](/distributed-systems/operations/overload/#limits) whether it comes back by itself.)

A sentence can also be too strong. "The shop has its answer within two seconds" sounds good, but even with repair 3, 960 of the 2,049 evenings break it, and in none of them has the program done anything wrong. The messages were lost. Nobody reads such alarms for long. "Within four seconds, if at most three messages go wrong" holds in all of them.

{% include drill.html id="ds-test-invariant" %}

### Step 10: Could the search find anything?

With repair 3, the search finds nothing in 2,049 evenings. That can have two reasons. The program is right, or the search is blind.

In June 2025, the testers of Jepsen looked at TigerBeetle, the database from Step 6. It is one of the best-tested programs that there are. They asked it for all payments that match two conditions, and [got too few](https://jepsen.io/blog/2025-06-06-tigerbeetle-0.16.11). Four different searches had been running over this part of the program for a long time. Why had none of them seen it? The tests made up their data in such a way that the matching payments [always lay side by side](https://tigerbeetle.com/blog/2025-06-06-fuzzer-blind-spots-meet-jepsen/). The part of the program that jumps over a gap never had a gap to jump over. As soon as the data was mixed properly, the search found the mistake at once.

So don't only ask "Did it find something?" Ask "*Could* it have found something?" There are two ways to know:

- **Plant a mistake.** Take one rule out of the program, on purpose. Without the look into the notes, 1,215 of the 2,049 evenings go wrong. If the search doesn't notice that, then it is worth nothing. You have done the same with the [Raft server](/distributed-systems/consensus/raft-server/#step-8-does-the-test-notice-anything).
- **Count the dangerous moments.** In how many evenings were two requests for the same order under way at the same time? In 880 (exercise 9 counts them). If the answer were 0, then the search would never have been where this mistake lives.

{% include drill.html id="ds-test-nothing" %}

### Step 11: When you can't open it

You can't hand a clock into a database that you have bought. You only see what its customers see. So be a customer. Several programs write and read at the same time, and each one notes what it has asked, what it got, and when. Meanwhile, somebody cuts cables and stops machines. In the end, you take all notes together and ask: *is there any order in which all these answers would have been right?*

You have built this checker in [Consistency Models](/distributed-systems/replication/consistency-models/#step-2-how-to-check-a-history). **Jepsen** does it with real databases, and has found something in most of those that it has looked at. It doesn't need to see the inside. But it can't repeat an evening, and it only sees what happens to come up.

### Step 12: Go through all of them

A search by chance may pass by the one evening that matters. Our second search left nothing to chance. It went through *all* plans with up to three faults.

You can do the same with everything that can happen in a small model: every order of messages, every moment for a crash. A program that does this is a **model checker**. One of them found the shortest safe way on the [last page](/distributed-systems/operations/changing-a-running-system/#build-4-the-shortest-safe-way).

A model checker doesn't need your program. It only needs the rules: who may do what, and when. There are small languages for writing them down, such as **TLA+** and P. So you can check an idea before the first line of the program exists. When engineers at Amazon did this for the database DynamoDB, they found a way to lose data that takes [35 steps](#the-papers). No review and no test had seen it before.

It has its price, too. What has been checked is the *idea*. Whether your program really does what the rules say, the model checker doesn't know.

{% include drill.html id="ds-test-board" %}

### Step 13: The real thing

All of this finds only what somebody has thought of. Our world knows "lost" and "slow". It knows nothing about the password that expires on Sunday, or the second machine that nobody has switched on for two years. For these, there is only one test, and that is the real system. To switch something off there on purpose, and to see whether the rest really takes over, is **chaos engineering**.

It isn't chaos at all. It has rules:

- Say in advance what must stay as it is. "The customers don't notice anything."
- Do it on a Tuesday at ten, when everybody is there, and not on Friday evening.
- Begin with one server, or with a few customers. Know how to stop it.
- Do it with something that you believe to be safe. If you already know that it breaks, repair it first.

{% include drill.html id="ds-test-standby" %}

### Which one for what?

| | Finds | Can't see | Take it for |
| --- | --- | --- | --- |
| Let every step fail once | wrong answers to errors | trouble that needs two things at once | everything that saves something. Begin here |
| Simulation with a seed | rare orders of events | what isn't in the simulated world | timers, retries, programs that talk to each other |
| Look from the outside | broken promises of a finished system | rare orders, and it can't repeat | a database, before you trust it |
| Model checker | a mistake in the idea | a mistake in the program | new rules for locks, leaders and moves |
| Chaos engineering | forgotten settings, missing alarms, a second machine that doesn't start | rare orders, and data that is quietly wrong | the real system, again and again |

## What people get wrong

- **"It was green when I ran it again."** A test that is red once in a hundred runs has found something, and for free. Find out what comes from the outside, take it into your hands, and make it red every time.
- **"All lines are covered."** Two evenings are enough to run every line of our `Payments`: one without trouble, and one in which message 4 gets lost. Both end well. The mistake isn't in a line. It is in the *order* of the lines.
- **"You need a big system to see it."** Nearly all of the 198 failures could be shown with three machines or fewer. What they needed was a certain order of events, and that is a question of control and not of size.
- **"A simulation is just mocks."** A *mock* is a stand-in for something in a test. You tell it, "when somebody asks you for a charge, say yes". So it does what you *expect* the other side to do. Here, the real shop, the real payment service and a model of the bank all run. The test only decides about messages and time.
- **"It has run for a week under chaos, so it is right."** A real evening takes real seconds, so a week isn't as much as it sounds. And when something does go wrong, you can't repeat it.
- **"The idea has been checked, so the system is right."** The idea and the program are two different things, made by different hands.

## Try it yourself

{% include viz.html type="sim-explorer" %}

Here, you decide what goes wrong. Choose a message and lose it, or make it slow. You can also tap on its number.

1. Watch the evening without trouble. Then make sure that the customer pays twice. There are three ways to do it with a single message.
2. Choose repair 1. Now make sure that the shop sends the goods, and nobody has paid.
3. Choose repair 2. Make sure that the shop never gets an answer.
4. Choose repair 3, and try to break it by hand for a minute. Then press **Try all plans**.
5. Go back to the program as it is, and press **By chance** ten times. How often does a customer pay twice? Compare such a story with the one that **Try all plans** finds.

<details class="check" markdown="1">
<summary>What you should see</summary>

- **Step 1.** Make message 2 slow, lose message 3, or make message 3 slow. Each time, the bank has the first request, or will have it, and payments doesn't know.
- **Step 2.** Lose message 2. The note is written, and the bank has never heard of the order.
- **Step 3.** Lose message 2 or message 3. The first request never comes to an end, so all the others wait for it.
- **Step 4.** There is no way. In a minute, you have tried perhaps ten plans. The search has tried 2,049.
- **Step 5.** Three of the first ten seeds charge twice. Most of their stories have trouble in them that has nothing to do with it.

</details>

## Build it by hand

You will build the world from Steps 5 and 6, put a payment service into it, and let it go through thousands of evenings. The world knows nothing about payments. You can put any program into it that talks in messages.

### Build 1: A world with a plan

```python
import heapq
import random
from collections import Counter
from collections.abc import Callable, Iterator
from itertools import combinations, product

Plan = dict[int, str]  # {3: "lost", 7: "slow"}: message 3 gets lost, message 7 is slow


class World:
    """The clock and the network. Nothing here is left to chance. The plan decides."""

    def __init__(self, plan: Plan):
        self.plan, self.now = plan, 0.0
        self.messages = self.number = 0
        self.to_do: list[tuple] = []
        self.story: list[str] = []

    def after(self, seconds: float, what: Callable, *args) -> None:
        self.number += 1  # if two things are due at the same time, the older one goes first
        heapq.heappush(self.to_do, (self.now + seconds, self.number, what, args))

    def send(self, text: str, to: Callable, *args) -> None:
        """A message takes 0.1 seconds, a slow one 2.5. A lost one never arrives."""
        self.messages += 1
        luck = self.plan.get(self.messages, "")
        line = f"{self.now:.1f} {self.messages:3}  {text}  {luck.upper()}"
        self.story.append(line.rstrip())
        if luck != "lost":
            self.after(2.5 if luck == "slow" else 0.1, to, *args)

    def run(self) -> None:
        while self.to_do:
            self.now, _, what, args = heapq.heappop(self.to_do)  # the clock jumps
            what(*args)
```

There are only two things that a program may ask of this world. `after` means "do this in so many seconds", and `send` means "bring this to that one". Both only write something into a list. `heapq` keeps the list so that the earliest entry comes first.

`run` is the clock. It takes the earliest entry, turns `now` to its time and does it. That is why nobody waits.

`send` counts the messages, and looks into the plan for each number. A lost message is written into the story but not into the list. And the world writes down everything, so that you can read afterwards what has happened.

Why the number in `after`? Two things can be due at the same time. Then something must decide which one goes first, and it must decide in the same way each time.

### Build 2: The program under test

```python
class Shop:
    """Wants the money for one order. Asks up to four times, a second apart."""

    def __init__(self, world: World, payments: "Payments"):
        self.world, self.payments, self.told = world, payments, False

    def ask(self, attempt: int = 1) -> None:
        if not self.told and attempt <= 4:
            self.world.send("shop -> payments: pay 42", self.payments.pay, "42", self.hear)
            self.world.after(1.0, self.ask, attempt + 1)

    def hear(self) -> None:
        self.told = True


class Bank:
    def __init__(self, world: World):
        self.world, self.charges = world, []

    def charge(self, key: str, answer: Callable) -> None:
        self.charges.append(key)
        self.world.send("bank -> payments: charged", answer)


class Payments:
    """Writes down what is paid, so that a second request doesn't charge the card again."""

    def __init__(self, world: World, bank: Bank):
        self.world, self.bank, self.paid = world, bank, set()

    def pay(self, key: str, answer: Callable) -> None:
        if key in self.paid:
            self.world.send("payments -> shop: paid already", answer)
        else:
            self.ask_the_bank(key, answer)

    def ask_the_bank(self, key: str, answer: Callable) -> None:
        def charged() -> None:
            self.paid.add(key)
            self.world.send("payments -> shop: paid", answer)

        self.world.send("payments -> bank: charge", self.bank.charge, key, charged)
```

The shop asks, and looks again after a second. If it has no answer by then, it asks once more, up to four times.

What is this `answer` that is handed from one to the next? It is the return address on the letter. The one who gets the message calls `answer` when it is done, and so the reply finds the one who has asked. Because the reply must travel as well, it is handed to `send`.

`Payments` keeps its notes in `paid`. It looks into them first, asks the bank only if there is nothing, and makes its note when the answer comes. Each line of it looks right.

All three get the world handed in. None of them looks at a real clock or throws real dice. That is the only condition for a program that shall be tested like this.

### Build 3: One evening and its complaint

```python
def complaint(shop: Shop, bank: Bank) -> str | None:
    """The three things that must never happen."""
    if len(bank.charges) > 1:
        return "charged twice"
    if shop.told and not bank.charges:
        return "never charged"
    if not shop.told:
        return "no answer"
    return None


def evening(plan: Plan, payments=Payments, bank=Bank) -> tuple[str | None, list[str]]:
    """One order, from the first message to the last. Returns the complaint and the story."""
    world = World(plan)
    the_bank = bank(world)
    shop = Shop(world, payments(world, the_bank))
    shop.ask()
    world.run()
    return complaint(shop, the_bank), world.story
```

`complaint` is the most important part of the test. It looks at the end of the evening and says what somebody would complain about. It looks at the bank and at the shop, and not into the notes of `Payments`. What counts is what has really happened.

### Build 4: Plans

```python
def from_seed(seed: int) -> Plan:
    """Chance makes the plan. One message in five goes wrong."""
    rng = random.Random(seed)
    return {n: rng.choice(["lost", "slow"]) for n in range(1, 13) if rng.random() < 0.2}


def every_plan(most: int) -> Iterator[Plan]:
    """All plans for the first 12 messages with at most so many faults. Short ones first."""
    for many in range(most + 1):
        for numbers in combinations(range(1, 13), many):
            for lucks in product(["lost", "slow"], repeat=many):
                yield dict(zip(numbers, lucks))
```

`from_seed` lets chance decide. One message in five goes wrong. `every_plan` leaves nothing to chance and goes through all plans with up to so many faults, the short ones first. With three faults among twelve messages, these are 1 + 24 + 264 + 1,760 = 2,049 plans.

### Build 5: Three repairs

```python
class NoteFirst(Payments):
    """Repair 1: write it down first, and then ask the bank."""

    def pay(self, key: str, answer: Callable) -> None:
        if key in self.paid:
            self.world.send("payments -> shop: paid already", answer)
        else:
            self.paid.add(key)
            self.ask_the_bank(key, answer)


class InProgress(Payments):
    """Repair 2: one at a time. While a request is under way, a second one does nothing."""

    def __init__(self, world: World, bank: Bank):
        super().__init__(world, bank)
        self.busy: set[str] = set()

    def pay(self, key: str, answer: Callable) -> None:
        if key in self.paid or key not in self.busy:
            self.busy.add(key)
            super().pay(key, answer)


class PassItOn(Payments):
    """Repair 3: always ask the bank, and give it the number of the order."""

    def pay(self, key: str, answer: Callable) -> None:
        self.ask_the_bank(key, answer)


class CarefulBank(Bank):
    def charge(self, key: str, answer: Callable) -> None:
        if key not in self.charges:
            self.charges.append(key)
        self.world.send("bank -> payments: charged", answer)
```

Repair 1 only moves one line up. Repair 2 keeps a second list, for what is under way. For repair 3, `Payments` becomes *shorter*. It has no notes at all, and the bank gets the look and the act in one place.

Now the search:

```python
seed = next(seed for seed in range(10_000) if evening(from_seed(seed))[0])
what, story = evening(from_seed(seed))
print(f"seed {seed}: {what}, and a story of {len(story)} messages")
print("the same seed again:", evening(from_seed(seed)) == (what, story))

plan = next(plan for plan in every_plan(3) if evening(plan)[0])
what, story = evening(plan)
print(f"\nthe shortest plan: {plan}, {what}")
print(*story, sep="\n")

plans = list(every_plan(3))
print(f"\n{len(plans)} plans     charged twice  never charged  no answer")
for name, payments, bank in (
    ("as it is", Payments, Bank),
    ("note first", NoteFirst, Bank),
    ("in progress", InProgress, Bank),
    ("pass it on", PassItOn, CarefulBank),
):
    n = Counter(evening(plan, payments, bank)[0] for plan in plans)
    print(f"{name:12}{n['charged twice']:15}{n['never charged']:15}{n['no answer']:11}")
```

### Check it

- The first seed that goes wrong is 2. It has a story of 14 messages, and with the same seed, you get the same story.
- The shortest plan is `{2: "slow"}`, with eight messages. The bank says "charged" twice.
- The table shows 689, 243, 474 and 0 complaints, each in another column.
- Break it on purpose: let `Payments` ask the bank without looking into its notes. Then 1,215 of the 2,049 evenings charge twice. So the search isn't blind.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **A shorter story.** Write `shorter(plan)`: it goes through the faults once, and takes each one away if the complaint stays the same without it. Try it with seed 2, and then with all bad seeds up to 1,000. (Seed 2: only message 3 is left. Of 286 bad seeds, 32 had a single fault before, and 238 afterwards)
2. **A fourth repair.** Before payments charges the card, it asks the bank whether order 42 is paid already. The bank answers yes or no. Let the search go through all plans, first with lost messages only, and then with slow ones, too. (0 of 299, and 445 of 2,049)
3. **A crash.** Give the world a third kind of trouble. After a message with "crash", `Payments` starts again and has forgotten everything. It doesn't even know that it has asked the bank for something, so an answer to an old question means nothing to it. Which of the versions survives? Combine each crash with up to one other fault. (276 plans. As it is: 80 bad ones. In progress: 70. Pass it on: 0)
4. **Another program in the same world.** A lock server gives away a lock for two seconds, with a number that grows. Two programs ask for it, and each one writes once. Must hold: the numbers of the writes never go back. Then let the storage look at the number. (179 of 2,049, and then 0)
5. **Foreign dice.** Let the shop wait a random time between 0.5 and 1.5 seconds before it asks again, with `random.random()` and not with the dice of the plan. Run every bad seed a second time. (Nearly every story is another one, and about a dozen of 290 bad seeds are suddenly fine)
6. **Be a customer.** A value lives on two machines. Writes go to the first one, which confirms them and passes them on. Reads go to the second one. Write down only what the customers see, and find an evening in which a read brings something old. (2 of 25 plans with up to one fault)
7. **A real cable.** Write a small program that listens on a port and passes everything on to a real web server, and the answers back. It swallows every third answer. Send ten orders through it, with a shop that asks again. (14 charges)
8. **Eight evenings, all of them fine.** Below, under [Every call fails once](#every-call-fails-once), a shop goes wrong in 5 of 8 evenings. Repair it. You may change what it says to the customer, and you may write a `clean_up` that runs a minute later. The bank can be asked whether an order is paid. What must hold in the end: money is taken only for orders that are done, nobody is told "try again" after paying, and nobody waits for a mail that never comes. (Afterwards, none of the 8 goes wrong. In two of them, the customer gets the mail twice)
9. **Was the search ever there?** Count the evenings in which `Payments` is on its way to the bank a second time, before the first answer is in its notes. Do it for all plans with up to three faults, then for those that only lose messages, and then for those that only touch messages 9 to 12. Next to each number, print how many evenings end with "charged twice". (880 of 2,049, 123 of 299, and 0 of 65)

<details class="check" markdown="1">
<summary>Hints: where do you begin?</summary>

- **Exercise 1.** Go through a copy of the plan's numbers, because you change the plan while you go. Compare `evening(without)[0]` with the complaint of the whole plan.
- **Exercise 2.** You need a new method in the bank, `look(key, answer)`. It sends back yes or no. `Payments.pay` only asks, and decides when the answer comes.
- **Exercise 3.** Let `Crashing` be a kind of `World` whose `send` looks for "crash" in the plan. Calling `payments.__init__(...)` again empties its memory. For the old answers, count the lives of `Payments`. When it asks the bank, wrap the return address into a function that remembers in which life the question was asked, and does nothing in a later one.
- **Exercise 4.** The invariant is short: `writes == sorted(writes)`.
- **Exercise 5.** Compare the whole story, not only the complaint.
- **Exercise 6.** A read is wrong if it *began* after the end of a write, and still brought something older.
- **Exercise 7.** `asyncio.start_server` calls your function for each connection. Read the whole answer from the server, and then decide whether to write it to the customer.
- **Exercise 8.** Before the charge, a failure is harmless. After it, you don't know. So the answer to the customer must be another one. And look at the order of the steps: what does an order that is still "new" tell you after a minute?
- **Exercise 9.** You don't have to change `Payments`. Make a class that inherits from it, counts in `ask_the_bank`, and then calls the real one. `evening` takes it as `payments=`.

</details>

<details class="check" markdown="1">
<summary>Solution 1: a shorter story</summary>

```python
# Goes below the program from "In code".
def shorter(plan: Plan) -> Plan:
    """Takes away one fault after the other, as long as the complaint stays the same."""
    complaint = evening(plan)[0]
    for message in list(plan):
        without = {n: luck for n, luck in plan.items() if n != message}
        if evening(without)[0] == complaint:
            plan = without
    return plan


if __name__ == "__main__":
    print(from_seed(2), "->", shorter(from_seed(2)))
    bad = [plan for seed in range(1000) if evening(plan := from_seed(seed))[0]]
    print(len(bad), "of 1,000 seeds go wrong")
    print("faults           1    2    3    4    5    6    7")
    for name, plans in ("before", bad), ("after", [shorter(plan) for plan in bad]):
        sizes = Counter(len(plan) for plan in plans)
        print(f"{name:12}", *(f"{sizes[size]:4}" for size in range(1, 8)))
```

```text
{3: 'lost', 5: 'slow', 8: 'lost'} -> {3: 'lost'}
286 of 1,000 seeds go wrong
faults           1    2    3    4    5    6    7
before         32   59   91   56   33   13    2
after         238   39    1    7    1    0    0
```

Before, only 32 of the 286 bad plans had a single fault. Afterwards, there are 238. In most bad evenings, nearly all of the trouble has nothing to do with the mistake.

Nine plans still have three faults or more. Taking one away changes the numbers of the messages that come after it, so "message 7" is suddenly another one. You can go on from there: try other numbers as well, or "slow" in place of "lost". Libraries such as `hypothesis` do this for you.

</details>

<details class="check" markdown="1">
<summary>Solution 2: a fourth repair and a blind search</summary>

```python
# Goes below the program from "In code".
class LookFirst(Payments):
    """Repair 4: ask the bank whether the order is paid, and only then charge."""

    def pay(self, key: str, answer: Callable) -> None:
        def known(paid: bool) -> None:
            if paid:
                self.world.send("payments -> shop: paid already", answer)
            else:
                self.ask_the_bank(key, answer)

        self.world.send("payments -> bank: 42 paid?", self.bank.look, key, known)


class TalkingBank(Bank):
    def look(self, key: str, answer: Callable) -> None:
        paid = key in self.charges
        text = "bank -> payments: yes" if paid else "bank -> payments: no"
        self.world.send(text, answer, paid)


if __name__ == "__main__":
    plans = list(every_plan(3))
    only_lost = [plan for plan in plans if "slow" not in plan.values()]
    for name, some in ("only lost messages", only_lost), ("slow ones, too", plans):
        bad = [plan for plan in some if evening(plan, LookFirst, TalkingBank)[0]]
        print(f"{name}: {len(bad)} of {len(some)} plans go wrong")
    print(bad[0], *evening(bad[0], LookFirst, TalkingBank)[1], sep="\n")
```

```text
only lost messages: 0 of 299 plans go wrong
slow ones, too: 445 of 2049 plans go wrong
{3: 'slow'}
0.0   1  shop -> payments: pay 42
0.1   2  payments -> bank: 42 paid?
0.2   3  bank -> payments: no  SLOW
1.0   4  shop -> payments: pay 42
1.1   5  payments -> bank: 42 paid?
1.2   6  bank -> payments: no
1.3   7  payments -> bank: charge
1.4   8  bank -> payments: charged
1.5   9  payments -> shop: paid
2.7  10  payments -> bank: charge
2.8  11  bank -> payments: charged
2.9  12  payments -> shop: paid
```

With lost messages only, all 299 evenings are fine. If you had stopped there, you would have been sure. With slow messages, 445 of 2,049 evenings charge twice.

Read the story. The bank says "no, not paid", and this answer is slow. It was true when it was sent. When it arrives, it isn't true any more. Look, then act, with a gap in between: asking the right one doesn't help, if the answer has to travel.

And the search was blind as long as "slow" was missing. A lost message only leaves something out. A slow one changes the *order*, and most of the difficult mistakes need that.

</details>

<details class="check" markdown="1">
<summary>Solution 3: a program that forgets everything</summary>

```python
# Goes below the program from "In code".
class Crashing(World):
    """One more kind of bad luck: payments crashes and starts again."""

    payments: Payments
    life = 1

    def send(self, text: str, to: Callable, *args) -> None:
        if text.startswith("payments -> bank"):
            *question, answer = args
            args = (*question, self.for_this_life(answer))
        super().send(text, to, *args)
        if self.plan.get(self.messages) == "crash":
            self.payments.__init__(self, self.payments.bank)  # an empty memory
            self.life += 1

    def for_this_life(self, answer: Callable) -> Callable:
        """After a crash, nobody knows any more what this answer belongs to."""
        born = self.life

        def careful(*args) -> None:
            if self.life == born:
                answer(*args)
        return careful


def evening_with_crash(plan: Plan, payments: type, bank: type) -> str | None:
    world = Crashing(plan)
    the_bank = bank(world)
    world.payments = payments(world, the_bank)
    shop = Shop(world, world.payments)
    shop.ask()
    world.run()
    return complaint(shop, the_bank)


if __name__ == "__main__":
    plans = [
        {**plan, n: "crash"} for plan in every_plan(1) for n in range(1, 13) if n not in plan
    ]
    print(f"{len(plans)} plans   charged twice  never charged  no answer")
    for name, payments, bank in (
        ("as it is", Payments, Bank),
        ("in progress", InProgress, Bank),
        ("pass it on", PassItOn, CarefulBank),
    ):
        n = Counter(evening_with_crash(plan, payments, bank) for plan in plans)
        twice, never, none = n["charged twice"], n["never charged"], n["no answer"]
        print(f"{name:12}{twice:13}{never:15}{none:11}")
```

```text
276 plans   charged twice  never charged  no answer
as it is               80              0          0
in progress            53              0         17
pass it on              0              0          0
```

The notes of `Payments` were only in its memory. After a crash, it knows nothing any more, so repair 2 now charges twice as well. Repair 3 doesn't mind, because it has nothing to forget.

You could put the notes on a disk. Then you have the next gap, between "the bank has answered" and "the note is on the disk". Whatever you do, the one who takes the money has to be the one who remembers.

</details>

<details class="check" markdown="1">
<summary>Solution 4: a lock that is too old</summary>

```python
# Goes below the program from "In code".
class LockServer:
    """Gives the lock away for 2 seconds, with a number that grows each time."""

    def __init__(self, world: World):
        self.world, self.free_at, self.number = world, 0.0, 0

    def ask(self, name: str, answer: Callable) -> None:
        if self.world.now >= self.free_at:
            self.number += 1
            self.free_at = self.world.now + 2.0
            text = f"lock -> {name}: yours, number {self.number}"
            self.world.send(text, answer, self.number)


class Storage:
    def __init__(self) -> None:
        self.writes: list[int] = []

    def write(self, number: int) -> None:
        self.writes.append(number)


class CarefulStorage(Storage):
    def write(self, number: int) -> None:
        if not self.writes or number >= self.writes[-1]:
            self.writes.append(number)


class Writer:
    """Asks for the lock until it gets it. Then it writes once."""

    def __init__(self, world: World, name: str, lock: LockServer, storage: Storage):
        self.world, self.name = world, name
        self.lock, self.storage, self.number = lock, storage, 0

    def ask(self) -> None:
        if not self.number and self.world.now < 20:
            text = f"{self.name} -> lock: please"
            self.world.send(text, self.lock.ask, self.name, self.got)
            self.world.after(1.0, self.ask)

    def got(self, number: int) -> None:
        if not self.number:
            self.number = number
            text = f"{self.name} -> storage: write, number {number}"
            self.world.send(text, self.storage.write, number)


def two_writers(plan: Plan, storage_type: type) -> tuple[bool, list[str]]:
    world, storage = World(plan), storage_type()
    lock = LockServer(world)
    for name in "AB":
        Writer(world, name, lock, storage).ask()
    world.run()
    return storage.writes == sorted(storage.writes), world.story


if __name__ == "__main__":
    plans = list(every_plan(3))
    for storage_type in (Storage, CarefulStorage):
        bad = [plan for plan in plans if not two_writers(plan, storage_type)[0]]
        print(f"{storage_type.__name__}: {len(bad)} of {len(plans)} plans go wrong")
        if bad:
            print(bad[0], *two_writers(bad[0], storage_type)[1], sep="\n")
```

```text
Storage: 179 of 2049 plans go wrong
{4: 'slow'}
0.0   1  A -> lock: please
0.0   2  B -> lock: please
0.1   3  lock -> A: yours, number 1
0.2   4  A -> storage: write, number 1  SLOW
1.0   5  B -> lock: please
2.0   6  B -> lock: please
2.1   7  lock -> B: yours, number 2
2.2   8  B -> storage: write, number 2
CarefulStorage: 0 of 2049 plans go wrong
```

The world doesn't mind which programs run in it. Here, A gets the lock, and its write is slow. After two seconds, B gets the lock and writes. Then the old write of A arrives and destroys the work of B.

It is the story from [Locks and Leases](/distributed-systems/consensus/locks-and-leases/), and the search has found it alone. The storage that looks at the number refuses the old write.

With two programs in one world, you can also see why `World.after` puts a number into its list. Here, two things are due at 1.0: A wants to look again, and so does B. Take the number out, in `after` and in `run`, and Python stops with a `TypeError`. `heapq` compares the entries, the times are equal, so it goes on and compares two functions, and it can't say which one is smaller.

</details>

<details class="check" markdown="1">
<summary>Solution 5: one pair of foreign dice</summary>

```python
# Goes below the program from "In code".
class HurriedShop(Shop):
    """Waits a random time before it asks again, with dice of its own."""

    def ask(self, attempt: int = 1) -> None:
        if not self.told and attempt <= 4:
            text = "shop -> payments: pay 42"
            self.world.send(text, self.payments.pay, "42", self.hear)
            self.world.after(0.5 + random.random(), self.ask, attempt + 1)


Shop = HurriedShop

if __name__ == "__main__":
    random.seed()
    for _ in range(4):
        bad = other = fine = 0
        for seed in range(1000):
            first, again = evening(from_seed(seed)), evening(from_seed(seed))
            if first[0]:
                bad += 1
                other += first[1] != again[1]
                fine += again[0] is None
        print(f"{bad} bad seeds, {other} tell another story, {fine} suddenly fine")
```

```text
287 bad seeds, 281 tell another story, 8 suddenly fine
301 bad seeds, 293 tell another story, 18 suddenly fine
288 bad seeds, 276 tell another story, 8 suddenly fine
292 bad seeds, 292 tell another story, 7 suddenly fine
```

These numbers are different each time you run it, and that is the point. Of about 290 bad seeds, nearly all tell another story the second time. About a dozen are suddenly fine. You would send one of them to your colleague, and your colleague would write back: "It works for me."

The repair is one line. The shop asks the dice of the world, `world.rng.uniform(0.5, 1.5)`, and the world makes them from the seed. The `World` of this page has no dice yet, so it needs one more line in its `__init__`: `self.rng = random.Random(seed)`, with a seed that the test hands in beside the plan.

</details>

<details class="check" markdown="1">
<summary>Solution 6: be a customer</summary>

```python
# Goes below the program from "In code".
class Register:
    """One value on two machines. Writes go to the first, which passes them on."""

    def __init__(self, world: World):
        self.world, self.value, self.copy = world, 0, 0

    def write(self, value: int, answer: Callable) -> None:
        self.value = value
        self.world.send(f"first -> second: {value}", self.passed_on, value)
        self.world.send("first -> client: written", answer)

    def passed_on(self, value: int) -> None:
        self.copy = value

    def read(self, answer: Callable) -> None:
        self.world.send(f"second -> client: {self.copy}", answer, self.copy)


def history(plan: Plan) -> list[tuple]:
    """What the clients have seen, and when. Nothing about the inside."""
    world = World(plan)
    register, seen = Register(world), []

    def write(value: int) -> None:
        start = world.now
        world.send(f"client -> first: write {value}", register.write, value,
                   lambda: seen.append(("write", value, start, world.now)))

    def read() -> None:
        start = world.now
        world.send("client -> second: read", register.read,
                   lambda value: seen.append(("read", value, start, world.now)))

    world.after(0.0, write, 1)
    world.after(1.0, read)
    world.run()
    return seen


def stale(seen: list[tuple]) -> bool:
    """A read began after the end of a write, and still brought something older."""
    writes = [(value, end) for kind, value, _, end in seen if kind == "write"]
    reads = [(value, start) for kind, value, start, _ in seen if kind == "read"]
    return any(end < start and got < new for new, end in writes for got, start in reads)


if __name__ == "__main__":
    plans = list(every_plan(1))
    bad = [plan for plan in plans if stale(history(plan))]
    print(f"{len(bad)} of {len(plans)} plans show it: {bad}")
    for kind, value, start, end in history(bad[0]):
        print(f"{kind} {value}, from {start:.1f} to {end:.1f}")
```

```text
2 of 25 plans show it: [{2: 'lost'}, {2: 'slow'}]
write 1, from 0.0 to 0.2
read 0, from 1.0 to 1.2
```

The write is confirmed at 0.2 seconds. The read begins at 1.0, and gets the old value. No order of these two can explain that. The first machine says "written" before the second one knows about it.

`stale` never looks into the machines. It would work in the same way with two real servers and two real programs that write down what they see.

</details>

<details class="check" markdown="1">
<summary>Solution 7: a cable that swallows answers</summary>

```python
# This one stands alone.
"""A piece of cable between two real programs. It swallows every third answer."""
import asyncio
import http.client
import socket
import threading
import urllib.request
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

charged: list[str] = []


class Payments(BaseHTTPRequestHandler):
    """Stands for any server, in any language. It knows nothing about the cable."""

    def do_POST(self) -> None:
        charged.append(self.headers["Order"])
        self.send_response(200)
        self.send_header("Content-Length", "4")
        self.end_headers()
        self.wfile.write(b"paid")

    def log_message(self, *args) -> None:
        pass


async def cable(plug: socket.socket, to_port: int, swallow_every: int) -> None:
    number = 0

    async def pass_on(source, target) -> None:
        while data := await source.read(65536):
            target.write(data)

    async def connection(customer, to_customer) -> None:
        nonlocal number
        number += 1
        swallow = number % swallow_every == 0
        server, to_server = await asyncio.open_connection("127.0.0.1", to_port)
        there = asyncio.create_task(pass_on(customer, to_server))
        answer = await server.read()  # the server has done its work
        if not swallow:
            to_customer.write(answer)
        to_customer.close()
        there.cancel()
        to_server.close()

    async with await asyncio.start_server(connection, sock=plug) as listener:
        await listener.serve_forever()


def shop(port: int, order: str) -> int:
    """Asks until it gets an answer. Returns how often it has asked."""
    for attempt in range(1, 100):
        url = f"http://127.0.0.1:{port}"
        request = urllib.request.Request(url, b"", {"Order": order})
        try:
            with urllib.request.urlopen(request, timeout=2) as answer:
                answer.read()
                return attempt
        except (OSError, http.client.HTTPException):
            pass
    raise SystemExit("no answer at all")


if __name__ == "__main__":
    server = ThreadingHTTPServer(("127.0.0.1", 0), Payments)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    plug = socket.create_server(("127.0.0.1", 0))
    run_cable = cable(plug, server.server_port, swallow_every=3)
    threading.Thread(target=asyncio.run, args=(run_cable,), daemon=True).start()

    port = plug.getsockname()[1]
    attempts = [shop(port, f"order {n}") for n in range(1, 11)]
    print("attempts:", attempts)
    print("10 orders,", len(charged), "charges")
    print("charged twice:", [order for order, n in Counter(charged).items() if n > 1])
```

```text
attempts: [1, 1, 2, 1, 2, 1, 2, 1, 2, 1]
10 orders, 14 charges
charged twice: ['order 3', 'order 5', 'order 7', 'order 9']
```

Every third connection loses its answer. The shop asks again, and the server charges again. So four of the ten customers pay twice, and neither the shop nor the server has been changed. They don't even know that there is a cable.

To test your own program, give it the port of the cable instead of the port of the server. With a different `connection`, the cable can also wait for some seconds, or cut the connection after half of the answer. The server must close the connection after each answer, as this one does. For others, you have to pass on the answer while it comes.

</details>

<details class="check" markdown="1">
<summary>Solution 8: eight evenings, all of them fine</summary>

```python
# Goes below the program from "Every call fails once".
def careful_order(order: str, world: World, outside: Outside) -> str:
    try:
        outside.call(world.save, order, "new")
    except ConnectionError:
        return "sorry, please try again"  # no money has been touched
    try:
        outside.call(world.charges.append, order)
        outside.call(world.mails.append, "your order is on its way")
        outside.call(world.save, order, "done")
    except ConnectionError:
        return "we are checking it, and will write to you"
    return "thank you"


def clean_up(world: World) -> None:
    """A minute later. Whatever is still "new" got stuck somewhere."""
    for order, state in list(world.orders.items()):
        if state == "new":
            if order in world.charges:  # ask the bank, don't guess
                world.mails.append("your order is on its way")
                world.save(order, "done")
            else:
                world.mails.append("it didn't work, please order again")
                world.save(order, "cancelled")


def complaints(says: str, world: World) -> str | None:
    done = world.orders.get("42") == "done"
    if len(world.charges) != done:
        return "money and orders don't fit together"
    if world.charges and "try again" in says:
        return "money taken, and the customer shall try again"
    if "write to you" in says and not world.mails:
        return "the customer waits for a mail that never comes"
    return None


if __name__ == "__main__":
    for n in range(1, 5):
        for after_work in (False, True):
            world = World()
            says = careful_order("42", world, Outside(n, after_work))
            clean_up(world)
            state = world.orders.get("42", "not there")
            when = "after " if after_work else "before"
            print(f"call {n}, {when}: order {state}, "
                  f"{len(world.charges)} paid, {len(world.mails)} mails, "
                  f"{complaints(says, world) or 'fine'}")
```

```text
call 1, before: order not there, 0 paid, 0 mails, fine
call 1, after : order cancelled, 0 paid, 1 mails, fine
call 2, before: order cancelled, 0 paid, 1 mails, fine
call 2, after : order done, 1 paid, 1 mails, fine
call 3, before: order done, 1 paid, 1 mails, fine
call 3, after : order done, 1 paid, 2 mails, fine
call 4, before: order done, 1 paid, 2 mails, fine
call 4, after : order done, 1 paid, 1 mails, fine
```

There are three thoughts in it, and you can use each of them elsewhere.

- **Before the money, say sorry. After it, say that you don't know.** An error from the bank doesn't mean "no". So the customer gets the only true answer.
- **The last step is the note "done".** Whatever isn't done after a minute got stuck somewhere, and `clean_up` finds it. If "done" came before the mail, a lost mail would never be noticed.
- **`clean_up` asks the one who knows.** It doesn't charge again and doesn't give up. It looks at the list of the bank.

Two customers get the mail twice, because the mail service can't be asked. Better twice than never. You know this choice from [Work Queues](/distributed-systems/scaling/work-queues/).

And it isn't the end. Here, only one thing goes wrong in each evening. `clean_up` itself can fail, and a slow request can reach the bank *after* somebody has looked. For that, you need the search over all plans, and a payment that carries an end date.

</details>

<details class="check" markdown="1">
<summary>Solution 9: was the search ever there?</summary>

```python
# Goes below the program from "In code".
def two_at_once(plan: Plan, payments=Payments) -> bool:
    """Did a second request go to the bank before the first was noted?"""
    asked = []

    class Counting(payments):
        def ask_the_bank(self, key: str, answer: Callable) -> None:
            asked.append(key)
            super().ask_the_bank(key, answer)

    evening(plan, payments=Counting)
    return len(asked) > 1


if __name__ == "__main__":
    every = list(every_plan(3))
    for name, plans in (
        ("up to 3 faults, lost or slow", every),
        ("only lost messages", [p for p in every if "slow" not in p.values()]),
        ("only messages 9 to 12", [p for p in every if all(n > 8 for n in p)]),
    ):
        there = sum(two_at_once(plan) for plan in plans)
        found = sum(evening(plan)[0] == "charged twice" for plan in plans)
        print(f"{name:30} {len(plans):5} evenings,"
              f" {there:4} dangerous, {found:4} found")
```

```text
up to 3 faults, lost or slow    2049 evenings,  880 dangerous,  689 found
only lost messages               299 evenings,  123 dangerous,   67 found
only messages 9 to 12             65 evenings,    0 dangerous,    0 found
```

In 880 of the 2,049 evenings, the search stood where the mistake lives, and in 689 of them the customer paid twice. In the other 191, one of the two questions got lost on its way to the bank, so only one charge was made.

The third line is what a blind search looks like. Those 65 evenings only touch messages 9 to 12, and by then the order is long done. They are all green, and they prove nothing, because none of them was ever dangerous. If your test only reported "65 evenings, no complaint", you could not tell this from a program that is right. With the second number next to it, you can.

So build this counter into every search of your own. First say what the dangerous moment is: two at the same time, a crash between two writes, a message that arrives after its timeout. Then count how often the search got there. If the answer is 0, change the plans, not the program.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a world:    a clock, a list of what is due, a plan
    send a message    look up its number in the plan:
                          lost     only write it into the story
                          slow     due in 2.5 seconds
                          else     due in 0.1 seconds
    run               take the earliest entry, turn the clock to it, do it

one evening with a plan
    put shop, payments and bank into a new world, and run it
    is there anything to complain about?

search
    for each seed, or for each plan with 0, 1, 2, 3 faults
        if there is a complaint: this plan shows it, as often as you like
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import heapq
import random
from collections import Counter
from collections.abc import Callable, Iterator
from itertools import combinations, product

Plan = dict[int, str]  # {3: "lost", 7: "slow"}: message 3 gets lost, message 7 is slow


class World:
    """The clock and the network. Nothing here is left to chance. The plan decides."""

    def __init__(self, plan: Plan):
        self.plan, self.now = plan, 0.0
        self.messages = self.number = 0
        self.to_do: list[tuple] = []
        self.story: list[str] = []

    def after(self, seconds: float, what: Callable, *args) -> None:
        self.number += 1  # if two things are due at the same time, the older one goes first
        heapq.heappush(self.to_do, (self.now + seconds, self.number, what, args))

    def send(self, text: str, to: Callable, *args) -> None:
        """A message takes 0.1 seconds, a slow one 2.5. A lost one never arrives."""
        self.messages += 1
        luck = self.plan.get(self.messages, "")
        line = f"{self.now:.1f} {self.messages:3}  {text}  {luck.upper()}"
        self.story.append(line.rstrip())
        if luck != "lost":
            self.after(2.5 if luck == "slow" else 0.1, to, *args)

    def run(self) -> None:
        while self.to_do:
            self.now, _, what, args = heapq.heappop(self.to_do)  # the clock jumps
            what(*args)


class Shop:
    """Wants the money for one order. Asks up to four times, a second apart."""

    def __init__(self, world: World, payments: "Payments"):
        self.world, self.payments, self.told = world, payments, False

    def ask(self, attempt: int = 1) -> None:
        if not self.told and attempt <= 4:
            self.world.send("shop -> payments: pay 42", self.payments.pay, "42", self.hear)
            self.world.after(1.0, self.ask, attempt + 1)

    def hear(self) -> None:
        self.told = True


class Bank:
    def __init__(self, world: World):
        self.world, self.charges = world, []

    def charge(self, key: str, answer: Callable) -> None:
        self.charges.append(key)
        self.world.send("bank -> payments: charged", answer)


class Payments:
    """Writes down what is paid, so that a second request doesn't charge the card again."""

    def __init__(self, world: World, bank: Bank):
        self.world, self.bank, self.paid = world, bank, set()

    def pay(self, key: str, answer: Callable) -> None:
        if key in self.paid:
            self.world.send("payments -> shop: paid already", answer)
        else:
            self.ask_the_bank(key, answer)

    def ask_the_bank(self, key: str, answer: Callable) -> None:
        def charged() -> None:
            self.paid.add(key)
            self.world.send("payments -> shop: paid", answer)

        self.world.send("payments -> bank: charge", self.bank.charge, key, charged)


def complaint(shop: Shop, bank: Bank) -> str | None:
    """The three things that must never happen."""
    if len(bank.charges) > 1:
        return "charged twice"
    if shop.told and not bank.charges:
        return "never charged"
    if not shop.told:
        return "no answer"
    return None


def evening(plan: Plan, payments=Payments, bank=Bank) -> tuple[str | None, list[str]]:
    """One order, from the first message to the last. Returns the complaint and the story."""
    world = World(plan)
    the_bank = bank(world)
    shop = Shop(world, payments(world, the_bank))
    shop.ask()
    world.run()
    return complaint(shop, the_bank), world.story


def from_seed(seed: int) -> Plan:
    """Chance makes the plan. One message in five goes wrong."""
    rng = random.Random(seed)
    return {n: rng.choice(["lost", "slow"]) for n in range(1, 13) if rng.random() < 0.2}


def every_plan(most: int) -> Iterator[Plan]:
    """All plans for the first 12 messages with at most so many faults. Short ones first."""
    for many in range(most + 1):
        for numbers in combinations(range(1, 13), many):
            for lucks in product(["lost", "slow"], repeat=many):
                yield dict(zip(numbers, lucks))


class NoteFirst(Payments):
    """Repair 1: write it down first, and then ask the bank."""

    def pay(self, key: str, answer: Callable) -> None:
        if key in self.paid:
            self.world.send("payments -> shop: paid already", answer)
        else:
            self.paid.add(key)
            self.ask_the_bank(key, answer)


class InProgress(Payments):
    """Repair 2: one at a time. While a request is under way, a second one does nothing."""

    def __init__(self, world: World, bank: Bank):
        super().__init__(world, bank)
        self.busy: set[str] = set()

    def pay(self, key: str, answer: Callable) -> None:
        if key in self.paid or key not in self.busy:
            self.busy.add(key)
            super().pay(key, answer)


class PassItOn(Payments):
    """Repair 3: always ask the bank, and give it the number of the order."""

    def pay(self, key: str, answer: Callable) -> None:
        self.ask_the_bank(key, answer)


class CarefulBank(Bank):
    def charge(self, key: str, answer: Callable) -> None:
        if key not in self.charges:
            self.charges.append(key)
        self.world.send("bank -> payments: charged", answer)


if __name__ == "__main__":
    seed = next(seed for seed in range(10_000) if evening(from_seed(seed))[0])
    what, story = evening(from_seed(seed))
    print(f"seed {seed}: {what}, and a story of {len(story)} messages")
    print("the same seed again:", evening(from_seed(seed)) == (what, story))

    plan = next(plan for plan in every_plan(3) if evening(plan)[0])
    what, story = evening(plan)
    print(f"\nthe shortest plan: {plan}, {what}")
    print(*story, sep="\n")

    plans = list(every_plan(3))
    print(f"\n{len(plans)} plans     charged twice  never charged  no answer")
    for name, payments, bank in (
        ("as it is", Payments, Bank),
        ("note first", NoteFirst, Bank),
        ("in progress", InProgress, Bank),
        ("pass it on", PassItOn, CarefulBank),
    ):
        n = Counter(evening(plan, payments, bank)[0] for plan in plans)
        print(f"{name:12}{n['charged twice']:15}{n['never charged']:15}{n['no answer']:11}")
```

</div>
</div>

Output:

```text
seed 2: charged twice, and a story of 14 messages
the same seed again: True

the shortest plan: {2: 'slow'}, charged twice
0.0   1  shop -> payments: pay 42
0.1   2  payments -> bank: charge  SLOW
1.0   3  shop -> payments: pay 42
1.1   4  payments -> bank: charge
1.2   5  bank -> payments: charged
1.3   6  payments -> shop: paid
2.6   7  bank -> payments: charged
2.7   8  payments -> shop: paid

2049 plans     charged twice  never charged  no answer
as it is                689              0          0
note first                0            243          0
in progress               0              0        474
pass it on                0              0          0
```

8,000 evenings take a tenth of a second. Your shop would need more than three months for as many orders, and hardly any of them would have trouble.

## At work: a disk that is full

This is Step 2 with a real file. `RLIMIT_FSIZE` is a limit of Linux and macOS: from now on, no file of this program can grow beyond so many bytes. So a real `write` fails, at exactly the byte that you choose. The program saves a small file in three ways, with room for 0 bytes, for 1 byte, for 2, and so on.

```python
"""Saving a file on a disk that is full, tried out for every size. Linux and macOS."""
import json
import os
import resource
import tempfile
from collections import Counter
from pathlib import Path

OLD = {"next_order": 41, "open": [38, 40]}
NEW = {"next_order": 42, "open": [38, 40, 41]}


def room(size: int) -> None:
    """From now on, a file of this program can't grow beyond so many bytes."""
    resource.setrlimit(resource.RLIMIT_FSIZE, (size, resource.RLIM_INFINITY))


def save_and_log(path: Path, data: dict) -> None:
    try:
        path.write_text(json.dumps(data))
    except OSError as error:
        log.append(f"could not save: {error}")  # and that's all


def save_or_fail(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data))


def save_beside(path: Path, data: dict) -> None:
    beside = path.with_suffix(".new")
    with open(beside, "w") as file:
        file.write(json.dumps(data))
        file.flush()
        os.fsync(file.fileno())  # wait until it is really on the disk
    os.replace(beside, path)  # one step: the old file or the new one, never a half


def look(path: Path) -> str:
    try:
        return "the new data" if json.loads(path.read_text()) == NEW else "the old data"
    except ValueError:
        return "nothing readable"


if __name__ == "__main__":
    log: list[str] = []
    path = Path(tempfile.mkdtemp()) / "shop.json"
    for save in (save_and_log, save_or_fail, save_beside):
        found: Counter = Counter()
        for size in range(len(json.dumps(NEW)) + 1):
            path.write_text(json.dumps(OLD))
            room(size)
            try:
                save(path, NEW)
                answer = "saved"
            except OSError:
                answer = "error"
            room(resource.RLIM_INFINITY)
            found[f"says {answer!r}, and on the disk is {look(path)}"] += 1
        print(save.__name__)
        for text, times in found.most_common():
            print(f"  {times:3} times  {text}")
```

Output:

```text
save_and_log
   40 times  says 'saved', and on the disk is nothing readable
    1 times  says 'saved', and on the disk is the new data
save_or_fail
   40 times  says 'error', and on the disk is nothing readable
    1 times  says 'saved', and on the disk is the new data
save_beside
   40 times  says 'error', and on the disk is the old data
    1 times  says 'saved', and on the disk is the new data
```

- **`save_and_log`** says "saved" 40 times, and 40 times it isn't true.
- **`save_or_fail`** is honest. But look at what it leaves behind. Opening a file with `"w"` empties it, *before* anything new is written. So the old data is gone as well. It is the most common way to save a file, and with a full disk, it destroys the only copy.
- **`save_beside`** writes a new file next to the old one, and then changes the name. `os.replace` does that in one step. At every moment, one complete file is there.

The test didn't know any of this. It only tried all 41 sizes, and looked.

On Windows, there is no such limit. There, use the next program.

### Every call fails once

Most steps aren't files. They are calls to a database, to a bank, to a mail service. For all of them, one small class is enough. Every call to the outside goes through it. It counts, and call number `n` fails.

And there are *two* ways to fail. The request never arrives, so nothing is done. Or the work is done, and only the answer gets lost. The caller sees the same error in both cases. So try both.

```python
"""An order in four steps. Each step fails once before its work, and once after it."""
from itertools import count


class Outside:
    """All calls to the outside go through here. Call number `n` fails."""

    def __init__(self, n: int, after_work: bool) -> None:
        self.n, self.after_work, self.calls = n, after_work, 0

    def call(self, what, *args):
        self.calls += 1
        if self.calls == self.n and not self.after_work:
            raise ConnectionError("the request never arrived")
        answer = what(*args)
        if self.calls == self.n:
            raise ConnectionError("it is done, but the answer got lost")
        return answer


class World:
    """The database, the bank and the mail service."""

    def __init__(self) -> None:
        self.orders: dict[str, str] = {}
        self.charges: list[str] = []
        self.mails: list[str] = []

    def save(self, order: str, state: str) -> None:
        self.orders[order] = state


def take_order(order: str, world: World, outside: Outside) -> str:
    try:
        outside.call(world.save, order, "new")
        outside.call(world.charges.append, order)
        outside.call(world.save, order, "paid")
        outside.call(world.mails.append, order)
    except ConnectionError:
        return "sorry, please try again"
    return "thank you"


def complaint(says: str, world: World) -> str | None:
    if world.charges and world.orders["42"] != "paid":
        return "money taken, and the order isn't paid"
    if world.charges and says != "thank you":
        return "money taken, and the customer shall try again"
    return None


def main() -> None:
    for n in count(1):
        for after_work in (False, True):
            world, outside = World(), Outside(n, after_work)
            says = take_order("42", world, outside)
            if outside.calls < n:
                print(f"there is no call {n}, so that was all")
                return
            when = "after " if after_work else "before"
            print(f"call {n} fails {when} its work: {complaint(says, world) or 'fine'}")


if __name__ == "__main__":
    main()
```

Output:

```text
call 1 fails before its work: fine
call 1 fails after  its work: fine
call 2 fails before its work: fine
call 2 fails after  its work: money taken, and the order isn't paid
call 3 fails before its work: money taken, and the order isn't paid
call 3 fails after  its work: money taken, and the customer shall try again
call 4 fails before its work: money taken, and the customer shall try again
call 4 fails after  its work: money taken, and the customer shall try again
there is no call 5, so that was all
```

This is a program with an error handler, and with a polite answer. A test with a good day and a bad day would be green. And in 5 of 8 evenings, somebody pays and is then asked to pay again. In [exercise 8](#take-it-further), you repair it.

In your own program, you don't have to touch every call. In Python, `unittest.mock.patch` puts another function in the place of a real one, for the length of a test:

```python
with unittest.mock.patch("shop.bank.charge", failing_charge):
    ...  # run one order
```

Whatever you use, count up: first call, second call, third call, until a run gets through.

## At work: a clock that doesn't wait

Our world wants programs that are written for it. But your real program uses `asyncio`, with `sleep`, `timeout` and tasks. Do you have to rewrite it?

No. `asyncio` already is such a world. It has a list of what is due, and it asks the operating system: "Wake me up in 5 seconds, or when something arrives." You only have to hand in somebody who answers: "5 seconds are over", at once.

```python
"""Real asyncio code under a clock that jumps, with a seed that decides about every trip."""
import asyncio
import random
import selectors
import sqlite3
from collections import Counter


class Payments:
    """The program as it runs in the shop. It knows nothing about any test."""

    def __init__(self, bank) -> None:
        self.bank, self.db = bank, sqlite3.connect(":memory:")
        self.db.execute("CREATE TABLE paid (order_id TEXT PRIMARY KEY)")

    async def pay(self, order_id: str) -> str:
        if self.db.execute("SELECT 1 FROM paid WHERE order_id = ?", (order_id,)).fetchone():
            return "paid already"
        await self.bank.charge(order_id)
        with self.db:
            self.db.execute("INSERT OR IGNORE INTO paid VALUES (?)", (order_id,))
        return "paid"


class OneAtATime(Payments):
    """If the same order is under way, wait for that one. Don't begin a second one."""

    def __init__(self, bank) -> None:
        super().__init__(bank)
        self.under_way: dict[str, asyncio.Task] = {}

    async def pay(self, order_id: str) -> str:
        if order_id not in self.under_way:
            task = self.under_way[order_id] = asyncio.create_task(super().pay(order_id))
            task.add_done_callback(lambda _: self.under_way.pop(order_id))
        return await asyncio.shield(self.under_way[order_id])


async def phone(network, payments: Payments, order_id: str) -> str:
    """Asks, waits five seconds for the answer, rests a bit longer each time, asks again."""
    for attempt in range(5):
        try:
            async with asyncio.timeout(5):
                return await network.call(payments.pay, order_id)
        except TimeoutError:
            await asyncio.sleep(2**attempt)
    return "no answer"


# Everything from here on belongs to the test.


class JumpingClock(selectors.DefaultSelector):
    """Asyncio says: wake me in 5 seconds, or when something arrives. We turn the clock."""

    now = 0.0

    def select(self, timeout: float | None = None) -> list:
        if timeout is None:
            raise RuntimeError("everybody waits, and nothing will ever happen")
        self.now += timeout
        return super().select(0)


def fast_loop() -> asyncio.SelectorEventLoop:
    clock = JumpingClock()
    loop = asyncio.SelectorEventLoop(clock)
    loop.time = lambda: clock.now
    return loop


class Network:
    """A trip takes 50 ms. One in fifty takes ten seconds, and one in fifty never ends."""

    def __init__(self, rng: random.Random):
        self.rng, self.running = rng, set()

    async def trip(self) -> None:
        await asyncio.sleep(self.rng.choices([0.05, 10, 1e9], [48, 1, 1])[0])

    async def call(self, what, *args):
        await self.trip()
        task = asyncio.create_task(what(*args))  # goes on, even if the caller hangs up
        self.running.add(task)
        answer = await asyncio.shield(task)
        await self.trip()
        return answer


class Bank:
    def __init__(self, network: Network):
        self.network, self.charged = network, Counter()

    async def charge(self, order_id: str) -> None:
        await self.network.call(self.book, order_id)

    async def book(self, order_id: str) -> None:
        self.charged[order_id] += 1


class CarefulBank(Bank):
    async def book(self, order_id: str) -> None:
        self.charged[order_id] = 1  # the same order again changes nothing


async def evening(seed: int, version: type, bank_version: type) -> tuple[Counter, float]:
    network = Network(random.Random(seed))
    bank = bank_version(network)
    payments = version(bank)
    orders = [f"order {n}" for n in range(20)]
    answers = await asyncio.gather(*(phone(network, payments, order) for order in orders))
    found = Counter("no answer" for answer in answers if answer == "no answer")
    found["charged twice"] = sum(times > 1 for times in bank.charged.values())
    return found, asyncio.get_running_loop().time()


if __name__ == "__main__":
    print("300 evenings, 6,000 orders    charged twice   no answer   on the clock")
    for version, bank_version in (
        (Payments, Bank), (OneAtATime, Bank), (Payments, CarefulBank),
    ):
        total, seconds = Counter(), 0.0
        for seed in range(300):
            with asyncio.Runner(loop_factory=fast_loop) as runner:
                found, took = runner.run(evening(seed, version, bank_version))
            total += found
            seconds += took
        name = f"{version.__name__}, {bank_version.__name__}"
        twice, none = total["charged twice"], total["no answer"]
        print(f"{name:29}{twice:13}{none:12}{seconds / 60:10.0f} min")
```

Output:

```text
300 evenings, 6,000 orders    charged twice   no answer   on the clock
Payments, Bank                         259           0        45 min
OneAtATime, Bank                         0         231       171 min
Payments, CarefulBank                    0           0        45 min
```

`Payments`, `OneAtATime` and `phone` are ordinary programs. They contain nothing for the test. They use a real `sqlite3` database, real timeouts and real tasks. Only the way to the bank is replaced, because that is the outside.

- In 6,000 orders, 259 customers pay twice, and seeds name the evenings. In real time, you would have waited for 45 minutes. It takes about a second.
- With **one at a time**, nobody pays twice any more. But now 231 customers get no answer. It is the same mistake as repair 2. One trip never ends, and everybody waits for it. (A `timeout` around the call to the bank ends the waiting. But then you don't know whether the bank has the money, and you are back at the beginning.)
- If the **bank knows the number of the order**, the first and simplest `Payments` is right.

`JumpingClock` gives you something for free. If asyncio wants to sleep and nothing at all is due, then everybody waits for somebody else. A normal test would hang there for ever. This one stops and says so. It is a detector for [deadlocks](/distributed-systems/concurrency/locks-and-deadlock/).

Other languages have this ready-made. In Go, it is the package [`testing/synctest`](https://pkg.go.dev/testing/synctest). In Rust, the library Tokio has a clock that you can [pause](https://docs.rs/tokio/latest/tokio/time/fn.pause.html). In both, time jumps as soon as everybody is waiting.

### What if my program isn't like that?

Most programs look at the clock and the network in a hundred places. You don't have to change all of them on one day.

1. **Today:** take the one operation that saves something important. [Let every call in it fail once](#every-call-fails-once).
2. **This week:** write down three sentences that must always be true, with the six questions from Step 9. Let a small program check them every night, on the real data. This finds mistakes that have already happened, and it needs no simulation at all.
3. **With the next feature:** hand in the clock and the network from the outside. In Python, that is one more parameter: `def __init__(self, bank, now=time.time)`. Then the test can turn the clock.
4. **When something strange happens in the real system:** don't repair it at once. First write the plan that makes it happen. When the test is red, repair it, and let the whole search run.

## Pitfalls at work

The steps above search a program for the evenings on which it goes wrong. This section is about what the search never gets to see, because the test world was built smaller than the real one, or because a part of the system only runs on the day of an emergency. Each heading is a question that somebody with experience asks of any test that is green. Ask it of your own first. Then read what it finds.

### In the test there is one of everything. What changes when there are three?

**It shows itself like this.** A shop sends parcels to old addresses, a few every day. The test for exactly this case has been green for a year: change the address, then ship, and check where the parcel goes. On a laptop it never fails, however often it runs.

A test system is a small copy of the real one, and the first thing that is made small is the *number* of everything: one server, one partition, one copy of the data, one clock. Many promises hold with one of something and end with two. The order of all records in a [log](/distributed-systems/scaling/the-log/) is such a promise.

```python
# This one stands alone.
import random
import zlib


def partition_of(key: str, partitions: int) -> int:
    return zlib.crc32(key.encode()) % partitions


def evening(partitions: int, both_by_order: bool, rng: random.Random) -> int:
    """For each of 20 orders, the shop writes 'new address' and then 'ship'.
    The warehouse reads each partition in order, and the partitions in turns
    that nobody can foretell. Returns the parcels sent to an old address."""
    logs: list[list[tuple[str, int]]] = [[] for _ in range(partitions)]
    for order in range(20):
        key = f"order {order}" if both_by_order else f"customer {order % 7}"
        logs[partition_of(key, partitions)].append(("address", order))
        logs[partition_of(f"order {order}", partitions)].append(("ship", order))
    has_address, wrong = set(), 0
    while any(logs):
        kind, order = rng.choice([log for log in logs if log]).pop(0)
        if kind == "address":
            has_address.add(order)
        elif order not in has_address:
            wrong += 1
    return wrong


def bad_evenings(partitions: int, both_by_order: bool = False) -> int:
    rng = random.Random(1)
    return sum(evening(partitions, both_by_order, rng) > 0 for _ in range(200))


if __name__ == "__main__":
    print("evenings of 200 with a parcel to an old address")
    print("  1 partition, as in the test:      ", bad_evenings(1))
    print("  3 partitions, as at work:         ", bad_evenings(3))
    print("  3, both records keyed by the order:", bad_evenings(3, True))
```

```text
evenings of 200 with a parcel to an old address
  1 partition, as in the test:       0
  3 partitions, as at work:          200
  3, both records keyed by the order: 0
```

With one partition, everything that is written first is read first, whatever key it has. So the test could not fail, and it was green for the wrong reason. With three partitions, the address goes by the number of the customer into one of them and the parcel by the number of the order into another, and nobody promises an order between two partitions.

The repair of the program is the last line: what must stay in order gets the same key. The repair of the *test* is the lesson. It would have found this in its first run, with three partitions.

**What to do.** Go through the test system and count. Wherever the answer is "one" and the real system has more, the test is blind to everything that happens between the two.

| In the test | At work | What the test can't see |
| --- | --- | --- |
| one partition | twelve | order between partitions |
| one database | a leader and followers | [reading something old](/distributed-systems/replication/consistency-models/) right after writing |
| one server | forty | two servers that do the same job at once |
| one version | two, during every release | [the old one reading what the new one wrote](/distributed-systems/operations/changing-a-running-system/) |
| one clock | one for each machine | [times that disagree](/distributed-systems/time/physical-clocks/) |
| one region | three | the [journeys](/distributed-systems/transactions/distributed-sql/) |

You don't need the size of production. Three is nearly always enough to end a promise that held for one. The page said so in other words: nearly all failures in the study needed three machines or fewer.

**The question:** "of what does my test have one, where the real system has several?"

### What do we count on in an emergency that has never been run?

**It shows itself like this.** A disk dies on a Thursday. The shop has made a backup every night for three years, and the job has been green every night. The backup of Wednesday is put back. It opens without complaint, and it has no orders in it.

Tests run the code that runs every day. The code for the bad day runs once a year at most: putting back a backup, changing over to the follower, going back to the old version, the alarm itself. Whatever is never run breaks without anybody noticing, and it is found broken on the day when it is needed.

```python
# This one stands alone.
import shutil
import sqlite3
import tempfile
from pathlib import Path


def orders_in(path: Path) -> str:
    """The test that nobody ran: open the backup, and count."""
    try:
        with sqlite3.connect(path) as db:
            return str(db.execute("SELECT count(*) FROM orders").fetchone()[0])
    except sqlite3.DatabaseError as error:
        return f"can't be read: {error}"


if __name__ == "__main__":
    folder = Path(tempfile.mkdtemp())
    shop = sqlite3.connect(folder / "shop.db")
    shop.execute("PRAGMA journal_mode = WAL")  # the journal is a second file
    shop.execute("CREATE TABLE orders (n INTEGER)")
    shop.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    rows = [[n] for n in range(1000)]
    shop.executemany("INSERT INTO orders VALUES (?)", rows)
    shop.commit()  # confirmed to the customers. The shop goes on running

    shutil.copy(folder / "shop.db", folder / "copied.db")  # the nightly job
    with sqlite3.connect(folder / "asked.db") as target:
        shop.backup(target)  # the database is asked for a copy of itself

    print("orders in the shop:             ", orders_in(folder / "shop.db"))
    print("in the file that was copied:    ", orders_in(folder / "copied.db"))
    print("in the copy made by the database:", orders_in(folder / "asked.db"))
```

```text
orders in the shop:              1000
in the file that was copied:     0
in the copy made by the database: 1000
```

The nightly job copied a file, and the copy worked. But this database keeps what was written last in a second file, its journal, and the job didn't know that. So every backup for three years held the table and none of the recent orders. The job was green because it tested *that a file was copied*. Nobody had ever tested *that orders come back*.

The third line asks the database for a copy of itself. Every database has such a way, and it knows about its own journal. But the tool is not the point. The function `orders_in` is. It is four lines long, and it would have been red on the first morning.

**What to do.** Make a list of what you count on for the bad day, and give each line a date on which it last *ran*.

- **The backup:** put last night's back into an empty database every morning, by a program, and compare a few counts with the real one. A backup that was never put back is only a hope.
- **The change to the follower:** do it on purpose, on a quiet afternoon, a few times a year. Better still, give the reserve a part of the daily work, so that it is never cold and never forgotten.
- **The way back of a release:** go back once in the test system for every release that changes a form, with data that the new version has written.
- **The alarm:** cause it. Stop a test service and see whether the phone rings, and whose.
- **What runs out:** certificates, passwords of service accounts, and disks that fill up have a date. Put the date on a screen.

**The question:** "when was this last run for real, and what did we compare the result with?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**The backup is from Sunday. What was done since then that must not be undone?** On Monday a customer asks for their data to be deleted, and it is. On Tuesday the database is put back from Sunday's backup after a fault. The customer's data is there again, and nobody knows.

A restore takes back everything that happened after the backup: new customers and orders, which people notice, and also the things that were *removed*, which nobody notices. Deletions that the law demands, people who took their name off a list, a block on a stolen card.

So a restore has a step after the data is back and before anybody is let in. Keep a list of deletions outside of this database, with a number and a date and no more, and **carry it out again after every restore**. For the rest, compare what was written between the backup and the fault, from the log, the mails or the requests, and decide about each kind. Then look for the other cases of those days, since the database itself no longer knows them. Put this step into the rehearsal of the restore, or it won't exist on the day.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A new page shows customers their order right after they have placed it. It works in every test and in the test system. In production, about one customer in thirty sees "order not found" and then finds it after a reload.</summary>

*Of what does the test have one?* Of the database. The test system has a single one, so what was written is there at the next read. Production reads from followers, which are a moment behind, and one click in thirty is faster than they are. Give the test system a follower, or put a small wrapper around the test database that answers reads with the state of one write ago. Then the test is red today. The repair is on the page about [consistency](/distributed-systems/replication/consistency-models/): read your own write from the leader, or wait for the follower to reach it.

</details>

<details class="check" markdown="1">
<summary>When the main data center lost its network, the change to the second one failed. Its certificate had run out eight months before. The second data center had never served a customer.</summary>

*What has never been run?* The whole second data center. Everything in it was installed once and then left alone, and things that are left alone still change: certificates run out, passwords are changed elsewhere, and settings of the first data center move on. Nobody saw it, because nothing was asked of it. Send a small share of the real traffic there every day. Then a certificate that runs out is an alarm on an ordinary Tuesday, for one request in a hundred, and not a second outage on top of the first.

</details>

<details class="check" markdown="1">
<summary>All tests of a shop run against a stand-in for the payment company, which the team wrote two years ago. Since March, customers with a card that has run out get an error page and not the message "please use another card". The tests are green.</summary>

Neither question above finds this, and the page's [Limits](#limits) name it: the outside is a model. The stand-in does what the payment company did two years ago. In March the real one changed its answer for this case, and the stand-in still gives the old one. A model of somebody else gets old without any change on your side. So compare it with the real thing on a schedule. Run the same short list of requests against the stand-in and against the company's own test system every night, and let a difference ring. And compare your list of payments with theirs every night, as the page says under "This week". That finds what no model has.

</details>

## Where it shows up

- **FoundationDB** was built the other way round. Before the database existed, its makers wrote the world in which it would be tested. TigerBeetle does the same.
- **Antithesis** sells the simulated world as a service. A whole computer runs in it, so your program can stay as it is.
- **Libraries that make up inputs** and shrink what they find: `hypothesis` for Python, `fast-check` for JavaScript, `proptest` for Rust. They are a good first step, because they fit into the tests that you already have.
- **[Toxiproxy](https://github.com/Shopify/toxiproxy)** is a ready-made version of the cable from exercise 7. It has been used at Shopify since 2014.
- **Jepsen** publishes [what it has found](https://jepsen.io/analyses). Read the report before you choose a database.
- **Netflix** made chaos engineering known with a program that switches off servers during working hours.

## The papers

{% include paper.html id="yuan-2014" %}

{% include paper.html id="newcombe-2015" %}

{% include paper.html id="zhou-2021" %}

## Limits

- **You only find what you ask for.** All of these techniques need a sentence that says what is right. The best search in the world is silent about a complaint that nobody has thought of.
- **You only see the trouble that you have built in.** Our world has no message that arrives twice and no program that crashes. (Exercise 3 adds the crash.)
- **It breaks easily.** One look at the real clock, one more thread, and the same seed tells another story. (Exercise 5.)
- **The outside is a model.** Our bank does what *we* think that banks do. For the real one, you need its own test system. The cheap daily help is the one from [above](#what-if-my-program-isnt-like-that): compare your list with the bank's list every night.
- **Nothing found isn't a proof.** You have looked at 2,049 evenings with up to three faults. Nobody has looked at those with four.

## Check yourself

<details class="check">
<summary>A test fails about once in 200 runs. Somebody writes "flaky, please ignore" next to it. What do you do instead?</summary>
<p>Ask what comes from the outside: a clock, dice, the order of threads, a real network. Hand it in, so that the test depends on a number, and let the number run from 0 to 1,000. As soon as it is red with one of them, it is red every time, and you can read its story.</p>
</details>

<details class="check">
<summary>A mistake shows up once in 5,000 orders. After a repair, 5,000 orders have gone through without it. Is it gone?</summary>
<p>You can't say that. Even if nothing had been repaired, 5,000 orders would go through without it in about 37 of 100 cases. For some certainty, you need three times as many. It is better to make the trouble more frequent, and to repeat the exact evening.</p>
</details>

<details class="check">
<summary>You want to test a program that sends a reminder three days after an order, and another one after ten days. How long does the test take?</summary>
<p>Less than a millisecond, if the program gets its clock from the outside. The clock jumps to day three, and then to day ten. If it uses the real clock and a real sleep, it takes ten days, so nobody will ever test it.</p>
</details>

<details class="check">
<summary>Your program moves money between accounts. Name three sentences for the search.</summary>
<p>The sum over all accounts is always the same. No account falls below its limit. And in the end, when it is calm, no transfer is halfway: it has been taken from one side and given to the other, or neither.</p>
</details>

<details class="check">
<summary>A search has run 100,000 evenings against your lock service and has found nothing. How do you find out whether to believe it?</summary>
<p>Plant a mistake, for example a lock that is given away a second too early. If the search is still silent, it is blind. And count: in how many evenings did somebody ask for a lock while another one had it, and in how many did a holder's message come too late? If the answer is 0, then the dangerous moment never came up.</p>
</details>

<details class="check">
<summary>You have to choose between two databases. Both promise that a confirmed write is never lost. Which of the five techniques helps you, and which one doesn't?</summary>
<p>Looking from the outside: write, note what was confirmed, stop machines, and read again. First see whether Jepsen has already done it. A simulation doesn't help, because you can't hand your clock into a program that somebody else has built.</p>
</details>
