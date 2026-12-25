---
title: The Field in 2026, and Where to Go Next
description: Seven questions that open up any distributed system, even one that you have never seen, tried out on six real ones. Then a map of the field at the end of 2026, with what is settled, what has moved, what is still open, and where to go from here.
kind: survey
level: Intermediate
time: 60 min
as_of: 2026-12
prereqs:
  - /distributed-systems/consensus/raft-log-replication/
  - /distributed-systems/scaling/partitioning/
next:
  - /distributed-systems/putting-it-together/choosing-the-tool/
---

## Why it matters

On Monday, somebody in your team says: "The others use Aurora DSQL now. Shall we take it for our bookings?" You have never heard of it. There are 400 pages about it, full of words such as *adjudicator* and *crossbar*. You have an hour.

This will happen to you for as long as you work. There are new systems every year, and each of them has its own words for everything. If you had to learn each one from the beginning, you would never be done.

But there are only a few ideas in all of them, and you know them now. What is missing is the habit of finding them under new names. That is the first half of this page. The second half is a map: what you can build on in December 2026, what has moved in the last years, and what nobody has solved yet.

## The mental model

Take these seven questions along, whenever you meet something new. They work for a database and for a message queue, and also for the plan that a colleague draws on a whiteboard.

1. **When does it say "done", and who has it then?** Somewhere, there is a moment after which nobody may take it back. Look for the words *commit*, *acknowledged*, *durable*. Nearly always, it is the moment in which something is in a [log](/distributed-systems/consensus/replicated-log/).
2. **Which two groups must share a member?** If a machine dies, somebody else goes on. Why does this one know everything that has been confirmed? Look for *quorum*, *majority*, "two of three". If you find no answer here, you have found something important.
3. **What if this arrives twice?** Go through the arrows in the picture, one after the other. Look for a [key](/distributed-systems/foundations/retries-and-idempotency/), a number, or something that may be done twice without harm.
4. **How does it recognize something from the past?** Somebody was asleep and now goes on with yesterday's knowledge. Look for a number that only goes up: *term*, *epoch*, *version*, *generation*, *[token](/distributed-systems/consensus/locks-and-leases/)*.
5. **If this box burns, from what is it made again?** Ask it for each box. Most of them can be made again from something else. The one that can't is where the truth is, and it had better have copies.
6. **What does each side do when they can't talk, and how far apart are they?** One side has to stop, or both go on and [clean up later](/distributed-systems/replication/cap-and-pacelc/). And if all is well: how many trips over which distance does a write need?
7. **What runs out first, and does it get better by itself?** A leader, a hot row, a queue. When it gets slow, [who does more work because of it](/distributed-systems/operations/overload/)?

And then there is one more, for the end: **what does the description not say?** A question without an answer isn't bad luck. It is what you ask the makers, or what you try out yourself.

You don't have to be able to say these seven by heart. After five systems, you will ask them without noticing.

### Four sentences, four companies

A description is written by people who like their system. So first practice reading what a sentence really says.

{% include drill.html id="ds-field-done" %}

{% include drill.html id="ds-field-again" %}

## One system, watched to the end

Back to Monday. This is Aurora DSQL, as its makers describe it, only shorter:

> Your SQL runs in a *query processor*. It is started for your connection, and it keeps everything that you write to itself. When you say `COMMIT`, it asks the *adjudicators* whether anybody has changed the same rows since your transaction began. Each row belongs to exactly one adjudicator at any time. It holds a lease for that. If nobody has, the transaction gets a time and goes into the *journal*, in at least two buildings, or in two regions. Now it is committed. The *crossbar* takes the entries from all journals, puts them in order, and gives each *storage* server those that belong to its rows. Reading goes directly to the storage: "Give me this row, as it was at 10:15:03.123456."

There are five new words in it. Now go through the seven questions.

