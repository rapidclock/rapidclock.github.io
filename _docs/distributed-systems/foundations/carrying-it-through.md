---
title: Carrying It Through
description: "A repair that works on an empty table is a third of the job. Three looks take it into a system that is already running: what is here already, how do I get there, and what happens to it at work. One repair goes all the way, and then you do it, on five cases with less and less help."
kind: list
level: Beginner
time: 150 min
prereqs:
  - /distributed-systems/concurrency/threads-and-races/
  - /distributed-systems/foundations/retries-and-idempotency/
next:
  - /distributed-systems/time/physical-clocks/
---

On the [last page](/distributed-systems/foundations/retries-and-idempotency/) you built a repair: a key that is saved together with the work. You tried it on a table that the program had made two lines earlier. It had one customer and no past.

At work there is no such table. The shop has been open for two years. Three servers run the old program at this moment, and people are ordering. Some of the damage has happened already. And on 60,000 phones there is an app that you can't change today.

So a repair that works on an empty table is about a third of the job. This page is about the other two thirds, and it gives you a way to find them. You look in three directions:

1. **What is here already?** The damage that has been done, and everything that you can't change.
2. **How do I get there?** The steps, in an order in which the shop works after each one, and the way back from each.
3. **What happens to it at work?** You attack your own repair, you say what it leans on, and you do one sum.

