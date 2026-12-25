---
title: Designing a System
description: "An empty sheet, 20,000 festival tickets, and 150,000 people at ten o'clock. First the promises, then the numbers, then the simplest thing that could work, and a tool only where something breaks. The finished design runs as a program on 2,000 bad days. Then you design a scooter rental with some help, and two more systems without any."
kind: list
level: Intermediate
time: 225 min
prereqs:
  - /distributed-systems/putting-it-together/choosing-the-tool/
  - /distributed-systems/operations/waiting-and-capacity/
  - /distributed-systems/transactions/sagas/
next:
  - /distributed-systems/putting-it-together/when-it-breaks/
---

Somebody wants something new. In front of you there is an empty sheet of paper. What do you draw first?

Most people draw boxes. "We take Kubernetes, and Kafka in the middle, and Redis, because it has to be fast." After ten minutes the sheet is full, and nobody has said yet what must not go wrong. Nobody can defend such a design. Ask why a box is there, and the answer is that others have it, too.

This page goes the other way around. **A tool comes onto the paper only when you can say what breaks without it.** There are seven steps:

1. What do they want, and **what must never happen**?
2. **How much** of it is there?
3. What is the **simplest thing** that could work?
4. Walk along **each arrow**. What can go wrong there?
5. **Burn each box.** Who goes on, and from what is it made again?
6. How do you **see** that it works, and how do you **change** it?
7. Write it down on **one page**, with everything that you have ruled out.

You watch it once from beginning to end, and at the end there is a program that you can attack. Then you design a second system, with some help. Then you question a system that somebody else has built. Then two more designs, with no help. Take an evening for each part.

<p class="drill-score"></p>

## The task

> We are a festival with 20,000 tickets. Last year, another company sold them for us. At ten o'clock, 150,000 people were there. The page was down until noon, and in the end there were 211 tickets too many. The fire department wasn't amused.
>
> This year, we want to do it ourselves. The sale begins on March 1, at ten. Everybody can buy up to four tickets, and pays by card. At the festival, somebody has to look at the tickets. There are four gates on a meadow, and you can forget about the mobile network there.
>
> You have six weeks, and there are two of you.

Before you read on, take a sheet of paper and ten minutes. What would you draw? Keep the sheet. You will need it again at the end.

## Step 1: What must never happen?

What they want is easy to see: they want to sell tickets. But a design isn't shaped by what they want. It's shaped by what must not happen, not even on the worst day. And by what *may* happen, if it can't be avoided.

{% include drill.html id="ds-de-promise" %}

Now write them down as short sentences that a program could check: the two hard ones, and the two that may come late but must not get lost. "Late" is a promise, too. It only has more time. These are our **promises**:

1. There are never more tickets sold than there are.
2. Whoever has paid has tickets, and whoever has tickets has paid, and only once.
3. Tickets that nobody pays for come back into the sale.
4. Whoever has tickets gets a mail. It may be late, but it comes.

The program at the end of the design will check exactly these four, on 2,000 days.

**And ask one more question before you draw anything: does it have to be like this?** The whole rush at ten exists because the fastest ones get the tickets. If people could sign up during a week, and the tickets were then drawn by lot, there would be no rush. Half of this page wouldn't be needed. *Do less* is the lowest rung for a whole design, too. The festival thinks about it and says no, because "ten o'clock" is on all the posters. Next year, perhaps. It was still the best question of the day. No part of a system is as cheap and as safe as one that you don't need.

## Step 2: How much?

You don't need exact numbers. You need to know if it is ten or ten thousand, because that decides which tools you need. So write down where each number comes from, and round it.

| What | How you get there | |
| --- | --- | ---: |
| Orders | 20,000 tickets, about two for each | 10,000 |
| Payments | the bank allows no more | 50 a second |
| The sale takes | 10,000 ÷ 50 | 200 seconds |
| Writing | hold, pay, paid: 3 × 50 | 150 a second |
| Data | 10,000 orders of 1 KB | 10 MB |
| Reloading | 150,000 people, every 5 seconds | 30,000 a second |

(The company that charges the cards isn't really a bank, but it's a short word.)

Look at the table for a moment, because it holds the whole design:

- **The sale is tiny.** 150 writes a second and 10 MB: one database on one machine does that without getting warm. There will be no partitions here, and no cluster.
- **The crowd is big.** 30,000 times a second, somebody asks "is it my turn?" These people don't buy anything, they wait. So the crowd and the sale are two different systems, and they shouldn't get in each other's way.
- **The narrow place is the bank.** Whatever you build, there won't be more than 50 orders a second. So nothing behind it has to be faster than that.

