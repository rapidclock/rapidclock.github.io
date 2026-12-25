---
title: Databases on Object Storage
description: Nearly every new database of the last years keeps its data in a rented store and owns no disks of its own. How a store that can only replace whole objects becomes a safe table for many servers, and when it is the wrong place.
kind: concept
level: Advanced
time: 105 min
as_of: 2026-12
prereqs:
  - /distributed-systems/consensus/locks-and-leases/
  - /distributed-systems/scaling/the-log/
next:
  - /distributed-systems/frontier/durable-execution/
  - /distributed-systems/frontier/state-of-the-field/
papers:
  - verbitski-2017
  - dageville-2016
  - armbrust-2020
---

## The problem

Your shop has kept every order for years. By now, these are 2 terabytes. They live on three database servers, and each one has a full copy, as you have learned in this track.

Last night, one of the three broke down. A new one has been ready since three o'clock. But before it can help, it has to copy 2 terabytes, and at 100 MB a second, that takes five and a half hours. During the day, all three servers are busy. At night they have nothing to do, and you can't switch them off, because the data lives on them. And once a month, somebody makes a big report, for which ten servers would be just right, for one hour.

This way to build a database is called **shared-nothing**: every server has its own disks, and nobody else can get at them.

In the same building, there is a service that takes any amount of data and never loses it. It keeps several copies in several places and repairs them by itself. It costs a tenth of what your disks cost. So why does your database still keep its own copies? Couldn't it just *live* there?

Nearly every new database of the last years tries exactly that. On this page, you will see what makes it hard, and which small trick makes it possible.

## Building the idea

### Step 1: A cloakroom

The service is called **object storage**. The best-known one is Amazon S3, and every cloud has one. It works like the cloakroom of a theater. You hand in a whole bag and say under which name. Later you say the name and get the whole bag back.

In its own words, the bag is an *object*, the cloakroom is a *bucket*, handing in is `put`, and getting back is `get`. It has its own manners:

- **Whole bags only.** You can't add a sock to a bag that you have handed in. You can only hand in another bag under the same name. Then the old one is gone.
- **The counter is far away.** Every trip takes 0.1 to 0.2 seconds, however small the bag is. Your own disk answers in a ten-thousandth of a second.
- **Every trip costs something.** 1,000 bags handed in cost half a cent.
- **Nothing gets lost, and there is always room.** Every bag is kept in at least three buildings. A gigabyte costs about two cents a month.

(The numbers are those of Amazon S3 in the US East region in December 2026.)

If you treat it like a slow disk, you get something that is slow and expensive. So a database has to change its habits. We go through them one by one.

### Step 2: Take a suitcase, not a sock

2,000 orders come in every second. If each of them makes its own trip, that is 172.8 million trips a day, and 864 dollars a day.

So collect. Put all orders of one second into one file, and hand in this file:

| Collect | Trips a day | Dollars | Waits |
| --- | ---: | ---: | ---: |
| not at all | 172,800,000 | 864.00 | 0.15 s |
| 0.1 s | 864,000 | 4.32 | 0.25 s |
| 1 s | 86,400 | 0.43 | 1.15 s |
| 10 s | 8,640 | 0.04 | 10.15 s |

The dollars are for one day, and the last column is the longest time that an order can wait. It is safe only when its suitcase is in the cloakroom. Until then, the customer waits for the "thank you". So there is one question behind this table, and you have to answer it for every system of this kind: *how long may it take until something is safe?*

{% include drill.html id="ds-obj-collect" %}

### Step 3: Nothing is ever changed

Order 42 gets a new address. It is one line in a file with 50,000 others. Do you fetch the whole file, change a line, and hand all of it in again?

No. You write the new line into the *next* suitcase, together with the new orders. If a reader finds order 42 in two files, the newer file wins. Once a day, somebody takes 500 small files and makes one large file out of them, without the lines that nobody needs any more. So no file is ever changed. There are only new ones and old ones.

That sounds like a waste, but it is a gift. On the page about [caches](/distributed-systems/scaling/caches/), the hard question was: "Is my copy still right?" For a file that never changes, the answer is always yes. So every server can keep the files that it needs often on its own fast disk, for as long as it likes, and never has to ask.

Now look at what has become of your servers. They have copies, but nothing that exists only there. Such a server is **stateless**. If it breaks, you start another one, and it can work after a few seconds. For the report, you start ten for one hour. At night, you keep only one. The data doesn't notice any of that. This is what people mean when they talk about *separating storage and compute*.

### Step 4: Which files count?

After some weeks, there are 5,000 files in the bucket. Some have been merged into larger ones and are waiting to be deleted. One comes from a server that crashed in the middle of its work. Two belong together: one takes 30 dollars from Ann, and the other one gives them to Bob. Which of them are "the table"?

Somebody has to keep a list. The list is an object, too, and its name is always the same. It is called the **manifest**. This sentence holds everything together:

**A file belongs to the table if it is on the list, and not a moment before.**

Go through what follows from it:

- **Writing.** First put the new files into the bucket. Nobody sees them. Then replace the list by a longer one. In this moment, all of them appear at once, Ann's file and Bob's file together. This is the commit.
- **Crashing.** A server that dies before the last step has changed nothing. It has only left some garbage.
- **Reading.** Take the list *once*, and read the files that are on it. Meanwhile, others may add as much as they like. Your list doesn't change, and neither do your files. You see the table as it was at one moment, even if you read for an hour. That is [snapshot isolation](/distributed-systems/transactions/isolation/), and you get it for free.
- **Going back.** If somebody deletes everything by mistake, then the old list and the old files are still there. Make the old list the new one.

The list can tell you even more. Next to each name, it notes the smallest and the largest value in the file:

```text
file   orders              days
a17    40,000 to 48,000    Dec 1 to 3
a18    48,001 to 55,000    Dec 3 to 6
a19    55,001 to 61,500    Dec 6 to 8
```

Somebody asks for order 50,123. Only one of the three files can have it, so nobody fetches the other two. For a question about one day of December, a database fetches three files and not 5,000. This is why large tables in a bucket can be fast.

### Step 5: Two servers, one list

Two servers add a file at the same time.

```text
A  reads the list: f1 f2
B  reads the list: f1 f2
A  writes          f1 f2 a1    "done!"
B  writes          f1 f2 b1    "done!"
```

`a1` isn't on the list any more. The orders in it were confirmed, and now nobody can see them. There was no error anywhere. You have known this mistake since the [first page of this track](/distributed-systems/concurrency/threads-and-races/): read, think, write, and in between comes somebody else.

For many years, this was the hard part. You needed a second system next to the bucket, only for a lock. Then, in 2024, S3 learned one small new sentence:

> Replace this object, but **only if it is still the one that I have read**.

Every object has a tag that changes with every `put`, the **ETag**. You get it when you read, and you send it back when you write. If it doesn't fit any more, the answer is "no", with the number 412, and nothing has been changed. This is a **conditional write**. (Google's and Microsoft's stores could do it before.) It is the same as [compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/) in memory, or `UPDATE ... WHERE version = 7` in a database.

With it, adding a file is a loop:

1. Put the new file into the bucket.
2. Read the list and its tag.
3. Put the longer list, but only if the tag still fits.
4. If the answer was "no", go back to 2.

Such a loop doesn't lock anything. It hopes that nobody comes in between, looks at the end, and begins again if somebody did. This is called *optimistic*.

One thing is easy to miss. Who decides which of two servers was first? Somewhere inside S3, several machines have to agree on it, with a protocol like those in the [consensus](/distributed-systems/consensus/the-problem/) stage. You don't have to run them any more. You rent their decision, with one line in a request.

### Step 6: No answer

A puts the new list, and the connection breaks. Has it worked? A can't know. So it goes back to 2, reads the list, adds its file and tries again.

If the first try *had* worked, then `a1` is on the list twice now. All its orders count twice, and the report shows a wonderful December.

You know the way out, too. A needs something by which it can recognize its own work, and it already has it: the name of the file, which nobody else uses. So before A adds the name, it looks: **is my file on the list already? Then I am done.** It is the key from [Retries and Idempotency](/distributed-systems/foundations/retries-and-idempotency/).

{% include drill.html id="ds-obj-no" %}

### Step 7: The one who comes back

In many of these systems, only one server may write. (Step 8 shows why.) This server stops for a minute. Nobody knows why, so another one takes over. Then the first one wakes up and goes on, as if nothing had happened.

On the page about [locks and leases](/distributed-systems/consensus/locks-and-leases/), this was the most dangerous moment of all. Are we safe here? The old writer puts its list, the tag doesn't fit any more, and the answer is "no". Good.