**1. When is it done?** When it is in the journal. Not in the storage! That is interesting, and you know it from [Databases on Object Storage](/distributed-systems/frontier/object-storage/): the log is the truth, and the table comes later.

**2. Which groups share a member?** For the journal, "at least two buildings" is all that they say, and the rest is their secret. But there is another place. Each row has *exactly one* adjudicator. If two of them could say yes for the same row, everything would be lost. So a new one may only begin when the lease of the old one is over.

**3. What if it arrives twice?** The interesting case: you say `COMMIT`, and the connection breaks. Is it done? The description says nothing about it. So the old rule holds. Put a key of your own into a table, in the same transaction, and look for it before you try again.

**4. How does it recognize the past?** By the time at which your transaction began. If somebody has changed one of your rows after that, you are from the past. And an old adjudicator is recognized by its lease.

**5. What if a box burns?** Try this one yourself:

{% include drill.html id="ds-field-parts" %}

The storage is made again from a snapshot and the journal. The adjudicator only needs to know what has been committed lately, and that is in the journal. So all roads lead to the journal, and this is the box that has copies.

**6. What if they can't talk?** With two regions and a small third one as a witness, two of the three must have a transaction. If one region is cut off, it can't commit, and the others go on. And without trouble: between regions, you wait *once*, at the commit, and not for every line of SQL.

**7. What runs out first?** Not the machines, but a popular row. If 100 people want the last seats of the same concert, one of them wins, and 99 hear "no" at the very end and begin again. So the work grows when it gets full. That is a warning sign.

**What does the description not say?** Which isolation it gives you. You have to look for it, and you find: [snapshot isolation](/distributed-systems/transactions/isolation/), and nothing else. So two doctors can both go home, because each one has seen the other on duty.

Now you can answer the question from Monday, in three sentences. "For bookings of 10,000 different hotels it is fine, if we write the loop that begins again. For ticket sales with thousands of people at one row, it is the wrong tool. And where a rule goes over several rows, we have to read them with `FOR UPDATE`, so that they are checked at the commit as well."

