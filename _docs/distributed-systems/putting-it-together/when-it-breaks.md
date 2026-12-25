---
title: When It Breaks
description: "\"The shop is slow.\" How to find the one sick place among forty without guessing: a meter at every door, one number that travels along, a look at what everybody is waiting for, and first aid before the repair. With thirteen recorded bad hours to solve."
kind: concept
level: Intermediate
time: 265 min
prereqs:
  - /distributed-systems/putting-it-together/choosing-the-tool/
  - /distributed-systems/operations/waiting-and-capacity/
  - /distributed-systems/operations/overload/
next:
  - /distributed-systems/putting-it-together/field-test/
papers:
  - sigelman-2010
---

## The problem

Tuesday, ten past two. The phone rings. "The shop is slow."

You look at the screen for the servers. The processors are 30% busy. A page takes 77 milliseconds on average. Everything is green.

There are three of you, and each of you has an idea. One is sure that it's the database, because it was the database last time, and gives it more memory. One has put a new version online this morning, and takes it back. One starts all the servers again, because that always helps. Ten minutes later, the shop is quick again, and all three are proud. On Thursday, it's slow again.

What do you know now? Nothing. Perhaps one of the three changes has helped. Perhaps the trouble went away by itself. And whatever the servers could have told you was gone after the restart.

Every system breaks one day, also a well-designed one. Then somebody has to find one sick place among forty, while the phone is ringing. Some people are remarkably good at this, and it looks as if they could guess well. But they guess *less* than others. They let the system tell them where to look. On this page you learn how, and then you practice it on thirteen bad hours of a small shop.

## Building the idea

### Step 1: A meter at every door

You can't stand next to a request and watch it. By the time somebody calls, it's long gone. So there have to be meters that are always running, and they belong at the doors. A web server has a door. So have the database, the cache and the bank. At each door, four numbers tell you nearly everything:

| Number | What it tells you |
| --- | --- |
| How many come? | Is there more to do than usual, or less? |
| How many leave with an error? | Is anybody hurt? |
| How long does it take? | Is anybody waiting? |
| How full is it? | How many places are taken, out of how many? |

Read the first number with care. "More come" doesn't have to mean more people. A visitor who waits too long presses reload, and a program that gets no answer asks again. So when *how many come* rises together with *how long does it take*, ask first: are these more people, or the same people again? Count the visitors, or count the requests that say "second try". If it is repeats, more machines are the wrong answer, and [Overload](/distributed-systems/operations/overload/#step-2-whoever-gets-no-answer-asks-again) is the right page.

And **each door has two sides**. The bank says: "We answer within 220 milliseconds." You look at your own watch, and it says 1,390. Who is lying? Nobody. The bank starts its watch when it begins to work on your question. You start yours when you ask. In between is the way there, and perhaps a line in front of the bank's door that the bank can't see from inside.

So measure on *your* side as well. If both numbers are the same, the time is lost inside. If they aren't, it's lost in between. This is one comparison, and half of all possible causes are gone.

### Step 2: The average lies

100 people open a page. 98 of them wait for 50 milliseconds, and two wait for 3 seconds. What is the average?

It's 109 milliseconds. On a chart, that looks fine. But nobody has waited for 109 milliseconds. There are 98 happy people and two angry ones, and the average describes none of them.

So don't mix them all together. Let them stand in a row, from the quickest to the slowest, and ask single ones. How long did number 50 wait? Number 95? Number 99? These numbers are called **p50**, **p95** and **p99**. A p99 of 3 seconds means: 99 of 100 were at least this quick, and one wasn't.

There are two traps in it:

{% include drill.html id="ds-br-ninetynine" %}

