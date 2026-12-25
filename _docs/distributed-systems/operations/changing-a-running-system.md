---
title: Changing a Running System
description: Most outages begin with a change that somebody made on purpose. How to replace programs, tables and formats while customers use them, so that nobody notices, and so that you can always go back.
kind: concept
level: Intermediate
time: 105 min
as_of: 2026-12
prereqs:
  - /distributed-systems/foundations/retries-and-idempotency/
  - /distributed-systems/operations/overload/
next:
  - /distributed-systems/operations/testing/
  - /distributed-systems/frontier/state-of-the-field/
papers:
  - rae-2013
  - zhang-2021
---

## The problem

Your shop saves its prices as `19.99`. Once in a while, a sum is off by a cent, because a computer can't store such numbers exactly. So from now on, the shop shall save `1999` cents. It is a small change to one column. The new program is written, and all tests are green.

At ten o'clock, you add the new column, copy all prices into it, and update the first of your four servers. At three minutes past ten, the phone rings. Some customers see an order without a price. You go back to the old version at once. Now there are *other* orders without a price.

The old program was right, and so was the new one. What went wrong is the time in between, when both were running. No test has ever looked at that.

Most trouble begins like this. Google's engineers have counted: about [70 of 100 outages](https://sre.google/sre-book/introduction/) come from a change that somebody made to a running system. But a system that is never changed is dead. So how do you change one while people are using it, and so that nobody notices?

## Building the idea

### Step 1: Stop, change, start

There is a very simple way. Close the shop, change everything, try it out, and open again. Don't laugh at it. Old and new never meet. If your shop may be closed for ten minutes at night, then do it like that, and save yourself the rest of this page.

Sometimes it is even the only way. On September 3, 1967, Sweden changed from the left side of the road to the right. Cars on the left and cars on the right can't share a road, not even for a minute. So at 4:50 in the morning, every car had to stop, and at 5:00 they went on, on the other side.

A big shop is never closed. So you change one part after the other, while customers come. Four things can go wrong, and we take them in turn.

### Step 2: One server after the other

Four servers stand behind a load balancer. Take one out, replace it, and go on with the next. This is a **rolling update**. The shop stays open. Does anybody notice?

Count it. 200 orders come in every second, so 50 for each server, and an order takes 40 ms. You stop one server, and start the new version in its place.

| What happens | Lost orders |
| --- | --- |
| The server stops in the middle of its work. 50 × 0.04 orders are inside | 2 |
| The load balancer looks at the servers once a second. Until its next look, orders go to a closed door, for half a second on average | 25 |
| The new server opens its door at once, but it needs 5 seconds to connect to the database and to fill its cache | 250 |

That is 277 for each server, and 1,108 for the whole update. Whoever updates every day makes 1,100 customers angry every day. Steps 3 and 4 bring all three numbers down to zero.

There is a fourth thing, and it isn't in the table. While one server is away, the others do its work. If all four were 70% busy, then three of them are 93% busy now. You know from [Waiting and Capacity](/distributed-systems/operations/waiting-and-capacity/) what that does to the line. So start a fifth server first, or update when it is quiet.

### Step 3: Say goodbye properly

It is six o'clock, and a baker closes the shop. They don't drop the bread and run. They turn the sign at the door, serve everybody who is inside, and then they go. A server can do the same.

1. Tell the load balancer: *nobody new, please*.
2. Wait until it has noticed. Until then, serve whoever still comes in.
3. Finish what has begun. Then stop.

This is called **draining** a server. The signal for it comes from outside. The operating system sends the program a `SIGTERM`, which means "please stop". If the program is still there after some time, it gets a `SIGKILL`, and no program can refuse that one.

So the 2 and the 25 are gone. What about a request that takes ten minutes? You can't wait for everybody. Set a limit, and cut off the rest. Those customers have to ask again, and you know from [Retries and Idempotency](/distributed-systems/foundations/retries-and-idempotency/) what makes that safe.

### Step 4: Are you ready?

"The door is open" doesn't mean "I can work". So a new server answers a question: *are you ready?* It says no until it is connected and warm, and until then, the load balancer sends nobody. This is called **readiness**. Only when the new server has said yes, it is the next one's turn. The 250 are gone, too.

And you get something for free. If the new version doesn't work at all, it never says yes. The update stops by itself, at the first of four servers.

There is a second question that sounds the same: *are you alive?*

| Question | What happens if the answer is no? |
| --- | --- |
| Are you ready? | The server gets no customers for now |
| Are you alive? | The server is killed, and a new one is started |

{% include drill.html id="ds-change-health" %}

A machine that keeps data has more to do before it is ready. Take three machines that need a [majority](/distributed-systems/replication/quorums/). You update the first one. It was away for five minutes, and now it fetches what it has missed. If you stop the second one now, only the third has the newest data, and one of three is no majority. So "it is running" is not enough. Wait until it has *caught up*, and only then touch the next one.

### Step 5: Two versions at the same time

Now nobody loses an order because a server goes or comes. But look at the time between the first server and the last one. For a few minutes, old and new work side by side. With 400 servers, it is an hour. And if somebody finds a mistake on Friday and stops the update halfway, it is a whole weekend.

Let us call the old version V1 and the new one V4. (You will see soon what is in between.) They never talk to each other. They meet in the data.

```text
V4 saves order 23:   price     cents
                     (empty)   1999
                        |
V1 shows order 23:   "no price"
```

Every order is saved by one server and shown by another. So it isn't enough that the new version can read what the old one has written. The old one must also be able to read what the new one writes. And the old one is finished. You can't teach it anything any more.

Couldn't V4 simply write `1999` into the old column `price`? Then V1 shows a price of 1,999.00 dollars. That is worse. There is no error, only a price that is a hundred times too high. **Never give an old name a new meaning.** A new meaning needs a new name. A new *value* in an old column is the same mistake in a quieter form, and [the first pitfall](#a-new-value-in-an-old-field-what-does-every-old-reader-make-of-it) plays it.

### Step 6: Small steps

V1 and V4 can't stand side by side. So put versions in between.

| Version | It writes | It shows |
| --- | --- | --- |
| V1 | price | price |
| V2 | both | price |
| V3 | both | cents |
| V4 | cents | cents |

Who gets along with whom? Go through the pairs. One of them saves an order, the other shows it, and then the other way round.

| Pair | Side by side? |
| --- | --- |
| V1 and V2 | yes. But something is left over, see below |
| V1 and V3 | no. V1 saves an order without cents, and V3 looks for them |
| V1 and V4 | no, in both directions |
| V2 and V3 | yes |
| V2 and V4 | no. V4 saves an order without a price, and V2 looks for it |
| V3 and V4 | yes |

Only neighbors get along. So the big change becomes a row of small ones.

1. Add the column `cents`. Nobody uses it yet.
2. Update all servers to V2. From now on, every new order has both.
3. Copy the old prices into `cents`.
4. Update all servers to V3. Now everybody shows the cents.
5. Update all servers to V4. Now nobody needs `price` any more.
6. Drop the column `price`.

At every moment, whoever is there can read whatever is there. First the table gets wider, so that old and new both fit in. Then it gets narrower again. So this is called **expand and contract**.

Why does the copying come third, and not second? As long as one server still runs V1, it goes on saving orders without cents. If you copy before the last V1 is gone, you miss some. This is the mistake that people make most often.

And *which* orders do you copy? "Those without cents", most people say. That is enough only if an order never changes after it was saved. Look at a discount during the second step, while V1 and V2 stand side by side.

```text
                               price   cents
V2 saves order 23              19.99    1999
V1 takes 5 dollars off         14.99    1999   V1 knows nothing of cents
copy where cents is empty      14.99    1999   it isn't empty
V3 shows order 23                       1999   the discount is gone
```

Nobody has seen an error, and when the column `price` is dropped, the right price is gone for ever. So copy ***wherever the two don't fit together***, and not only where one of them is missing. Once is enough, because from step 2 on, every change fills in both. But that holds only as long as the version of step 2 stays. If you have gone back to the old version in between, even for ten minutes, it has written prices that the new column never saw. Then copy once more before you go on.

Behind the whole list is one rule. **Readers first, writers second.** Nobody may write *only* the new form before everybody can read it. And go on writing the old form until its last reader is gone.

{% include drill.html id="ds-change-first" %}

### Step 7: What is the oldest thing that can still turn up?

When may you throw away the code that reads the old form? Not when the last old *server* is gone. The last old *thing* must be gone.

| Old things | When is the last one gone? |
| --- | --- |
| Messages in a queue | when the queue has been empty once |
| Messages in a [log](/distributed-systems/scaling/the-log/) that keeps a week | after a week |
| Entries in a [cache](/distributed-systems/scaling/caches/) | when their time is over. Or put the version into the key |
| Cookies in browsers | on their end date |
| Phone apps | after years. Some people never update |
| Rows in a table | never. So you have to copy them |

*What is the oldest thing that can still turn up?* Ask this for every change of a form. The answer tells you how long the in-between lasts, and whether you have to copy.

{% include drill.html id="ds-change-cookie" %}

### Step 8: The way back

It is three in the afternoon, and the update goes wrong. The best repair is always the same: go back to the version that worked this morning, and look for the mistake later. This is called a **rollback**. Can you do it?

Between neighbors, yes. V1 and V2 get along, so you can go back from V2 to V1, even in the middle of the update. In the same way, you get from V3 to V2.

Then the first V4 saves its first order. V1 and V2 can't show this order. From here, you can go back to V3, and no further. It is a *one-way door*. Others are dropping a column, deleting data, and sending a mail.

So ask before each step: *can yesterday's version live with what I am going to write today?* If the answer is no, you are standing in front of a one-way door. Do everything else first, and wait before you go through. Run V3 for a week or two. That costs nothing but a column that nobody needs.

**Two programs, two ways back.** So far, one program changed, and "yesterday's version" was clear. Now a shop writes messages into a queue, and workers of another team read them, up to two days later. The price shall no longer be `"price": "19.99"`, but `"price_cents": 1999`. Each team releases when it likes, and each may have to go back by one version at any moment. Then the question from above has to be asked for *both* sides: can the version that the others would go back to live with what I do next?

| Step | Who | What | Before the next step |
| --- | --- | --- | --- |
| 1 | workers | read `price_cents`, and if it is missing, `price` | nothing |
| 2 | shop | writes both fields | the workers have had *one more release* that still reads both |
| 3 | shop | writes only `price_cents` | two days have passed since step 2 was on all servers |
| 4 | workers | read only `price_cents` | |