(The last sentence isn't in the description. It comes from the [manual of this database](https://docs.aws.amazon.com/aurora-dsql/latest/userguide/working-with-concurrency-control.html), and it is a good example of a word that means something else in a new place. In PostgreSQL, `FOR UPDATE` *locks* the row, and others wait. Here, nobody waits. The word only puts the row on the list of those that the adjudicator looks at. So read what a familiar word does in the system in front of you.)

That took an hour. You didn't learn the system, and you don't have to. You know what it promises and what it asks of you.

## Now you

Five systems, in the words of those who know them. Read each one, and write down your answers to the seven questions. One line for each is enough, and "it doesn't say" is a good answer. Then open the solution. If you have found four of the seven, that is good for a first time.

### A ledger for messages

This is Apache BookKeeper, which stores the messages of Apache Pulsar.

> Entries are written into a *ledger*. A ledger has one writer, and it can only be added to. The writer sends every entry to three *bookies*, and as soon as two of them have it on disk, it is confirmed. If the writer dies, somebody else takes care of the ledger. They first *fence* it: they tell the bookies to accept nothing more for this ledger. Then they look for the last entry, write down in the catalog that the ledger ends there, and close it. A closed ledger never changes again. The next writer begins a new one.

What happens if the old writer isn't dead, but only slow? And how many of the three bookies does the new one have to reach before it may be sure?

<details class="check" markdown="1">
<summary>Solution: the ledger</summary>

1. **Done** as soon as two of three bookies have it on disk.
2. **The two groups.** An entry needs two bookies to be confirmed. If the fence stands at two bookies, then only one is left without it, and one isn't enough. So **two of three** are enough for the one who takes over, and also needed. Here is your shared member.
3. **Twice.** Every entry has a number in its ledger. An entry that comes twice has the same number and the same content.
4. **The past.** There is no number that goes up, but something just as good: a closed ledger never opens again. The old writer still has the *old* ledger in its hands, and at least two bookies refuse. So it can never confirm anything any more.
5. **A box burns.** One bookie: its entries are on two others, or at least on one, and are copied from there. The writer: it has nothing of its own. The catalog: this is the box that you have to look at. It must have copies, and must agree on where a ledger ends.
6. **Can't talk.** If the writer reaches only one bookie, it can't confirm anything. It stops, or takes other bookies.
7. **Runs out.** It doesn't say. One writer for each ledger is a limit, so there must be many ledgers.

What is new here is a nice trick. In Raft, a new leader goes on in the *same* log and has to repair it. Here, the log is closed, and a new one begins. That is much simpler.

</details>

### Something that you use every day

> A server keeps the history of a project. You have a full copy on your laptop, and you can work without a network for days. With `git push`, you send your new commits. If somebody else was faster, the server says: `rejected, non-fast-forward`. You then take their commits, combine them with yours, and push again. With `git push --force`, the server takes yours in any case. With `--force-with-lease`, it takes them only if the branch is still where you last saw it.

Which of the three kinds of push do you know from the last pages, under which name?

<details class="check" markdown="1">
<summary>Solution: Git</summary>

1. **Done** when the server has moved the name of the branch, for example `main`, to your last commit. The commits themselves can be there before that, and nobody sees them. This is the *list* from [Databases on Object Storage](/distributed-systems/frontier/object-storage/).
2. **Two groups.** There are none, because there is one server that decides.
3. **Twice.** A commit is named after its own content. If it comes twice, it is the same one. If the answer to your push gets lost, you push again and hear "everything up-to-date".
4. **The past.** Your commit names the one before it. If the branch isn't there any more, you are from the past.
5. **The server burns.** Everybody has a full copy. You only have to agree on whose `main` is the newest.
6. **Can't talk.** Both go on working. This is the "clean up later" from the page on [CAP](/distributed-systems/replication/cap-and-pacelc/), and a merge conflict is the price.
7. **Runs out.** If a hundred people push to the same branch, most of them are rejected, merge and try again. Large companies let a queue do that, one after the other.

An ordinary push and `--force-with-lease` are a [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/): only if it is still what I have seen. `--force` is "the last writer wins", and somebody's work is gone without an error.

</details>

### The one who puts things in order

> In Kubernetes, you don't say "start three copies". You write down that there *should* be three copies. A *controller* looks at this wish and at what is really there. If there are two, it starts one. If there are four, it stops one. It gets a message whenever something changes, and in addition, it looks at everything again from time to time. Each object has a `resourceVersion`. If you want to change an object that somebody else has changed in the meantime, the change is refused.

What happens if a message gets lost? What happens if the controller does the same thing twice? What if two controllers are running?

<details class="check" markdown="1">
<summary>Solution: the controller</summary>

1. **Done** is only the wish, and it is done when it is in etcd, on a majority of its machines. Whether there are really three copies is another question, and it is never finished.
2. **Two groups.** The majorities of etcd, with Raft.
3. **Twice.** The controller doesn't carry out orders. It compares and does what is missing. If there are three already, it does nothing. So a message may come twice.
4. **The past.** `resourceVersion`. A controller that acts on an old picture is refused, reads again and looks once more.
5. **The controller burns.** It has nothing of its own. A new one looks at the wish and at the world, and knows as much as the old one. The truth is in etcd.
6. **Can't talk.** If a machine doesn't answer for some minutes, its copies are started somewhere else. If it was only cut off, there are more than three for a while. For a web server, that is fine. For a database that may exist only once, it isn't.
7. **Runs out.** It doesn't say. etcd is one group of machines for the whole cluster, so many changes at once are a good guess.

And **a lost message**? It doesn't matter, because the controller looks at everything again anyway. This is the great idea in this system. It doesn't work off a list of *events*, but always looks at the *difference*. You can do that, too, in many programs of your own: not "add one", but "make it three".

And **two controllers**? `resourceVersion` doesn't help here, because each of them starts a *new* object. Both see two copies, both start one, and now there are four. So Kubernetes lets only one of them work at a time, with a [lease](/distributed-systems/consensus/locks-and-leases/), and the other one waits. If there are two for a moment all the same, the next look finds four and stops one. It isn't always right, but it always gets right again. That is enough for web servers, and not for payments.

</details>

### Fast and always there

> Redis keeps everything in memory. One server takes all writes, and copies them asynchronously to two others. Three *Sentinels* watch it. If a majority of them agrees that the server doesn't answer any more, one of the others is made the new leader within seconds, and each configuration gets a higher number, its *epoch*. If the old one comes back, it hears about the higher epoch, and becomes a copy of the new one.

There are majorities, and there is a number that only goes up. So is everything fine?

<details class="check" markdown="1">
<summary>Solution: Redis with Sentinel</summary>

1. **Done** when *one* server has it in its memory.
2. **Two groups.** Be careful here! There is a majority, but it is a majority of the *watchers*. They agree on who leads. They don't have the data. The one who has said "done" is alone, and nobody shares anything with it. So the new leader may not know the last writes, although they were confirmed.
3. **Twice.** It depends on the command. `SET` may come twice, and `INCR` counts twice.
4. **The past.** The epoch tells an old leader that it isn't the leader any more. But until it hears that, it goes on saying "done" to everybody who reaches it. When it becomes a copy, all of that is thrown away.
5. **Burns.** The last moments are gone, and nobody can make them again.
6. **Can't talk.** Both sides may go on for a while, and one of them for nothing. There is a setting with which a leader stops when no copy answers. It makes this time shorter.
7. **Runs out.** The memory.

The documentation of Redis says openly that confirmed writes can be lost here. For a cache or a counter of visitors, that is fine, and you get a very fast system for it. For orders, it isn't. The words *majority* and *epoch* alone tell you nothing. Ask **what** the majority has agreed on.

</details>

### A railway with one track

This one has no computers. It has been in use for more than a hundred years.

> Between two stations, there is only one track. A driver may go in only with a *token* in their hand, a piece of metal with the name of this piece of track. At each end, there is a box full of tokens. The two boxes are connected by a wire. As soon as a token is taken out of one of them, both are locked, until a token is put back into one of the two. If the wire breaks, both boxes stay locked. Then the two stations agree by telephone on one person, and write down the name at both ends. This person puts on a red armband. From now on, a train may only go in if this person rides along, or has given the order in person.

<details class="check" markdown="1">
<summary>Solution: the railway</summary>

1. **Done** when the token is in the hand of the driver. It is a [lock](/distributed-systems/consensus/locks-and-leases/) that you can touch.
2. **Two groups.** The two boxes always act together. One alone never gives out a token.
3. **Twice.** Not possible. A second token doesn't come out.
4. **The past.** A token can't be old. As long as the driver has it, the track is locked. There is no time after which it runs out, and that is on purpose. If the train stands still in the tunnel, nobody may go in, even if it takes all day. A lease would be deadly here.
5. **Burns.** If a token is lost, the track stays closed until people have made sure by hand that it is empty.
6. **Can't talk.** Both sides stop. First comes safety, then the timetable. And then comes a second, slower way: one person, whom both sides know by name. This person can't be at both ends at the same time, and that is the whole trick.
7. **Runs out.** The track. One train at a time, and then the token has to come back.

The interesting part is that nothing here is clever. The person with the red armband is a leader, elected with the agreement of *both* sides. When you design something yourself, ask in the same way: which mistake may never happen, and what do we do by hand if the machine can't go on?

</details>

### And your own

The sixth system is the one that you work on, and here nobody can give you a solution. Take a sheet of paper and draw it: one box for each program, each database, each queue and each cache, and an arrow wherever one talks to another. Ten boxes are enough. Then take two of the seven questions, and go round with them:

- **Each box:** if it burns now, from what is it made again, and has anybody ever tried it?
- **Each arrow:** what if this arrives twice, and what if no answer comes back?

Write a question mark wherever you don't know. Most people find three or four of them in the first half hour, and usually one that they want to repair the same week. The page about [when it breaks](/distributed-systems/putting-it-together/when-it-breaks/) will be glad about this drawing as well.

## Where things stand

### You can build on this

- **Consensus is something that you take from the shelf.** Raft and its relatives are in etcd, in every cloud and in many databases. Write one to learn it, as you did, and then use one that thousands of others use as well.
- **Timeouts, retries with pauses, and keys** belong to every call between two machines.
- **One leader for each part of the data,** and somebody who agrees on the leader. Nearly all databases look like this inside.
- **The words have a fixed meaning.** Linearizable, serializable, snapshot isolation: if a company doesn't say which one you get, ask.
- **The clock on the wall doesn't put events in order,** unless you know how wrong it can be, and wait for that long.

### This has moved

<div class="callout callout-dated" markdown="1">
**As of December 2026:**

- **Object storage has become the floor on which others build.** Since S3 can replace something "only if it is unchanged" (2024), logs, tables and whole databases live there. See [Databases on Object Storage](/distributed-systems/frontier/object-storage/).
- **Durable execution** is built into the large clouds, and there are libraries for a single database. See [Durable Execution](/distributed-systems/frontier/durable-execution/).
- **Databases are coming apart.** Running SQL, checking conflicts, keeping the log and keeping the table are different services now, as in Aurora DSQL. [Its makers have written a paper about it](https://arxiv.org/abs/2607.13276) in July 2026.
- **Kafka** works without ZooKeeper since version 4.0. In March 2026, its community decided to build topics that need no disks of their own.
- **Worlds with a seed.** More and more systems are tested in an invented world, as on the page about [testing](/distributed-systems/operations/testing/), and there are companies that do it for programs that weren't made for it.
- **Good clocks for everybody.** The large clouds tell you the time together with how wrong it can be. That used to be a secret of Google.
- **Work without a network.** Programs that keep the data on your laptop and compare later, with [CRDTs](/distributed-systems/replication/crdts/), are products now, and not only research.

</div>

### What AI has changed

- **It is a large customer.** Thousands of machines that work on the same thing for weeks, and every few hours one of them fails. This is saving, starting again and sharing out scarce machines, and you know all of it from the pages on [overload](/distributed-systems/operations/overload/) and [partitioning](/distributed-systems/scaling/partitioning/).
- **It is a new kind of user.** An agent calls your service at three in the morning, a thousand times, and tries again when something goes wrong. Nobody looks at the screen. So keys, clear refusals and limits for each customer are more important than ever.
- **It writes programs.** This makes checking more important than writing. A search through every order doesn't care who has written the program.

### This is still open

- **Storms that keep themselves alive.** In 2025, the largest failures didn't come from broken machines. They came from the helpers. At [Amazon](https://aws.amazon.com/message/101925/), two programs that care for addresses overtook each other. At [Cloudflare](https://blog.cloudflare.com/18-november-2025-outage/), a list got twice as long as anybody had expected. In [February 2026](https://blog.cloudflare.com/cloudflare-outage-february-20-2026/), a program that cleans up asked for "everything that is to be deleted" with an empty filter, and got everything. Nobody can yet look at a system and say beforehand where such a storm would begin.
- **One building is still one building.** In May 2026, the cooling failed in a single data center in Virginia. Amazon has several of them nearby, and they went on. But a large exchange for cryptocurrencies had put its most important part into just this one, because that is faster, and [nobody could trade there for hours](https://thenextweb.com/news/aws-northern-virginia-cooling-outage-coinbase).
- **The mistakes that nobody looks for.** Most programs run with an isolation that allows some wrong results. Hardly anybody knows which of them happen in their own system.
- **Far apart and always right at the same time.** The speed of light doesn't change. One trip around half of the world takes a tenth of a second, and all clever protocols only save the second and the third trip.
- **Proofs for real programs.** You can prove that a *plan* is right. To prove it for the program itself is possible, but it is still a lot of work for a small piece of code.

## Where to go next

You have two ways from here, and you need both of them.

**Practice what you know.** The last stage of this track is made for that. You [choose tools](/distributed-systems/putting-it-together/choosing-the-tool/), [design a system](/distributed-systems/putting-it-together/designing-a-system/), [look for the reason of a failure](/distributed-systems/putting-it-together/when-it-breaks/), and in the [Field Test](/distributed-systems/putting-it-together/field-test/), nobody tells you any more which page helps.

**And go deeper.** In about this order:

1. **Do the labs of MIT 6.5840.** You build Raft in Go, and then a store on top of it. The [tests](https://pdos.csail.mit.edu/6.824/labs/lab-raft1.html) are hard, and they come with it. If you have built [A Complete Raft Server](/distributed-systems/consensus/raft-server/), you will know your way around.
2. **Read one book.** *Designing Data-Intensive Applications* by Martin Kleppmann and Chris Riccomini. The second edition came out in February 2026. It covers the same ground as this track and goes further in many places.
3. **Read the stories of real failures,** with the seven questions next to you. Amazon, Cloudflare and Google write down what went wrong, and the [analyses by Jepsen](https://jepsen.io/analyses) show how a promise breaks. One a week is enough. After half a year, you will see a plan on a whiteboard and know what will happen to it.
4. **Read some papers in the original.** Begin with these: Lamport's clocks, Dynamo, Raft, Spanner, and *Metastable Failures in the Wild*. The [list of papers](/distributed-systems/papers/) tells you what is in each of them and why it matters.
5. **Break something of your own.** Take a small service that you know well. Switch off its database for a minute, on purpose, on a quiet morning, and with everybody in the room. You will learn more in this minute than from any page.

## Check yourself

<details class="check">
<summary>A description says: "Our queue delivers each message exactly once." What do you ask?</summary>
<p>"Exactly once until where?" It can recognize a message that comes twice <em>inside</em> its own walls. Your program is outside. If it takes a message, charges a card and then dies before it says "done", the message comes again. So you need a key anyway.</p>
</details>

<details class="check">
<summary>A colleague wants to write a program that decides which of three servers is the leader. "It's only 100 lines." What do you say?</summary>
<p>That it will work on nearly every day, and that the other days are the reason why one needs a leader. Take what is there: a lease in etcd or in your database, or a conditional write in a bucket. And add what the shelf can't give you: a number that the storage checks, so that an old leader can't do any harm.</p>
</details>

<details class="check">
<summary>In a picture there are six boxes. You ask for each one: "if it burns, from what is it made again?" For two of them, there is no answer. What does that mean?</summary>
<p>That the truth is in two places. Both need copies. And there is a harder question behind it: what if one of them says something else than the other? Try to make one of the two from the other one. Then only one place is left that has to be guarded.</p>
</details>

<details class="check">
<summary>What did the large failures at Amazon and Cloudflare in 2025 and 2026 have in common, and what follows from it for a small team?</summary>
<p>No machine broke. A program that was made to help did something wrong, everywhere at once and very quickly. For a small team, it follows that every job which deletes, renews or distributes something should begin with a small part, look at what has happened, and stop if it wants to do much more than yesterday.</p>
</details>

<details class="check">
<summary>You read about a system that uses a majority to elect its leader. Is it safe to keep orders in it?</summary>
<p>You can't know yet. Ask two things: how many machines have an order when it says "done"? And does the new leader have to come from a group that shares a member with these? If the majority only votes about the leader, but the data is copied later, then orders can be lost.</p>
</details>