But look at the loop. It goes back to 2, reads the new list, adds its file, and this time it succeeds! The loop was made for friends. It doesn't know that it isn't the writer any more.

So the list gets one more line: the number of the writer, its *epoch*. Whoever takes over makes it larger by one. And the loop gets one more rule: **if there is a larger number on the list than mine, then I am the old one. Stop.** It is the [fencing token](/distributed-systems/consensus/locks-and-leases/) again. And because number and names are in the same object, nobody can change one of them between your look and your write. The tag protects both.

One number for the whole list is right if there is one writer. What if eight servers may write, as in Step 5, and *one* of them gets replaced? Then a larger number would shut out the seven others, too, and they are healthy. So give each of the eight *places* a number of its own: `{"place 3": 2, "place 4": 1, …}`. The new server at place 3 raises only the number of place 3. And name the files after the work and not after the server, for example `monday-batch-7`. Then the new server finds on the list what the old one has already done.

### Step 8: How often can a list change?

One change needs two trips, so about 0.2 seconds. The next one can only begin when it is done. So a list can change about *five times a second*, however many servers you have.

If more of them try, it gets worse. Ten servers all read the same list. One wins, and nine have to begin again. Then one of the nine wins. These are 10 + 9 + 8 + … + 1 = 55 tries for ten changes, and with 100 servers, it is 5,050.

So don't let them race:

- **Collect.** One change can add a hundred files. All servers give their file names to *one* writer, and it changes the list once a second.
- **Divide.** Each customer, or each month, gets a table and a list of its own.
- **Wait a random time** before you try again. It isn't as good, but it needs no agreement.

### Step 9: Throwing away

Old files cost money, so a cleaner deletes what is on no list. When is that safe? There are two people whom it can hurt. One is a reader who still works with yesterday's list. The other one is a writer who has just put a file into the bucket, and hasn't yet added it to the list.

"We wait for a day" sounds safe. But a day alone protects nobody. If a writer sleeps for two days and then adds its file to the list, then the list names a file that isn't there any more. For a table, this is the worst that can happen.

There have to be two limits, and they belong together: *everybody who reads or writes gives up after an hour, and the cleaner waits for a day.* Whoever deletes must be more patient than all others.

A day from when? Not from the birth of the file! A file may be three months old, and a merge has taken it off the list *a minute ago*. Somebody who began to read two minutes ago still needs it. So the day begins when the file *leaves* the list. The list has to say so. Whoever takes a name off writes it into a second part, "dropped", together with the time. Only for a file that has never been on a list does the day begin when it was put.

{% include drill.html id="ds-obj-delete" %}

{% include drill.html id="ds-obj-merge" %}

### Step 10: When 0.2 seconds are too long

For logs, reports and search, nobody minds a second. But at the checkout of a shop, 0.2 seconds for each small step are a lot, and for a game or a stock exchange, they are far too much.

The way out is a notebook next to the cloakroom. Every change first goes into a [log](/distributed-systems/scaling/the-log/) on a few fast machines. As soon as most of them have it, it is safe, and that takes a few thousandths of a second. The suitcase goes to the cloakroom later, when it is full.

Amazon's database Aurora does it like this. It keeps the log six times, in three buildings, and a change is safe when four of the six have it. The people who built it say: *the log is the database.* All the rest can be made from it at any time.

So the votes from the consensus stage are back. But now they are only about the last few seconds, and not about 2 terabytes.

{% include drill.html id="ds-obj-fit" %}

## What people get wrong

- **"It is just a slow disk."** On a disk, you change a line in place, and it costs nothing. Here, you replace whole objects, and every trip costs time and money. Whoever collects and never changes a file is fine with that. Whoever doesn't gets a large bill for a slow database.
- **"The files are the table."** The list is the table. A file that is on no list doesn't exist for anybody, however much is in it.
- **"No means that somebody else was faster."** It can also mean that *you* were faster, a moment ago, and that you never got the answer.
- **"With conditional writes, any number of servers can write."** They can, without losing anything. But together they are not faster than one.
- **"The servers have no state, so I can restart all of them."** They have nothing that is lost. But their copies are gone, and after a restart, every single read makes a trip. This can be the beginning of an [overload](/distributed-systems/operations/overload/).
- **"Now nobody needs consensus any more."** It has only moved. Somebody else runs it for you, in the bucket.

## Try it yourself

{% include viz.html type="cas-manifest" %}

You make every move for both servers. Below the picture, three numbers show what a customer could complain about.

1. Without any rules: make a file disappear from the list, although its server got the answer "done".
2. Choose rule 1, and try the same thing again. What does the second server have to do now?
3. Stay with rule 1. Press **Lose the next answer**, and let A replace the list. A has heard nothing, so it tries again. What is on the list now? Then do the same with rule 2.
4. With rules 1 and 2: let A read the list, and let B take over. Now A goes on as if nothing had happened. Do the same with all three rules.

<details class="check" markdown="1">
<summary>What you should see</summary>

- **Step 1.** Both read, then both replace. The second one writes what it has read before, and the file of the first one is gone. "Gone, but confirmed" shows 1.
- **Step 2.** The second server is refused. It has to read again, and then its list contains the other file, too.
- **Step 3.** With rule 1 alone, `a1` is on the list twice, because A has read the *newest* list, so the tag fits. With rule 2, A finds its own file and is done.
- **Step 4.** The first try of A is refused. Then A reads again and succeeds, although B is the writer now. With rule 3, A sees "writer 2" and stops.

</details>

## Build it by hand

You will build a bucket, a table in it, and the loop with its three rules. Then you do what you have learned on the page about [testing](/distributed-systems/operations/testing/): let two servers act in *every* possible order, lose every answer once, and take away one rule after the other.

### Build 1: A bucket

```python
from collections import Counter, defaultdict
from collections.abc import Callable, Generator, Iterable, Iterator
from itertools import pairwise

ALL = frozenset({"unchanged", "look", "epoch"})


class NoAnswer(Exception):
    """The connection broke. In this program, the request has been carried out."""


class Bucket:
    """Names and whole objects. Every put makes a new version, and the last one counts."""

    def __init__(self, lose_answer_of: int = 0):
        self.objects: dict[str, list] = defaultdict(list)
        self.trips, self.lose_answer_of = 0, lose_answer_of

    def get(self, name: str) -> tuple[int, dict]:
        """The object and its tag. Here, the tag is simply the number of the version."""
        self.trips += 1
        versions = self.objects[name]
        return len(versions), versions[-1]

    def put(self, name: str, body: dict, if_tag: int | None = None) -> bool:
        """With if_tag: only if the object is still the one with this tag."""
        self.trips += 1
        versions = self.objects[name]
        if if_tag is not None and if_tag != len(versions):
            return False
        versions.append(body)
        if self.trips == self.lose_answer_of:
            self.lose_answer_of = 0
            raise NoAnswer
        return True
```

The bucket keeps all versions of an object, and the last one counts. (S3 can do that as well, if you switch it on.) So the tag is very simple here: it is the number of the version.

`put` has one single `if`, and the whole page rests on it. The check and the write are one step. Nobody can come in between, because it happens *inside* the bucket.

`lose_answer_of` is for the test. The bucket does what it has been asked, but nobody hears about it.

Try it. Two servers have read the same list, and both want to replace it:

```python
# Try what you have so far.
bucket = Bucket()
bucket.put("list", {"files": []})
tag, _ = bucket.get("list")
print(bucket.put("list", {"files": ["a1"]}, if_tag=tag))
print(bucket.put("list", {"files": ["b1"]}, if_tag=tag))
print(bucket.get("list"))
```

```text
True
False
(2, {'files': ['a1']})
```

The second one hears no, and the list is still that of the first.

### Build 2: Change the list

```python
def change(bucket: Bucket, me: int, edit: Callable[[dict], dict], rules=ALL) -> Generator:
    """Replaces the list by an edited one. At each yield, another server may act."""
    while True:
        tag, table = bucket.get("list")
        yield
        if "epoch" in rules and table["epoch"] > me:
            return False  # a newer writer has taken over, so stop
        new = edit(table)
        if new == table:
            return True  # nothing left to do
        try:
            if bucket.put("list", new, if_tag=tag if "unchanged" in rules else None):
                return True
        except NoAnswer:
            pass
        yield
```

This is the loop from Step 5 with all three rules. `edit` is a function that makes a new list out of the old one. If it changes nothing, then there is nothing left to do.

Every `yield` says: here, my request is under way, and others may act. The test will use exactly these places.

### Build 3: Add, take over, read

