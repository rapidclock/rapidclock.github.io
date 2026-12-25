---
title: Transactions and Isolation Levels
description: What a transaction promises, what still goes wrong when two of them overlap, and how to repair it. The single-database groundwork for distributed transactions.
kind: concept
level: Intermediate
time: 95 min
prereqs:
  - /distributed-systems/concurrency/threads-and-races/
next:
  - /distributed-systems/transactions/two-phase-commit/
papers:
  - berenson-1995
  - cahill-2008
---

## The problem

Moving 100 from account A to account B takes two writes: subtract from A, add to B. That is enough for three kinds of trouble.

- The power fails between the two writes. 100 has vanished.
- Somebody adds up all accounts between the two writes. The total is 100 short.
- Two people book the last seat of a flight in the same second. Both programs look, both see a free seat, and both sell it.

You know the last two from the page about [threads](/distributed-systems/concurrency/threads-and-races/). Here the threads are customers, and the shared memory is a database.

A **transaction** groups several steps so that they behave as one. Every large database has them, and many programmers believe that they solve all three problems. They solve the first one. For the other two, it depends on a setting, on the order of your lines, and on one question that you will learn to ask on this page.

## Building the idea

### Step 1: Put a bracket around it

In SQL, the language of most databases, the transfer looks like this.

```sql
BEGIN;
UPDATE account SET balance = balance - 100 WHERE name = 'A';
UPDATE account SET balance = balance + 100 WHERE name = 'B';
COMMIT;
```

`UPDATE` changes rows of a table, and `WHERE` says which ones. Two more words will come up: `SELECT` reads rows, and `INSERT` adds one.

`BEGIN` opens a bracket. `COMMIT` closes it, and everything inside becomes valid at once. If you say `ROLLBACK` in its place, nothing has happened.

The database makes four promises about the bracket. Their initials spell **ACID**.

- **Atomicity.** All of the writes happen, or none of them. A crash halfway leaves no trace.
- **Consistency.** The data goes from one valid state to another. This is mostly the job of your program.
- **Isolation.** Transactions that run at the same time do not disturb each other.
- **Durability.** Once committed, the data survives a crash.

What if you write no `BEGIN` at all? Then every statement is a transaction of its own. It becomes valid at once, and nothing holds it together with the next one. Libraries call this *autocommit*.

The next step shows how the first and the last promise are kept. The rest of the page is about the third one, because that one comes in several strengths.

### Step 2: All or nothing, even if the power fails

No disk can change two rows in one step. Between two writes there is always a moment in which the power can fail. How can both happen, or none?

The trick is to write down what you are going to do *before* you do it.

```text
the journal, a file             the rows
   A = 0
   B = 200
   done            ----->       A = 0    B = 200
```

1. Write all the changes into a journal.
2. Write "done" behind them.
3. Only then change the rows.

After a crash, the database reads the journal before it does anything else. If there is a "done", it carries out the changes again. (Setting A to 0 a second time does no harm.) If there is no "done", it throws the entries away.

| The power fails | What the journal says | After the restart |
| --- | --- | --- |
| while the changes are written down | no "done" | A = 100, B = 100 |
| right after "done" | all of it | A = 0, B = 200 |
| between the two rows | all of it | A = 0, B = 200 |

Look at the second step. Many writes have been turned into a single one. The word "done" is there, or it is not. This one word *is* the **commit**.

The journal is called the **write-ahead log**. You have met the idea in [Raft](/distributed-systems/consensus/raft-log-replication/) and in [Kafka](/distributed-systems/scaling/the-log/), and nearly every program that keeps data has one. In exercise 1 you write it and pull the plug at every possible moment.

### Step 3: What does "right" mean if two run at once?

Now nobody crashes, but two transactions overlap. Two people want the last seat. Which result is right?

Either of the two may get it. So we can't name one right result. But we can say which results are wrong: those that could not have happened if the two had come one after the other. This is the measure for the rest of the page, and it has a name.

> **Serializable:** the result is the same as if the transactions had run one after the other, in *some* order.

It is a wonderful promise. You only have to make sure that each transaction is right when it has the database to itself. Nobody has to think about pairs.

It has its price, so databases offer weaker levels as well, and most of them use a weaker one unless you ask. You should know what each level lets through. Four small stories will show it. In each story, both transactions are right when they are alone.

| Story | How it goes wrong | The name |
| --- | --- | --- |
| A report adds up B and A while 100 moves from A to B | it sees B before the transfer, and A after it | **read skew** |
| Two deposits of 10 | both read 100, both write 110 | **lost update** |
| Two doctors on call want to go home, and one must stay | both see that there are two, both go | **write skew** |
| Two people book seat 14C | both find no booking, both add one | a **phantom** |

### Step 4: Read committed: no half-finished work

The weakest level in daily use promises this: you never see what another transaction has not committed yet. (To see it would be a **dirty read**.) PostgreSQL, Oracle and SQL Server work this way unless you ask for more.

It sounds like enough, and it is not. Each *statement* of yours sees the newest committed state. So the world may change between two of your lines. The report reads B, then a transfer commits, then the report reads A. Nothing that it saw was half-finished, and still the two numbers don't belong together.

At this level, all four stories go wrong.

### Step 5: Snapshot isolation: work from a photograph

Each transaction sees the database **as it was at the moment when the transaction started**, as if it had taken a photograph. What others commit later is invisible to it.

How can that work, if the others change the rows? The database never overwrites a row. Each write adds a new version, stamped with the time of its commit. Whoever started at time `t` is given the newest version that is not later than `t`. This is called **multi-version concurrency control (MVCC)**.

```text
versions of "balance":     100 (committed at 5)     50 (committed at 9)

started at 7:    reads 100, now and each time it asks
started at 10:   reads 50
```

The transaction from time 7 doesn't wait for the writer, and the writer doesn't wait for it. Readers never block writers, and writers never block readers. That is why nearly every modern database works like this.

The report is right now. All its lines look at the same photograph.

For the two deposits, one more rule is needed. If two transactions overlap and write the **same row**, only the first one to commit wins. The second is **aborted**: nothing of it remains, its program gets an error, and it has to start again *from the first line*. The second time it reads 110, and writes 120.

### Step 6: Two doctors, the hole in the photograph

Alice and Bob are on call. The rule says that at least one doctor must be. Both feel ill and press "go off call" at the same moment.

```text
Alice's transaction              Bob's transaction
  count doctors on call: 2         count doctors on call: 2
  2 or more, so I may go           2 or more, so I may go
  alice: off call                  bob: off call
  commit                           commit
```

Each of them looked at a correct photograph. Each wrote a **different row**, so there is no conflict, and both commit. Nobody is on call.

If they had come one after the other, the second one would have counted 1 and been refused. So this result is wrong by our measure. It is a **write skew**: two transactions read the same data, decide something, and write different rows.

### Step 7: The seat that isn't there yet

Two people want seat 14C. Each transaction asks for the bookings of 14C, finds none, and adds one.

This looks like the doctors, and it is worse. A database could protect the doctors by remembering which rows each transaction has *read*: Bob read Alice's row, and Alice has changed it. But here, what did Ben read? Nothing. There is no row yet that the database could remember.

What it has to remember is the *question*: "all bookings of seat 14C". When Ann adds a row that belongs to the answer, Ben's answer is out of date. Such a row, which turns up after you have looked, is called a **phantom**.

Here is what you will measure below. The program tries all 20 orders in which the steps of two transactions can be mixed, and counts the wrong results.

| | read committed | snapshot | serializable |
| --- | --- | --- | --- |
| a report during a transfer | 3 of 20 | 0 | 0 |
| two deposits | 18 of 20 | 0 | 0 |
| two doctors | 18 of 20 | 18 of 20 | 0 |
| two people, one seat | 18 of 20 | 18 of 20 | 0 |

18 of 20 means: only the two orders are right in which one is completely finished before the other begins. As soon as they overlap *at all*, the result is wrong. If you have never seen such a mistake, that is not because it needs special bad luck. Your test runs one customer at a time, and so two transactions never overlap. On the day of the big sale, they do.

### Step 8: How a database gets to serializable

Three ways are in use.

