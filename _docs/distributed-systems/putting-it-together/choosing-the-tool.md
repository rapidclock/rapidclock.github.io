---
title: Choosing the Tool
description: "Nobody at work tells you which page of the course their problem belongs to. A way from a complaint to the right tool in four steps: tell the story, take one thing away, climb a ladder, attack your own repair. Then ten messages to try it on, and six proposals that sound good and are wrong."
kind: list
level: Intermediate
time: 155 min
prereqs:
  - /distributed-systems/transactions/isolation/
  - /distributed-systems/transactions/sagas/
  - /distributed-systems/consensus/locks-and-leases/
  - /distributed-systems/operations/overload/
next:
  - /distributed-systems/putting-it-together/designing-a-system/
---

On every page until now, you knew what it was about before you had read the first line. The page was called *Caches*, so the answer had something to do with a cache. At work, nobody gives you the title. You get a message like this one:

> Since we've had gift cards, the numbers don't add up. It's 300 to 400 euros a week, sometimes too much, sometimes too little. Can somebody look at it?

There is no page called *Numbers That Don't Add Up*. And you don't need one, because you have built all the tools already. What is missing is the way from such a message to the right one of them. It has four steps:

1. **Tell it as a story**, with times, and with a column for each one who does something.
2. **Take one thing away** from the story, and see if the damage is still there. This shows you the *kind* of trouble, and nearly everything in this course belongs to one of four kinds.
3. **Climb a ladder.** Each kind has a few tools. You begin with the cheapest one, and go up only if you can say why it doesn't hold.
4. **Attack your own repair**, before the world does it.

First, you learn the steps one by one. Then you see them all on the message about the gift cards. Then it's your turn, with ten messages and less and less help.

Give this page two evenings, and write your answers down before you open a box. A choice that you have only read feels like your own. It isn't, and you will notice it on the third message.

<p class="drill-score"></p>

## Step 1: Tell the story

"The numbers don't add up" isn't a story. Nobody does anything in it. Neither is "there seems to be a problem with the stock". This is one:

```text
time   server 1  stock  server 2
12:00  sees 1      1
 .1                1    sees 1
 .2    Ann pays    1
 .3                1    Ben pays
 .4    writes 0    0
 .5                0    writes 0
```

Two people have paid for one hat. Anybody who reads this sees what has happened, also somebody who doesn't know the program. Three rules make a good story:

- **One column for each one who acts by itself, or who remembers something.** A server, a second server, the database, a cache, the browser, the customer, another company. Most stories that make no sense lack a column. Often it is a copy that nobody has thought of.
- **One line for one thing at one place**, with its time. "The order is processed" is no line, because it is five things at three places.
- **It ends with the damage**, as concretely as you can. "Two people have paid for one hat."

**Take a single case**, and not the sum. "300 euros a week" has no story. "Card 4711, on Tuesday at 12:01" has one. So the first thing to do is often a list of single cases. Look at three of them closely. If they tell two different stories, you have two different troubles, and you need two repairs.

And if you can't write the story down, then you don't know yet what is wrong. Don't choose a tool now. Whatever you take, it would be a guess. Go and look, and [When It Breaks](/distributed-systems/putting-it-together/when-it-breaks/) shows you how. Where you have to guess a line, put a question mark at it, and then look for a trace of it in the log.

## Step 2: Take one thing away

Now play your story again, in a kinder world. There are four kinder worlds. You go through all of them, one after the other, and each time you ask the same question: *is the damage still there?*

| Suppose... | Gone? Then it is... |
| --- | --- |
| **One at a time.** Everybody waits until the one before is finished, and sees what was done. | **two at once** |
| **Nothing breaks.** No program stops in the middle, and every question gets its answer in time. | **half done** |
| **Only one copy.** Of each thing there is only one, and only one clock. Everybody looks there. | **old news** |
| **A tenth of it.** Only a tenth as many people come, or as much work. | **too much** |

In the story of the hat, server 2 would wait until server 1 is finished. Then it looks, and sees 0. The damage is gone. In the three other worlds, both have paid for the hat just the same. So this is trouble of the kind *two at once*.

You can't have any of these worlds. But the one that helps shows you what you lack. And now look at what you have built in all these stages:

- A lock, a transaction and a version number give you a small piece of the first world. For one row, or for a moment, it's **one at a time**.
- A key for each request, an outbox and a saga give you a piece of the second. Things break, and it looks **as if nothing had broken**.
- A leader, a majority and a number on each message give you a piece of the third. There are five copies, and they behave **like only one**.
- A cache, a queue, a limit and partitions give you a piece of the fourth. Each machine gets **a tenth of it**.

That is what all of these tools are for. Each of them makes one of the four kinder worlds come true, in one place, for a price. So once you know which world helps, you know where to look.

Two things to be careful about:

- **A change is a break, too.** In the second world, nothing stops in the middle. Read that widely: no program stops, *and no change is ever on its way*. A new version, a new format and a new meaning reach everybody in the same moment. In the real world they don't, and for a while there are old and new programs side by side. That is half done as well, and it has rules of its own: [Changing a Running System](/distributed-systems/operations/changing-a-running-system/).
- **Rarer isn't gone.** With a tenth of the customers, two of them will hardly ever want the last hat in the same second. But it can still happen. *Gone* means that it can't happen any more.
- **It may be two.** If two of the worlds help, you have two ladders, and often only one of them has a rung for you. Ask this to choose: *is something left behind, or does something only run out?* If wrong data is still there when the rush is over, begin with that. If everything is right again as soon as it is quiet, then it is only *too much*, and the other ladder has nothing for you.