Try to break it. After step 1 and after step 2, either team may go back, and nothing happens. A message with both fields can be read by every version, and the workers of step 1 can read the old messages, too. The wait before step 3 is the part that people forget. Without it, the workers' way back leads to a version that knows only `price`, and it can't read what the shop writes from step 3 on. So step 3 is the one-way door for that old version: it can never run again. The shop itself can still go back to writing both, and that harms nobody. Step 4 is cleaning up. Before it, the last message with `price` alone must be gone from the queue, and the shop must not be able to return to a version that writes `price` alone. Since step 3, its way back leads to "writes both", so that holds. If the workers put their results into a second queue, turn the table around for that one.

### Step 9: A few customers first

Tests don't find everything. Customers do, but not all of them have to help you. Give the new version to one server of a hundred, and watch it. If it makes more errors than the others, or if it is slower, take it back. This is called a **canary**. Miners once took these birds into the mine, because a canary notices bad air before people do.

Don't forget the time. A version that asks the database without an index may be thirty times slower, and it doesn't make a single error. With 1 of 100 servers, nobody complains. With all of them, the database goes down.

How long do you have to watch? Longer than most people think.

| No error among | So fewer than about |
| --- | --- |
| 300 requests | 1 in 100 go wrong |
| 3,000 requests | 1 in 1,000 go wrong |
| 30,000 requests | 1 in 10,000 go wrong |

The rule is *3 ÷ requests*. If 1 in 100 goes wrong, then 300 requests bring 3 errors on average, and only one time in twenty none at all.

Often some errors are normal, say 1 in 1,000. Then compare the canary with the other servers, in the same minutes. Ten times as many errors show up within 1,000 requests. To see that errors have doubled, you need about 40,000 (exercise 4).