- **Two-phase locking.** Whoever reads a row locks it against writers, and whoever writes it locks it against everybody. All locks are held until the commit. This is old and correct. Readers and writers wait for each other, and there are [deadlocks](/distributed-systems/concurrency/locks-and-deadlock/).
- **Serializable snapshot isolation (SSI).** Everybody works from a photograph, and the database remembers what each transaction has read and asked. If that is out of date in a dangerous way, the transaction is aborted. Nobody waits, and some have to start again.
- **Really one after the other.** If the transactions are short and the data fits into memory, a single thread does them in turn. This is surprisingly fast.

### Step 9: Give them something to bump into

Often you can't switch to serializable. It is the setting of a large program, or somebody else's decision. Then you have to repair the places yourself. For that, look again at the table above. Why does the photograph save the two deposits, and not the doctors?

The deposits write the *same row*. The doctors have nothing in common.

> Two transactions notice each other only when they touch the same thing.

So all repairs are one repair. They give the two something to bump into.

| Repair | In SQL | What they bump into | What it costs |
| --- | --- | --- | --- |
| **One statement** | `SET balance = balance + 10` | the row itself. The database reads and writes it in one step | nearly nothing |
| **A unique constraint** | `UNIQUE (flight, seat)` | the entry "flight 88, 14C". The second one gets an error | you have to catch the error |
| **Lock a row that both need** | `SELECT … FROM flight WHERE no = 88 FOR UPDATE` | the row of the flight. The second one waits | all who want this flight stand in line, for as long as your transaction takes |
| **A version number** | `… WHERE id = 7 AND version = 3` | the number, which the first one has raised ([compare-and-swap](/distributed-systems/concurrency/atomics-and-cas/)) | whoever comes second has to begin again, or ask a person |
| **Serializable** | `BEGIN ISOLATION LEVEL SERIALIZABLE` | what each of them has read. The second one is aborted | the program must be able to begin again, and everybody has to take part |

`FOR UPDATE` means: read this row, and lock it until I commit. It is the most popular of the five, and it has two traps. We ran both on PostgreSQL 16.

**You can't lock what isn't there.** `SELECT … WHERE seat = '14C' FOR UPDATE` finds no row, so it locks no row. Ben's does the same. Both go on, and both insert. The lock must be on a row that exists: the flight.

**Lock first, then look.** If you count the bookings and *then* lock the flight, you wait politely for the lock, and afterwards you decide with a number from before the wait. The lock has to be the first line. At "read committed", the next statement then sees what the other one has done. (With a snapshot, even that is not enough, because the photograph is older than the wait. There you have to *change* the common row, for example `SET sold = sold + 1`. Then the second one is aborted.)

### Step 10: Which repair?

Go through your transaction and ask:

1. **Does it decide or compute anything from what it has read?** If not, you are done.
2. **Could somebody change that before I commit?** Think of a second copy of the same transaction, half a second behind.
3. **What do the two have in common?**

| What they have in common | Repair |
| --- | --- |
| They change the **same row**, and the new value is a short sum | one statement |
| They change the **same row**, and your program works out the new value | lock that row first, or a version number |
| They change the **same row**, and a person thinks in between | a version number |
| They add a row that **isn't there yet**, and "the same" means "equal" | a unique constraint |
| They touch **different rows**, but one row stands for the rule: the flight, the shift, the customer | at "read committed": lock that row first. With a snapshot: *change* that row, for example `SET sold = sold + 1` |
| Different rows, and nothing stands for the rule | serializable, and start again |

Look at the two halves of the fifth line once more, because the wrong half gives no error. We let a student sign up for two courses at the same moment, with a limit of three and two courses already taken. At "read committed", with the student's row locked first, there were 3 courses in the end. At "repeatable read", with exactly the same lines, there were 4. With `SET courses = courses + 1` in place of the lock, there were 3 again, and one of the two was refused.

If several fit, take the one that is higher up. A unique constraint is the best friend you have. It also protects you against the program that a colleague will write next year.

### Step 11: Two words that sound alike

**Serializability** is about groups of operations, and it allows *any* order, even one that contradicts the clock. **[Linearizability](/distributed-systems/replication/consistency-models/)** is about single operations, and it follows real time. A system that offers both is **strictly serializable**: the transactions seem to run one after the other, and in an order that agrees with the clock on the wall. That is the strongest promise you will meet, and the aim of the [distributed SQL](/distributed-systems/transactions/distributed-sql/) databases.

## What people get wrong

