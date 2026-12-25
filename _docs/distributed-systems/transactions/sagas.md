---
title: Sagas and the Outbox Pattern
description: How to bring an order through several services that belong to different people. A chain of small steps, each with a way back, that survives lost answers and power cuts, and a reliable way to save something and tell others about it.
kind: concept
level: Intermediate
time: 85 min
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

A customer orders a guitar in your shop. Three programs have to do something now, and each has its own database. The **warehouse** sets a guitar aside. The **payment company** takes 50 from the customer's card. The **courier service** sends somebody to fetch the parcel.

Two of the three belong to other people. So [two-phase commit](/distributed-systems/transactions/two-phase-commit/) is out. The payment company won't promise you something and then hold its breath until your server is back. Even among your own services you may not want it, because one sleeping service would stop all orders.

You still want an end that makes sense. Either the guitar is on its way and paid for, or the customer has their money and the guitar is back on the shelf. And you want that on a bad day too: when an answer gets lost, when the last step fails, when your own program dies in the middle.

## Building the idea

### Step 1: You have done this before

You want to go to a concert in Lisbon. You book the flight, then the hotel, and then you want to buy the ticket, and it is sold out. What do you do? You cancel the hotel and give back the flight. No airline has locked its planes while you were thinking.

This is a **saga**: a long job, cut into steps. Each step is a small transaction in one place. It is finished at once, and everybody can see it. And for each step you know in advance how to take it back. That is its **compensating action**, or *compensation* for short.

| Step | Do | Take back |
| --- | --- | --- |
| 1 | set a guitar aside | put it back on the shelf |
| 2 | charge the card | refund the money |
| 3 | book a courier | (the last step needs none here) |

If the courier service says no, you go back the way you came: first the refund, then the guitar. The last one first, as you take off your shoes before your socks.

You can draw it as a road with a way back:

```text
reserve ──yes──► charge ──yes──► courier ──yes──► SHIPPED
   │                │               │
   no               no              no
   ▼                ▼               ▼
CANCELLED ◄───── release ◄────── refund
```

On top you go forward. Every "no" leads down to the way back, and *where* it leads depends on how far you had come. This picture is the whole saga. Further down it becomes a table with eight lines, and this table is the heart of the program.

### Step 2: Taking back is not the same as never having done it

If a database rolls back, it is as if nothing had happened. Nobody has seen anything. A saga can't do that, because each of its steps was visible from the first second. So a compensating action is something *new* that balances something old. The customer's statement shows both:

```text
24 Dec    Guitar shop     - 50.00
24 Dec    Guitar shop     + 50.00
```

Three rules follow from this.

- **Take back by adding, never by restoring.** Before the order there were 5 guitars, and now there are 4. Taking it back does not mean "set the stock to 5". Perhaps two others have been sold in the meantime. It means "one more".
- **Take back what was written down, not what you would calculate today.** Perhaps the price has changed since. Refund the 50 that were taken.
- **Not everything can be taken back.** A mail has been read. A parcel has left. Bonus points have been spent. Steps of this kind come last. Step 5 is about that.

{% include drill.html id="ds-saga-undo" %}

### Step 3: There are three answers

You ask the payment company to charge the card. What can come back?

| Answer | What you know | What you do |
| --- | --- | --- |
| **Yes** | It has happened. | Write it down, take the next step. |
| **No** ("card refused") | It has not happened. | Write it down, go back. |
| **Silence** (a timeout) | Nothing. | Ask again. |

Silence is the dangerous one. Perhaps your question got lost, perhaps only the answer. You can't tell, as you know from [the page on partial failure](/distributed-systems/foundations/partial-failure/). Whoever takes silence for a no cancels the order, and has perhaps taken 50 from the customer. There will be no refund either, because the program believes that the charge has "failed". This is the most expensive mistake on this page, and it is very easy to make. One line is enough: `except Exception: undo_everything()`.