One more number, with [Little's law](/distributed-systems/operations/waiting-and-capacity/#step-1-how-many-are-inside). If 50 people come in every second, and each of them stays for three minutes to choose and to type in a card, then 50 × 180 = 9,000 people are inside at the same time. Each holds two tickets, so that makes 18,000 of the 20,000. For most of the sale, nearly every ticket is in somebody's hand while they look for their card. So it matters a lot what happens to a ticket that is held and not paid.

**If the things are big, add one line to the table: the network.** Everything here is tiny, and that isn't always so. Suppose that 60,000 pupils hand in a file of 5 MB each, and most of them in the last ten minutes. A hundred uploads a second of 5 MB make 500 MB a second. That is 4 gigabits a second, more than the line of most servers can carry, and every web worker would be busy with one file for seconds. So big things don't travel through your servers. The server only hands out a *permission*: an address at the [object storage](/distributed-systems/frontier/object-storage/) that is signed and good for a few minutes, as the waiting number is signed below. The browser sends the file straight there, in pieces of some megabytes, so that a broken line costs one piece and not the whole file. Then it tells your server, which looks whether the file has really arrived, and writes one small row. Your own system is tiny again: a hundred rows a second.

**And look for the second in which everybody does the same thing.** An average hides it. Say the same 60,000 pupils write an exam on tablets from 9:00 to 11:00, and each tablet saves the sheet to the server every ten seconds, so that nothing is lost. That is 60,000 / 10 = 6,000 writes a second for a store that takes 2,000: the protection against loss is the biggest load in the system. It is worse than the average, because all tablets were started at 9:00:00 and so all send in the same second. Give each tablet a moment of its own, picked at random, and let it send once a minute, and only if something has changed: at most 1,000 a second. The tablet keeps every change on itself in between.

The end of the exam is the same second once more, and it shows a second mistake. At 11:00:00, 60,000 last sheets need half a minute to get in. If "in time" is judged by *arrival*, nearly all of them are late, through no fault of the pupils, and a school whose network is down at eleven loses everything. So fix the end where it happens. The tablet measures 120 minutes with a clock that only counts up, closes the sheet, and sends it afterwards, spread at random over two minutes, or an hour later when the network is back. **What counts is when the sheet was closed, not when it arrived.** The pupil sees "handed in" only when the receipt is there, and until then "finished, being sent, leave the tablet on".

One more for the list of what must never happen: an older sheet replaces a newer one. Every sheet carries a counter that goes up, and the server takes a sheet only if its counter is higher than the one it holds. And when a broken tablet is replaced, the server gives the new one a higher number and refuses everything from the old one. Otherwise the old tablet comes back to life in a drawer and sends its old sheet over the work on the new one.

{% include drill.html id="ds-de-bracket" %}

## Step 3: The simplest thing

```text
people ──► server ──► database
              │
              └─────► bank
```

There is one program and one database. In the database, there is a row with the number of free tickets, and a row for each order. When somebody buys, the program takes the tickets off, charges the card, writes down the order and sends a mail. You could write that in a weekend.

**Keep this version.** From now on, each change to it needs a reason, and the reason is always the same: one of the four promises breaks without it, or the numbers don't fit.

## Step 4: Walk along each arrow

Now go along the arrows, one after the other, with the four kinds of trouble from [Choosing the Tool](/distributed-systems/putting-it-together/choosing-the-tool/): two at once, half done, old news, too much. At each arrow, the first question is which of them can happen here.

### From the people to the server: too much

There are 30,000 questions a second. Climb the ladder from below.

**Do less.** People reload the page because they are afraid to miss something. So tell them that they needn't. The page asks by itself, every 30 seconds, and only for one small number. That makes 150,000 ÷ 30 = 5,000 questions a second. The page itself is a file that is the same for all, and any provider will deliver it for you.

**Say no early, and kindly.** At a baker's, you take a number and look at a board: "now serving 212". The shop does the same. Whoever comes takes a number. The board shows up to which number people may come in. Every second it goes up by 50, for as long as there are free tickets and the bank answers. If the bank gets slow, the board stands still. Nobody has to stop the crowd, because the crowd never gets near the sale.

**Cache.** All 5,000 questions have the same answer, the number on the board. A cache keeps it for one second, and hardly any of them reach your program. The number is up to a second old, and nobody is hurt by it.

Three details, and you know all of them from somewhere:

- *Who gives out the numbers?* In the first minute there are 2,500 people a second. One row that counts them all would be a hot row. So each server fetches a block of 1,000 numbers and [hands them out by itself](/distributed-systems/scaling/partitioning/#step-8-hot-keys). The order isn't exact to the second any more. Nobody has promised that, but tell the festival. This is also the only moment in which the web servers have real work. If one of them can give out 1,000 numbers a second (measure yours), then three are enough for the first minute. Take five, so that one may die and there is still some reserve.
- *Who moves the board?* One small program does it, once a second. It should run on two machines, in case one dies. Won't the number go up by 100 then? Not with the lowest rung of the first ladder: `UPDATE board SET number = number + 50, moved = now() WHERE moved <= now() - interval '1 second'`. Whoever comes second in the same second changes no row. (We let two programs do it in PostgreSQL for ten seconds, and the board went up nine times.) `now()` is the clock of the *database*. If each program used its own, and one of them were a minute fast, then the board would stand still for a minute after that one had died.
- *What if somebody writes a better number into the address of the page?* The server puts a stamp on the number that only it can make, a [signature](https://docs.python.org/3/library/hmac.html). (You have made one with `hmac` on [Byzantine Faults](/distributed-systems/consensus/byzantine-faults/#step-5-signatures-help).) Without the right stamp, the number doesn't count.

### From the server to the database: two at once, half done

50 orders a second want the same row, the stock. So it's **two at once**, and all of them pass one row. The lowest rung holds: `UPDATE stock SET free = free - 2 WHERE free >= 2`. This is a hot row, but each transaction takes only a millisecond or two, and 50 times two is far below a second. (With the bank inside of it, it would have been eight hours. You have worked it out above.)

"Up to four tickets" is decided here, too, and not on the page, where anybody can change it. Two rules in the table are enough: `CHECK (tickets BETWEEN 1 AND 4)`, and each mail address only once among the orders that aren't expired or refused. The second one needs care. A plain `UNIQUE (mail)` would lock out everybody whose first order has expired. Databases can limit such a rule to some of the rows:

```sql
CREATE UNIQUE INDEX one_open_order ON orders (mail)
    WHERE state NOT IN ('expired', 'refused');
```

We tried it in SQLite, and PostgreSQL takes the same line. A second order with the same address is turned away, and once the first one has expired, a new one is accepted.

The customer needs some minutes to pay. So the order gets a state, "held", and a time at which this ends. That is **half done** on purpose. If the customer goes away, a small helper finds the order after ten minutes and puts the tickets back. This keeps promise 3.

### From the server to the bank: half done, and too much

This is the hardest arrow. The bank is another company, and no transaction of yours reaches it. Sometimes there is no answer. The number of the order is the key, so you can ask a second time without any danger. But *who* asks a second time, if the server has just died? Somebody has to be able to see that a payment is on its way.

So the order gets one more state, and it is written down **before** you ask the bank:

```text
held ────► paying ────► paid
  │           │
  ▼           ▼
expired    refused
```

The state "paying" does two things. A second helper looks for orders that are "paying", and asks the bank about them again, with the same key, until there is an answer. And the first helper leaves them alone. The tickets don't run away from under a payment.

**No answer isn't a no.** Until the bank has said something, the customer reads: "We are still asking your bank. The tickets are yours until we know. You will get a mail either way."

The bank can also be slow. So every question gets a limit of ten seconds, and only so many of them may wait at the same time. How many? On a normal day, 50 a second × 3 seconds = 150 are waiting for the bank. So allow 200, that is 40 on each of the five servers. (With a limit of 100, the bank would get only 33 a second, and the sale would take half as long again.) If the "paying" ones pile up, the board stops.

Many payment companies show their own page for the card, and call you afterwards. That changes nothing here. From the moment at which you send the customer over there, the order is "paying". And there is a nice detail in it: you tell them until when their page may be used, and they [tell you when it has run out](https://docs.stripe.com/payments/checkout/managing-limited-inventory). Only then do the tickets go back.

### From the server to the mail service: half done

The other half is a message to somebody else, so it's an outbox. In the same transaction that says "paid", a row is written: "a mail has to go to Ann". A third helper sends it.

{% include drill.html id="ds-de-order" %}

### From the list to the gates: old news, two at once

On the meadow there is no network. So each scanner loads the list with all 20,000 valid tickets in the morning. That's a megabyte, and it's a copy. Can it be old? Only if tickets are still sold after that. So the sale ends on the evening before. This is the trick with the [price list](/distributed-systems/putting-it-together/choosing-the-tool/#1-the-price-list): **arrange things so that the old copy stays right.**

Then there is the ticket that is there twice, because somebody has sent a photo of it to a friend. The two go to two gates at the same time. *Two at once*, so where do they all have to pass? Nowhere, there is no network. So share it out beforehand. On each ticket, a gate is printed: "Gate 3". Only gate 3 lets it in, and gate 3 remembers whom it has seen. Now both of them must pass the same scanner, and the second one is noticed. No cable was needed for it, only some ink. It costs some people a walk around the meadow.

## The design as a program

A design on paper can't be attacked. A program can. So before you build it with real servers and real money, write it down once as a small one, with everything in it that matters: the states, the statements, the helpers, a bank that sometimes gives no answer, and servers that die.

The customers are generators, as in the first stage. At each `yield`, anybody else may go on first, or the server dies and this customer's program is simply gone. The database is a real one. The clock jumps, sometimes by more than six minutes. In the evening everything is calm. The helpers have time to finish, and then the four promises are checked.

And one more thing: **each part of the design can be left out.** So you don't have to believe that a part is needed. You can look at what happens without it.

```python
"""The ticket shop, played on 2,000 bad days. One part of the design can be left out."""
import random
import sqlite3
from collections import Counter

TICKETS = 6
PARTS = {
    "one": "one statement for the stock",
    "end": "a hold that ends",
    "paying": "the state 'paying'",
    "key": "a key for the bank",
    "again": "asking the bank again",
    "mail": "the mail in the same step",
}


class Bank:
    """Another company. No transaction of ours reaches it, and its answers can get lost."""

    def __init__(self, dice):
        self.dice, self.answers, self.charged = dice, {}, Counter()

    def charge(self, order, key):
        if key not in self.answers:
            self.answers[key] = self.dice.random() < 0.9  # one card in ten is refused
            self.charged[order] += self.answers[key]
        return self.answers[key] if self.dice.random() < 0.8 else None  # None: no answer


class Shop:
    def __init__(self, dice, without=""):
        self.dice, self.without, self.now, self.bank = dice, without, 0, Bank(dice)
        self.db = sqlite3.connect(":memory:")
        self.db.executescript(f"""
            CREATE TABLE stock (free INTEGER);
            CREATE TABLE orders (id TEXT PRIMARY KEY, tickets INTEGER, state TEXT, until INTEGER);
            CREATE TABLE mail (id TEXT, sent INTEGER);
            INSERT INTO stock VALUES ({TICKETS});""")

    def customer(self, order, tickets):
        """One visit. At each yield others go on, and sometimes this server dies there."""
        [(shown,)] = self.db.execute("SELECT free FROM stock")  # "6 left", says the page
        yield
        if not self.hold(order, tickets, shown):
            return  # sold out
        yield  # the customer looks for a credit card
        yield from self.pay(order)

    def hold(self, order, tickets, shown):
        with self.db:
            if self.without == "one":
                taken = shown >= tickets
                if taken:
                    self.db.execute("UPDATE stock SET free = ?", (shown - tickets,))
            else:
                taken = self.db.execute("UPDATE stock SET free = free - ? WHERE free >= ?",
                                        (tickets, tickets)).rowcount
            if taken:
                self.db.execute("INSERT INTO orders (id, tickets, state, until) "
                                "VALUES (?, ?, 'held', ?)", (order, tickets, self.now + 600))
        return taken

    def pay(self, order):
        with self.db:
            if self.without != "paying" and not self.move(order, "held", "paying"):
                return  # too late, the tickets have gone back
            key = self.key(order)
        yield
        yield from self.ask_bank(order, key)

    def ask_bank(self, order, key):
        if self.without == "key":
            key = self.dice.random()
        answer = self.bank.charge(order, key)
        yield  # the answer is on its way
        yield from self.settle(order, key, answer)

    def key(self, order):
        return order

    def settle(self, order, key, answer):
        """The bank has said yes, or no, or nothing."""
        if answer is None:
            return  # nobody knows yet. The order stays as it is
        old = "held" if self.without == "paying" else "paying"
        with self.db:
            if not self.move(order, old, "paid" if answer else "refused"):
                return
            if not answer:
                self.give_back(order)
            elif self.without != "mail":
                self.db.execute("INSERT INTO mail VALUES (?, 0)", (order,))
        if answer and self.without == "mail":
            yield
            with self.db:
                self.db.execute("INSERT INTO mail VALUES (?, 0)", (order,))

    def helpers(self):
        """Three small programs that go through the tables again and again."""
        while True:
            yield
            if self.without != "end":
                late = "SELECT id FROM orders WHERE state = 'held' AND until < ?"
                for (order,) in self.db.execute(late, (self.now,)).fetchall():
                    with self.db:
                        if self.move(order, "held", "expired"):
                            self.give_back(order)
            yield
            if self.without != "again":
                unclear = "SELECT id FROM orders WHERE state = 'paying'"
                found = [(order, self.key(order)) for (order,) in self.db.execute(unclear)]
                for order, key in found:
                    yield from self.ask_bank(order, key)
            yield
            with self.db:
                self.db.execute("UPDATE mail SET sent = sent + 1 WHERE sent = 0")

    def move(self, order, old, new):
        """Changes the state of an order, but only if it still has the old one."""
        return self.db.execute("UPDATE orders SET state = ? WHERE id = ? AND state = ?",
                               (new, order, old)).rowcount

    def give_back(self, order):
        self.db.execute("UPDATE stock SET free = free + "
                        "(SELECT tickets FROM orders WHERE id = ?)", (order,))

    def broken(self):
        """Which promise is broken? We ask in the evening, when all is calm."""
        orders = self.db.execute("SELECT id, tickets, state FROM orders").fetchall()
        mailed = {order for (order,) in self.db.execute("SELECT id FROM mail WHERE sent > 0")}
        state = {order: state for order, _, state in orders}
        if sum(n for _, n, s in orders if s in ("held", "paying", "paid")) > TICKETS:
            return "more sold than there is"
        for order, times in self.bank.charged.items():
            if times > 1:
                return "paid twice"
            if times and state[order] != "paid":
                return "paid, and no tickets"
        if "held" in state.values() or "paying" in state.values():
            return "tickets that nobody can buy"
        if any(s == "paid" and order not in mailed for order, s in state.items()):
            return "tickets, and no mail"
        return ""


def day(seed, without="", kind=Shop):
    dice = random.Random(seed)
    shop = kind(dice, without)
    people = [shop.customer(name, dice.randint(1, 3)) for name in ("Ann", "Ben", "Cleo", "Dan")]
    helpers = shop.helpers()
    running = people + [helpers]
    for _ in range(60):
        shop.now += dice.choice((1, 1, 1, 5, 60, 400))  # seconds
        who = dice.choice(running)
        finished = next(who, "finished") == "finished"
        if finished or (who is not helpers and dice.random() < 0.08):  # the server dies
            running.remove(who)
    for _ in range(200):  # the evening: the helpers have time
        shop.now += 100
        next(helpers)
    return shop.broken()


if __name__ == "__main__":
    print("bad days  left out                      what happens most")
    for part, name in {"": "nothing", **PARTS}.items():
        bad = Counter(day(seed, part) for seed in range(2000))
        del bad[""]
        most = bad.most_common(1)[0][0] if bad else ""
        print(f"{sum(bad.values()):8}  {name:28}  {most}")
```

```text
bad days  left out                      what happens most
       0  nothing
     678  one statement for the stock   more sold than there is
     406  a hold that ends              tickets that nobody can buy
    1374  the state 'paying'            paid, and no tickets
    1647  a key for the bank            paid twice
    1262  asking the bank again         paid, and no tickets
     221  the mail in the same step     tickets, and no mail
```

The program plays 14,000 days, and it prints nothing for about ten seconds. That is normal. With nothing left out, there isn't a single bad day in 2,000. That is no proof, but it is a good sign, and you know from [Testing](/distributed-systems/operations/testing/) how much it's worth. Now look at the other lines. **Each part is there because one of the promises breaks without it.** You can't give a better reason for a part. And if you could take one away and the number stayed at zero, you should throw it out.

One line is worth a closer look. The state "paying" seems like a small thing, one more word in a table. Without it, more than half of the days go wrong. This is one of the stories, as the program tells it:

```text
 1:11  Ben: 3 held
15:35  Cleo: 2 held
15:36  Ben: held -> expired
15:41  bank, Ben: money taken, yes
16:43  bank, Cleo: money taken, yes
16:44  Ben: held -> paid? too late
16:45  Cleo: held -> paid
in the evening: paid, and no tickets
```

Ben's order was "held", and nobody could see that he was just paying. His ten minutes had been over for a while, and at 15:36 the helper put his tickets back. Five seconds later, the bank took his money. When the answer came, the order wasn't "held" any more. This hole is in many real shops. It hides well, because it needs somebody who pays at the last moment.

### Go on with the program

1. Let the program write down such a story by itself: who does what, and when. Then find one in which a promise is broken without the state "paying". (The story above)
2. One card in ten is refused, and then the order is over. Let people try a second and a third card. Be careful: there are two traps in it, and the bad days show you only one of them. For the other one, count the orders that were paid with a second or a third card. (No bad day, and about 280 orders that were lost before)
3. Four gates, 1,000 tickets, and 30 of them have been copied for one to three friends. How many people get in who shouldn't, if everybody may go to any gate? And how many if the gate is printed on the ticket? (33, and none. The first number depends on the dice, and may be anything from 28 to 52)

<details class="check" markdown="1">
<summary>A hint for 1</summary>

Everything that happens to an order goes through `hold`, `move` and `charge`. Write a class that is built on `Shop`, overrides these, writes a line, and calls the old one. `day` takes the class as its third argument.

</details>

<details class="check" markdown="1">
<summary>A hint for 2</summary>

Which key does the second card get? The bank remembers its answer for each key. And after that: the helper has asked about the first card, and the "no" is still on its way. Meanwhile, the customer is already paying with the second one. What does your program do when the old "no" arrives?

</details>

<details class="check" markdown="1">
<summary>A hint for 3</summary>

A list of numbers is enough for the crowd, and one set for each gate. The number of the ticket divided by four leaves a rest, and that is the gate.

</details>

<details class="check" markdown="1">
<summary>Solution 1: a story</summary>

```python
# Goes below the program from "The design as a program".
class Diary(Shop):
    """The same shop. It writes down whatever changes, with the time."""

    def __init__(self, dice, without=""):
        super().__init__(dice, without)
        self.lines = []
        ask = self.bank.charge

        def ask_and_tell(order, key):
            before = self.bank.charged[order]
            answer = ask(order, key)
            taken = "money taken, " if self.bank.charged[order] > before else ""
            word = {True: "yes", False: "no", None: "answer lost"}[answer]
            self.tell(f"bank, {order}: {taken}{word}")
            return answer

        self.bank.charge = ask_and_tell

    def tell(self, text):
        self.lines.append(f"{self.now // 60:2}:{self.now % 60:02}  {text}")

    def hold(self, order, tickets, shown):
        taken = super().hold(order, tickets, shown)
        self.tell(f"{order}: {tickets} held" if taken else f"{order}: sold out")
        return taken

    def move(self, order, old, new):
        changed = super().move(order, old, new)
        self.tell(f"{order}: {old} -> {new}{'' if changed else '? too late'}")
        return changed


def tell_day(seed, without):
    shops = []

    def kind(dice, without):
        shops.append(Diary(dice, without))
        return shops[0]

    result = day(seed, without, kind)
    return shops[0].lines, result


if __name__ == "__main__":
    bad = [seed for seed in range(2000) if tell_day(seed, "paying")[1]]
    short = [seed for seed in bad if len(tell_day(seed, "paying")[0]) < 8]
    print(f"{len(bad)} bad days, {len(short)} with a short story. Day 681:")
    lines, result = tell_day(681, "paying")
    print("\n".join(lines))
    print("in the evening:", result)
```

```text
1374 bad days, 117 with a short story. Day 681:
 1:11  Ben: 3 held
15:35  Cleo: 2 held
15:36  Ben: held -> expired
15:41  bank, Ben: money taken, yes
16:43  bank, Cleo: money taken, yes
16:44  Ben: held -> paid? too late
16:45  Cleo: held -> paid
in the evening: paid, and no tickets
```

Look at two lines: at 15:36 Ben's tickets went back, and at 15:41 the bank took his money. In the line after that, `move` notices that something is wrong. But by then it is too late.

</details>

<details class="check" markdown="1">
<summary>Solution 2: another card</summary>

```python
# Goes below the program from "The design as a program".
class SecondCard(Shop):
    """After a refused card, there may be a second and a third one."""

    new_key = True  # each card gets a key of its own
    which = True  # an answer counts only for the card that was asked about

    def __init__(self, dice, without=""):
        super().__init__(dice, without)
        self.db.execute("ALTER TABLE orders ADD COLUMN card INTEGER DEFAULT 1")

    def card(self, order):
        find = "SELECT card FROM orders WHERE id = ?"
        return self.db.execute(find, (order,)).fetchone()[0]

    def key(self, order):
        return f"{order}, card {self.card(order)}" if self.new_key else order

    def customer(self, order, tickets):
        yield from super().customer(order, tickets)
        for _ in range(2):
            yield  # the customer takes another card
            yield from self.pay(order)  # does nothing if it isn't "held"

    def settle(self, order, key, answer):
        if self.which and key != self.key(order):
            return  # a late answer about a card that isn't used any more
        if answer is False and self.card(order) < 3:
            with self.db:
                if self.move(order, "paying", "held"):
                    more = "UPDATE orders SET card = card + 1 WHERE id = ?"
                    self.db.execute(more, (order,))
        else:
            yield from super().settle(order, key, answer)


def try_out(days=2000):
    shops = []

    def kind(dice, without):
        shops.append(SecondCard(dice, without))
        return shops[-1]

    bad = Counter(day(seed, "", kind) for seed in range(days))
    del bad[""]
    more = "SELECT count(*) FROM orders WHERE state = 'paid' AND card > 1"
    return sum(shop.db.execute(more).fetchone()[0] for shop in shops), bad


if __name__ == "__main__":
    print("own key  which card  helped  bad days")
    for new_key, which in ((False, True), (True, False), (True, True)):
        SecondCard.new_key, SecondCard.which = new_key, which
        helped, bad = try_out()
        print(f"{new_key!s:9}{which!s:12}{helped:6}{sum(bad.values()):10}")
```

```text
own key  which card  helped  bad days
False    True             0         0
True     False          259        27
True     True           279         0
```

**The first trap is the key.** If all three cards use the number of the order, the bank recognizes the key and repeats its old answer, the "no" to the first card. Nobody is hurt by it, but nobody is helped, either. So each card needs a key of its own.

**The second trap is an old answer.** The helper has asked about the first card, and its "no" is on its way. Meanwhile, the customer pays with the second one. Now the old "no" arrives, and the program believes that it is about the second card. The order goes back to "held", although the bank has taken the money. In half of the 27 bad days, somebody has paid and has no tickets, and in the other half, somebody has paid twice. So an answer counts only if it belongs to the card that is being paid with now. This is a version number, once more.

And there was a third trap. In the first version of this solution, `pay` read the key one line later, *after* the transaction in which the order becomes "paying". In between, the helper sometimes went on to the next card. That gave 21 bad days in 2,000. The key and the state belong together, so they are read in the same transaction. On paper, nobody had seen it.

</details>

<details class="check" markdown="1">
<summary>Solution 3: four gates</summary>

```python
# This one stands alone.
import random
from collections import Counter

GATES = 4


def gate_of(code):
    """It is printed on the ticket: gate 0, 1, 2 or 3."""
    return code % GATES


def festival(own_gate, seed=1):
    dice = random.Random(seed)
    crowd = list(range(1000))  # the numbers on the tickets
    for code in dice.sample(crowd, 30):
        crowd += [code] * dice.randint(1, 3)  # friends with a photo of it
    dice.shuffle(crowd)
    seen = [set() for _ in range(GATES)]  # a gate knows only its own visitors
    inside, sent_on = Counter(), 0
    for code in crowd:
        gate = dice.randrange(GATES)
        if own_gate and gate != gate_of(code):
            sent_on += 1
            gate = gate_of(code)
        if code not in seen[gate]:
            seen[gate].add(code)
            inside[code] += 1
    twice = sum(times - 1 for times in inside.values())
    return len(crowd), sum(inside.values()), twice, sent_on


if __name__ == "__main__":
    print("          came    in  with a copy  sent on")
    for own_gate in (False, True):
        came, entered, too_many, sent_on = festival(own_gate)
        name = "own gate" if own_gate else "any gate"
        print(f"{name} {came:5} {entered:5} {too_many:12} {sent_on:8}")
```

```text
          came    in  with a copy  sent on
any gate  1056  1033           33        0
own gate  1056  1000            0      803
```

33 people too many, or none. The gates have never spoken to each other in either case. It costs a walk, for three visitors out of four. In real life it's less, because people read what is on their ticket.

</details>

## Step 5: Burn each box

Your sheet has some more boxes now. Point at one after the other and say: this one is gone, now. Who notices? Who goes on? And from what is it made again?

{% include drill.html id="ds-de-burn" %}

So the database needs a copy in another building, and "paid" is said only when the copy has the order, too. Now there is a new box on the sheet. **Burn it as well.** If the copy is gone, or only the cable to it, then nobody can say "paid" any more, and the sale stands still. Before, one building could stop us. Now, each of the two can.

And there is a second question. The copy doesn't hear anything from the first building. Has it burnt down, or is only the cable cut? If the copy takes over in the second case, there are two databases that sell the same tickets.

You know the answer to both: [two buildings are not enough](/distributed-systems/consensus/raft-in-production/#two-buildings-are-not-enough). So take three. "Paid" is said when the first one and *one of the two others* have the order. Then any one of the three may burn, and the two that are left are a majority and can decide who goes on. It costs a millisecond or two for each write. The change takes between half a minute and two minutes, depending on what you rent, and during this time the board stands still.

You don't build this by yourself. Every large provider rents out databases that do it. But you have to know what you are asking for, and [the seven questions](/distributed-systems/frontier/state-of-the-field/) from *The Field in 2026* help with any brochure. Here, it is copies in *three zones* (that is what they call their buildings), and copying that is *synchronous*, which means before the answer. Otherwise [the last seconds are lost](/distributed-systems/replication/leader-follower/#step-2-when-do-you-tell-the-client-done), and these are exactly the ones in which people have paid.

**Now burn something that is not a box: the data.** Somebody wants to delete the test orders, and the command has the wrong date in it. Or the new version writes a wrong price into every order for ten minutes. All three buildings obey in the same second, and you have three copies of the mistake. Copies help against a fire. Against a wrong command only the past helps: [a backup, and the log since then](/distributed-systems/replication/leader-follower/#step-9-the-wrong-command-is-copied-too), kept in a fourth place that the password of the database can't delete. Two numbers go onto the sheet. *How much may be lost?* Of paid orders, nothing. So the log is saved all the time, and not only the backup at night. *How long does it take to put it back?* You know that number only if you have done it. Step 6 has a day for it.

And there is one more witness: the bank has a list of its payments. Compare it with your orders once an hour. It costs nothing, and it finds the mistakes that nobody has thought of.

## Step 6: See it, and change it

On March 1, you will sit in front of a screen. What is on it?

- **The rule that must add up.** Free, held, paying and paid tickets together make 20,000. The computer checks it every minute. If it's ever wrong, stop the board and look.
- **How old is the oldest one?** The oldest order that is "paying", and the oldest mail that isn't sent. One number each. If it grows, a helper is dead or somebody outside is slow.
- **How full is the narrow place?** Payments per second, and how many are waiting for the bank.
- **A switch.** One button that stops the board. It's the most important tool of the day, and it must work even if everything else is slow.

And before that day:

- **A rehearsal**, two weeks earlier. 150,000 little programs play the crowd, and another one plays a bank that is slow and sometimes silent. In the middle of it, somebody pulls the plug of the database. And afterwards, the backup of that day is put back onto an empty machine, with a watch running. What you haven't tried doesn't work.
- **Nothing new in the last week.** Whatever comes to your mind then goes onto a list for next year.

## Step 7: One page

In the end, there is one page. Not for the drawer. The festival reads it and says yes, your colleague reads it and finds the hole, and you read it next year.

> **Festival tickets, sale on March 1, 10:00**
>
> **Promises.** Never more than 20,000. Whoever has paid has tickets, and the other way around, once. Unpaid tickets come back after ten minutes. The mail comes, perhaps later.
>
> **Numbers.** 10,000 orders, 50 a second because of the bank, 10 MB. 150,000 people who wait.
>
> **Design.** A waiting room with a number and a board that goes up by 50 a second. Five web servers without a memory. One database with copies in two other buildings, and one of them has everything before we say "paid". A backup every night and the log since then, in a fourth place. It was put back in the rehearsal, and the time it took is written here. Orders are held, paying, paid, refused or expired. Three helpers: put back what is held for too long, ask the bank about open payments, send mails. Each ticket is good for one gate.
>
> **Ruled out.** *One transaction around the payment*: eight hours. *A queue in front of the database*: 150 writes a second, and people want to know at once. *Partitions*: 10 MB. *Scanners that talk to each other*: there is no network.
>
> **We accept.** The order of arrival isn't exact to the second. Whoever has three mail addresses can buy twelve tickets. If a scanner breaks, a copied ticket may get in. If the bank is down, nobody can buy.
>
> **We see it by** the sum of all tickets, the oldest open payment, and the oldest open mail.

The last two parts are the most valuable ones. *Ruled out* shows that you have thought about it, and it saves you the same discussion next year. *We accept* is what nobody likes to write. But these things are true in any case. It's only a question of whether the festival hears about them from you today, or from the newspaper in March.

{% include drill.html id="ds-de-box" %}

Now take out your sheet from the beginning. Which of your boxes are missing on this page? Can you say, for each of them, which promise breaks without it? If you can, put it back. If you can't, you have just saved a few weeks.

### A real one: November 15, 2022

On this day, the tickets for a tour of Taylor Swift went on sale in the United States. Ticketmaster had prepared for it. People had to sign up weeks before, and 3.5 million did. 1.5 million of them were invited, and the others were put on a waiting list. That is a waiting room, and a well-planned one.

Then those who weren't invited came as well, together with a great many programs that buy tickets automatically. The company counted [3.5 billion requests](https://www.nbcnews.com/pop-culture/pop-culture-news/ticketmaster-cancels-public-sale-taylor-swift-tour-citing-high-demand-rcna57758), four times as many as ever before. It slowed the sale down to keep its systems alive, and people waited for hours. Two million tickets were sold on that day. The sale for everybody else, planned for the end of the week, was called off.

They had planned for the people whom they had invited. So put a second question behind each of your numbers: **and if ten times as many come?** On your sheet, the answer is short. They all wait in front of the board, and the board is a small number in a cache. The line gets ten times longer, and the sale takes as long as before.

## Now you: scooters

> We rent out 3,000 scooters in our town. You open the app, look where one is, and tap on "unlock". You ride, you tap on "end", and you pay 20 cents for each minute.
>
> In every scooter, there is a small computer with a mobile network. But in garages and under bridges it has none. And there is this strange thing: some people say that a scooter has opened by itself, ten minutes after they had given up and gone to the bus. Then it was gone.

Do the seven steps on a sheet of paper. Take an hour. The boxes below follow the steps, and each one begins with a question. If you are stuck, open only the next one.

<details class="check" markdown="1">
<summary>Promises: which sentences must never be broken?</summary>

**Never:**

1. A scooter has only one rider at a time.
2. A scooter doesn't open if nobody is standing there who wants it.
3. Every ride has an end, and is paid once. Nobody pays for the time after they have locked it.

**May be late:** the place on the map, the bill. **May fail now and then:** the map shows a scooter that somebody has just taken. Or a scooter doesn't open, and the app says so.

Look at the second promise. It is the strange story from the letter. If you haven't put it into the hard basket, think about who pays for a scooter that has rolled away.

</details>

<details class="check" markdown="1">
<summary>Numbers: how many rides, how many messages?</summary>

Say that each scooter is used five times a day. That is 15,000 rides a day. Perhaps 2,000 of them fall into the busiest hour, and that is less than one a second.

Each scooter says every ten seconds where it is. That makes 300 messages a second, all day long. Is this much? No. Each one only overwrites one row, the place of this scooter. If one gets lost, the next one comes in ten seconds.

So one database is enough, and this isn't a problem of size at all. The difficult thing about this system is that a part of it stands under a bridge.

(If somebody wants to *keep* all places, it's 26 million rows a day. Ask what for. It is also a list of who was where, and in many countries you may not simply keep that.)

</details>

<details class="check" markdown="1">
<summary>The arrow to the scooter: why does it open ten minutes later?</summary>

**The story:** you tap on "unlock". The server sends "open" to the scooter. The scooter is in a garage and hears nothing. The network keeps the message for it. You give up and take the bus. Ten minutes later, somebody carries the scooter outside, it has a network again, and gets the message: open.

**The kind:** old news. The message was right when it was sent.

**The rung:** number the messages, and let the scooter check them. Each message to a scooter carries a number that goes up, and a time at which it runs out: "open, number 912, good until 12:00:20". The scooter ignores what has run out, and everything with a number that isn't higher than the last one. When the app gives up, the server sends "stay locked, number 913". If this one is faster than 912, then 912 is too old.

You need both. The number helps if messages overtake each other. The time helps if nothing else was sent. And why a time on the clock, and not "good for 20 seconds"? Because the scooter would begin to count when it *hears* the message, and that is ten minutes later. So this is one of the few cases in which you have to compare the clocks of two machines. The clock of the scooter has to be right to within a few seconds, and it can set it each time it has a network.

**Two at once:** two people want scooter 88. The lowest rung holds: `UPDATE scooter SET ride = 5512 WHERE id = 88 AND ride IS NULL`. Only then is the message sent.

**Half done:** the scooter doesn't answer. After 20 seconds, the app says: "This one doesn't hear us. You don't pay anything, please take another one." The server ends ride 5512, and scooter 88 is taken off the map until it is heard again.

But *no answer isn't a no*, here as well as with the bank. Perhaps the scooter has opened, and only its answer was lost. So when it is heard again, it first says how it is: "open since 12:00:14, for ride 5512". If it stands still, the server sends "lock, number 914". If it is moving, then somebody is riding, and ride 5512 goes on. The customer has seen that it is open, and pays from the moment at which it began to move.

</details>

<details class="check" markdown="1">
<summary>The end of the ride, under a bridge</summary>

You lock the scooter under a bridge, and there is no network. The server hears about it ten minutes later. What do you pay?

**Let the scooter decide.** It knows that it is locked, and it doesn't need anybody for that. It writes down "ride 5512, 1,204 seconds" and sends it as soon as it can, again and again, until it gets an answer. The number of the ride is the key, so twice does no harm.

**Seconds, and not times.** The scooter measures how *long* the ride was, with its [clock for durations](/distributed-systems/time/physical-clocks/#step-3-a-machine-has-two-clocks). If it sent "locked at 12:31:07" instead, the server would compare the clocks of two machines.

**The money.** At the beginning of the ride, ten euros are reserved on the card. Then there is something to take the money from. At the end, the ride is paid, with the number of the ride as the key. The states are "asked for", "riding", "over", "paid", and between "over" and "paid" a helper goes on if a server dies.

Notice which way it was decided. **Without a network, a ride can end, but none can begin.** For each action, ask which side is the harmless one when nobody can talk.

</details>

<details class="check" markdown="1">
<summary>Burn each box</summary>

- **A web server:** nobody notices, if it knows nothing that isn't in the database.
- **The server that talks to the scooters:** 3,000 scooters lose their line and all of them come back in the same second. So each one waits for a random time first. You know that from the [polite retry](/distributed-systems/foundations/retries-and-idempotency/#step-8-retry-politely).
- **The database:** one of the copies takes over. For a minute or so, nobody can begin a ride. All who are riding go on, and can lock their scooter.
- **The scooter:** its battery is empty in the middle of a ride. Now there is a ride without an end. A helper looks for rides whose scooter has been silent for 15 minutes, and ends them at the last sign of life. A person looks at them afterwards.
- **The mobile network of the whole town:** nobody can begin a ride. You accept that.

</details>

<details class="check" markdown="1">
<summary>See it, change it, and the page</summary>

**What must add up?** Each ride has one end and one payment. Each scooter is in one ride at most.

**How old is the oldest one?** The longest ride (is it really a ride?), the oldest unpaid one, the scooter that has been silent for the longest time.

**A number that shows you the story from the letter:** how many "open" messages were ignored because they came too late. If that is never more than zero, look at whether the check works at all.

**Ruled out:** *a lock in the middle*, a lease for each scooter: the row in the database is already the place where all of them pass. *Partitions by district*: one ride a second. *Asking the scooter first, and then writing the ride down*: then a scooter may be open, and nobody knows for whom.

**We accept:** the map is up to ten seconds old. Now and then, somebody walks to a scooter that is gone. Without a network, no ride begins.

</details>

## Now you: a system that is there already

An empty sheet is rare. Much more often, the system exists, and what you get is a page that somebody wrote before they left. The seven steps work backwards, too. Only the question turns around. Before, a part came onto the paper when you could say what breaks without it. Now every part is on the paper already, and you ask each of them to give its reason.

> **Parcel lockers, as built in 2023.** 400 stations in the city, with 60 doors each. A courier puts a parcel behind a door. The customer gets a code by SMS, types it in at the station, and the door opens. About 9,000 parcels a day.
>
> 1. Three web servers behind a balancer.
> 2. One PostgreSQL database, and a follower in a second building. The copying is asynchronous. If the follower hears nothing for 30 seconds, it takes over by itself.
> 3. A backup every night, into the same storage account as everything else.
> 4. Redis as a cache for "which doors are free". It is filled every five minutes, and the couriers' app reads it.
> 5. Kafka with 12 partitions, between the web servers and the service that sends the SMS.
> 6. Each station has a small computer and a mobile network. For every code that is typed in, it asks the server. Without a network it shows "please try again later".
> 7. A job at night that frees every door whose parcel has lain there for three days.
> 8. A dashboard with the processor and the memory of all machines.

Take 45 minutes and a sheet of paper, and answer three questions before you open anything.

1. **The numbers.** How many doors are there? How many parcels in a second, on average and in the busiest hour of December?
2. **For each of the eight parts: what breaks without it?** And what can break *because* of it?
3. **What does the page not say?** Write down the questions that you would ask before your first night on call.

<details class="check" markdown="1">
<summary>The numbers</summary>

400 × 60 = 24,000 doors. 9,000 parcels a day are one every ten seconds. Each parcel is a handful of writes: put in, SMS sent, taken out. Say that December brings three times as many, and that half of a day's parcels come in two hours. Then it is two parcels a second. The whole state, one row for each door and one for each parcel of a year, is a few gigabytes.

So this is a small system. One database does it without getting warm. Keep that in mind for every part that is there "because it has to be fast".

</details>

<details class="check" markdown="1">
<summary>Part by part: what breaks without it, and because of it?</summary>

1. **Three web servers.** Without them: one would do the work, and when it dies, nothing goes. So the reason is failure, and not the load. That holds, if the servers keep nothing in their own memory. Ask.
2. **The follower.** Without it: a fire takes everything since last night. That is a good reason. But look at how it is built. *Asynchronous:* the last seconds before a crash are lost. A courier has heard "door 17, done", and after the change the database says that door 17 is free. *It takes over by itself, with two buildings:* if only the cable is cut, both go on, and now there are two truths about every door. [Two buildings are not enough](/distributed-systems/consensus/raft-in-production/#two-buildings-are-not-enough).
3. **The backup.** Without it: a wrong command is in both buildings within a second, and nothing brings yesterday back. So it must be there. But it lies in the same account. Whoever deletes the account by mistake, or steals its password, deletes the backup as well. And the page doesn't say that anybody has ever put one back.
4. **The cache.** Without it: the app asks the database which of 60 doors are free. That is a small question, twice a second at most. *Nothing breaks without this part.* And because of it? Old news, up to five minutes old. A courier is sent to a door that was filled four minutes ago. Whether that is only a nuisance depends on one thing: does the *write* check, "only if it is still free", or does it believe the cache?
5. **Kafka.** Without it: a table of SMS that are still to be sent, and a helper that sends them. That is [an outbox](/distributed-systems/transactions/sagas/#at-work-an-outbox-and-a-power-cut-at-every-moment), in the database that is there anyway. For one SMS every ten seconds, *nothing breaks without this part* either. And because of it? The parcel is written to the database and the message to Kafka, and those two can't be in one transaction. If the server dies between them, a parcel lies behind a door and nobody gets a code. And somebody has to run Kafka, and to be woken up for it.
6. **The station asks the server.** Without the network, nobody gets a parcel, although the station, the door and the customer are all there. Does it have to be like this? Each door belongs to exactly one station. So the station could know the codes of its own 60 doors, open them by itself, and tell the server later. That is the same idea as the gates of the festival: one ticket, one gate. Then the truth about "taken out" lives in the station for a while, and the page has to say so.
7. **The job at night.** Without it: doors fill up with parcels that nobody fetches, and the stations get useless. So it is needed. But what does "frees" mean? If it only changes the row, the next courier opens a door and finds a parcel in it. Somebody has to take the parcel out first, and only then is the door free. And what if the job stops halfway, or runs twice?
8. **The dashboard.** A processor at 20% says nothing about a customer who stands in the rain. What must always add up? Free, full and broken doors make 24,000 at each station. How old is the oldest SMS that isn't sent? How many stations haven't called for ten minutes? None of that is on the screen.

Two parts have no reason: the cache and Kafka. Three have a reason and a hole: the follower, the backup, and the job. That is a usual result. Taking a part out of a running system is a change like any other, with [small steps and a way back](/distributed-systems/operations/changing-a-running-system/). So it isn't the first thing you do. The holes come first.

</details>

<details class="check" markdown="1">
<summary>What the page doesn't say</summary>

- **The promises.** They are nowhere. Write them yourself, and ask whether they are right: a door never has two parcels. A door only opens for the person whose parcel is in it. A parcel that is in a door can be fetched, or somebody is told. Each of the holes above breaks one of them.
- **"Ruled out" and "we accept".** Somebody chose asynchronous copying. Did they decide that the last seconds may be lost, or did nobody ask? Without these two parts, you can't tell a decision from an accident.
- **What a station does when it is alone**, for a minute and for a day. And what the server does with a station that hasn't called.
- **The clocks.** "Three days" by whose clock? And if a station's clock is wrong?
- **Changes.** How does a new version get onto 400 small computers, some of which are offline for a week? For that long, the server has to talk to [old and new stations](/distributed-systems/operations/changing-a-running-system/#pitfalls-at-work).
- **Who is woken up, and by what.** And what they may do by themselves: open a door from afar?
- **The past.** What has already gone wrong? Ask for the last five incidents. They tell you more than the page.

If you found four of these seven, and the two parts without a reason, you read a design the way an experienced colleague does.

</details>

## Two more, without help

Take an evening for each. Write the whole page: promises, numbers, design, what you have ruled out, what you accept. Then compare.

### The school kitchen

> In our town, 2,000 children in three schools order their lunch by eight in the morning. Then the kitchen prints a list and starts to cook. The parents put money into an account. The mayor has read about microservices, and wants a design that "will also work for 200 schools".

<details class="check" markdown="1">
<summary>What did we draw?</summary>

**Promises.** Whoever has ordered and paid gets a lunch. Nobody pays for something they haven't ordered. The list is ready at five past eight.

**Numbers.** 2,000 orders in the half hour before eight are about one a second. With 200 schools, there are 130,000 children, and that makes 74 a second. One database does that, too. So this is the answer for the mayor: the same system, unchanged.

**Design.** One program, one database, one evening for the drawing. The account and the orders are in the same database, so an order is one transaction: `UPDATE account SET money = money - 4 WHERE child = 88 AND money >= 4`, and one row for the order. Nothing can be half done. You need no saga, no queue and no outbox.

**Where is the trap?** At eight o'clock. One mother presses the button at 7:59:59, and the list is printed at 8:00:00. Is her child on it? *Two at once.* The rule is about many rows, so give all of them something to meet at. There is a row "Thursday, open". An order first looks at this row and locks it, in the same transaction. The program that makes the list first sets it to "closed", and then reads the orders. Now each order is either on the list, or it was refused and the mother knows it. And the clock that counts is the one of the server, not the one of her phone.

**The other trap:** the parents pay by card, and the bank gives no answer. This is the only arrow to the outside, and it is the only place where you need the state "paying" and a key.

**Burn it.** If the database burns at 7:50, the orders of the morning are gone. Then 2,000 children have no lunch. So it gets a copy. (If the copy burns, the kitchen goes on without it for a day. Nobody dies here, so two places are enough.) And if everything is down at eight? The kitchen cooks 2,000 times spaghetti. Really: agree on it beforehand, and write it down.

**Ruled out.** Microservices. Each cut through this system turns one transaction into a saga.

If your sheet was nearly empty, you have done it right. **A small design that you can defend is the best result this page can have.**

</details>

**Now attack this design with a program**, as we did with the festival. It is small enough for half an hour. One mother has two steps, "is it still open?" and "write the order". The kitchen has two as well. First it makes the list, and then it closes. Play them in every order in which these four steps can fall. How often does she read "you are in", and her child isn't on the list? Then put her two steps into one transaction, and let the kitchen close *before* it makes the list. (4 of 6, and then 0 of 3)

<details class="check" markdown="1">
<summary>A hint</summary>

Two generators, with a `yield` after each step. `itertools.combinations(range(4), 2)` gives you all ways to choose which two of the four turns are hers. A transaction is a step without a `yield` in the middle.

</details>

<details class="check" markdown="1">
<summary>Solution: one mother, one list</summary>

```python
# This one stands alone.
from itertools import combinations


def mother(day, in_one_step):
    """7:59:59. Is it still open? Then write the order."""
    was_open = day["open"]
    if not in_one_step:
        yield  # between looking and writing, the kitchen may go on
    if was_open:
        day["orders"] += 1
    day["told"] = "you are in" if was_open else "too late"
    yield


def kitchen(day, close_first):
    """8:00:00. Two steps, in this order or in the other one."""
    for step in ("close", "list") if close_first else ("list", "close"):
        if step == "close":
            day["open"] = False
        else:
            day["on the list"] = day["orders"]
        yield


def play(in_one_step, close_first):
    """Both together, in every order in which their steps can fall."""
    hers = 1 if in_one_step else 2
    all_of_them = list(combinations(range(hers + 2), hers))
    hungry = 0
    for her_turns in all_of_them:
        day = {"open": True, "orders": 0, "on the list": 0, "told": ""}
        she, they = mother(day, in_one_step), kitchen(day, close_first)
        for turn in range(hers + 2):
            next(she if turn in her_turns else they)
        hungry += day["told"] == "you are in" and not day["on the list"]
    return f"{hungry} of {len(all_of_them)}"


if __name__ == "__main__":
    print("a hungry child, although the mother reads \"you are in\"")
    for in_one_step in (False, True):
        for close_first in (False, True):
            order = "one transaction" if in_one_step else "look, then write"
            end = "close, then list" if close_first else "list, then close"
            print(f"{order:17} {end:17} {play(in_one_step, close_first)}")
```

```text
a hungry child, although the mother reads "you are in"
look, then write  list, then close  4 of 6
look, then write  close, then list  1 of 6
one transaction   list, then close  1 of 3
one transaction   close, then list  0 of 3
```

Look at the two lines in the middle. Each half of the repair makes it rarer, and only both together make it impossible. If you had tried it by hand on a Thursday, you would have seen "1 of 6" as "it works now".

Do this for every design of your own. You don't need the whole system. Take the *one* place where two meet, and play it in every order.

</details>

### A goal, and two million phones

> Two million people have our football app on their phones. When a goal is scored, all of them should know it within three seconds. A reporter sits in the stadium and presses a button. Now and then, a goal is taken back.

<details class="check" markdown="1">
<summary>What did we draw?</summary>

**Promises.** Nobody sees a newer result first and then an older one. Most phones know it within three seconds, and it's no disaster if some don't. The result that stays is right.

**Numbers.** There is one writer, and he writes a few times in an hour. There are two million readers, and all of them want it in the same three seconds. It is a system with nearly no writing and one enormous moment of handing out. If each message has 200 bytes, one goal makes 400 MB, and in three seconds that is 1 gigabit a second. That is much for one machine and little for forty. And each phone needs an open line. If one server holds 50,000 of them, there are 40 servers.

**Design.** The reporter's message is written into one place, a [log](/distributed-systems/scaling/the-log/) with the events of each match. All 40 servers read this log, and each passes on what it reads to its 50,000 phones. So the server with the log has only 40 readers, and not two million. If there were 200 million phones, you would put one more level in between.

**Old news.** A phone was in a tunnel. It gets "2:1", and after that, late, "the goal didn't count". Or in the other order! So don't send what has *changed*. Send how things *are*: "match 17, message 41: 1:1, minute 63". The phone keeps the highest number and forgets everything below it. If message 40 gets lost, 41 heals it. And after the tunnel, the phone asks: "Is there anything newer than 40?"

**Too much.** What did you forget? After each goal, half a million people take out their phones and open the app within ten seconds. They all want the same page. That's the real peak, and not the messages. The page comes out of a cache that keeps it for one second.

**Burn it.** One of the 40 servers dies. 50,000 phones lose their line, and all of them come back at once. So each phone waits for a random time of up to ten seconds, and then tries another server. The reporter has no network: a second person watches the match on television and has the same button. *Two at once* then, and both would add a goal. So the button doesn't say "one more goal". It says "it is 2:1 now", and only if nothing has changed since this person looked last.

**Ruled out.** *Phones that ask every three seconds:* two million divided by three makes 670,000 questions a second, all day, for a goal that comes every half hour. *A message for each phone in a queue:* two million writes for each goal, for something that is worthless ten seconds later. *A transaction, or a majority:* nobody decides anything with it.

</details>

## To take along

For the next empty sheet:

1. **Promises.** What must never happen, what may be late, what may fail? And does it have to be like this at all?
2. **Numbers.** How many, how often, how big? Where is the narrow place? And if ten times as many come?
3. **The simplest thing.** One program, one database.
4. **Arrows.** Two at once, half done, old news, too much? Take the lowest rung that holds.
5. **Boxes.** This one is gone. Who goes on, and from what is it made again? And the data: a wrong command has reached every copy. From what do you get yesterday back, how much is lost, and how long does it take?
6. **Seeing and changing.** What must always add up? How old is the oldest one? Where is the switch?
7. **One page**, with "ruled out" and "we accept".

And in between: write it down as a small program, leave out each part once, and look what breaks.

And for a sheet that isn't empty: let each part give its reason, look for what the page doesn't say, and repair the holes before you take anything out.

A design is only as good as the day on which it fails. The next page is about that day: [When It Breaks](/distributed-systems/putting-it-together/when-it-breaks/).