Every page after this one hands you a repair for one kind of trouble. From now on, you will carry each of them through in this way, and each later stage has [a case for it](#where-it-goes-on). That is why this page comes so early.

First, you watch one repair go all the way. Then it's your turn, with five cases and less and less help. Write your answers down before you open a box. An answer that you have only read feels like your own, and it isn't.

<p class="drill-score"></p>

## The repair, on an empty table

It is the parcel shop from the last page. The app sends an order: the number of the basket, and what is in it. If no answer comes within three seconds, the app sends the same order again. The shop's database gives every basket its number when the customer opens it, so no two baskets ever have the same one.

Nobody has built a key. So once in a while, a customer gets two lamps. Your boss wants that to stop. You know the repair, and you write it down in an hour:

- a **rule** in the database, one parcel for each basket (`RULE`). A unique index is the promise that `PRIMARY KEY` made on the last page, for a column of your choice: the database refuses a second row with the same value,
- a **new server**, `order_v2`. If the rule refuses a parcel, the basket has one already, and the customer gets that one as the answer.

```python
import os
import random
import sqlite3
import tempfile

ADD = "INSERT INTO parcel (basket, item) VALUES (?, ?)"
RULE = "CREATE UNIQUE INDEX one_parcel ON parcel (basket)"


def order_v1(db: sqlite3.Connection, basket: int, item: str) -> str:
    """The server as it runs today. It knows nothing about repeats."""
    with db:  # one transaction
        number = db.execute(ADD, (basket, item)).lastrowid
    return f"parcel {number}"


def order_v2(db: sqlite3.Connection, basket: int, item: str) -> str:
    """The new server. A repeat gets the parcel that is there already."""
    try:
        with db:
            number = db.execute(ADD, (basket, item)).lastrowid
    except sqlite3.IntegrityError:  # the rule says: this basket has one
        [(number,)] = db.execute(
            "SELECT min(number) FROM parcel WHERE basket = ?", (basket,))
    return f"parcel {number}"


def customer(server, db: sqlite3.Connection, basket: int) -> str:
    """Orders a rug. The answer gets lost, so the app asks again."""
    answers = []
    for _ in range(2):
        try:
            answers.append(server(db, basket, "rug"))
        except sqlite3.Error:
            answers.append("error 500")
    return ", then ".join(answers)


def new_shop(baskets: int = 0) -> str:
    """The file of a shop after so many baskets. 1 answer in 100 got lost."""
    file = os.path.join(tempfile.mkdtemp(), "shop.db")
    db, rng = sqlite3.connect(file), random.Random(7)
    with db:
        db.execute("CREATE TABLE parcel"
                   " (number INTEGER PRIMARY KEY, basket INTEGER, item TEXT)")
        for basket in range(1, baskets + 1):
            item = rng.choice(["lamp", "chair", "kettle", "rug", "clock"])
            db.execute(ADD, (basket, item))
            while rng.random() < 0.01:  # no answer, so the app asked again
                db.execute(ADD, (basket, item))
    db.close()
    return file


if __name__ == "__main__":
    db = sqlite3.connect(new_shop())
    print("old server:", customer(order_v1, db, basket=1))
    db = sqlite3.connect(new_shop())
    db.execute(RULE)
    print("new server:", customer(order_v2, db, basket=1))
```

```text
old server: parcel 1, then parcel 2
new server: parcel 1, then parcel 1
```

It works. (`new_shop` can also fill the table. Leave that for a minute. And `[(number,)] = ...` takes the one value out of the one row that comes back.)

When we first wrote the last lines, both servers used the same shop. The program stopped with an error. The rule was refused, because the old server had made a double two lines before. Even a table that is one second old has a past. The real one has two years of it.

## First look: what is here already?

### What is already wrong?

`new_shop(200_000)` leaves behind what two years have left behind: 200,000 baskets. One answer in a hundred got lost on the way to the phone, and the app asked again.

```python
# Goes below the program from "The repair, on an empty table".
TOO_MANY = """SELECT basket, count(*) FROM parcel
              GROUP BY basket HAVING count(*) > 1"""

if __name__ == "__main__":
    db = sqlite3.connect(new_shop(200_000))
    [(parcels,)] = db.execute("SELECT count(*) FROM parcel")
    wrong = db.execute(TOO_MANY).fetchall()
    print(f"{parcels:,} parcels for 200,000 baskets.")
    print(f"{len(wrong):,} baskets have more than one parcel.")
    print(f"{parcels - 200_000:,} parcels are too many.")
    try:
        db.execute(RULE)
    except sqlite3.IntegrityError as error:
        print("The rule is refused:", error)
```

```text
202,057 parcels for 200,000 baskets.
2,042 baskets have more than one parcel.
2,057 parcels are too many.
The rule is refused: UNIQUE constraint failed: parcel.basket
```

Read `TOO_MANY` slowly once, because you will write this kind of question yourself in the cases below. `GROUP BY basket` puts the rows into heaps, one heap for each basket. `count(*)` counts each heap. `HAVING count(*) > 1` shows only the heaps with more than one row. (`WHERE` chooses rows before the heaps are made. `HAVING` chooses heaps afterwards.) For another table, only the names change: "two tickets for the same seat on the same trip" is `GROUP BY trip, seat HAVING count(*) > 1`.

A few baskets got three parcels, so the last two numbers differ. And the damage of two years stands in the way of the repair. No database builds a unique index while the table breaks it. So the old damage comes first, and it brings three questions. Ask them every time.

**How do I find all of it?** With one question to the database, here `TOO_MANY`. Keep it, because you need it three times. Today it counts the damage. After the repair, it proves that the repair works. And from then on it runs every night, and somebody is told if it ever finds a row again.

**How do I repair it so that the records stay true?** It is tempting to delete the 2,057 rows that are too many. But these parcels *were sent*. The lamps stand in people's homes, they are missing on the shelf, and the post was paid for them. A table that says otherwise is wrong in a new way, and the next person who counts the stock will find out. So you **mark and don't delete**. A new column, `repeat_of`, says: "this parcel is a repeat of parcel 4711." And the rule changes with it: one parcel for each basket *among those that are not marked*. So does the question. From the day of the repair, `TOO_MANY` asks with `WHERE repeat_of IS NULL` in front of the `GROUP BY`. Without that, it would find the same 2,042 baskets again, on that day and every night after it.

**Who else has a copy of the mistake?** Follow the wrong rows to the places where they went. Accounting has counted 2,057 sales that never were. The warehouse wonders where its lamps are. Customer service has answered the complaints one by one, and has no idea how many there are. None of them reads your table. So the list of the marked rows is a part of the repair, and so is sending it.

### What can't I change?

Go through everything that the repair touches, and ask of each thing: can I change this today?

| What | Today? | So |
| --- | --- | --- |
| the three servers | yes, one after the other | the second look |
| the app on 60,000 phones | no. A new one takes weeks, and some people never load it | the repair has to work with what the old app sends |
| the 202,057 rows | no. They are facts | mark, don't delete |
| orders that are on their way right now | no | a repeat can arrive after the change for an order from before it |
| the tool of customer service, which writes parcels for orders by phone | not by you | the third look |

This shop is lucky twice. The old app sends the basket number already, and that is all the key you need. (Case 3 below isn't so lucky.) And the rule looks at the parcels themselves. Think of the repair as the last page built it, with a new table for the keys. On the day of the change, that table is empty. It knows nothing about the order from ten seconds ago. So the repeat of that order goes through, and the repair makes a double on its first day. **A new table that has to know the past must be filled from the past, before anybody trusts it.**

A new column has the same trap, and it is easier to miss. Say a job should send each invoice once, and from tomorrow it looks at a new column `sent_at`: empty means "not sent yet". On the day of the change, the column is empty in *every* row, also in the invoices from six years ago. The first run would write to everybody who ever got one. The test didn't show it, because the test had only fresh invoices. Three things belong to such a change:

- **Fill the old rows before the new reader runs, and with something that is true.** Don't write today's time, as if they had been sent now. Write a mark such as "before the change", or use a second column. Leave empty what really is open: today's invoices, which are to go out tomorrow. Then count the empty rows. It must be about a day's worth.
- **Give the job a limit that knows what is normal.** It counts first. If it would send more than 500 where 350 are usual, it sends nothing and calls a person. A mistake in the first point then costs a phone call, and not 61,000 messages.
- **Say what going back means.** If the old job sends "all invoices of yesterday", starting it again at 08:30 writes a second time to everybody whom the new job has reached. So the way back on that morning is to let the new job finish, or to send the rest by hand, and to start the old one only on the next day.

## Second look: how do I get there?

Three things have to happen: the column with its marks, the rule, and the new server on three machines. The shop stays open all the time. So there are states in between, and customers order in every one of them.

**Write down each state in between. For each one, ask: what does a customer see whose answer got lost?** Here the program asks for you.

```python
# Goes below the program from "The repair, on an empty table".
COLUMN = "ALTER TABLE parcel ADD COLUMN repeat_of INTEGER"
MARK = """UPDATE parcel SET repeat_of = first.number
          FROM (SELECT basket, min(number) AS number
                FROM parcel GROUP BY basket) AS first
          WHERE parcel.basket = first.basket
            AND parcel.number > first.number"""
RULE_2 = RULE + " WHERE repeat_of IS NULL"


def switch_on(db: sqlite3.Connection, one_go: bool) -> str:
    try:
        with db:
            db.execute(MARK)
            if not one_go:  # a day goes by, and one more answer gets lost
                db.commit()
                customer(order_v2, db, basket=300_001)
            db.execute(RULE_2)
        return "the rule is on"
    except sqlite3.IntegrityError:
        return "refused again"


if __name__ == "__main__":
    db = sqlite3.connect(new_shop(200_000))
    db.execute(COLUMN)
    print("new server, no rule yet:  ", customer(order_v2, db, 300_000))
    print("mark today, rule tomorrow:", switch_on(db, one_go=False))
    print("mark and rule in one go:  ", switch_on(db, one_go=True))
    [(marked,)] = db.execute("SELECT count(repeat_of) FROM parcel")
    print(f"   {marked:,} parcels are marked as repeats, and none is deleted")
    print("new server, with the rule:", customer(order_v2, db, 300_002))
    print("old server, with the rule:", customer(order_v1, db, 300_003))
```

```text
new server, no rule yet:   parcel 202058, then parcel 202059
mark today, rule tomorrow: refused again
mark and rule in one go:   the rule is on
   2,059 parcels are marked as repeats, and none is deleted
new server, with the rule: parcel 202062, then parcel 202062
old server, with the rule: parcel 202063, then error 500
```

Three names are new. `MARK` finds the first parcel of each basket, and writes its number into every later parcel of the same basket. Read it from the inside out. The part in brackets is a question of its own: for each basket, the smallest parcel number. `AS first` gives that list a name. The `UPDATE` then goes through the parcels, looks up the line of `first` with the same basket, and changes only the parcels whose number is higher than the first one. `RULE_2` is the rule with `WHERE repeat_of IS NULL` behind it, so it only counts the parcels that are not marked. And `switch_on` marks and switches the rule on. With `one_go=False` it saves the marks first, lets one customer through, and only then tries the rule.

Read the output line by line, because each line decides something.

**The first line.** A new server without the rule makes a double. That is as bad as today, and no worse. So the new servers may come before the rule.

**The last line.** An old server with the rule sends the parcel, and then answers the repeat with an error. The customer reads "Your order has failed" for a lamp that is on its way. Some of them order again, with a new basket. That is a double of a new kind, and no rule can see it. So the rule must never be on while an old server runs.

Both lines together give the order: **first, everybody learns to live with the new rule. Then the rule is switched on.** You will meet this order again and again, far away from parcels. The page on [changing a running system](/distributed-systems/operations/changing-a-running-system/) is all about it.

**The lines in the middle.** "Mark today, rule tomorrow" is refused. Between the two, one more answer got lost, and the new server made one more double, because it runs without the rule. So marking and switching on happen **in one go**, in one transaction, with nobody writing in between. SQLite lets only one writer in at a time, so there a transaction is enough. PostgreSQL lets the others go on writing, so there the transaction begins with `LOCK TABLE parcel IN SHARE ROW EXCLUSIVE MODE`. We tried both ways with PostgreSQL 16 and the same 202,000 rows. Without the lock, a parcel from another server came in between, and the answer was `could not create unique index "one_parcel"`, with `Key (basket)=(7) is duplicated`. With the lock, the other server waited for 0.3 seconds and nothing else happened.

Now the plan fits into a table. The third column is the question from above.

| Step | Running after it | A lost answer makes | The way back |
| --- | --- | --- | --- |
| 1. add the empty column `repeat_of` | old servers, no rule | a double, as today | none needed. An empty column hurts nobody who names the columns when writing, as `ADD` does. (Look at the tool of customer service) |
| 2. the new server, on one machine after the other | old and new, then only new, no rule | a double, as today | put the old server back |
| 3. mark and rule, in one go | new servers, rule | the same parcel | drop the rule. The marks can stay |
| 4. the list goes to accounting, and letters go to customers | the same | the same parcel | none |

### And the way back?

Each step needs one, and you write it down *before* you take the step. In the middle of the night, with a shop that doesn't answer, nobody thinks well. Two things in the last column are easy to miss.

**The way back has an order, too, and it is the other way around.** Say the new server makes trouble after step 3. You can't just put the old one back. An old server with the rule is the one state that hurts customers. First the rule goes, then the old server comes.

**One step has no way back.** A letter can't be taken out of a mailbox. Such steps go last, and they wait until everything before them has held for a week. And before the list of 2,059 goes out, somebody looks at ten of its rows by hand.

## Third look: what happens to it at work?

The repair is in. Now it has to live there for years, and on bad days, too.

### Attack it

Give it ten minutes, and try to break it in four ways. You know all four from the pages before this one.

1. **Pull the plug** after each line. If the power fails between the parcel and the answer, the app asks again and gets the same parcel. If it fails in the middle of step 3, the marks and the rule are in one transaction, so both are there or none of them is.
2. **Do it twice,** and also *much later*. The phone was in a tunnel, the app kept the order, and it sends it again after three weeks. The parcel's row is still there, so the answer is the same. A separate table of keys that somebody empties every night would have sent a second lamp.
3. **Let two come at once,** on two servers. The program below does that. Its `Barrier` holds both servers back until both are ready, so that they really start together.
4. **Let one fall asleep.** A server takes the order and then stands still for a minute, because the machine is busy. The app asks again, and another server sends the parcel. Then the sleeper wakes up and writes. The rule refuses, and it reads the parcel that is there. This works because the database decides at the moment of writing. The server doesn't trust what it saw a minute ago.

```python
# Goes below the program from "The repair, on an empty table".
import threading

if __name__ == "__main__":
    file = new_shop()
    sqlite3.connect(file).execute(RULE)
    answers, start = [], threading.Barrier(2)

    def server() -> None:
        db = sqlite3.connect(file, timeout=10)
        start.wait()  # both go at the same moment
        answers.append(order_v2(db, basket=1, item="rug"))

    both = [threading.Thread(target=server) for _ in range(2)]
    for thread in both:
        thread.start()
    for thread in both:
        thread.join()
    [(parcels,)] = sqlite3.connect(file).execute("SELECT count(*) FROM parcel")
    print(f"two servers at once: {answers}, parcels: {parcels}")
```

```text
two servers at once: ['parcel 1', 'parcel 1'], parcels: 1
```

**Break it on purpose.** A test that can't fail proves nothing. Take out the line `sqlite3.connect(file).execute(RULE)` and run it again. It prints `['parcel 1', 'parcel 2'], parcels: 2`. So the test can fail, and the rule is what saved the first run. (It doesn't show that the two really met. Without the rule, one order an hour after the other makes two parcels as well.)

### What does it lean on?

Every repair stands on something. Say out loud what it is, and ask if it will still be there on a bad day.

- **"Every parcel comes in through this door."** Does it? Customer service writes parcels with a tool of its own, for orders by phone, and those have no basket. A unique index lets through any number of rows whose basket is empty. SQLite and PostgreSQL both do that. So the tool goes on working, and its parcels have no protection. A colleague who clicks twice sends two lamps. Tell them, and give orders by phone a basket, too. Until then, the question of every night needs `AND basket IS NOT NULL`. `GROUP BY` puts all the empty baskets into one heap, and that would ring every night.
- **"A basket number is never used twice."** Here it comes from the shop's own database, so that holds. If the app made the number up, it would not hold, and Case 3 shows what happens then.
- **"There is one database."** The rule lives in one place, and all three servers ask there. A list in each server's own memory would only see the repeats that happen to come back to the same server, which is one in three. On the day when the shop spreads this table over several databases, the rule needs a new home. The page on [partitioning](/distributed-systems/scaling/partitioning/) comes back to this.

### Which number decides?

Do a sum before you build. Two of them change what you do here.

**What does the trouble cost, and what does a mistake of mine cost?** There were 2,057 parcels too many in 104 weeks, which is 20 a week. A lamp with its postage is about 9 euros, so the trouble costs 180 euros a week. And one hour in which the shop takes no orders? 200,000 baskets in two years are 11 an hour. At 35 euros each, that hour costs 400 euros. At worst, one bad hour costs more than the repair saves in two weeks. (Most of those customers come back an hour later, so the real loss is smaller. Plan with the worst.) So this repair is worth one careful day, and it is not worth one risky night. That is the reason for four small steps and a way back from each.

**How long does the shop wait while the rule is switched on?** While the database makes the marks and builds the rule, nobody can write a parcel.

```python
# Goes below the program from "The repair, on an empty table".
import time

MARK = """UPDATE parcel SET repeat_of = first.number
          FROM (SELECT basket, min(number) AS number
                FROM parcel GROUP BY basket) AS first
          WHERE parcel.basket = first.basket
            AND parcel.number > first.number"""

if __name__ == "__main__":
    for baskets in (200_000, 2_000_000):
        db = sqlite3.connect(new_shop(baskets))
        db.execute("ALTER TABLE parcel ADD COLUMN repeat_of INTEGER")
        start = time.perf_counter()
        with db:  # all of step 3: mark and rule, in one go
            db.execute(MARK)
            db.execute(RULE + " WHERE repeat_of IS NULL")
        seconds = time.perf_counter() - start
        print(f"{baskets:9,} baskets: nobody can write for {seconds:.2f} s")
```

```text
  200,000 baskets: nobody can write for 0.21 s
2,000,000 baskets: nobody can write for 2.19 s
```

(Your times will differ a little.) Ten times the rows took a bit more than ten times as long. This shop waits for a fifth of a second, and nobody will notice. By the same sum, a shop a thousand times its size waits for four minutes, and it needs another plan. PostgreSQL has `CREATE UNIQUE INDEX CONCURRENTLY` for that. It lets the others write while it builds, but it can't run inside a transaction. Then "in one go" is gone. You mark and try, and if a new double has come in between, you drop the broken index that the try has left behind, and mark and try again. The sum has told you which plan you need, before you built the wrong one. Measure it on a copy of the real table. Don't guess.

## The three looks on one page

```text
WHAT IS HERE ALREADY?
  What is already wrong?   How do I find all of it?
                           How do I repair it, and the records
                           stay true?
                           Who else has a copy of the mistake?
  What can't I change?     programs out there, stored data, work
                           that is on its way, other people's tools

HOW DO I GET THERE?
  Which steps, and in      After each one: what does a customer see?
  which order?             First all can live with the new,
                           then it comes.
  How do I go back?        From each step, written down before.
                           Which step has no way back? It goes last.

WHAT HAPPENS TO IT AT WORK?
  Attack it.               Pull the plug. Do it twice, and much later.
                           Let two come at once. Let one fall asleep.
  What does it lean on?    "This works as long as ..."
                           Is that still so on a bad day?
  Which number decides?    What does the trouble cost? And a mistake?
                           How often, how big, how long?
```

Not every question has an answer in every case. In a small case, four of them are done in a minute. But you don't know which four before you have asked all of them.

## Now you

Five cases follow. Each one takes something away, and says at its beginning what is gone. Use a sheet of paper with the three looks on it, and write before you open a box.

### Case 1: The newsletter

**Still there:** the repair, the questions, and for each question a few answers to choose from.

> Every Friday at nine, a program sends the newsletter to 80,000 addresses. It hands them to a mail company, ten a second, so it runs for two hours and a quarter. Today it stopped with an error at 10:27, somewhere near address 52,000. Now it is 10:35, and they have called you. A colleague says: "Just start it again."

The repair is on the last page, under "send first, then note". A table `sent` holds the issue and the address. The program looks there before each mail, sends the mail, and writes the row. On an empty table, that is twenty lines. Now carry it through.

**What is already wrong?**

{% include drill.html id="ds-ct-list" %}

**What can't I change?**

{% include drill.html id="ds-ct-side" %}

**Which steps, and in which order?**

{% include drill.html id="ds-ct-steps" %}

**How do I go back?**

{% include drill.html id="ds-ct-back" %}

**Attack it.**

{% include drill.html id="ds-ct-twice" %}

**Which number decides?**

{% include drill.html id="ds-ct-sum" %}

One question is left, and no exercise asks it: **what does it lean on?** Say it in a sentence that begins with "This works as long as". Here is one: this works as long as the mail company's log is complete. Ask them if it is, before you fill your table from it.

### Case 2: The views

**Gone:** the answers to choose from. The repair and the questions are still there.

> A video site pays the people who make the videos: 2 euros for a thousand views. Three servers count a view like this: read the number, add one, write it back. A woman with a popular channel has counted with a tool of her own for a month. She says that the site shows 3% too few, and she is right. The site has two billion views a year. Its web servers keep a log with one line for each view, for 90 days. For the payments, the site also saves each video's total every midnight.

You know the cause from the page on [races](/distributed-systems/concurrency/threads-and-races/), and the repair, too: the database adds, in one statement. This program shows both. Here the servers do nothing but count, so they lose far more than 3%.

```python
# This one stands alone.
import os
import sqlite3
import tempfile
import threading

FILE = os.path.join(tempfile.mkdtemp(), "videos.db")


def connect() -> sqlite3.Connection:
    db = sqlite3.connect(FILE, timeout=30, isolation_level=None)
    db.execute("PRAGMA synchronous = OFF")  # a test: don't wait for the disk
    return db


def view_old(db: sqlite3.Connection) -> None:
    [(views,)] = db.execute("SELECT views FROM video WHERE id = 1")
    db.execute("UPDATE video SET views = ? WHERE id = 1", (views + 1,))


def view_new(db: sqlite3.Connection) -> None:
    db.execute("UPDATE video SET views = views + 1 WHERE id = 1")


def watch(view, servers: int = 4, each: int = 2_000) -> int:
    """Four servers count 2,000 views each. What does the table say?"""
    def server() -> None:
        db = connect()
        for _ in range(each):
            view(db)

    connect().execute("UPDATE video SET views = 0")
    threads = [threading.Thread(target=server) for _ in range(servers)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    [(views,)] = connect().execute("SELECT views FROM video WHERE id = 1")
    return views


if __name__ == "__main__":
    connect().execute("CREATE TABLE video (id INTEGER PRIMARY KEY, views)")
    connect().execute("INSERT INTO video VALUES (1, 0)")
    for view in (view_old, view_new):
        counted = watch(view)
        print(f"{view.__name__}: 8,000 views, {counted:,} counted,"
              f" {8_000 - counted:,} lost")
```

```text
view_old: 8,000 views, 2,032 counted, 5,968 lost
view_new: 8,000 views, 8,000 counted, 0 lost
```

(Your first line will differ a little.) The repair is one line. Now write down your answers to the seven questions, and then open the boxes.

<details class="check" markdown="1">
<summary>What is already wrong?</summary>

**Find all of it.** The log has a line for each view, so count the lines for each video and each day, and compare with what the counter gained on that day. This works for 90 days, and no further.

**Repair it, and the records stay true.** Here is a trap. The count from the log is yesterday's truth, and views keep coming while you work. If you *set* the counter to the number from the log, you delete today's views. So you **add what was missing**, and you don't set the total.

**Who else has a copy?** The payments. She was paid for 3% too few views, month after month. With others the share is different: a view gets lost only when two servers count the same video at the same moment. A bigger hit loses more, and a small channel almost nothing. So the log has to give you a number for each video. This is the copy that matters, and the last box does its sum.

And before the 90 days? Nothing is left that knows the truth. Say so. You can pay an estimate for that time, with the share that the same video has lost in the 90 days, and you call it an estimate.

</details>

<details class="check" markdown="1">
<summary>What can't I change?</summary>

- **The log before the 90 days.** It is gone, and no program brings it back.
- **The statements of the past months.** They were sent. A corrected one is a new paper, and the old one stays where it is.
- **Her tool, and those of others.** People will go on counting for themselves. That is good for you: it found the mistake.

</details>

<details class="check" markdown="1">
<summary>Which steps, and in which order? And how do I go back?</summary>

Write down the state in between. Two servers are old and one is new. The new one adds a view, and an old one writes its stale number over it. So the site loses views as before, and no more than before. The new server can come first, one machine after the other.

The old counts are repaired only when *no old server is running any more*, and only for days that are over. Otherwise the missing number is still growing while you add it, and an old server can write its stale number over your repair.

| Step | Way back |
| --- | --- |
| 1. the new server, on one machine after the other | the old server. It loses views again, and nothing breaks |
| 2. wait for the first midnight with only new servers | |
| 3. for each video and each day before that midnight: add what was missing, and write a note | each note says how much was added, so it can be taken off again |
| 4. pay the difference, and tell people | none. This goes last |

Step 3 has a trap of its own, and the third look finds it.

</details>

<details class="check" markdown="1">
<summary>Attack it</summary>

**Do it twice.** The servers are fine now. But *your repair job* is a program, too. Somebody starts it a second time, or it dies in the middle and is started again. Then it adds the missing views twice. So the job needs what the last page built: a note, written in the same transaction as the work.

```python
# This one stands alone.
import sqlite3


def midnight_and_after() -> sqlite3.Connection:
    """At midnight the log said 1,000 and the counter 970. Then 5 more came."""
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE video (id INTEGER PRIMARY KEY, views INTEGER)")
    db.execute("CREATE TABLE repaired (video INTEGER, day TEXT,"
               " added INTEGER, PRIMARY KEY (video, day))")
    db.execute("INSERT INTO video VALUES (1, 970 + 5)")
    return db


def set_it(db: sqlite3.Connection) -> None:
    db.execute("UPDATE video SET views = 1000 WHERE id = 1")


def add_it(db: sqlite3.Connection) -> None:
    db.execute("UPDATE video SET views = views + 30 WHERE id = 1")


def add_with_a_note(db: sqlite3.Connection) -> None:
    try:
        with db:  # the note and the 30 views, or neither
            db.execute("INSERT INTO repaired VALUES (1, 'March 31', 30)")
            db.execute("UPDATE video SET views = views + 30 WHERE id = 1")
    except sqlite3.IntegrityError:
        pass  # this day has been repaired already


if __name__ == "__main__":
    print("the truth is 1,005 views      once   twice")
    for repair in (set_it, add_it, add_with_a_note):
        counts = []
        for times in (1, 2):
            db = midnight_and_after()
            for _ in range(times):
                repair(db)
            counts.append(db.execute("SELECT views FROM video").fetchone()[0])
        print(f"{repair.__name__:28}{counts[0]:6,}{counts[1]:8,}")
```

```text
the truth is 1,005 views      once   twice
set_it                       1,000   1,000
add_it                       1,005   1,035
add_with_a_note              1,005   1,005
```

The first row is the trap from the first box: five views of today are gone. The second row is right once, and wrong the second time. Only the third row can be run as often as anybody likes. And the table of notes is the list that accounting needs.

**Pull the plug.** Between showing the video and counting it, a server can die. Then either a view is shown and not counted, or counted and not shown, depending on which comes first. Choose "count after it has started to play", and write the reason down.

**Let two come at once.** That was the mistake. Now the database adds, and it does one after the other.

</details>

<details class="check" markdown="1">
<summary>What does it lean on?</summary>

**"The log is the truth."** Is it? A web server's disk may have died in February, and then a day of its lines is missing. The counter can lose views, but it never invents any. So if the log shows *fewer* views than the counter for some day, the log has a hole there. **Never correct downward.** Skip that day, and put it on a list.

**"One row can take all the views of one video."** Every view of a video goes to the same row, and the database lets them in one at a time. The last box asks if that is fast enough.

</details>

<details class="check" markdown="1">
<summary>Which number decides?</summary>

**The money.** If every video lost as much as hers, 3% of two billion views would be 60 million views a year. At 2 euros a thousand, the site would owe 120,000 euros for each year. (Bigger hits lost more, and small channels almost nothing. The log has the real number.) That is no longer a small bug. It decides who has to be told (the boss, today), and how careful step 4 must be.

**The one row.** On our machine, one row took 2,100 additions a second when every write waited for the disk, and 45,000 when it didn't. A big hit gets 3,000 views a second. So with safe writes, it doesn't fit. Then each server counts the views of a video in its memory, and adds the sum once a second, in one statement. If a server dies, it loses the views of one second, which is 1,000 views here, or 2 euros. That is a price one can decide to pay. Without the sum, you would not have known that there is anything to decide.

</details>

### Case 3: A plan from a colleague

**Gone:** the questions. You get a plan that somebody else is sure about, and the three looks.

> An app brings food. Once in a while a customer gets the same meal twice, for the reason that you know: the answer got lost, and the app asked again. The app counts the orders of each customer, 1, 2, 3, and sends that number along. A colleague has written a plan and wants your yes before lunch:
>
> 1. Today at noon: a rule in the database, one meal for each pair of customer and counter.
> 2. Tomorrow: the new server, which answers a repeat with the meal that is there.
> 3. Next week: delete the old doubles.
> 4. If anything goes wrong, we put the old server back.

Read it with the three looks. Then sort what you have found.

{% include drill.html id="ds-ct-plan" %}

<details class="check" markdown="1">
<summary>The one that no test will find</summary>

Five of the six are easy to see for somebody who has watched the parcel shop. The counter is different. The plan can pass every test, go live, work for months, and then this happens:

```python
# This one stands alone.
import sqlite3

ADD = "INSERT INTO meal (customer, counter, dish, minute) VALUES (?, ?, ?, ?)"


def kitchen(rule: bool) -> sqlite3.Connection:
    db = sqlite3.connect(":memory:", isolation_level=None)
    db.execute("CREATE TABLE meal (number INTEGER PRIMARY KEY, customer TEXT,"
               " counter INTEGER, dish TEXT, minute INTEGER)")
    if rule:
        db.execute("CREATE UNIQUE INDEX once ON meal (customer, counter)")
    return db


def order_plan(db, customer, counter, dish, minute) -> str:
    """The plan: one meal for each customer and counter."""
    try:
        number = db.execute(ADD, (customer, counter, dish, minute)).lastrowid
    except sqlite3.IntegrityError:
        number, dish = db.execute(
            "SELECT number, dish FROM meal WHERE customer = ? AND counter = ?",
            (customer, counter)).fetchone()
    return f"meal {number}, {dish}"


def order_window(db, customer, counter, dish, minute) -> str:
    """A repeat is the same order within ten minutes."""
    db.execute("BEGIN IMMEDIATE")  # from here on, nobody else writes
    row = db.execute(
        "SELECT number FROM meal WHERE customer = ? AND counter = ?"
        " AND dish = ? AND minute > ?",
        (customer, counter, dish, minute - 10)).fetchone()
    if row is None:
        row = [db.execute(ADD, (customer, counter, dish, minute)).lastrowid]
    db.execute("COMMIT")
    return f"meal {row[0]}, {dish}"


if __name__ == "__main__":
    for server, rule in ((order_plan, True), (order_window, False)):
        db = kitchen(rule)
        print(server.__name__)
        print("   January:     ", server(db, "anna", 1, "pizza", 0))
        print("   asked again: ", server(db, "anna", 1, "pizza", 1))
        # Anna gets a new phone, and the app starts to count at 1 again.
        print("   March:       ", server(db, "anna", 1, "sushi", 90_000))
        [(meals,)] = db.execute("SELECT count(*) FROM meal")
        print("   meals cooked:", meals)
```

```text
order_plan
   January:      meal 1, pizza
   asked again:  meal 1, pizza
   March:        meal 1, pizza
   meals cooked: 1
order_window
   January:      meal 1, pizza
   asked again:  meal 1, pizza
   March:        meal 2, sushi
   meals cooked: 2
```

In March, Anna has a new phone. The app counts from 1 again, and she orders sushi. The rule takes it for a repeat of the pizza from January. Her app shows "your order is on its way", and nobody cooks anything. No error is written anywhere.

The rule leaned on a sentence that nobody had said out loud: "a customer never uses a counter twice." The one who makes the number is a program on a phone, and you don't control it.

**And now? The old apps can't be changed.** This is the hard kind of "what can't I change", and it has an answer in four parts.

1. **Use everything that they send already.** A real repeat has the same customer, the same counter, the same dish, and it comes within seconds. A reused counter comes months later, or with another dish. `order_window` looks for the same order in the last ten minutes. Looking and writing happen under one lock, so that two servers can't both look first. In SQLite that is `BEGIN IMMEDIATE`. In PostgreSQL, lock the customer's row with `SELECT ... FOR UPDATE`.
2. **Name the mistake that is left.** The phone may have been in a tunnel, and the app asks again after more than ten minutes. Then the meal is cooked twice, as before. That is rare, and it is far better than a meal that never comes. (Somebody who really wants the same pizza twice gets it twice, because the app sends the next number.) You have not removed the error. You have chosen it.
3. **Put a real key into the next version of the app,** a long random number for each order. From then on, new apps are exact.
4. **Count the old apps, and set a date.** Each week, the servers count how many orders still come without a key. When it is 1 in 100, the old apps get a message: "Please update." Without the count, the window stays for ever, and nobody knows why it is there.

</details>

### Case 4: Only the repair

**Gone:** the questions, and any sign of where to look. You get a repair that has been decided.

> The shop shows, for each basket, whether the things are in stock. For that it asks the supplier, and the answer usually takes 80 ms. Since Monday the supplier hangs now and then. When it does, *every* page of the shop hangs, also the ones that have nothing to do with baskets. Somebody has found that the shop waits for the supplier for up to 30 seconds. So it is decided: from tomorrow it waits for 300 ms at most, and then shows "We don't know yet. We'll write to you."
>
> The shop's server has 50 workers. A worker serves one page at a time. Basket pages come 20 a second.

One of the questions finds nothing here. One explains the whole trouble. Two find something that would have hurt. Which ones?

<details class="check" markdown="1">
<summary>A hint</summary>

Begin with a sum. Why did pages hang that never ask the supplier? How many workers are busy with basket pages while the supplier hangs, before the repair and after it?

</details>

<details class="check" markdown="1">
<summary>What the looks find</summary>

*Finds nothing:* what is already wrong. *Explains the trouble:* which number decides. *Would have hurt:* what it leans on, and the attack.

**What is already wrong** finds nothing. No stored row is wrong, and nothing has to be repaired. That is an answer, too, and you only have it because you asked.

**Which number decides** explains the whole trouble. Workers busy = pages a second × seconds for each page. With a supplier that hangs, that is 20 × 30 = 600 workers, and there are 50. After two and a half seconds, all of them wait for the supplier, and nobody is left for any other page. After the repair it is 20 × 0.3 = 6 workers. The program plays a small shop with 10 workers, so that it ends in a few seconds.

```python
# This one stands alone.
import time
from concurrent.futures import ThreadPoolExecutor


def one_second(limit: float, workers: int = 10) -> float:
    """20 basket pages and 20 other pages come in. The supplier hangs."""
    waited: list[float] = []

    def basket_page() -> None:
        time.sleep(limit)  # asks the supplier, and waits as long as it may

    def other_page(asked: float) -> None:
        waited.append(time.perf_counter() - asked)

    with ThreadPoolExecutor(workers) as pool:
        for _ in range(20):
            pool.submit(basket_page)
            pool.submit(other_page, time.perf_counter())
            time.sleep(0.05)
    return max(waited)


if __name__ == "__main__":
    for limit in (2.0, 0.03):
        worst = one_second(limit)
        print(f"limit {limit:4} s:"
              f" another page waits up to {worst:.1f} s for a worker")
```

```text
limit  2.0 s: another page waits up to 3.0 s for a worker
limit 0.03 s: another page waits up to 0.0 s for a worker
```

**What does it lean on?** On two things.

- *"The supplier answers within 300 ms on a good day."* Usually it takes 80 ms. But how many answers take longer than 300 ms when nothing is wrong? If it is 1 in 50, then every fiftieth basket shows "we don't know yet" for ever, in fine weather. Measure the supplier's times for one normal day, and choose the limit from that. The [last page](/distributed-systems/foundations/retries-and-idempotency/#step-7-pick-the-timeout-on-purpose) said why.
- *"We'll write to you."* Who writes? Nothing in the shop does that today. The repair has a second half: a list of the baskets that got no answer, and a program that asks again later and sends the mail. If nobody builds it, the page makes a promise that the shop doesn't keep.

**Attack it: do it twice.** After 300 ms without an answer, somebody will want to ask the supplier again at once. The question changes nothing, so asking twice is harmless. But a supplier that hangs then gets two or three times as many questions, at the worst moment. Ask again later, from the list.

**How do I get there, and back?** The limit is one number in the settings. Change it on one server first and watch that one for an hour: how many baskets show "we don't know yet"? The way back is the old number. Write down which number that was.

</details>

### Case 5: Only the message

**Gone:** everything. Nobody has chosen a repair. This is what work looks like.

> From the service desk of a bus company: "Twice this month, two passengers stood in front of the same seat. On Friday the bus to Lyon left with a man standing in the aisle. Can you make that stop? We sell about 40,000 tickets a month, on our website, through two partner websites, by phone, and the driver sells the last seats for cash."

Find the cause and choose the repair. Then carry it through. Give this one an evening.

<details class="check" markdown="1">
<summary>Hint 1: the cause</summary>

Tell it as a story with two columns, one for each passenger. Each of them asked "is 14C free?", and each got a yes. What lies between the question and the ticket?

</details>

<details class="check" markdown="1">
<summary>Hint 2: the repair, and where it differs from the parcels</summary>

One ticket for each trip and seat, as a rule in the database. But look at who is refused. With the parcels, it was always the same customer, asking again. Here it can also be *another* passenger. What does each of the two have to read?

</details>

<details class="check" markdown="1">
<summary>Hint 3: where this case is harder</summary>

Some of the damage lies in the future. And count the doors: there are five ways to sell a seat. How many of them pass through your database?

</details>

<details class="check" markdown="1">
<summary>One way through</summary>

**The cause** is "look, then act" with two at once. A server looks if the seat is free. Then the card is checked, which takes a while. Then the ticket is written. A second server looks in that while.

**The repair** is the rule, one ticket for each trip and seat, and a server that tells two cases apart. If the seat belongs to the booking that is asking, this is a repeat, and the answer is the ticket. If it belongs to somebody else, the answer is "taken, please choose another one". And the new server takes the seat first, and looks at the card afterwards. The other way around, the passenger who is refused has paid for nothing, and the one who asks again pays twice.

```python
# This one stands alone.
import os
import sqlite3
import tempfile
import threading
import time

ADD = "INSERT INTO ticket (trip, seat, booking) VALUES ('Lyon', '14C', ?)"
WHO = "SELECT booking FROM ticket WHERE trip = 'Lyon' AND seat = '14C'"


def sell_old(db: sqlite3.Connection, booking: str) -> str:
    if db.execute(WHO).fetchone():
        return "14C is taken"
    time.sleep(0.05)  # the card is checked
    db.execute(ADD, (booking,))
    return "14C is yours"


def sell_new(db: sqlite3.Connection, booking: str) -> str:
    try:
        db.execute(ADD, (booking,))  # first the seat
    except sqlite3.IntegrityError:  # the rule: one ticket for a seat
        [(owner,)] = db.execute(WHO)
        return "14C is yours" if owner == booking else "14C is taken"
    time.sleep(0.05)  # then the card is checked (refused? then delete the row)
    return "14C is yours"


def two_at_once(sell, rule: bool) -> str:
    file = os.path.join(tempfile.mkdtemp(), "bus.db")
    db = sqlite3.connect(file, isolation_level=None)
    db.execute("CREATE TABLE ticket (trip TEXT, seat TEXT, booking TEXT)")
    if rule:
        db.execute("CREATE UNIQUE INDEX one_seat ON ticket (trip, seat)")
    answers: list[str] = []

    def server(booking: str) -> None:
        mine = sqlite3.connect(file, isolation_level=None, timeout=10)
        answers.append(sell(mine, booking))

    threads = [threading.Thread(target=server, args=(b,)) for b in "AB"]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    [(tickets,)] = db.execute("SELECT count(*) FROM ticket")
    line = f"{tickets} for 14C. The two read {sorted(answers)}"
    if rule:  # the answer to the winner gets lost, and the app asks again
        [(winner,)] = db.execute(WHO)
        line += f"\n     the winner asks again and reads '{sell(db, winner)}'"
    return line


if __name__ == "__main__":
    print("old:", two_at_once(sell_old, rule=False))
    print("new:", two_at_once(sell_new, rule=True))
```

```text
old: 2 for 14C. The two read ['14C is yours', '14C is yours']
new: 1 for 14C. The two read ['14C is taken', '14C is yours']
     the winner asks again and reads '14C is yours'
```

**What is already wrong?** Two kinds of rows. Doubles on trips that are over are facts, so mark them and leave them. Doubles on trips that are *still to come* are two people who will stand in front of one seat next week. No mark helps them. One of the two has to move, and it is the one who booked later. Look for a free seat on the same bus, write the new ticket, and call that person. All of this happens before the rule can be on. **Who else has a copy?** The old ticket is a file in somebody's mail, and it says 14C. The driver's list is on paper. So the old ticket must stop being valid at the door, and the list is printed again.

**What can't I change?** The tickets that are out, and the two partner websites. Their programs have never got "taken" as an answer after they had looked. Nobody knows what they do with it. So "first all can live with the new, then it comes" holds for programs that aren't yours: write to the partners, let them try it against a test system, and agree on a day.

**The steps.** 1. The new server on your own website. 2. The partners say that they are ready. 3. In one go: move the later booking of each double that is still to come, mark the old ones, switch the rule on. 4. Call the people who were moved. Step 4 has no way back, so somebody checks the list by hand before. There will be very few names on it.

**The way back** runs the other way around, as with the parcels: the rule goes first, then the old server may come.

**Attack it.** *Twice:* the program above. *Plug:* the server dies while the card is checked. Now the seat is taken, and nobody knows if it has been paid for. That is the bank from the last page: write "paying" into the row first, then call, and look again later. *Asleep:* somebody chooses a seat and looks for their card for ten minutes. The rule says nothing about that time, and the seat may be gone when they pay. Tell the service desk that this will happen, and that it is a new, smaller complaint.

**What does it lean on?** "Every seat is sold through this database." Count the doors. The website, the partners and the phone tool write into it. The drivers don't. They sell for cash, on a bus with no network. No rule in a database can see them. So give them seats of their own: the last two rows are never sold anywhere else. A rule can only hold where everybody has to pass, and where they can't pass, you divide.

**Which number decides?** Two in 40,000. The trouble is rare, and it is ugly: a man stands in a moving bus. So the size of the work is small, and the care is not. The doubles that are still to come are probably one or two. That part is a phone call and no program. But you only know that after you have asked the database.

</details>

## Where did you get stuck?

Don't count how many cases went well. Look at where you stopped, because each place has its own cure.

- **"I didn't think of the damage that was there already."** This is the most common one, and nearly every page so far has trained you for it, because its tables were always new. From now on, begin each repair with the question that counts the damage. The page on [choosing the tool](/distributed-systems/putting-it-together/choosing-the-tool/) calls it "what must always add up?".
- **"I had the steps, but not their order."** Make the table from the second look, with the column "a lost answer makes". An order that is wrong shows in that column, and only there.
- **"I found nothing to attack."** Take the four attacks one at a time, and stay a full minute with each. For two at once, go back to [races](/distributed-systems/concurrency/threads-and-races/). For the plug, to [partial failure](/distributed-systems/foundations/partial-failure/). For twice, to the [last page](/distributed-systems/foundations/retries-and-idempotency/).
- **"I didn't see what it leans on."** Say the repair in one sentence that begins with "This works as long as". Then ask who could make that sentence false, and whether you control them.
- **"I didn't do the sums."** Nobody does at first, because a sum feels like a delay. Write down three numbers for every case: how often, how big, how long. Multiply two of them. Cases 2 and 4 turned on exactly that.

## Where it goes on

Five cases don't make a habit. So each of the stages that follow has one page with a section called **Carry it through**. The repair is one that you have just learned there, and it is decided. Your part is the three looks, on a system that is running, and the answers are in three boxes.

| Stage | The case |
| --- | --- |
| Time and Order | [A notes app stops trusting the phone's clock](/distributed-systems/time/vector-clocks/#carry-it-through-from-the-clock-to-a-number) |
| Replication and Consistency | [The reads of a forum move to the followers](/distributed-systems/replication/leader-follower/#carry-it-through-the-reads-move) |
| Consensus | [A billing job that ran twice gets a lease](/distributed-systems/consensus/locks-and-leases/#carry-it-through-the-billing-job-gets-its-lease) |
| Scaling Out | [Small pictures are made by workers](/distributed-systems/scaling/work-queues/#carry-it-through-small-pictures-get-a-line) |
| Transactions | [Three calls become a saga](/distributed-systems/transactions/sagas/#carry-it-through-the-shop-gets-its-notebook) |
| Running Real Systems | [A shop learns to say no](/distributed-systems/operations/overload/#carry-it-through-the-shop-learns-to-say-no) |
| The 2026 Frontier | [A sign-up moves into an engine](/distributed-systems/frontier/durable-execution/#carry-it-through-the-sign-up-moves-into-the-engine) |

They don't repeat this page. In one of them, a rule from here has to be turned around. In another one, the first idea for a repair is tried in a program and fails. That is how it goes at work: the three looks stay the same, and what they find is new every time.

In the last stage, nobody hands you the repair any more. On the [Field Test](/distributed-systems/putting-it-together/field-test/) you choose it yourself, and then you carry it through.

## To take along

- A repair that works on an empty table is a third of the job. The rest is what is here already, the way there, and its life at work.
- **Old damage comes first.** Find all of it with one question, and keep the question. Mark, don't delete. Follow the copies.
- **First all can live with the new, then it comes.** The way back runs the other way around. A step without a way back goes last.
- **Say what it leans on,** in a sentence that begins with "This works as long as".
- **Do the sum before you build.** It tells you how careful to be, and sometimes it tells you that the plan is the wrong one.