- **"It is in a transaction, so it is safe."** The transaction protects you against a crash. Against other customers, it protects you only as far as its level goes. At the usual one, all four stories go wrong inside perfect transactions.
- **"My database is ACID, so my transactions are serializable."** ACID says that there is isolation. It does not say how much. Serializable is a setting that you choose.
- **"The names of the levels mean the same everywhere."** "Repeatable read" is a snapshot in PostgreSQL. In MySQL it is a mixture, and [the two deposits go wrong](https://jepsen.io/analyses/mysql-8.0.34). In Oracle, a level called "serializable" is a snapshot, and the doctors go home. Read what your database really prevents.
- **"That only happens in made-up cases."** Write skew is the shape of every "check something, then change something else": a doctor on call, a seat sold once, a name taken once, two accounts that together must not fall below zero.
- **"Each of my transactions has been tested."** Each one alone, yes. The mistake sits between two of them.
- **"Serializable means: in the order in which they came."** It means: as in *some* order. The order of the clock is the extra promise called strict serializability.
- **"An aborted transaction is a bug."** It is the mechanism at work. Your program starts it again, including everything that it has read.

## Try it yourself

{% include viz.html type="isolation" %}

You decide which of the two transactions takes the next step. The table of rows is between them.

1. **Lost update** at **read committed**. Press the two buttons in turn. Where does one deposit get lost?
2. The same at **snapshot isolation**. What happens to the second one now?
3. **Report during a transfer** at read committed. Can you get a sum of 100? And one of 300?
4. **Doctors on call** at snapshot isolation. Let both commit.
5. Now choose the repair **Both change one common row**, and do the same again.
6. **Seat 14C** at **serializable**. What does the database remember, although there is no row to read?

<details class="check" markdown="1">
<summary>What you should see</summary>

1. In the second commit. It writes 110, computed from the 100 that it had read before the first one was finished.
2. It is aborted. Its program would have to start again, and would then read 110.
3. For 100: let T2 read B, then T1 run to its end, then T2 read A. You can't get 300, because T2 reads B first. A report that reads A first could show it.
4. Both are off call. They wrote different rows, and nobody noticed anything.
5. The second one is aborted, although the level is still the same. The number in the row "shift" doesn't matter. It is only there to be bumped into.
6. The question "all bookings of 14C".

</details>

## Build it by hand

You will build a small database that keeps all versions, and transactions of three strengths. Then you play the four stories in *every possible order* and count how often the result is wrong. So you don't have to believe the table above. You produce it.

### Build 1: Keep every version

A dictionary overwrites. This store adds. Each key has a list of pairs, `(time of the commit, value)`, the oldest first.

```python
from collections.abc import Callable, Generator
from itertools import permutations

LEVELS = ("read committed", "snapshot", "serializable")


class Store:
    def __init__(self, rows: dict[str, int]) -> None:
        self.versions = {key: [(0, value)] for key, value in rows.items()}
        self.clock = 0  # goes up by one with each commit

    def read(self, key: str, at: int) -> int | None:
        """The newest version that was committed at or before `at`."""
        for commit, value in reversed(self.versions.get(key, [])):
            if commit <= at:
                return value
        return None  # there was no such row

    def changed(self, key: str) -> int:
        """When was this row changed for the last time?"""
        return self.versions[key][-1][0] if key in self.versions else 0
```

`clock` counts the commits, so each commit has its place in one single order. `read` goes through the versions from the newest to the oldest, and takes the first one that is old enough. This function *is* the photograph: with `at=7` you see the database of time 7, whatever has happened since. If there is no version that is old enough, there was no such row, and the answer is `None`.

Try it before you go on. Make a `store = Store({"balance": 100})`, and add a version by hand with `store.versions["balance"].append((1, 50))`. Now `store.read("balance", 0)` gives 100, `store.read("balance", 1)` gives 50, and `store.read("seat", 1)` gives `None`.

### Build 2: A transaction

```python
class Transaction:
    def __init__(self, store: Store, level: str) -> None:
        self.store, self.level = store, level
        self.start = store.clock  # my photograph is from this moment
        self.writes: dict[str, int] = {}  # nobody else sees these yet
        self.seen: set[str] = set()  # the rows that I have read
        self.asked: set[str] = set()  # and the questions that I have asked
        self.answer: int | None = None  # what I tell the customer

    def read(self, key: str) -> int | None:
        self.seen.add(key)
        if key in self.writes:
            return self.writes[key]
        newest = self.level == "read committed"
        return self.store.read(key, self.store.clock if newest else self.start)

    def find(self, prefix: str) -> list[str]:
        """The keys of all rows that begin like this."""
        self.asked.add(prefix)
        keys = sorted({*self.store.versions, *self.writes})
        return [key for key in keys if key.startswith(prefix) and self.read(key)]

    def write(self, key: str, value: int) -> None:
        self.writes[key] = value
```

When it begins, it notes the time. That is all there is to taking a photograph. No row is copied.

Its own writes go into a private dictionary, where nobody else can see them. And it keeps a list of the rows that it has read and of the questions that it has asked. We need them soon.

For reading, the line with `newest` is the whole difference between "read committed" and a snapshot. Do I look at the database as it is *now*, or as it was when I began?

### Build 3: The commit

```python
    def commit(self) -> bool:
        check: set[str] = set()
        if self.level != "read committed":
            check |= set(self.writes)
        if self.level == "serializable":
            check |= self.seen
            check |= {key for key in self.store.versions if key.startswith(tuple(self.asked))}
        if any(self.store.changed(key) > self.start for key in check):
            return False  # changed after my photograph
        self.store.clock += 1
        for key, value in self.writes.items():
            self.store.versions.setdefault(key, []).append((self.store.clock, value))
        return True
```

Read it as three levels.

- **Read committed** checks nothing.
- **Snapshot** checks the rows that I am about to *write*. If one of them has a version that is newer than my photograph, somebody was faster, and I have to start again.
- **Serializable** checks in addition what I have *read*, and all rows that belong to the answer of a question I *asked*. That includes rows that did not exist when I asked. (`startswith` takes a tuple of several beginnings and says yes if one of them fits. With an empty tuple, nothing fits.)

If nothing has changed, the clock ticks once, and all my writes get the same time. That is why others see all of them or none.

Before you go on, look at it. Two deposits of 10 at the same time, at each of the three levels:

```python
# Try what you have so far.
for level in LEVELS:
    store = Store({"balance": 100})
    a, b = Transaction(store, level), Transaction(store, level)
    for t in (a, b):
        t.write("balance", t.read("balance") + 10)
    print(f"{level:15}", a.commit(), b.commit(), store.read("balance", store.clock))
```

```text
read committed  True True 110
snapshot        True False 110
serializable    True False 110
```

At "read committed", both are told that all is well, and ten are gone. At the other two, the second one hears no. Its ten are missing as well, but now it *knows*, and can begin again.

### Build 4: Four stories

Each story is a function with a `yield` where another transaction may come in between, as you know it from the [concurrency pages](/distributed-systems/concurrency/threads-and-races/).

```python
Body = Callable[[Transaction], Generator]


def deposit(t: Transaction) -> Generator:
    balance = t.read("balance")
    yield
    t.write("balance", balance + 10)
    yield


def transfer(t: Transaction) -> Generator:
    a, b = t.read("A"), t.read("B")
    yield
    t.write("A", a - 100)
    t.write("B", b + 100)
    yield


def report(t: Transaction) -> Generator:
    b = t.read("B")
    yield
    t.answer = b + t.read("A")
    yield


def off_call(me: str) -> Body:
    def body(t: Transaction) -> Generator:
        on_call = t.read("alice") + t.read("bob")
        yield
        if on_call >= 2:  # somebody must stay on call
            t.write(me, 0)
        yield
    return body


def book(me: str) -> Body:
    def body(t: Transaction) -> Generator:
        taken = t.find("14C/")
        yield
        if not taken:
            t.write(f"14C/{me}", 1)
        yield
    return body
```

Go through them once and look only at the last write. `deposit` writes the row that it has read. `off_call` writes one of the two rows that it has read. `book` writes a row that it could not read, because there was none.

### Build 5: Play it in any order

```python
def play(rows: dict[str, int], bodies: list[Body], order: tuple[int, ...], level: str) -> tuple:
    """Two transactions take their steps in this order. What comes out?"""
    store, running, answers = Store(rows), {}, {}
    for i in order:
        if i not in running:
            t = Transaction(store, level)
            running[i] = t, bodies[i](t)
        t, steps = running[i]
        if next(steps, "end") == "end":
            while not t.commit():  # refused: start again from the first line
                t = Transaction(store, level)
                for _ in bodies[i](t):
                    pass
            answers[i] = t.answer
    return {key: v[-1][1] for key, v in sorted(store.versions.items())}, sorted(answers.items())
```

`order` is something like `(0, 1, 1, 0, 0, 1)` and says whose turn it is. When a story has no steps left, it commits. If that is refused, the story starts again with a new photograph. This is exactly what your program has to do at work. The result is what is in the database at the end, and what the report has answered.

### Build 6: Try all of them

```python
STORIES = {
    "a report during a transfer": ({"A": 100, "B": 100}, [transfer, report]),
    "two deposits of 10": ({"balance": 100}, [deposit, deposit]),
    "two doctors": ({"alice": 1, "bob": 1}, [off_call("alice"), off_call("bob")]),
    "two people, one seat": ({}, [book("ann"), book("ben")]),
}
```

```python
print(f"{'wrong results':28}", *[f"{level:>16}" for level in LEVELS])
orders = sorted(set(permutations((0, 0, 0, 1, 1, 1))))
for name, (rows, bodies) in STORIES.items():
    right = [play(rows, bodies, order, "snapshot") for order in (orders[0], orders[-1])]
    line = []
    for level in LEVELS:
        wrong = sum(play(rows, bodies, order, level) not in right for order in orders)
        line.append(f"{wrong} of {len(orders)}")
    print(f"{name:28}", *[f"{x:>16}" for x in line])
```

There are 20 ways to mix three steps with three steps. The first and the last of them, in sorted order, are "one after the other". Whatever they produce is right by definition. Every other result is wrong. So the program needs no idea of doctors or seats. It uses the definition of *serializable* and nothing else.

### Check it

- The last column must be zero everywhere, and the second one zero in the first two lines.
- Break it on purpose: take `check |= self.seen` out. The doctors go wrong again, 18 of 20. The seat stays right, because that one hangs on the question.
- Now put it back, and take out the line with `self.asked`. The doctors are right, and the seat is sold twice in 18 of 20 orders. Many home-made "optimistic locks" have exactly this hole.
- Break it once more: let `read` always use `self.store.clock`, so that nobody has a photograph. The report is wrong again in 3 of 20 orders at "snapshot". At "serializable" it stays right. Why? (It sees the wrong sum, but it is refused at the commit, because A has changed.)

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **Pull the plug.** Write the transfer of Step 2 with a list of rows and a journal, and let the power fail after every single write. What is the sum of the two accounts after each restart? (Without a journal: 200, 100, 200. With it: 200, six times)
2. **Something to bump into.** Repair the doctors and the seat without changing the level. Let both transactions change one common row. (With a snapshot: 0 of 20 wrong)
3. **The price.** Count how often a transaction has to start again, for each story and level. (Deposits: 0, 18, 18. Doctors and seat: 0, 0, 18. The report: 0, 0, 9)
4. **Let the reader through.** The report changes nothing. Does it need the check at all? Change `commit`, and see whether the result is still right. (0 wrong, and nobody is sent back)
5. **Less careful, and still right.** Hard. One transaction copies x to y, and another sets x. Our check refuses 9 times in 20 orders, although no order is wrong. PostgreSQL's rule, from the second paper below, refuses only a transaction that would have to be *before* one and *after* another. "Before" is not about the clock here. If T has read something that another one has written since T's photograph, T has to count as the earlier of the two, because it saw the old value. Build it. Be careful: with two transactions you can't see every mistake. So try three as well: P reads x. O sets x and commits. R reads x and y. P sets y and commits. R sets z. (Copying: 9 refused becomes 0. Doctors and seat: 18, as before. Of the three, R must be refused)
6. **Sweeping up.** Old versions have to go some day. Which ones can nobody see any more? Do 1,000 deposits, once alone and once while a long transaction is open. (1 version is left. With the open transaction: 1,001. After it ends: 1)

<details class="check" markdown="1">
<summary>Hints for exercises 1 and 5</summary>

- **1:** A `Disk` that counts its writes and raises an exception when it has none left. What you have written before that stays. Then a function `restart(disk)` that looks for "done".
- **5:** Keep a list of all transactions that have committed. When T commits, look at those that committed after T's photograph. If T has read something that they have written, T comes *before* them. If they have read what T is going to write, they come *before* T. Whoever has both is in the middle.

</details>

<details class="check" markdown="1">
<summary>Solution 1: pull the plug</summary>

```python
class PowerCut(Exception):
    pass


class Disk:
    """What is on it survives. After `lives` writes, the power fails."""

    def __init__(self, lives: float) -> None:
        self.rows, self.journal, self.lives = {"A": 100, "B": 100}, [], lives

    def one_write(self) -> None:
        if self.lives == 0:
            raise PowerCut
        self.lives -= 1


def careless(disk: Disk, changes: dict[str, int]) -> None:
    for name, value in changes.items():
        disk.one_write()
        disk.rows[name] = value


def with_journal(disk: Disk, changes: dict[str, int]) -> None:
    for change in changes.items():
        disk.one_write()
        disk.journal.append(change)
    disk.one_write()
    disk.journal.append("done")
    careless(disk, changes)


def restart(disk: Disk) -> int:
    if "done" in disk.journal:
        for name, value in disk.journal[:-1]:
            disk.rows[name] = value
    disk.journal.clear()
    return disk.rows["A"] + disk.rows["B"]


if __name__ == "__main__":
    for way, writes in ((careless, 2), (with_journal, 5)):
        sums, balances = [], []
        for lives in range(writes + 1):
            disk = Disk(lives)
            try:
                way(disk, {"A": 0, "B": 200})
            except PowerCut:
                pass
            sums.append(restart(disk))
            balances.append(disk.rows["A"])
        print(f"{way.__name__:13} A + B: {sums}   A alone: {balances}")
```

```text
careless      A + B: [200, 100, 200]   A alone: [100, 0, 0]
with_journal  A + B: [200, 200, 200, 200, 200, 200]   A alone: [100, 100, 100, 0, 0, 0]
```

The second list tells the story. In the first three crashes, the transfer has never happened. From the moment when "done" is written, it has happened, even if no row has been touched yet. (The journal may be emptied only after all rows are safe on the disk. Real databases call this moment a *checkpoint*.)

</details>

<details class="check" markdown="1">
<summary>Solution 2: something to bump into</summary>

```python
# Goes below the program from "In code".
def also_change(key: str, body: Body) -> Body:
    """The same story, but it changes one common row first."""
    def both(t: Transaction) -> Generator:
        t.write(key, (t.read(key) or 0) + 1)
        yield from body(t)
    return both


if __name__ == "__main__":
    orders = sorted(set(permutations((0, 0, 0, 1, 1, 1))))
    common = {"two doctors": "shift", "two people, one seat": "flight 88"}
    for name, key in common.items():
        rows, bodies = STORIES[name]
        bodies = [also_change(key, body) for body in bodies]
        for level in LEVELS:
            results = [play(rows, bodies, order, level) for order in orders]
            right = results[0], results[-1]
            wrong = sum(result not in right for result in results)
            print(f"{name:21} {level:15} {wrong} of {len(orders)} wrong")
```

```text
two doctors           read committed  18 of 20 wrong
two doctors           snapshot        0 of 20 wrong
two doctors           serializable    0 of 20 wrong
two people, one seat  read committed  18 of 20 wrong
two people, one seat  snapshot        0 of 20 wrong
two people, one seat  serializable    0 of 20 wrong
```

With the snapshot, the repair works. The level is the same, and the two doctors have not changed. They only have a door now through which one can go at a time. At "read committed" it does not help in our program, because our transactions never wait for each other. In a real database, the second one would have to wait at the common row, and afterwards it would count again.

</details>

<details class="check" markdown="1">
<summary>Solution 3: the price</summary>

```python
# Goes below the program from "In code".
class Counting(Transaction):
    refused = 0

    def commit(self) -> bool:
        if super().commit():
            return True
        Counting.refused += 1
        return False


if __name__ == "__main__":
    Transaction = Counting  # play uses this one from now on
    orders = sorted(set(permutations((0, 0, 0, 1, 1, 1))))
    print(f"{'started again':28}", *[f"{level:>16}" for level in LEVELS])
    for name, (rows, bodies) in STORIES.items():
        line = []
        for level in LEVELS:
            Counting.refused = 0
            for order in orders:
                play(rows, bodies, order, level)
            line.append(Counting.refused)
        print(f"{name:28}", *[f"{x:>16}" for x in line])
```

```text
started again                  read committed         snapshot     serializable
a report during a transfer                  0                0                9
two deposits of 10                          0               18               18
two doctors                                 0                0               18
two people, one seat                        0                0               18
```

In each line, the wrong results have turned into new starts. That is what the levels trade. Only the first line looks odd: with a photograph the report was right and never had to start again. Now it is sent back nine times for nothing.

</details>

<details class="check" markdown="1">
<summary>Solution 4: let the reader through</summary>

```python
# Goes below the program from "In code".
class Kinder(Transaction):
    def commit(self) -> bool:
        if self.level == "serializable" and not self.writes:
            return True  # I only looked
        return super().commit()


if __name__ == "__main__":
    orders = sorted(set(permutations((0, 0, 0, 1, 1, 1))))
    rows, bodies = STORIES["a report during a transfer"]
    Transaction = Kinder  # play uses this one from now on
    results = [play(rows, bodies, order, "serializable") for order in orders]
    right = results[0], results[-1]
    print("wrong:", sum(result not in right for result in results), "of 20")
```

```text
wrong: 0 of 20
```

A transaction that changes nothing can be placed at the moment of its photograph. All that was committed before it came earlier, and all the rest came later. So its result fits into the line. (That is true here because our check is so strict with everybody else. In PostgreSQL's more generous SSI, even a reader can be part of a conflict.)

</details>

<details class="check" markdown="1">
<summary>Solution 5: less careful, and still right</summary>

```python
# Goes below the program from "In code".
class Cahill(Transaction):
    """Refuses whoever stands in the middle: before one, and after another."""
    done: list["Cahill"] = []

    def has_read(self, other: "Cahill") -> bool:
        """Did I read something that the other one has written?"""
        questions = tuple(self.asked)
        return any(row in self.seen or row.startswith(questions) for row in other.writes)

    def commit(self) -> bool:
        if any(self.store.changed(key) > self.start for key in self.writes):
            return False
        same_time = [t for t in Cahill.done if t.store is self.store and t.end > self.start]
        self.later = [t for t in same_time if self.has_read(t)]  # I come before these
        self.earlier = [t for t in same_time if t.has_read(self)]  # and after these
        if self.later and self.earlier:
            return False  # I am in the middle
        if any(t.later for t in self.later) or any(t.earlier for t in self.earlier):
            return False  # I would put one of them in the middle
        for t in self.later:
            t.earlier.append(self)
        for t in self.earlier:
            t.later.append(self)
        self.level = "snapshot"  # the rest is as before
        super().commit()
        self.end = self.store.clock
        Cahill.done.append(self)
        return True


def copy(t: Transaction) -> Generator:
    x = t.read("x")
    yield
    t.write("y", x)
    yield


def change(t: Transaction) -> Generator:
    yield
    t.write("x", 5)
    yield


def measure(kind: type, name: str) -> str:
    """Plays a story in all orders and counts."""
    global Transaction
    refused = 0

    class Counting(kind):
        def commit(self) -> bool:
            nonlocal refused
            ok = super().commit()
            refused += not ok
            return ok

    Transaction = Counting  # play uses this one
    orders = sorted(set(permutations((0, 0, 0, 1, 1, 1))))
    results = [play(*STORIES[name], order, "serializable") for order in orders]
    wrong = sum(result not in (results[0], results[-1]) for result in results)
    return f"{refused:>2} refused, {wrong} wrong"


if __name__ == "__main__":
    ours = Transaction
    STORIES["one copies x, one sets x"] = ({"x": 1, "y": 0}, [copy, change])
    print(f"{'':28} {'our check':21}Cahill")
    for name in STORIES:
        print(f"{name:28} {measure(ours, name)}   {measure(Cahill, name)}")

    store = Store({"x": 1, "y": 0, "z": 0})  # and now the three
    p, o = Cahill(store, "serializable"), Cahill(store, "serializable")
    p.read("x")
    o.write("x", 5)
    said = {"O": o.commit()}
    r = Cahill(store, "serializable")
    r.read("x"), r.read("y")
    p.write("y", 7)
    said["P"] = p.commit()
    r.write("z", 9)
    said["R"] = r.commit()
    print("the three:", said)
```

```text
                             our check            Cahill
a report during a transfer    9 refused, 0 wrong    0 refused, 0 wrong
two deposits of 10           18 refused, 0 wrong   18 refused, 0 wrong
two doctors                  18 refused, 0 wrong   18 refused, 0 wrong
two people, one seat         18 refused, 0 wrong   18 refused, 0 wrong
one copies x, one sets x      9 refused, 0 wrong    0 refused, 0 wrong
the three: {'O': True, 'P': True, 'R': False}
```

A copy that has read x *before* the change can simply be placed before the change, whoever commits first. That is no reason to refuse anybody. It gets dangerous only when a transaction has to be before one and after another, because then there may be a circle, as with the doctors: Alice before Bob before Alice.

Why does `commit` need the second `if`? Take the three from the exercise, which the last line of the program plays. Take the second `if` out and run it again: R gets True as well, all three are accepted, and none of the five stories above notices. P has read the old x, so P comes *before* O. R has read the new x, so R comes *after* O. And R has read the old y, so R comes before P. That is a circle: P, O, R, P. When P commits, it only looks as if it came before O, and that is allowed. When R commits, it only seems to come before P. Neither of them stands in the middle *at its own commit*. But if R commits, it puts P in the middle, and P is through already. So whoever comes last has to look at the others as well, and is refused. This is PostgreSQL's rule. It still refuses some transactions without need, because being in the middle does not always mean a circle.

</details>

<details class="check" markdown="1">
<summary>Solution 6: sweeping up</summary>

```python
# Goes below the program from "In code".
def sweep(store: Store, running: list[Transaction]) -> None:
    """Keeps, for each key, what somebody can still see."""
    oldest = min([t.start for t in running], default=store.clock)
    for key, versions in store.versions.items():
        too_old = sum(commit <= oldest for commit, _ in versions) - 1
        store.versions[key] = versions[max(too_old, 0):]


def thousand_deposits(store: Store, running: list[Transaction]) -> int:
    for _ in range(1000):
        t = Transaction(store, "snapshot")
        for _ in deposit(t):
            pass
        t.commit()
        sweep(store, running)
    return len(store.versions["balance"])


if __name__ == "__main__":
    store = Store({"balance": 100})
    print("nobody else is there:     ", thousand_deposits(store, []))
    report = Transaction(store, "snapshot")
    print("a report is still running:", thousand_deposits(store, [report]))
    sweep(store, [])
    print("it has finished:          ", len(store.versions["balance"]))
```

```text
nobody else is there:      1
a report is still running: 1001
it has finished:           1
```

One forgotten transaction is enough to stop the sweeping, for *all* rows of the database, because it might still ask for any of them. In PostgreSQL the sweeper is called `VACUUM`. When a table grows and grows, look for a connection that has been "idle in transaction" since yesterday.

</details>

## In code

The store, the transaction and the four stories, played in all orders.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
begin:   start = current commit counter

read(key):
    remember key in my read set
    return the newest version of key with commit time <= start

write(key, value):
    keep it in my private write set

commit:
    check = nothing                    (read committed)
            my write set               (snapshot)
            my write set, my read set, and all rows that
              belong to my questions   (serializable)
    does any key in check have a version newer than start?
        abort: the program starts again from the first line
    commit counter += 1
    add my writes as new versions stamped with the counter
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections.abc import Callable, Generator
from itertools import permutations

LEVELS = ("read committed", "snapshot", "serializable")


class Store:
    def __init__(self, rows: dict[str, int]) -> None:
        self.versions = {key: [(0, value)] for key, value in rows.items()}
        self.clock = 0  # goes up by one with each commit

    def read(self, key: str, at: int) -> int | None:
        """The newest version that was committed at or before `at`."""
        for commit, value in reversed(self.versions.get(key, [])):
            if commit <= at:
                return value
        return None  # there was no such row

    def changed(self, key: str) -> int:
        """When was this row changed for the last time?"""
        return self.versions[key][-1][0] if key in self.versions else 0


class Transaction:
    def __init__(self, store: Store, level: str) -> None:
        self.store, self.level = store, level
        self.start = store.clock  # my photograph is from this moment
        self.writes: dict[str, int] = {}  # nobody else sees these yet
        self.seen: set[str] = set()  # the rows that I have read
        self.asked: set[str] = set()  # and the questions that I have asked
        self.answer: int | None = None  # what I tell the customer

    def read(self, key: str) -> int | None:
        self.seen.add(key)
        if key in self.writes:
            return self.writes[key]
        newest = self.level == "read committed"
        return self.store.read(key, self.store.clock if newest else self.start)

    def find(self, prefix: str) -> list[str]:
        """The keys of all rows that begin like this."""
        self.asked.add(prefix)
        keys = sorted({*self.store.versions, *self.writes})
        return [key for key in keys if key.startswith(prefix) and self.read(key)]

    def write(self, key: str, value: int) -> None:
        self.writes[key] = value

    def commit(self) -> bool:
        check: set[str] = set()
        if self.level != "read committed":
            check |= set(self.writes)
        if self.level == "serializable":
            check |= self.seen
            check |= {key for key in self.store.versions if key.startswith(tuple(self.asked))}
        if any(self.store.changed(key) > self.start for key in check):
            return False  # changed after my photograph
        self.store.clock += 1
        for key, value in self.writes.items():
            self.store.versions.setdefault(key, []).append((self.store.clock, value))
        return True


Body = Callable[[Transaction], Generator]


def deposit(t: Transaction) -> Generator:
    balance = t.read("balance")
    yield
    t.write("balance", balance + 10)
    yield


def transfer(t: Transaction) -> Generator:
    a, b = t.read("A"), t.read("B")
    yield
    t.write("A", a - 100)
    t.write("B", b + 100)
    yield


def report(t: Transaction) -> Generator:
    b = t.read("B")
    yield
    t.answer = b + t.read("A")
    yield


def off_call(me: str) -> Body:
    def body(t: Transaction) -> Generator:
        on_call = t.read("alice") + t.read("bob")
        yield
        if on_call >= 2:  # somebody must stay on call
            t.write(me, 0)
        yield
    return body


def book(me: str) -> Body:
    def body(t: Transaction) -> Generator:
        taken = t.find("14C/")
        yield
        if not taken:
            t.write(f"14C/{me}", 1)
        yield
    return body


def play(rows: dict[str, int], bodies: list[Body], order: tuple[int, ...], level: str) -> tuple:
    """Two transactions take their steps in this order. What comes out?"""
    store, running, answers = Store(rows), {}, {}
    for i in order:
        if i not in running:
            t = Transaction(store, level)
            running[i] = t, bodies[i](t)
        t, steps = running[i]
        if next(steps, "end") == "end":
            while not t.commit():  # refused: start again from the first line
                t = Transaction(store, level)
                for _ in bodies[i](t):
                    pass
            answers[i] = t.answer
    return {key: v[-1][1] for key, v in sorted(store.versions.items())}, sorted(answers.items())


STORIES = {
    "a report during a transfer": ({"A": 100, "B": 100}, [transfer, report]),
    "two deposits of 10": ({"balance": 100}, [deposit, deposit]),
    "two doctors": ({"alice": 1, "bob": 1}, [off_call("alice"), off_call("bob")]),
    "two people, one seat": ({}, [book("ann"), book("ben")]),
}

if __name__ == "__main__":
    print(f"{'wrong results':28}", *[f"{level:>16}" for level in LEVELS])
    orders = sorted(set(permutations((0, 0, 0, 1, 1, 1))))
    for name, (rows, bodies) in STORIES.items():
        right = [play(rows, bodies, order, "snapshot") for order in (orders[0], orders[-1])]
        line = []
        for level in LEVELS:
            wrong = sum(play(rows, bodies, order, level) not in right for order in orders)
            line.append(f"{wrong} of {len(orders)}")
        print(f"{name:28}", *[f"{x:>16}" for x in line])
```

</div>
</div>

Output:

```text
wrong results                  read committed         snapshot     serializable
a report during a transfer            3 of 20          0 of 20          0 of 20
two deposits of 10                   18 of 20          0 of 20          0 of 20
two doctors                          18 of 20         18 of 20          0 of 20
two people, one seat                 18 of 20         18 of 20          0 of 20
```

Read the table from left to right. Each level repairs something that the one before it lets through. What that costs is the question of exercise 3.

## At work: one seat, twenty customers

Now with a real database and real threads. SQLite comes with Python. Twenty customers, each with a connection of their own, want seat 14C at the same moment. There are four ways to write the function that sells it.

```python
# This one stands alone.
import os
import random
import sqlite3
import tempfile
import threading
import time

FOLDER = tempfile.mkdtemp()


def seat_is_free(db: sqlite3.Connection) -> bool:
    [(sold,)] = db.execute("SELECT count(*) FROM ticket WHERE seat = '14C'")
    time.sleep(0.01)  # the program does this and that
    return sold == 0


def sell(db: sqlite3.Connection, who: str) -> None:
    db.execute("INSERT INTO ticket VALUES ('14C', ?)", (who,))


def look_then_insert(db: sqlite3.Connection, who: str) -> None:
    with db:  # looks like a transaction around both lines
        if seat_is_free(db):
            sell(db, who)


def just_insert(db: sqlite3.Connection, who: str) -> None:
    try:
        with db:
            sell(db, who)
    except sqlite3.IntegrityError:  # UNIQUE says: the seat is taken
        pass


def lock_then_look(db: sqlite3.Connection, who: str) -> None:
    db.execute("BEGIN IMMEDIATE")  # wait here until nobody else writes
    if seat_is_free(db):
        sell(db, who)
    db.execute("COMMIT")


def start_again(db: sqlite3.Connection, who: str) -> None:
    for attempt in range(10):
        try:
            db.execute("BEGIN")
            if seat_is_free(db):
                sell(db, who)  # refused if anybody has written since the look
            db.execute("COMMIT")
            return
        except sqlite3.OperationalError:
            db.execute("ROLLBACK")
            time.sleep(random.uniform(0, 0.02))
    raise RuntimeError("refused ten times")


def rush(way, table: str, customers: int = 20) -> int:
    """20 customers, each with a connection of their own, want the same seat."""
    path = os.path.join(FOLDER, f"{way.__name__}.db")
    with sqlite3.connect(path) as db:
        db.execute("PRAGMA journal_mode = WAL")  # readers don't wait for a writer
        db.execute(table)

    def customer(n: int) -> None:
        db = sqlite3.connect(path, timeout=30)
        way(db, f"customer {n}")
        db.close()

    crowd = [threading.Thread(target=customer, args=(n,)) for n in range(customers)]
    for thread in crowd:
        thread.start()
    for thread in crowd:
        thread.join()
    return sqlite3.connect(path).execute("SELECT count(*) FROM ticket").fetchone()[0]


if __name__ == "__main__":
    plain = "CREATE TABLE ticket (seat TEXT, who TEXT)"
    unique = "CREATE TABLE ticket (seat TEXT UNIQUE, who TEXT)"
    for way in (look_then_insert, just_insert, lock_then_look, start_again):
        table = unique if way is just_insert else plain
        print(f"{way.__name__:17} sells 14C more than once: {rush(way, table) > 1}")
```

```text
look_then_insert  sells 14C more than once: True
just_insert       sells 14C more than once: False
lock_then_look    sells 14C more than once: False
start_again       sells 14C more than once: False
```

**`look_then_insert`** is what most people write, and it sells the seat twenty times. Look at `with db:`. It seems to put both lines into one transaction, and it doesn't. Python's `sqlite3` begins the transaction only at the first `INSERT` or `UPDATE`, and the look is still outside. In PostgreSQL both lines would be inside, and the seat would still be sold twenty times, because of the level.

**`just_insert`** doesn't look at all. It tries, and the database says no. It is the shortest of the four and the best.

**`lock_then_look`** begins with `BEGIN IMMEDIATE`. In SQLite, that locks the whole database for all other writers. Then it looks. While one customer is in there, nineteen wait at the door.

**`start_again`** takes a photograph and hopes for the best. If somebody has written in the meantime, SQLite refuses the `INSERT`, and the function starts again from `BEGIN`. The new look finds the seat taken. (Inside of a `BEGIN`, SQLite is always serializable. It makes it easy for itself: only one transaction can write at a time.)

### The same in PostgreSQL

There, the function that starts again looks like this, with the library `psycopg`. It is worth having in every project.

```python
import random
import time

import psycopg
from psycopg.errors import DeadlockDetected, SerializationFailure


def in_transaction(db: psycopg.Connection, work, tries: int = 5):
    """Runs work(db) in one transaction. Refused? Then again, from the first line."""
    for attempt in range(tries):
        try:
            with db.transaction():
                return work(db)
        except (SerializationFailure, DeadlockDetected):
            time.sleep(random.uniform(0, 0.01 * 2**attempt))
    raise RuntimeError(f"refused {tries} times")


def go_off_call(db: psycopg.Connection) -> None:
    question = "SELECT count(*) FROM doctor WHERE on_call"
    if db.execute(question).fetchone()[0] >= 2:
        db.execute("UPDATE doctor SET on_call = false WHERE name = 'alice'")


db = psycopg.connect("dbname=hospital", autocommit=True)
db.isolation_level = psycopg.IsolationLevel.SERIALIZABLE
in_transaction(db, go_off_call)
```

`autocommit=True` sounds like the opposite of a transaction. It only means that the library doesn't write a `BEGIN` behind your back. The one that counts is written by `db.transaction()`, and you can see where it begins and ends.

We let two doctors go off call 200 times, each time at the same moment. At `REPEATABLE_READ`, nobody was on call afterwards, 200 times out of 200. At `SERIALIZABLE`, never. One of the two was refused each time, started again, and was told to stay.

Three things to remember about it:

- **`work` may run several times.** So it must not send a mail or call a payment service. (For that there is the [outbox](/distributed-systems/transactions/sagas/). What happens without it is [below](#this-function-may-run-twice-or-be-undone-what-has-it-already-said-to-the-outside).)
- **Everybody has to take part.** If one of the two runs at a weaker level, PostgreSQL does not notice the conflict, and both go home.
- **Don't catch the error further down.** After it, the whole transaction is lost. Only a new `BEGIN` helps.

### What your database does if you say nothing

| Database | Usual level | The two deposits | The two doctors |
| --- | --- | --- | --- |
| PostgreSQL, Oracle, SQL Server | read committed | wrong | wrong |
| MySQL | repeatable read | wrong | wrong |
| SQLite | serializable, but only after a `BEGIN` of your own | aborted, start again | aborted, start again |
| CockroachDB, Spanner | serializable or stricter | aborted, start again | aborted, start again |

You can test your own in five minutes, and you should. Open two windows with the command line of your database. In one of them, prepare the hospital:

```sql
CREATE TABLE doctor (name text, on_call boolean);
INSERT INTO doctor VALUES ('alice', true), ('bob', true);
```

Then type these four lines, line by line and in turn, once here, once there. In the second window, write `'bob'`.

```sql
BEGIN ISOLATION LEVEL REPEATABLE READ;
SELECT count(*) FROM doctor WHERE on_call;
UPDATE doctor SET on_call = false WHERE name = 'alice';
COMMIT;
```

In PostgreSQL, nobody is on call afterwards. Begin again with `SERIALIZABLE` in the first line, and the second `COMMIT` is refused: "could not serialize access". (In MySQL, set the level first, with `SET SESSION TRANSACTION ISOLATION LEVEL …`, and then write `BEGIN;` alone.)

And if you don't write SQL yourself, the repairs are there under other names:

| Repair | Django | SQLAlchemy |
| --- | --- | --- |
| One statement | `F("likes") + 1` | `update(Post).values(likes=Post.likes + 1)` |
| Lock the row | `.select_for_update()` | `.with_for_update()` |
| Version number | a filter on the version | `version_id_col` |
| Unique constraint | `UniqueConstraint` | `UniqueConstraint` |

The dangerous line looks harmless: `post.likes += 1`, and then `post.save()`. It is a read, a sum in Python, and a write.

### Practice: which repair?

{% include drill.html id="ds-iso-likes" %}

{% include drill.html id="ds-iso-room" %}

{% include drill.html id="ds-iso-article" %}

{% include drill.html id="ds-iso-report" %}

{% include drill.html id="ds-iso-flaw" %}

## Pitfalls at work

The steps above make a transaction right when others run beside it. This section is about its two edges: what it does outside the database, and how long it stays open. Each heading is a question that somebody with experience asks of any function that opens a transaction. Ask it of your own first. Then read what it finds.

### This function may run twice, or be undone. What has it already said to the outside?

**It shows itself like this.** A concert opens its sale at ten. At one minute past, nineteen people write to support with the same mail in their hands: "Seat 14C is yours." The database has one ticket for 14C, as it should. Every test of the booking function passes.

The function is the good one from [above](#at-work-one-seat-twenty-customers): it looks, sells, and starts again when the database refuses. Somebody added one line to it.

```python
# This one stands alone.
import os
import random
import sqlite3
import tempfile
import threading
import time

FOLDER = tempfile.mkdtemp()
TABLES = """
PRAGMA journal_mode = WAL;
CREATE TABLE ticket (seat TEXT, who TEXT);
CREATE TABLE outbox (mail TEXT);
"""


def book(db: sqlite3.Connection, who: str, sent: list, inside: bool) -> None:
    """Looks, sells, and starts again if the database refuses."""
    mail = f"{who}: seat 14C is yours"
    for attempt in range(10):
        try:
            db.execute("BEGIN")
            [(sold,)] = db.execute("SELECT count(*) FROM ticket")
            time.sleep(0.01)  # the program does this and that
            if sold == 0:
                if inside:
                    sent.append(mail)  # it leaves now, and can't come back
                else:
                    db.execute("INSERT INTO outbox VALUES (?)", [mail])
                db.execute("INSERT INTO ticket VALUES ('14C', ?)", [who])
            db.execute("COMMIT")
            return
        except sqlite3.OperationalError:  # refused: somebody wrote in between
            db.execute("ROLLBACK")
            time.sleep(random.uniform(0, 0.02))


def rush(inside: bool) -> str:
    path = os.path.join(FOLDER, f"{inside}.db")
    sqlite3.connect(path).executescript(TABLES)
    sent: list[str] = []

    def customer(n: int) -> None:
        db = sqlite3.connect(path, timeout=30, isolation_level=None)
        book(db, f"customer {n}", sent, inside)
        db.close()

    crowd = [threading.Thread(target=customer, args=[n]) for n in range(20)]
    for thread in crowd:
        thread.start()
    for thread in crowd:
        thread.join()
    db = sqlite3.connect(path)
    sent += [mail for (mail,) in db.execute("SELECT mail FROM outbox")]
    [(tickets,)] = db.execute("SELECT count(*) FROM ticket")
    return f"{tickets} ticket, {len(sent)} mails 'seat 14C is yours'"


if __name__ == "__main__":
    print("sent inside the transaction:", rush(inside=True))
    print("a row in the transaction:   ", rush(inside=False))
```

```text
sent inside the transaction: 1 ticket, 20 mails 'seat 14C is yours'
a row in the transaction:    1 ticket, 1 mails 'seat 14C is yours'
```

The database did everything right. Twenty customers looked at the same moment and saw a free seat. Nineteen were refused at the `INSERT` and undone. But a `ROLLBACK` takes back rows. It doesn't take back a mail, a charge, a text message, or a call to another service. Whatever a transaction says to the outside before its `COMMIT` is said, also when the transaction never happens. And a function that starts again says it again.

In the second line the mail is a *row*, written in the same transaction as the ticket. Nineteen rows were undone with their tickets. One stayed, and a small program sends what it finds in that table. This is the **outbox**, and the page about [sagas](/distributed-systems/transactions/sagas/) builds it.

**What to do.** Inside a transaction, talk only to the database. Everything else comes after the `COMMIT`, driven by a row that the transaction wrote. If a call must come *before* the decision, such as asking the payment company, then split the work: reserve in a first transaction, call with a key, finish in a second one. Then go through the function and mark every line that leaves the database. Logs and counters count too: nineteen lines "booking confirmed" in a log will mislead whoever reads it at night.

**The question:** "if this transaction is undone after this line, who has already heard of it?"

### For how long does this transaction hold what others need?

**It shows itself like this.** Every night at three, the shop stands still for a few minutes. Customers in other time zones see a turning wheel, and some give up. The database is not busy: one job is running, and it raises prices.

A transaction is all or nothing, and to keep that promise it holds on to things until its end: locks on the rows that it has written, and [old versions](#step-5-snapshot-isolation-work-from-a-photograph) that it may still want to read. For a transaction of 20 milliseconds, nobody notices. Here is one of two seconds.

```python
# This one stands alone.
import os
import sqlite3
import tempfile
import threading
import time

ROWS = 2000
RAISE = "UPDATE item SET cents = cents * 1.01 WHERE id = ?"


def tidy_up(path: str, batch: int, dies_at: int = 0) -> None:
    """Raises every price by 1%, `batch` rows in each transaction."""
    db = sqlite3.connect(path, timeout=30, isolation_level=None)
    for first in range(0, ROWS, batch):
        db.execute("BEGIN IMMEDIATE")
        for row in range(first, min(first + batch, ROWS)):
            if row == dies_at - 1:
                return  # the machine is gone, with the transaction still open
            db.execute(RAISE, [row])
            time.sleep(0.001)  # the job does this and that
        db.execute("COMMIT")
        time.sleep(0.005)  # let the others in


def shop(path: str, waits: list[float], stop: threading.Event) -> None:
    """A customer buys something every 20 ms. How long does each one wait?"""
    db = sqlite3.connect(path, timeout=0, isolation_level=None)
    while not stop.is_set():
        start = time.perf_counter()
        while True:
            try:
                db.execute("INSERT INTO sale VALUES (1)")
                break
            except sqlite3.OperationalError:  # locked: somebody else writes
                time.sleep(0.001)
        waits.append(time.perf_counter() - start)
        time.sleep(0.02)


def one_night(batch: int) -> str:
    path = os.path.join(tempfile.mkdtemp(), "shop.db")
    db = sqlite3.connect(path)
    db.executescript("""PRAGMA journal_mode = WAL;
        CREATE TABLE item (id INTEGER PRIMARY KEY, cents REAL);
        CREATE TABLE sale (item INTEGER);""")
    items = [[n] for n in range(ROWS)]
    db.executemany("INSERT INTO item VALUES (?, 500)", items)
    db.commit()
    waits: list[float] = []
    stop = threading.Event()
    customers = threading.Thread(target=shop, args=[path, waits, stop])
    customers.start()
    tidy_up(path, batch)
    stop.set()
    customers.join()
    tidy_up(path, batch, dies_at=1200)  # a second night, and this time it dies
    [(done,)] = db.execute("SELECT count(*) FROM item WHERE cents > 506")
    longest = max(waits)
    return f"longest wait {longest:4.2f} s, {done:5,} rows done when killed"


if __name__ == "__main__":
    for batch in (ROWS, 100, 10):
        print(f"{batch:5,} rows at a time: {one_night(batch)}")
```

```text
2,000 rows at a time: longest wait 2.29 s,     0 rows done when killed
  100 rows at a time: longest wait 0.12 s, 1,100 rows done when killed
   10 rows at a time: longest wait 0.01 s, 1,190 rows done when killed
```

In one transaction, a customer waited for more than two seconds, which is as long as the job took. (The times differ a little from run to run.) With 100 rows at a time, the longest wait was a tenth of a second, and with 10 rows nobody could feel it. SQLite lets only one transaction write at a time, so here every customer waits. In PostgreSQL only those wait who want a row that the job has already changed. A job that changes every row gets to all of them in the end.

Now the right column. Small transactions gave up "all or nothing" for the job as a whole. After the kill, 1,100 rows have the new price and 900 the old one. So a job in pieces needs what every [job that can die halfway](/distributed-systems/scaling/work-queues/#how-much-of-this-job-is-done-when-it-fails-in-the-middle) needs: it must know where it was. And look at what this job does. "Raise by 1%" can't simply be run again from the top, or 1,100 rows are raised twice. Write "done up to row 1,099" in the same transaction as each piece, or give each row a mark.

**What to do.** Keep transactions short: no call to another service inside, no waiting for a person, and no loop over a million rows. Cut large jobs into pieces of a few hundred or thousand rows, each with its note. Set limits in the database, so that a forgotten one ends itself. In PostgreSQL they are `statement_timeout` for how long a statement may run, `lock_timeout` for how long it may wait for a lock, and `idle_in_transaction_session_timeout` for a transaction that somebody opened and left. And look at the oldest open transaction now and then. The solution of exercise 6, under [Take it further](#take-it-further), shows what a single forgotten one does.

**The question:** "what is the longest that this transaction can stay open, and who stands behind it for that time?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**A person looked at this for minutes. Does the save write what they changed, or everything that they saw?** Two nurses open the record of a patient. Kim corrects the phone number and saves. Lou, whose page was filled a minute earlier, corrects the address and saves. The old phone number is back, and no error was raised.

"Save" writes all the fields as they stand on Lou's page, also the ones that Lou never touched. No isolation level helps, because no transaction is open while a person looks at a page, and each of the two saves is correct by itself. The cure is the version number from the table above: the page remembers the number that it was filled with, the save says "only if it is still 7", and Lou is shown what Kim changed. Writing "only the changed fields" sounds milder and stores things that never existed: Kim corrects street and town, Lou corrects only the street on the old address, and the record holds a street of one town with the name of another. Fields that belong together are written together.

Two parts of this are easy to leave out.

- **The client that can't be changed.** An old app sends no version number. Then the server has to protect the record: it remembers what it last sent to this phone, and compares. Only fields that differ from that were changed by the nurse. If somebody else has changed the same field or group since, nothing is overwritten, and a person decides. "The app always wins" is no answer.
- **The cases from before.** Go through the list of saves, record by record. Suspicious is a save by another person that puts a field back to the value that it had before the last change, a short time after that change, where the old value still stands today. The search finds only suspects, since sometimes somebody took a change back on purpose. What is right, only the patient or the person who made the change can say. So ask.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>When somebody signs up, one transaction creates the account and asks a partner company to create a mailbox. Now and then the partner has a mailbox that belongs to no account, and sends a bill for it.</summary>

*Who has already heard of it?* The partner. The call went out, and then the transaction was undone, perhaps because the name was taken a moment before, or because the database asked the function to start again. The partner knows nothing of a `ROLLBACK`. Create the account first, with a row that says "mailbox wanted", and commit. A second step asks the partner, with the account's number as a key, and notes the answer. If that step dies, it finds its row again and asks once more under the same key.

</details>

<details class="check" markdown="1">
<summary>A job deletes all sign-ins that are older than thirty days, every night, in one statement. It has grown to 30 million rows. At three in the morning, people can't sign in for four minutes, and the copies of the database fall four minutes behind.</summary>

*For how long does it hold what others need?* For four minutes, and it holds a great deal. Delete 5,000 rows, commit, and do it again until nothing is left. This job is easy to cut, because "delete what is older than thirty days" can be run again at any time and needs no note. The copies are a second reason. On MySQL a copy starts to apply a transaction only when the leader has committed it, so a statement of four minutes puts every copy four minutes behind, and with it everybody who [reads from a copy](/distributed-systems/replication/leader-follower/).

</details>

<details class="check" markdown="1">
<summary>A team has set the level to serializable, with a function that starts again. The test with two doctors passes. In production, twice a month, nobody is on call. The count of doctors is read through a helper that all reports use.</summary>

Neither question above finds this. The page's first one does: *is the look inside?* The helper takes its own connection, and at this company it leads to a copy of the database. So the count is not part of the transaction at all. Serializable watches what one transaction reads and writes, on one connection. It can't see a look that went another way, and the copy may be a little behind as well. Pass the connection of the transaction into everything that reads for a decision. In a test, it passed because the test's helper used the same connection.

</details>

## Where it shows up

- **PostgreSQL** has all three levels of this page. Its "repeatable read" is the snapshot, and its "serializable" is SSI.
- **MySQL** gives plain `SELECT`s a snapshot, but an `UPDATE` works on the newest version. So the two deposits go wrong without an error. MariaDB, its sibling, has a [switch against that](https://jepsen.io/blog/2024-11-07-mariadb-snapshot-isolation).
- **CockroachDB** is serializable unless you ask for less. **Google Spanner** and **FoundationDB** are strictly serializable.
- **Redis** and **VoltDB** do one command or transaction after the other, in a single thread.
- **Bitcoin exchanges and gift cards.** "Take the money out twice at the same moment" is a well-known way to steal. In 2017, researchers looked through 12 shop systems for the web and found [22 such holes](https://doi.org/10.1145/3035918.3064037), among them vouchers that could be spent twice.

## The papers

{% include paper.html id="berenson-1995" %}

{% include paper.html id="cahill-2008" %}

## Limits

- **Serializable means starting again.** The more often transactions meet at the same rows, the more often they are aborted. For one very popular row, a single statement is far better.
- **Long transactions hurt everybody.** They hold locks, or they keep old versions alive (exercise 6), and they are the most likely to be aborted. Never wait for a person or for another service inside one.
- **Isolation stops at the database.** A transaction can't take back a mail, or a call to another service.
- **And it stops at *one* database.** What if account A lies on one machine, and B on another? Then nobody has a journal in which one word "done" could stand for both. That is the next page.

## Check yourself

<details class="check">
<summary>Under snapshot isolation, two transactions each read the same row and then write that row. What happens at commit?</summary>
<p>The first to commit succeeds. The second is aborted, because the row it wrote has a newer committed version than its snapshot. That prevents a lost update.</p>
</details>

<details class="check">
<summary>Why does snapshot isolation not catch the two doctors?</summary>
<p>The transactions write different rows, so the write-write check finds no conflict. The conflict is between what each one read and what the other wrote, and snapshot isolation does not look at reads.</p>
</details>

<details class="check">
<summary>A colleague protects seat 14C with <code>SELECT … WHERE seat = '14C' FOR UPDATE</code>, and adds a booking if nothing was found. The seat is sold twice anyway. Why? What do you suggest?</summary>
<p>There was no row, so nothing was locked, and both went on. Suggest a unique constraint on (flight, seat). Then the second INSERT fails, whatever the programs do. If the rule is more complicated than "equal", lock the row of the flight, and only then look.</p>
</details>

<details class="check">
<summary>A row has versions committed at times 5 and 9. A transaction starts at time 7, and at time 12 it reads the row. What does it see, and what happens if it then writes the row and commits?</summary>
<p>It sees the version from time 5: the snapshot is fixed at the start, whenever the read happens. If it writes the row, the commit is refused, because a version newer than its snapshot (time 9) already exists. First committer wins, so this transaction aborts and should retry.</p>
</details>

<details class="check">
<summary>A rule says the combined balance of a customer's two accounts must stay at or above zero. Each holds 60. Two transactions each check the total and withdraw 100, one from each account. What happens under snapshot isolation, and under serializable?</summary>
<p>Under snapshot isolation both see a total of 120, both decide 100 is allowed, and they write different rows, so both commit. The total is now minus 80. That is write skew. Under serializable, one of them is aborted or made to wait, re-reads a total of 20 and is refused.</p>
</details>

<details class="check">
<summary>A transaction has written "A = 0" and "B = 200" into the journal. Then the power fails, before the word "done". What does the customer see after the restart, and why is that right?</summary>
<p>100 and 100, as if nothing had happened. The entries without "done" are thrown away. It is right because the database has not said "committed" to anybody yet. The customer got an error and can try again.</p>
</details>

<details class="check">
<summary>Your program reads a customer, checks the credit limit, calls the payment company (two seconds), and saves the order, all in one serializable transaction with automatic retry. Name two things that are wrong with it.</summary>
<p>If the transaction is refused, it starts again from the first line, and the payment company is called twice. And for two seconds the transaction holds a connection and old versions, and gives others time to collide with it. Take the call out: reserve in one transaction, call, then finish in a second one.</p>
</details>

<details class="check">
<summary>How do you find such places in a program that you have not written?</summary>
<p>Look for a read, a decision, and a write: "count, then insert", "get or create", "load, change, save". For each of them, imagine the same function running a second time, half a second behind. What do the two bump into? If the answer is "nothing", you have found one.</p>
</details>