So ask again until there is an answer. That is only safe if the payment company recognizes the second question as the first one. For this you send [a key](/distributed-systems/foundations/retries-and-idempotency/#step-3-for-everything-else-a-key) along. The number of the order and the name of the step make a good one: `order-17/charge`. It is the same at every attempt, even if your program has been restarted in between, and even if a different machine is asking.

Some partners take no key. Then give them the number of your order as a reference, and before every attempt *look* whether there is already a booking with this reference. Exercise 4 does it.

The steps on the way back follow the same rule, and one more. They must not end with a no. You ask for the refund until it has worked, for days if need be. (Services often forget a key after 24 hours. So after a day, first look whether the refund has arrived, and don't just ask again. Exercise 4 shows how.) If the answer really is no, for example because the card doesn't exist any more, a person has to take over. From the way back there is no second way back.

### Step 4: The whole memory is one word

Your own program can die too, in the middle of 500 orders. What must be written down, so that another one can go on?

Look at the picture in Step 1 again. To go on with order 17, you only need to know *where on the road it is*. That is one word. Write it into a notebook, next to the number of the order:

```text
order-17:  charge          (this is what has to be done next)
```

Then the program does the same thing over and over:

1. Read the word.
2. Do this step. Ask until there is an answer.
3. Look up what comes after this answer, and write down the new word.

Now pull the plug, wherever you like. Before 2 or after 3, nothing is lost. The interesting place is *between* 2 and 3. The card has been charged, and the notebook still says "charge". Whoever goes on reads that and charges again, with the same key. The payment company says: "I know this one. Yes." Nothing has happened twice.

Mind the order: *first do it, then write that it is done.* The other way round, the plug can be pulled after the writing and before the doing, and then the step never happens. A step that perhaps happens twice can be made harmless with a key. A step that perhaps doesn't happen at all, nobody notices.

(Have you seen this before? The word "charge" was written down before the charge. It is an announcement, like the lines in the [journal of a database](/distributed-systems/transactions/isolation/#step-2-all-or-nothing-even-if-the-power-fails).)

### Step 5: Which step comes first?

You can choose the order of the steps. It decides how often you have to go back, and how much that hurts. Ask two questions about each step: *Can it say no?* And *can I take it back?*

1. **First, everything that can be taken back.** Set the guitar aside, reserve the hotel room. Among these, begin with the one that says no most often. Then you find out early, and there is little to take back.
2. **Then the one step that can say no and can't be taken back,** if there is one. This is the **point of no return**. Before it, the order can still end in two ways. After it, there is only one.
3. **Last, everything that can't say no.** Send the mail, print the label, give the bonus points. If one of these is silent, you ask until it has worked.

What if there are *two* steps of the second kind? A flight that nobody takes back, and a concert ticket that nobody takes back. Whichever you buy first, the other one may be sold out. No order of the steps helps here. You need a partner who can **hold**: "We keep this seat for you until tomorrow noon." A hold can be taken back, so this step moves into the first group.

Cards work like this. A shop can ask the bank to *hold* the 50, and take them only when everything else is settled. If something goes wrong, it lets go of them, and there are not even two lines on the statement. For most cards, such a hold ends by itself after about a week. Exercise 6 builds it.

{% include drill.html id="ds-saga-order" %}

### Step 6: Everybody can look in

A transaction hides its work until it is finished. A saga doesn't. Between two steps, everybody can see a half-finished order, and can act on it. Of the [four letters of ACID](/distributed-systems/transactions/isolation/), the I is missing.

What does this look like? On the day before Christmas, 100 customers order at the same moment. There are 80 guitars and 60 couriers. 20 customers hear "sold out" and leave. Another 20 get a guitar, pay, find no courier, and get their money back. In the evening, 20 guitars stand on the shelf, and 20 people have gone home because there were "none left".

You can't get rid of this, but you can live with it:

- **Give the half-finished state an honest name.** `PENDING` and not `CONFIRMED`. "20 reserved, please try again in a minute" and not "sold out". Whoever reads it must see that this is not the end yet.
- **Add, don't overwrite.** You know this one from Step 2. Everybody else is changing the same numbers.
- **Look again before you act.** If a step relies on something that you read a while ago, check it once more, in the same transaction, with a [version check](/distributed-systems/transactions/isolation/).
- **One driver for each order.** If the customer presses "cancel" while the saga is at the courier, no second program may start from the other side. The wish is written into the notebook, and the one who drives the order turns round. Exercise 7 shows what "turn round" must mean.

### Step 7: Who holds the notebook?

So far, one program holds the notebook and calls the others. This is **orchestration**, after the conductor of an orchestra.

There is a second way, called **choreography**. Nobody conducts. Each service does its step and announces it: "A guitar is reserved for order 17." The payment service listens for such announcements, charges the card, and announces: "Order 17 is paid." And so on, as in a dance, where everybody reacts to the one before.

| | Orchestration | Choreography |
| --- | --- | --- |
| Where is the picture from Step 1? | in one table | nowhere, each service knows one arrow |
| Where is order 17 stuck? | look into the notebook | ask everybody |
| Add a step | change the table | change who listens to whom |
| Add a listener, such as statistics | somebody must call it | it listens, nobody has to know |

A rule of thumb: announcements are good for things that have no way back and that nobody is waiting for, such as statistics or the search index. As soon as there is a no with a way back, or somebody will ask "where is my order?", you want the picture in one place.

### Step 8: Two places and one power cut

One gap is still open, and we have jumped over it. The order has to be *in the database of the shop*, and the warehouse has to *hear about it*. These are two places.

- **First save the order, then send the message.** The power fails in between. The order exists, and nobody will ever hear about it. The customer waits.
- **First send the message, then save the order.** The power fails in between. The warehouse packs a parcel for an order that doesn't exist.
- **Send the message inside the transaction, just before the commit.** This is the second case again. The commit can still fail, and the message is gone.

This is the **dual-write problem**. It hides in many places: an order and a mail, a database and a search index, a file and the row that points to it. And it is nasty, because there is no error message. Something is simply missing, in one case out of ten thousand.

Before you repair it, ask one question: *is one of the two halves harmless on its own?* Somebody uploads a picture, and you write a row with its address. If the power fails after the upload, there is a picture that nobody knows. That costs a little disk space, and you can sweep up once a week. So do the harmless half first, and you are done. Only if neither half is harmless do you need the next step.

{% include drill.html id="ds-saga-half" %}

### Step 9: Put the message into the same database

A single database can do two things at once, in a single transaction. So make one place out of two. Write the message into a table of the *same* database, in the *same* transaction as the order. This table is the **outbox**, like the tray on a desk from which somebody takes the letters to the post.

```text
  database of the shop                 database of the warehouse
┌─────────────────────┐               ┌─────────────────────┐
│ orders: 17, guitar  │               │ seen:    letter 1   │
│ outbox: letter 1    │ ── relay ───► │ parcels: guitar     │
└─────────────────────┘               └─────────────────────┘
    one transaction                       one transaction
```

A small program, the *relay*, looks into the outbox again and again. It delivers every letter that isn't marked as sent yet, and marks it. If the power fails between delivering and marking, the letter is delivered a second time. So the receiver uses the same trick on its side. It writes down the number of the letter in the same transaction as its own work. If the number is already there, it throws the letter away.

Count what you have now. A letter is never lost, because it is either in the outbox or delivered. It is never acted on twice, because of its number. And nowhere do two machines have to commit together.

Now look at the notebook from Step 4 again: "order-17: charge". This is a row in the database of the shop that says what still has to be done in another place. *The notebook is an outbox.* If you save the order and its first word in one transaction, the saga can't get lost either. [At work](#at-work-a-saga-in-one-table), one table is enough for both.

### Step 10: Do you write this yourself?

One saga with four steps: yes. It is a table and twenty lines, and you will write them below. For many long sagas, with pauses of days and with new versions of your code in between, there are engines. They write down the word for you, and a saga looks like a plain function with `try` and `except`. The page on [durable execution](/distributed-systems/frontier/durable-execution/) builds one.

What you have learned here stays your job even then: the keys, the order of the steps, the ways back, and an honest name for a half-finished order.

## What people get wrong

- **"There was an exception, so the step has failed."** Perhaps. A timeout is an exception too, and it says nothing. Only a clear no may start the way back.
- **"Taking back means restoring the old value."** Then you also take back what others have done in the meantime. Add, and use the numbers that you wrote down.
- **"A saga is a slow transaction."** It has no isolation. Others see each step at once and act on it. If that would do harm, change the order of the steps, or hold things before you take them.
- **"We save the order and then send the message. That has always worked."** It works until the program dies between the two, and then nobody gets an error. Look for orders that nobody has touched for an hour, and you will find the first ones.
- **"Our log delivers exactly once, so we don't need an outbox."** That promise holds inside the log. Your database is outside. Between "saved in the database" and "written to the log" there is still a gap for a power cut.
- **"Choreography is simpler, because there is no conductor."** There is less code in one place, and the same logic is spread over all services. The road still exists. It is just not drawn anywhere any more.

## Try it yourself

{% include viz.html type="saga" %}

Three services in a row, each with its own small database, and an orchestrator above them.

1. **The good day.** Press **Step** until the order is confirmed. While it is `PENDING`, press **Read order status**. What does another customer see?
2. **The way back.** Set **Failure** to "Fail at step 3" and run it again. Predict the last two calls and what payments will show. Then let the refund fail twice.
3. **Silence.** Set **Failure** to "Reply of step 2 gets lost". There are three ways to go on. Before you play each of them, write down what will stand on the customer's statement.
4. **Two places.** Set **Scenario** to "Outbox", and leave the outbox off. Press **Step** once and then **Crash service**. Go on until the end.
5. The same with the outbox on. Then crash the service at the worst moment: after the message has gone out, and before it is marked as sent.

<details class="check" markdown="1">
<summary>What you should see</summary>

1. The order is pending, a guitar is reserved, and perhaps the card is already charged. All that is visible.
2. Refund, then release. Payments shows both, 50 charged and 50 refunded. If the refund fails twice, the orchestrator asks a third time with the same key.
3. "Take it for a no": 50 charged, nothing refunded, and the order is cancelled. "Ask again with a new key": 100 charged. "Ask again with the same key": 50 charged, and the order is confirmed.
4. The order is there, and the event will never be sent. Nothing on the screen looks like an error, except that the counter of lost events says 1. In real life nobody has this counter.
5. After the crash, the relay sends the event a second time. The receiver knows its number and drops it.

</details>

## Build it by hand

You will build the road from Step 1 as a table, a small world that loses answers, and a program that finds its way through it. Then you will cut the power at every single moment, and count how often the end is wrong.

### Build 1: The road as a table

```python
from itertools import count

CALLS = {  # what each step changes at a service
    "reserve": {"stock": -1},
    "charge": {"charged": +50},
    "courier": {"couriers": -1},
    "refund": {"refunded": +50},
    "release": {"stock": +1},
}
NEXT = {  # (step, answer): what comes then
    ("reserve", "yes"): "charge",
    ("reserve", "no"): "CANCELLED",
    ("charge", "yes"): "courier",
    ("charge", "no"): "release",
    ("courier", "yes"): "SHIPPED",
    ("courier", "no"): "refund",
    ("refund", "yes"): "release",
    ("release", "yes"): "CANCELLED",
}
```

`CALLS` says what a step changes at a service. `NEXT` is the picture from Step 1, arrow by arrow: eight arrows, eight lines. Go through them with your finger on the picture.

Two pairs are missing. What if the refund says no? What if `release` says no? The table has no plan for these cases, and that is a good thing about tables: you can *see* what nobody has thought about. Exercise 2 fills the gap.

### Build 2: Three services that can say no, and stay silent

```python
class World:
    """The three services. They live on when our program dies."""

    def __init__(self, couriers: int, loses: int = 0) -> None:
        self.data = {"stock": 5, "charged": 0, "refunded": 0, "couriers": couriers}
        self.done: set[str] = set()  # the keys of everything that has been done
        self.calls, self.loses = 0, loses

    def work(self, key: str, change: dict[str, int]) -> str:
        if key in self.done:
            return "yes"
        if any(self.data[name] + n < 0 for name, n in change.items()):
            return "no"
        for name, n in change.items():
            self.data[name] += n
        self.done.add(key)
        return "yes"

    def call(self, key: str, change: dict[str, int]) -> str:
        self.calls += 1
        answer = self.work(key, change)
        return "silence" if self.calls == self.loses else answer
```

`data` stands for the three databases. `work` is what happens at a service. It knows the key already? Then it says yes and does nothing. Something would fall below zero, because there is no guitar or no courier left? Then it says no, and changes nothing. Otherwise it does the work and remembers the key.

`call` is the way to the service and back. You choose which reply gets lost. Look at the last line: the work *has been done*, and still the caller hears nothing.

Try the worst case at once. The very first answer gets lost, and we ask again with the same key:

```python
# Try what you have so far.
world = World(couriers=1, loses=1)
for attempt in (1, 2):
    print(world.call("order-17/charge", CALLS["charge"]), world.data["charged"])
```

```text
silence 50
yes 50
```

At the first attempt, the money is taken and nobody says so. At the second one, the service knows the key. It says yes, and takes nothing.

### Build 3: Power cuts at your command

```python
class PowerCut(Exception):
    pass


class Power:
    """Goes out at the n-th moment. If n is 0, it never does."""

    def __init__(self, n: int = 0) -> None:
        self.moment, self.n = 0, n

    def check(self) -> None:
        self.moment += 1
        if self.moment == self.n:
            raise PowerCut
```

The program will call `check` before and after everything that matters. At the moment that you have chosen, the power goes out.

### Build 4: The one who drives the order

```python
def run(world: World, notebook: dict[str, str], order: str, power: Power) -> str:
    """Goes on from whatever the notebook says."""
    while (step := notebook[order]) in CALLS:
        answer = "silence"
        while answer == "silence":  # at work: wait between two attempts
            power.check()
            answer = world.call(f"{order}/{step}", CALLS[step])
        power.check()
        notebook[order] = NEXT[step, answer]
    return notebook[order]
```

These are the three points from Step 4: read the word, ask until there is an answer, write down the new word. The function doesn't know whether it is beginning, going on after a power cut, or already on the way back. It doesn't have to. The notebook says where the order is, and the table says what comes then.

### Build 5: Everything that can go wrong

```python
def try_everything(couriers: int) -> tuple[int, int]:
    """Loses each reply, cuts the power at each moment. How often is the end wrong?"""
    good = World(couriers)
    run(good, {"order-17": "reserve"}, "order-17", Power())
    runs = wrong = 0
    for loses in range(good.calls + 1):
        for n in count(1):
            world, notebook = World(couriers, loses), {"order-17": "reserve"}
            power = Power(n)
            try:
                run(world, notebook, "order-17", power)
            except PowerCut:
                run(world, notebook, "order-17", Power())  # somebody else goes on
            runs += 1
            wrong += world.data != good.data
            if power.moment < n:
                break  # there was no n-th moment
    return wrong, runs
```

First comes one good run, to see how the world should look in the end. Then it loses each reply once, and for each of these cases it cuts the power at the first moment, at the second, and so on. After each power cut, somebody else goes on with the same notebook. Any difference to the good world counts as wrong.

```python
for couriers in (1, 0):
    world, notebook = World(couriers), {"order-17": "reserve"}
    end = run(world, notebook, "order-17", Power())
    wrong, runs = try_everything(couriers)
    print(f"couriers: {couriers} -> {end}")
    print("   ", world.data)
    print(f"    lost replies and power cuts: {wrong} of {runs} runs end wrong")
```

With a courier, the order is shipped. Without one, the customer gets their money back, and there are 5 guitars on the shelf again. In both cases, not a single one of the bad days changes the end.

### Check it

- With a courier: 0 of 31 runs end wrong. Without one, the way is longer: 0 of 71.
- Print `notebook` in every turn of the loop of `run`, and call `run` once by itself, as in the first lines of Build 5. (`try_everything` calls it hundreds of times.) For the order without a courier, you read: charge, courier, refund, release, `CANCELLED`.
- Now break it on purpose. After each change, look at the numbers, and undo the change again.

| Break | With a courier | Without a courier |
| --- | --- | --- |
| **A new key for every attempt:** `f"{order}/{step}/{world.calls}"` | 31 of 35 wrong | 54 of 71 wrong |
| **Silence is a no:** below `answer = world.call(…)`, add `if answer == "silence": answer = "no"` | 18 of 28 wrong | `KeyError: ('refund', 'no')` |
| **Silence is a yes:** the same with `answer = "yes"` | 0 of 28 wrong | 7 of 62 wrong |
| **First write, then do:** above `answer = "silence"`, add `notebook[order] = NEXT[step, "yes"]` | 12 of 31 wrong | 37 of 71 wrong |

Look at the third line for a moment. "Silence is a yes" passes every test on a day with enough couriers, because on such a day the answer *is* always yes. A test in which nothing says no does not test your way back.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Let the program write the table.** Nobody wants to write `NEXT` by hand for a saga with ten steps. Write a function that gets a list of steps, each with what it does and how to take it back, and returns `CALLS` and `NEXT`. Compare with the tables from Build 1. Then put a step "wrap it in gift paper" in second place. (The same tables. With the fourth step, `NEXT` has 11 lines.)
2. **When the way back is blocked.** The customer has closed the card in the meantime, and the refund says no. Add a plan for this case: the order waits for a person. The person finds out the number of the new card. Then the order goes on where it was. (First `CALL A PERSON`, with 50 charged and nothing refunded. After the repair `CANCELLED`, with 50 refunded, and 5 guitars in stock.)
3. **Which step first?** 100 orders come in at the same moment. There are 80 guitars and 60 couriers. All orders move on together, one step at a time. Count who hears a no, and how much is refunded. Then write a second table in which the courier comes first. (Guitar first: 20 hear "sold out", 20 are charged and refunded, and in the end 20 guitars stand on the shelf. Courier first: 40 hear no at once, and nothing has to be refunded.)
4. **A partner without keys.** The courier service takes no key. If you call `book` twice, two couriers come. But you can give a reference, and ask whether there is a booking with this reference. Write the step so that lost replies and power cuts do no harm. (Without looking, many runs don't end with exactly one courier, in our solution 13 of 48. With looking, none does.)
5. **Giving up.** The payment company has been silent for an hour, and you want to cancel the order. The charge has perhaps happened, perhaps not, and perhaps it is still on its way. What must "cancel" do on the side of the payment company? Begin with a company that pays back what it finds under the key, and forgets the key with it. Try all orders in which two attempts to charge and one cancel can arrive. (If "cancel" only refunds what it finds, 4 of the 6 orders of arrival take 50 for a cancelled order. If it also remembers the key, none does.)
6. **Hold, then take.** Rebuild the two tables. The bank holds the money, then the courier is booked, and only then is the money taken. (With a courier: 50 charged. Without one: 0 charged and 0 refunded.)
7. **The customer presses "cancel".** This can happen at any moment, also during a power cut. The wish stands in the notebook, next to the word. When and how does the driver turn round? Test it with all lost replies, power cuts and moments. (There are only two good ends: shipped and paid, or nothing paid and no guitar gone. A hasty solution misses both now and then, in our count in 30 of 864 runs.)

<details class="check" markdown="1">
<summary>Hints: I don't know how to begin</summary>

1. Go through the steps from the first to the last, and keep one variable: where does a "no" lead at this point? At the beginning, that is `CANCELLED`.
2. One new line in `NEXT`, and a world that refuses refunds as long as the card is closed. What must the person write into the notebook, so that the program goes on?
3. You don't need lost replies or power cuts here. Make a notebook with 100 orders. Again and again, let every order take one step with `world.work(…)`.
4. Never trust the answer of `book`. What could you ask instead?
5. Write down the six orders of arrival on paper first. In which ones does a charge come after the cancel?
6. You need three new calls: `hold`, `drop` and `take`. Draw the picture from Step 1 first, and then write down the arrows.
7. Think of this case: the notebook says "charge", the power has just come back, and the wish is there. Has the card been charged or not?

</details>

<details class="check" markdown="1">
<summary>Solution 1: Let the program write the table</summary>

The one idea in it is `way_back`: where does a "no" lead *at this point*? At the beginning, straight to the end. After each step that can be taken back, it leads to this one first.

```python
# Goes below the program from "In code".
Change = dict[str, int]
Step = tuple[str, Change, str, Change]  # do, and undo ("" if there is no undo)


def plan(steps: list[Step]) -> tuple[dict, dict]:
    calls, following = {}, {}
    way_back = "CANCELLED"  # where a "no" leads at this point
    for i, (name, change, undo, undo_change) in enumerate(steps):
        last = i == len(steps) - 1
        calls[name] = change
        following[name, "yes"] = "SHIPPED" if last else steps[i + 1][0]
        following[name, "no"] = way_back
        if undo:
            calls[undo] = undo_change
            following[undo, "yes"] = way_back
            way_back = undo  # from now on, a "no" has to pass here first
    return calls, following


if __name__ == "__main__":
    steps = [
        ("reserve", {"stock": -1}, "release", {"stock": +1}),
        ("charge", {"charged": +50}, "refund", {"refunded": +50}),
        ("courier", {"couriers": -1}, "", {}),
    ]
    print("the same tables:", plan(steps) == (CALLS, NEXT))
    steps.insert(1, ("wrap", {"paper": -1}, "unwrap", {"paper": +1}))
    print("with gift paper:", len(plan(steps)[1]), "lines")
    print("no more paper ->", plan(steps)[1]["wrap", "no"])
    print("card refused  ->", plan(steps)[1]["charge", "no"])
```

```text
the same tables: True
with gift paper: 11 lines
no more paper -> release
card refused  -> unwrap
```

The card is refused, and there is gift paper around the guitar already? Then the way back begins with `unwrap`. You didn't have to think about that, and that is the point. With this function, a saga is a list of steps, each with its way back.

</details>

<details class="check" markdown="1">
<summary>Solution 2: When the way back is blocked</summary>

```python
# Goes below the program from "In code".
PERSON = "CALL A PERSON"
NEXT["refund", "no"] = PERSON
CALLS["refund"] = {"refunded": +50, "card open": 0}


class Bank(World):
    """Refuses everything for a card that has been closed."""

    def work(self, key: str, change: dict[str, int]) -> str:
        if "card open" in change and not self.data["card open"]:
            return "no"
        return super().work(key, change)


if __name__ == "__main__":
    world, notebook = Bank(couriers=0), {"order-17": "reserve"}
    world.data["card open"] = 0  # the customer has closed it in the meantime
    print(run(world, notebook, "order-17", Power()), "\n   ", world.data)
    # Somebody calls the customer, and gets the number of the new card.
    world.data["card open"] = 1
    notebook["order-17"] = "refund"  # go on where it was stuck
    print(run(world, notebook, "order-17", Power()), "\n   ", world.data)
```

```text
CALL A PERSON
    {'stock': 4, 'charged': 50, 'refunded': 0, 'couriers': 0, 'card open': 0}
CANCELLED
    {'stock': 5, 'charged': 50, 'refunded': 50, 'couriers': 0, 'card open': 1}
```

The person doesn't repair the order by hand, with a refund here and a guitar there. They remove the obstacle and put the order back on its road. The rest happens as always, with the same keys.

A person must also be called if a partner is silent for too long. But then the word in the notebook must *not* change. The order is still at "refund", and the next attempt may work. An alarm looks at the number of attempts, as you will see in [At work](#at-work-a-saga-in-one-table).

</details>

<details class="check" markdown="1">
<summary>Solution 3: Which step first?</summary>

```python
# Goes below the program from "In code".
COURIER_FIRST = {
    ("courier", "yes"): "reserve",
    ("courier", "no"): "CANCELLED",
    ("reserve", "yes"): "charge",
    ("reserve", "no"): "call off",
    ("charge", "yes"): "SHIPPED",
    ("charge", "no"): "release",
    ("release", "yes"): "call off",
    ("call off", "yes"): "CANCELLED",
}
CALLS["call off"] = {"couriers": +1}


def rush_hour(following: dict[tuple[str, str], str], first: str) -> None:
    world = World(couriers=60)
    world.data["stock"] = 80
    notebook = {f"order-{n}": first for n in range(100)}
    sent_away = {}
    while running := [o for o, step in notebook.items() if step in CALLS]:
        for order in running:  # all orders move at the same time, step by step
            step = notebook[order]
            answer = world.work(f"{order}/{step}", CALLS[step])
            if answer == "no":
                sent_away[step] = sent_away.get(step, 0) + 1
            notebook[order] = following[step, answer]
    print(f"{first} first: {world.data}")
    print(f"    heard a no: {sent_away}")


if __name__ == "__main__":
    rush_hour(NEXT, "reserve")
    rush_hour(COURIER_FIRST, "courier")
```

```text
reserve first: {'stock': 20, 'charged': 4000, 'refunded': 1000, 'couriers': 0}
    heard a no: {'reserve': 20, 'courier': 20}
courier first: {'stock': 20, 'charged': 3000, 'refunded': 0, 'couriers': 0}
    heard a no: {'courier': 40}
```

Both sell 60 guitars. But with the courier first, all 40 who can't get one hear it at the first step. Nobody is charged and refunded, and nobody hears "sold out" while guitars are on the shelf. (There is no `refund` any more, because the charge comes last, and nothing after it can fail. In return, the courier needs a way back: `call off`.)

Is it always better this way round? If couriers are plentiful and guitars are rare, no. Begin with what is scarce.

</details>

<details class="check" markdown="1">
<summary>Solution 4: A partner without keys</summary>

```python
# Goes below the program from "In code".
class Office:
    """A courier service that takes no key. It books whatever it hears."""

    def __init__(self, loses: int) -> None:
        self.bookings: list[str] = []
        self.calls, self.loses = 0, loses

    def lost(self) -> bool:
        self.calls += 1
        return self.calls == self.loses

    def book(self, reference: str) -> str:
        self.bookings.append(reference)
        return "silence" if self.lost() else "yes"

    def find(self, reference: str) -> str:
        found = "yes" if reference in self.bookings else "no"
        return "silence" if self.lost() else found


def book_blindly(office: Office, reference: str, power: Power) -> None:
    answer = "silence"
    while answer == "silence":
        power.check()
        answer = office.book(reference)
    power.check()


def look_first(office: Office, reference: str, power: Power) -> None:
    while (answer := office.find(reference)) != "yes":
        power.check()
        if answer == "no":
            office.book(reference)  # whatever it says, we look again
        power.check()


if __name__ == "__main__":
    for step in (book_blindly, look_first):
        runs = twice = 0
        for loses in range(6):
            for n in range(8):
                office = Office(loses)
                try:
                    step(office, "order-17", Power(n))
                except PowerCut:
                    step(office, "order-17", Power())  # after the restart
                runs += 1
                twice += len(office.bookings) != 1
        print(f"{step.__name__:12} not exactly one courier: {twice} of {runs}")
```

```text
book_blindly not exactly one courier: 13 of 48
look_first   not exactly one courier: 0 of 48
```

`look_first` never trusts an answer to `book`. It always looks again. So it doesn't matter whether the booking or the answer got lost, or whether the power failed in between.

One hole is left, and you can't close it from your side. If your first request is *still on its way* when you look, you see nothing, book again, and then both arrive. So wait before you look again, longer than a request can live. And because "longer than it can live" is a guess, compare the two lists once a day: all bookings that the partner has, and all orders that you have. Whatever is there twice gets cancelled. Payment departments do exactly this every night, and they call it *reconciliation*.

</details>

<details class="check" markdown="1">
<summary>Solution 5: Giving up on a silent partner</summary>

```python
# Goes below the program from "In code".
from itertools import permutations


class PaymentCompany:
    def __init__(self, remembers: bool) -> None:
        self.taken: dict[str, int] = {}
        self.cancelled: set[str] = set()
        self.remembers = remembers

    def charge(self, key: str, amount: int) -> str:
        if key in self.cancelled:
            return "no"
        self.taken.setdefault(key, amount)
        return "yes"

    def cancel(self, key: str) -> str:
        """Whatever has happened under this key, or still arrives, is void."""
        self.taken.pop(key, None)  # at work: a refund, if there was a charge
        if self.remembers:
            self.cancelled.add(key)
        return "yes"


if __name__ == "__main__":
    letters = ["charge", "charge again", "cancel"]  # they may overtake
    for remembers in (False, True):
        print("remembers what was cancelled:", remembers)
        for arrival in permutations(letters):
            company = PaymentCompany(remembers)
            for letter in arrival:
                if letter == "cancel":
                    company.cancel("order-17/charge")
                else:
                    company.charge("order-17/charge", 50)
            print("   ", ", ".join(arrival), "->", sum(company.taken.values()))
```

```text
remembers what was cancelled: False
    charge, charge again, cancel -> 0
    charge, cancel, charge again -> 50
    charge again, charge, cancel -> 0
    charge again, cancel, charge -> 50
    cancel, charge, charge again -> 50
    cancel, charge again, charge -> 50
remembers what was cancelled: True
    charge, charge again, cancel -> 0
    charge, cancel, charge again -> 0
    charge again, charge, cancel -> 0
    charge again, cancel, charge -> 0
    cancel, charge, charge again -> 0
    cancel, charge again, charge -> 0
```

Without the memory, four of the six orders of arrival take money for an order that was cancelled. In two of them, the cancel came first, found nothing, and was content. Then the charge arrived. In the other two, it stood in the middle. It paid the first charge back and forgot the key, so the second charge looked like a new one.

So taking back a step whose answer you never got is a special case. It must say "whatever has happened under this key, or still will, is void". If your partner offers something like this, it is usually called *cancel* or *void*, and it takes the key or the reference of the original request. If they don't, keep asking until you have an answer, and only then take it back.

</details>

<details class="check" markdown="1">
<summary>Solution 6: Hold, then take</summary>

```python
# Goes below the program from "In code".
CALLS |= {
    "hold": {"limit": -50, "held": +50},
    "drop": {"held": -50, "limit": +50},
    "take": {"held": -50, "charged": +50},
}
NEXT |= {
    ("reserve", "yes"): "hold",
    ("hold", "yes"): "courier",
    ("hold", "no"): "release",
    ("courier", "yes"): "take",
    ("courier", "no"): "drop",
    ("drop", "yes"): "release",
    ("take", "yes"): "SHIPPED",
}

if __name__ == "__main__":
    for couriers, limit in ((1, 200), (0, 200), (1, 20)):
        world = World(couriers)
        world.data |= {"limit": limit, "held": 0}
        end = run(world, {"order-17": "reserve"}, "order-17", Power())
        statement = [world.data[name] for name in ("charged", "refunded", "held")]
        print(f"{end}: charged, refunded, held: {statement}")
```

```text
SHIPPED: charged, refunded, held: [50, 0, 0]
CANCELLED: charged, refunded, held: [0, 0, 0]
CANCELLED: charged, refunded, held: [0, 0, 0]
```

In the second case, the customer's statement stays empty, because `charged` and `refunded` are both 0. In the third one, the bank already refuses the hold, before anybody has called a courier.

Which pair is missing now? `("take", "no")`. A hold ends after some days. If your parcel leaves later than that, the bank may refuse. Then you have a courier, a guitar and no money. Shops ask for a new hold before the old one ends, or take the money at the last safe moment.

</details>

<details class="check" markdown="1">
<summary>Solution 7: The customer presses cancel</summary>

```python
# Goes below the program from "In code".
TURN = {"reserve": "release", "charge": "refund"}  # it is done, but not wanted


class Day(Power):
    """At one moment the power goes out, at another the customer cancels."""

    def __init__(self, n: int, press: int, wishes: set[str]) -> None:
        super().__init__(n)
        self.press, self.wishes = press, wishes

    def check(self) -> None:
        if self.moment + 1 == self.press:
            self.wishes.add("order-17")
        super().check()


def drive(world, notebook, wishes, order, power, hasty) -> str:
    while (step := notebook[order]) in CALLS:
        if hasty and order in wishes and step in TURN:
            notebook[order] = NEXT[step, "no"]  # "we haven't done this one yet"
            continue
        answer = "silence"
        while answer == "silence":
            power.check()
            answer = world.call(f"{order}/{step}", CALLS[step])
        power.check()
        if answer == "yes" and order in wishes and step in TURN:
            notebook[order] = TURN[step]
        else:
            notebook[order] = NEXT[step, answer]
    return notebook[order]


def ends(hasty: bool) -> dict[str, int]:
    seen = {}
    for loses in range(6):
        for n in range(12):
            for press in range(12):
                world, wishes = World(1, loses), set()
                notebook = {"order-17": "reserve"}
                day = Day(n, press, wishes)
                try:
                    drive(world, notebook, wishes, "order-17", day, hasty)
                except PowerCut:
                    drive(world, notebook, wishes, "order-17", Power(), hasty)
                d, word = world.data, notebook["order-17"]
                paid, gone = d["charged"] - d["refunded"], 5 - d["stock"]
                end = f"{word}: paid {paid}, guitars gone {gone}"
                seen[end] = seen.get(end, 0) + 1
    return seen


if __name__ == "__main__":
    for hasty in (True, False):
        print("hasty" if hasty else "first finish the step, then turn")
        for end, times in sorted(ends(hasty).items()):
            print(f"    {times:3} times: {end}")
```

```text
hasty
    238 times: CANCELLED: paid 0, guitars gone 0
     15 times: CANCELLED: paid 0, guitars gone 1
     15 times: CANCELLED: paid 50, guitars gone 0
    596 times: SHIPPED: paid 50, guitars gone 1
first finish the step, then turn
    268 times: CANCELLED: paid 0, guitars gone 0
    596 times: SHIPPED: paid 50, guitars gone 1
```

The hasty version is wrong in 30 of 864 runs. In 15 of them the customer has paid for a cancelled order, and in the other 15 a guitar is missing.

It thinks: "The notebook says *charge*, so nothing has been charged yet." But the notebook only says that the charge isn't *confirmed*. Perhaps somebody did it a second ago, and then the power failed. **Whatever stands in the notebook may already have happened.** So finish this step first, with the same key, until there is a clear answer. Then turn round, beginning with this step.

And after the courier has said yes, the wish comes too late. The parcel is on its way, and from now on it is a return, which is a saga of its own.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
NEXT: for each step and each answer, what comes then

drive(order):
    step = what the notebook says about this order
    while step is not an end:
        repeat
            answer = ask the service, with the key order + step
        until it is a yes or a no              silence: wait, ask again
        step = NEXT[step, answer]
        write step into the notebook           first do, then write

save an order and tell the others:
    begin transaction
        write the order
        write the message into the outbox
    commit

relay, for ever:
    for each message that is not marked as sent, oldest first:
        deliver it
        mark it as sent

receiver:
    begin transaction
        if the number of the message is new:
            write down the number, and do the work
    commit
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from itertools import count

CALLS = {  # what each step changes at a service
    "reserve": {"stock": -1},
    "charge": {"charged": +50},
    "courier": {"couriers": -1},
    "refund": {"refunded": +50},
    "release": {"stock": +1},
}
NEXT = {  # (step, answer): what comes then
    ("reserve", "yes"): "charge",
    ("reserve", "no"): "CANCELLED",
    ("charge", "yes"): "courier",
    ("charge", "no"): "release",
    ("courier", "yes"): "SHIPPED",
    ("courier", "no"): "refund",
    ("refund", "yes"): "release",
    ("release", "yes"): "CANCELLED",
}


class World:
    """The three services. They live on when our program dies."""

    def __init__(self, couriers: int, loses: int = 0) -> None:
        self.data = {"stock": 5, "charged": 0, "refunded": 0, "couriers": couriers}
        self.done: set[str] = set()  # the keys of everything that has been done
        self.calls, self.loses = 0, loses

    def work(self, key: str, change: dict[str, int]) -> str:
        if key in self.done:
            return "yes"
        if any(self.data[name] + n < 0 for name, n in change.items()):
            return "no"
        for name, n in change.items():
            self.data[name] += n
        self.done.add(key)
        return "yes"

    def call(self, key: str, change: dict[str, int]) -> str:
        self.calls += 1
        answer = self.work(key, change)
        return "silence" if self.calls == self.loses else answer


class PowerCut(Exception):
    pass


class Power:
    """Goes out at the n-th moment. If n is 0, it never does."""

    def __init__(self, n: int = 0) -> None:
        self.moment, self.n = 0, n

    def check(self) -> None:
        self.moment += 1
        if self.moment == self.n:
            raise PowerCut


def run(world: World, notebook: dict[str, str], order: str, power: Power) -> str:
    """Goes on from whatever the notebook says."""
    while (step := notebook[order]) in CALLS:
        answer = "silence"
        while answer == "silence":  # at work: wait between two attempts
            power.check()
            answer = world.call(f"{order}/{step}", CALLS[step])
        power.check()
        notebook[order] = NEXT[step, answer]
    return notebook[order]


def try_everything(couriers: int) -> tuple[int, int]:
    """Loses each reply, cuts the power at each moment. How often is the end wrong?"""
    good = World(couriers)
    run(good, {"order-17": "reserve"}, "order-17", Power())
    runs = wrong = 0
    for loses in range(good.calls + 1):
        for n in count(1):
            world, notebook = World(couriers, loses), {"order-17": "reserve"}
            power = Power(n)
            try:
                run(world, notebook, "order-17", power)
            except PowerCut:
                run(world, notebook, "order-17", Power())  # somebody else goes on
            runs += 1
            wrong += world.data != good.data
            if power.moment < n:
                break  # there was no n-th moment
    return wrong, runs


if __name__ == "__main__":
    for couriers in (1, 0):
        world, notebook = World(couriers), {"order-17": "reserve"}
        end = run(world, notebook, "order-17", Power())
        wrong, runs = try_everything(couriers)
        print(f"couriers: {couriers} -> {end}")
        print("   ", world.data)
        print(f"    lost replies and power cuts: {wrong} of {runs} runs end wrong")
```

</div>
</div>

Output:

```text
couriers: 1 -> SHIPPED
    {'stock': 4, 'charged': 50, 'refunded': 0, 'couriers': 0}
    lost replies and power cuts: 0 of 31 runs end wrong
couriers: 0 -> CANCELLED
    {'stock': 5, 'charged': 50, 'refunded': 50, 'couriers': 0}
    lost replies and power cuts: 0 of 71 runs end wrong
```

The second line shows both, 50 charged and 50 refunded. Nothing was made undone. It was balanced.

## At work: a saga in one table

The notebook was a dictionary, and dictionaries die with the program. In a real shop it is a column in the table of the orders. This program has 100 customers, 80 guitars, 60 couriers, and a bad line that loses one reply in five.

```python
# Goes below the program from "In code".
import random
import sqlite3


def open_shop() -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")  # at work: the shop's own database
    db.execute("""CREATE TABLE orders (
        number TEXT PRIMARY KEY, what TEXT, step TEXT, tries INTEGER, due REAL)""")
    return db


def place(db: sqlite3.Connection, number: str, what: str, now: float) -> None:
    with db:
        db.execute("INSERT INTO orders VALUES (?, ?, 'reserve', 0, ?)", (number, what, now))


def work(db: sqlite3.Connection, world: World, now: float) -> bool:
    """Moves one order on by one step. False if there is nothing to do yet."""
    row = db.execute("""SELECT number, step, tries FROM orders
        WHERE step NOT IN ('SHIPPED', 'CANCELLED') AND due <= ?
        ORDER BY due LIMIT 1""", (now,)).fetchone()
    if row is None:
        return False
    number, step, tries = row
    answer = world.call(f"{number}/{step}", CALLS[step])  # no transaction is open here
    if answer == "silence":
        change = (step, tries + 1, now + 2 ** min(tries, 10))
    else:
        change = (NEXT[step, answer], 0, now)
    with db:
        db.execute("""UPDATE orders SET step = ?, tries = ?, due = ?
            WHERE number = ? AND step = ?""", (*change, number, step))
    return True


class BadLine(World):
    """One reply in five gets lost."""

    def __init__(self) -> None:
        super().__init__(couriers=60)
        self.data["stock"] = 80
        self.random = random.Random(1)

    def call(self, key: str, change: dict[str, int]) -> str:
        answer = super().call(key, change)
        return "silence" if self.random.random() < 0.2 else answer


if __name__ == "__main__":
    db, world = open_shop(), BadLine()
    for n in range(100):
        place(db, f"order-{n}", "guitar", now=0)
    now = 0
    while db.execute("SELECT 1 FROM orders WHERE step NOT IN ('SHIPPED', 'CANCELLED')").fetchone():
        while work(db, world, now):
            pass
        now += 1
    print(db.execute("SELECT step, count(*) FROM orders GROUP BY step").fetchall())
    print(world.data)
    print(world.calls, "calls,", now, "seconds")
```

It prints:

```text
[('CANCELLED', 40), ('SHIPPED', 60)]
{'stock': 20, 'charged': 4050, 'refunded': 1050, 'couriers': 0}
382 calls, 13 seconds
```

Why 4,050 and 1,050, when exercise 3 has 4,000 and 1,000? Here, answers get lost. One order was told "sold out" and never heard it. It asked again a second later, and by then a guitar had come back. So 81 were charged, and 21 got their money back. The end is the same: 60 paid, 60 shipped.

Look at four places.

- **`place` writes one row.** With the order, the first word is saved too. There is no moment at which the order exists and its saga doesn't.
- **The call stands outside the transaction.** A payment company may take five seconds to answer. An open transaction would hold its locks for that long.
- **Silence is written down as well.** The step stays the same, the number of attempts goes up, and the next attempt is due in 1, 2, 4, 8 seconds. In the meantime, the worker takes care of other orders.
- **`AND step = ?`** is a [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/). If two workers have taken the same order by accident, both ask with the same key, and only the first one moves the word. That is a safety net, and it has a hole. The first one hears "sold out" and moves the word, a guitar comes back in the same second, and the other one hears yes. Now a guitar is gone for a cancelled order. So if you want several workers, let them take their rows as in [Work Queues](/distributed-systems/scaling/work-queues/#at-work-a-table-of-jobs).

And this is what you get for free. Somebody calls and asks where their order is: `SELECT step, tries FROM orders WHERE number = 'order-17'`. You want to know at night whether something is stuck: `SELECT step, count(*) FROM orders WHERE tries > 8 GROUP BY step`. If the answer is "charge: 300", you know at once who to call.

## At work: an outbox, and a power cut at every moment

In the saga above, the shop *asks* the others. Often you only want to *tell* them something: there is a new order, a customer has moved. This program has two real databases, one of the shop and one of the warehouse. It places one order in three ways, and cuts the power at every moment.

```python
# This one stands alone.
import sqlite3
import tempfile
from itertools import count
from pathlib import Path


class PowerCut(Exception):
    pass


class Power:
    def __init__(self, n: int = 0) -> None:
        self.moment, self.n = 0, n

    def check(self) -> None:
        self.moment += 1
        if self.moment == self.n:
            raise PowerCut


def open_db(path: Path, *tables: str) -> sqlite3.Connection:
    db = sqlite3.connect(path)
    for table in tables:
        db.execute(f"CREATE TABLE IF NOT EXISTS {table}")
    return db


SHOP = (
    "orders (number INTEGER PRIMARY KEY, what TEXT)",
    "outbox (id INTEGER PRIMARY KEY, event TEXT, sent INTEGER)",
)
WAREHOUSE = ("seen (id INTEGER PRIMARY KEY, times INTEGER)", "parcels (what TEXT)")


def receive(warehouse: sqlite3.Connection, letter: int, what: str) -> None:
    """The receiver writes down the number of the letter with its own work."""
    with warehouse:  # one transaction
        times = warehouse.execute("""INSERT INTO seen VALUES (?, 1)
            ON CONFLICT (id) DO UPDATE SET times = times + 1
            RETURNING times""", (letter,)).fetchone()[0]
        if times == 1:
            warehouse.execute("INSERT INTO parcels VALUES (?)", (what,))


def order_then_event(shop, warehouse, power) -> None:
    power.check()
    with shop:
        shop.execute("INSERT INTO orders VALUES (17, 'guitar')")
    power.check()
    receive(warehouse, 1, "guitar")


def event_then_order(shop, warehouse, power) -> None:
    power.check()
    receive(warehouse, 1, "guitar")
    power.check()
    with shop:
        shop.execute("INSERT INTO orders VALUES (17, 'guitar')")


def with_outbox(shop, warehouse, power) -> None:
    power.check()
    with shop:  # one transaction: both rows, or none
        shop.execute("INSERT INTO orders VALUES (17, 'guitar')")
        power.check()
        shop.execute("INSERT INTO outbox (event, sent) VALUES ('guitar', 0)")
    power.check()
    relay(shop, warehouse, power)


def relay(shop, warehouse, power) -> None:
    """Sends whatever has not been sent, the oldest first."""
    for letter, event in shop.execute(
        "SELECT id, event FROM outbox WHERE sent = 0 ORDER BY id"
    ).fetchall():
        receive(warehouse, letter, event)
        power.check()
        with shop:
            shop.execute("UPDATE outbox SET sent = 1 WHERE id = ?", (letter,))


def number(db: sqlite3.Connection, question: str) -> int:
    return db.execute(question).fetchone()[0]


def one_day(way, n: int, folder: Path) -> tuple[bool, str]:
    """One order, and a power cut at the n-th moment. What is there in the evening?"""
    shop, power = open_db(folder / "shop", *SHOP), Power(n)
    warehouse = open_db(folder / "warehouse", *WAREHOUSE)
    try:
        way(shop, warehouse, power)
    except PowerCut:
        pass
    shop.close()  # whatever was not committed is gone
    shop = open_db(folder / "shop", *SHOP)
    relay(shop, warehouse, Power())  # after a restart, the relay goes on
    orders = number(shop, "SELECT count(*) FROM orders")
    parcels = number(warehouse, "SELECT count(*) FROM parcels")
    times = number(warehouse, "SELECT coalesce(max(times), 0) FROM seen")
    return power.moment == n, f"orders {orders}, parcels {parcels} (letter came {times} times)"


if __name__ == "__main__":
    for way in (order_then_event, event_then_order, with_outbox):
        print(way.__name__)
        for n in count(1):
            with tempfile.TemporaryDirectory() as folder:
                was_cut, evening = one_day(way, n, Path(folder))
            print(f"    {f'cut at moment {n}' if was_cut else 'no power cut'}: {evening}")
            if not was_cut:
                break
```

It prints:

```text
order_then_event
    cut at moment 1: orders 0, parcels 0 (letter came 0 times)
    cut at moment 2: orders 1, parcels 0 (letter came 0 times)
    no power cut: orders 1, parcels 1 (letter came 1 times)
event_then_order
    cut at moment 1: orders 0, parcels 0 (letter came 0 times)
    cut at moment 2: orders 0, parcels 1 (letter came 1 times)
    no power cut: orders 1, parcels 1 (letter came 1 times)
with_outbox
    cut at moment 1: orders 0, parcels 0 (letter came 0 times)
    cut at moment 2: orders 0, parcels 0 (letter came 0 times)
    cut at moment 3: orders 1, parcels 1 (letter came 1 times)
    cut at moment 4: orders 1, parcels 1 (letter came 2 times)
    no power cut: orders 1, parcels 1 (letter came 1 times)
```

The first way loses the parcel. The second one packs a parcel for nobody. With the outbox, both are there or neither is, and at moment 4 you can see the price: the letter came twice, and the receiver has noticed.

### When the database has many writers

SQLite lets only one program write at a time. On PostgreSQL or MySQL, many transactions write into the outbox at once, and that opens a trap. Try to find it before you read on.

{% include drill.html id="ds-saga-trap" %}

We ran this on a PostgreSQL with 20 writers whose transactions took up to 4 thousandths of a second. The relay that remembered the greatest number lost more than 400 of 2,000 letters, in every run. The relay with the column `sent` lost none.

Three more things that you will need:

- **An index for the relay:** `CREATE INDEX ON outbox (id) WHERE NOT sent`. It contains only what still has to be sent, so it stays small. Delete the letters that have been sent, for example once a day.
- **One relay at a time.** Two relays can overtake each other. Then "order 17 is cancelled" arrives before "order 17 is new". Let one relay work and a second one stand by, with a [lease](/distributed-systems/consensus/locks-and-leases/). If one is not fast enough, divide the letters by the number of the order, so that all letters of one order go through the same relay. And don't let the receiver depend on it: [the first pitfall](#two-letters-are-about-the-same-order-what-if-they-arrive-the-other-way-round) shows a receiver that bears any order of arrival.
- **Or no relay at all.** The database already keeps a log of all its changes, for its [replicas](/distributed-systems/replication/leader-follower/). A program can read this log and pass on every new row of the outbox. This is called **change data capture**, and Debezium is a well-known program for it. You save the asking again and again, and you have one more system to look after.

## Carry it through: the shop gets its notebook

This is practice in [carrying a repair through](/distributed-systems/foundations/carrying-it-through/). The repair comes from this page. The work is in the three looks.

> The guitar shop has been running for three years without a notebook. A program makes three calls one after the other: set the guitar aside, take the money, order the courier. If it dies in between, nothing remembers where it was. About fifteen orders a week are found that are paid and have no courier, and somebody in the office repairs them by hand. The payment company takes a key with each call. The courier's service takes none. The repair is decided: the saga of this page, with the column `step` and a driver that goes forward or back.

Write down what each of the three looks finds. Then open the boxes.

<details class="check" markdown="1">
<summary>What is here already?</summary>

**What is already wrong?** Orders that stopped in the middle, and they have no `step`, because the column is new. Do the sum first: fifteen a week for three years are about 2,300 orders, and each of them was repaired by a person. *Find them* in what the others know: the payment company says "paid" and the courier has no order, or a guitar is set aside and nobody has paid. Guitars of the second kind stand on the shelf and count as sold.

*Repair them, and the records stay true.* It is tempting to give each of them a `step` and let the new driver finish the job. Don't. For three years, people have repaired such orders by hand. Some customers got their money back by a bank transfer, and others got a courier who was called by phone. Your table knows none of that. If the driver takes an order that the office gave money back for and sends the guitar, the shop has given it away. So the old ones go on a list for a person, with what the payment company and the courier say about each. *Who else has a copy of the mistake?* Here it is the other way around: somebody else has a copy of the *repair*, in a mailbox.

**What can't I change?** The two partners. The saga asks again when an answer is missing, so every call needs a name that the partner remembers. The payment company takes one, and the courier doesn't. Then "order a courier" twice means two couriers at the door. So before the driver repeats that call, it asks the courier: "Do you have an order for our number 4711?" If the courier can't even answer that, a silent courier goes to a person and is not asked again.

**Work that is on its way.** At the moment of the change, some orders are in the middle of the old program. They have no `step`, and the old program is still working on them. If the new driver adopted them, two would drive one order. So an order without a `step` belongs to the old world, and the driver never touches it.

</details>

<details class="check" markdown="1">
<summary>How do I get there?</summary>

| Step | Running after it | The way back |
| --- | --- | --- |
| 1. the column `step`, empty in every row | the old program | none needed |
| 2. the new program, on one server after the other. It takes new orders only | each order is driven by the program that began it | see below |
| 3. an hour later: every order without a `step` that isn't finished goes on the list for the office | the new program | none needed. It is only a list |
| 4. the driver may give money back by itself | | switch it off again. But money that it has given back stays given back |

Before step 4, the driver only goes forward by itself. When it wants to go back, it writes the order on a list, and a person presses the button. After a week, look at the list. If every entry on it was right, the driver gets the button.

**The way back from step 2** is not "put the old program back". Orders with a `step` are on their way, and the old program doesn't know what a `step` is. First no new order begins in the new way. Then the driver finishes those that are on their way. Only then does the old program return. You have seen this in the page on [work queues](/distributed-systems/scaling/work-queues/): the line runs empty before those who serve it leave.

</details>

<details class="check" markdown="1">
<summary>What happens to it at work?</summary>

**Attack it.** *Pull the plug* after each step: Build 3 has done that for you. *Let two come at once:* the driver runs on two servers, and both find the same order at `charge`. The page has said what is needed: a driver takes an order the way a worker takes a job in [Work Queues](/distributed-systems/scaling/work-queues/), so that only one of them has it. *Asleep:* a driver takes the money, stands still, and another one takes over. The name at the payment company makes the second call harmless. And at the courier, who keeps no names? There the second driver asks first.

**What does it lean on?** "The driver is running." Before, a dead program left an order half done, and the office found it within a week. Now a dead driver leaves *every* order at `PENDING`, and the customers read "we are working on it". That is a silent failure, so it needs an alarm: the age of the oldest order that isn't finished.

**Which number decides?** Two of them.

- *When does that alarm ring?* The payment company usually answers in 2 seconds, and the courier in 30. So an order that is `PENDING` after ten minutes is not slow any more. It is stuck.
- *What does going back cost?* In the page's evening before Christmas, 20 of 100 customers paid and got their money back. Each time, the payment company keeps a fee, and the customer sees two lines on the statement. At 30 cents and 20 orders in a hundred, that is 6 euros for every hundred orders, and twenty customers who read their statement twice. Taking the money first is the wrong order. A hold costs nothing when it is let go. The sum sends you back to [Step 5](#step-5-which-step-comes-first).

</details>

## Pitfalls at work

The steps above get every letter to the other side at least once, and the receiver throws away what it has seen before. This section is about two things that the letter itself doesn't say: which of two letters is the newer one, and how long a name is remembered. Each heading is a question that somebody with experience asks of any two services that send each other messages. Ask it of your own first. Then read what it finds.

### Two letters are about the same order. What if they arrive the other way round?

**It shows itself like this.** A customer cancels an order one minute after paying. Two days later the guitar is at the door. The shop's table says "cancelled". The warehouse's table says "paid", and the warehouse has done what its table said. Both programs have handled every letter exactly once.

The page has [said](#when-the-database-has-many-writers) that two relays can overtake each other, and it has given the cure on the sending side. A log with several partitions, a retry after a timeout and a second data center do the same thing, and the receiver has to live with all of them.

```python
# This one stands alone.
from collections import Counter
from itertools import permutations

# What the shop sends about order 17: (letter, version of the order, state).
# The second letter is delivered twice.
LETTERS = [(1, 1, "new"), (2, 2, "paid"), (2, 2, "paid"), (3, 3, "cancelled")]


class Repeats:
    """Throws away a letter that it has seen. Then it does what it says."""

    def __init__(self) -> None:
        self.seen: set[int] = set()
        self.orders: dict[int, str] = {}

    def receive(self, letter: int, version: int, state: str) -> None:
        if letter in self.seen:
            return
        self.seen.add(letter)
        if state == "new":
            self.orders[17] = "new"
        elif 17 in self.orders:  # an UPDATE that finds no row changes nothing
            self.orders[17] = state


class Versions:
    """Keeps the number of the newest letter that it has used, per order."""

    def __init__(self) -> None:
        self.orders: dict[int, tuple[int, str]] = {}

    def receive(self, letter: int, version: int, state: str) -> None:
        have, _ = self.orders.get(17, (0, "never heard of it"))
        if version > have:  # also if I have never heard of the order
            self.orders[17] = (version, state)


if __name__ == "__main__":
    arrivals = sorted(set(permutations(LETTERS)))
    print(len(arrivals), "ways in which the four letters can arrive.")
    print("In the end, the warehouse says about order 17:")
    for kind in (Repeats, Versions):
        ends: Counter = Counter()
        for arrival in arrivals:
            warehouse = kind()
            for letter in arrival:
                warehouse.receive(*letter)
            end = warehouse.orders[17]
            ends[end[1] if isinstance(end, tuple) else end] += 1
        counts = ", ".join(f"{state} {n}" for state, n in ends.most_common())
        print(f"   {kind.__name__:8} {counts}")
```

```text
12 ways in which the four letters can arrive.
In the end, the warehouse says about order 17:
   Repeats  cancelled 5, new 5, paid 2
   Versions cancelled 12
```

The first warehouse does everything that the page has taught, and it is right in 5 of 12 cases. "New, cancelled, paid" ends as paid, because the last letter wins. "Cancelled, new" is worse to look at: the cancellation finds no order and changes nothing, and then the order arrives and stays for ever.

The second warehouse needs two things from the shop. Every letter carries a **number that counts the changes of this one order**, and it carries the **whole state**, "order 17 is now cancelled", not "something was added". Then the rule is one line: use a letter only if its number is higher than the one I have. A repeat has the same number and falls away by the same rule. And a cancellation for an order that the warehouse has never heard of is *kept*, as a row that says "17, version 3, cancelled", so that the late "new" finds something newer than itself.

**What to do.** Let the shop raise a version on the order in the same transaction that writes the letter. Let every receiver keep the version beside its copy. Where a letter can't carry the whole state, because it is one step of many, the receiver has to wait for the missing numbers, and that is the harder program. And don't delete the row of a cancelled order while an older letter about it can still arrive. You have met that row on the page about [vector clocks](/distributed-systems/time/vector-clocks/#does-a-delete-survive-until-everybody-has-heard-of-it).

**The question:** "if these two letters swap places, does the receiver end in the same state?"

### For how long does the other side remember my key?

**It shows itself like this.** The payment company had a bad Friday evening. The shop's driver stopped over the weekend for another reason. On Monday it goes on with the orders that are `PENDING`, and tries each open charge again, with the same key as on Friday, as the page says. Eleven customers are charged twice.

[Step 3](#step-3-there-are-three-answers) rests on a key: ask again under the same name, and the other side answers without doing it twice. That is a promise of the other side, and it has an end. Stripe's documentation says that keys can be removed once they are at least 24 hours old, and that a key which is used after that makes a new request.

```python
# This one stands alone.
class PaymentCompany:
    """Takes a key with each charge, and remembers it for 24 hours."""

    def __init__(self) -> None:
        self.keys: dict[str, int] = {}  # key -> the hour of its first use
        self.charges: list[tuple[str, int]] = []  # (for which order, euros)

    def charge(self, key: str, order: str, euros: int, hour: int) -> None:
        first = self.keys.get(key)
        if first is not None and hour - first < 24:
            return  # known: the answer of the first time, and no new charge
        self.keys[key] = hour
        self.charges.append((order, euros))

    def charged(self, order: str) -> bool:
        """A question, and not a request. It can be asked at any time."""
        return any(known == order for known, _ in self.charges)


def saga(again_at: int, ask_first: bool) -> int:
    bank = PaymentCompany()
    bank.charge("order-17/charge", "order 17", 50, hour=0)  # the answer is lost
    # The order stays PENDING, and the driver comes back to it later.
    if not (ask_first and bank.charged("order 17")):
        bank.charge("order-17/charge", "order 17", 50, hour=again_at)
    return len(bank.charges)


if __name__ == "__main__":
    print("tries again after  1 hour: ", saga(1, ask_first=False), "charge")
    print("tries again after 30 hours:", saga(30, ask_first=False), "charges")
    print("asks first, after 30 hours:", saga(30, ask_first=True), "charge")
```

```text
tries again after  1 hour:  1 charge
tries again after 30 hours: 2 charges
asks first, after 30 hours: 1 charge
```

After one hour, the key did its work. After thirty, the same call with the same key was a new charge. The third line doesn't trust the key any more. It asks a *question* first, "is there a charge for order 17?", and a question can be asked at any age.

**What to do.** Find the number in your partner's documentation and write it beside the call. Repeat a request only while the key is certain to be remembered. After that, ask first, by something of your own that the partner stores, such as your order number. If the partner can't be asked, the order goes to a person. And where you are the one who remembers, the same holds the other way round: keep the keys for longer than any sender can still repeat. For money, keep them as long as the order. A unique rule on the order's number never forgets, and a cache with a time limit does.

A key is good if it names the thing that may happen once ("the charge of order 17"), if it is the same in every try, and if the other side still knows it. Check all three.

**The question:** "what is the latest moment at which this request can be repeated, and does the other side still know the key then?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**This key was cancelled. May I book under it again?** A site books a room under the key A7, hears nothing, and cancels. The hotel does as this page says: it notes A7 as void, although it knows no booking under it, and refuses the booking when it arrives 19 seconds later. Now the customer still wants a room, and the site sends the booking once more, under A7.

The hotel refuses it, and it is right to. A7 is dead for ever. A second attempt at the same purpose is a new intention and gets a new key, A8. This is the one case in which "the same key for every repeat" does not hold: a repeat of a request whose key you have cancelled yourself is not a repeat.

And the notes of void keys have to live somewhere that a restart doesn't lose, for longer than any message can be under way or be sent again. A few days are cheap, and "until the date of the stay has passed" is safest.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>Customers get the mail "your parcel has been delivered", and an hour later the mail "your parcel is on its way". The service that sends the mails throws away every message that it has seen before.</summary>

*What if they arrive the other way round?* They did. The two messages came through two partitions, or one of them was repeated after a timeout, and the mail service sends what it reads. Give every message the number of the parcel's change, and let the mail service keep the highest number that it has acted on for each parcel. "On its way" with number 2 after "delivered" with number 3 is old, and no mail goes out. For a mail, dropping the old one is right. For a booking you would have to think about what the skipped step meant.

</details>

<details class="check" markdown="1">
<summary>A phone app saves a payment while it has no network, and sends it when the network is back, with a key that it made up at the first try. The server keeps keys in a cache for one day. A hiker is charged twice for a hut.</summary>

*For how long does the other side remember the key?* For a day. The first try did reach the server, from the valley, and only its answer was lost. The second came three days later, from the next valley, and the key was gone. The app can't ask first if it has no network, so the server has to remember for as long as an app can be away: keep the key in the table of payments with a unique rule, not in a cache. And let the request say until when it is meant, so that a payment from last week is refused and not carried out.

</details>

<details class="check" markdown="1">
<summary>Since 14:02, no service has received anything from the shop. The outbox has 90,000 rows that are not sent. The relay is running, and its log repeats one line: "message too large".</summary>

Neither question above finds this one. The page about work queues has it: *the job that nobody can do*. The relay takes the oldest row, fails, and takes the oldest row again, and 90,000 healthy letters wait behind it. It may not simply skip the row, because a later letter about the same order would then arrive without the one before it. So set aside that row *and the later rows of the same order*, tell a person, and let all other orders go on. With versions on the letters, the receivers can bear the hole. And watch the age of the oldest row that is not sent. It would have rung at 14:03.

</details>

## Where it shows up

- **Shops, travel agencies and transfers between banks** have worked like this since long before computers. A hold on a card, a hotel room that is kept until 6 pm and an option on a flight are all first steps that can be taken back.
- **Workflow engines.** AWS Step Functions, Temporal and similar systems keep the notebook for you. In Step Functions, you write the table almost literally.
- **Outboxes** exist as ready-made parts in many places. Debezium has a part for reading outbox tables from the log of the database, and many web frameworks have a package for a table with a relay.
- **Try, confirm, cancel** is a name for sagas in which every partner offers a hold with an end. "Try" reserves, "confirm" takes, "cancel" lets go, and what nobody confirms ends by itself.

## The papers

{% include paper.html id="garcia-molina-1987" %}

{% include paper.html id="helland-2007" %}

## Limits

- **No isolation.** Others see half-finished orders and act on them. You can make that harmless, but you have to think of it yourself, for every step.
- **Ways back are rarely used, and so they are rarely tested.** The first real refund of your new saga may be the first one ever. Let your tests say no at every step, as in Build 5.
- **Some things can't be taken back.** The order of the steps and a hold help. For the rest, you need a person, and a list on which they find the case.
- **A saga takes as long as its slowest partner.** If the payment company sleeps until tomorrow, the order is pending until tomorrow. Tell the customer.
- **The outbox comes late.** Between the commit and the delivery there is always a short time in which the others don't know yet. If somebody must know *in the same moment*, that is a job for one database, or for [distributed SQL](/distributed-systems/transactions/distributed-sql/).

## Check yourself

<details class="check">
<summary>A saga has run "reserve stock" and "charge card", and "book courier" fails. Which compensations run, and in what order?</summary>
<p>Refund the card, then release the stock: the ways back of the finished steps, the last one first. The step that failed needs none, as long as its answer was a clear no. If it was silent, it may have happened after all. Then ask again before you go back.</p>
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

<details class="check">
<summary>The power fails after the card has been charged and before the notebook says so. Why is nothing charged twice, and what would happen without the key?</summary>
<p>The notebook still says "charge", so the next program charges again. The key is made of the order and the step, so it is the same one, and the payment company answers yes without taking any money. Without the key, this would be a second charge, and nobody would notice before the customer does.</p>
</details>

<details class="check">
<summary>A new colleague writes a saga for bookings: buy the flight (never refunded), reserve the hotel (free to cancel), send the travel papers by mail. What do you change?</summary>
<p>Put the hotel first. It can be taken back. Then the flight, which can say no and can't be taken back: that is the point of no return. Then the mail, which can't say no, and which must not go out before everything is certain. As it stands, a full hotel leaves the customer with a flight that nobody takes back.</p>
</details>

<details class="check">
<summary>Your program resizes a picture that a user has uploaded, writes the small version to a disk, and then a row with its file name into the database. Do you need an outbox?</summary>
<p>No. If the power fails between the two, there is a small picture that no row points to. That is harmless. Do it again, and once in a while delete files that nobody points to. The other way round would be bad: a row that points to a file that doesn't exist. So the order matters, and the outbox isn't needed.</p>
</details>

<details class="check">
<summary>Somebody shows you a saga in which every service listens to the others, with seven services. A customer asks where their order is. How do you find out, and what would you suggest?</summary>
<p>You have to look into seven systems, or collect all announcements for this order and find out which one should have come and didn't. If that question is asked more than once a month, let one program hold the notebook. It can still listen to the announcements, and at least write down how far each order has come.</p>
</details>