### If none of the four helps

Then it is none of the four kinds, and no lock and no cache will help you. That is a result, too. These five are what is left most often:

| Sign | What it is | And now? |
| --- | --- | --- |
| Everybody has it, always, since a certain change | An ordinary mistake | [Go back](/distributed-systems/operations/changing-a-running-system/#step-8-the-way-back) to the version before |
| Times or durations make no sense, perhaps in one single night | A wrong clock | [Which of the two clocks](/distributed-systems/time/physical-clocks/#step-3-a-machine-has-two-clocks) does the program ask? |
| One of several says something else than the others, and goes on saying it | Somebody lies, or is broken and doesn't know it | [Don't trust a single one](/distributed-systems/consensus/byzantine-faults/) |
| All copies agree, and all are wrong | A wrong command that everybody has obeyed | You need the past: [a backup and the log](/distributed-systems/replication/leader-follower/#step-9-the-wrong-command-is-copied-too) |
| A small number goes up and down, and nothing else has changed | Chance, perhaps | [Count longer](/distributed-systems/operations/changing-a-running-system/#step-9-a-few-customers-first) before you do anything |

And sometimes, *nothing* is wrong. The system does what somebody has decided, and now they don't like it. Then you don't need a repair, but a new decision.

### Try it on six stories

Choose a story and let it play. Before you press one of the four buttons, guess whether the damage will be gone. In one of these stories, two of the worlds help. In another one, none does.

{% include viz.html type="what-if" %}

### The kind often shows from afar

Before you have a story, you have signs. Two questions bring you far: *When does it happen?* And *does it go away by itself?*

| Kind | What it looks like from afar |
| --- | --- |
| Two at once | Now and then, by chance. More often when much is going on. Never on your laptop. |
| Half done | After a new version, a crash, a network fault. It stays wrong until somebody repairs it. |
| Old news | It goes away by itself. You reload, and see new, old, new. One kind stays: two places have both changed the same thing while they couldn't talk. |
| Too much | At certain hours. All of it is slow, and each thing alone is quick. |

{% include drill.html id="ds-ch-kind" %}

## Step 3: Climb a ladder

Each kind has between five and eight tools. They aren't equally dear. One costs a line of code, another one a new system that somebody has to look after at night. So put them on a ladder, with the cheapest one at the bottom.

**Begin on the lowest rung. Go up one only if you can say, in one sentence, why the rung on which you stand doesn't hold.**

This sentence is worth more than the tool. It's what you tell your team when they ask why it has to be so complicated. And if you can't find the sentence, stay where you are.

Every ladder has a question of its own that you ask first.

### Two at once: where do they all have to pass?

Several people want the same thing. Somewhere it has to be decided who gets it, one after the other. The best place for that is one through which all of them have to go anyway.

1. **They all meet in one row.** Then the database looks and changes in one statement: `UPDATE hat SET in_stock = in_stock - 1 WHERE id = 7 AND in_stock > 0`. Then [look at how many rows were changed](/distributed-systems/concurrency/atomics-and-cas/#at-work-only-if-nobody-changed-it). None means "sold out". If only one may have something, a unique key does the same: both write "show 7, seat 12", and one of them is refused. And if one deletes a customer while the other one writes an invoice for this customer, a *foreign key* does it. It is a rule in the table: `customer INTEGER REFERENCES customer (id)`. The database then refuses an invoice without a customer, also in this one moment. (We tried it with PostgreSQL. Without the rule, the invoice stays behind, with nobody to pay it. In SQLite, you first have to turn these rules on, with `PRAGMA foreign_keys = ON`.) *It costs nothing, as long as you look at the answer.*
2. **The rule is about several rows.** "At most 1,000 euros a month for each team." Two new orders are two new rows, so these two people never meet. [Give them something to meet at](/distributed-systems/transactions/isolation/#step-9-give-them-something-to-bump-into): lock the row of the team first, then add up. Or let the database watch over it, with the level *serializable*, and do a transaction again if it is refused. *It costs some waiting, or some work that is done twice.*
3. **A person thinks in between.** Nobody may hold a lock while somebody writes a text for half an hour. Read a version number with it, and save only [if it is still the same](/distributed-systems/concurrency/atomics-and-cas/#step-8-compare-a-version-not-the-value). *One of the two will be told that something has changed. What do they see then? You have to build that, too.*
4. **Something slow or strange happens in between**, like a payment. Then reserve first, in a short transaction of its own, with a time at which it ends. Now call the other company. Then confirm it, or give it back. You did it in [a saga in one table](/distributed-systems/transactions/sagas/#at-work-a-saga-in-one-table). *There is a third state now, besides "free" and "sold", and somebody has to clear away what was forgotten.*
5. **They meet nowhere**, because the thing isn't in your database: a robot, a file on another machine, a job that only one may do. Now you need [a lease with a number that grows](/distributed-systems/consensus/locks-and-leases/#step-4-fencing-tokens), and the thing itself has to refuse the older number. *It's one more system. And without the check at the thing, it is only "nearly always one".*

All this is about several servers. If everything really happens in the memory of one program, you don't need a database for it. A lock will do, or one thread that owns the data ([which of them?](/distributed-systems/concurrency/message-passing/#step-8-lock-version-queue-or-owner)). But ask first for how long it will stay one program.

{% include drill.html id="ds-ch-race" %}

### Half done: what is left behind, and who will notice?

Take your list of steps, and pull the plug between every two of them. What is left lying around? Does anybody ever find it? And if you got no answer: has it been done or not?

One question comes before the ladder: **was the step finished when you said that it was?** "The power went, and three orders that we had confirmed are gone" is half done, too. The half that is missing is the way to the disk, or to a second machine. No rung below repairs that, because every rung takes a step that has said "done" to be safe. So first read what your "saved" promises: the table in [what "saved" really means](/distributed-systems/consensus/raft-log-replication/#at-work-what-saved-really-means) has it for files, databases and queues, and for each of them the disaster that it survives.

1. **Both halves are in the same database.** Put them into [one transaction](/distributed-systems/transactions/isolation/#step-2-all-or-nothing-even-if-the-power-fails). *It costs nothing.* This rung is skipped surprisingly often, by people who look for something more interesting.
2. **You have asked, and there is no answer.** Ask again with [the same key](/distributed-systems/foundations/retries-and-idempotency/#step-3-for-everything-else-a-key). The other side keeps the key together with the work, and does nothing the second time. If it doesn't know keys, first ask what has been done: "Is there a payment for order 17?" But wait a little before you ask, because your first try [may still be on its way](/distributed-systems/transactions/sagas/). *You need a key that is chosen before the first try, and is still there after a crash.*
3. **One of the halves harms nobody.** A picture without a row takes up a little space. A row without a picture is an error on the page. So do the harmless half first, and last of all the step that everybody sees. A whole [table is changed](/distributed-systems/frontier/object-storage/#step-4-which-files-count) that way. *Now and then, somebody has to sweep up what was left over, and must not sweep away what is still being written.*
4. **The other half is a message**: to a mail service, to a search engine, to another team. Write it into a table in the same transaction as the change. A small program sends it, for as long as it takes. This is [the outbox](/distributed-systems/transactions/sagas/#at-work-an-outbox-and-a-power-cut-at-every-moment). *It comes a little later, and sometimes twice. So the receiver needs the key.*
5. **Others can say no.** The hotel is full, the card is refused. Then every step needs a way back, and somebody has to write down how far things are: [a saga](/distributed-systems/transactions/sagas/). First what can be taken back, last what can't. *Others see the half-done trip for a while. And you write every way back, also for the case that it fails.*
6. **It takes days, or it has many branches.** It's still a saga, but keeping the notebook by hand gets hard. Then take [an engine for durable execution](/distributed-systems/frontier/durable-execution/). *There are strict rules for your code, and one more system on which everything hangs.*

{% include drill.html id="ds-ch-half" %}

### Old news: how old may it be, and who is hurt?

There are copies everywhere: the page in the browser, the cache, the follower, the variable in your program. Each of them was right once. Ask two questions. *Who is hurt if it is a minute old?* And: *do they only look at it, or do they decide something with it?*

1. **Nobody is hurt.** Leave it as it is. Read from any copy, and write on the page how old the number is. *It costs nothing.* This is the lowest rung, and it is forgotten most often.
2. **People miss their own change.** They save something, and don't see it. For a few seconds after a change, this one person reads from the main database, or sends along [how far the copy has to be](/distributed-systems/replication/leader-follower/#at-work-reads-after-writes). *It costs a little work on the main database.*
3. **Somebody decides with it.** Then it doesn't help to make the reading newer. However new the number is, it is old when they press the button. Let the *writing* check it: "only if at least one is left", "only if it's still version 7". That is the first ladder. The page may stay as old as it is. *Now and then, somebody reads "one left" and gets a no.*
4. **Messages overtake each other.** Whoever sends them numbers them, separately for each thing: order 17, message 1, 2, 3. The receiver keeps the highest number and drops what is lower, or waits if something is missing. And never sort by the [clocks of two machines](/distributed-systems/time/physical-clocks/#step-4-timestamps-cannot-order-close-events). *For each thing, one place gives out the numbers.*
5. **A job takes "everything until now".** An export, a bill or a report reads all rows of yesterday, by their time. A row with the time 23:59:59 that was saved, or reached the copy, at 00:00:02 is in neither night. Starting ten minutes later only makes it rarer. So don't ask the clock which rows are yours. Ask your own notes: mark each row that you have taken, or remember how far you got, like the reader of a [log](/distributed-systems/scaling/the-log/#step-2-readers-keep-their-own-place) and the sender of an outbox. Then take everything that isn't marked yet. *The job needs a note of its own, and a late row comes one run later.*
6. **It has to be the newest one for everybody**, and there is no write in the end that could check it. A door, a warning, "who is in charge?" Then ask where the truth is kept: [the leader, and it first makes sure](/distributed-systems/consensus/raft-in-production/#step-3-reads-that-are-never-stale) that it still is the leader. *Every question costs the way there. If the line is cut, there is no answer.*
7. **Two places have to go on writing although they can't talk.** Share it out beforehand: of the 20 hats, 10 are for the shop in Bern. Or choose something that [can be merged](/distributed-systems/replication/crdts/#step-9-which-type-for-what) afterwards. *One shop runs out while the other one still has some, or you need a rule for every conflict.*

And if it has happened already? The line was cut, both offices have changed the same contract, and now each sees its own text. This is the one kind of old news that doesn't go away by itself, because neither side is the old one. Don't let the later clock win, or one person's work disappears without a word. First you must be able to *see* that it is a conflict. Give each text a count for each place that has changed it, and if neither count includes the other, both are new ([Vector Clocks](/distributed-systems/time/vector-clocks/#step-4-version-vectors-for-stored-data)). Then keep both, show them side by side, and let a person or a rule put them together. For next time, decide which rung you want: only one office may change a contract at a time, or the text is of a kind that merges.

{% include drill.html id="ds-ch-old" %}

### Too much: what runs out first?

"The server is slow" is no answer to this. Is it the processor, the workers, the connections to the database, the disk, one single row? As long as you don't know, you can't choose. How to find it is on [Waiting and Capacity](/distributed-systems/operations/waiting-and-capacity/#step-8-the-one-narrow-place).

1. **Do less.** Look at the thing that is asked for most. Does it ask the database 51 times where once would do? Does it look through a million rows because an index is missing? *It costs an afternoon.* No other rung brings so much for so little.
2. **Many want the same answer.** Then make it once and keep it: [a cache](/distributed-systems/scaling/caches/). *Now you have old news. And you have a bad day coming, on which the cache is empty.*
3. **Nobody waits for the result.** Write down what is to be done, and let workers do it when there is time: [a work queue](/distributed-systems/scaling/work-queues/). *It comes later, and sometimes twice. And somebody has to watch how old the oldest job is.* If the trouble is one big job behind which everybody waits, a queue alone only moves the waiting: the small jobs now stand in the queue behind the big one. Then [give the big ones a lane of their own, and cut them into pieces](/distributed-systems/operations/waiting-and-capacity/#step-4-chance-makes-the-line).
4. **More come than you can ever serve.** [Say no early](/distributed-systems/operations/overload/#step-4-a-line-with-a-limit), and choose to whom. *Some people get a no. Without this rung, all of them do, only later.*
5. **Somebody else is slow, and your workers stand there and wait.** Give each question a time limit, and let only a few wait [at the same time](/distributed-systems/operations/overload/#step-8-one-slow-neighbor). *While it lasts, a part of the page is missing.*
6. **There is too much reading for one machine.** Add copies for reading. *They are a little behind, so you have old news.*
7. **The writing or the data don't fit on one machine.** Split them, by a key that is part of nearly every question: [partitions](/distributed-systems/scaling/partitioning/#at-work-do-you-need-this-and-with-which-key). *Every question and every rule across two parts gets hard, and it stays so for ever.*
8. **It is one single row.** Now more machines don't help, because the row lies on one of them. [Give it twenty parts](/distributed-systems/scaling/partitioning/#step-8-hot-keys) and add them up when somebody looks. Or collect many changes and write them at once. *Reading gets dearer, or a crash costs you the last second.*

Look at how often a rung of this ladder says "now you have old news", or "sometimes twice". A tool for one kind of trouble often brings a small piece of another kind with it. That's normal. It only means that you go on to the next ladder.

{% include drill.html id="ds-ch-much" %}

## Step 4: Attack your own repair

You have a repair, and it feels right. Give it ten minutes, and try to break it. Always ask the same five questions:

1. **Pull the plug** after each line. What is left behind?
2. **Do it twice.** The same request comes again, a second later or a day later.
3. **Let two come at once**, on two servers, with the worst order you can think of.
4. **Let one fall asleep** for a minute, at the worst place, and then go on.
5. **What does it cost**, and what does the customer see when it says no?

Usually one of the five finds something. That isn't a bad sign, it's what the ten minutes are for.

You know the first four. They are the attacks in the third look from [Carrying It Through](/distributed-systems/foundations/carrying-it-through/), "what happens to it at work?", and you have used them in one case of every stage since. That look ends with two more questions. *Which number decides?* is the fifth one here, done as a sum. And *what does it lean on?* belongs to every repair: finish the sentence "this works as long as ...", and ask whether it is still true on a bad day. The other two looks belong here as well. A repair that has survived your attack still has to get into a system that is running: **what is here already**, which means the damage that is done and everything that you can't change, and **how do I get there**, step by step, with a way back. On this page the ten messages end with the choice, so that you can practise choosing. In the [Field Test](/distributed-systems/putting-it-together/field-test/), you go all the way.

## One message, from beginning to end

> Since we've had gift cards, the numbers don't add up. It's 300 to 400 euros a week, sometimes too much, sometimes too little. Can somebody look at it?

**First, single cases.** A gift card has a simple rule: what is left on it and what was paid with it make up what it was worth. So you let the database look for cards that break the rule. It finds 14 from last week. You look at three of them:

| Card | Worth | Left | Orders paid with it |
| --- | ---: | ---: | --- |
| 4711 | 50 | 20 | Tuesday 12:01:07: 40, and once more 12:01:07: 30 |
| 5820 | 25 | 0 | none |
| 6034 | 80 | 40 | Friday 18:22:40: 20 |

Card 4711 has given 90 euros, although it was worth 50. On the two other cards, money is missing. "Sometimes too much, sometimes too little": the person who wrote the message has seen it right. These look like two stories, and perhaps there are three.

**Then the program.** Your colleague wrote it in the spring, and there is nothing strange about it:

```text
look how much is left on the card
if it is too little: say no
write the new amount onto the card
write the order down
```

**The story of card 4711.** A couple sits at the same table. Each of them has a phone, and both know the number of the card.

```text
12:01:07  server 1   card  server 2
 .1       sees 50     50
 .2                   50   sees 50
 .4       writes 10   10
          40 paid
 .5                   20   writes 20
                           30 paid
```

Take one thing away. *One at a time:* server 2 waits, sees 10 euros, and says no. The damage is gone. *Nothing breaks:* nothing did. *Only one copy:* there is only one card, and both have looked at it. *A tenth of it:* rarer. So this is **two at once**.

Where do they all have to pass? At the row of the card. That is the lowest rung, one statement, with the check inside of it:

```sql
UPDATE card SET left_on_it = left_on_it - 40 WHERE number = 4711 AND left_on_it >= 40
```

**The story of card 5820.** In the log, server 3 was switched off on Wednesday at 15:40:02, because a new version went live. The card was changed at 15:40:02.

```text
15:40:02  server 3    card  orders
 .0       sees 25      25   none
 .1       writes 0      0   none
 .2       is switched
          off           0   none
```

*One at a time* doesn't help, there was only one customer. *Nothing breaks* does: the server would have come to its last line. So this is **half done**. What is left behind? A card without its money. Who will notice? The customer, in a bad moment.

Where are the two halves? The card and the order are in the same database. Lowest rung again: put both into one transaction.

What was ruled out, and why?

- *A lock in the program*, as in the first stage: there are three servers, and each would have a lock of its own.
- *A lease in etcd*: it would nearly always work, and you have read on rung 5 why it isn't always. And all of them pass the row of the card anyway, so this would be a new system for nothing.
- *A saga*, first take the money, then write the order, and give the money back if it fails: that is for two databases. Here there is one.

**Now attack it.** Pull the plug: the transaction is undone, good. Two at once: the second one waits for the first and then finds 10 euros, good. Do it twice:

- 18:22:40: a customer presses "pay", and the order is written.
- 18:22:41: the train goes into a tunnel, and the answer is lost.
- 18:22:55: the customer presses "pay" again. It is the same order, once more.

In the old version, the card paid twice. That is the story of card 6034, which nobody has looked at yet. And in the new one? The number of the order is unique, so the second order is refused, and the transaction takes the second payment back. The numbers add up.

But look at what the customer *reads*. The hat cost 40 euros, and 10 are left on the card. So the second try stops at the card and says "not enough", to somebody who has just paid. They pay with another card, and now they really have paid twice.

It needs a second question with the same key. There is a key already, the number of the order. So write the order *first*. If its number is there already, this customer has paid, and the right answer is "paid".

Here are both versions, and the three stories. The threads are real, and so is the database. Only the power cut is played: `between()` is called at the two places where something can happen in between, and there one story waits, and another one pulls the plug.

```python
"""Gift cards that don't add up: the program as it was, and the repaired one."""
import os
import sqlite3
import tempfile
import threading
import time


class SwitchedOff(Exception):
    """The server is switched off in this moment."""


class NotEnough(Exception):
    """There isn't enough money on the card."""


def pay_old(db, order, card, euros, between):
    [(left,)] = db.execute("SELECT left_on_it FROM card WHERE number = ?", (card,))
    if left < euros:
        return "not enough"
    between()
    with db:
        db.execute("UPDATE card SET left_on_it = ? WHERE number = ?", (left - euros, card))
    between()
    with db:
        db.execute("INSERT INTO orders VALUES (?, ?, ?)", (order, card, euros))
    return "paid"


def pay_new(db, order, card, euros, between):
    try:
        with db:  # both changes, or none of them
            db.execute("INSERT INTO orders VALUES (?, ?, ?)", (order, card, euros))
            between()
            taken = db.execute(
                "UPDATE card SET left_on_it = left_on_it - ? "
                "WHERE number = ? AND left_on_it >= ?", (euros, card, euros))
            if taken.rowcount == 0:
                raise NotEnough  # this undoes the order, too
            between()
        return "paid"
    except NotEnough:
        return "not enough"
    except sqlite3.IntegrityError:  # this order has been paid already
        return "paid"


def try_out(pay, story):
    """Plays one story with a new card of 50 euros, and looks if it adds up."""
    path = os.path.join(tempfile.mkdtemp(), "shop.db")
    with sqlite3.connect(path) as db:
        db.execute("CREATE TABLE card (number INTEGER PRIMARY KEY, left_on_it INTEGER)")
        db.execute("CREATE TABLE orders (number INTEGER PRIMARY KEY, card, euros INTEGER)")
        db.execute("INSERT INTO card VALUES (4711, 50)")

    def customer(order, euros, between=lambda: None):
        db = sqlite3.connect(path, timeout=10)
        try:
            pay(db, order, 4711, euros, between)
        except (SwitchedOff, sqlite3.IntegrityError):
            pass  # the customer sees an error page
        finally:
            db.close()

    story(customer)
    db = sqlite3.connect(path)
    [(left,)] = db.execute("SELECT left_on_it FROM card")
    [(paid,)] = db.execute("SELECT coalesce(sum(euros), 0) FROM orders")
    return left, paid


def two_at_once(customer):
    slow = lambda: time.sleep(0.05)
    both = [threading.Thread(target=customer, args=(order, euros, slow))
            for order, euros in ((1, 40), (2, 30))]
    for thread in both:
        thread.start()
    for thread in both:
        thread.join()


def switched_off(customer):
    calls = []

    def between():
        calls.append(1)
        if len(calls) == 2:
            raise SwitchedOff

    customer(1, 40, between)
    customer(1, 40)  # the customer tries the same order again


def pressed_twice(customer):
    customer(1, 20)  # it worked, but the answer got lost
    customer(1, 20)


if __name__ == "__main__":
    print("a card of 50 euros  left paid  sum")
    for pay in (pay_old, pay_new):
        for story in (two_at_once, switched_off, pressed_twice):
            left, paid = try_out(pay, story)
            name = f"{pay.__name__[4:]}, {story.__name__.replace('_', ' ')}"
            wrong = "" if left + paid == 50 else " !"
            print(f"{name:18} {left:5}{paid:5}{left + paid:5}{wrong}")
```

```text
a card of 50 euros  left paid  sum
old, two at once      20   70   90 !
old, switched off     10    0   10 !
old, pressed twice    10   20   30 !
new, two at once      10   40   50
new, switched off     10   40   50
new, pressed twice    30   20   50
```

(In the first line, you may also see 10, 70 and 80. Then the other one of the two was the last to write.) All three stories went wrong in the old version, and none of them does in the new one. The new version makes the same two changes, only in another order and inside of one bracket. Its other lines are there for the two cases in which it does nothing: too little on the card, and paid already.

**You aren't finished yet.** The repair stops new damage. The old damage is still there, and it won't go away by itself. So there are three more things to do:

- **Repair what is wrong.** The list of the 14 cards goes to accounting. Nine customers get their money back, and five have had a present.
- **Let the rule watch.** The question from the beginning, "which cards don't add up?", now runs every night, and somebody is told if it finds one. If it stays silent for a month, the trouble is gone. Before that, you only believe it.
- **Tell them**, in their words: "There were three mistakes. All of them are repaired since this afternoon. Here is the list of the 14 cards. From tonight, the computer checks every card and writes to us if one of them is wrong."

You will find such a rule for almost everything: what must always add up? It finds the damage, it proves the repair, and it tells you if somebody breaks it again next year.

## Now you: ten messages

For each one, write down four things before you open the answer: **the story** in a few lines, **the kind**, **the rung**, and **what you have ruled out**. The later ones tell you less. One or two of them may need nothing that is on this page.

### 1. The price list

> In the morning, our 40 salespeople load the price list onto their tablets. At a farm, there is no network. Yesterday at eleven a price went up, and at two a farmer signed an order with the old one. The boss says that everybody must always have the right price.

<details class="check" markdown="1">
<summary>A hint</summary>

The story: at eight, the tablet makes a copy. At eleven, the price changes. At two, somebody decides with the copy. Which world helps? And then look at the ladder from below. Must this price really change at eleven?

</details>

<details class="check" markdown="1">
<summary>What is it, and what would you do?</summary>

**Kind:** old news. With only one copy, the farmer would have seen the new price.

**Rung:** the lowest one, but with a small turn. The boss asks for something that can't be done: a tablet without a network can't know what happens at eleven. So change what the old copy *means*. "Our prices are fixed for one day. A change holds from tomorrow at six." Now the copy is right for as long as it is used, and nobody needs any technology. Many shops do just that.

If a price really must change within a day, the order says which list it was made with, for example "list 212". The office looks at it when the order comes in, and either accepts it or calls the farmer. Then the writing checks, and not the reading.

**Ruled out:** asking the main database for each price (no network, no price, no order), and loading the list again every hour (it makes the gap smaller, and leaves it open).

**What you say to the boss:** "Always right" and "works on a farm" don't go together. But "right for the whole day" does.

</details>

### 2. The import that stopped

> Every night, a partner sends us a file with 200,000 products. Our program goes through it line by line and changes the prices in the table. Last night, it stopped at line 120,000. Now some products have new prices and the others have old ones, and nobody dares to start it again.

<details class="check" markdown="1">
<summary>A hint</summary>

Two questions are in it. What do the customers see while it runs? And is it safe to start it again? For the second one, look at what one line does: does it *set* a price, or does it *add* something?

</details>

<details class="check" markdown="1">
<summary>What is it, and what would you do?</summary>

**Kind:** half done.

**First, this morning:** you may start it again. Each line sets a price, and setting it twice does no harm. (If a line said "3% more", it would be another story. Then nobody could start it again without knowing where it had stopped.)

**Rung:** the lowest one. All 200,000 changes are in one database, so they go into one transaction. That sounds like a lot, but it isn't. We tried it with PostgreSQL. Line by line, sent from a program, it took 17 seconds. When the file went into a helper table first, and one single `UPDATE` took the prices from there, it took 1.3. In both cases, somebody who read the table all the time saw only two states: all prices old, or all prices new. If it stops at line 120,000, nothing has happened.

**When would you go up?** If the import takes hours, or if it writes to several systems. Then do the harmless half first. Fill a new table next to the old one, where nobody sees it. Last of all, take one small step that makes it the right one: change its name, or change the row that says which table counts.

**Ruled out:** a table that remembers how far the import has come. It would go on at the right line after a crash. But for a while, the customers would still see old and new prices side by side.

</details>

### 3. Here before it left

> Some customers get the message 'Your parcel has arrived', and two minutes later 'Your parcel is on its way'. They think that there is a second parcel.

<details class="check" markdown="1">
<summary>A hint</summary>

Both messages are true. What is wrong with them? And who would have to notice it?

</details>

<details class="check" markdown="1">
<summary>What is it, and what would you do?</summary>

**The story:** "on its way" was sent first, but its first try got no answer, or it waited in a longer line. So "arrived" was faster.

**Kind:** old news. "On its way" was true once, and is old when it arrives. (*Nothing breaks* might help as well, but you can't count on it. With two workers at the line, a message can overtake another one on any day.)

**Rung:** number the messages. Each parcel counts its own events: 1 is packed, 2 on its way, 3 arrived. The program that writes to the customers keeps the highest number it has sent for this parcel. When 2 comes after 3, it is dropped. Nobody needs to hear any more that the parcel is on its way.

**Ruled out:** sorting by the time on the message. Two machines wrote these times, and their clocks differ. Also ruled out: only one worker for all messages. The order would be right, but every customer would wait for every other one. If you need each message, and not only the last one, let the messages of the same parcel go [through the same line](/distributed-systems/scaling/the-log/#step-3-partitions-for-scale).

</details>

### 4. Nineteen cents

> Since Thursday, every bill is 19 cents too high. We have five servers and two copies of the database, and one of them had trouble on Wednesday. I think the copies don't agree any more. Can you look at how we keep them in step?

<details class="check" markdown="1">
<summary>What is it, and what would you do?</summary>

**The story:** there is only one column, and that is the interesting thing. *Every* bill is wrong, always by the same amount, since a certain day.

**Kind:** none of the four. Go through the worlds: a customer who comes alone gets 19 cents too much as well. Nothing broke while the bill was written. All copies say the same. And a tenth of the bills would be wrong in the same way. Troubles of a distributed system are moody. They hit some and not others. Something that hits everybody in the same way is an ordinary mistake.

**What to do:** ask what was changed on Thursday. Go back to the version from Wednesday, then look for the mistake in peace. (Perhaps the tax is now rounded for each line of the bill and not for the sum.) And then repair the bills that have gone out.

**The trap:** the message brings its own explanation along: the five servers, the copy with its trouble. It sounds like this course, and it is wrong. Take what somebody has *seen* from a message, and leave out what they *think*.

</details>

### 5. Drivers want their money

> Every evening, we pay our 340 drivers through the interface of the bank, one after the other. Yesterday, the program stopped in the middle. We don't know who has got something, and nobody dares to start it again. The drivers are calling.

<details class="check" markdown="1">
<summary>A hint</summary>

What exactly don't you know? For how many of the 340 is it unclear? And which list would tell you, even if your own program has written down nothing?

</details>

<details class="check" markdown="1">
<summary>What is it, and what would you do?</summary>

**Kind:** half done, and with a missing answer. For some, the payment went out. For some, it didn't. For one of them, not even the program knew.

**This morning:** ask the bank. It has a list of yesterday's payments. Compare it with your 340 names, and pay those who aren't on it. That is dull, and it is right.

**Rung:** the same key, together with a list of your own. In the evening, one transaction first writes 340 rows: `driver 88, 2026-12-23, 214.50, open`. Then a program goes through all rows that are open, sends each payment with the key `88-2026-12-23`, and marks the row as "paid" when the answer comes. If it stops, start it again. It goes through what is still open. The one payment that was on its way is sent a second time with the same key, and the bank drops it.

**If the bank has no keys:** nearly every payment has a field for a text. Write the key into it. Before you send one that was on its way, ask for yesterday's list and look for it there.

**Ruled out:** one transaction around everything. The bank isn't part of it, and money that is gone doesn't come back because your database forgets about it. Also ruled out: marking the row as "paid" *before* you send it. Then somebody gets nothing after a crash, and nobody notices.

</details>

### 6. No page without the rate

> This morning, the service that tells us the exchange rates was slow for ten minutes. During this time, our whole shop was gone, also the pages on which there is no price at all. How can that be? And what do we do now?

<details class="check" markdown="1">
<summary>What is it, and what would you do?</summary>

**The story:** the shop has 50 workers. Every page with a price asks for the rate, and today that takes 30 seconds. After a moment, 50 workers stand there and wait for a rate. Then somebody wants to read the page with the opening hours. There is nobody left who could bring it.

**Kind:** too much. What runs out first are your own workers, not the service. (*Nothing breaks* helps as well, because then the rates come in time. But this damage goes away by itself, and nothing is left behind. So the ladder for *half done* has nothing for you here. If two worlds help, ask this: is something left behind, or does something run out?)

**Rung:** limit who waits. A question to the rates gets 300 milliseconds, and at most 5 of the 50 workers may wait for one at the same time. Everybody else goes on at once without it.

**And what do they show then?** Now you are on the ladder for old news. How old may a rate be, and who is hurt? For a price on a page, a rate from an hour ago is good enough. So keep the last one that you got, with its time. For the payment itself, the rate is fixed at the moment of the order, and the bill says which one it was.

**Ruled out:** more workers. With 200 of them, it would have taken a little longer until all of them stood there. Also ruled out: trying again. It would only hold them for a longer time.

</details>

### 7. Fifteen percent at most

> Whoever brings a friend gets 5% off, and it is 15% at most. We count the friends in the table before we give the discount. But some people have 20%, and one has 30%. It happens on days when somebody posts their link in a big group.

<details class="check" markdown="1">
<summary>What is it, and what would you do?</summary>

**The story:** two friends sign up in the same second. Both servers count: two friends so far, so there is room for one more. Both write a new row. Now there are four.

**Kind:** two at once. One at a time, and the second one would count three.

**Rung:** the lowest one doesn't fit at first sight. The rule is about *how many rows* there are, and each friend is a new row. So the two never meet. There are two ways out.

- Go up one rung, and lock the row of the person who has brought the friends. Then count, then write.
- Or bring the rule down into one row, and that is even simpler. The person gets a column `friends`. In the same transaction in which the friend is written, you say `UPDATE person SET friends = friends + 1 WHERE id = 88 AND friends < 3`. If no row was changed, there is no discount.

The second way is worth remembering. **A rule about many rows often fits into one row, if you keep the sum there.**

**Ruled out:** counting again after writing, and taking the discount back if it was too much. Two could do this at the same time as well, and then both are taken back.

</details>

### 8. Found, but gone

> A product that we deleted last Monday still comes up in the search. And three new ones can't be found. It's only a handful out of 80,000. The search is a system of its own, and it gets every change from us a second later. So I guess it's just a little behind.

<details class="check" markdown="1">
<summary>A hint</summary>

The message brings its own explanation again. Does it fit with "last Monday"?

</details>

<details class="check" markdown="1">
<summary>What is it, and what would you do?</summary>

**The story:** the shop deletes the product in its database. Then it sends a message to the search. Between the two, the server was switched off, or the search didn't answer. The message was never sent, and nobody knows that it is missing.

**Kind:** half done. The guess was old news, and it doesn't fit. Something that is only behind catches up in a second. This has been wrong for a week, and it will still be wrong next year. **What stays wrong isn't late, it's lost.**

**Rung:** the other half is a message to somebody else, so it is the outbox. In the transaction that deletes the product, write a row: "tell the search that product 5512 is gone". A small program sends it until the search says yes. It may arrive twice, and deleting twice does no harm.

**And what is wrong already?** Compare both sides once: all numbers of products here, all numbers there. Send what is missing. Many teams let this run every night, even with an outbox, because something always happens that nobody has thought of.

**Ruled out:** trying three times when the search doesn't answer. It helps if the search is away for a moment. It doesn't help if your own server is switched off in the middle.

</details>

### 9. The boss looks at the numbers

> The page with today's sales takes 25 seconds. While it loads, the checkout gets slow, too. The boss likes to look at it every ten minutes. Shall we order a bigger machine for the database, or split it up?

<details class="check" markdown="1">
<summary>What is it, and what would you do?</summary>

**Kind:** too much. With a tenth of the sales, or with a boss who looks less often, nobody would notice anything.

**What runs out first?** The disk or the processor of the database, while it adds up all orders of the day, and does it again every ten minutes. Almost all of this work has been done ten minutes before.

**Rung:** do less. A small table has one row for each hour and shop, with the sum. Once a minute, a program adds the new orders to it. The page reads 24 rows for each shop and is there at once. It is up to a minute old, and that should be written on it.

If nobody has the time to build this, go up one rung, to the cache: work it out once every ten minutes, and show everybody the same page. Even less work, and a little older. And if the boss wants to look at all orders in ever new ways, a copy for reading would be right. Then the checkout doesn't notice any more what the boss does.

**Ruled out:** the bigger machine. It would be bought for one page that adds up the same numbers again and again. And splitting the database would even be harmful. The question goes across all parts, so it gets harder.

</details>

### 10. Three cars, two offices

> Our two offices share three cars. Both have a small server, and in the evening the line between them often breaks. Then each office goes on booking, and last week both had the red car for the same morning. People must be able to book when the line is cut. And a car can't be in two places.

<details class="check" markdown="1">
<summary>What is it, and what would you do?</summary>

**The story:** the line is cut. Office A looks at its copy: the red car is free. So does office B. Both write a booking. In the morning, the line is back, and there are two.

**Kind:** old news. With only one copy, the second one would have seen the first booking. *One at a time* helps as well, if you read it strictly. But they can't wait for each other, because they can't even talk.

**Rung:** the highest one on this ladder. Start from below, as always. A booking that checks itself needs a place where all of them pass, and during these hours there is none. Merging doesn't help either, because half a car is of no use to anybody. So **share out beforehand**. The red and the blue car belong to office A, the green one to office B. Each office books its own cars alone, whether there is a line or not. If somebody in office B wants the red car, their server asks the one in office A. If the line is cut, the answer is: "You are on the list, we'll tell you when the line is back."

**What it costs:** on some evenings, the red car stands in the yard, while somebody in office B can't get a firm yes for it. That is the price for booking without a line. The company has to know that, and to choose which cars belong to whom.

**Ruled out:** asking a majority. With two offices, both would have to say yes, and then nobody could book when the line is cut. A third server somewhere else would help, but only for the office that still reaches it.

</details>

**How did it go?** Count the ones in which you had the kind right, and a tool that holds. With seven or more, go on. With fewer, look at which kind it was that you missed. It is mostly the same one. Read its ladder again, and take one of its pages from the beginning.

## Tempting, but wrong

A tool that doesn't fit is worse than none, because everybody believes that the matter is settled. Six proposals follow. Each comes from somebody who has thought about it, and each has been made in many teams. Find the hole.

{% include drill.html id="ds-ch-t1" %}

{% include drill.html id="ds-ch-t2" %}

{% include drill.html id="ds-ch-t3" %}

{% include drill.html id="ds-ch-t4" %}

{% include drill.html id="ds-ch-t5" %}

{% include drill.html id="ds-ch-t6" %}

## To take along

- **Two at once.** It helps if they come *one at a time*. Ask first: where do they all have to pass? Then from the lowest rung upward: one statement or a rule in the table, lock the row of the rule, version number, reserve first, lease with a number.
- **Half done.** It helps if *nothing breaks*. Ask first: what is left behind, and who will notice? One transaction, ask again with the same key, harmless half first, outbox, saga, engine.
- **Old news.** It helps if there is *only one copy*. Ask first: how old may it be, and who is hurt? Leave it, show people their own change, let the write check it, number the messages, ask the one in charge, share out or merge.
- **Too much.** It helps if only *a tenth of it* comes. Ask first: what runs out? Do less, cache, queue, say no early, limit who waits, copies for reading, partitions, many parts for one row.

You don't have to know these lists by heart. Know the four worlds, and the question *is the damage still there?* The rest comes back by itself when you need it, because you have built it.

So far, something was broken, and you looked for a repair. The next page begins with an empty sheet of paper: [Designing a System](/distributed-systems/putting-it-together/designing-a-system/).