And when do you stop? Have the rule ready before you begin, or you will argue about it while the errors come in. From the other servers, you know how many errors to expect in so many requests. Chance moves that number up and down by about its square root. So stop if the canary shows more than *expected + 3 × the root of expected*. After 10,000 requests with 1 error in 1,000, you expect 10, and you stop above 10 + 3 × 3.2, which is from 20 errors on. A good version nearly never gets there, if you look once. Each further look is another chance to be unlucky, so look at a few fixed counts and not every minute. The third case under [Find it yourself](#find-it-yourself) has the numbers. Do the same sum for the time: write down how slow the slowest request in a hundred may be.

And some things a canary never shows: a memory that fills up in three days, the report on the first of the month, and everything that only happens if *all* servers run the new version. It also doesn't show, on itself, what it does to the *old* servers. That is [the second pitfall](#the-new-version-looks-healthy-who-reads-what-it-writes). So go on in stages: one server, 10%, half, all, with a pause after each one.

{% include drill.html id="ds-change-canary" %}

### Step 10: A switch in the program

An update takes minutes, and so does the way back. A **feature switch** is faster. The new way is already in the program, but it is turned off.

```python
if switch_is_on("show cents"):
    show(order.cents / 100)
else:
    show(order.price)
```

Turn it on for your own team first, then for 1% of the customers, then for all. If something goes wrong, turn it off. That takes seconds. It must always be the *same* 1%, or a customer sees another shop with every click. In exercise 8, you build `switch_is_on`. It is one line.

But don't think that there is no in-between now. Each server looks at the switch every few seconds, and not all at the same moment. For this time, both ways run side by side again. A switch makes the in-between short. It doesn't remove it, so the small steps from above are still needed.

And there are changes for which the switch is a date. A new tax rate on January 1 is not an update at midnight. The program has known both rates since November, and the day of the order says which one is right.

### Step 11: Move the data to another machine

The database is full. It has to move to a bigger machine, and orders keep coming. It is the same thought again: for a while, there are two places.

1. **Copy.** 1 TB at 50 MB a second takes 5.6 hours. All this time, customers write to the *old* place, 2 MB a second.
2. **Catch up.** In 5.6 hours, 40 GB have changed. Copy these. It takes 13 minutes, and in the meantime, 1.6 GB change. Copy these, too. Each time, it is 25 times less.
3. **Stop for a moment.** When the rest takes less than a second, refuse to write, and copy the rest.
4. **Change over.** From now on, the new place takes the orders, and the old one refuses them.

How do you know *which* 40 GB have changed? The database writes it down anyway, in its own [log](/distributed-systems/scaling/the-log/). Remember the place in the log at which the copying began, and afterwards, play everything from there. The new machine does the same as a [follower](/distributed-systems/replication/leader-follower/), so in practice, you often make it one, and change over when it has caught up.

And how do you know that nothing is missing? In the pause, there is only time for one question: have both places arrived at the same entry of the log? Reading everything takes 5.6 hours. So do that *before* the pause, while customers go on writing. Take portions of 1,000 rows, and compute a checksum of each one in both places, which is a short number made from all of its content. Where they differ, look again a minute later. Perhaps somebody was just changing it.

Don't forget the second half of the last point. There is always a server that hasn't heard of the move. If the old place still says yes to it, its orders are lost. This is the client that fell asleep, from [Locks and Leases](/distributed-systems/consensus/locks-and-leases/). It isn't enough to tell everybody the new address. The old place has to say *no*.

### A real one: 45 minutes in August

Knight Capital was one of the largest traders of American shares. In its program, there was an old function that nobody had used for nine years, and a switch that turned it on. In the summer of 2012, the engineers added a new function. For this one, they used the *same switch*, because the old function would disappear with the update.

There were eight servers. A technician updated them by hand over several days, and missed one. Nobody checked.

On August 1, the first orders with the switch came in. Seven servers did the new thing. The eighth woke up the old function, and that one bought and sold, on and on. The engineers saw that something was wrong since the update. So they went back to the old version, on the seven good servers. Now all eight ran the old function.

After 45 minutes, the company had made four million trades that nobody wanted, and [lost more than 460 million dollars](https://www.sec.gov/news/press-release/2013-222). Within a year, a competitor had bought it.

You know all the parts of this story. An old name got a new meaning. Nobody asked each server which version it runs. And before going back, nobody asked whether the old version could live with today's data.

### Settings are changes, too

On November 18, 2025, a large part of the web showed an error page. [Cloudflare](https://blog.cloudflare.com/18-november-2025-outage/), which stands in front of millions of websites, had changed a permission in a database. Because of that, a small file with settings became twice as long. Within minutes, it went to *all* machines, and the program on them couldn't read a file of that length. In June of the same year, a setting with empty fields went to all regions of [Google's cloud](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW) within seconds. The program there wasn't prepared for empty fields.

Nobody had updated a program on those two days. The programs had gone through all the stages, long before. The settings went everywhere at once. Since 2026, Cloudflare [sends out its settings in stages](https://blog.cloudflare.com/code-orange-fail-small-complete/) as well.

What do you build so that it doesn't happen to you? Four things, and the first two are a few lines in every program that reads settings.

```python
# This one stands alone.
import json

ALLOWED = {"open_files": (1024, 1_000_000), "workers": (1, 256)}


def wrong_with(new: dict) -> list[str]:
    """Everything that is wrong with these settings. Empty means fine."""
    wrong = []
    for name, (low, high) in ALLOWED.items():
        value = new.get(name)
        if not isinstance(value, int) or not low <= value <= high:
            wrong.append(f"{name} = {value!r}, allowed is {low} to {high}")
    return wrong


class Settings:
    def __init__(self, first: dict):
        self.good = first                   # the last ones that were fine

    def take(self, text: str) -> None:
        try:
            new = json.loads(text)
            wrong = wrong_with(new)
        except ValueError:
            wrong = ["can't be read"]
        if wrong:
            print("  refused:", "; ".join(wrong))
        else:
            self.good = new
        print("  working with", self.good)


settings = Settings({"open_files": 4096, "workers": 16})
for text in ('{"open_files": 8192, "workers": 16}',
             '{"open_files": 409, "workers": 16}',
             '{"open_files": 8192, "workers": 16',
             '{"open_files": 8192}'):
    print("new settings:", text)
    settings.take(text)
```

```text
new settings: {"open_files": 8192, "workers": 16}
  working with {'open_files': 8192, 'workers': 16}
new settings: {"open_files": 409, "workers": 16}
  refused: open_files = 409, allowed is 1024 to 1000000
  working with {'open_files': 8192, 'workers': 16}
new settings: {"open_files": 8192, "workers": 16
  refused: can't be read
  working with {'open_files': 8192, 'workers': 16}
new settings: {"open_files": 8192}
  refused: workers = None, allowed is 1 to 256
  working with {'open_files': 8192, 'workers': 16}
```

1. **Check before you take.** Each setting has a range that makes sense. A slip of the finger, 409 for 4096, never gets in. Run the same check where the settings are *sent*, so that the mistake is stopped before it travels.
2. **Keep the last good ones.** A server that can't use the new settings goes on with the old ones, and says so loudly. Keep them in a file on its own disk, so that it finds them after a restart, even when the settings service is down.
3. **Send them in stages.** A check can't know everything. 2,000 open files are allowed, and may still be too few for this program. So settings go the way of a new version: one server, look, ten servers, look, all. And "look" means the canary rule from Step 9, with the same numbers.
4. **The way back must not need the thing that is broken.** If the tool that changes settings runs on the servers that the settings have just broken, taking it back takes as long as the outage. Keep it somewhere else, and try the way back on a normal day. [Overload](/distributed-systems/operations/overload/#step-9-the-way-out) asks the same of the switch at the front door.

### Seven questions before a change

1. Where do old and new meet?
2. Can each of them read what the other one writes?
3. What is the oldest thing that can still turn up?
4. How will I notice that it goes wrong, and after how many requests?
5. How do I get back? After which step is that over?
6. Who gets it first?
7. How much reserve is left while one part is missing?

If you can answer all seven, the change is boring. That is what you want.

## What people get wrong

- **"All tests are green."** They test each version alone. Test the pair. Let the old version work on a table into which the new one has written.
- **"We can always go back."** The program can. What it has written in the meantime stays.
- **"It is only a setting."** A setting is a change, and often the fastest one that you have.
- **"We do it at night, then nobody notices."** At night, you don't notice it either. In the morning, everybody comes at once, and you are asleep. Update when those who can repair it are awake.
- **"We have two complete sets of servers and change over in one second, so there is no in-between."** This is called *blue-green*. It is good, because the way back is short. But both sets use the same table, the same queue and the same cookies.
- **"We update rarely, so we have little risk."** Then there are a hundred changes in one update. If it goes wrong, which one was it? And you can only take back all hundred.
- **"Our program doesn't use this column any more, so it can go."** Perhaps a report does, or a script, or another team. Look into the log of the database before you drop it.

## Try it yourself

{% include viz.html type="change-live" %}

After each of your steps, customers come. Each server saves one order, and shows all the others.

1. Take the direct way. Add the column, and update all servers to V4. How many customers notice it?
2. **Reset**, and do it as in the problem at the top of this page: add the column, copy, update all to V4, drop the old column. What is lost for ever?
3. **Reset.** Now find a way on which nobody notices anything.
4. There is one that needs only 14 steps. Where can you save a step?
5. **Reset.** Bring all servers to V3 without trouble. Then a mistake is found, and you want to go back to V1. Does anybody notice? Now try the same after one server has run V4.

<details class="check" markdown="1">
<summary>What you should see</summary>

- **Step 1.** The first V4 is enough for trouble in both directions: V4 can't find cents in the old orders, and the others can't find a price in its new one. When all four run V4, 16 customers have noticed it.
- **Step 2.** While the servers are updated one by one, those with V1 go on saving orders without cents. When the column `price` is dropped, the prices of 10 orders are gone. No version can bring them back.
- **Step 3.** The six steps from above, with four servers each: 1 + 4 + 1 + 4 + 4 + 1 = 15.
- **Step 4.** The last server that runs V2 may go to V4 directly. V2 and V4 don't get along, but after this step, no V2 is left. What counts is who is there *at the same time*, and not the number of the version.
- **Step 5.** From V3, nobody notices anything on the way back. V4 has saved an order without a price, and V2 and V1 can't show it.

</details>

## Build it by hand

You will build a program that finds the safe way by itself. It has never heard of "expand and contract". It only knows what a customer would notice, and it tries all steps in every order.

### Build 1: Versions and shops

```python
from collections import deque
from collections.abc import Callable, Iterator
from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Version:
    name: str
    reads: tuple[str, ...]  # it looks into these columns, until it finds a price
    writes: frozenset[str]  # it fills in these columns for a new order


OLD, NEW, BOTH = frozenset({"price"}), frozenset({"cents"}), frozenset({"price", "cents"})
V1 = Version("V1", ("price",), OLD)
V2 = Version("V2", ("price",), BOTH)
V3 = Version("V3", ("cents",), BOTH)
V4 = Version("V4", ("cents",), NEW)
VERSIONS = [V1, V2, V3, V4]


@dataclass(frozen=True)
class Shop:
    servers: tuple[Version, ...]  # which version does each server run?
    columns: frozenset[str]  # which columns does the table have?
    orders: frozenset[frozenset[str]]  # which kinds of orders are in it? Kind: the filled columns
```

A version is only what it reads and what it writes. The state of the shop needs three things: the version on each server, the columns, and the *kinds* of orders in the table. A million orders with only a price are one kind.

Everything is `frozen`, so that a whole shop can be the key of a dictionary. You will need that in Build 4.

### Build 2: What happens in an hour, and who notices?

```python
def an_hour_later(shop: Shop) -> Shop:
    """Every server has written new orders."""
    return Shop(shop.servers, shop.columns, shop.orders | {v.writes for v in shop.servers})


def trouble(shop: Shop) -> str | None:
    """What does a customer notice in this state? None means: nothing."""
    for version in shop.servers:
        for column in (*version.reads, *sorted(version.writes)):
            if column not in shop.columns:
                return f"{version.name} uses the column {column}, and there is none"
        for order in shop.orders:
            if not order & set(version.reads):
                return f"{version.name} finds an order without {version.reads[0]}"
    return None
```

`trouble` is the heart of the program. It asks two questions about each server. Does it use a column that doesn't exist? Is there an order that it can't show? If both answers are no for all servers, the shop is fine, even if it looks like a mess from inside.

### Build 3: What could you do next?

```python
def moves(shop: Shop) -> Iterator[tuple[str, Shop]]:
    """Everything that you could do next: change the table, or update one server."""
    servers, columns, orders = shop.servers, shop.columns, shop.orders
    if "cents" not in columns:
        yield "add the column cents", Shop(servers, BOTH, orders)
    if columns == BOTH:
        copied = frozenset(o | NEW if "price" in o else o for o in orders)
        yield "copy price to cents", Shop(servers, columns, copied)
        yield "drop the column price", Shop(servers, NEW, frozenset(o - OLD for o in orders))
    for old in sorted(set(servers)):
        rest = list(servers)
        rest.remove(old)
        for new in VERSIONS:
            if new != old:
                after = tuple(sorted([*rest, new]))
                yield f"{old.name} -> {new.name}", Shop(after, columns, orders)
```

These are the buttons of the visual above. Note that all kinds of nonsense are allowed here: dropping a column that is still needed, or going from V4 back to V1. The program doesn't know that this is nonsense.

### Build 4: The shortest safe way

```python
def safe_way(start: Shop, arrived: Callable[[Shop], bool]) -> list[str] | None:
    """The shortest way on which no customer ever notices anything. Nearest states first."""
    way_to: dict[Shop, list[str]] = {start: []}
    line = deque([start])
    while line:
        shop = line.popleft()
        if arrived(shop):
            return way_to[shop]
        for what, after in moves(shop):
            after = an_hour_later(after)
            if after not in way_to and trouble(after) is None:
                way_to[after] = [*way_to[shop], what]
                line.append(after)
    return None
```

This is [breadth-first search](/algorithms/graph/traversals-bfs-dfs/). It looks at all shops that are one step away, then at those with two steps, and so on. A shop with trouble is never entered. So if it arrives, it has found the shortest of all ways on which nobody notices anything.

### Build 5: From V1 to V4

```python
start = Shop((V1,) * 4, OLD, frozenset({OLD}))
goal = Shop((V4,) * 4, NEW, frozenset({NEW}))

print("directly")
shop = start
for what in ("add the column cents", "V1 -> V4"):
    shop = an_hour_later(dict(moves(shop))[what])
    print(f"   {what:23} {trouble(shop) or 'fine'}")

way = safe_way(start, lambda shop: shop == goal)
assert way is not None
print(f"the safe way has {len(way)} steps")
for what in dict.fromkeys(way):
    print(f"   {what:23} {way.count(what)} x")
```

### Check it

- The direct way fails with the first server: "V1 finds an order without price".
- The safe way has 14 steps, and it is the one from Step 6: add, V2, copy, V3, V4, drop. Nobody has told the program.
- Look at the line `V2 -> V4`. The program has found the shortcut that you were looking for in the visual. In practice, do it without the shortcut. Three clean updates are easier to follow.
- For 1, 2 and 10 servers, it needs 5, 8 and 32 steps.
- Break it on purpose: take `V3` out of `VERSIONS`. The search returns `None`, and the `assert` stops the program. With V1, V2 and V4 alone, there is *no* safe way, in whatever order you do it.
- Copy too early. Play the steps "add the column cents", "V1 -> V2", "copy price to cents", three times "V1 -> V2", and then "V2 -> V3" by hand, as in the direct way. The trouble comes with the last one: "V3 finds an order without cents".

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Two updates instead of three.** Invent a version with which you get from V1 to V4 in only two updates. Put it into `VERSIONS` instead of V2 and V3, and let the search try it. (11 steps)
2. **Up to where can you go back?** Follow the safe way. After each step, let the search look for a way back to V1 on all servers. (After each V3, there is one. After the first V4, there is none)
3. **Who goes first?** Now it is a queue and not a table. Two servers write jobs into it, and two workers read them. The field `price` shall become `cents`. Let the search find the order. (Workers, shop, wait until the line is empty, workers again: 7 steps)
4. **How long does the canary have to sing?** Normally, 1 of 1,000 requests fails. After *n* requests, you expect *n* ÷ 1,000 errors. Stop the update if there are more than that, plus three times the square root of it. How often does this stop a good version, one with twice as many errors, and one with ten times as many? Try 100 to 100,000 requests. (At 1,000 requests: 0%, 5% and 97%. At 40,000: 0%, 99% and 100%)
5. **How long does it take to move?** Work out Step 11 for 1 TB that is copied at 50 MB a second. Customers change 2, 10, 40 or 60 MB a second. When is the rest small enough for a pause of less than a second? (After 5.8, 6.9 and 27.8 hours. With 60, never)
6. **Something that you can't copy.** A shop stores passwords as an old, weak hash (SHA-1). It wants a strong one (scrypt). (A *hash* is a fingerprint. You can work it out from the password, but not the other way round. So a thief who steals the table has to guess, one password after the other. With SHA-1, a computer makes billions of guesses a second. scrypt is slow on purpose, and needs a lot of memory.) Nobody knows the passwords, so nobody can copy them into the new form. Write a login that moves everybody over. What do you do with those who don't come back for years? (On the first evening, no weak hash is left in the table)
7. **A goodbye with an end.** A server says goodbye while two orders are inside. One takes half a second, the other one a minute. Wait for one second at most. (The first one gets its answer, and one is cut off)
8. **A switch for 1%.** Build `switch_is_on(name, customer)`. It is on for 1 of 100 customers, always for the same ones. If you turn it up to 10%, those of the first 1% must stay in. And another switch must hit other customers, or the same poor people try out everything. (Of 100,000 customers, about 1,000, and then about 10,000. About 10 of them meet both switches at 1%)
9. **Orders that change.** Teach the search that a server can also *change* an order. If it doesn't fill in a column, the old number is left there. Is there a safe way if you copy only where the cents are missing? And if you copy wherever the two don't fit? (No. And yes, with 14 steps)

<details class="check" markdown="1">
<summary>Hints: where do you begin?</summary>

- **Exercise 1.** `reads` is a tuple, and `trouble` is happy if *one* of these columns is filled. So a version may look into two columns, one after the other.
- **Exercise 2.** `safe_way` takes a function that says whether you have arrived. Here, that is "all servers run V1", whatever the table looks like. The steps are played as in the direct way: `dict(moves(shop))[what]`.
- **Exercise 3.** `safe_way` can stay as it is. It needs a new state, and new versions of `an_hour_later`, `trouble` and `moves`. Now there are writers that read nothing, and readers that write nothing. One of the moves is "wait until the line is empty".
- **Exercise 4.** You don't have to throw 100,000 dice for each try. Errors come by chance, like the customers on [Waiting and Capacity](/distributed-systems/operations/waiting-and-capacity/), on average one in every 1,000 requests. `random.expovariate(0.001)` tells you how many requests it takes until the next one. Jump from error to error.
- **Exercise 5.** A loop with one number, `todo`. What is there to do after a round? The time of this round × what customers change per second.
- **Exercise 6.** Python has `hashlib.scrypt`. Store the kind of the hash next to it. `salt` is a random number that is stored next to it, so that two people with the same password don't have the same hash. The other numbers, `n=2**14, r=8, p=1`, say how much work and memory one guess costs. For those who don't come back: what do you know about them, although you don't know their password?
- **Exercise 7.** Count how many are inside, with a lock. `process_request_thread` is the method that runs once for each request.
- **Exercise 8.** `hashlib.sha256` turns a text into a large number, always into the same one. What has to be in the text, so that two switches don't hit the same people?
- **Exercise 9.** So far, a kind of order is a set of columns, `{"price", "cents"}`. Now each column is either right or out of date: `{("price", "right"), ("cents", "old")}`. Change `an_hour_later`, `trouble` and the copying in `moves`.

</details>

<details class="check" markdown="1">
<summary>Solution 1: two updates instead of three</summary>

```python
# Goes below the program from "In code".
# This one looks for the cents, and if there are none, for the price.
VC = Version("VC", ("cents", "price"), BOTH)
VERSIONS[:] = [V1, VC, V4]

if __name__ == "__main__":
    start = Shop((V1,) * 4, OLD, frozenset({OLD}))
    goal = Shop((V4,) * 4, NEW, frozenset({NEW}))
    way = safe_way(start, lambda shop: shop == goal)
    assert way is not None
    print(len(way), "steps")
    for what in dict.fromkeys(way):
        print(f"   {what:23} {way.count(what)} x")
```

```text
11 steps
   add the column cents    1 x
   V1 -> VC                4 x
   copy price to cents     1 x
   VC -> V4                4 x
   drop the column price   1 x
```

The new version *writes* both columns, and it *reads* the cents if there are some, and otherwise the price. So it can show the orders of everybody: those of V1, its own, and those of V4. It takes over the jobs of V2 and V3.

Why isn't that always done? Because it isn't always so easy to say what "missing" means. If `cents` had the default 0, then an order without cents would look like a free one. And a query over the whole table, such as "all orders above 100 dollars", has to look at both columns as well.

</details>

<details class="check" markdown="1">
<summary>Solution 2: up to where can you go back?</summary>

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    start = Shop((V1,) * 4, OLD, frozenset({OLD}))
    goal = Shop((V4,) * 4, NEW, frozenset({NEW}))
    shop = start
    print(f"{'after':24}back to V1 on all servers")
    for what in safe_way(start, lambda shop: shop == goal) or []:
        shop = an_hour_later(dict(moves(shop))[what])
        back = safe_way(shop, lambda shop: shop.servers == (V1,) * 4)
        words = "there is no way" if back is None else f"{len(back)} steps"
        print(f"{what:24}{words}")
```

```text
after                   back to V1 on all servers
add the column cents    0 steps
V1 -> V2                1 steps
V1 -> V2                2 steps
V1 -> V2                3 steps
V1 -> V2                4 steps
copy price to cents     4 steps
V2 -> V3                4 steps
V2 -> V3                5 steps
V2 -> V3                6 steps
V2 -> V4                there is no way
V3 -> V4                there is no way
V3 -> V4                there is no way
V3 -> V4                there is no way
drop the column price   there is no way
```

Up to the last V3, there is a way back on which nobody notices anything, and it only needs updates of servers. With the first V4, the door closes. In the visual, you have seen why: its first order has no price.

Is it closed for ever? No. You would need the opposite copy, from `cents` to `price`, after the last V4 is gone. Add this to `moves` if you like. Then the program finds a way back from everywhere, but it is much longer. That is the price of a one-way door. You can get back, but not on a bad afternoon within five minutes.

</details>

<details class="check" markdown="1">
<summary>Solution 3: who goes first?</summary>

```python
# Goes below the program from "In code".
@dataclass(frozen=True)
class Queue:
    servers: tuple[Version, ...]  # W: write jobs into the line. R: read them
    jobs: frozenset[frozenset[str]]  # the kinds of jobs that wait in the line


NOTHING = frozenset()
VERSIONS[:] = [
    Version("R1", ("price",), NOTHING),
    Version("R2", ("cents", "price"), NOTHING),
    Version("R3", ("cents",), NOTHING),
    Version("W1", (), OLD),
    Version("W2", (), NEW),
]


def an_hour_later(line: Queue) -> Queue:
    new = {version.writes for version in line.servers if version.writes}
    return Queue(line.servers, line.jobs | new)


def trouble(line: Queue) -> str | None:
    for version in line.servers:
        for job in line.jobs:
            if version.reads and not job & set(version.reads):
                return f"{version.name} can't read a job"
    return None


def moves(line: Queue) -> Iterator[tuple[str, Queue]]:
    yield "wait until the line is empty", Queue(line.servers, NOTHING)
    for old in sorted(set(line.servers)):
        rest = list(line.servers)
        rest.remove(old)
        for new in VERSIONS:
            if new != old and new.name[0] == old.name[0]:
                after = tuple(sorted([*rest, new]))
                yield f"{old.name} -> {new.name}", Queue(after, line.jobs)


if __name__ == "__main__":
    r1, r2, r3, w1, w2 = VERSIONS
    start = Queue((r1, r1, w1, w1), frozenset({OLD}))
    way = safe_way(start, lambda line: line.servers == (r3, r3, w2, w2))
    print(*(way or ["there is no way"]), sep="\n")
```

```text
R1 -> R2
R1 -> R2
W1 -> W2
W1 -> W2
wait until the line is empty
R2 -> R3
R2 -> R3
```

Readers first, then writers. Then wait until the oldest thing is gone, and clean up. There is no copying here, because jobs disappear by themselves when somebody reads them. If you replace "wait until the line is empty" by "wait for a week", it is the plan for a log. With "wait until the cookies are out of date", it is the plan for a login.

</details>

<details class="check" markdown="1">
<summary>Solution 4: how long does the canary have to sing?</summary>

```python
# This one stands alone.
import random
from math import sqrt

NORMAL = 0.001  # 1 of 1,000 requests fails, on every day


def errors(requests: int, rate: float) -> int:
    """How many of so many requests fail, if chance decides?"""
    if requests * rate > 200:  # many: a bell curve is quick, and good enough
        return round(random.gauss(requests * rate, sqrt(requests * rate)))
    count, at = 0, random.expovariate(rate)  # which request is the next to fail?
    while at <= requests:
        count, at = count + 1, at + random.expovariate(rate)
    return count


def stops(requests: int, rate: float) -> float:
    """How often does the canary stop the update? In percent."""
    expected = requests * NORMAL
    limit = expected + 3 * sqrt(expected)
    return sum(errors(requests, rate) > limit for _ in range(20_000)) / 200


if __name__ == "__main__":
    random.seed(1)
    print("requests   nothing wrong   twice the errors   ten times")
    for requests in (100, 1_000, 10_000, 40_000, 100_000):
        same, twice, ten = (stops(requests, n * NORMAL) for n in (1, 2, 10))
        print(f"{requests:8,}{same:14.0f}%{twice:18.0f}%{ten:12.0f}%")
```

```text
requests   nothing wrong   twice the errors   ten times
     100             0%                 2%          26%
   1,000             0%                 5%          97%
  10,000             0%                53%         100%
  40,000             0%                99%         100%
 100,000             0%               100%         100%
```

Ten times as many errors are found within 1,000 requests, but twice as many need 40,000. If the canary gets 1 request a second, these are 17 minutes and 11 hours. That is why the next stage, with 10% of the customers, isn't only a formality. It finds in an hour what the first stage would find in eleven.

Look at the second column as well. A limit of three times the square root gives nearly no false alarm. If you made it stricter, you would find small mistakes earlier, but you would also stop good updates again and again, and after the third false alarm, nobody would believe the canary any more.

</details>

<details class="check" markdown="1">
<summary>Solution 5: how long does it take to move?</summary>

```python
# This one stands alone.
def move(size: float, copy: float, changes: float, pause: float = 1.0) -> str:
    """Sizes in megabytes, copy and changes in megabytes per second."""
    todo, seconds, copies = size, 0.0, 0
    while todo / copy > pause:
        if copies == 1000:
            return "never"
        took = todo / copy
        seconds, copies = seconds + took, copies + 1
        todo = min(size, took * changes)  # what has changed in the meantime
    return f"{copies:2} copies, {seconds / 3600:4.1f} hours, pause {todo / copy:.2f} seconds"


if __name__ == "__main__":
    for changes in (2, 10, 40, 60):
        print(f"{changes:2} MB a second:", move(1_000_000, copy=50, changes=changes))
```

```text
 2 MB a second:  4 copies,  5.8 hours, pause 0.05 seconds
10 MB a second:  7 copies,  6.9 hours, pause 0.26 seconds
40 MB a second: 45 copies, 27.8 hours, pause 0.87 seconds
60 MB a second: never
```

Only one number counts: *changes ÷ copying speed*. With 2 of 50, each round is 25 times shorter than the last one. With 40 of 50, it is only a fifth shorter, so there are 45 rounds. With 60 of 50, customers write faster than you copy, and each round is longer than the last. Then you have to copy faster, or slow the customers down.

You have met this number before. It is *busy ÷ free* from [Waiting and Capacity](/distributed-systems/operations/waiting-and-capacity/): how long does a line need to disappear while new customers come?

</details>

<details class="check" markdown="1">
<summary>Solution 6: something that you can't copy</summary>

```python
# This one stands alone.
import hashlib
import os


def old_hash(password: str) -> bytes:
    return hashlib.sha1(password.encode()).digest()


def new_hash(secret: bytes, salt: bytes) -> bytes:
    return hashlib.scrypt(secret, salt=salt, n=2**14, r=8, p=1)


class Accounts:
    def __init__(self, passwords: dict[str, str]):
        self.table = {n: ("old", b"", old_hash(p)) for n, p in passwords.items()}

    def login(self, name: str, password: str) -> bool:
        kind, salt, stored = self.table[name]
        if kind == "old":
            good = old_hash(password) == stored
        elif kind == "wrapped":  # the new hash of the old hash
            good = new_hash(old_hash(password), salt) == stored
        else:
            good = new_hash(password.encode(), salt) == stored
        if good and kind != "new":  # now the password is known, for a moment
            salt = os.urandom(16)
            self.table[name] = ("new", salt, new_hash(password.encode(), salt))
        return good

    def wrap(self) -> None:
        for name, (kind, _, stored) in self.table.items():
            if kind == "old":
                salt = os.urandom(16)
                self.table[name] = ("wrapped", salt, new_hash(stored, salt))

    def kinds(self) -> str:
        return " ".join(f"{name}:{row[0]}" for name, row in self.table.items())


if __name__ == "__main__":
    accounts = Accounts({"Ada": "tea", "Ben": "rain", "Eve": "moon"})
    print(accounts.login("Ada", "tea"), "", accounts.kinds())
    accounts.wrap()
    print("wrapped", accounts.kinds())
    print(accounts.login("Ben", "rain"), "", accounts.kinds())
    print(accounts.login("Eve", "sun"), accounts.kinds())
```

```text
True  Ada:new Ben:old Eve:old
wrapped Ada:new Ben:wrapped Eve:wrapped
True  Ada:new Ben:new Eve:wrapped
False Ada:new Ben:new Eve:wrapped
```

At the login, the password is there for a moment, in plain text. That is the only chance to make the new hash, so each customer moves over at their next visit. Such a move is called *lazy*.

But the oldest thing that can still turn up is a customer who comes back after five years. Until then, their bad hash would stay in the table, and exactly those hashes are what a thief wants. So wrap them: make the new hash *of the old hash*. For that, you don't need the password. From the first evening on, no bad hash is left in the table, and the form is still three kinds: old, wrapped, new. When there is no row with "old" any more, that branch can go.

</details>

<details class="check" markdown="1">
<summary>Solution 7: a goodbye with an end</summary>

```python
# This one stands alone.
import http.client
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        time.sleep(float(self.path[1:]))  # /0.5 takes half a second
        self.send_response(200)
        self.end_headers()

    def log_message(self, *args) -> None:
        pass


class Shop(ThreadingHTTPServer):
    daemon_threads = True  # the end of the program cuts off whoever is inside
    inside = 0
    lock = threading.Lock()

    def process_request_thread(self, request, client_address) -> None:
        with self.lock:
            self.inside += 1
        try:
            super().process_request_thread(request, client_address)
        finally:
            with self.lock:
                self.inside -= 1

    def goodbye(self, patience: float) -> int:
        """Returns how many requests were cut off."""
        self.shutdown()  # nobody new
        end = time.monotonic() + patience
        while self.inside and time.monotonic() < end:
            time.sleep(0.01)
        return self.inside


def order(port: int, seconds: float) -> None:
    connection = http.client.HTTPConnection("127.0.0.1", port)
    connection.request("GET", f"/{seconds}")
    connection.getresponse()
    print(f"the order of {seconds} seconds got its answer")


if __name__ == "__main__":
    shop = Shop(("127.0.0.1", 0), Handler)
    threading.Thread(target=shop.serve_forever).start()
    for seconds in (0.5, 60):
        place = (shop.server_port, seconds)
        threading.Thread(target=order, args=place, daemon=True).start()
    time.sleep(0.2)
    print("goodbye. Cut off after 1 second:", shop.goodbye(patience=1))
```

```text
the order of 0.5 seconds got its answer
goodbye. Cut off after 1 second: 1
```

The first order is finished, and the second one is cut off. Whoever placed it sees an error, and doesn't know whether the order has gone through. So the shop must be able to take the same order twice without delivering twice. That is the key from [Retries and Idempotency](/distributed-systems/foundations/retries-and-idempotency/).

The patience should be a little shorter than what the platform gives you. In Kubernetes, `SIGKILL` comes after 30 seconds. With 25, you still have time to write down who was cut off.

</details>

<details class="check" markdown="1">
<summary>Solution 8: a switch for 1%</summary>

```python
# This one stands alone.
from hashlib import sha256

# At work, this is a table that each server reads every few seconds.
percent = {"show cents": 1, "new search": 1}


def switch_is_on(name: str, customer: str) -> bool:
    mixed = sha256(f"{name}:{customer}".encode()).digest()
    return int.from_bytes(mixed[:8], "big") % 100 < percent.get(name, 0)


if __name__ == "__main__":
    customers = [f"customer-{n}" for n in range(100_000)]
    first = {c for c in customers if switch_is_on("show cents", c)}
    other = {c for c in customers if switch_is_on("new search", c)}
    percent["show cents"] = 10
    later = {c for c in customers if switch_is_on("show cents", c)}
    print(f"1%: {len(first)}, 10%: {len(later)}")
    print("all of the first ones are still in:", first <= later)
    print("in both switches:", len(first & other))
    print("a switch that nobody knows:", switch_is_on("free beer", "Ada"))
```

```text
1%: 1019, 10%: 9881
all of the first ones are still in: True
in both switches: 8
a switch that nobody knows: False
```

Each customer has a fixed number from 0 to 99, and the switch is on for all numbers below the limit. If the limit rises, nobody drops out. Nothing has to be stored for each customer, and all servers come to the same result without asking each other. The name of the switch is in the text, so that everybody gets another number for each switch.

A switch that nobody knows is *off*. If the table can't be read, the old way goes on. And when the new way is on for everybody, take the switch and the old way out of the program. Knight Capital had forgotten one for nine years.

On the [page before](/distributed-systems/operations/overload/#two-more-protections-in-real-code), the same idea stood at the front door and turned customers away. There, `crc32` was good enough. With two switches, it isn't. We tried it, and 32 customers met both of them instead of 10. `crc32` was made to find broken messages, not to mix.

</details>

<details class="check" markdown="1">
<summary>Solution 9: orders that change</summary>

```python
# Goes below the program from "In code".
def saved_by(version: Version, before: frozenset = frozenset()) -> frozenset:
    """An order after this version has saved it. `before`: what it was like."""
    left_over = {column for column, _ in before} - version.writes
    return frozenset({(column, "right") for column in version.writes}
                     | {(column, "old") for column in left_over})


def an_hour_later(shop: Shop) -> Shop:
    """Every server has written new orders, and changed some of each kind."""
    orders = set(shop.orders)
    for version in shop.servers:
        orders.add(saved_by(version))
        orders |= {saved_by(version, order) for order in shop.orders}
    return Shop(shop.servers, shop.columns, frozenset(orders))


def trouble(shop: Shop) -> str | None:
    for version in shop.servers:
        shows = version.reads[0]
        if not {shows, *version.writes} <= shop.columns:
            return f"{version.name} uses a column that isn't there"
        for order in shop.orders:
            if (shows, "right") not in order:
                return f"{version.name} shows no price, or an old one"
    return None


moves_before = moves
only_missing = True


def copied(order: frozenset) -> frozenset:
    price, cents = (dict(order).get(column) for column in ("price", "cents"))
    if price is None or (only_missing and cents):
        return order
    return frozenset({("price", price), ("cents", price)})


def moves(shop: Shop) -> Iterator[tuple[str, Shop]]:
    for what, after in moves_before(shop):
        if what.startswith("copy"):
            orders = frozenset(copied(order) for order in shop.orders)
            after = Shop(shop.servers, BOTH, orders)
        elif what.startswith("drop"):
            after = Shop(shop.servers, NEW, frozenset(
                frozenset(part for part in order if part[0] == "cents")
                for order in shop.orders))
        yield what, after


if __name__ == "__main__":
    start = Shop((V1,) * 4, OLD, frozenset({saved_by(V1)}))
    for only_missing in (True, False):
        way = safe_way(start, lambda shop: shop.servers == (V4,) * 4
                       and shop.columns == NEW)
        print("copy where cents is missing:" if only_missing
              else "copy where they don't fit:  ",
              f"{len(way)} steps" if way else "there is no safe way")
```

```text
copy where cents is missing: there is no safe way
copy where they don't fit:   14 steps
```

The recipe that most people know loses data as soon as orders can change, and the search proves it: whatever you do, and in whatever order, a V3 finds an order with old cents. One word in the copying makes the difference.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a version:   what it reads, what it writes
a shop:      the version of each server, the columns, the kinds of orders

trouble in a shop
    some server uses a column that is not there, or
    some server meets an order in which everything is empty that it reads

safe way from start to goal
    line of shops to look at = [start]
    repeat
        take the next shop from the line
        is it the goal?    done
        for everything that you could do next
            let an hour pass: each server adds its kind of order
            seen before, or trouble?    forget it
            otherwise                   put it into the line
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque
from collections.abc import Callable, Iterator
from dataclasses import dataclass


@dataclass(frozen=True, order=True)
class Version:
    name: str
    reads: tuple[str, ...]  # it looks into these columns, until it finds a price
    writes: frozenset[str]  # it fills in these columns for a new order


OLD, NEW, BOTH = frozenset({"price"}), frozenset({"cents"}), frozenset({"price", "cents"})
V1 = Version("V1", ("price",), OLD)
V2 = Version("V2", ("price",), BOTH)
V3 = Version("V3", ("cents",), BOTH)
V4 = Version("V4", ("cents",), NEW)
VERSIONS = [V1, V2, V3, V4]


@dataclass(frozen=True)
class Shop:
    servers: tuple[Version, ...]  # which version does each server run?
    columns: frozenset[str]  # which columns does the table have?
    orders: frozenset[frozenset[str]]  # which kinds of orders are in it? Kind: the filled columns


def an_hour_later(shop: Shop) -> Shop:
    """Every server has written new orders."""
    return Shop(shop.servers, shop.columns, shop.orders | {v.writes for v in shop.servers})


def trouble(shop: Shop) -> str | None:
    """What does a customer notice in this state? None means: nothing."""
    for version in shop.servers:
        for column in (*version.reads, *sorted(version.writes)):
            if column not in shop.columns:
                return f"{version.name} uses the column {column}, and there is none"
        for order in shop.orders:
            if not order & set(version.reads):
                return f"{version.name} finds an order without {version.reads[0]}"
    return None


def moves(shop: Shop) -> Iterator[tuple[str, Shop]]:
    """Everything that you could do next: change the table, or update one server."""
    servers, columns, orders = shop.servers, shop.columns, shop.orders
    if "cents" not in columns:
        yield "add the column cents", Shop(servers, BOTH, orders)
    if columns == BOTH:
        copied = frozenset(o | NEW if "price" in o else o for o in orders)
        yield "copy price to cents", Shop(servers, columns, copied)
        yield "drop the column price", Shop(servers, NEW, frozenset(o - OLD for o in orders))
    for old in sorted(set(servers)):
        rest = list(servers)
        rest.remove(old)
        for new in VERSIONS:
            if new != old:
                after = tuple(sorted([*rest, new]))
                yield f"{old.name} -> {new.name}", Shop(after, columns, orders)


def safe_way(start: Shop, arrived: Callable[[Shop], bool]) -> list[str] | None:
    """The shortest way on which no customer ever notices anything. Nearest states first."""
    way_to: dict[Shop, list[str]] = {start: []}
    line = deque([start])
    while line:
        shop = line.popleft()
        if arrived(shop):
            return way_to[shop]
        for what, after in moves(shop):
            after = an_hour_later(after)
            if after not in way_to and trouble(after) is None:
                way_to[after] = [*way_to[shop], what]
                line.append(after)
    return None


if __name__ == "__main__":
    start = Shop((V1,) * 4, OLD, frozenset({OLD}))
    goal = Shop((V4,) * 4, NEW, frozenset({NEW}))

    print("directly")
    shop = start
    for what in ("add the column cents", "V1 -> V4"):
        shop = an_hour_later(dict(moves(shop))[what])
        print(f"   {what:23} {trouble(shop) or 'fine'}")

    way = safe_way(start, lambda shop: shop == goal)
    assert way is not None
    print(f"the safe way has {len(way)} steps")
    for what in dict.fromkeys(way):
        print(f"   {what:23} {way.count(what)} x")
```

</div>
</div>

Output:

```text
directly
   add the column cents    fine
   V1 -> V4                V1 finds an order without price
the safe way has 14 steps
   add the column cents    1 x
   V1 -> V2                4 x
   copy price to cents     1 x
   V2 -> V3                3 x
   V2 -> V4                1 x
   V3 -> V4                3 x
   drop the column price   1 x
```

## At work: the same change, on a real table

Four threads are the servers now, and `sqlite3` holds the orders. All the time, new orders come in, some of them are changed, and others are shown. The program knows the right price of every order, so it can tell what a customer would notice. This shop lives for a few seconds in a temporary folder, so `PRAGMA synchronous = NORMAL` tells SQLite not to wait for the disk after every write. With real orders, think twice about that line: after a power cut the last writes can be missing.

```python
# This one stands alone.
import random
import sqlite3
import tempfile
import threading
import time
from pathlib import Path

VERSIONS = {  # what each version shows to the customer, and what it fills in
    "V1": ("price", ["price"]),
    "V2": ("price", ["price", "cents"]),
    "V3": ("cents", ["price", "cents"]),
    "V4": ("cents", ["cents"]),
}


class Shop:
    """Four servers that take orders and show them, all the time. Each one runs a version."""

    def __init__(self, path: Path, orders: int):
        self.path, self.open = path, True
        self.wanted, self.running = ["V1"] * 4, ["V1"] * 4
        self.numbers = list(range(orders))
        self.right = {n: random.randrange(99, 9999) for n in self.numbers}  # in cents
        self.one_by_one = threading.Lock()
        self.problems: set[str] = set()
        self.db = self.connect()
        self.db.execute("PRAGMA journal_mode = WAL")  # readers don't wait for writers
        self.db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, price REAL)")
        self.db.execute("BEGIN")
        for order, cents in self.right.items():
            self.db.execute("INSERT INTO orders VALUES (?, ?)", (order, cents / 100))
        self.db.execute("COMMIT")
        self.threads = [
            threading.Thread(target=self.serve, args=(i,), daemon=True)
            for i in range(4)
        ]
        for thread in self.threads:
            thread.start()

    def connect(self) -> sqlite3.Connection:
        db = sqlite3.connect(self.path, isolation_level=None, timeout=10)
        db.execute("PRAGMA synchronous = NORMAL")  # don't wait for the disk
        return db

    def recent_order(self) -> int:
        return random.choice(self.numbers[-20:])

    def serve(self, i: int) -> None:
        db, new = self.connect(), 1_000_000 * (i + 1)
        while self.open:
            self.running[i] = self.wanted[i]
            reads, writes = VERSIONS[self.running[i]]
            new += 1
            try:
                with self.one_by_one:  # so that there is always one right price
                    # A new order comes in ...
                    db.execute("INSERT INTO orders (id) VALUES (?)", (new,))
                    self.numbers.append(new)
                    self.save(db, new, writes)
                    # ... another recent one gets a new price ...
                    self.save(db, self.recent_order(), writes)
                    # ... and somebody looks at one.
                    self.look(db, self.recent_order(), reads)
            except sqlite3.Error as error:
                self.problems.add(str(error))
            time.sleep(0.001)
        db.close()

    def save(self, db: sqlite3.Connection, order: int, writes: list[str]) -> None:
        cents = self.right[order] = random.randrange(99, 9999)
        values = {"price": cents / 100, "cents": cents, "id": order}
        columns = ", ".join(f"{column} = :{column}" for column in writes)
        db.execute(f"UPDATE orders SET {columns} WHERE id = :id", values)

    def look(self, db: sqlite3.Connection, order: int, reads: str) -> None:
        row = db.execute(f"SELECT {reads} FROM orders WHERE id = ?", (order,)).fetchone()
        right = self.right[order]
        if row[0] is None:
            self.problems.add("no price")
        elif row[0] != (right if reads == "cents" else right / 100):
            self.problems.add("a wrong price")

    def update_to(self, version: str) -> None:
        for i in range(4):  # one server after the other
            self.wanted[i] = version
            while self.running[i] != version:  # is the old version really gone?
                time.sleep(0.001)
            time.sleep(0.1)

    def copy_old_orders(self, which: str, portion: int = 1000) -> None:
        # "Old" ends at the newest order of this moment. New ones keep coming.
        newest = self.db.execute("SELECT max(id) FROM orders").fetchone()[0]
        last = -1
        while last < newest:
            rows = self.db.execute(
                "SELECT id FROM orders WHERE id > ? AND id <= ?"
                " ORDER BY id LIMIT ?", (last, newest, portion)
            ).fetchall()
            first, last = rows[0][0], rows[-1][0]
            self.db.execute(
                "UPDATE orders SET cents = round(price * 100)"
                f" WHERE id BETWEEN ? AND ? AND {which}", (first, last)
            )
            time.sleep(0.001)  # let the customers through

    def close(self) -> str:
        self.open = False
        for thread in self.threads:
            thread.join()
        in_table = dict(self.db.execute("SELECT id, cents FROM orders"))
        self.db.close()
        lost = sum(in_table[n] != cents for n, cents in self.right.items())
        seen = " and ".join(sorted(self.problems)) or "nothing"
        return f"customers noticed {seen}. Lost for ever: {'some' if lost else 'no'} prices"


EMPTY = "cents IS NULL"
DOES_NOT_FIT = "cents IS NOT round(price * 100)"


def directly(shop: Shop, which: str) -> None:
    shop.db.execute("ALTER TABLE orders ADD COLUMN cents INTEGER")
    shop.copy_old_orders(which)
    shop.update_to("V4")
    shop.db.execute("ALTER TABLE orders DROP COLUMN price")


def in_small_steps(shop: Shop, which: str) -> None:
    shop.db.execute("ALTER TABLE orders ADD COLUMN cents INTEGER")
    shop.update_to("V2")
    shop.copy_old_orders(which)
    shop.update_to("V3")
    shop.update_to("V4")
    shop.db.execute("ALTER TABLE orders DROP COLUMN price")


if __name__ == "__main__":
    for name, way, which in (
        ("directly", directly, EMPTY),
        ("in small steps, and copy where cents is empty", in_small_steps, EMPTY),
        ("in small steps, and copy where they don't fit", in_small_steps, DOES_NOT_FIT),
    ):
        with tempfile.TemporaryDirectory() as folder:
            shop = Shop(Path(folder) / "shop.db", orders=20_000)
            way(shop, which)
            time.sleep(0.1)
            print(f"{name}\n   {shop.close()}")
```

```text
directly
   customers noticed a wrong price and no price. Lost for ever: some prices
in small steps, and copy where cents is empty
   customers noticed nothing. Lost for ever: some prices
in small steps, and copy where they don't fit
   customers noticed nothing. Lost for ever: no prices
```

Four things in it are worth taking along.

- **`while self.running[i] != version`.** The program doesn't believe that an update has worked. It waits until each server *says* that it runs the new version. Leave these two lines out, and once in a while the column is dropped while the last V3 is still at work. In a real shop, let every server show its version on a page such as `/version`, and ask all of them before the next step. That would have saved Knight Capital.
- **`copy_old_orders` works in portions** of 1,000, with a pause after each one. One large `UPDATE` locks out everybody who wants to write.
- **`while last < newest`.** Before it starts, the copy asks which order is the newest, and there it ends. An earlier form of this program copied "until none is left". That is a race against the customers, who never stop ordering. On a fast disk it ended at once. On a disk that needs 2 ms longer for each write, it was still copying after three minutes, because a new order had always come in in the meantime. In the small steps nothing is missing at the end, because version 2 fills in both columns of every order that comes later.
- **`cents IS NOT round(price * 100)`.** This line decides whether a price gets lost. The second way in the output does everything right, except for this. It repairs only what is empty, and a price that V1 has changed after V2 stays wrong. In our runs, about 150 of 24,000 prices were lost in this way. Look at the word *nothing* before it. Nobody has seen a wrong price while the program was running, because people look at new orders, and these are older. You would find out months later. (`IS NOT` in SQLite also finds the empty ones. In PostgreSQL, write `IS DISTINCT FROM`.) And because it finds only what doesn't fit, you can stop the copying and start it again at any time.

Notice that the database compares and copies in *one* command. If your program reads a price, computes, and writes the cents with a second command, then a customer can get in between, and you overwrite the newer price with the older one. Then the second command needs one condition more: *only if the price is still the one that I have read.*

### What stands still, and for how long?

Some changes to a table take a few milliseconds. Others stop the shop. We tried it with PostgreSQL 16 and 3 million orders. One program read all the time, and another one wrote. The table shows how long one of them had to wait at most.

| Change | Reading | Writing |
| --- | --- | --- |
| add an empty column | - | - |
| add a column with a fixed default | - | - |
| fill it with one `UPDATE` | - | 9.7 s |
| fill it in portions of 5,000 | - | - |
| `CREATE INDEX` | - | 1.0 s |
| `CREATE INDEX CONCURRENTLY` | - | - |
| `SET NOT NULL` | 0.3 s | 0.3 s |
| change the type from `int` to `bigint` | 4.5 s | 4.5 s |
| drop a column | - | - |
| add an empty column while a report runs for 5 s | 5.2 s | 5.2 s |

The last line surprises nearly everybody. Adding a column takes 5 ms, but for this moment, it needs the table for itself. So it waits until the report is done. And everybody who comes later has to wait *behind it*, even if they only want to read. The way out is one line before the change:

```sql
SET lock_timeout = '1s';
```

Now it gives up after a second, and you try again later. So nobody ever waits for longer than a second.

## At work: "please stop" and "are you ready?"

Here are four real web servers, each in its own process, a small load balancer, and 100 orders a second. All four servers are replaced, one after the other. First without care, then with an honest answer to "are you ready?", and then with a proper goodbye as well.

```python
# This one stands alone.
import http.client
import multiprocessing
import signal
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

PORTS = [8431, 8432, 8433, 8434]


class Shop(ThreadingHTTPServer):
    daemon_threads = False  # so that server_close() waits for the requests inside
    warm = False
    ready = False


class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        shop = self.server
        if self.path == "/ready":
            status = 200 if shop.ready else 503
        else:
            time.sleep(0.05)  # an order takes 50 ms
            status = 200 if shop.warm else 500
        self.send_response(status)
        self.end_headers()

    def log_message(self, *args) -> None:
        pass


def server(port: int, honest: bool, polite: bool) -> None:
    """One copy of the program, in its own process."""
    shop = Shop(("127.0.0.1", port), Handler)

    def warm_up() -> None:
        time.sleep(0.3)  # connect to the database, fill the cache
        shop.warm = shop.ready = True  # now I can work

    def goodbye(*args) -> None:
        shop.ready = False  # 1. the load balancer sees it at its next look
        threading.Timer(0.5, shop.shutdown).start()  # 2. until then, everybody is still welcome

    if polite:
        signal.signal(signal.SIGTERM, goodbye)
    if not honest:
        shop.ready = True  # "the door is open, so I am ready"
    threading.Thread(target=warm_up).start()
    shop.serve_forever()
    shop.server_close()  # 3. finish what has begun, then go


def ask(port: int, path: str) -> int:
    """Returns the status, or 0 if there is no answer."""
    connection = http.client.HTTPConnection("127.0.0.1", port, timeout=2)
    try:
        connection.request("GET", path)
        return connection.getresponse().status
    except (OSError, http.client.HTTPException):
        return 0
    finally:
        connection.close()


def update_all(honest: bool, polite: bool) -> list[int]:
    """Replaces four servers, one after the other. Returns what the customers got."""
    start = multiprocessing.get_context("spawn").Process
    servers = {port: start(target=server, args=(port, honest, polite)) for port in PORTS}
    for process in servers.values():
        process.start()
    while any(ask(port, "/ready") != 200 for port in PORTS):
        time.sleep(0.05)
    time.sleep(0.5)

    good, answers, done = list(PORTS), [], threading.Event()

    def load_balancer() -> None:
        while not done.wait(0.1):  # ten looks a second
            good[:] = [port for port in PORTS if ask(port, "/ready") == 200] or PORTS

    def customers() -> None:
        with ThreadPoolExecutor(50) as pool:
            n = 0
            while not done.wait(0.01):  # about 100 orders a second
                n += 1
                here = list(good)
                answers.append(pool.submit(ask, here[n % len(here)], "/order"))

    threads = [threading.Thread(target=f) for f in (load_balancer, customers)]
    for thread in threads:
        thread.start()
    for port in PORTS:
        servers[port].terminate()  # sends SIGTERM: "please stop"
        servers[port].join()
        time.sleep(0.2)  # install the new version
        servers[port] = start(target=server, args=(port, honest, polite))
        servers[port].start()
        while ask(port, "/ready") != 200:
            time.sleep(0.02)
    time.sleep(0.5)
    done.set()
    for thread in threads:
        thread.join()
    for process in servers.values():
        process.terminate()
        process.join()
    return [answer.result() for answer in answers]


if __name__ == "__main__":
    print("an update with ...        nobody there   not warm yet")
    for name, honest, polite in (
        ("no care at all", False, False),
        ("an honest ready", True, False),
        ("and a goodbye", True, True),
    ):
        got = update_all(honest, polite)
        print(f"{name:26}{'yes' if 0 in got else 'no':15}{'yes' if 500 in got else 'no'}")
```

```text
an update with ...        nobody there   not warm yet
no care at all            yes            yes
an honest ready           yes            no
and a goodbye             no             no
```

When we counted, 35 of 166 orders failed during the first update, 12 of 280 during the second, and none of 493 during the third. (On Windows, `terminate` ends a process without asking, so the last line looks different there.)

- **`shop.ready` is set by the program itself**, at the end of `warm_up`, and not by the fact that the door is open.
- **`threading.Timer(0.5, …)`** is the baker who has turned the sign and still serves. The load balancer looks every 0.1 seconds. Set the timer to 0, and there are lost orders again.
- **`daemon_threads = False`.** In Python's `ThreadingHTTPServer`, it is `True`, and then `server_close()` doesn't wait for anybody who is still inside.

### In Kubernetes

Kubernetes starts and replaces servers in many companies. All its words for this are old friends now.

```yaml
spec:
  strategy:
    rollingUpdate:
      maxSurge: 1          # start one more first
      maxUnavailable: 0    # nobody may be missing
  template:
    spec:
      terminationGracePeriodSeconds: 30
      containers:
        - name: shop
          readinessProbe:  # are you ready?
            httpGet: {path: /ready, port: 8080}
          livenessProbe:   # are you alive?
            httpGet: {path: /alive, port: 8080}
          lifecycle:
            preStop:       # serve on, until all have noticed
              sleep: {seconds: 5}
```

If you say nothing about the first two numbers, a quarter of the servers may be missing. And without `preStop`, the server hears "please stop" at the same moment in which the load balancers hear that it is going. Then some of them still send customers.

### Practice: a new field

{% include drill.html id="ds-change-field" %}

## Pitfalls at work

The steps above change a column while servers of two versions work side by side, and all of those servers are yours. This section is about the readers that are not: a phone app from two years ago, a partner's program, a cache that outlives the release. Each heading is a question that somebody with experience asks before any change of a form. Ask it of your own first. Then read what it finds.

### A new value in an old field. What does every old reader make of it?

**It shows itself like this.** A shop adds a third state to its orders: "on hold", for an address that has to be checked. The column keeps its name, and no meaning of an old value changes. On the first evening, customers call because the app says "delivered" and nothing has come. The partner's nightly import has stopped. And the revenue of the day is too high.

[Step 5](#step-5-two-versions-at-the-same-time) says: never give an old name a new meaning. A new *value* doesn't look like a new meaning. But every old reader was written when there were two values, and each one decided in its own way what "anything else" is.

```python
# This one stands alone.
def old_app(order: dict) -> str:
    """Two years old, on a million phones. Nobody can change it."""
    if order["status"] == "open":
        return "on its way"
    return "delivered"  # there were only two states when it was written


def partner_import(order: dict) -> str:
    """A partner's nightly program. They change it twice a year."""
    return {"open": "to do", "done": "invoice"}[order["status"]]


def report(order: dict) -> str:
    return "counts as revenue" if order["status"] != "open" else "not yet"


def new_app(order: dict) -> str:
    if order["status"] == "on hold" or order.get("hold"):
        return "waiting, the address is being checked"
    return old_app(order)


def ask(reader, order: dict) -> str:
    try:
        return reader(order)
    except KeyError as unknown:
        return f"stops with an error: {unknown}"


if __name__ == "__main__":
    ways = {
        "a third value in the old column": {"status": "on hold"},
        "the old column stays true, the new fact beside it":
            {"status": "open", "hold": "address"},
    }
    for way, order in ways.items():
        print(way)
        for reader in (old_app, partner_import, report, new_app):
            print(f"   {reader.__name__:15} {ask(reader, order)}")
```

```text
a third value in the old column
   old_app         delivered
   partner_import  stops with an error: 'on hold'
   report          counts as revenue
   new_app         waiting, the address is being checked
the old column stays true, the new fact beside it
   old_app         on its way
   partner_import  to do
   report          not yet
   new_app         waiting, the address is being checked
```

Three readers, three different mistakes, and only one of them is loud. The app has an `else` that meant "done". The partner's table of two entries stops at the third. The report asks "is it still open?", and "on hold" is not "open".

The second way writes nothing that an old reader has not seen before. The old column gets one of its **old values**, and the new fact goes **beside it**, in a field that old readers don't look at. Which old value? The one whose misreading does the least harm. An order on hold is not delivered and brings no money yet. So "open" is nearly true, and "done" would be a lie with consequences.

This is not a step on the way to something cleaner. [Step 7](#step-7-what-is-the-oldest-thing-that-can-still-turn-up) asks for the oldest thing that can still turn up, and for phone apps and partners the answer is "for years", or "we can't know". So the recipe of the page changes at its end: there is no last step that drops the old form. The old field stays true for as long as anybody reads it.

**What to do.**

1. **List the readers that you can't update**: apps on phones, partners, reports, exports, and scripts of other teams. The log of the database or of the gateway shows who really asks.
2. **For each new value, play each old reader**, as the program does. Look for `else`, for "not equal", and for tables with a fixed list.
3. **Old values in old fields. New facts beside them.**
4. **Count who still reads in the old way**, and let that number say when the old field may go, not the calendar. With partners, a date has to be agreed. Somebody has to own that talk.
5. **In what you write from now on, decide what an unknown value means**, and say it to those who read you: "treat a state that you don't know as open". Then the next new value is cheaper.

**The question:** "who reads this field and can't be changed by me, and what does their program do with a value that it has never seen?"

### The new version looks healthy. Who reads what it writes?

**It shows itself like this.** A release goes to one server of a hundred, as [Step 9](#step-9-a-few-customers-first) says. That server is watched for half an hour: no errors, and no slower than the others. Meanwhile, the error rate of the whole shop has crept up. Somebody takes the new server back to be safe. The errors go on for another hour.

Step 9 compares the canary with the others, to see whether the canary is worse. Step 5 has shown where the damage of a new version falls: on the *old* servers, which can't read what the new one writes. Put the two together.

```python
# This one stands alone.
import random

LIFE = 60  # an entry of the cache lives for 60 minutes


def release(key_has_version: bool) -> list[int]:
    """Server 0 gets the new version at minute 0 and is taken back at
    minute 30. All 100 servers share a cache of 5,000 entries. Each minute,
    every server reads 200 of them, and writes one again if its time is up.
    Returns the errors of the 99 old servers, for each quarter of an hour."""
    rng = random.Random(1)
    cache = {entry: ("old", rng.randrange(LIFE)) for entry in range(5000)}
    errors = [0] * 8
    for minute in range(120):
        for server in rng.sample(range(100), 100):
            mine = "new" if server == 0 and minute < 30 else "old"
            for _ in range(200):
                entry = rng.randrange(5000)
                version, until = cache[entry]
                if key_has_version and version != mine:
                    until = -1  # under my key, there is nothing
                if until <= minute:
                    cache[entry] = (mine, minute + LIFE)
                elif version == "new" and mine == "old":
                    errors[minute // 15] += 1  # old can't read the new form
    return errors


if __name__ == "__main__":
    print("The new server itself: 0 errors, in both runs.")
    print("Errors of the 99 old servers, one cache for both versions:")
    for quarter, errors in enumerate(release(key_has_version=False)):
        taken_back = "   <- the new one is taken back" if quarter == 2 else ""
        print(f"   from minute {quarter * 15:3}: {errors:5,}{taken_back}")
    print("With the version as a part of the key:", sum(release(True)))
```

```text
The new server itself: 0 errors, in both runs.
Errors of the 99 old servers, one cache for both versions:
   from minute   0:   524
   from minute  15: 1,291
   from minute  30: 1,339   <- the new one is taken back
   from minute  45: 1,356
   from minute  60:   803
   from minute  75:    79
   from minute  90:     0
   from minute 105:     0
With the version as a part of the key: 0
```

The new server reads the old form and its own, so it never fails. The 99 others meet entries in a form that they don't know. By the rule "take it back if it makes more errors than the others", this canary is the best server in the building.

And look at the lines after minute 30. The new server is gone, and what it wrote is still there, for as long as an entry lives. Going back took a program away. It didn't take away what the program had left behind. A reader of Step 7's table can say how long that is for each kind of thing: an hour for this cache, a week for a log, the end date for a cookie.

**What to do.**

- **Watch the old servers too**, against their own numbers of the hour before, and not only the new one against the old ones.
- **Watch for as long as what the new one writes can live**, or make it short-lived on purpose while you test.
- **Keep the forms apart where you can.** With the version in the key, each version reads only its own entries. The price is a cache that starts empty for the new version. With one server of a hundred that is nothing. With all of them at once it is [a push over the hill](/distributed-systems/scaling/caches/#step-8-when-the-cache-is-gone), so go in stages.
- **Before you go back, ask what stays behind.** Entries that the old version can't read have to be removed or to run out. Removing the whole cache to get rid of them is the same push.
- **Readers first, writers second.** If the first release had only *read* the new form, and a second one had begun to write it, no old server would ever have met it.

**The question:** "which servers will read what this one writes, for how long after it is gone, and am I watching them?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**The change takes 20 ms. Who is in front of it, and who waits behind it?** The table above ended with `SET lock_timeout = '1s'`. On a busy table, one second can be too long, and the right number comes from a sum.

A report uses the table until 11:15. At 11:02 somebody adds a column. The change waits for the report, and everybody who wants to read the table waits behind the change, although the report alone would not have disturbed them. Each of those requests keeps its database connection while it waits. If 90 connections are free and 120 requests a second arrive, all of them are taken after 90 / 120 = **0.75 seconds**. From then on no page gets a connection, not even one that never touches this table. The processor is idle, because everybody waits.

So the limit has to be clearly below the time in which the free connections run out: here 0.3 seconds, in which 36 requests wait for a moment and nobody notices. If the change gives up, wait until the line has emptied and try again, as often as it takes. Look first whether something long is using the table, and wait for its end. At three at night it is no better if the backup reads every table until four. What counts is that nobody holds the table for long, whatever the hour.

And if it has happened: cancel the *change*. The readers go on at once, next to the report, and nothing is lost. Stopping the report frees the line too, and destroys somebody's work.

**Stop, change, start: at what time do I give up, and when is going back no longer easy?** A school moves its booking system to a new database on a Sunday evening. Closing for an hour costs about three bookings, which those people make an hour later. Four weeks of writing to both databases would cost far more, and can leave two truths. So [Step 1](#step-1-stop-change-start) is the right choice here. It still needs four things that are easy to leave out.

- **Everything that reads or writes.** List it before the day: the web program, the job that sends reminders, the reports of the payment company, the computer of the accountant. Stop each one or let it answer "not now".
- **The old machine refuses writes.** This is enforced, not agreed: read-only, or switched off after the copy. A program that was forgotten would write there without any error. One that only reads there, with the old address, would read old data for weeks and nobody would notice, so switch the old machine off and let it get a loud error.
- **A time to give up, decided beforehand.** "If the comparison isn't right or the test booking fails by 22:15, we open again on the old machine and try next Sunday." At 22:10, with customers waiting, nobody decides that well.
- **The point after which going back costs something.** It is the first real write on the new machine, so the moment when the shop opens. Before it, the old machine has everything. After it, going back means losing bookings or carrying them over by hand. So every check comes before the opening: number of rows, sums, the newest entries, a test booking and a test payment.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A new version is given to two servers of sixty. In the next hour, customers complain that they are signed out again and again. The two new servers show no errors, and their customers stay signed in while they are there.</summary>

*Who reads what it writes?* The new version writes the cookie of the session in a new form. The next click of the same customer lands on one of the 58 old servers, which can't read the cookie and asks them to sign in. Then an old server writes an old cookie, and all is well until a new server gets a click. The damage is on the old servers, and it will not end when the two are taken back: the new cookies are in the browsers until their end date. First bring out a version that can *read* both forms, on all servers. Only then let one begin to write the new one.

</details>

<details class="check" markdown="1">
<summary>An interface for partners returns the way an order was paid: "card" or "transfer". The shop adds gift cards and returns "gift card" for them. One partner's accounts no longer add up, and they can change their program only in the spring.</summary>

*What does every old reader make of it?* This partner's program has two cases and puts everything that is not "card" under transfers. Their sums are now wrong without any error. You can't update them, so write nothing that they have not seen: return the old value whose misreading hurts least, and put the new fact beside it in a new field, "paid with: gift card". Which old value is least wrong is a question for the partner and not for you. Ask them. And agree, for the spring, on what an unknown value shall mean from then on.

</details>

<details class="check" markdown="1">
<summary>A release tool watches the canary from its first request and looks every hundred requests. It stops when the errors are above "expected plus three times the root of expected". Of the last forty releases it has stopped three, and each time the same version passed on the second try.</summary>

Neither question above finds this. The rule of Step 9 is right for *one* look. Every further look is another chance for a good version to be unlucky, and the early looks are the worst: after 300 requests you expect 0.3 errors, and two are already "too many". We let 20,000 good versions run, each with one error in a thousand. With a look every hundred requests from the start, 7.6% were stopped. With the first look at 1,000 requests, 3.5%. With the first at 3,000 and then every thousand, 1.4%. With a single look at 10,000, 0.4%. So look for the first time when you expect at least a few errors, and then at a few fixed counts. A real disaster shows itself in the first hundred requests anyway, and for that a second, coarse rule is enough: "stop at once if one request in ten fails".

</details>

## Where it shows up

- **Databases that change themselves.** Google's F1, CockroachDB and TiDB add an index in the same way: a row of states in which each one gets along with the one before it. The first paper below is about that.
- **Changing big tables in MySQL.** Tools such as `gh-ost` make a second table in the new form, copy the rows, follow the changes, stop for a moment and swap the names. That is Step 11 inside one database.
- **Virtual machines** can move to another computer while they run. Their memory is copied, then what has changed in the meantime, then the rest during a pause of less than a tenth of a second.
- **Your phone.** Apple can give an update to 1% of the phones on the first day, then to 2, 5, 10, 20, 50 and 100%.
- **A new bridge** is built next to the old one. Then the traffic changes over, and only then is the old bridge torn down.

## The papers

{% include paper.html id="rae-2013" %}

{% include paper.html id="zhang-2021" %}

## Limits

- **It costs.** Three updates instead of one, weeks instead of a night, and for some time code for both forms. For a small tool in your own team: stop, change, start.
- **You don't know all readers.** The rule "everybody can read it" is only as good as your list of everybody.
- **A canary sees what goes wrong soon and often.** For the rest, you need a way back that still works after a week.
- **Not everything has an in-between.** Two sides of the road don't have one. If two versions can never stand side by side, not even with others between them, then stop, and tell your customers before.

## Check yourself

<details class="check">
<summary>Four servers are 75% busy. You update them one after the other. The program says goodbye properly and has an honest "ready". What do customers notice?</summary>
<p>While one server is away, the other three do the work of four and are 100% busy. The line grows during the whole update. Start a fifth server first, or wait for a quiet hour.</p>
</details>

<details class="check">
<summary>You have 20 servers, and they are 70% busy. During the update, none shall be more than 85% busy. How many can you replace at the same time?</summary>
<p>20 × 0.7 = 14 servers are busy on average. 14 ÷ 0.85 = 16.5, so 17 have to stay. You can replace 3 at a time.</p>
</details>

<details class="check">
<summary>A colleague renames a column at night. It takes one second, and right after that, all servers are updated. What goes wrong?</summary>
<p>From that second until its update, each server uses a name that isn't there, and all its customers get errors. If the update takes ten minutes, so do the errors. And there is no way back without renaming again. Add a new column instead, and take the small steps.</p>
</details>

<details class="check">
<summary>Customers can change their address. You split the column "address" into "street" and "city", bring out a version that writes all three, and then fill in the new columns where they are empty. Whose address gets lost?</summary>
<p>The one of customers whose address was first saved by a new server, and changed after that by an old one, before the update was through. The new columns aren't empty then, but out of date. Fill them in wherever they don't fit the old column, and only after the last old server is gone.</p>
</details>

<details class="check">
<summary>Jobs in your queue have a field "user". It shall be called "customer". Which versions do you need, and in which order do you bring them out?</summary>
<p>First workers that take "customer", and if it is missing, "user". Then a shop that writes "customer". Then you wait until the queue has been empty once. Then workers that know only "customer". Nothing has to be copied, because old jobs disappear by themselves.</p>
<p>And the way back? From the moment the shop writes "customer", the workers must not go back behind the version that reads both, or they can't read what is in the queue. So keep that version as the one you would go back to, and let the shop write "customer" only when you are sure of it.</p>
</details>

<details class="check">
<summary>The new version runs on 1 of 50 servers. It has answered 7,000 requests, with 9 errors. The others had 350 errors in 350,000 requests. Do you stop the update?</summary>
<p>No. Normal is 1 in 1,000, so you would expect 7 errors. Chance alone makes that go up and down by about its square root, which is 2.6. So 9 is nothing special. But it doesn't prove much either. If errors had doubled, you would expect 14, and with some luck, 9 can come out of that, too. So go on to the next stage, and keep watching.</p>
</details>

<details class="check">
<summary>You move a database of 360 GB. You copy 100 MB a second, and customers change 20 MB a second. How long does it take until you can change over?</summary>
<p>The first copy takes one hour. Each round after that is five times shorter: 12 minutes, 2.4 minutes, 29 seconds, 6 seconds, 1.2 seconds. Together, that is 75 minutes, and the pause at the end is shorter than a second.</p>
</details>

<details class="check">
<summary>During an outage, somebody says: "It must be the update. Let us go back to the old version." What do you ask before you do it?</summary>
<p>What has the new version written since then, and can the old one read it? If you don't know, then stop the update where it is, and find out. At Knight Capital, going back turned one bad server into eight.</p>
</details>