```python
def add(bucket: Bucket, me: int, name: str, rows: dict, rules=ALL) -> Generator:
    """First the file, which nobody can see yet. Then its name goes onto the list."""

    def edit(table: dict) -> dict:
        if "look" in rules and name in table["files"]:
            return table
        return {**table, "files": [*table["files"], name]}

    try:
        bucket.put(name, rows)
    except NoAnswer:
        bucket.put(name, rows)  # the same name and the same content: no harm done
    yield
    return (yield from change(bucket, me, edit, rules))


def take_over(bucket: Bucket, me: int, rules=ALL) -> Generator:
    """A new writer puts its number onto the list."""
    return (yield from change(bucket, me, lambda table: {**table, "epoch": me}, rules))


def read(bucket: Bucket) -> dict:
    """All rows as they are now. If a key is in two files, the newer file wins."""
    _, table = bucket.get("list")
    rows: dict = {}
    for name in table["files"]:
        rows |= bucket.get(name)[1]
    return rows
```

`add` puts the file into the bucket first. If the answer gets lost here, it simply does it again. The same name and the same content do no harm. Only then does the name go onto the list.

`take_over` changes the number of the writer, with the same loop. In this small program, the new number is handed in from outside. That is only safe if something else makes sure that no two servers ever get the same one. If nothing does, the new writer has to read the number from the list and add one, inside the same loop. Exercise 8 shows the difference.

`read` takes the list once. With `|=`, the rows of a later file replace those of an earlier one. That is the whole "newer file wins".

### Build 4: Every order

```python
def every_order(start: Callable, lose: Iterable = range(12)) -> Iterator[tuple[Bucket, list]]:
    """Lets the servers act in every possible order, and loses every answer once."""
    for lose_answer_of in lose:
        todo: list[list[int]] = [[]]
        while todo:
            order = todo.pop()
            bucket, servers = start(lose_answer_of)
            said: list = [None] * len(servers)
            for who in order:
                try:
                    next(servers[who])
                except StopIteration as end:
                    said[who] = end.value
            busy = [who for who, answer in enumerate(said) if answer is None]
            todo += [[*order, who] for who in busy]
            if not busy and not bucket.lose_answer_of:  # it has really been lost
                yield bucket, said
```

`order` is a list such as `[0, 1, 1, 0]`: first server 0 makes a step, then server 1 makes two, and so on. Each server is a generator, and `next` lets it run to its next `yield`. When a generator reaches its `return`, Python raises `StopIteration`, and the returned value is in that error's `value`. That is how `said` gets what each server answered in the end. The function begins with the empty order. If somebody still has something to do, it makes a longer order for each of them. In the end, it has gone through all of them, and with `lose`, once for every answer that can get lost.

It starts from the beginning each time. That isn't clever, but it is short, and it takes a tenth of a second.

### Build 5: Two servers and three complaints

```python
def two_servers(rules: frozenset) -> Callable:
    """A adds a file. Meanwhile, B takes over from A and adds a file, too."""

    def b(bucket: Bucket) -> Generator:
        yield from take_over(bucket, 2, rules)
        yield
        return (yield from add(bucket, 2, "b1", {"order 42": "Rome"}, rules))

    def start(lose_answer_of: int) -> tuple[Bucket, list]:
        bucket = Bucket(lose_answer_of)
        bucket.objects["list"].append({"epoch": 1, "files": ["a0"]})
        bucket.objects["a0"].append({"order 41": "Oslo", "order 42": "Paris"})
        return bucket, [add(bucket, 1, "a1", {"order 43": "Lima"}, rules), b(bucket)]

    return start


def complaints(bucket: Bucket, said: list) -> Iterator[str]:
    lists = bucket.objects["list"]
    files = lists[-1]["files"]
    if any(ok and name not in files for ok, name in zip(said, ("a1", "b1"))):
        yield "gone"
    if len(files) > len(set(files)):
        yield "twice"
    for old, new in pairwise(lists):
        if old["epoch"] == 2 and "a1" in new["files"] and "a1" not in old["files"]:
            yield "old writer"
```

A adds a file, and B takes over in the middle of it and adds a file as well. `complaints` looks at the end, and at all versions of the list. Is a file missing, although its server was told that it is done? Is one there twice? Has the old writer added something, when the new one was already in charge?

Now try all orders, first with all rules, and then without one of them:

```python
print("                    orders    gone   twice   old writer")
for left_out in ("nothing", "unchanged", "look", "epoch"):
    ends = [set(complaints(*end)) for end in every_order(two_servers(ALL - {left_out}))]
    n = Counter(what for end in ends for what in end)
    name = f"without {left_out}" if left_out in ALL else "all three rules"
    print(f"{name:19}{len(ends):7}{n['gone']:8}{n['twice']:8}{n['old writer']:13}")

bucket, servers = two_servers(ALL)(0)
for server in servers:
    list(server)
print("\n" + str(bucket.objects["list"][-1]))
print(read(bucket))
```

### Check it

