---
title: Field Test
description: "25 stories from ordinary work, and nobody tells you which page of the course they belong to. For some of them, the first idea is wrong, and for one the right answer is to build nothing. Each has a hint, a repair that holds with the trap next to it, and what a complete answer says. Then five broken programs, and you repair them."
kind: list
level: Intermediate
time: 510 min
prereqs:
  - /distributed-systems/putting-it-together/choosing-the-tool/
  - /distributed-systems/putting-it-together/designing-a-system/
  - /distributed-systems/putting-it-together/when-it-breaks/
---

On the page about sagas, the answer is a saga. You knew that before you had read the question. And on [When It Breaks](/distributed-systems/putting-it-together/when-it-breaks/), you knew at least that something had broken.

Here, nobody tells you anything. There are 25 stories, the way somebody would tell them at your desk. They come from the whole course, in no order. For many of them, the first idea that comes to mind is wrong. That isn't meanness. It's the idea that most teams have, too. And at least once, the right answer is to build nothing at all.

After the stories, there are five broken programs, and you repair them.

## The rules

1. Take a sheet of paper, and 15 minutes for each story. Open nothing yet.
2. **Tell it.** Who acts? Who remembers something? What does each of them know, and when? If you have to guess a line, put a question mark next to it.
3. **Take one thing away**, as on [Choosing the Tool](/distributed-systems/putting-it-together/choosing-the-tool/#step-2-take-one-thing-away). Which kind of trouble is it? Perhaps it's two kinds, or none.
4. **Write three sentences:** what has happened, what you would do, and *why nothing cheaper holds*.
5. **Carry it through**, with the three looks from [Carrying It Through](/distributed-systems/foundations/carrying-it-through/). *What is here already?* The damage that is done, and everybody whom you can't change. *How do I get there?* The steps, and the way back. *What happens to it at work?* Pull the plug, do it twice, let two come at once, let one fall asleep. Say what it leans on, and do one sum. Not every look finds something in every story. Write "nothing" then, and say why.
6. Now open the boxes, one after the other. If the hint is enough, close the page again and go on by yourself.

Then give yourself up to three points for each story. One if you have seen the trouble. One if your repair holds, and you have said why nothing cheaper does. And one if you have everything that is in the last box. That one is hard to get, and most of it comes out of rule 5. It's the difference between a repair that works today, and one that lets you sleep.

Two or three stories a day are better than all of them at once. And write your answers down. What you have only thought, you will find in the box, and then you will believe that you said it.

## The first five

### 1. The gate

> Our parking garage has a gate and an app. You press the button, the app sends "move" to the gate, and the gate opens. If it's open already, it closes. The radio down there is bad. So when no answer comes within two seconds, the app sends "move" again. Since then, the gate sometimes goes up and comes straight down again. Yesterday, there was a car under it.

<details class="check" markdown="1">
<summary>A hint</summary>

The app has sent something and has heard nothing. Three different things can have happened. What does the second "move" do in each of the three?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Half done.** No answer can mean three things. The message got lost, the answer got lost, or the gate is only slow. In the first case, the second "move" is right. In the two others, it closes a gate that has just been opened.

The word is wrong. "Move" says what should *change*, so it does something different each time. Say how it should *be*: "open". Now you can send it ten times, and the gate is open. It is [harmless to repeat](/distributed-systems/foundations/retries-and-idempotency/#step-2-some-operations-are-already-harmless-to-repeat), and the app may go on trying until it gets an answer.

There is nothing cheaper, because this is only one word. Waiting for five seconds instead of two makes it rarer. Not sending it again leaves people standing in front of a closed gate.

**The trap:** give each press a number, and let the gate remember the numbers. That holds, too, and for a payment it's the right tool. But here, the gate would need a memory that survives a power cut. "Open" needs none.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **Old messages.** An "open" can get stuck somewhere and arrive after a minute, when the car has long gone. Then the gate stands open all night. So the gate closes by itself after a while, whatever anybody has sent.
- **No "close" at all.** If the gate closes by itself, nobody needs that word. And with only one word, two people can't contradict each other.
- **The car under the gate** is no matter for messages. A sensor at the gate looks, and no app may overrule it. [Only the ends can know](/distributed-systems/foundations/retries-and-idempotency/#step-9-only-the-ends-can-know).
- **The screen.** The app shows what the gate *reports*, and not what it has sent.

</details>

### 2. The garden

> Our program waters the garden of the museum, every night at 2:55, for ten minutes. It has done so since April. On the last Sunday in October, the garden was a lake. The meter says that the water ran for 70 minutes. Nobody had changed anything.

```python
start = datetime.now()
valve.open()
while datetime.now() - start < timedelta(minutes=10):
    time.sleep(1)
valve.close()
```

<details class="check" markdown="1">
<summary>A hint</summary>

What else happens in this one night, in the whole country? And what does the clock on the wall show five minutes after the start?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**None of the four kinds.** Nothing has broken, nobody else is there, and there is only one machine. The program asks the wrong clock.

In this night, the clocks in Europe go back from 3:00 to 2:00:

```text
the wall     passed   now-start
2:55          0 min       0 min
2:00 again    5 min     -55 min
2:55 again   60 min       0 min
3:05         70 min      10 min
```

At 3:05, it finally stops.

A machine has [two clocks](/distributed-systems/time/physical-clocks/#step-3-a-machine-has-two-clocks). One tells you *when* it is, and it can be set. The other one only counts on, and it tells you *how long* something has taken. "For ten minutes" is a question of how long. So take `time.monotonic()`.

**The trap:** tell the clock its time zone, with `datetime.now(our_zone)`. Now it knows that the clocks go back in this night, so it should be right. We tried it: 70 minutes again. Python subtracts two times of the same zone as if you had read them off the wall. With `timezone.utc`, it would have been ten minutes in this night. But that clock can be set, too, whenever the machine notices that it is wrong.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **The beginning.** In this night, 2:55 comes twice, so the garden may be watered twice. And in one night in spring, 2:55 doesn't come at all. Choose a time that comes exactly once, such as 4:00, or write down "October 25: done".
- **The program dies at 3:00, with the valve open.** So the first thing it does after a start is to close the valve. And don't save the numbers of `time.monotonic()` in a file. When the machine starts again, they begin anew.
- **The last line of defense** is the valve itself. It closes after 15 minutes if nobody says anything. That's a [lease](/distributed-systems/consensus/locks-and-leases/#step-2-a-lock-holder-can-die), and the best place for it is the thing that can do harm.

</details>

### 3. Three copies

> At 10:12, a colleague wanted to delete the test customers, and forgot the second half of the command. Now 4,000 real customers are gone. "Don't panic," says our boss. "That's what we have three copies of the database for."

What do you do this morning, and what do you tell the boss?

<details class="check" markdown="1">
<summary>A hint</summary>

What does a copy do with a command that it gets from the leader? And what have all the other customers been doing since 10:12?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**None of the four kinds.** Nothing came at once, nothing broke, and no copy was behind. That's just it. The command was carried out perfectly, on all three machines, within a second. Copies help when a *machine* breaks. When a *command* is wrong, they [copy that, too](/distributed-systems/replication/leader-follower/#step-9-the-wrong-command-is-copied-too).

What you need is the past: a backup, and the log of everything since then. Take a new machine, load last night's backup onto it, and play the log up to 10:11:59. There they are, your 4,000 customers. Copy these rows back into the real database.

Nothing cheaper holds. The backup alone ends last night, and the log alone doesn't know what it began with.

**The trap:** setting the whole database back to 10:11:59. The customers are there again, and everything that the others have ordered since then is gone. Bring back the *rows*, and not the *time*.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **First, don't make it worse.** Write down the exact time. Stop every job that draws conclusions from customers who are missing, such as the one that sweeps away orders without a customer at night.
- **What have the 4,000 been doing?** Some of them couldn't log in, and signed up again. So put a row back only if there is no new one for the same person.
- **Have you ever done it?** A backup that nobody has ever restored is only a hope. And how long does it take with *your* amount of data?
- **Next time:** such a command first says how many rows it would hit, in a transaction that isn't finished yet. And a copy that is an hour behind, on purpose, gives you an hour to notice.

</details>

### 4. The shopping list

> Kim and Lou share a shopping list on their phones. When something changes, the app saves the whole list. Kim is at the store, down in the basement, without a network, and crosses out the milk. At home, Lou adds coffee. Kim comes up the stairs, the phone has a network again, and the coffee is gone.

<details class="check" markdown="1">
<summary>A hint</summary>

What did Kim's phone say at the top of the stairs? And what would Kim have said?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Two at once**, and **old news**. Both changed a copy of their own, and neither knew of the other. One at a time, or with only one copy, the coffee would still be there.

Kim's phone sends the whole *list*. So it also says something about the coffee, namely that there is none. But Kim knew nothing of any coffee. Send only what each of them has *done*: "milk: crossed out", "coffee: added". Every item gets [a number of its own](/distributed-systems/replication/crdts/#step-4-sets-and-the-problem-with-removing), and then the two changes fit together in any order.

Why nothing cheaper?

- *The newer list wins.* Then one of the two always loses something, and the clock of a phone decides who.
- *A version number, and "somebody has changed the list, please look again".* That's honest, and for a long text it's [the right thing](/distributed-systems/concurrency/atomics-and-cas/#step-8-compare-a-version-not-the-value). But what should Kim do with this message, between the shelves? The program can do it alone: take the new list, and cross out the milk once more.

**The trap:** to cross something out, delete its row. A third phone has been lying in a drawer for a week, and still has the milk. It wakes up, sees that the others lack an item, and kindly adds it again. So whoever removes something leaves a note behind: "number 17 is gone".

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **Both change the same item.** Kim crosses out "milk", and Lou makes "two bottles of milk" of it. No program can know what they want. Choose the harmless side: it stays on the list.
- **Both add coffee.** These are two items with two numbers, and the list shows both. People can live with that.
- **When do the notes go away?** Say after 90 days. A phone that has been away for longer doesn't send its old list. It gets the whole one anew.
- **Kim sees the change at once.** The phone doesn't wait for a network.

</details>

### 5. Messages by the month

> Our chat keeps its messages on eight machines, each month on another one, so that old messages are easy to find. In the evening, 60,000 messages come in every second. One machine can write 20,000. We thought that eight times 20,000 would be plenty. But every evening one machine is red, and the seven others are asleep.

<details class="check" markdown="1">
<summary>A hint</summary>

Which machine gets a message that is written right now?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Too much**, at one single place. Everything that is written now has today's date, so all of it goes to the same machine. The seven others keep the past. You have bought eight machines, and you write with one.

Look for a key that is different for messages which arrive at the same moment, and [which is part of nearly every question](/distributed-systems/scaling/partitioning/#step-6-choose-the-key-from-the-questions). What do people ask for? They open a group, and want to see its last 50 messages. So split by *group*, and [sort by time inside](/distributed-systems/scaling/partitioning/#step-4-both-with-a-key-in-two-parts). One question goes to one machine, and the writing is spread over all eight.

Nothing cheaper holds. 60,000 a second don't fit on one machine that can do 20,000, whatever you do to it.

**The trap:** split by the number of the message. That spreads the writing even better. But now, whoever opens a group asks all eight machines, and waits for the slowest. And people open groups far more often than they write.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **One enormous group** is one key, and it lies on one machine. [Give it several parts](/distributed-systems/scaling/partitioning/#step-8-hot-keys), but only if you have measured that it's needed.
- **The ninth machine.** With `group % 8`, [nearly everything moves](/distributed-systems/scaling/partitioning/#step-5-the-modulo-trap) when you buy one more. Take a fixed number of slots, or [a ring](/distributed-systems/scaling/consistent-hashing/).
- **What you lose.** To throw away an old month, you could empty one machine. Now it's a job on all eight.
- **Moving house**, while people go on chatting. From today on, new messages go to the new places. Look in both. Move the old ones in peace.

</details>

## The second five

### 6. The volleyball club

> Our volleyball club has 140 members. We'd like to know who has paid, and who comes to practice on Tuesday. A friend who works at a large company has made us a drawing: six services, each with a database of its own, Kafka in the middle, and Kubernetes below. What do you think of it?

<details class="check" markdown="1">
<summary>A hint</summary>

How many clicks is that in a week? Then go through the boxes, and for each one say what breaks without it.

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Nothing from this course.** If every member clicks ten times a week, that is one click every seven minutes. An old phone could serve this club. [One program, one database, one small machine](/distributed-systems/foundations/why-distributed/#at-work-is-one-machine-enough). For the first year, a shared table will do.

Each box in the drawing cures a trouble that the club doesn't have, and brings one that it doesn't have yet. "Paid" and "member" in two databases? Now every payment is a saga. Kafka in the middle? Now something can come twice, or in another order. And who looks at it on a Sunday?

**The trap:** improving the drawing. "Three services would be enough." "I'd take RabbitMQ instead of Kafka." Then you talk about *which*, and nobody has asked *whether*.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **A backup**, at another place, that somebody has restored once. It's the only thing from this course that the club really needs.
- **Who looks after it** when you have moved to another city? That speaks for something boring.
- **A number at which you would think again.** A single machine gets along with some thousands of clicks a second.
- **Something kind for the friend.** The drawing is right, for a company with 300 programmers. There, the boxes keep *teams* apart, and not the load.

</details>

### 7. Move now

> Our chess program thinks in a thread of its own until you press *Move now*. Then another thread sets `stop` to `true`. But it doesn't stop. I've boiled it down to this:

```java
static boolean stop = false;

// the thread that thinks
while (!stop) {
    positions++;
}
```

> To see what was going on, I put a `System.out.println(positions)` into the loop. Now it stops at once. I took it out, and it ran for ever again. Can I just leave the line in?

<details class="check" markdown="1">
<summary>A hint</summary>

Look at the loop with the eyes of the compiler, which knows nothing of any other thread. Who in there ever changes `stop`?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Old news**, and the old copy isn't on another machine. It's inside the same one. Nobody in this loop changes `stop`. So the compiler looks at it once, before the loop, and makes "for ever" of the rest. [It is allowed to](/distributed-systems/concurrency/memory-visibility/#step-3-the-compiler-rearranges-your-code). We ran it, and five seconds after the button it was still counting, every time.

`println` takes a lock inside. After that, the thread looks at `stop` again. This is a side effect, and no promise.

One word turns it into a promise: `static volatile boolean stop`. Whoever reads a `volatile` field sees what was written last. The word for each language is [in a table](/distributed-systems/concurrency/memory-visibility/#at-work-a-stop-flag-and-settings-that-change). In Python, it's `threading.Event`.

**The trap:** leaving the line in, because it works now. With the next version of Java, it may not. If you can't say why something helps, it isn't a repair yet.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **`volatile` is no lock.** If two threads do `positions++`, some of the steps still get lost. That takes an atomic counter, or one counter for each thread.
- **A thread that sleeps doesn't look.** If it waits for the network, it sees the flag only when it wakes up. So wake it, or never wait without a limit.
- **What you hand over together with the flag** has to be written *before* the flag. Then whoever sees the flag sees the rest as well.

</details>

### 8. One building left

> We have five servers for our most important data, three in the old building and two in the new one. "Any two may fail," said the one who planned it. On Monday, the power went off in the old building, and everything stood still. But we had a whole building left! What did we do wrong?

<details class="check" markdown="1">
<summary>A hint</summary>

Count the votes that are left. And what do the two in the new building know about the other three?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Nothing is broken.** It does what it should. (Did you say *half done*, because all would be well in the world in which nothing breaks? But nothing is left behind here. When the power is back, all goes on. The system refuses to work with two of five, and somebody has decided that.) Two of five are no majority. And the two can't know whether the others have no power, or whether only the cable between the buildings is cut. If they went on alone, you would have two leaders after the next cut cable.

"Any two may fail" is right, for two *servers*. But a building takes all its servers along. So count buildings. However you spread five servers over two buildings, one of them has at least three. [You need a third place](/distributed-systems/consensus/raft-in-production/#two-buildings-are-not-enough): two, two, and one.

**The trap:** a sixth server, three here and three there. Now a majority is four, and no building has it alone. Until now, only the old building could stop you. From now on, each of them can.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **The third place has to be a real one**, with its own power and its own line. If that line runs through the old building, you have gained nothing.
- **It may be small.** It votes and keeps the log, and it never leads.
- **What it costs.** Every write now waits for an answer from another building. In the same city, that is a millisecond or two.
- **Can the rest carry the load?** The two servers in the new building suddenly get all the customers.
- **If there is no third place** and it happens: a person makes sure that the old building is really off, and only then tells the two to go on alone. The last few entries may be missing. Practice it before you need it.

</details>

### 9. Voice to text

> We turn voice messages into text. In the evening, 30 of them come in every second, and each one needs a place on a graphics card for two seconds. That makes 60 places, so we've bought five machines with twelve each. A message by itself is done in two seconds. But in the evening, people wait for up to half a minute. At least nothing is wasted: all 60 places are busy, 100% of the time.

<details class="check" markdown="1">
<summary>A hint</summary>

30 a second is an average. What happens in a second with 40? And when do you make up for it?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Too much**, by a hair. [Exactly enough isn't enough](/distributed-systems/operations/waiting-and-capacity/#step-2-why-is-exactly-enough-not-enough). In one second 22 come, and in the next one 38. A place that stays empty in a quiet second is lost. What is left over from a busy second stays in line. With nothing in reserve, the line doesn't get short again.

We let a program play this evening 20 times, for an hour each:

| Places | Wait more than 0.1 s |
| --- | --- |
| 60 | 97 of 100 |
| 66 | 21 of 100 |
| 72 | 4 of 100 |
| 84 | 1 of 2,000 |

With 60 places, people waited for 12 seconds on average at the end of the hour, and for 26 in the worst evening. The rule of thumb is 60 + 2 × √60, or 76 places. With twelve on each, this takes seven machines. And one more, because one may be missing: eight.

**The trap:** a longer line. It makes nothing faster. It only turns a "no" into half a minute.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **100% busy is no praise.** It's the alarm. Put the *waiting* on the screen, or the age of the oldest message.
- **Make it shorter.** If a message took 1.5 seconds, only 45 places would be busy on average, and 45 + 2 × √45 is 59. Then your 60 would do, as long as no machine dies.
- **After an outage.** If everything stands still for ten minutes, 18,000 messages are waiting. With 84 places you do 42 a second, twelve more than come in. So [it takes 25 minutes](/distributed-systems/operations/waiting-and-capacity/#step-3-how-long-does-it-take-to-make-up-for-a-lost-minute) until everything is as before.
- **Does everybody have to wait alike?** Whoever is looking at the chat right now could go first.

</details>

### 10. Pounds and kilograms

> For each parcel, our service sends a message like `{"parcel": 88, "weight": 12}`. These are pounds. Now the company wants kilograms. Fourteen programs of six teams read these messages. Some of them are days behind, because the messages lie in a queue. One runs only once a year. Our plan is that all of them change over together, on the first of March at noon. Will that work?

<details class="check" markdown="1">
<summary>A hint</summary>

At noon on the first of March, what lies in the queue? And what does a program do that reads 5.4, and believes that these are pounds?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Half done.** It can't happen in one moment. (Did you play the world in which nothing breaks, find the damage still there, and say *none of the four*? No program stops here, that is true. But in that world, no change is ever on its way either: all fourteen readers and every message in the queue would be new at noon. Here it is the *change* that stops in the middle. Did you say *old news*? That is near, because the old readers go by an old meaning. But no copy catches up by itself here, so that ladder has no rung for you.) For a while there will be old and new messages, and old and new readers, in every combination. The bad thing about it is that *nobody gets an error*. A reader sees 5.4, takes it for pounds, and puts too few stamps on the parcel. [NASA lost a spacecraft](https://science.nasa.gov/mission/mars-climate-orbiter/) like that in 1999. One program wrote in English units, and the next one read them as metric.

Never change what a name means. Put something new next to it:

```text
{"parcel": 88,
 "weight": 12, "weight_kg": 5.4}
```

Nobody notices anything. Then the teams change over, each one when it suits them. When nobody reads `weight` any more, it can go. These are the same [small steps](/distributed-systems/operations/changing-a-running-system/#step-6-small-steps) as with a table.

Nothing cheaper holds. A day that suits six teams, an empty queue, and a program that runs again in December: you won't get all of that on the first of March.

**The trap:** `{"parcel": 88, "weight": 5.4, "unit": "kg"}`. It looks tidy. But an old reader doesn't know the word `unit`, and skips it. It reads 5.4, and believes in pounds. A new field can't change the meaning of an old one, for somebody who doesn't know the new one.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **The order.** First, the writer writes both. Then the readers change, one after the other. Last of all, the old field goes.
- **How do you know that nobody reads it any more?** Ask the teams. If you only watch for a month, [the one that runs once a year](/distributed-systems/operations/changing-a-running-system/#step-7-what-is-the-oldest-thing-that-can-still-turn-up) won't show up.
- **Old messages** have no `weight_kg`. Some are still in the queue, and some may lie in a log for years. A new reader has to get along with them, and calculate it from `weight`.
- **You may keep the old field for ever.** It costs a few bytes.
- **Put the unit into the name:** `weight_kg`, `wait_seconds`. Then the next one doesn't happen.

</details>

## The third five

### 11. Nobody can get in

> In our program, every project has *owners*. They may do everything, and also remove other owners. Of course we check that there is always one left. This morning, a customer wrote: "Nobody can get into our project any more." It had had two owners, Ines and Omar. Yesterday they had an argument. Now it has none.

```sql
BEGIN;
SELECT count(*) FROM owners WHERE project = 7;    -- 2, so go on
DELETE FROM owners WHERE project = 7 AND person = 'Omar';
COMMIT;
```

<details class="check" markdown="1">
<summary>A hint</summary>

Ines removes Omar. What does Omar do at the same moment? Which row does each of the two change?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Two at once.** Both look, and both see two owners. Ines deletes Omar's row, and Omar deletes Ines' row. These are two *different* rows, so for the database there is no conflict. You know this from [the two doctors](/distributed-systems/transactions/isolation/#step-6-two-doctors-the-hole-in-the-photograph).

Two cheaper repairs look good here. We tried both on PostgreSQL, 100 times each, with two people who press at the same moment:

- *A transaction.* It's there already. It sees to it that all of it happens, or nothing. It doesn't keep others from looking at the same time. Nobody was left, 100 times out of 100.
- *One single statement:* `DELETE ... WHERE ... AND (SELECT count(*) ...) > 1`. That helps when both want the same row. Here, each of them wants the other one's. Nobody was left, 100 times out of 100.

So [give them something to bump into](/distributed-systems/transactions/isolation/#step-9-give-them-something-to-bump-into). First, lock the row of the project, with `SELECT ... FROM project WHERE id = 7 FOR UPDATE`. Then count. The second one waits, and then sees that only one is left. Or choose the level *serializable*, where the database refuses one of the two, and you try again. With either of them, one owner was left, 100 times out of 100.

**The trap:** the level *repeatable read*. It sounds like more safety. But now each of them looks at a photograph of their own, with two owners in it. Nobody was left, 100 times out of 100.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **After waiting, look at everything again**, not only at the number. Say there are three owners. Ines removes Omar. Then it is Omar's turn, and there are still two left, so the number is fine. But Omar isn't an owner any more, and may not remove anybody.
- **The other ways out.** Somebody deletes their account, or leaves the company. The same rule has to hold there. So it belongs in one function, or in the database.
- **How many projects have no owner already?** One query tells you. Let it run every night from now on.
- **A sum that doesn't fit.** Between the count and the commit there are perhaps 5 ms. If a project loses an owner twice a year, the chance that both fall into the same 5 ms is about one in three billion. And yet it happened. When a sum says "never" and a customer says "this morning", one of your numbers is wrong. Either the gap is much wider than you think: measure it, because a mail that is sent inside the transaction makes seconds out of it. Or the two didn't press by chance: they had an argument, and each went to remove the other. And what does the repair cost? One lock on one row for a few milliseconds, a few times a day. Nobody will ever wait for it. So "it is rare" is no reason to leave it.

</details>

### 12. The greenhouse

> Three thermometers hang in our greenhouse, so that one of them may break. The heating takes the average of the three, and goes on when it is below 10 degrees. On Saturday night there was frost. The thermometers said 4, 5 and 85. The heating stayed off, and the tomatoes are dead.

<details class="check" markdown="1">
<summary>A hint</summary>

What was the average? If you had stood there yourself, which of the three would you have believed?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**One of them lies.** It hasn't fallen silent, it goes on talking, and that is worse. (In a world where nothing breaks, it wouldn't lie. But no step was left half done, and asking again gives you the same 85. So the ladder for *half done* has nothing for you.) The average is 31 degrees, and it's nowhere that warm. A single one that is wrong can pull an average as far as it likes.

[Take the one in the middle](/distributed-systems/consensus/byzantine-faults/#three-sources-for-one-price), here 5. Then the third one can say what it wants. The middle one always stands between two honest ones, or is honest itself.

A cheaper repair would be to ignore everything above 60 degrees. That catches the 85. But perhaps the broken one says 24 next time, which looks like a nice spring day. Then the average is 11, and the heating stays off again.

**The trap:** "A liar! For that, you need four." You need the fourth when *several* have to agree by messages, and the liar tells each of them something else. Here, one heating reads all three by itself.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **The same cause for all.** If all three hang on one cable, or next to the same warm pipe, or come out of the same box, they'll be wrong together. Then the one in the middle is wrong as well.
- **Tell somebody.** If one is far away from the middle one, there has to be an alarm. Otherwise you run on two for months, and nobody knows. The next one that breaks kills the tomatoes.
- **Old values.** A dead thermometer may leave its last number standing, "21 degrees", for three days. So each value needs a time, and one that is too old doesn't count.
- **If only one is left, or none?** Decide beforehand which mistake is cheaper. Heating for nothing costs ten euros. So when in doubt, heat.

</details>

### 13. The watchman

> Our watchman program asks each of the 600 game servers every second: "Are you there?" If one doesn't answer for five seconds, it is struck off the list, and its players are sent to the others. Last night at 3:10, 500 servers were struck off within ten seconds. All 500 were perfectly well. A minute later, the other 100 really did die.

<details class="check" markdown="1">
<summary>A hint</summary>

500 servers die within the same ten seconds. Is there another explanation?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Half done**, in its purest form: no answer, and no way to know why. [Slow, dead and cut off all look the same](/distributed-systems/foundations/partial-failure/#step-4-slow-and-dead-look-the-same). If *one* server doesn't answer, it's probably the server. If 500 don't answer at once, it's probably *you*. It was the watchman's own line.

The repair has two parts:

- **A limit.** The watchman may strike off only a few at a time, say 3%. If more are missing, it strikes off nobody, keeps the list as it is, and wakes up a person. An old list with six dead servers in it is much better than a new one with 100 living ones.
- **A second opinion.** Before it strikes off number 17, it asks a few of the others: "Can *you* reach number 17?" That is how [SWIM](/distributed-systems/scaling/gossip/#step-5-swim-failure-detection-by-gossip) does it.

A cheaper repair would be to wait for five minutes instead of five seconds. But a line can also be down for six minutes. And now you notice a real death five minutes late.

**The trap:** a second watchman. If it does the same, there are now two who can strike off 500. It only helps if both have to *agree*, and if they stand in different places.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **Why did the 100 die?** The players of 500 servers came to them, all at once. That's *too much*. So the moving needs a limit as well: so many players per second, and no server above 80%.
- **Two sums.** Say that each server is half full. Then the players fill 300 servers. With no server above 80%, they need 300 / 0.8 = 375, so 225 of the 600 may go, and not one more. The 100 that were left got six times their own work. And the limit of 3%? It is 18 servers. If a server dies once in 200 days, three of the 600 die on an ordinary day, hours apart. Eighteen within five seconds don't happen by themselves. So the limit never stands in the way of a real death, and whatever goes beyond it is the watchman's own trouble, or a whole room. A person has to look at both.
- **"Suspected" before "dead".** No new players go there, and those who are there may stay.
- **The way back.** A server that answers again gets back onto the list by itself.
- **A game that runs twice.** On the servers that were struck off, people were still playing. If their game is started again somewhere else, there are two of it. Give each start [a number that grows](/distributed-systems/consensus/locks-and-leases/#step-4-fencing-tokens), and let only the highest one save its result.

</details>

### 14. Kilometers on Monday

> Our app counts how many kilometers people run in our city, and shows a number for each day. On Tuesday morning, Monday had 41,200 kilometers. On Tuesday evening it had 43,900, and on Friday 44,300. The newspaper had printed the first number. Now it writes that we make it all up. The boss wants numbers that don't change any more.

<details class="check" markdown="1">
<summary>A hint</summary>

Where was the phone during the run? When did the run take place, and when did you hear of it?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Old news.** You hear of a run later than it happened. There is no network in the woods, and some people open the app again only on Thursday. [When it happened, and when it arrived](/distributed-systems/scaling/batch-and-stream/#step-6-event-time-and-processing-time), are two different times.

So none of the numbers was wrong. Each was right for what was known at that moment. The boss can have numbers that don't change, but they have a price:

| How | What you get |
| --- | --- |
| Count a run on the day when it arrives | never changes, and is never right. Monday's run in the woods counts for Thursday |
| Wait for a week, then print | never changes, nearly right, and a week late |
| Show it at once, and correct it | early, right in the end, and it changes |

For the app, take the third, and write "so far" next to the number. For the newspaper, take the second: every Monday, it gets the numbers of the week before last. Two readers want two different things. So give them two numbers with two names.

**The trap:** counting runs on the day when they arrive, because it looks so calm. After a day with a bad network, you get a lazy Monday and a record on Tuesday. Neither of them has happened.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **How long do you wait?** Don't guess. Take an old month, and look how many percent had arrived after one, two and seven days.
- **Phones are wrong about the time.** One run took place in 1970, and another one tomorrow. Put them aside. A single phone mustn't be able to open a new day.
- **Whose Monday?** The one of the person who runs, where they run.
- **The same run twice**, because the phone got no answer and sent it again. Every run needs a number of its own.

</details>

### 15. Two hundred files

> At night, 20 workers add up the sales of the day, and put 200 files into a folder in the cloud. At six in the morning, a report reads everything in the folder, and writes one number for the boss. Three or four times a year, this number is much too small. There is never an error anywhere.

<details class="check" markdown="1">
<summary>A hint</summary>

How does the report know how many files there should be?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Half done.** In those nights, something was slow, or a worker died, and at six there were only 170 files. The report can't know that. It reads what is there, and calls it "everything".

The workers may write their files whenever they like, because a file that nobody knows harms nobody. When *all* of them are there, one more small file is written, as the very last thing: [a list with the 200 names](/distributed-systems/frontier/object-storage/#step-4-which-files-count). The report reads this list, and then only the files that are on it. If there is no list, there is no number.

A cheaper repair would be to begin at seven. That makes it rarer, and in the worst night it's still wrong.

**The trap:** counting the files. It's always 200, isn't it? A worker dies after five of its ten files. Another one does all ten again, and gives them new names. For a moment there are 200 files in the folder. Five parts are in there twice, and five are missing. A list has *names* on it, so it doesn't matter what else lies around.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **An alarm, if there is no list at six.** The real damage was that nobody noticed anything for years.
- **Two at once.** Somebody starts the whole job a second time, and both want to write a list. The storage can do ["only if there is none yet"](/distributed-systems/frontier/object-storage/#step-5-two-servers-one-list), so only one of them wins.
- **What is left over** has to be swept away. But only after some days, because somebody may still be writing.
- **A second number next to the first**, like "200 files, 1.2 million sales". Then a person can see at a glance whether it can be right.

</details>

## The fourth five

### 16. Lift 12

> The settings of our 90 ski lifts lie on three servers, so that one of them may fail. We write to the first one that answers, and it passes the change on to the two others. We read from the first one that answers. On Thursday, somebody closed lift 12 because of the wind. On the next screen, in the same room, it was still open for another 20 seconds.

One of the three may still be down at any time. How does everybody get to see the newest setting?

<details class="check" markdown="1">
<summary>A hint</summary>

You write to one, and read from one. Draw three circles, and mark those that know the new value. How many do you have to ask, so that you surely meet one of them?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Old news.** Say "done" only when *two* have the new value. Ask *two* when you read, and take the answer with the higher version number. Two of three and two of three [always have one in common](/distributed-systems/replication/quorums/#step-3-make-the-sets-overlap). And one may be down, for both.

Are there cheaper ways?

- *Write to all three, read from one.* That's quick for reading. But when one of them is down, nobody can close a lift any more.
- *Always ask the same one.* This holds, too, until it dies. Then somebody has to decide who comes next, and [that's more work](/distributed-systems/consensus/the-problem/), not less.

**The trap:** to believe that this is now like a single copy. Somebody writes "closed", and until now it has reached only one server. One screen happens to ask this one, and shows "closed". A moment later, the next screen asks the two others, and shows "open". So whoever sees two different answers [first writes the newer one to a second server](/distributed-systems/replication/quorums/#step-8-is-it-like-one-copy-now), and only then shows it.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **Where does the version number come from?** Whoever writes asks two servers first, takes the highest number, and adds one. And they put their own name behind it, in case somebody else does the same at this moment.
- **Two write at once**, "closed" and "open". The higher number wins, and the other one gets lost without a word. If somebody has to be told, you need "only if it's still version 7", and for that you need a leader.
- **A write that reached only one server** and then failed is *not* "not done". It may turn up later. Send it again, with the same number, until two have it.
- **No answer at all.** A lift that can't find out whether it may run stands still. Decide such things beforehand.
- **The sum, and its price.** Count for each choice how many may be down. Writing to 2 and reading from 2: one may be down for both, and 2 + 2 is more than 3. Writing to 3 and reading from 1: none for writing. With five servers, it is 3 and 3, and two may be down. The price is that every question now goes to two servers. If each screen asks once a second for 90 lifts, 90 questions a second become 180. That is nothing. And where did the 20 seconds come from? From the passing on, which nobody waited for. Now the writer waits for it, so closing a lift takes as long as the second-fastest server needs.

</details>

### 17. Once in 300

> One of our tests fails about once in 300 runs. It's never the same line, and never on my laptop. We've set it up so that a test that fails is tried again, up to three times in all. Since then, everything has been green.

Can it stay like that?

<details class="check" markdown="1">
<summary>A hint</summary>

How often do your customers do what this test does?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Two at once**, nearly always. A test that does the same thing every time and comes out differently depends on something that isn't the same every time: the order of two threads, a clock, the network, the dice.

With three tries, it only fails once in 27 million runs. That hasn't made the *mistake* rarer. It has made the *message* rarer. If your customers do the same thing 100,000 times a day, it goes wrong 300 times a day. And there, nobody presses a button to try again.

So run this one test 10,000 times in a night, and give it bad luck: pauses in random places, and more threads than processors. [All the chance in it comes from one number](/distributed-systems/operations/testing/#step-5-where-does-the-chance-come-from), and this number is printed when it fails. Then you have a run that goes wrong *every* time, and can look for the reason in peace.

**The trap:** "It's only the test." Perhaps it is. Many tests wait for 50 milliseconds, and then look whether something has arrived. On a busy machine it takes 60. But you only know that when you have found it. And then the test needs a repair, too: it waits *until* something has arrived, for ten seconds at most.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **Until it's found**, trying again may stay, if every failure is counted and shown. What is repeated in silence is forgotten.
- **When is it repaired?** 300 green runs say little. A test that fails once in 300 gets through 300 runs in 37 of 100 cases. After 1,500 runs, it's less than one in 100.
- **People get used to it.** Whoever sees green on the second try every week soon stops reading what the first one said.

</details>

### 18. The cabin

> With us, groups can rent a cabin in the mountains. One person starts it, and invites the others. Everybody has 14 days to pay their share. After ten days, a reminder goes to those who haven't paid. When all have paid, we rent the cabin. If not, everybody gets their money back. We've written it down just like that: one thread for each group, with a `sleep` of ten days. In the test, with ten seconds, it works. But in real life, nobody ever gets a reminder.

<details class="check" markdown="1">
<summary>A hint</summary>

How often do you put a new version on the server? And what happens to somebody who sleeps there?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Half done.** Each new version stops the program, and all the threads that sleep in it. With a new version every few days, no thread gets to see its tenth day. After that, nobody knows any more that group 17 was waiting for something.

What takes 14 days mustn't live in the memory of a program. It's a row in the database: group 17, *collecting*, remind on March 10, over on March 14. And a small program asks once a minute: "Whose time has come?" That is [a saga in one table](/distributed-systems/transactions/sagas/#at-work-a-saga-in-one-table). The steps are pay, pay, pay, rent, and the way back is to return the money.

When do you go up one rung? If you have ten such stories, with many branches. Then [an engine for durable execution](/distributed-systems/frontier/durable-execution/#step-6-three-days-of-sleep) takes over the notebook. With it, you may really write "sleep for ten days", and it holds.

**The trap:** wait with a new version until nobody sleeps any more. That day never comes. And a machine can always die.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **The last second.** The last one pays at the very moment when the small program ends the group. Both change the row *only if it still says "collecting"*. One of them comes too late. If it's the payment, the money goes back.
- **The small program dies in the middle.** It does the same thing again. So each return of money needs [a key](/distributed-systems/foundations/retries-and-idempotency/#step-3-for-everything-else-a-key).
- **The cabin is taken after everybody has paid.** That's the worst moment for a no. If you can, reserve it at the very beginning, with an end date.
- **Groups that began under the old version.** The new one has to get along with their rows.

</details>

### 19. On the building site

> On a building site, everybody writes messages on tablets. The app sorts them by the time at which they were written, by the clock of the tablet. Yesterday, somebody read this:

```text
14:03  Ida: Is the power off
            on the third floor?
14:05  Ada: I need some light.
            I'm switching it on.
14:06  Ben: Yes, it's off.
```

> But Ben had answered *before* Ada switched it on. Nobody was hurt, but it was close.

<details class="check" markdown="1">
<summary>A hint</summary>

What had Ada read before writing? Could the app have known that?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Old news**: three tablets, three clocks. Ben's was two minutes ahead. If you sort by [the clocks of several machines](/distributed-systems/time/physical-clocks/#step-4-timestamps-cannot-order-close-events), an answer can stand above its question, and a warning above the all-clear.

If all messages pass through one server, take the lowest rung. The server numbers them in the order in which they come in. Ada had read Ben's message, so it had been at the server before Ada's.

And if the tablets have to manage without a server, down in the basement? Then the app still knows something that no clock knows: when Ada wrote, Ben's message was on Ada's screen already. So each tablet [counts](/distributed-systems/time/lamport-clocks/#step-3-a-counter-that-respects-the-order). Whatever it has seen, its next message gets a higher number. Ida has 1, Ben 2, and Ada 3. The clocks may say what they like.

**The trap:** set the clocks better. With one second instead of two minutes, it becomes rare. And then it happens when two people write within the same second, which is when something is going on.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **Two messages that don't know of each other** have no right order, and the numbers only pretend that there is one. You can show it: "written before this answer had arrived".
- **A message from the basement comes 20 minutes late.** Show both, where it belongs and that it's new. Otherwise nobody sees it further up.
- **A question of life and death doesn't belong in a chat.** Real electricians hang a padlock on the switch, and keep the key in their pocket. As long as they are working, nobody can switch it on. It isn't the message that protects them, but [the thing itself, which refuses](/distributed-systems/consensus/locks-and-leases/#step-4-fencing-tokens).

</details>

### 20. From three to five

> We had a cluster with three servers, A, B and C, which elect a leader by majority. To be safer, we've added D and E. We wrote a file with all five names, copied it to every server, and restarted them one after the other. First D and E, then C. At that moment, for a few minutes, there were two leaders. Both took orders.

<details class="check" markdown="1">
<summary>A hint</summary>

Stop the film right after C. Which server knows which list? And how many are a majority of each list?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Two lists**, and so two majorities:

```text
A and B count by     A B C
  2 of 3 are a majority
C, D and E count by  A B C D E
  3 of 5 are a majority
```

If you said *old news*, you were right. With only one copy of the list, it couldn't happen, and A and B still count by the old one. But being behind for a few minutes is normally harmless, and here it isn't. The two groups have no server in common, so nobody was there to say "I have already voted for somebody else". A majority only protects you as long as everybody counts by *the same* list.

So the list isn't a file that you copy. It's an entry in the log, like every other one, and [it changes by one server at a time](/distributed-systems/consensus/raft-in-production/#step-2-changing-the-members-safely): from three to four, and then from four to five. If two lists differ by a single name, any two majorities share a server.

Nothing cheaper holds. "All at the same moment" doesn't exist with five machines. And "very quickly" only makes it rarer.

**The trap:** switch all of them off, copy the file, and switch all of them on. This does hold, if you can afford the pause. But you have to be sure that every single one is off before the first one is switched on again. If you overlook one, you'll see the same film again.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **A newcomer first listens, and doesn't vote.** Its log is empty. If it counts at once, you need three votes of four, and one of the four isn't ready.
- **Don't stay at four.** Of four, you need three. So only one may fail, as with three servers.
- **The next one only when the last change is agreed.** Otherwise two half changes are on their way at once.
- **The damage.** When the two groups met again, the orders of one leader were thrown away, although the customers had heard "done". Somebody has to look for them in the old logs, and call these people.

</details>

## The last five

### 21. Twelve sofas

> Since Friday, 18:04, twelve sofas have been locked in our database. Nobody can sell them, and nobody can delete the order. The database shows a transaction with the word *prepared*. It comes from the program that changes the shop and the warehouse together, with a two-phase commit. This program crashed on Friday evening, and has been running on a new machine since then. "Let's roll it back," says one colleague. "Let's commit it," says the other one.

<details class="check" markdown="1">
<summary>A hint</summary>

Who knows how it was going to end? And what has the warehouse done?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Half done**, in the one place where a database mustn't decide by itself. With *prepared*, it has promised: "I can do it, and I'm waiting for your word." It is [in doubt](/distributed-systems/transactions/two-phase-commit/#step-4-in-doubt). The warehouse may have done its part long ago. So both colleagues are guessing. If the guess is wrong, the sofas are gone on one side, and still there on the other.

Look it up. The program writes down its decision *before* it tells anybody. So its notebook lies on the disk of the old machine. If it says "commit", then commit here, too. If there is nothing about this order in it, then nobody was ever told to commit, and you may roll back.

**The trap:** "Restart the database, then it's gone." It isn't. To be still there after a crash is just what *prepared* is for. The same goes for a time limit after which the database rolls back by itself. That is deciding alone, only later.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **The real mistake happened on Friday.** The program moved to a new machine, and its notebook stayed behind. It belongs in a place that survives the machine.
- **The old disk is broken.** Then ask the warehouse. If it has committed, commit. If it has rolled back, or knows nothing of it, roll back. If it is in doubt, too, a person decides for both, the same for both, and writes it down.
- **An alarm** for everything that has been *prepared* for longer than a minute. It would have rung on Friday at 18:05.
- **Do you need it at all?** [An order and an outbox](/distributed-systems/transactions/two-phase-commit/#step-9-do-you-need-it-at-all) would do, and the warehouse does its part a second later.

</details>

### 22. Forty bike shops

> We rent out bikes in 40 shops. In the evening, all of them are back, and vans take them from one shop to another. Then a program calls one shop after the other: "How many bikes do you have?" This takes two hours. We own 3,000 bikes. On Monday the sum was 2,988, on Tuesday 3,009. Not a single bike has been stolen.

<details class="check" markdown="1">
<summary>A hint</summary>

The program is just talking to shop 15. A van takes ten bikes from shop 3 to shop 30. How often are they counted? And if the van drives the other way?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Two at once.** One counts, and the other one moves. Shop 3 has been counted already, and shop 30 not yet. So these ten bikes are counted twice. The other way around, nobody counts them. If all vans stood still for two hours, the sum would be right.

You don't have to stop the vans. You need 40 numbers that belong to *the same moment*. They don't have to be *asked* at the same moment. So the question is: "How many bikes did you have at 20:00?" A shop can answer that at half past nine, if it writes down what comes and goes: what is there now, minus what has come since 20:00, plus what has gone. That makes [a photograph out of a log](/distributed-systems/scaling/batch-and-stream/#step-8-state-that-survives-crashes).

And one place is still missing. Bikes that left shop 3 at 19:50 and arrived at shop 30 at 20:10 were in no shop at 20:00. They were *on a van*. So count the vans, too: sent off before 20:00, and arrived after it.

**The trap:** forty phones, and ask everybody at once. The mistake gets smaller. Then people believe the number, and that is worse.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **The clocks of the shops.** Can a bike be in two shops at 20:00, because the clocks differ? Only if they differ by more than the shortest trip takes. So seconds don't matter here.
- **The rule that must add up.** Shops and vans together have to make 3,000. Check it every evening, and look for the reason when it doesn't fit. Then a stolen bike shows, too.
- **Who needs it exactly?** For the text "about 3,000 bikes" on the website, the old way will do.

</details>

### 23. Three errors

> The new version has been running on one server for ten minutes. It has had 900 visits, and three of them ended in an error. The old version makes one error in 1,000 visits. "More than three times as bad. Take it back!" says Ava. "Three errors are nothing. Go on!" says Raj.

<details class="check" markdown="1">
<summary>A hint</summary>

How many errors would the *old* version make in 900 visits? Always the same number?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Chance**, or not. Neither of the two can know it yet. The old version makes 0.9 errors in 900 visits, on average. Sometimes it's none, and sometimes three or more, in six of 100 such stretches. So this could be bad luck. Or the new version really is three times as bad. [900 visits can't tell](/distributed-systems/operations/changing-a-running-system/#step-9-a-few-customers-first).

Two things help. First, *read the three errors*. That takes two minutes, and says more than any percentage. Are they three times the same new one? Take it back. Are they the same three that you see every day? Then go on watching.

Second, decide *beforehand* how many errors are too many, and after how many visits. For example: after 10,000 visits, the old version has ten. With 20 or more, it goes back. This sends a good version back in only one of 300 cases, and lets one that is three times as bad pass in two of 100.

**The trap:** look every minute, and stop as soon as it looks bad. Everybody looks bad at some moment. We let a program watch a version that was just as good as the old one, and look every 100 visits. In 30 of 100 cases, it seemed three times as bad at some point. Most of these were early, when a single error is enough for it.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **Compare it with what?** Not with last month. Start a second server with the *old* version at the same moment. A fresh server is slow and makes mistakes, because its cache is still empty.
- **Look at more than errors.** Is it slower? Are fewer people buying? A wrong price is no error for the program.
- **How bad is an error?** If money or data get lost, one is enough. If a picture is missing, you can wait.
- **The way back has to be cheap.** Then Ava may take it back whenever there is a doubt, and both can read the errors in peace.

</details>

### 24. Eight computers, one battle

> Eight people play a war game against each other, each on their own computer. There are thousands of soldiers, too many to send them over the line. So we only send what the *players* do: "Player 3 sends group 5 to the bridge." Every computer calculates the battle by itself. After 20 minutes, player 2 writes: "I've won!" And player 6: "Why? My castle is still standing."

<details class="check" markdown="1">
<summary>A hint</summary>

Eight copies of a machine, and each gets commands. When do they stay the same?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Copies that drift apart.** *Only one copy* would help. But this isn't old news, because nobody is behind, and waiting makes it worse and not better. This is [a replicated log](/distributed-systems/consensus/replicated-log/#at-work-two-copies-differ), and the rule is: *same commands, same order, nothing from outside*. One of the three is broken.

- *From outside* come dice that each computer throws for itself, the clock, the order of the elements in a set, and decimal numbers that two kinds of processors round differently.
- *The order* is wrong if "to the bridge" and "blow up the bridge" arrive the other way around at player 6. So somebody has to number the commands. Or all of them collect the commands of a short moment, and carry them out together, sorted by player.

And how do you find it, among 20 minutes? Every second, each computer makes a fingerprint of everything, and sends it to the others. In the first second in which two of them differ, there is your mistake. When people see it, it's long over. The makers of *Age of Empires* [have told such a story](https://www.gamedeveloper.com/programming/1500-archers-on-a-28-8-network-programming-in-age-of-empires-and-beyond). On one computer, a deer stood a tiny bit differently. Minutes later, a villager missed it with his spear, and took home no meat.

**The trap:** once a minute, one computer sends everything, and the others take it over. Then the castle jumps back up before the eyes of player 2. That is a bandage, and under it nobody looks for the mistake any more.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **Dice:** all begin with the same seed, *and* throw equally often. If one computer throws once more, for a cloud that only it draws, it's off from then on. So take two dice, one for the game and one for the pictures.
- **A player with a slow line.** Do all wait, or does the game go on without them? All computers have to decide that in the same way. So it's a command, too: "Player 4 is out, from second 812 on."
- **Somebody comes back.** They need a copy of everything, and then the commands since that moment.
- **Cheating.** Every computer knows everything, also what its player mustn't see. If that is bad, you need a server that calculates, and sends each one only what they may know.

</details>

### 25. The other side of the river

> Our library has a main building, and a small branch on the other side of the river. For everything it does, the branch asks the main building, over a single line. On Wednesday, the line was down for five hours. People stood there with books in their hands. Nobody could borrow, return, reserve or pay. "I never want to see that again," says the director. "The branch must be able to do everything by itself."

What do you answer?

<details class="check" markdown="1">
<summary>A hint</summary>

Go through everything that people do there, one by one. Who could do something at the same moment that contradicts it?

</details>

<details class="check" markdown="1">
<summary>What is it, and what holds?</summary>

**Old news**, and a choice. While the line is down, the branch only has a copy. "Everything" can't be had. But *nearly* everything can, if you don't decide it once for the whole library, but [for each thing by itself](/distributed-systems/replication/cap-and-pacelc/#step-6-four-ways-to-make-the-choice-hurt-less):

| Without the line | |
| --- | --- |
| Return a book | Yes. It's lying there, and nobody can deny it. Write it down, and send it later. |
| Borrow the book in your hand | Yes. Nobody else can be holding the same copy over there. |
| Is the card blocked? | Look at yesterday's list. At worst, somebody gets books who shouldn't. So at most three books each. |
| Pay a fee in cash | Yes, and each payment gets a number of its own. |
| Reserve the last copy of a new novel | No, or only "we'll try". Somebody over there may be doing the same. |

So the director gets four of five. For the fifth, you can say why.

**The trap:** one word for the whole system. "We're CP." "No, we're AP!" A system is neither. You choose for each question that it gets.

And a second line? It's worth its money. But if both cross the river on the same bridge, one excavator is enough.

</details>

<details class="check" markdown="1">
<summary>Complete, if you also said...</summary>

- **When the line is back**, everything that was written down is sent over, in its order, and with numbers, so that nothing counts twice.
- **When two things contradict each other**, there has to be a rule. A book was reserved over there and borrowed here. Whoever has it keeps it, and the other one gets a message.
- **Practice it.** Pull the plug on a quiet morning, four times a year. Otherwise nobody knows whether it works, on the day when it has to.
- **Say what is certain.** "Reserved, if nobody over there was faster."

</details>

## Five broken programs

Until now, you have written sentences. Now you repair. Each of the next five programs has a judge at the bottom. It lets bad things happen on purpose, and counts the damage.

Copy a program into a file and run it. Look at what the judge says *before* you look for the mistake, and write down the story that you think is behind it. Then change only the part that says `Repair this`, until the judge has nothing more to say. One rule: **every `yield` and every `moment()` stays where something could happen.** They stand for the places where others go on or the power fails, and nobody asks you whether it suits you. If you take them out, the judge is content, and the program is as broken as before. Take half an hour for each. In all five, the first idea that comes to mind isn't enough.

### Program 1: Four robots

In a hall, robots carry pallets from one place to another. While a robot works at a place, it holds the lock of this place, so that nobody else reaches in. Three of them drive in a circle: from north to south, from south to the yard, and from the yard to the north. So nobody ever comes toward anybody. The fourth one tidies up in the yard. It lifts a pallet, and puts it down at the same place.

After three seconds, the judge looks which robots haven't finished, and on which line each of them stands.

```python
import sys
import threading
import time
import traceback


class Place:
    """A place in the hall. While a robot works on it, it holds the lock."""

    def __init__(self, name):
        self.name, self.pallets, self.lock = name, 500, threading.Lock()


def move(source, target):
    """Repair this. A robot carries one pallet from one place to another."""
    with source.lock:
        time.sleep(0.001)  # it lifts the pallet
        with target.lock:
            source.pallets -= 1
            target.pallets += 1


def judge(move):
    north, south, yard = places = [Place("north"), Place("south"), Place("yard")]
    # Three robots drive in a circle, and nobody comes towards anybody.
    # The fourth one lifts pallets in the yard and puts them down where they were.
    ways = [(north, south), (south, yard), (yard, north), (yard, yard)]
    robots = []
    for source, target in ways:
        def work(source=source, target=target):
            for _ in range(100):
                move(source, target)
        name = f"{source.name} > {target.name}"
        robots.append(threading.Thread(target=work, name=name, daemon=True))
    for robot in robots:
        robot.start()
    time.sleep(3)
    for robot in robots:
        if robot.is_alive():
            line = traceback.extract_stack(sys._current_frames()[robot.ident])[-1].line
            print(f"{robot.name:<14} {line}")  # it stands still here
    print(f"{sum(not robot.is_alive() for robot in robots)} of 4 robots are done")
    print(f"{sum(place.pallets for place in places):,} pallets")


if __name__ == "__main__":
    judge(move)
```

```text
north > south  with target.lock:
south > yard   with target.lock:
yard > north   with target.lock:
yard > yard    with source.lock:
0 of 4 robots are done
1,500 pallets
```

**Repair `move`.** In the end, four of four robots should be done.

<details class="check" markdown="1">
<summary>A hint</summary>

For each robot, write down which lock it holds, and which one it is waiting for. Then imagine that the circle of the first three is gone, and look at the fourth one by itself.

</details>

<details class="check" markdown="1">
<summary>The first idea, and what the judge says</summary>

**Everybody takes the two locks in the same order**, for example sorted by name. That is [the usual fix](/distributed-systems/concurrency/locks-and-deadlock/#step-7-the-usual-fix-is-an-order), and it is right. But the judge says:

```text
north > south  with second.lock:
south > yard   with second.lock:
yard > north   with first.lock:
yard > yard    with second.lock:
0 of 4 robots are done
1,500 pallets
```

Follow it backward. The first robot waits for the south, and the second one holds it. The second one waits for the yard, and the fourth one holds it. And the fourth one? It has the lock of the yard, and is waiting for the lock of the yard. That is a circle with only one in it.

This robot was on the list before, too. But there it looked like an innocent victim. One mistake can hide another one, so let the judge look again after every repair.

</details>

<details class="check" markdown="1">
<summary>A repair that holds</summary>

```python
# Goes below the program from "Program 1: Four robots".
def move_in_order(source, target):
    if source is target:
        return
    first, second = sorted((source, target), key=lambda place: place.name)
    with first.lock, second.lock:
        time.sleep(0.001)
        source.pallets -= 1
        target.pallets += 1


if __name__ == "__main__":
    judge(move_in_order)
```

```text
4 of 4 robots are done
1,500 pallets
```

An order helps against circles of two or more. The circle of one needs a line of its own, and here there is nothing to do anyway. An `RLock`, which lets its owner in a second time, holds as well.

And there is a third way, with never more than one lock at a time: lift the pallet here, let go, and put it down there. In between, the pallet is on the robot. That is fine, as long as whoever counts [knows about the robots, too](#22-forty-bike-shops).

</details>

### Program 2: A board at the station

A train arrives, 300 people get off, and all of them look at the same board. It asks the railway company for the next departures, and keeps the answer. The company can serve ten questions at a time, and sends all the others away.

```python
import asyncio


class Railway:
    """It needs 50 ms for an answer. It serves ten at once and sends the others away."""

    def __init__(self, first_answer_fails=False):
        self.asked = self.inside = 0
        self.fails = first_answer_fails

    async def departures(self, station):
        self.asked += 1
        if self.inside == 10:
            raise ConnectionError("too many questions")
        self.inside += 1
        try:
            await asyncio.sleep(0.05)
        finally:
            self.inside -= 1
        if self.fails:
            self.fails = False
            raise ConnectionError("something went wrong")
        return f"{station}: 14:05 on platform 3"


class Board:
    """Repair this. It keeps every answer, so the railway isn't asked all the time."""

    def __init__(self, railway):
        self.railway, self.kept = railway, {}

    async def show(self, station):
        if station not in self.kept:
            self.kept[station] = await self.railway.departures(station)
        return self.kept[station]


async def look(board, people, station="Bern"):
    """So many people look at the same moment. How many of them see something?"""
    looks = [board.show(station) for _ in range(people)]
    answers = await asyncio.gather(*looks, return_exceptions=True)
    return sum(isinstance(answer, str) for answer in answers)


async def judge(Board):
    railway = Railway()
    seen = await look(Board(railway), 300)
    print(f"300 people at once:\n  {seen} see the board, questions: {railway.asked}")

    board = Board(Railway(first_answer_fails=True))
    await look(board, 1)
    print(f"a minute after an error:\n  {await look(board, 5)} of 5 see the board")

    board = Board(Railway())
    impatient = asyncio.create_task(board.show("Bern"))
    await asyncio.sleep(0.01)
    others = asyncio.create_task(look(board, 5))
    await asyncio.sleep(0.01)
    impatient.cancel()
    print(f"the first one runs for the train:\n  {await others} of 5 others see it")


if __name__ == "__main__":
    asyncio.run(judge(Board))
```

```text
300 people at once:
  10 see the board, questions: 300
a minute after an error:
  5 of 5 see the board
the first one runs for the train:
  5 of 5 others see it
```

**Repair `Board`.** The judge looks at three things: the rush, the minute after an error, and what happens when the first one who asks runs off to catch a train. With a single question, all 300 should see the board, and after that five of five, both times.

<details class="check" markdown="1">
<summary>A hint</summary>

Between `not in self.kept` and `self.kept[station] =` there is an `await`. How many people get past the first line before anybody arrives at the second? And what do you have in your hands early enough, so that you could keep it at once?

</details>

<details class="check" markdown="1">
<summary>The first idea, and what the judge says</summary>

**Keep the question, and not the answer.** The first one who comes starts it with `asyncio.create_task`, and puts it into `kept` right away. All the others wait for the same one. You know this from [Caches](/distributed-systems/scaling/caches/#at-work-one-asks-the-others-wait), and it helps:

```text
300 people at once:
  300 see the board, questions: 1
a minute after an error:
  0 of 5 see the board
the first one runs for the train:
  0 of 5 others see it
```

But look at the other two lines, which were fine before. An error is now kept like an answer, for ever. And when the first one runs off, their waiting is cancelled, and the question along with it. Five others were waiting for the same question, and get nothing.

**Or put a lock around the whole of `show`.** One asks, the others wait, and then they find the answer. The judge likes it in all three points. But the judge only knows one station. We let people look at eight stations at the same moment. The old board had all of them after 51 ms. With the lock, it took 404, because whoever wants Bern stands in line behind those who want Basel. So you would need a lock *for each station*. That holds, and it is a good answer, too.

</details>

<details class="check" markdown="1">
<summary>A repair that holds</summary>

```python
# Goes below the program from "Program 2: A board at the station".
class BetterBoard(Board):
    async def show(self, station):
        if station not in self.kept:
            question = asyncio.create_task(
                self.railway.departures(station))
            self.kept[station] = question  # the question, and not the answer
            question.add_done_callback(lambda it: self.check(station, it))
        return await asyncio.shield(self.kept[station])

    def check(self, station, question):
        if question.cancelled() or question.exception():
            del self.kept[station]  # nobody wants to keep an error


if __name__ == "__main__":
    asyncio.run(judge(BetterBoard))
```

```text
300 people at once:
  300 see the board, questions: 1
a minute after an error:
  5 of 5 see the board
the first one runs for the train:
  5 of 5 others see it
```

`shield` puts a wall between the people and the question. If somebody runs off, only their own waiting ends. And as soon as the question is done, `check` looks at it. If it is an error, it is thrown away, and the next one asks again.

One thing is still missing, and the judge doesn't look at it: this board will say 14:05 for ever. [How old may it be?](/distributed-systems/scaling/caches/#step-4-how-old-may-it-be) Perhaps 20 seconds.

</details>

### Program 3: Labels for parcels

At night, four workers print 100 labels. Each worker takes an open label, prints it, and ticks it off. At every `yield`, the others may go on. In some nights, somebody pulls the plug of a worker at such a place, and a new one takes over.

```python
import random
import sqlite3
from collections import Counter

STEPS = 0  # the time. Each step of a worker takes one second


def worker(db, printer):
    """Repair this. Take an open label, print it, tick it off, and so on."""
    while True:
        row = db.execute("SELECT id FROM labels WHERE done = 0 LIMIT 1").fetchone()
        yield  # at each yield, the others may go on, or the plug is pulled
        if row:
            printer.append(row[0])
            yield
            db.execute("UPDATE labels SET done = 1 WHERE id = ?", row)
        yield


def night(worker, seed, plugs):
    """100 labels, four workers, and somebody who pulls the plug now and then."""
    global STEPS
    dice, printer, STEPS = random.Random(seed), [], 0
    db = sqlite3.connect(":memory:", isolation_level=None)
    # You may use the last two columns for whatever you like.
    db.execute("CREATE TABLE labels (id INTEGER PRIMARY KEY, done INTEGER DEFAULT 0, "
               "worker TEXT, until INTEGER DEFAULT 0)")
    db.executemany("INSERT INTO labels (id) VALUES (?)", [(n,) for n in range(100)])
    workers = [worker(db, printer) for _ in range(4)]
    pulled = {dice.randrange(20, 300) for _ in range(plugs)}
    for STEPS in range(2_000):
        who = dice.randrange(4)
        if STEPS in pulled:
            workers[who] = worker(db, printer)  # a new one takes its place
        next(workers[who])
    printed = Counter(printer)
    return 100 - len(printed), sum(printed.values()) - len(printed)


def judge(worker):
    for name, plugs in ("100 quiet nights", 0), ("100 nights with 5 plugs pulled", 5):
        nights = [night(worker, seed, plugs) for seed in range(100)]
        missing, twice = (sum(numbers) for numbers in zip(*nights))
        print(f"{name}:\n{missing:>8,} labels missing\n{twice:>8,} too many")


if __name__ == "__main__":
    judge(worker)
```

```text
100 quiet nights:
       0 labels missing
  15,095 too many
100 nights with 5 plugs pulled:
       0 labels missing
  15,076 too many
```

**Repair `worker`.** No label may be missing. In a quiet night, none should come twice, and otherwise as few as possible. Do you get down to zero?

<details class="check" markdown="1">
<summary>A hint</summary>

What do the three others see while the first one is printing? And if you tick the label off earlier: what does the plug leave behind?

</details>

<details class="check" markdown="1">
<summary>The first idea, and what the judge says</summary>

**Tick it off first, and print it afterwards.** The label is chosen and ticked off in one single statement, so no two workers get the same one.

```text
100 quiet nights:
       0 labels missing
       0 too many
100 nights with 5 plugs pulled:
     164 labels missing
       0 too many
```

The quiet nights are perfect. But if the plug is pulled between ticking off and printing, the label never comes out, and in the table it says "done". One label too many goes into the wastebasket. A missing one is a parcel that stays here, and nobody knows why.

</details>

<details class="check" markdown="1">
<summary>A repair that holds</summary>

```python
# Goes below the program from "Program 3: Labels for parcels".
import uuid


def borrower(db, printer):
    me = uuid.uuid4().hex
    while True:
        row = db.execute(  # until: from then on, somebody else may have it
            "UPDATE labels SET worker = ?, until = ? WHERE id ="
            " (SELECT id FROM labels WHERE done = 0 AND until < ? LIMIT 1)"
            " RETURNING id", (me, STEPS + 60, STEPS)).fetchone()
        yield
        if row:
            printer.append(row[0])
            yield
            db.execute("UPDATE labels SET done = 1 WHERE id = ? AND worker = ?",
                       (*row, me))
        yield


if __name__ == "__main__":
    judge(borrower)
```

```text
100 quiet nights:
       0 labels missing
       0 too many
100 nights with 5 plugs pulled:
       0 labels missing
     181 too many
```

**Lend the label out.** Whoever takes it writes down their name, and until when they may keep it. If they don't come back by then, [somebody else gets it](/distributed-systems/scaling/work-queues/#step-2-a-worker-dies).

After 500 pulled plugs, 181 labels have come out twice. You can't get rid of these, at least not here. If the plug is pulled right after printing, the database can't know whether the label came out. Only [the printer itself](/distributed-systems/foundations/retries-and-idempotency/#step-6-effects-that-no-transaction-can-reach) could, if it remembered the numbers.

How long should the loan be? Try it. With 5 steps instead of 60, there are 6,027 labels too many, even in the quiet nights, because the loan ends while they are still printing. With 2,000 steps, 155 are missing in the morning. Nobody could have them before the night was over.

</details>

### Program 4: How many people are in the zoo?

At the gate of the zoo, every group that comes in is written into a log. A small program reads the log, adds up the people, and remembers how far it has read. The judge plays the same day 40 times. In 20 of them the power goes out, each time at another moment. In the other 20, somebody starts the program a second time by mistake, also each time at another moment.

```python
import sqlite3

LOG = [2, 4, 1, 30, 2, 2, 5, 3, 1, 25]  # so many people came with each group


class PowerCut(Exception):
    pass


def count_on(db, moment):
    """Repair this. It reads the log from where it stopped, and adds up the people."""
    position = db.execute("SELECT position FROM progress").fetchone()[0]
    while position < len(LOG):
        db.execute("UPDATE zoo SET people = people + ?", (LOG[position],))
        moment()  # here, anything may happen
        position += 1
        db.execute("UPDATE progress SET position = ?", (position,))
        moment()


def day(count_on, what, when):
    """One day at the zoo. At one of all moments, something happens."""
    db = sqlite3.connect(":memory:", isolation_level=None)  # each command by itself
    db.executescript("CREATE TABLE zoo (people INTEGER); INSERT INTO zoo VALUES (0);"
                     "CREATE TABLE progress (position INTEGER);"
                     "INSERT INTO progress VALUES (0);")
    moments = 0

    def moment():
        nonlocal moments
        moments += 1
        if moments == when and what == "power cut":
            raise PowerCut
        if moments == when and what == "started twice" and not db.in_transaction:
            count_on(db, lambda: None)  # a second one runs from beginning to end

    try:
        count_on(db, moment)
    except PowerCut:
        if db.in_transaction:
            db.rollback()  # a real database does this when it starts again
        count_on(db, lambda: None)
    return db.execute("SELECT people FROM zoo").fetchone()[0]


def judge(count_on):
    for what in "power cut", "started twice":
        days = [day(count_on, what, when) for when in range(1, 21)]
        wrong = [people for people in days if people != sum(LOG)]
        print(f"{what}: {len(wrong)} of 20 wrong")
        if wrong:
            print(f"  one of them: {wrong[0]}, not {sum(LOG)}")


if __name__ == "__main__":
    judge(count_on)
```

```text
power cut: 10 of 20 wrong
  one of them: 77, not 75
started twice: 19 of 20 wrong
  one of them: 150, not 75
```

**Repair `count_on`**, so that all 40 days come out right.

<details class="check" markdown="1">
<summary>A hint</summary>

Pull the plug at the first `moment()`. What is in the two tables now? And for the second half: what does a program believe that has read its position an hour ago?

</details>

<details class="check" markdown="1">
<summary>The first two ideas, and what the judge says</summary>

**Write down the position first.** Now nobody is counted twice when the power goes out. Instead, somebody is missing:

```text
power cut: 10 of 20 wrong
  one of them: 73, not 75
started twice: 18 of 20 wrong
  one of them: 148, not 75
```

You have only chosen the other mistake. The sum and the position [belong together](/distributed-systems/scaling/the-log/).

**So put both into one transaction.**

```text
power cut: 0 of 20 wrong
started twice: 9 of 20 wrong
  one of them: 148, not 75
```

The power is no problem any more. But the program had read its position *before* the transaction. In the meantime, the second one counted the whole day. The first one doesn't know that, and goes on where it was.

</details>

<details class="check" markdown="1">
<summary>A repair that holds</summary>

```python
# Goes below the program from "Program 4: How many people are in the zoo?".
def in_one_bracket(db, moment):
    while True:
        db.execute("BEGIN IMMEDIATE")  # from here on, a second one has to wait
        position = db.execute("SELECT position FROM progress").fetchone()[0]
        if position == len(LOG):
            db.execute("COMMIT")
            return
        db.execute("UPDATE zoo SET people = people + ?", (LOG[position],))
        moment()
        db.execute("UPDATE progress SET position = ?", (position + 1,))
        db.execute("COMMIT")
        moment()


if __name__ == "__main__":
    judge(in_one_bracket)
```

```text
power cut: 0 of 20 wrong
started twice: 0 of 20 wrong
```

**Look again as soon as you are alone.** `BEGIN IMMEDIATE` takes the lock at the very beginning, and only then the program reads how far things are. What it read before that doesn't count any more. Now you may start it as often as you like. It's the same thing as with [the two owners](#11-nobody-can-get-in): first the lock, then the look.

In PostgreSQL, you would write `SELECT position FROM progress FOR UPDATE`. Or you do it without a lock: `UPDATE progress SET position = 6 WHERE position = 5`, and [if no row was changed](/distributed-systems/concurrency/atomics-and-cas/#at-work-only-if-nobody-changed-it), somebody else has been there.

</details>

### Program 5: The new address

A thousand customers move, each of them twice. They save the new address, and then look at the page five times. The answers come from three copies, which are 0.2 seconds, one second and 30 seconds behind. The judge counts the looks that miss the customer's own change, and those that go back in time, to something older than a moment ago. It also counts how often somebody has to ask the main machine.

```python
import random


class Machine:
    """It knows the log of all changes up to some place. A copy is always a bit late."""

    def __init__(self, store, late):
        self.store, self.late, self.place, self.looks = store, late, 0, 0

    def knows(self):
        """Up to which place? 17 means that it knows the first 17 changes."""
        log = self.store.log
        until = self.store.now - self.late
        while self.place < len(log) and log[self.place][0] <= until:
            self.place += 1
        return self.place

    def read(self, customer):
        self.looks += 1
        for _, name, address in reversed(self.store.log[:self.knows()]):
            if name == customer:
                return address
        return 0


class Store:
    def __init__(self):
        self.now, self.log = 0.0, []  # each change: when, who, which address
        self.main = Machine(self, 0)
        self.copies = [Machine(self, seconds) for seconds in (0.2, 1.0, 30.0)]

    def write(self, customer, address):
        self.log.append((self.now, customer, address))
        return len(self.log)  # the place of this change in the log


# Repair these two. `browser` is a dict that stays with this customer, like a cookie.
def save(store, dice, browser, customer, address):
    store.write(customer, address)


def look(store, dice, browser, customer):
    return dice.choice(store.copies).read(customer)


def judge(save, look):
    store, dice, old, back = Store(), random.Random(1), 0, 0
    for customer in range(1_000):
        browser, last = {}, 0
        for address in 1, 2:  # everybody moves twice
            save(store, dice, browser, customer, address)
            for _ in range(5):
                store.now += dice.uniform(0, 2)
                seen = look(store, dice, browser, customer)
                old += seen < address
                back += seen < last
                last = seen
    looks = store.main.looks + sum(copy.looks for copy in store.copies)
    print(f"{looks:,} looks, and of these")
    print(f"{old:>7,} miss the change")
    print(f"{back:>7,} go back in time")
    print(f"{store.main.looks:>7,} ask the main machine")


if __name__ == "__main__":
    judge(save, look)
```

```text
10,000 looks, and of these
  3,838 miss the change
  1,919 go back in time
      0 ask the main machine
```

**Repair `save` and `look`.** Nobody should miss a change of their own, and nobody should go back in time. And the main machine should have as little to do as possible.

<details class="check" markdown="1">
<summary>A hint</summary>

`write` gives you a number, and so does `knows`. What could the customer carry along?

</details>

<details class="check" markdown="1">
<summary>The first two ideas, and what the judge says</summary>

**Always ask the main machine.** Then everybody is happy, and it answers all 10,000 questions. You could throw the copies away.

**Ask it for five seconds after a change, and the copies later.** Many people do it like that.

```text
10,000 looks, and of these
    478 miss the change
    438 go back in time
  8,549 ask the main machine
```

One of the copies is 30 seconds behind, and doesn't care about your five seconds. And the main machine still answers 85 of 100 questions. A time limit is a bet on how far the copies are behind.

</details>

<details class="check" markdown="1">
<summary>A repair that holds</summary>

```python
# Goes below the program from "Program 5: The new address".
def save_and_note(store, dice, browser, customer, address):
    browser["place"] = store.write(customer, address)


def look_far_enough(store, dice, browser, customer):
    need = browser.get("place", 0)
    good = [copy for copy in store.copies if copy.knows() >= need]
    machine = dice.choice(good) if good else store.main
    browser["place"] = max(need, machine.knows())  # from now on, never less
    return machine.read(customer)


if __name__ == "__main__":
    judge(save_and_note, look_far_enough)
```

```text
10,000 looks, and of these
      0 miss the change
      0 go back in time
    211 ask the main machine
```

**Carry the place in the log along.** Whoever saves something gets a number: "Your change is number 17." The browser remembers it. [Any copy that has come that far](/distributed-systems/replication/leader-follower/#at-work-reads-after-writes) may answer.

And why does `look` write a number, too? The judge doesn't notice if you leave this line out. Here, everybody has just made a change of their own, and never looks at anybody else's. But think of a visitor who only reads. The first look may come from a quick copy, and the next one from a slow one. Then the page would jump back. So the customer carries along how far the last answer was, and [never goes back behind it](/distributed-systems/replication/consistency-models/#step-4-guarantees-for-one-clients-session).

The main machine now answers 211 of 10,000 questions, when no copy is far enough yet.

</details>

## How did it go?

Don't compare your sum with anybody else's. Look at which of the three points is missing most often.

| What is missing | What it means | What you do |
| --- | --- | --- |
| **The first point.** You haven't seen the trouble. | You look for a tool before you have a story. | [Steps 1 and 2](/distributed-systems/putting-it-together/choosing-the-tool/#step-1-tell-the-story) of Choosing the Tool. For two weeks, write down every trouble at work as a story, with a column for each one who acts. |
| **The second point.** Your repair doesn't hold, or you couldn't say why nothing cheaper does. | You take the tool that you know best. | [Climb the ladder](/distributed-systems/putting-it-together/choosing-the-tool/#step-3-climb-a-ladder) from below, and say it aloud on every rung: "This doesn't hold, because..." |
| **The third point.** Your repair holds on a good day. | You stop as soon as it feels right. | [The five questions](/distributed-systems/putting-it-together/choosing-the-tool/#step-4-attack-your-own-repair), every time. And "What people get wrong", on the page of the tool that you took. |

If most of the missing points belong to one *kind* of trouble, read its ladder again. Then take one page from this ladder, and build the first three pieces by hand, without looking.

Repeat the stories that went wrong after a week. On the same day, you would only remember the words in the box.

<details class="check" markdown="1">
<summary>Which page was it? (Open this last)</summary>

| Story | Kind | Page |
| --- | --- | --- |
| 1. The gate | half done | [Retries and Idempotency](/distributed-systems/foundations/retries-and-idempotency/) |
| 2. The garden | none, the wrong clock | [Physical Clocks](/distributed-systems/time/physical-clocks/) |
| 3. Three copies | none, a wrong command | [Leaders and Followers](/distributed-systems/replication/leader-follower/) |
| 4. The shopping list | two at once, old news | [CRDTs](/distributed-systems/replication/crdts/) |
| 5. Messages by the month | too much | [Partitioning](/distributed-systems/scaling/partitioning/) |
| 6. The volleyball club | nothing at all | [Why Distribute](/distributed-systems/foundations/why-distributed/) |
| 7. Move now | old news | [Memory Models](/distributed-systems/concurrency/memory-visibility/) |
| 8. One building left | none, it does what it should | [Raft in Production](/distributed-systems/consensus/raft-in-production/) |
| 9. Voice to text | too much | [Waiting and Capacity](/distributed-systems/operations/waiting-and-capacity/) |
| 10. Pounds and kilograms | half done | [Changing a Running System](/distributed-systems/operations/changing-a-running-system/) |
| 11. Nobody can get in | two at once | [Isolation Levels](/distributed-systems/transactions/isolation/) |
| 12. The greenhouse | none, one of them lies | [Byzantine Faults](/distributed-systems/consensus/byzantine-faults/) |
| 13. The watchman | half done, then too much | [Partial Failure](/distributed-systems/foundations/partial-failure/), [Gossip](/distributed-systems/scaling/gossip/) |
| 14. Kilometers on Monday | old news | [Batch and Stream](/distributed-systems/scaling/batch-and-stream/) |
| 15. Two hundred files | half done | [Object Storage](/distributed-systems/frontier/object-storage/) |
| 16. Lift 12 | old news | [Quorums](/distributed-systems/replication/quorums/) |
| 17. Once in 300 | two at once | [Testing](/distributed-systems/operations/testing/) |
| 18. The cabin | half done | [Sagas and the Outbox](/distributed-systems/transactions/sagas/), [Durable Execution](/distributed-systems/frontier/durable-execution/) |
| 19. On the building site | old news | [Lamport Clocks](/distributed-systems/time/lamport-clocks/) |
| 20. From three to five | old news: two lists, two majorities | [Raft in Production](/distributed-systems/consensus/raft-in-production/) |
| 21. Twelve sofas | half done | [Two-Phase Commit](/distributed-systems/transactions/two-phase-commit/) |
| 22. Forty bike shops | two at once | [Batch and Stream](/distributed-systems/scaling/batch-and-stream/) |
| 23. Three errors | chance | [Changing a Running System](/distributed-systems/operations/changing-a-running-system/) |
| 24. Eight computers, one battle | copies that drift apart | [The Replicated Log](/distributed-systems/consensus/replicated-log/) |
| 25. The other side of the river | old news | [CAP and PACELC](/distributed-systems/replication/cap-and-pacelc/) |
| Program 1 | two at once | [Locks and Deadlock](/distributed-systems/concurrency/locks-and-deadlock/) |
| Program 2 | too much, then half done | [Caches](/distributed-systems/scaling/caches/) |
| Program 3 | two at once, half done | [Work Queues](/distributed-systems/scaling/work-queues/) |
| Program 4 | half done, two at once | [The Log](/distributed-systems/scaling/the-log/) |
| Program 5 | old news | [Consistency Models](/distributed-systems/replication/consistency-models/) |

</details>

## And now?

### Change one sentence

You know an answer. That's good. It's better to know which *single sentence* would have to be different, so that another answer is right. Try it with these four:

1. The gate counts how often it opens, and each time costs two euros.
2. The library lends out electronic books, and has paid for three readers at the same time.
3. The kilometers decide who gets a prize of 1,000 euros.
4. In the chat there is only one group, and the whole country is in it.

<details class="check" markdown="1">
<summary>What changes?</summary>

1. **The gate.** Now twice isn't harmless any more. Each press needs a number, and the one who counts the money has to remember the numbers. This is the "trap" from above, and here it is right.
2. **The library.** Nobody holds an electronic book in their hands. So two people on two sides of the river can both take the last one. Without the line, the branch has to say no. Or you share them out beforehand: two for the main building, one for the branch.
3. **The kilometers.** Now something happens because of the number, and it happens only once. So somebody has to say when it is over, for example on Wednesday at noon, and [what arrives later](/distributed-systems/scaling/batch-and-stream/#at-work-how-long-do-you-wait) doesn't count. And people now have a reason to cheat.
4. **The chat.** Splitting by group puts everything on one machine again. This one group needs many parts, and whoever opens it asks all of them. But first ask whether anybody can read 60,000 messages a second.

</details>

Invent such a sentence for each story that you have solved. It takes a minute, and trains more than the next ten stories.

### Three things to build

1. **A store that doesn't die.** Start five processes of [your Raft server](/distributed-systems/consensus/raft-server/#at-work-three-real-processes). Write a client that sometimes gets no answer, and still loses nothing and does nothing twice. Then write its enemy. Every few seconds, it stops a random process with `kill -9`, or puts one to sleep for ten seconds with `kill -STOP`. Let them fight for a night, and write down every question and every answer with its times. In the morning, let [your checker](/distributed-systems/replication/consistency-models/#build-2-try-an-order) look whether it was like one copy, one key at a time and in short pieces.
2. **A shop on a bad day.** One database, two web servers, a worker, and a bank that you write yourself. It is slow at times, sometimes it says nothing, and sometimes it does what you asked and says nothing. Sell 500 pairs of shoes to 10,000 customers who all come in the same minute. First write down the promises, as functions that look into the database. Then pull every plug there is. At the end, change a column of the biggest table while people are buying, without a single error.
3. **Other people's bad nights.** Once a month, read a public report about an outage. [This list](https://github.com/danluu/post-mortems) has hundreds of them. Read only as far as what people noticed, and stop. Write down the story, the kind, and what you would look at first. Then read on.

And from time to time, explain one page of this course to somebody, on a sheet of paper. Say the name of the tool *last*. If they have understood it before you say the name, then so have you.

### The last word

At the beginning of this track, two threads added to the same counter, and in the end one step was missing. One thread had looked, and before it wrote, the other one had been there.

You have met this moment on every page since then. Between looking and writing, the power went out. The answer got lost. The copy was a little behind. A thousand others were there. It has always been the same sentence: **between looking and doing, the world goes on.**

Every tool in this course is a way to live with this sentence. Look for that moment in a story, and you will find the tool. And if one day nobody has built it yet, you will know what it has to do.