The other trap is worse, because it hides. One slow answer in a hundred sounds harmless. But a page needs many answers, and it's ready when the *last* of them is there. With 10 questions for each page, *all ten* have to be quick. That happens in 0.99 × 0.99 × 0.99 and so on, ten times, and that makes 0.90. So 10 of 100 pages meet a slow one. With 100 questions, multiply a hundred times, and only 37 of 100 pages are quick. The other 63 aren't. So something that every single team calls "one percent" becomes the normal case for your customers. You have met this [on the page about overload](/distributed-systems/operations/overload/#step-10-keep-the-damage-small), and below you can watch it happen.

And one more thing to read off a p99: a number that stands *exactly* at a limit. A visitor gives up after 30 seconds. If the p99 says 30,000 ms, line after line, then nobody took 30 seconds. They would have taken longer, or for ever, and the watch was stopped at the limit. So this number says how patient somebody was. It doesn't say how slow the other side is, and it can't get worse, whatever happens behind it.

### Step 3: One number that travels along

The meters tell you *that* the shop is slow, and at which door. But what has happened to Kim's order at ten past two? Its story is spread over six logs on six machines, in between the lines of thousands of others.

The way out is small. At the front door, every visit gets a number. Whoever asks another machine sends this number along, and everybody writes it into each line of their log. One search for this number, and you have the whole story.

Add two more things to every line: *who has asked me*, and *how long did it take me*. Now the story turns into a picture:

```text
 after   takes  (ms)
     0   3,243  B: the page buy
     8      11    database: one lamp less
    19   3,214    bank: charge the card
    64   3,170      card office: is it good?
 3,233      10    database: write the order
```

Read it from the outside to the inside. The page has taken 3,243 milliseconds, and 3,214 of them went to the bank. So is it the bank? No. The bank has asked the card office, and has waited there for 3,170. Its **own time**, without the time in which it waited for others, is 44 milliseconds. The card office hasn't asked anybody. This is where the time is lost.

You will see four shapes again and again:

```text
One long bar: go inside
page  ====================
  db   =
  bank  ==================

A staircase: ask for all at once
page  ====================
  db   ==
  db     ==
  db       ==    (and so on)

A gap: waiting for what?
page  ====================
  db                   ==

The same number twice: a time limit
page  ====================
  rate  =========            2,004
  rate           =========   2,002
```

The last one looks like a staircase, and it is something else. Nobody *works* for exactly two seconds, twice. Somebody has waited until a limit of 2,000 milliseconds was over, has given up, and has asked again. So the bars don't show how long the other side needs, but how patient this side is. Asking for both at once would only give a sick service twice the work. Ask instead: how did the first one end? And what does the log on the other side say about it?

{% include drill.html id="ds-br-shape" %}

One detail decides whether the picture is right. Never compare the clocks of two machines. The clock of the bank may be a third of a second behind yours, and then the bank "charges the card" before the page was even opened. [No two clocks agree](/distributed-systems/time/physical-clocks/). But *how long* something took is safe, because the beginning and the end come from the same clock. And if you want to know *when* a step began, take the clock of the one who asked for it.

### Step 4: Stop the bleeding first

It's happening right now. People are waiting, or they are paying twice. This isn't the time to ask *why*. The first question is: **who is hurt, and what makes it stop?**

In an ambulance, nobody looks for the cause of an illness. They stop the bleeding, and they keep the patient alive. The cause is found later, in the hospital. You can take the new version back without knowing what is wrong with it.

So begin with two looks. *Who is hurt, and since when?* All of them, or only some? And if wrong things are being *written*, such as wrong prices or double payments, stop exactly that at once, even if a part of the shop has to close. A closed shop loses an afternoon. Wrong data can cost you weeks.

*What has changed?* Google's engineers have counted, and about [70 of 100 outages](https://sre.google/sre-book/introduction/) began with a change that somebody had made to a running system. So there has to be *one* list with every change and its time: new versions, settings, imports, newsletters. If the trouble began two minutes after a line in this list, you have your first suspect.

Then pull a handle:

| Handle | Good for | What it costs |
| --- | --- | --- |
| **Take it back** | it began with a change | nearly nothing, if the way back is open |
| **Take it out** | one of several is sick | the others have to carry its part |
| **Switch it off** | one part drags the others down | this part is gone, and the rest lives |
| **Let fewer in** | there is simply too much | some people hear a "no" |
| **Start it again** | something has filled up | the traces, and full caches |

Why does the favorite of so many people stand last? A restart throws away what the machine could have told you. It empties the caches, so for some minutes, there is *more* to do. And if something had filled up, it will fill up again. If you have to restart, take the photo from Step 6 first.

**Take it out: how does the balancer know who is sick?** It asks. Every few seconds it sends each server a small question, the **health check**, and whoever doesn't answer gets no more visitors. That catches a server that is dead. Two other kinds get through:

- *One that fails quickly.* The program runs, and it answers the check. But every real page ends in an error after 3 ms. A server that is done so soon always looks free, so the balancer gives it more visitors than the others.
- *One that is half dead.* The program runs, and it answers the check. But every real page waits two seconds for a disk that is dying. Nothing fails. The p50 of the shop doesn't move, because three servers of four are as quick as ever. Its processor has *less* to do than before.

In both, the check asks for something that the sick part isn't needed for. So a green check proves little. **Compare the servers with each other**: pages, errors and times of each, side by side. The one that differs from its neighbors is your suspect, whatever its check says. Both kinds are among the bad hours below.

What should a check ask, then? What every page needs *on this machine*: the program, its memory, its own disk. And nothing that all servers share. If the check asks the database, one slow database makes every server fail in the same second, and the balancer takes out all of them. [Overload](/distributed-systems/operations/overload/#step-10-keep-the-damage-small) has the last protection against that: a balancer that never takes out more than a few.

**And do a sum before you take one out.** "The others have to carry its part" is a number. Three servers get 300 requests a second, and each of them is 30% busy. Take one out, and the two others get 150 each: 45%. That is fine. Now a second one looks sick. If it goes too, the last one gets all 300 and is 90% busy. Its free part shrinks from 70% to 10%, and [a line that forms there doesn't go away](/distributed-systems/operations/waiting-and-capacity/#step-2-why-is-exactly-enough-not-enough). So the first one may go, and the second one may not. A server that is slow is better than a shop that is full.

<details class="check" markdown="1">
<summary>Your turn: eight servers, each 55% busy. How many may go?</summary>

The work is 8 × 55% = 4.4 servers. If nobody shall be above 80%, you need 4.4 / 0.8 = 5.5, so six. Two may go, and the six are then 73% busy. With five, it would be 88%.

And during a release, one is out already. Then only one more may go. Do this sum for every group of machines before the bad day, and write the answer where the person on call finds it.

</details>

{% include drill.html id="ds-br-aid" %}

### Step 5: Search by halves

Now you may ask why. There are forty places at which it could be. Don't go from one to the next. Ask questions of which each answer sends half of them home:

- *Is it one page, or all of them?* If it's all of them, look for something that all of them need. If it's one, look for something that only this one does.
- *Is it one server, or all of them?* One customer, one country, one version?
- *Is the time lost behind this door, or in front of it?* Go one door further, and ask again.

**Then compare the bad ones with the good ones.** Suppose you take the slowest visits and look for what they have in common. All of them buy something! Is it the page *buy*? But look at the visits that come to the card office and are quick. All of those buy something, too, because nobody else goes there. So "they all buy" explains nothing.

Now look at the country. Of those who come by the card office with a Swiss card, 100% are slow. Of all the others, 0%. *This* is a trace. It tells the slow ones from the quick ones, at the same place.

{% include drill.html id="ds-br-common" %}

**Read a table before you search.** Each number on a screen can see some kinds of trouble and is blind to others. Here are 25 minutes of the lamp shop that you will meet below. Something began at about 13:52.

```text
time     come  errors  average    p50       p99
13:40  23.9/s    0.0%   100 ms  16 ms    511 ms
13:45  24.1/s    0.0%    99 ms  15 ms    514 ms
13:50  24.1/s    0.0%   135 ms  16 ms  1,735 ms
13:55  24.0/s    0.0%   165 ms  16 ms  2,225 ms
14:00  23.9/s    0.0%   164 ms  16 ms  2,182 ms
```

Go through the five columns. Which of them can't see it, and why not? Roughly how many visitors are hit? And what do you ask next?

<details class="check" markdown="1">
<summary>What each column can see</summary>

- **come** can't. As many come as before. That is worth something: it isn't a rush, and nobody has begun to ask again.
- **errors** can't. Nothing fails. Slow is no error, until somebody's patience ends.
- **p50** can't. The visitor in the middle is as quick as ever. That is worth something as well: more than half of them are untouched.
- **average** sees that something is slower, and can't say for whom. Did everybody lose 65 ms, or did a few lose seconds?
- **p99** sees it. At least one in a hundred now waits for more than two seconds.

So between 1 and 50 of 100 are hit, and two columns together make it narrower. If each slow visitor loses about two seconds, then 65 ms more on average are 65 / 2,000, about 3 in 100. (It was 4 in 100, and they lost a second and a half.)

What next? The halves from above. A few visitors are hit hard, and the others not at all: *what do the few have in common?* One page, one server, one kind of customer? Look at page by page and at server by server, and compare.

</details>

**A number that got better is a finding, too.** Ten workers read letters, and a letter takes ten seconds. One morning the average run takes 4.4 seconds, the line is gone, and the processors have less to do. Nobody has made anything faster, so take the average apart. In ten minutes there were 990 runs, which is 990 × 4.4 = 4,356 seconds of work. If a real run still takes 10 seconds and the others end at once, that is about 430 real letters and 560 runs that did nothing. In the same time 556 letters arrived, so about 130 are neither read nor in the line. An average that falls without a reason is a mix of two kinds of runs, and the new kind is failing fast. The look that decides is again "by what do they differ?": runs and failures for each worker. [One worker that fails within a moment](/distributed-systems/scaling/work-queues/#more-pitfalls-in-short) takes most of the work.

### Step 6: Is it working, or is it waiting?

You have found the machine. A page takes three seconds there. What does the machine do in these three seconds? There are only two answers: it works, or it waits.

**The processor is full, so it's working.** Ask at what. In a database, look at the list of its questions, and sort it by how much time they take *in total*. A question of 4 milliseconds that comes 40,000 times needs more than one that takes 10 seconds and comes twice.

**The processor has nothing to do, and everything is slow. So everybody is waiting.** Then take a photo. Where does each worker stand at this very moment?

```text
 9  show a lamp > get a connection
 3  buy         > ask the bank
```

Nine of the twelve wait for a connection to the database. Is the database slow? No, it's 2% busy. There are three connections, and they are in the hands of the three who wait for the bank. So go along the chain: *who waits for whom?* Go on until you come to somebody who waits for nobody. That is where the repair belongs.

A photo can do even more. [Little's law](/distributed-systems/operations/waiting-and-capacity/#step-1-how-many-are-inside) says: the longer people stay at a place, the more of them you find there. So take ten photos. If 8 of 10 workers stand at the bank on each of them, then 80% of all time is spent at the bank. You have measured it without a single meter.

{% include drill.html id="ds-br-photo" %}

### Step 7: One change, and a word before it

"Perhaps it's the pool. Let's try 30 instead of 3." Ten minutes later, somebody else tries something else. In the evening there are five new settings, and nobody knows which of them are needed.

Do it like this instead:

1. **Say what you expect, before you do it.** "I think that all connections are stuck at the bank. If I'm right, the lamps are quick again within a minute after I switch off *buy*." Now you can be wrong, and that's good. A guess that can't be wrong doesn't teach you anything.
2. **Change one thing.** One person does it, and tells the others.
3. **Look.** Has it happened, or not?
4. **If it hasn't helped, take it back.** And then the next guess.
5. **Write down each step with its time.** You will need it on the next day. And whoever comes to help at three o'clock doesn't have to ask what you have tried.

If you are several people, one of you types nothing at all. This person keeps the list, decides which handle is pulled next, and tells the outside what is known: "Nobody can pay since 14:02. We are working on it. The next news is at 14:30." It sounds like a waste of a good engineer. But a team without such a person is three people who undo each other's work, as on that Tuesday.

{% include drill.html id="ds-br-first" %}

### Step 8: What the curve tells you

Look at the errors, or at the waiting time, over the last hours. The curve has a shape, and the shape often names the kind of cause:

| Curve | | What to look for |
| --- | --- | --- |
| `▁▁▁▁▇▇▇▇` | a cliff | Something was changed in this minute. Or something has run out: a full disk, an expired certificate |
| `▁▂▃▄▅▆▇▇` | a ramp | Something fills up or grows: memory, connections, a table that is read from beginning to end |
| `▂▄▆█▂▄▆█` | a saw | The same, and somebody restarts it again and again |
| `▁▁█▁▁▁█▁` | always at the same hour | A job of the night, a report, the crowd at noon |
| `▁▁█▆▄▂▁▁` | it heals by itself | A crowd that goes home, or an empty cache that fills again |
| `▁▁█▇█▇█▇` | a short push, and it stays | [It keeps itself going](/distributed-systems/operations/overload/#find-the-loop). The first cause may be long over |
| `▁▁▁▁▁▁▁▁` | nothing, and people complain | It isn't slow, it's *wrong*. No meter for time or errors can see that |

The last line is the meanest one. "Paid twice" is quick, and without any error. For such things, you need another kind of meter: the [rule that must add up](/distributed-systems/putting-it-together/choosing-the-tool/#one-message-from-beginning-to-end). As many bills as orders, as much money at the bank as in the books.

Once you have a suspect, the four kinds of trouble from [Choosing the Tool](/distributed-systems/putting-it-together/choosing-the-tool/#the-kind-often-shows-from-afar) help you to go on: *two at once*, *half done*, *old news* or *too much*. For each of them there is a ladder of repairs.

### Step 9: The day after

It's quiet again. Now sit down together, and don't ask one question, but three:

- **What started it?** The bank needed 30 seconds for an answer.
- **What made it big?** All pages share the same workers. So one slow bank has stopped the whole shop, even the pages that don't need a bank.
- **What made it long?** Nobody noticed it for 17 minutes. Then we looked at the database for another 20.

You can hardly change the first one. Some bank will be slow again. But the other two are in your hands, and usually nobody has asked for them.

{% include drill.html id="ds-br-report" %}

**What should wake you at night?** Only what hurts people *now*, and what can't wait until the morning: "2% of all visits fail". Not "a processor is at 90%", because perhaps nobody is hurt by it. If an alarm rings ten times a week for nothing, then nobody gets up when it rings for the eleventh time. For things that fill up slowly, a message in the morning is enough: "the disk will be full in four days".

**How good is good enough?** Agree on a number beforehand, for example "99.9% of all visits work, in every month". This isn't perfect, on purpose. It allows for 43 bad minutes in a month. As long as some of them are left, you can go on trying new things. When they are used up, you repair first.

**And ask what your meters hang on.** In October 2021, the games platform Roblox [was down for 73 hours](https://about.roblox.com/newsroom/2022/01/roblox-return-to-service-10-28-10-31-2021). The cause sat in a service that all others need in order to find each other. The monitoring needed it, too. So the screens that could have shown the cause went dark together with the games. Some weeks earlier, a faulty command had cut Facebook's own network [for about six hours](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/). The tools for the repair needed this network, and so people had to drive to the data centers. If you hang the lamp on the same rope as the piano, you will look for the piano in the dark.

## What people get wrong

- **"The average is fine."** The average is fine for nobody. Ask for the p99, and for each page on its own.
- **"This server is slow, so it's the server."** Perhaps it only waits for somebody. Ask for its own time.
- **"It's the database."** Sometimes. But a database that's 2% busy has an alibi.
- **"We have started it again, and now it's solved."** It's quiet. The cause is still there, and only the traces are gone.
- **"All slow ones have this in common."** Do the quick ones have it as well?
- **"We need more logs."** 14,000 lines without a common number are worth less than five lines with one.
- **"It got better after my change, so that was it."** Many things get better by themselves. Say it beforehand, or take the change back and look whether it returns.

## Try it yourself

### One in a hundred

On the left are 100 answers of some service, sorted by how long they took. On the right are 100 pages. Each of them needs several answers.

{% include viz.html type="slow-tail" %}

1. Look at the left side. How many people have waited for about as long as the average?
2. Load 100 pages with 10 questions each. How many of them had to wait? Before you press the button for 1 question and for 50 questions, guess.
3. Now let only 1 of 100 questions be slow. What does the p99 say? Load pages with 50 questions. Who is right, the p99 or the pages?
4. Let 5 of 100 be slow, first with 0.3 seconds, and then with 10. Which of the three numbers notices the difference?

<details class="check" markdown="1">
<summary>What you should see</summary>

- **Step 1.** Nobody. The average is 86 ms. 98 of them took less than 80 ms, and two took about two seconds.
- **Step 2.** With 10 questions, about 18 of 100 pages. With one question it's 2, and with 50 it's more than 60.
- **Step 3.** The p99 says 79 ms, all is well. Number 99 in the row is the last quick one, and it can't see number 100. But of the pages, about 40 are slow. If your pages ask many questions, look further out, at the p99.9.
- **Step 4.** The p50 doesn't move at all, and the p99 goes from 0.3 seconds to 10. The average moves too, from 58 to 537 ms. But it doesn't tell you whether all of them got a bit slower or a few of them got terribly slow.

</details>

### Thirteen bad hours

A small shop sells lamps. It has all that you know from this track:

```text
visitors
   |
balancer
   |
servers A, B, C, D     12 workers each
   |
   +--> cache          the lamps
   +--> database --> copy
   +--> bank           another company
   +--> queue --> 4 workers
                       mails and bills
```

| Page | What it needs |
| --- | --- |
| home | the cache, and the database if the cache doesn't have it. On the screens, this question is called *what sells best* |
| lamp | the cache, and the database if the cache doesn't have the lamp |
| search | the database, for 0.3 seconds |
| my orders | the copy of the database. You must be logged in |
| buy | the database, then the bank, then a job for the queue. You must be logged in |

On a normal Tuesday, there are 24 visits a second. The p50 is about 15 milliseconds, and the p99 about half a second. The database is 30% busy, one of the 12 workers of each server has something to do, the bank answers within 0.3 seconds, and the queue is empty.

But these are thirteen bad Tuesdays. The shop is a program that plays one hour, from 13:20 to 14:20. It was broken in thirteen different ways, and each time, all its screens were recorded. Somebody comes to you with a complaint. They tell you what they see, and sometimes they also tell you the cause, and are wrong.

**Before you open a screen, say what you expect to see.** If you just click on all of them, you learn little. Open as few as you can, and then name the cause. If you are wrong, you get to know what you would have seen. Take about ten minutes for each. The first four are the easiest.

One thing that you will notice in the pictures: a visitor gives up after 30 seconds, and the header says "30,000 ms, error". The steps below go on, sometimes for another 15 seconds. The server doesn't know that nobody is there any more, and works on for nobody.

{% include case-files.html data="dscases" src="ds-cases" level="4" %}

**The shop at home.** You can run the shop on your own computer. [Download it](/assets/labs/lampshop.py), one file that needs nothing but Python, and let it surprise you:

```bash
python3 lampshop.py surprise
```

It breaks in one of the thirteen ways, without telling you which. The numbers are the same as here, but nobody stands next to you with a hint.

## Build it by hand

You will build the instruments of this page, and a shop with a fault that you don't know. Then the instruments have to find it, a hundred times.

### Build 1: A meter with a dozen buckets

```python
import itertools
import random
from collections import Counter, defaultdict
from contextlib import contextmanager


class Meter:
    """It counts in buckets: a dozen numbers, however many requests there are."""

    EDGES = [10, 20, 50, 100, 200, 500, 1_000, 2_000, 5_000, 10_000]  # milliseconds

    def __init__(self):
        self.counts = Counter()

    def add(self, took):
        for edge in self.EDGES:
            if took <= edge:
                self.counts[edge] += 1
                return
        self.counts[99_999] += 1  # slower than all edges

    def under(self, share):
        """So many of all took no longer than this. under(0.99) is the p99."""
        seen, needed = 0, share * sum(self.counts.values())
        for edge in sorted(self.counts):
            seen += self.counts[edge]
            if seen >= needed:
                return edge
```

To find the p99 exactly, you would have to keep all times and sort them. That is a lot, if there are ten thousand a second. The meter only counts: so many took up to 10 milliseconds, so many up to 20, and so on. It isn't exact. The p99 is always the edge of a bucket. But it stays small for ever, and you can add up the meters of four servers.

Try it, before you go on. 98 quick ones and two slow ones, as in Step 2:

```python
# Try what you have so far.
meter = Meter()
for took in [50] * 98 + [3_000] * 2:
    meter.add(took)
print("p50 up to", meter.under(0.50), "ms, p99 up to", meter.under(0.99), "ms")
print("all that it keeps:", dict(meter.counts))
```

```text
p50 up to 50 ms, p99 up to 5000 ms
all that it keeps: {50: 98, 5000: 2}
```

### Build 2: Machines, each with a log and a wrong clock

```python
class Time:
    now = 0.0  # the true time, in milliseconds. No machine can see it


class Machine:
    """It has a log of its own, and a clock of its own that is never quite right."""

    numbers = itertools.count(1)

    def __init__(self, name, clock_off):
        self.name, self.clock_off, self.log = name, clock_off, []

    def clock(self):
        return Time.now + self.clock_off

    def note(self, me):
        """This goes along with every question to another machine."""
        return {"request": me["request"], "parent": me["id"], "asked": self.clock()}

    @contextmanager
    def work(self, what, note=None, **facts):
        """One piece of work. In the end, one line goes into the log."""
        me = {"id": next(self.numbers), "machine": self.name, "what": what, **facts}
        me |= note or {"request": me["id"], "parent": None, "asked": self.clock()}
        me["start"] = self.clock()
        yield me
        me["took"] = self.clock() - me["start"]
        self.log.append(me)
```

`Time.now` is the true time, and only the simulation knows it. Each machine has its own clock, and each of them is off.

`note` is what travels along with every question: the number of the visit, who asks, and what the clock of the asker says. `work` wraps one piece of work. If a note comes with it, the piece belongs to a visit that is already on its way. If not, this is the front door, and a new visit begins. `me |= …` adds what stands on the right to the dictionary `me`.

### Build 3: A shop with a fault that you don't know

```python
# What a page needs: which machine, what, for how many milliseconds, and what that needs.
STEPS = {
    "home": [("cache", "the home page", 1)],
    "lamp": [("cache", "is it here?", 1), ("database", "one lamp", 20)],
    "search": [("database", "find lamps", 60), ("database", "their stars", 15)],
    "buy": [("database", "one lamp less", 10),
            ("bank", "charge the card", 40, ("card office", "is it good?", 180)),
            ("database", "write the order", 10)],
}
FACTS = {
    "page": {"home": 40, "lamp": 35, "search": 15, "buy": 10},
    "server": {"A": 25, "B": 25, "C": 25, "D": 25},
    "version": {"2.81": 70, "2.82": 30},
    "country": {"Germany": 55, "Austria": 20, "Switzerland": 15, "Italy": 10},
}


class Shop:
    def __init__(self, seed, fault):
        self.dice, self.fault = random.Random(seed), fault
        off = {"A": 4, "B": -9, "C": 2, "D": 0, "cache": -3, "database": -120,
               "bank": -340, "card office": 95}
        self.machines = {name: Machine(name, ms) for name, ms in off.items()}

    def hour(self, visits=5_000):
        for _ in range(visits):
            facts = {fact: self.dice.choices(list(of), of.values())[0]
                     for fact, of in FACTS.items()}
            Time.now = self.dice.uniform(0, 3_600_000)
            web = self.machines[facts["server"]]
            with web.work(f"the page {facts['page']}", **facts) as me:
                Time.now += self.dice.uniform(3, 9)
                for step in STEPS[facts["page"]]:
                    self.do(step, web, me, facts)
        return [line for machine in self.machines.values() for line in machine.log]

    def do(self, step, asker, me, facts):
        name, what, takes, *inside = step
        machine = self.machines[name]
        with machine.work(what, asker.note(me)) as mine:
            Time.now += takes * self.dice.uniform(0.7, 1.3)
            where, fact, value = self.fault
            if where == name and facts[fact] == value:  # the reader doesn't know this
                Time.now += self.dice.uniform(1_500, 3_000)
            for other in inside:
                self.do(other, machine, mine, facts)
```

Look at `do`. Some machine gets slow if a visit has a certain property, for example if the version is 2.82. No line of the log says so. The log only has the times, and the facts that were known at the front door: page, server, version and country.

### Build 4: The picture of one visit

```python
def waterfall(lines, request):
    """All that was done for one request, in the order in which it was asked for."""
    steps = defaultdict(list)
    for line in lines:
        if line["request"] == request:
            steps[line["parent"]].append(line)

    def show(line, begin, depth):
        print(f"{begin:>6,.0f} {line['took']:>7,.0f}  {'  ' * depth}{line['machine']}: "
              f"{line['what']}")
        for step in sorted(steps[line["id"]], key=lambda step: step["asked"]):
            show(step, begin + step["asked"] - line["start"], depth + 1)

    print(" after   takes  (ms)")
    show(steps[None][0], 0, 0)
```

It takes all lines with this number, from all logs, and hangs each of them under the one that asked for it. The steps are sorted by `asked`, the clock of the asker. The clock of the machine itself isn't used for this.

Now you can see something. One hour, in which the bank is slow for server B:

```python
# Try what you have so far.
lines = Shop(seed=1, fault=("bank", "server", "B")).hour(visits=200)
visits = [line for line in lines if not line["parent"]]
print(len(visits), "visits have left", len(lines), "lines in the logs")
slowest = max(visits, key=lambda visit: visit["took"])
print("the slowest one came to server", slowest["server"])
waterfall(lines, slowest["request"])
```

```text
200 visits have left 561 lines in the logs
the slowest one came to server B
 after   takes  (ms)
     0   3,100  B: the page buy
     6      10    database: one lamp less
    16   3,074    bank: charge the card
 2,878     212      card office: is it good?
 3,090      11    database: write the order
```

Is it the bank, or the card office? Look at who has asked whom, and subtract. In the next step, the program does it.

### Build 5: Who is it?

```python
def own_time(lines):
    """How long a machine was at it, without the time in which it waited for others."""
    own = {line["id"]: line["took"] for line in lines}
    for line in lines:
        if line["parent"]:
            own[line["parent"]] -= line["took"]
    return own


def suspects(lines, slow=1_000):
    """Where is the time lost? And what do the visits have in common to which it happens?"""
    own, visit = own_time(lines), {line["id"]: line for line in lines if not line["parent"]}
    lost = Counter()
    for line in lines:
        if own[line["id"]] > slow:
            lost[line["machine"]] += own[line["id"]]
    where = lost.most_common(1)[0][0]
    there = [line for line in lines if line["machine"] == where]  # compare like with like
    found = []
    for fact in FACTS:
        for value in FACTS[fact]:
            with_it, others = [], []  # True for each slow one, False for each quick one
            for line in there:
                has_it = visit[line["request"]][fact] == value
                group = with_it if has_it else others
                group.append(own[line["id"]] > slow)
            if with_it and others:
                share, rest = sum(with_it) / len(with_it), sum(others) / len(others)
                found.append((share - rest, fact, value, share, rest))
    return where, sorted(found, reverse=True)
```

`own_time` takes away from everybody what those needed whom they have asked. So the time stays with the one who has really lost it.

`suspects` does Step 5. First it asks at which machine the time is lost. Then it takes only those who *come by there*, and compares for each fact: what is the share of slow ones with it, and what is it without? The largest difference is the first suspect. (In Python, `True` counts as 1 in a sum. So `sum(with_it) / len(with_it)` is the share of the slow ones.)

### Build 6: One hour, and then a hundred nights

```python
lines = Shop(seed=4, fault=("card office", "country", "Switzerland")).hour()
visits = [line for line in lines if not line["parent"]]
meter = Meter()
for visit in visits:
    meter.add(visit["took"])
average = sum(visit["took"] for visit in visits) / len(visits)
print(f"{len(visits):,} visits, {average:.0f} ms on average, p50 up to "
      f"{meter.under(0.5)} ms, p99 up to {meter.under(0.99):,} ms\n")

slowest = max(visits, key=lambda visit: visit["took"])
waterfall(lines, slowest["request"])

where, found = suspects(lines)
print(f"\nThe time is lost here: {where}. Of all who come by there, slow are")
for _, fact, value, with_it, others in found[:3]:
    print(f"  {with_it:>4.0%} with {fact} {value}, {others:.0%} of the others")

dice, right = random.Random(1), 0
for night in range(100):
    name = dice.choice(["cache", "database", "bank", "card office"])
    fact = dice.choice(["server", "version", "country"])
    fault = name, fact, dice.choice(list(FACTS[fact]))
    where, found = suspects(Shop(night, fault).hour(1_000))
    right += (where, *found[0][1:3]) == fault
print(f"\n100 nights, each with a fault that nobody knows: {right} found")
```

### Check it

- The average says 77 ms, and half of all visits took no longer than 50. Only the p99 notices that something is wrong.
- In the picture, the page, the bank and the card office are all slow. The own time leaves only one of them.
- Of all who come by the card office, everybody from Switzerland is slow, and nobody else. The server and the version have nothing to do with it: 15% here, 13% there.
- Then a hundred nights, each with another fault. The program finds the right machine and the right fact in all of them.
- **Break it on purpose.** In `suspects`, compare with all visits, and not only with those who come by there: `there = [line for line in lines if not line["parent"]]`, and `line["took"]` in place of `own[line["id"]]`. Now it finds only 53 of 100, and in the other 47 it blames the page *buy*. It has fallen for "they all buy something".
- **Break the picture.** Sort by `step["start"]`, the clock of each machine, and take it for the column *after*, too. In the slowest visit, the bank now charges the card before the page was asked for.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Four p99.** Servers A, B and C have had 3,000 visits each: 2,950 with 40 ms, and 50 with 90 ms. Server D has had 20 visits, all of them with 3 seconds. What does each meter say, what is the average of the four p99, and what is the p99 of the whole shop? Then give D 3,000 visits, 300 of them with 3 seconds. (Both times 100, 100, 100 and 5,000, and an average of 1,325. In truth, it is 100 in the first shop and 5,000 in the second)
2. **Both sides of the door.** There is a line in front of the bank, 1.2 seconds on average, and the bank doesn't know about it. Let the asker measure as well, and compare both sides for every machine. (We have waited for 1,387 ms, and the bank says 223)
3. **Only the two together.** The database gets slow only for Swiss customers *on version 2.82*. What does `suspects` say? Write a version that looks at pairs. (34% with Switzerland and 15% with 2.82. With both, it is 100% of 190)
4. **Too many lines.** One hour makes 13,902 lines. Keep all lines of the slow visits, and of all other visits one in a hundred. Does `suspects` still find the right one? And what share of the kept visits is slow? (460 lines, and the same suspect. But 55% are slow, and in truth it's 1.3%)
5. **An alarm that lets you sleep.** One week has 10,080 minutes with 300 visits each. Normally, 0.02% of them fail. There are thirty spikes of one minute with 5%, one hard trouble (2% for 45 minutes), and one that creeps (0.5% for six hours). If an alarm goes on ringing, or rings again within half an hour, that is still the same call. Counted like this, the rule "more than 1% in one minute" rings 31 times. Find one that rings only twice, for the two real ones. (Ours needs 4 and 145 minutes to notice them)
6. **How long must the door stay closed?** Take [lampshop.py](/assets/labs/lampshop.py) and the case "That was over long ago". At 14:20, somebody lets in only a part of the visitors for some time, and then all of them again. How many errors are there ten minutes later? Try a third for five minutes, a tenth for one and for two minutes, and nobody for 30 and for 45 seconds. (92%, 93%, 0%, 93% and 0%)
7. **The report.** Write the report about this same case, in at most 150 words: what started it, what made it big, what made it long, and what you change.

<details class="check" markdown="1">
<summary>Hints: where do you begin?</summary>

- **Exercise 1.** Two `Counter` can be added with `+=`. That is the whole trick of the buckets.
- **Exercise 2.** Write a class that takes `Shop` and only changes `do`. Look at `asker.clock()` before and after. If the bank is asked, let some time go by *before* you call the old `do`.
- **Exercise 3.** The fault is a tuple with one fact. In your own `do`, set `self.fault` for each step, depending on whether both are true. For the pairs, `itertools.combinations(FACTS, 2)` helps.
- **Exercise 4.** Only the line of the page itself has `parent` None, and it knows how long the whole visit took. First decide which visits you keep, and then go through all lines.
- **Exercise 5.** Look at two windows at once, for example at the last hour and at the last five minutes. What does each of them know that the other doesn't?
- **Exercise 6.** `Shop("retry-storm").play()` plays until 14:20. Then `shop.time.run(HOUR + 900)` plays on. The method `visit` is called for each visitor who comes, so that is where the door belongs.

</details>

<details class="check" markdown="1">
<summary>Solution 1: four p99</summary>

```python
# Goes below the program from "In code".
def filled(*groups):
    meter = Meter()
    for visits, took in groups:
        for _ in range(visits):
            meter.add(took)
    return meter


def added_up(meters):
    whole = Meter()
    for meter in meters:
        whole.counts += meter.counts  # bucket by bucket
    return whole


if __name__ == "__main__":
    fine = [(2_950, 40), (50, 90)]
    shops = {
        "D has 20 visits, all of them slow": [(20, 3_000)],
        "D has 3,000 visits, 300 of them slow": [(2_700, 40), (300, 3_000)],
    }
    for title, fourth in shops.items():
        meters = [filled(*fine) for _ in "ABC"] + [filled(*fourth)]
        each = [meter.under(0.99) for meter in meters]
        print(f"{title}:")
        average = sum(each) / 4
        print(f"  the four p99 are {each}, their average is {average:,.0f} ms")
        print(f"  the p99 of all visits is {added_up(meters).under(0.99):,} ms")
```

```text
D has 20 visits, all of them slow:
  the four p99 are [100, 100, 100, 5000], their average is 1,325 ms
  the p99 of all visits is 100 ms
D has 3,000 visits, 300 of them slow:
  the four p99 are [100, 100, 100, 5000], their average is 1,325 ms
  the p99 of all visits is 5,000 ms
```

In the first shop, D is new and has had only 20 visits. They were all terrible, but 20 of 9,020 aren't one in a hundred, and the shop as a whole is fine. In the second one, 300 of 12,000 visits were slow, and the p99 of the whole shop shows it.

The four numbers are the same both times, and so is their average. So the average can't tell the two shops apart. The buckets can: they are only added up.

</details>

<details class="check" markdown="1">
<summary>Solution 2: both sides of the door</summary>

```python
# Goes below the program from "In code".
class WithLine(Shop):
    """There is a line at the bank, and the asker looks at the clock, too."""

    def __init__(self, *args):
        super().__init__(*args)
        self.waited = defaultdict(list)

    def do(self, step, asker, me, facts):
        begin = asker.clock()
        if step[0] == "bank":
            Time.now += self.dice.expovariate(1 / 1_200)  # in front of the door
        super().do(step, asker, me, facts)
        self.waited[step[0]].append(asker.clock() - begin)


if __name__ == "__main__":
    shop = WithLine(4, ("nobody", "country", "Italy"))
    lines = shop.hour()
    print("               we waited   it says   in between")
    for name, waited in shop.waited.items():
        took = [line["took"] for line in lines if line["machine"] == name]
        outside, inside = sum(waited) / len(waited), sum(took) / len(took)
        print(f"{name:12} {outside:>8,.0f} ms {inside:>6,.0f} ms "
              f"{outside - inside:>9,.0f} ms")
```

```text
               we waited   it says   in between
cache               1 ms      1 ms         0 ms
database           24 ms     24 ms         0 ms
card office       183 ms    183 ms         0 ms
bank            1,387 ms    223 ms     1,165 ms
```

The bank is right, and so are we. It needs 223 ms from the moment at which it begins. But we have waited 1,165 ms before that, and no line of its log knows about it. For the others, both sides agree within a millisecond.

If you only look at the bank's screen, you will never find this. So the asker has to measure, too. In OpenTelemetry, each call to another machine gets two spans for this reason: one for the side that asks, and one for the side that answers.

</details>

<details class="check" markdown="1">
<summary>Solution 3: only the two together</summary>

```python
# Goes below the program from "In code".
class TwoTogether(Shop):
    """Slow only if both are true: version 2.82, and from Switzerland."""

    def do(self, step, asker, me, facts):
        both = facts["version"] == "2.82" and facts["country"] == "Switzerland"
        where = "database" if both else "nobody"
        self.fault = where, "server", facts["server"]
        super().do(step, asker, me, facts)


def suspects_together(lines, slow=1_000):
    own, visit = own_time(lines), {line["id"]: line for line in lines}
    where, _ = suspects(lines, slow)
    there = [line for line in lines if line["machine"] == where]
    found = []
    for one, two in itertools.combinations(FACTS, 2):
        groups = defaultdict(list)
        for line in there:
            facts = visit[line["request"]]
            groups[facts[one], facts[two]].append(own[line["id"]] > slow)
        for (this, that), group in groups.items():
            share = sum(group) / len(group)
            found.append((share, len(group), f"{one} {this}, {two} {that}"))
    return sorted(found, reverse=True)


if __name__ == "__main__":
    lines = TwoTogether(4, None).hour()
    where, alone = suspects(lines)
    print(f"One fact alone, at the {where}:")
    for _, fact, value, with_it, others in alone[:2]:
        print(f"  {with_it:>4.0%} with {fact} {value}, "
              f"{others:.0%} of the others")
    print("Two facts together:")
    for share, seen, names in suspects_together(lines)[:3]:
        print(f"  {share:>4.0%} of {seen} with {names}")
```

```text
One fact alone, at the database:
   34% with country Switzerland, 0% of the others
   15% with version 2.82, 0% of the others
Two facts together:
  100% of 190 with version 2.82, country Switzerland
   39% of 206 with page search, country Switzerland
   36% of 123 with server C, country Switzerland
```

Each fact alone is only a little suspicious. 34% of the Swiss customers are slow, so 66% aren't, and that would send many people in the wrong direction. Only the pair is clear: 100%, and nobody else.

With 5 facts there are 10 pairs, and with 30 facts, 435. If you try enough of them, some pair will look bad by chance. So the program also shows how many visits stand behind a share. 100% of three visits means nothing. 100% of 190 does.

</details>

<details class="check" markdown="1">
<summary>Solution 4: too many lines</summary>

```python
# Goes below the program from "In code".
def keep(lines, one_in=100, slow=1_000):
    """All lines of the slow visits, and those of one in a hundred others."""
    dice, weight = random.Random(3), {}
    for line in lines:
        if not line["parent"]:  # the visit is over, now we know how it went
            if line["took"] > slow:
                weight[line["request"]] = 1
            elif dice.random() < 1 / one_in:
                weight[line["request"]] = one_in  # it stands for a hundred
    return [line for line in lines if line["request"] in weight], weight


if __name__ == "__main__":
    lines = Shop(4, ("card office", "country", "Switzerland")).hour()
    kept, weight = keep(lines)
    print(f"{len(lines):,} lines, {len(kept):,} of them kept")
    (_, every), (_, some) = suspects(lines), suspects(kept)
    print(f"  first suspect with all lines:      {every[0][1]} {every[0][2]}")
    print(f"  first suspect with the kept lines: {some[0][1]} {some[0][2]}")
    slow = sum(line["took"] > 1_000 for line in lines if not line["parent"])
    kept_slow = sum(1 for w in weight.values() if w == 1)
    for how, share in (
        ("really slow", slow / 5_000),
        ("counted in the kept lines", kept_slow / len(weight)),
        ("counted with weights", kept_slow / sum(weight.values())),
    ):
        print(f"  {how + ':':<34} {share:.1%}")
```

```text
13,902 lines, 460 of them kept
  first suspect with all lines:      country Switzerland
  first suspect with the kept lines: country Switzerland
  really slow:                       1.3%
  counted in the kept lines:         55.3%
  counted with weights:              1.2%
```

3% of the lines are enough to find the suspect. But the kept ones aren't a picture of the shop any more. Among them, more than half are slow, because you have kept those on purpose.

If you want to count, each visit has to count for as many as it stands for. A slow one stands for itself, and each of the others for a hundred. Then it's 1.2%, which is close to the truth. It's even better to take the meters for counting, because they have seen every visit.

And note *when* `keep` decides: at the end, when the page is done. At the front door, nobody knows yet that this visit will be slow.

</details>

<details class="check" markdown="1">
<summary>Solution 5: an alarm that lets you sleep</summary>

```python
# Goes below the program from "In code".
MINUTES, VISITS = 7 * 24 * 60, 300


def week():
    """Errors in each minute: thirty spikes, a hard trouble, one that creeps."""
    dice = random.Random(5)
    share = [0.0002] * MINUTES
    for minute in dice.sample(range(MINUTES), 30):
        share[minute] = 0.05
    troubles = {"hard": (3_000, 3_045), "creeping": (7_000, 7_360)}
    for name, (begin, end) in troubles.items():
        for minute in range(begin, end):
            share[minute] = 0.02 if name == "hard" else 0.005
    errors = [sum(dice.random() < p for _ in range(VISITS)) for p in share]
    return errors, troubles


def over(errors, minute, window, limit):
    """Did more than this share of all visits fail, in the last minutes?"""
    last = errors[max(0, minute - window + 1):minute + 1]
    return sum(last) > limit * VISITS * window


def nervous(errors, minute):
    return over(errors, minute, 1, 0.01)


def calm(errors, minute):
    hard = over(errors, minute, 60, 0.003) and over(errors, minute, 5, 0.01)
    creeping = (over(errors, minute, 360, 0.002)
                and over(errors, minute, 30, 0.002))
    return hard or creeping


if __name__ == "__main__":
    errors, troubles = week()
    for rule in (nervous, calm):
        loud = [minute for minute in range(MINUTES) if rule(errors, minute)]
        # Within half an hour, it is still the same call.
        calls = [now for before, now in zip([-99, *loud], loud)
                 if now - before > 30]
        print(f"{rule.__name__}: {len(calls)} calls in a week")
        for name, (begin, end) in troubles.items():
            heard = [minute - begin for minute in loud if begin <= minute < end]
            after = f"after {heard[0]} minutes" if heard else "never"
            print(f"  the {name} trouble: noticed {after}")
```

```text
nervous: 31 calls in a week
  the hard trouble: noticed after 0 minutes
  the creeping trouble: noticed after 3 minutes
calm: 2 calls in a week
  the hard trouble: noticed after 4 minutes
  the creeping trouble: noticed after 145 minutes
```

The nervous alarm looks at one single minute. It rings 31 times, and 28 of these are spikes that are over before you have found the light switch. Who will still get up at the 29th?

The calm one asks two windows at once. The long one says whether it's *worth* getting up: were there so many errors that somebody is really hurt? The short one says whether it's *still going on*. Both have to say yes. For the creeping trouble, the same two questions are asked with a longer window and a lower limit.

It pays with time. The hard trouble is noticed after 4 minutes, and the creeping one only after two hours and 25 minutes. That is fine, because it does less harm per minute. So the rule isn't "ring as early as possible". It is: ring when a certain amount of harm has been done.

</details>

<details class="check" markdown="1">
<summary>Solution 6: how long must the door stay closed?</summary>

This one plays the hour seven times, so it takes about a minute.

```python
# Save it next to lampshop.py
from lampshop import HOUR, Shop


class WithDoor(Shop):
    """Somebody stands at the door and lets in only a part of the visitors."""

    door = 1.0

    def visit(self, page, lamp):
        if self.crowd.random() < self.door:
            yield from super().visit(page, lamp)


def try_it(door, seconds):
    shop = WithDoor("retry-storm").play()  # until 14:20
    shop.door = door
    shop.time.later(seconds, setattr, shop, "door", 1.0)  # and then all at once
    shop.time.run(HOUR + 900)
    later = [request for request in shop.done if request.start > HOUR + 600]
    return sum(not request.ok for request in later) / len(later)


for door, seconds in ((1, 60), (1 / 3, 60), (1 / 3, 300), (1 / 10, 60),
                      (1 / 10, 120), (0, 30), (0, 45)):
    print(f"{door:>4.0%} of the visitors for {seconds:>3} seconds: "
          f"ten minutes later, {try_it(door, seconds):.0%} errors")
```

```text
100% of the visitors for  60 seconds: ten minutes later, 93% errors
 33% of the visitors for  60 seconds: ten minutes later, 93% errors
 33% of the visitors for 300 seconds: ten minutes later, 92% errors
 10% of the visitors for  60 seconds: ten minutes later, 93% errors
 10% of the visitors for 120 seconds: ten minutes later, 0% errors
  0% of the visitors for  30 seconds: ten minutes later, 93% errors
  0% of the visitors for  45 seconds: ten minutes later, 0% errors
```

Two thirds fewer visitors for five minutes, and the storm still goes on. A tenth for a minute isn't enough either. The line in front of the database has to become *empty*. As long as a single question waits for more than three seconds, it is asked again, and this feeds the line.

If nobody comes in, the line is empty after 45 seconds, and from then on, the shop carries everybody again, all at once. 30 seconds are too short, and you begin again at zero. So don't look at the clock when you close the door. Look at the line, and open again when it's empty.

</details>

<details class="check" markdown="1">
<summary>Solution 7: the report</summary>

> **14:20, hardly anybody gets a page, for 24 minutes.** (Kim, Lou, Ben)
>
> **What started it.** A restart of the database, as planned. It took 45 seconds.
>
> **What made it big.** Each server asks again after three seconds, up to three times. The database works on every question, even if nobody waits for its answer any more. So after the 45 seconds, it had several times as much to do as before, and it never caught up.
>
> **What made it long.** The screen said "database 100% busy", and we thought that it was too small. Nobody asked why it was large enough yesterday, with as many visitors.
>
> **What we change.** The servers get a budget for retries (Kim, by Friday). The database throws away questions that are older than three seconds (Lou, by Friday). There is a switch that closes the door, and we try it out on Tuesday (Ben).

Compare yours with these four questions. Does it have times and numbers? Does it say more about *big* and *long* than about the start? Is there a name and a day next to each change? And could Ben read it aloud to the whole company without having to be ashamed?

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
each piece of work, on each machine
    gets a note:   number of the visit, who asks,
                   what the asker's clock says
    leaves a line: the note, and how long it took

the picture of a visit
    take all lines with its number, from all logs
    hang each line under the one that asked for it
    own time = how long it took
               - how long those took whom it asked

who is it?
    where = the machine that has lost most of the time
    take all pieces of work done there, slow and quick
    for each fact: server, version, country ...
        share of slow ones with it, and without it
    the largest difference is the first suspect
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import itertools
import random
from collections import Counter, defaultdict
from contextlib import contextmanager


class Meter:
    """It counts in buckets: a dozen numbers, however many requests there are."""

    EDGES = [10, 20, 50, 100, 200, 500, 1_000, 2_000, 5_000, 10_000]  # milliseconds

    def __init__(self):
        self.counts = Counter()

    def add(self, took):
        for edge in self.EDGES:
            if took <= edge:
                self.counts[edge] += 1
                return
        self.counts[99_999] += 1  # slower than all edges

    def under(self, share):
        """So many of all took no longer than this. under(0.99) is the p99."""
        seen, needed = 0, share * sum(self.counts.values())
        for edge in sorted(self.counts):
            seen += self.counts[edge]
            if seen >= needed:
                return edge


class Time:
    now = 0.0  # the true time, in milliseconds. No machine can see it


class Machine:
    """It has a log of its own, and a clock of its own that is never quite right."""

    numbers = itertools.count(1)

    def __init__(self, name, clock_off):
        self.name, self.clock_off, self.log = name, clock_off, []

    def clock(self):
        return Time.now + self.clock_off

    def note(self, me):
        """This goes along with every question to another machine."""
        return {"request": me["request"], "parent": me["id"], "asked": self.clock()}

    @contextmanager
    def work(self, what, note=None, **facts):
        """One piece of work. In the end, one line goes into the log."""
        me = {"id": next(self.numbers), "machine": self.name, "what": what, **facts}
        me |= note or {"request": me["id"], "parent": None, "asked": self.clock()}
        me["start"] = self.clock()
        yield me
        me["took"] = self.clock() - me["start"]
        self.log.append(me)


# What a page needs: which machine, what, for how many milliseconds, and what that needs.
STEPS = {
    "home": [("cache", "the home page", 1)],
    "lamp": [("cache", "is it here?", 1), ("database", "one lamp", 20)],
    "search": [("database", "find lamps", 60), ("database", "their stars", 15)],
    "buy": [("database", "one lamp less", 10),
            ("bank", "charge the card", 40, ("card office", "is it good?", 180)),
            ("database", "write the order", 10)],
}
FACTS = {
    "page": {"home": 40, "lamp": 35, "search": 15, "buy": 10},
    "server": {"A": 25, "B": 25, "C": 25, "D": 25},
    "version": {"2.81": 70, "2.82": 30},
    "country": {"Germany": 55, "Austria": 20, "Switzerland": 15, "Italy": 10},
}


class Shop:
    def __init__(self, seed, fault):
        self.dice, self.fault = random.Random(seed), fault
        off = {"A": 4, "B": -9, "C": 2, "D": 0, "cache": -3, "database": -120,
               "bank": -340, "card office": 95}
        self.machines = {name: Machine(name, ms) for name, ms in off.items()}

    def hour(self, visits=5_000):
        for _ in range(visits):
            facts = {fact: self.dice.choices(list(of), of.values())[0]
                     for fact, of in FACTS.items()}
            Time.now = self.dice.uniform(0, 3_600_000)
            web = self.machines[facts["server"]]
            with web.work(f"the page {facts['page']}", **facts) as me:
                Time.now += self.dice.uniform(3, 9)
                for step in STEPS[facts["page"]]:
                    self.do(step, web, me, facts)
        return [line for machine in self.machines.values() for line in machine.log]

    def do(self, step, asker, me, facts):
        name, what, takes, *inside = step
        machine = self.machines[name]
        with machine.work(what, asker.note(me)) as mine:
            Time.now += takes * self.dice.uniform(0.7, 1.3)
            where, fact, value = self.fault
            if where == name and facts[fact] == value:  # the reader doesn't know this
                Time.now += self.dice.uniform(1_500, 3_000)
            for other in inside:
                self.do(other, machine, mine, facts)


def waterfall(lines, request):
    """All that was done for one request, in the order in which it was asked for."""
    steps = defaultdict(list)
    for line in lines:
        if line["request"] == request:
            steps[line["parent"]].append(line)

    def show(line, begin, depth):
        print(f"{begin:>6,.0f} {line['took']:>7,.0f}  {'  ' * depth}{line['machine']}: "
              f"{line['what']}")
        for step in sorted(steps[line["id"]], key=lambda step: step["asked"]):
            show(step, begin + step["asked"] - line["start"], depth + 1)

    print(" after   takes  (ms)")
    show(steps[None][0], 0, 0)


def own_time(lines):
    """How long a machine was at it, without the time in which it waited for others."""
    own = {line["id"]: line["took"] for line in lines}
    for line in lines:
        if line["parent"]:
            own[line["parent"]] -= line["took"]
    return own


def suspects(lines, slow=1_000):
    """Where is the time lost? And what do the visits have in common to which it happens?"""
    own, visit = own_time(lines), {line["id"]: line for line in lines if not line["parent"]}
    lost = Counter()
    for line in lines:
        if own[line["id"]] > slow:
            lost[line["machine"]] += own[line["id"]]
    where = lost.most_common(1)[0][0]
    there = [line for line in lines if line["machine"] == where]  # compare like with like
    found = []
    for fact in FACTS:
        for value in FACTS[fact]:
            with_it, others = [], []  # True for each slow one, False for each quick one
            for line in there:
                has_it = visit[line["request"]][fact] == value
                group = with_it if has_it else others
                group.append(own[line["id"]] > slow)
            if with_it and others:
                share, rest = sum(with_it) / len(with_it), sum(others) / len(others)
                found.append((share - rest, fact, value, share, rest))
    return where, sorted(found, reverse=True)


if __name__ == "__main__":
    lines = Shop(seed=4, fault=("card office", "country", "Switzerland")).hour()
    visits = [line for line in lines if not line["parent"]]
    meter = Meter()
    for visit in visits:
        meter.add(visit["took"])
    average = sum(visit["took"] for visit in visits) / len(visits)
    print(f"{len(visits):,} visits, {average:.0f} ms on average, p50 up to "
          f"{meter.under(0.5)} ms, p99 up to {meter.under(0.99):,} ms\n")

    slowest = max(visits, key=lambda visit: visit["took"])
    waterfall(lines, slowest["request"])

    where, found = suspects(lines)
    print(f"\nThe time is lost here: {where}. Of all who come by there, slow are")
    for _, fact, value, with_it, others in found[:3]:
        print(f"  {with_it:>4.0%} with {fact} {value}, {others:.0%} of the others")

    dice, right = random.Random(1), 0
    for night in range(100):
        name = dice.choice(["cache", "database", "bank", "card office"])
        fact = dice.choice(["server", "version", "country"])
        fault = name, fact, dice.choice(list(FACTS[fact]))
        where, found = suspects(Shop(night, fault).hour(1_000))
        right += (where, *found[0][1:3]) == fault
    print(f"\n100 nights, each with a fault that nobody knows: {right} found")
```

</div>
</div>

Output:

```text
5,000 visits, 77 ms on average, p50 up to 50 ms, p99 up to 5,000 ms

 after   takes  (ms)
     0   3,243  B: the page buy
     8      11    database: one lamp less
    19   3,214    bank: charge the card
    64   3,170      card office: is it good?
 3,233      10    database: write the order

The time is lost here: card office. Of all who come by there, slow are
  100% with country Switzerland, 0% of the others
   15% with version 2.82, 13% of the others
   15% with server A, 13% of the others

100 nights, each with a fault that nobody knows: 100 found
```

## At work: one number through three services

The same with real web servers. Three services talk to each other over HTTP, and all of them write into one log. The number travels in a header, `X-Request-Id`.

```python
import contextvars
import logging
import random
import threading
import time
from http.client import HTTPConnection
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

journey = contextvars.ContextVar("journey", default="")
dice = random.Random(4)  # so that you get the numbers of this page. At work: uuid.uuid4().hex
paper, doors = [], {}


class Paper(logging.Handler):
    """Every line gets the number of the journey, and nobody has to think of it."""

    def emit(self, record):
        paper.append(f"{journey.get()} {record.name:<5} {record.getMessage()}")


logging.basicConfig(level=logging.INFO, handlers=[Paper()])


def service(name, work):
    log = logging.getLogger(name)

    class Door(BaseHTTPRequestHandler):
        def do_GET(self):
            # Whoever comes from outside gets a new number. All others bring one along.
            journey.set(self.headers["X-Request-Id"] or f"{dice.getrandbits(32):08x}")
            begin = time.monotonic()
            log.info("got  %s", self.path)
            answer = work(self.path).encode()
            log.info("done %s, %.1f s", self.path, time.monotonic() - begin)
            self.send_response(200)
            self.send_header("X-Request-Id", journey.get())  # so that a visitor can quote it
            self.send_header("Content-Length", str(len(answer)))
            self.end_headers()
            self.wfile.write(answer)

        def log_message(self, *args):
            pass

    server = ThreadingHTTPServer(("127.0.0.1", 0), Door)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    doors[name] = server.server_port


def ask(name, path):
    wire = HTTPConnection("127.0.0.1", doors[name], timeout=5)
    wire.request("GET", path, headers={"X-Request-Id": journey.get()})
    answer = wire.getresponse()
    return answer.headers["X-Request-Id"], answer.read().decode()


def page(path):
    ask("stock", path)
    return ask("bank", path)[1]


def stock(path):
    time.sleep(0.08)
    return "taken"


def bank(path):
    time.sleep(1.2 if path == "/buy/8" else 0.2)
    return "paid"


if __name__ == "__main__":
    for work in (page, stock, bank):
        service(work.__name__, work)
    numbers = {}

    def visitor(lamp):
        numbers[lamp], _ = ask("page", f"/buy/{lamp}")

    visitors = [threading.Thread(target=visitor, args=[lamp]) for lamp in (7, 8, 9)]
    for thread in visitors:
        thread.start()
        time.sleep(0.05)
    for thread in visitors:
        thread.join()
    print("All lines, as they came:", *paper, sep="\n")
    print(f"\ngrep {numbers[8]}")
    print(*[line for line in paper if line.startswith(numbers[8])], sep="\n")
```

Output:

```text
All lines, as they came:
3c6da5d7 page  got  /buy/7
3c6da5d7 stock got  /buy/7
4da4f9fc page  got  /buy/8
4da4f9fc stock got  /buy/8
3c6da5d7 stock done /buy/7, 0.1 s
3c6da5d7 bank  got  /buy/7
1a6916c7 page  got  /buy/9
1a6916c7 stock got  /buy/9
4da4f9fc stock done /buy/8, 0.1 s
4da4f9fc bank  got  /buy/8
1a6916c7 stock done /buy/9, 0.1 s
1a6916c7 bank  got  /buy/9
3c6da5d7 bank  done /buy/7, 0.2 s
3c6da5d7 page  done /buy/7, 0.3 s
1a6916c7 bank  done /buy/9, 0.2 s
1a6916c7 page  done /buy/9, 0.3 s
4da4f9fc bank  done /buy/8, 1.2 s
4da4f9fc page  done /buy/8, 1.3 s

grep 4da4f9fc
4da4f9fc page  got  /buy/8
4da4f9fc stock got  /buy/8
4da4f9fc stock done /buy/8, 0.1 s
4da4f9fc bank  got  /buy/8
4da4f9fc bank  done /buy/8, 1.2 s
4da4f9fc page  done /buy/8, 1.3 s
```

Read the first part and try to say which visit was slow, and where. Then read the second part.

- **Nobody hands the number on.** Look at `page`, `stock` and `bank`: they don't know that there is a number. `ContextVar` is a variable that every thread has for itself. The front door fills it, `ask` sends it along, and `Paper` puts it in front of each line. This is the trick with which it can work in a program with 400 functions.
- **Give the number to the customer, too.** It's in the header of the answer. Put it on the error page: "Something went wrong. If you call us, please tell us this number: 4da4f9fc." Then the call takes one minute instead of twenty.
- **Take no numbers from strangers.** Here, whoever sends a number gets it. At the real front door, throw away what comes from outside, and always make a new one.

**Where the number gets lost.** A new thread begins with empty context variables, and so does the pool of a `ThreadPoolExecutor`. Take the context along:

```python
from contextvars import copy_context

threading.Thread(target=send_mail)                              # loses the number
threading.Thread(target=copy_context().run, args=[send_mail])   # takes it along
```

With `asyncio`, `create_task` and `to_thread` do this by themselves. And if you put a job into a [queue](/distributed-systems/scaling/work-queues/), then write the number into the job. Otherwise the story ends there, and the bill that never came is another riddle.

**You don't have to write this yourself.** [OpenTelemetry](https://opentelemetry.io/docs/languages/python/) exists for nearly all languages. It hooks into the libraries for the web and for databases, so your own code hardly changes, and it draws the picture of Step 3. Between machines, it sends the number in a header that all such tools understand, [`traceparent`](https://www.w3.org/TR/trace-context/):

```text
00-4bf92f3577b34da6a3ce929d0e0e4736-00f067aa0ba902b7-01
version, visit, who asks, "keep this one"
```

## At work: what is everybody waiting for?

This program is the photo from Step 6. It has 12 workers and 3 connections, and the bank doesn't answer.

```python
import queue
import sys
import threading
import time
import traceback
from collections import Counter
from contextlib import contextmanager

connections = queue.Queue()
for number in range(3):
    connections.put(number)
bank_answers = threading.Event()


@contextmanager
def borrow():
    connection = connections.get()
    try:
        yield connection
    finally:
        connections.put(connection)


def charge_card():
    bank_answers.wait()


def buy():
    with borrow():
        charge_card()


def show_lamp():
    with borrow():
        time.sleep(0.01)


def photo():
    """Where does everybody stand at this moment? Who stands at the same place is counted."""
    ways = Counter()
    for frame in sys._current_frames().values():
        names = [part.name for part in traceback.extract_stack(frame)
                 if part.filename == __file__]
        ways[" > ".join(names)] += 1
    return ways


if __name__ == "__main__":
    for work in [buy] * 3 + [show_lamp] * 9:
        threading.Thread(target=work, daemon=True).start()
        time.sleep(0.02)
    for way, workers in photo().most_common():
        print(f"{workers:>3}  {way}")
    bank_answers.set()
    time.sleep(0.5)
    print("The bank answers again. Still at work:", threading.active_count() - 1)
```

Output:

```text
  9  show_lamp > borrow
  3  buy > charge_card
  1  <module> > photo
The bank answers again. Still at work: 0
```

`sys._current_frames()` gives you the place of every thread at this moment. Nine stand in `borrow`, and three in `charge_card`. As soon as the bank answers, all of them are done.

But what about a program that is already hanging, and that has no function `photo`? You can take the photo from outside, without stopping it:

| Program | Photo |
| --- | --- |
| Python | `py-spy dump --pid 4711` |
| Python with `asyncio`, 3.14 and later | `python -m asyncio ps 4711` |
| Java | `jstack 4711` |
| Go | `kill -QUIT 4711` (this one ends the program) |

If you can't install anything on your servers, let the program prepare for it. With `faulthandler.register(signal.SIGUSR1)` in its first lines, it writes down where all threads stand whenever you send `kill -USR1 4711`.

### And the database?

It can take a photo as well. This is PostgreSQL, while one sale waits for the bank and two more want the same lamp:

```sql
SELECT pid, state, wait_event_type AS waits, pg_blocking_pids(pid) AS for,
       date_trunc('second', now() - xact_start) AS open, left(query, 12) AS last
FROM pg_stat_activity
WHERE backend_type = 'client backend' AND pid <> pg_backend_pid()
ORDER BY xact_start;
```

```text
 pid  |        state        | waits  |  for   |   open   |     last
------+---------------------+--------+--------+----------+--------------
 9855 | idle in transaction | Client | {}     | 00:00:13 | UPDATE lamps
 9857 | active              | Lock   | {9855} | 00:00:09 | UPDATE lamps
 9859 | active              | Lock   | {9857} | 00:00:06 | UPDATE lamps
 9862 | idle                | Client | {}     |          | SELECT id, s
```

Read the column `for`: 9859 waits for 9857, and 9857 waits for 9855. And 9855 waits for nobody in the database. Its state is `idle in transaction`: it has changed the row, has been open for 13 seconds, and does *nothing*. The database waits for our program, and our program waits for the bank.

This is the end of the chain. And it's the line that most people overlook, because it looks so harmless. If you have to help at once, `SELECT pg_terminate_backend(9855)` throws it out. The repair is the same as before. Never keep a transaction open while you wait for somebody outside. And with the setting `idle_in_transaction_session_timeout`, the database throws such a one out by itself.

### What it is called elsewhere

| On this page | In books and tools |
| --- | --- |
| the four numbers at a door | the four **golden signals** |
| the meter with buckets | **histogram** |
| number 99 of 100 | **p99**, a **percentile** |
| the number that travels along | **trace id**, request id, correlation id |
| one piece of work with its line | **span** |
| the picture | **trace**, waterfall |
| keep only some of the visits | **sampling** |
| the photo | **stack dump**, thread dump. Many photos: a **profiler** |
| "99.9% of all visits work" | **service level objective**, SLO |
| what may still go wrong this month | **error budget** |
| the one who types nothing | **incident commander** |
| the report of the day after | **postmortem** |

## Where it shows up

- **On every team that runs something.** The four numbers come from a [chapter of Google's book](https://sre.google/sre-book/monitoring-distributed-systems/) about running large systems. There they are called latency, traffic, errors and saturation.
- **In your tools.** Prometheus collects meters with buckets, Grafana draws them, and Jaeger or Tempo show the picture of a visit. The large clouds have all of this built in.
- **In your browser.** Press F12 and open *Network*. The picture there is the same: one long bar, a staircase or a gap.
- **In a hospital, in an airplane, on a railway.** The report without blame comes from there. In aviation, people can report their own mistakes without being punished for them, and this is why others hear of them.

## The paper

At Google, a single search touches so many machines that nobody knows them all. This paper tells how they made the way of one request visible without asking a single team to change its program.

{% include paper.html id="sigelman-2010" %}

You have already met the paper about the slow one in a hundred, *The Tail at Scale*, on the page about [overload](/distributed-systems/operations/overload/#the-papers).

## Limits

- **You only see what somebody measures.** If no line of the log has the country in it, nobody will ever find Switzerland. When you have searched for a long time, ask at the end: which number would have told us at once? Then add it.
- **What goes together isn't yet the cause.** Perhaps Swiss customers are slow because they use another kind of card. A comparison gives you a suspect. Only a test shows whether it's the right one.
- **Keeping everything costs money.** So most teams keep only some of the visits. If this is decided at the front door, the strange ones get lost, because nobody knows yet that they will be strange. It's better to decide at the end, and to keep all those that were slow or had an error. But then don't count in what you have kept (exercise 4).
- **A log remembers everything.** No passwords, no card numbers. For people, write down a number and not the name.
- **It has to be there before.** On the day when it breaks, you can only use the meters that were already running, and the handles that you have tried before.

## Check yourself

<details class="check">
<summary>A page asks 20 services at the same time and waits for all of them. Each one is slow in 1 of 100 cases. How many pages are slow, and what can you do?</summary>
<p>1 − 0.99<sup>20</sup> = 18%. Ask fewer services, or make the page without the answers that come too late. Or ask a second server if an answer takes longer than usual, and take whichever comes first.</p>
</details>

<details class="check">
<summary>The database is 4% busy, and all pages are slow. A colleague wants to move to a larger database. What do you look at first?</summary>
<p>If nobody is working, somebody is waiting. Take a photo of the workers: for what? Perhaps for a connection, for a row, or for another company. Then go along the chain until you come to somebody who waits for nobody.</p>
</details>

<details class="check">
<summary>The bank shows you its screen: a p99 of 300 ms. You measure 4 seconds. Who is right?</summary>
<p>Perhaps both. The bank measures from the moment at which it begins to work. You measure from the moment at which you ask. So the time is lost in between: a line in front of the bank's door, the network, or a line on your own side, such as a small pool of connections to the bank.</p>
</details>

<details class="check">
<summary>A new version went live at 13:50, and the trouble began at 14:05. Is it the new version?</summary>
<p>It's a suspect. If the trouble needs time to fill something up, a quarter of an hour fits well. But compare: do servers with the old version have the trouble, too? Did the number of visitors change at 14:05? And taking it back is cheap. So say what you expect, and try it.</p>
</details>

<details class="check">
<summary>After a restart, all is well for an hour, and then it's slow again. The next restart helps, too. What do you know, and what do you look at?</summary>
<p>Something is filling up and gets emptied by the restart. Don't look for something that breaks. Look for a number that climbs all the time: memory, connections, open files, threads, the length of a list. And look <em>before</em> the next restart.</p>
</details>

<details class="check">
<summary>You keep all slow visits and one in a hundred of the others. In what you have kept, 55% are slow. Your boss sees this. What do you say?</summary>
<p>That you have kept the slow ones on purpose. Each of the others stands for a hundred visits. With these weights, it's about 1%. For the question "how many?", take the meters. For the question "why?", take the visits that you have kept.</p>
</details>

<details class="check">
<summary>An alarm says "processor above 90%", and it rings every night at two. What do you do with it?</summary>
<p>Find out whether anybody is hurt at two. If it's only the job of the night, which uses the free time, then all is well, and the alarm has to go. Let it ring for what people notice, such as slow pages or errors. An alarm that rings for nothing teaches everybody to sleep on.</p>
</details>