- With all three rules, there is no complaint in 957 orders.
- Without a rule, there always is one, and each rule has its own: without `unchanged`, files disappear. Without `look`, they are there twice. Without `epoch`, the old writer goes on working.
- Without `unchanged`, the old writer is back as well, although it looks at the number. Do you see why? Between its look and its write, B has taken over, and now nothing protects this gap any more.
- In the end, `read` finds Rome for order 42, and not Paris, because `b1` comes after `a0` on the list.
- Break it on purpose: in `read`, take the files in reverse order. Now the oldest one wins, and order 42 goes to Paris.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **One list for one question.** Ann and Bob have 100 dollars each, in two files. Ann gives 30 to Bob: two new files take the place of the old ones, in one change. Meanwhile, somebody adds up both accounts, one file after the other. Let the reader fetch the newest list before every file. Then let it take the list only once. (230 dollars in 10 of 35 orders, then always 200)
2. **Merge while others write.** Make one file out of all files that are on the list, while somebody else adds a new one. The merge must not begin again for that, and nothing may get lost or become old. (35 of 35 orders end with Rome. If the merged file stands at the wrong end of the list, only 16)
3. **Two limits.** A writer puts a file into the bucket, stops for 30, 90, 4,000 or 90,000 seconds, and then adds it to the list. When is the file gone? Try a cleaner that waits for a minute, one that waits for a day, and then a writer who gives up after an hour. Then look at the reader. A report begins and takes the list. A minute later, a merge takes a file off the list that is 90 days old. The report needs this file after ten minutes. When may the cleaner delete it? (Three, one and no lost files. A cleaner that goes by the age of the file deletes it under the reader's eyes)
4. **A list of lists.** With every change, the whole list is written again. How many names are written for 2,000 changes? Now divide it into pieces of 100 names, and let the list name the pieces. (2,001,000 and 122,000)
5. **How long do you collect?** Write a program for the table in Step 2: 2,000 orders a second, 0.15 seconds and half a thousandth of a cent for each trip. Which row would you choose for your shop? (864 dollars a day for one by one, 4.32 for 0.1 seconds)
6. **A crowd at one list.** 100 servers want to change the list at the same moment. A trip takes 0.1 seconds. Count tries and seconds. Then let everybody who was refused wait a random time first. (5,050 tries in 20 seconds. With up to one second of waiting, 910 tries)
7. **An oops button.** Somebody has taken all files off the list. Write a function that makes the table what it was in version 3, without copying a single row. (Version 5 has both orders again)
8. **Two take over at once.** The old writer is silent, and two servers notice it at the same moment. Both call `take_over(bucket, 2)`. Count in how many orders both believe that they are writer 2. Then write a `take_over` that reads the number from the list, adds one, and returns it. (In all 58 orders. Afterwards, in none of 64)

<details class="check" markdown="1">
<summary>Hints: where do you begin?</summary>

- **Exercise 1.** `change` takes any function that makes a new list. Here, it returns a list with exactly the two new names. The reader is a generator, too, with a `yield` before each file. `every_order(..., lose=[0])` leaves out the lost answers.
- **Exercise 2.** Remember which files you have merged. When you change the list, take the *newest* one, remove these files from it, and keep all others. Then think about where the merged one belongs.
- **Exercise 3.** You don't need a bucket for it. Two comparisons are enough: is the pause longer than the patience of the writer, and is it longer than that of the cleaner?
- **Exercise 4.** For change number *n*, the last piece has *n* modulo 100 names. The list of pieces has one name for every hundred.
- **Exercise 6.** Keep a heap of what is due, as in the little world on the page about testing. Each server remembers which version it has read. If that is still the newest one when its change arrives, it wins.
- **Exercise 7.** In our bucket, all old versions are in `bucket.objects["list"]`. `change` does the rest.
- **Exercise 8.** `change` gives back only yes or no, so write the loop out once more: get the list with its tag, add one to the number, put it with `if_tag`. What if the answer gets lost?

</details>

<details class="check" markdown="1">
<summary>Solution 1: one list for one question</summary>

```python
# Goes below the program from "In code".
def pay(bucket: Bucket) -> Generator:
    """Ann gives 30 to Bob. Two new files take the place of the two old ones."""
    bucket.put("ann2", {"Ann": 70})
    yield
    bucket.put("bob2", {"Bob": 130})
    yield
    names = ["ann2", "bob2"]
    return (yield from change(bucket, 1, lambda table: {**table, "files": names}))


def total(bucket: Bucket, one_list: bool) -> Generator:
    """Adds up both accounts, slowly. Each file is one step."""
    _, table = bucket.get("list")
    money = 0
    for place in range(2):
        yield
        if not one_list:
            _, table = bucket.get("list")  # fetch the newest list each time
        money += sum(bucket.get(table["files"][place])[1].values())
    return money


def start(one_list: bool) -> tuple[Bucket, list]:
    bucket = Bucket()
    bucket.objects["list"].append({"epoch": 1, "files": ["ann1", "bob1"]})
    bucket.objects["ann1"].append({"Ann": 100})
    bucket.objects["bob1"].append({"Bob": 100})
    return bucket, [pay(bucket), total(bucket, one_list)]


if __name__ == "__main__":
    for one_list, name in (False, "a new list for each file"), (True, "one list for all"):
        ends = every_order(lambda _: start(one_list), lose=[0])
        print(f"{name}:", dict(Counter(said[1] for _, said in ends)))
```

```text
a new list for each file: {200: 25, 230: 10}
one list for all: {200: 35}
```

There are 200 dollars, always. Whoever fetches a new list for every file sees 230 in 10 of 35 orders: the 100 of Ann from before, and the 130 of Bob from afterwards. With one list for the whole question, it is always 200, although the money moves in the middle of it.

Look at how `pay` does it. It puts two files into the bucket, and then changes the list *once*. This is a transaction over two accounts, and it took nothing but a list.

</details>

<details class="check" markdown="1">
<summary>Solution 2: merge while others write</summary>

```python
# Goes below the program from "In code".
def merge(bucket: Bucket, merged_first: bool) -> Generator:
    """Makes one file out of all files that are on the list now."""
    _, table = bucket.get("list")
    old = table["files"]
    rows: dict = {}
    for name in old:
        rows |= bucket.get(name)[1]
    yield
    bucket.put("merged", rows)
    yield

    def edit(table: dict) -> dict:
        if "merged" in table["files"]:
            return table
        later = [name for name in table["files"] if name not in old]
        files = ["merged", *later] if merged_first else [*later, "merged"]
        return {**table, "files": files}

    return (yield from change(bucket, 1, edit))


def start(merged_first: bool) -> tuple[Bucket, list]:
    bucket = Bucket()
    bucket.objects["list"].append({"epoch": 1, "files": ["a0", "a1"]})
    bucket.objects["a0"].append({"order 41": "Oslo", "order 42": "Paris"})
    bucket.objects["a1"].append({"order 43": "Lima"})
    new = add(bucket, 1, "a2", {"order 42": "Rome"})
    return bucket, [merge(bucket, merged_first), new]


if __name__ == "__main__":
    for merged_first, name in (True, "merged file first"), (False, "merged file last"):
        ends = every_order(lambda _: start(merged_first), lose=[0])
        print(f"{name}:", dict(Counter(read(bucket)["order 42"] for bucket, _ in ends)))
```

```text
merged file first: {'Rome': 35}
merged file last: {'Rome': 16, 'Paris': 19}
```

The merge has no reason to begin again if somebody adds a file. It only takes *its own* old files off the newest list, and leaves the others alone.

One rule is still missing, and you need it as soon as a second helper runs. The merge must look whether its old files are *still on the list*. If one of them has left, somebody else has merged it or deleted it in the meantime, and the merged file must not be published.

```python
# Goes below the program from "In code".
def merge(bucket: Bucket, name: str, check: bool) -> Generator:
    """One file out of all files that are on the list now."""
    _, table = bucket.get("list")
    old = table["files"]
    rows: dict = {}
    for file in old:
        rows |= bucket.get(file)[1]
    yield
    bucket.put(name, rows)
    yield

    def edit(table: dict) -> dict:
        if name in table["files"]:
            return table
        if check and not all(file in table["files"] for file in old):
            return table  # one of my files has left the list: don't publish
        later = [file for file in table["files"] if file not in old]
        return {**table, "files": [name, *later]}

    return (yield from change(bucket, 1, edit))


def take_off(bucket: Bucket, name: str) -> Generator:
    """Somebody deletes order 43 on purpose: its file leaves the list."""

    def edit(table: dict) -> dict:
        return {**table, "files": [f for f in table["files"] if f != name]}

    return (yield from change(bucket, 1, edit))


def start(check: bool, story: str) -> tuple[Bucket, list]:
    bucket = Bucket()
    bucket.objects["list"].append({"epoch": 1, "files": ["a0", "a1"]})
    bucket.objects["a0"].append({"order 41": "Oslo", "order 42": "Paris"})
    bucket.objects["a1"].append({"order 43": "Lima"})
    if story == "two merges":
        return bucket, [merge(bucket, "m1", check), merge(bucket, "m2", check)]
    return bucket, [merge(bucket, "m1", check), take_off(bucket, "a1")]


def files_of(table: dict) -> list:
    return table["files"]


def rows_counted(bucket: Bucket) -> int:
    """What a report sees that counts the rows of all files on the list."""
    files = bucket.get("list")[1]["files"]
    return sum(len(bucket.get(file)[1]) for file in files)


if __name__ == "__main__":
    for check in (False, True):
        print("with the check:" if check else "without the check:")
        ends = list(every_order(lambda _: start(check, "two merges"), lose=[0]))
        twice = sum(rows_counted(bucket) == 6 for bucket, _ in ends)
        print(f"  two merges: orders counted twice in {twice} of {len(ends)}")
        ends = list(every_order(lambda _: start(check, "taken off"), lose=[0]))
        lists = [(b, map(files_of, b.objects["list"])) for b, _ in ends]
        first = [b for b, seen in lists if ["a0"] in seen]  # off before m1 came
        back = sum("order 43" in read(bucket) for bucket in first)
        print(f"  a1 taken off first: order 43 back in {back} of {len(first)}")
```

```text
without the check:
  two merges: orders counted twice in 68 of 70
  a1 taken off first: order 43 back in 9 of 10
with the check:
  two merges: orders counted twice in 0 of 70
  a1 taken off first: order 43 back in 0 of 10
```

Without the check, two merges at the same time leave two merged files on the list. Each holds every order, so a report that counts rows sees six orders where there are three. And an order that somebody took off the list on purpose comes back, inside the merged file. With the check, the second one notices, changes nothing, and can begin again with the list as it is now.

But the order matters. The merged file is made of old rows, so it has to stand before everything that came later. If you put it at the end, then the old address wins in 19 of 35 orders, and the parcel goes to Paris.

</details>

<details class="check" markdown="1">
<summary>Solution 3: two limits</summary>

```python
# This one stands alone.
NEVER = 10**9
HOUR, DAY = 3_600, 86_400


def story(pause: int, gives_up_after: int, delete_after: int) -> str:
    """At 0, a file is put into the bucket. Then its writer stops for a while."""
    if pause > gives_up_after:
        return "fine, the writer has given up"
    if pause > delete_after:  # it was on no list, so the cleaner has deleted it
        return "LOST, the list names a deleted file"
    return "fine"


def report(counts_from: str) -> str:
    """The report begins at 0. At 60, a merge drops a file that is 90 days old."""
    starts = {"the birth of the file": -90 * DAY, "the end on the list": 60}
    for now in range(60, 600, 60):  # the cleaner comes by every minute
        if now - starts[counts_from] > DAY:
            return f"LOST at {now} s, and the report needs it at 600 s"
    return "fine"


if __name__ == "__main__":
    for gives_up, delete in (NEVER, 60), (NEVER, DAY), (HOUR, DAY):
        patience = "never" if gives_up == NEVER else f"after {gives_up} s"
        print(f"The cleaner deletes after {delete} s, the writer gives up {patience}:")
        for pause in (30, 90, 4_000, 90_000):
            print(f"  pause of {pause:6} s: {story(pause, gives_up, delete)}")
    print("A report, and a cleaner that waits for a day,")
    for start in ("the birth of the file", "the end on the list"):
        print(f"  counted from {start}: {report(start)}")
```

```text
The cleaner deletes after 60 s, the writer gives up never:
  pause of     30 s: fine
  pause of     90 s: LOST, the list names a deleted file
  pause of   4000 s: LOST, the list names a deleted file
  pause of  90000 s: LOST, the list names a deleted file
The cleaner deletes after 86400 s, the writer gives up never:
  pause of     30 s: fine
  pause of     90 s: fine
  pause of   4000 s: fine
  pause of  90000 s: LOST, the list names a deleted file
The cleaner deletes after 86400 s, the writer gives up after 3600 s:
  pause of     30 s: fine
  pause of     90 s: fine
  pause of   4000 s: fine, the writer has given up
  pause of  90000 s: fine, the writer has given up
A report, and a cleaner that waits for a day,
  counted from the birth of the file: LOST at 60 s, and the report needs it at 600 s
  counted from the end on the list: fine
```

60 seconds or a day, that only changes how rarely it goes wrong. As long as the writer may sleep for as long as it likes, there is always a pause that is too long.

With both limits, no pause is dangerous any more. The writer looks at its own clock before it changes the list: "Has more than an hour gone by since I put my file into the bucket? Then I put it there again, under a new name." And because a clock can be wrong, and a trip can take long, there are many hours between the two limits, and not five minutes.

The last two lines are easy to get wrong, because "older than a day" sounds so careful. But the age of a file says nothing about how long it has been *unused*.

</details>

<details class="check" markdown="1">
<summary>Solution 4: a list of lists</summary>

```python
# This one stands alone.
def one_list(commits: int) -> int:
    """Every commit writes the whole list again."""
    return sum(range(1, commits + 1))


def pieces(commits: int, size: int) -> int:
    """A commit writes the last piece again, and the list of pieces."""
    written = 0
    for commit in range(1, commits + 1):
        full, rest = divmod(commit, size)
        written += (rest or size) + full + (rest > 0)
    return written


if __name__ == "__main__":
    print("commits     one list    pieces of 100")
    for commits in (100, 2_000, 100_000):
        print(f"{commits:7}{one_list(commits):13}{pieces(commits, 100):17}")
```

```text
commits     one list    pieces of 100
    100         5050             5150
   2000      2001000           122000
 100000   5000050000         55100000
```

With one list, every change writes all names again. After 2,000 changes, these are 2 million names, and after 100,000, they are 5 billion. With pieces, a change writes only the last piece and a short list of pieces. That is 90 times less for 100,000 changes.

Iceberg does it like this. It has one small object at the top, a list of pieces under it, and then the pieces. A full piece never changes any more, so every server can keep it. You have met the trick before: it is a tree. If the list of pieces gets too long as well, you make one more level.

</details>

<details class="check" markdown="1">
<summary>Solution 5: how long do you collect?</summary>

```python
# This one stands alone.
ORDERS = 2_000  # per second
TRIP = 0.15  # seconds
PRICE = 0.005 / 1_000  # dollars for one put

if __name__ == "__main__":
    print("collect for    trips a day   dollars a day   longest wait")
    for seconds in (1 / ORDERS, 0.01, 0.1, 1, 10, 60):
        trips = 86_400 / seconds
        cost, wait = trips * PRICE, seconds + TRIP
        print(f"{seconds:9} s{trips:15,.0f}{cost:16,.2f}{wait:13.2f} s")
```

```text
collect for    trips a day   dollars a day   longest wait
   0.0005 s    172,800,000          864.00         0.15 s
     0.01 s      8,640,000           43.20         0.16 s
      0.1 s        864,000            4.32         0.25 s
        1 s         86,400            0.43         1.15 s
       10 s          8,640            0.04        10.15 s
       60 s          1,440            0.01        60.15 s
```

From one by one to 0.1 seconds, you save 860 dollars a day, and an order only waits a tenth of a second longer. From one second to a minute, you save 42 cents, and everybody waits for a minute. So for this shop, the right place is somewhere between 0.1 and 1 second.

It is nearly always like this. The first bit of collecting brings nearly everything, and the rest only makes people wait.

</details>

<details class="check" markdown="1">
<summary>Solution 6: a crowd at one list</summary>

```python
# This one stands alone.
import heapq
import random

TRIP = 0.1  # seconds for one trip to the bucket


def crowd(servers: int, patience: float) -> tuple[int, float]:
    """All want to change the list at once. Whoever is refused waits up to so long."""
    rng, version, tries = random.Random(1), 0, 0
    due = [(TRIP, n, "list arrives") for n in range(servers)]
    has = [0] * servers
    while due:
        now, n, what = heapq.heappop(due)
        if what == "list arrives":
            has[n] = version
            heapq.heappush(due, (now + TRIP, n, "change arrives"))
            continue
        tries += 1
        if has[n] == version:
            version += 1
        else:
            pause = rng.uniform(0, patience)
            heapq.heappush(due, (now + pause + TRIP, n, "list arrives"))
    return tries, now


if __name__ == "__main__":
    print("servers   wait up to   tries   seconds")
    for servers, patience in (2, 0), (10, 0), (100, 0), (100, 1), (100, 5), (100, 20):
        tries, seconds = crowd(servers, patience)
        print(f"{servers:7}{patience:11} s{tries:8}{seconds:10.1f}")
```

```text
servers   wait up to   tries   seconds
      2          0 s       3       0.4
     10          0 s      55       2.0
    100          0 s    5050      20.0
    100          1 s     910      13.5
    100          5 s     394      19.3
    100         20 s     254      43.0
```

Without waiting, 100 servers need 5,050 tries. But look at the time: 20 seconds for 100 changes. It is five changes a second, exactly what one list can take. All the other tries were for nothing, and each one costs money.

With a random pause, there are far fewer tries. If the pause is too long, though, the list stands still in between. And if one server collects all 100 names and changes the list once, it needs one try and 0.2 seconds.

</details>

<details class="check" markdown="1">
<summary>Solution 7: an oops button</summary>

```python
# Goes below the program from "In code".
def oops(bucket: Bucket, me: int, version: int) -> Generator:
    """The table becomes again what it was in an old version, by a new version."""
    old = bucket.objects["list"][version - 1]["files"]
    return (yield from change(bucket, me, lambda table: {**table, "files": old}))


if __name__ == "__main__":
    bucket = Bucket()
    bucket.put("list", {"epoch": 1, "files": []})
    list(add(bucket, 1, "a1", {"order 41": "Oslo"}))
    list(add(bucket, 1, "a2", {"order 42": "Rome"}))
    list(change(bucket, 1, lambda table: {**table, "files": []}))  # all gone!
    print("version", bucket.get("list")[0], read(bucket))
    list(oops(bucket, 1, version=3))
    print("version", bucket.get("list")[0], read(bucket))
```

```text
version 4 {}
version 5 {'order 41': 'Oslo', 'order 42': 'Rome'}
```

Nothing has to be copied, and nothing has to be brought back from a backup. The files were there all the time. Only the list didn't name them any more.

The way back is a *new* version, 5, and not a return to version 3. So nobody who works at the same time is surprised by a tag that they have seen before, and version 4 stays there, if somebody wants to know later what has happened.

</details>

<details class="check" markdown="1">
<summary>Solution 8: two take over at once</summary>

```python
# Goes below the program from "In code".
def take_over_by_reading(bucket: Bucket) -> Generator:
    """Reads the number on the list, adds one, and returns its new number."""
    while True:
        tag, table = bucket.get("list")
        mine = table["epoch"] + 1
        yield
        try:
            if bucket.put("list", {**table, "epoch": mine}, if_tag=tag):
                return mine
        except NoAnswer:
            pass  # perhaps it worked. Read again, and take one more
        yield


def start(by_reading: bool, lose_answer_of: int) -> tuple[Bucket, list]:
    bucket = Bucket(lose_answer_of)
    bucket.objects["list"].append({"epoch": 1, "files": ["a0"]})
    if by_reading:
        return bucket, [take_over_by_reading(bucket) for _ in "bc"]
    return bucket, [take_over(bucket, 2) for _ in "bc"]


if __name__ == "__main__":
    for by_reading in (False, True):
        ends = list(every_order(lambda lose: start(by_reading, lose)))
        if by_reading:  # each one says which number it has
            same = sum(b == c for _, (b, c) in ends)
        else:  # each one says whether it is writer 2 now
            same = sum(b and c for _, (b, c) in ends)
        name = "read, and add one" if by_reading else "number from outside"
        print(f"{name:20} {len(ends):3} ends, the same number in {same}")
```

```text
number from outside   58 ends, the same number in 58
read, and add one     64 ends, the same number in 0
```

With a number from outside, both write "epoch 2" onto the list. The second one changes nothing, hears "nothing left to do", and takes that for a yes. Now two servers are writer 2, and the rule "a larger number than mine" stops neither of them.

If each one reads the number and adds one, the tag decides. Only one of the two puts can fit. The other one is refused, reads again, finds 2, and becomes writer 3. The first one is now the old writer, and the loop stops it at its next change. If an answer gets lost, the server reads again and takes one more. That skips a number, and it does no harm.

This is the same step as on [Atomics](/distributed-systems/concurrency/atomics-and-cas/): read, work out, and write only if nothing has changed.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
add a file
    put the file into the bucket               nobody can see it yet
    repeat
        read the list and its tag
        a newer writer is on the list?         stop
        my file is on the list?                done
        put the longer list, if the tag still fits
        the answer is yes?                     done
        no, or no answer?                      go round again

read the table
    read the list, once
    read the files on it, the newer ones win
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import Counter, defaultdict
from collections.abc import Callable, Generator, Iterable, Iterator
from itertools import pairwise

ALL = frozenset({"unchanged", "look", "epoch"})


class NoAnswer(Exception):
    """The connection broke. In this program, the request has been carried out."""


class Bucket:
    """Names and whole objects. Every put makes a new version, and the last one counts."""

    def __init__(self, lose_answer_of: int = 0):
        self.objects: dict[str, list] = defaultdict(list)
        self.trips, self.lose_answer_of = 0, lose_answer_of

    def get(self, name: str) -> tuple[int, dict]:
        """The object and its tag. Here, the tag is simply the number of the version."""
        self.trips += 1
        versions = self.objects[name]
        return len(versions), versions[-1]

    def put(self, name: str, body: dict, if_tag: int | None = None) -> bool:
        """With if_tag: only if the object is still the one with this tag."""
        self.trips += 1
        versions = self.objects[name]
        if if_tag is not None and if_tag != len(versions):
            return False
        versions.append(body)
        if self.trips == self.lose_answer_of:
            self.lose_answer_of = 0
            raise NoAnswer
        return True


def change(bucket: Bucket, me: int, edit: Callable[[dict], dict], rules=ALL) -> Generator:
    """Replaces the list by an edited one. At each yield, another server may act."""
    while True:
        tag, table = bucket.get("list")
        yield
        if "epoch" in rules and table["epoch"] > me:
            return False  # a newer writer has taken over, so stop
        new = edit(table)
        if new == table:
            return True  # nothing left to do
        try:
            if bucket.put("list", new, if_tag=tag if "unchanged" in rules else None):
                return True
        except NoAnswer:
            pass
        yield


def add(bucket: Bucket, me: int, name: str, rows: dict, rules=ALL) -> Generator:
    """First the file, which nobody can see yet. Then its name goes onto the list."""

    def edit(table: dict) -> dict:
        if "look" in rules and name in table["files"]:
            return table
        return {**table, "files": [*table["files"], name]}

    try:
        bucket.put(name, rows)
    except NoAnswer:
        bucket.put(name, rows)  # the same name and the same content: no harm done
    yield
    return (yield from change(bucket, me, edit, rules))


def take_over(bucket: Bucket, me: int, rules=ALL) -> Generator:
    """A new writer puts its number onto the list."""
    return (yield from change(bucket, me, lambda table: {**table, "epoch": me}, rules))


def read(bucket: Bucket) -> dict:
    """All rows as they are now. If a key is in two files, the newer file wins."""
    _, table = bucket.get("list")
    rows: dict = {}
    for name in table["files"]:
        rows |= bucket.get(name)[1]
    return rows


def every_order(start: Callable, lose: Iterable = range(12)) -> Iterator[tuple[Bucket, list]]:
    """Lets the servers act in every possible order, and loses every answer once."""
    for lose_answer_of in lose:
        todo: list[list[int]] = [[]]
        while todo:
            order = todo.pop()
            bucket, servers = start(lose_answer_of)
            said: list = [None] * len(servers)
            for who in order:
                try:
                    next(servers[who])
                except StopIteration as end:
                    said[who] = end.value
            busy = [who for who, answer in enumerate(said) if answer is None]
            todo += [[*order, who] for who in busy]
            if not busy and not bucket.lose_answer_of:  # it has really been lost
                yield bucket, said


def two_servers(rules: frozenset) -> Callable:
    """A adds a file. Meanwhile, B takes over from A and adds a file, too."""

    def b(bucket: Bucket) -> Generator:
        yield from take_over(bucket, 2, rules)
        yield
        return (yield from add(bucket, 2, "b1", {"order 42": "Rome"}, rules))

    def start(lose_answer_of: int) -> tuple[Bucket, list]:
        bucket = Bucket(lose_answer_of)
        bucket.objects["list"].append({"epoch": 1, "files": ["a0"]})
        bucket.objects["a0"].append({"order 41": "Oslo", "order 42": "Paris"})
        return bucket, [add(bucket, 1, "a1", {"order 43": "Lima"}, rules), b(bucket)]

    return start


def complaints(bucket: Bucket, said: list) -> Iterator[str]:
    lists = bucket.objects["list"]
    files = lists[-1]["files"]
    if any(ok and name not in files for ok, name in zip(said, ("a1", "b1"))):
        yield "gone"
    if len(files) > len(set(files)):
        yield "twice"
    for old, new in pairwise(lists):
        if old["epoch"] == 2 and "a1" in new["files"] and "a1" not in old["files"]:
            yield "old writer"


if __name__ == "__main__":
    print("                    orders    gone   twice   old writer")
    for left_out in ("nothing", "unchanged", "look", "epoch"):
        ends = [set(complaints(*end)) for end in every_order(two_servers(ALL - {left_out}))]
        n = Counter(what for end in ends for what in end)
        name = f"without {left_out}" if left_out in ALL else "all three rules"
        print(f"{name:19}{len(ends):7}{n['gone']:8}{n['twice']:8}{n['old writer']:13}")

    bucket, servers = two_servers(ALL)(0)
    for server in servers:
        list(server)
    print("\n" + str(bucket.objects["list"][-1]))
    print(read(bucket))
```

</div>
</div>

Output:

```text
                    orders    gone   twice   old writer
all three rules        957       0       0            0
without unchanged      534      72       0          132
without look          1133       0     291            0
without epoch         1635       0       0         1510

{'epoch': 2, 'files': ['a0', 'a1', 'b1']}
{'order 41': 'Oslo', 'order 42': 'Rome', 'order 43': 'Lima'}
```

## At work: a table in a folder

You don't need a cloud to use this idea. Several programs on your computer want to write to the same table, and you don't want to install a database? A folder is enough.

A file system has no "replace, if unchanged". But it has another sentence that is just as good: **"Give this file a name, but only if the name is still free."** In Python, that is `os.link`. So there isn't *one* list that gets replaced. Every version of the list gets its own file: `000007.json`, `000008.json`. Two programs want to write number 8? Only one of them gets the name. The other one makes number 9.

```python
"""A small table in a folder. Several programs may write to it at the same time."""
import json
import multiprocessing
import os
import tempfile
import uuid
from pathlib import Path


def put_new(path: Path, body: object) -> bool:
    """The file appears under this name as a whole, and only if the name is still free."""
    draft = path.with_name(f"{uuid.uuid4().hex}.draft")
    draft.write_text(json.dumps(body))
    try:
        os.link(draft, path)  # gives the finished file its name, or says that it is taken
        return True
    except FileExistsError:
        return False
    finally:
        draft.unlink()


class Table:
    def __init__(self, folder: Path):
        self.folder = folder
        (folder / "lists").mkdir(parents=True, exist_ok=True)

    def version(self) -> int:
        return max((int(p.stem) for p in (self.folder / "lists").glob("*.json")), default=0)

    def files(self, version: int) -> list[str]:
        if version == 0:
            return []
        return json.loads((self.folder / "lists" / f"{version:06}.json").read_text())

    def add(self, rows: list[dict]) -> int:
        """Adds rows and returns the version of the table in which they appear."""
        name = f"{uuid.uuid4().hex}.json"
        put_new(self.folder / name, rows)
        while True:
            version = self.version()
            new_list = [*self.files(version), name]
            if put_new(self.folder / "lists" / f"{version + 1:06}.json", new_list):
                return version + 1

    def rows(self, version: int | None = None) -> list[dict]:
        """All rows, as they are now or as they were in an older version."""
        rows = []
        for name in self.files(self.version() if version is None else version):
            rows += json.loads((self.folder / name).read_text())
        return rows


def take_orders(folder: Path, shop: str) -> None:
    """One of three programs. Each order has two rows, which belong together."""
    table = Table(folder)
    for n in range(50):
        table.add([{"shop": shop, "order": n, "row": row} for row in (1, 2)])


if __name__ == "__main__":
    folder = Path(tempfile.mkdtemp())
    shops = [
        multiprocessing.Process(target=take_orders, args=(folder, shop))
        for shop in ("Oslo", "Rome", "Lima")
    ]
    for shop in shops:
        shop.start()

    table, before, half, fewer = Table(folder), 0, 0, 0
    while any(shop.is_alive() for shop in shops):  # read while the others write
        now = len(table.rows())
        half += now % 2
        fewer += now < before
        before = now

    orders = {(row["shop"], row["order"]) for row in table.rows()}
    print(len(orders), "orders in the table, which is now at version", table.version())
    print("half an order was seen", half, "times, and rows disappeared", fewer, "times")
    print("version 7 can still be read:", len(table.rows(version=7)), "rows")
```

Output:

```text
150 orders in the table, which is now at version 150
half an order was seen 0 times, and rows disappeared 0 times
version 7 can still be read: 14 rows
```

Three programs write at the same time, each one 50 orders, and a fourth one reads all the time. No order gets lost, and nobody ever sees half an order. When we counted, the programs needed between 300 and 375 tries for their 150 changes. So more than half of all tries were refused, and nobody noticed.

Now break it: take `os.replace(draft, path)` in place of `os.link`, and `draft.unlink(missing_ok=True)` in the last line of `put_new`, because `replace` has already taken the draft away. This one doesn't ask whether the name is free. In six runs, between 62 and 70 of the 150 orders were left. All 150 had been confirmed.

This is not a toy idea. [Delta Lake](https://github.com/delta-io/delta/blob/master/PROTOCOL.md), in which many companies keep their largest tables, works in the same way. In each table, there is a folder `_delta_log` with files such as `00000000000000000007.json`, and whoever creates the next number first has won. (It writes only what is new into each file, and from time to time a summary. That is [exercise 4](#take-it-further).)

Three things are missing for real work. For a power cut, the files have to be on the disk before you say "done" (`os.fsync`, as on the page about [testing](/distributed-systems/operations/testing/)). Somebody has to merge and clean up, as in Step 9. And once there is a cleaner, `add` needs the writer's half of the two limits: right before it writes the list, it looks at the clock. If more than an hour has gone by since it put its file into the folder, it puts the file there again under a new name, and only then goes on. The solution of [exercise 3](#take-it-further) has the lines.

## At work: the same on S3

Our `Bucket` has only two methods. This class has the same two, for a real bucket, with Amazon's library `boto3`:

```python
import json

import boto3
from botocore.exceptions import BotoCoreError, ClientError


class S3Bucket:
    """The same two methods as our Bucket, for a real one."""

    def __init__(self, name: str):
        self.s3, self.name = boto3.client("s3"), name

    def get(self, key: str) -> tuple[str, dict]:
        answer = self.s3.get_object(Bucket=self.name, Key=key)
        return answer["ETag"], json.loads(answer["Body"].read())

    def put(self, key: str, body: dict, if_tag: str | None = None) -> bool:
        condition = {"IfMatch": if_tag} if if_tag else {}
        try:
            self.s3.put_object(Bucket=self.name, Key=key, Body=json.dumps(body), **condition)
            return True
        except ClientError as error:
            if error.response["ResponseMetadata"]["HTTPStatusCode"] in (409, 412):
                return False  # somebody was faster
            raise
        except BotoCoreError:  # even after several attempts, no answer at all
            raise NoAnswer
```

Put it below our program and use it in place of `Bucket`. Then `change`, `add`, `take_over` and `read` work without a single change. (Only the very first list has to be put there once by hand: `bucket.put("list", {"epoch": 1, "files": []})`.) S3 answers 412 if the tag doesn't fit, and 409 if somebody else is writing in this very moment. Both mean: read again. For "only if there is no such object yet", there is `IfNoneMatch="*"`.

We have tried it with a server that speaks the language of S3, and with a cable in between that swallows answers. Three programs added ten files each. In the end, every one of the 30 files was on the list exactly once.

But look at what else happened. Between 3 and 11 times, the answer was "no", although the change had been *made*. Why? `boto3` is polite. If it gets no answer, it asks again by itself, and tells you nothing about it. The first request has worked, and the second one gets the "no", because the tag has changed. So the case from Step 6 isn't rare at all. Without the rule "look for your own file", these files would be on the list twice.

## Pitfalls at work

The steps above rest on one sentence: a file belongs to the table if it is on the list, and not a moment before. Every program on this page keeps to it. This section is about the ones that don't know the sentence, because they were written by somebody else, or are not programs at all. Each heading is a question that somebody with experience asks of any table that is kept as files. Ask it of your own first. Then read what it finds.

### Who reads this folder without reading the list?

**It shows itself like this.** The monthly revenue in the partner's report is more than twice what the shop's own numbers say. Last month the two agreed to the cent. The partner's script has not been changed for a year: it reads every file in the folder and adds them up.

For a year, that was the same as reading the list. Then the table got a merge, as [Step 9](#step-9-throwing-away) asks for.

```python
# Goes below the program from "At work: a table in a folder".
def merge(table: Table) -> None:
    """One file in place of many. The old ones stay for a while, for
    readers who still work with an older list."""
    version = table.version()
    name = f"{uuid.uuid4().hex}.json"
    put_new(table.folder / name, table.rows(version))
    put_new(table.folder / "lists" / f"{version + 1:06}.json", [name])


def every_file(folder: Path) -> list[dict]:
    """What a script does that knows nothing of the list."""
    rows = []
    for path in folder.glob("*.json"):
        rows += json.loads(path.read_text())
    return rows


def euros(rows: list[dict]) -> int:
    return sum(row["euros"] for row in rows)


if __name__ == "__main__":
    table = Table(Path(tempfile.mkdtemp()))
    for n in range(3):
        table.add([{"order": n, "euros": 50}])
    for story in ("three orders", "a writer dies before the list", "a merge"):
        if story.startswith("a writer"):
            lost = table.folder / f"{uuid.uuid4().hex}.json"
            put_new(lost, [{"order": 3, "euros": 50}])
        if story == "a merge":
            merge(table)
        by_list = euros(table.rows())
        all_files = euros(every_file(table.folder))
        print(f"{story:30} by the list {by_list}, every file {all_files}")
```

```text
three orders                   by the list 150, every file 150
a writer dies before the list  by the list 150, every file 200
a merge                        by the list 150, every file 350
```

Nothing here is a mistake of the table. A file whose writer died before the list is not part of it, and the cleaner will take it away tomorrow. After a merge, the old files stay for a day on purpose, for readers who still hold yesterday's list. The folder is the table's workshop, with drafts and leftovers in it. Whoever reads the workshop reads those too.

The readers who do this are rarely your own programs. It is the partner's script, a query tool that somebody pointed at "the folder with the files", a copy job, or a colleague who counts with a command line.

**What to do.** You can't make every reader learn the list, so give the others a door of their own.

- **One file under a fixed name.** After each change that they should see, write everything they need into a single object and put it under the same name as before. A put replaces an object as a whole. A reader gets the old one or the new one, and never a mixture.
- **A folder that holds one list's files and nothing else.** A small job copies exactly the files of the newest list there and removes the others. Tools that can only read "all files of a folder" then read the right ones. Table formats have this built in under names such as *manifest*.
- **And close the workshop.** Give the right to list and read the table's folder only to the programs that go through the list. Then the next script fails on its first day, and not in its second year.

**The question:** "what does somebody see who lists this folder and knows nothing else?"

### What deletes files here, and does it ask the list?

**It shows itself like this.** On the first of March, every query on the orders table fails with "file not found". Nobody has touched the table. A month earlier, somebody set a rule on the bucket to save money: "delete objects that are older than 30 days".

Step 9 gave the table a cleaner that waits, and that counts from the moment a file *leaves* the list. A bucket has other things that delete, and none of them has read Step 9.

```python
# Goes below the program from "At work: a table in a folder".
import time

DAY = 86_400


def days_old(path: Path) -> float:
    return (time.time() - path.stat().st_mtime) / DAY


def rule_by_age(table: Table, days: int) -> int:
    """'Delete every file that is older than 30 days.'"""
    old = [p for p in table.folder.glob("*.json") if days_old(p) > days]
    for path in old:
        path.unlink()
    return len(old)


def cleaner(table: Table, days: int) -> int:
    """Deletes what is on no list, and has been for long enough."""
    in_use = set(table.files(table.version()))
    old = [p for p in table.folder.glob("*.json")
           if p.name not in in_use and days_old(p) > days]
    for path in old:
        path.unlink()
    return len(old)


def a_table_with_a_past() -> Table:
    table = Table(Path(tempfile.mkdtemp()))
    table.add([{"order": 1, "month": "January"}])
    put_new(table.folder / "left-behind.json", [{"order": 2}])  # on no list
    for path in table.folder.glob("*.json"):
        january = time.time() - 60 * DAY
        os.utime(path, (january, january))  # both files are 60 days old
    table.add([{"order": 3, "month": "March"}])
    return table


if __name__ == "__main__":
    for tidy in (rule_by_age, cleaner):
        table = a_table_with_a_past()
        print(f"{tidy.__name__}: {tidy(table, 30)} deleted. ", end="")
        try:
            print("The table has", len(table.rows()), "orders")
        except FileNotFoundError:
            print("The table can't be read: a file is gone")
```

```text
rule_by_age: 2 deleted. The table can't be read: a file is gone
cleaner: 1 deleted. The table has 2 orders
```

The rule deleted two files. One was the leftover, and nobody misses it. The other was January's orders: 60 days old, on the list, and read every day. To a rule that only sees the age, they look the same. In a table that only gets new files, the oldest file is the one that has been right for the longest time.

The same happens with a copy job that removes "what is not in the source", pointed the wrong way. With a colleague who tidies up by hand. And with the cleaner of *another* table whose settings name this folder, because a test system was set up as a copy of the real one. That cleaner asks a list. It is the wrong list, and so every file here is a leftover to it.

**What to do.** One program deletes in this folder: the table's own cleaner, and it alone has the right to. Rules by age belong on other folders. Give every environment a bucket of its own, so that a wrong setting can't reach the real data. And switch on what the bucket offers against a bad day: with *versioning*, a deleted object can be brought back for some days. The page's [oops button](#take-it-further) only helps while the files that the old list names are still there.

**The question:** "if I list everything that may delete in this bucket, which of them knows which files are in use?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**For how long does a deleted row really live? Add up every safety net.** A customer asks to be deleted, and the law allows 30 days. The row is removed from the table on the same day. Seventy days later, an inspector finds the customer's data in the bucket.

The table has three safety nets, and each of them keeps what was deleted. Old lists are kept for 30 days, so that a mistake can be undone, and they still name the old files. The cleaner that removes files which no list names runs once a week. And the bucket keeps deleted files for another 30 days, just in case. A row lives for the *sum*: 30 + 7 + 30 = 67 days. Each number looked harmless to the person who chose it.

The sum has to stay below the limit, with some reserve: lists for 10 days, the cleaner every day, the bucket for 10 days is 21. The price is the reason for the nets: a mistake now has to be noticed within 10 days, or it can't be undone. Deleting the files by hand to be quick breaks things: a reader that works with an old list finds a file gone, and every old list that names the file is useless for undoing anything.

Then look for the copies that no list knows: files on the servers' own disks, backups, exports and reports, and what was handed to partners. And keep the numbers of the deleted customers, only the numbers, to check every night that none of them is in the table again. A merge job that began before the deletion can put them back, as [above](#what-deletes-files-here-and-does-it-ask-the-list).

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A team points a query tool at the folder of its table, as "a folder of data files". The row counts were right for months. Since Tuesday, some orders appear twice, and the count changes from hour to hour.</summary>

*What does somebody see who lists the folder?* Since Tuesday, a merge has been running every hour. Right after it, the folder holds the merged file and the small ones that it replaced, so those orders are there twice. A day later the cleaner removes the small ones, and the count falls. The tool has to read through the list. Most query tools can, if the table is registered in its real format. If this one can't, give it the folder that holds exactly one list's files.

</details>

<details class="check" markdown="1">
<summary>The test system was built by copying the settings of production. Two days later, production loses files that are on its list. The cleaner of production has not run in that time.</summary>

*What deletes here, and which list does it ask?* The cleaner of the test system. Its settings still name the folder of production, and its own list is nearly empty. So to it, every file there is on no list, and after its waiting time it deletes them. The waiting time is why it took two days. Bring the files back from the bucket's versions if they are kept. Then separate the two: a bucket for each environment, and rights that don't let a program of one delete in the other.

</details>

<details class="check" markdown="1">
<summary>A backup job copies the table's folder to another bucket every night, file by file, for forty minutes. When the backup is needed, the newest list in it names three files that the backup doesn't have.</summary>

The copy job is a reader without the list, and a slow one. It copied the data files first and the lists later, or the other way round, while writers went on. So the copy holds a list from 02:40 and data files as they were at 02:05. A backup of such a table is *one list and the files that it names*. Read a list first. Copy the files that it names. They never change, so forty minutes do no harm as long as the cleaner waits for longer. Write the list last. Then the backup holds a table that once existed.

</details>

## Where it shows up

- **Large tables.** Iceberg and Delta Lake only describe how the list and the files look. So Spark, DuckDB, Snowflake and others can all work with the same table, although they come from different companies. DuckLake keeps the files in the bucket, but puts the list into a small SQL database, because that one can change more often than five times a second.
- **Logs.** WarpStream writes Kafka's records straight into a bucket. Kafka itself has decided in March 2026 to offer the same. Between two buildings, a cloud asks money for every gigabyte, and with a bucket in the middle, most of that is gone.
- **Databases for a shop.** Aurora and Neon have a notebook in front, as in Step 10. When nobody is there, they can switch their database servers off, because nothing lives on them.
- **Search.** turbopuffer keeps its indexes in a bucket, and copies of the ones that are used on fast disks.
- **Inside other programs.** SlateDB is a library that turns a bucket into a small key-value store.

## The papers

{% include paper.html id="verbitski-2017" %}

{% include paper.html id="dageville-2016" %}

{% include paper.html id="armbrust-2020" %}

## Limits

- **It isn't for small and fast.** If your data fits on one machine, and people wait for every change, then an ordinary database is simpler, faster and cheaper.
- **Trips add up.** Many small reads cost more than a lot of storage. Look at the number of trips before you look at the gigabytes.
- **Somebody has to clean up.** Without merging, there are more and more small files, and every read gets slower. This work never ends, and it needs servers of its own.
- **You stand and fall with one service.** On February 28, 2017, somebody at Amazon [mistyped a command](https://aws.amazon.com/message/41926), and S3 was down in one region for more than four hours. Thousands of websites went down with it. For two hours, Amazon couldn't even change its own page about outages, because that page needed S3.

## Check yourself

<details class="check">
<summary>A server has put its files into the bucket and crashes before it changes the list. What do readers see? What is left?</summary>
<p>Readers see the table exactly as it was. The files are in the bucket, but they are on no list, so they don't belong to the table. The cleaner will delete them later.</p>
</details>

<details class="check">
<summary>Two teams keep the same table. One of them writes a small program that reads the list, compares the tag itself, and then puts the new list without a condition. Is that enough?</summary>
<p>No. Between its look and its put, somebody else can change the list. The check must happen inside the bucket, in the same step as the write. It is also not enough that <em>one</em> team uses the condition. If the other one doesn't, it overwrites everything all the same.</p>
</details>

<details class="check">
<summary>A report reads 5,000 files and takes an hour. Meanwhile, 3,600 changes are made to the table, and all files are merged once. What does the report show?</summary>
<p>The table as it was when the report took its list. None of the files on this list has changed. It only needs one thing: the cleaner must not have deleted the merged files yet. So its limit must be longer than the longest report.</p>
</details>

<details class="check">
<summary>50 servers each want to add a file every second. How many changes a second can one list take, and what do you do?</summary>
<p>About five, because each change needs two trips of 0.1 seconds. Let one writer collect the names, and add all 50 in one change. That is one change a second.</p>
</details>

<details class="check">
<summary>Aurora keeps six copies of its log in three buildings. A write needs four, a read needs three. One building burns down, and then one more machine fails. What still works?</summary>
<p>After the building, four copies are left, so both still work. After one more machine, there are three. Reading still works, so nothing is lost, and the missing copies can be made again. Writing has to wait until there are four. The numbers were chosen for exactly this case.</p>
</details>

<details class="check">
<summary>Somebody finds out at noon that a program has deleted half of the table at eleven. 200 other changes have been made since then. Can you just go back to the list of eleven?</summary>
<p>You can, but then the 200 changes are off the list, too. It is better to make a <em>new</em> list: take the newest one, and put back the files that were on the list before eleven and disappeared at eleven. Put them at their old places, <em>before</em> the files of the 200 changes, and not at the end. On this page a later file on the list wins. At the end, an old file would overrule what came after it: an order whose address was changed at half past eleven would show its old address again. All files are still there, if the cleaner is patient enough.</p>
</details>
