---
title: "A Complete Raft Server"
description: Join election and log into one server, take the five decisions that the paper leaves to you, test it in hundreds of invented disasters, and then run it as three real processes and kill the leader.
kind: concept
level: Advanced
time: 120 min
prereqs:
  - /distributed-systems/consensus/raft-log-replication/
  - /distributed-systems/consensus/raft-in-production/
next:
  - /distributed-systems/consensus/locks-and-leases/
  - /distributed-systems/operations/testing/
papers:
  - ongaro-2014
---

## The problem

You know how Raft [elects a leader](/distributed-systems/consensus/raft-leader-election/), and how the leader [copies its log](/distributed-systems/consensus/raft-log-replication/). Each half works on its own page. Now put them into one class, and you have a server.

We did that, and let it run in 300 invented worlds. On a quick network that loses nothing, 300 of 300 runs ended well. On a bad network, where letters come late, twice or not at all, and where servers crash, 5 of 300 did.

No rule of Raft was broken. But the pages leave a few small decisions to you, and so does the paper. None of them looks important. We took the right one for each, one after the other:

| Decided so far | Runs that end well, of 300 |
| --- | --- |
| Nothing, everything done the obvious way | 5 |
| 1. What comes back after a crash | 5 |
| 2. A refusal is a sign of life | 99 |
| 3. An answer says what it is about | 141 |
| 4. Never step back below what is agreed | 287 |
| 5. When a client may hear "done" | 300 |

Look at the second line. The first repair seemed to do nothing at all. As long as several mistakes are in a program, one hides the other.

(These numbers come from our own earlier versions of the server, one for each line. You can't repeat them with the finished program. Exercise 1 does something else: it takes single rules away from the finished server, and that gives other numbers.)

This page is about these five decisions and about the test that finds them. At the end, the same program runs as three real processes on your machine. You kill the leader, and the others go on.

## Building the idea

### Step 1: A server that only decides

The first idea is not about Raft. It is about where to draw a line. A server has to do two kinds of things. It makes *decisions*: do I vote, do I step down, is this entry safe? And it deals with the *world*: sockets, clocks, files. Keep them apart.

```text
      letters          ticks        requests of clients
         |               |                  |
         v               v                  v
      +----------------------------------------+
      |   Raft: term, vote, log, role, state   |
      +----------------------------------------+
         |                                  |
         v                                  v
      outbox                              disk
```

The class in the middle never opens a socket, never looks at a clock and never waits. It is told "a letter came in" or "a hundredth of a second has passed". It thinks, and puts letters into its outbox. Somebody else delivers them.

That looks like a detour, and it is what makes everything else on this page possible. In the test, "somebody else" is an invented network. It plays a hundred thousand ticks of disasters in a second, and exactly the same ones again if you ask for them. In the real cluster, it is 25 lines with a socket. The server does not notice the difference.

### Step 2: What comes back after a crash?

| On the disk, saved before every answer | Begins anew |
| --- | --- |
| the term | the role. Everybody starts as a follower, also the one who was leader |
| the vote in this term | the commit index: 0. The next leader will say how far it goes |
| the log | the state, and how many entries have been carried out: nothing, and 0 |

For the left side, ask what happens if it is forgotten. Without term or vote, a server votes twice in one term. Without the log, an entry that was on three servers is suddenly on two, although a client has been told that it is safe.

The right side can always be found out again. The state comes back when the server goes through its log from the beginning. But there is a trap. *The state and the number of entries that led to it belong together.* If a server saves the number 40 and not the state, it comes back with an empty state, firmly believing that it has already carried out 40 entries. In our test, nearly every run with this mistake ended with a wrong sum. Save both in one step, which is a [snapshot](/distributed-systems/consensus/raft-in-production/), or save neither.

### Step 3: A refusal is a sign of life

A follower was away for a while. The leader offers it entry 50. "Do you have number 49?" "No." The leader steps back and tries again.

If the follower counts only *accepted* messages as heartbeats, its patience runs out in the middle of this conversation. It starts an election in a new term, and the healthy leader has to step down. The next leader begins the same conversation, and the same thing happens. Nothing is ever lost, and nothing ever moves.

So whoever speaks with a current term resets the silence, whatever I think of what it says.

### Step 4: An answer says what it is about

The leader sends entries 1 to 3, and a moment later 4 to 6. An answer comes back: "yes". Yes to what?

On a network where letters overtake each other, the leader cannot know. If it takes the "yes" for the last thing it sent, it writes down "has 6" for a follower that has 3. Then it counts entry 6 as stored on a majority when it is not. So the answer names the place: "I agree with you up to 3."

This is not a rule about Raft. It holds for every conversation over a network. *An answer names its question.* You will meet it again at the end of this page, when a client asks for command 12 and gets a late answer about command 11.

### Step 5: Never step back below what is agreed

On a refusal, the leader steps back. But a refusal can arrive twice, or so late that the follower has long agreed to something further on. One step back for each "no" that comes in, and the leader wanders back past places that were settled long ago, past entry 1, and into the negative numbers.

In Python that does not even give an error. `log[-1]` is the *last* entry, and the leader sends nonsense with great confidence. So keep two numbers for each follower: how far we have agreed (`match`), which only ever grows, and what I will try next (`next`), which may go back, but never to `match` or below it.

### Step 6: When may a client hear "done"?

The leader writes your command at place 7 and waits until 7 is committed. Then it says "done". That sounds right, and many first versions do it.

```text
n1 leads and writes your command at place 7. The network is cut.
n4 is elected on the other side, and writes something else at 7.
Its entry 7 is committed. The network is repaired.
n1 becomes a follower, drops its own entry 7 and takes n4's.
n1 looks: "7 is committed." It tells you: "done".
```

Your command does not exist any more. So what counts is not the place, but the command itself. Every command carries the client's name and a number. A server says "done" when it has *carried out this number*. That settles two other questions along the way.

- *What if the answer gets lost?* The client asks again, with the same number, and hears "done".
- *What if a new leader does not know that your command is already in its log, and writes it a second time?* It is carried out once. The second time, the number is already done.

And whom does the client ask? Anybody. A server that is not the leader says so, and the client tries the next one. One more thing is needed: a leader that is cut off says "wait" for ever, in good faith. So after a while, a client that hears nothing but "wait" tries somebody else too.

### Step 7: A test that is allowed to be nasty

You cannot find these mistakes by reading, and hardly by trying the program out. They need a letter that comes late *and* a crash at the right moment. So invent a world that has plenty of both. One letter in five gets lost, the others need 1 to 8 ticks, some arrive twice. In every tick, each server crashes with a chance of 2 in 100. Now and then the network is cut in two.

All of this comes from one random generator with a fixed **seed**. Run number 57 is the same tomorrow, letter by letter. A mistake that shows up once in 200 runs is no longer bad luck that nobody can repeat. It is run number 57, and you can add `print` lines to it until you understand it.

What do we check?

- **At every moment:** at most one leader in each term. No two servers disagree about a committed entry. No committed entry is deleted.
- **At the end, in calm weather:** things move again. Every command that a client gave has been counted exactly once, on all servers.

People forget the second line. A server that never does anything passes the first one perfectly.

### Step 8: Does the test notice anything?

All 200 runs are fine. Is the server right, or is the test too kind? There is a way to find out. **Take one rule away, and run the test again.** It must complain. We did that with seven rules, one at a time.

| Rule that was taken away | Noticed in |
| --- | --- |
| The log is on the disk | 55 of 60 runs |
| Commands have a number | 51 of 60 |
| A refusal resets the silence | 49 of 60 |
| Only a server with a complete log is elected | 38 of 60 |
| The leader never steps back below what is agreed | 35 of 60 |
| The vote is on the disk | 0 of 60. With 1,000 runs: 4 |
| Entries of old terms are not counted | 0, however long we ran it |

The last two lines are the interesting ones. If you had removed one of these rules by accident, all your tests would be green. The vote matters only if a server crashes and is back within a few ticks, in the middle of an election. The last rule needs the story with the [five servers](/distributed-systems/consensus/raft-log-replication/), five steps in exactly the right order, and chance does not hit on that.

So there are two kinds of tests, and you need both. Chance finds what you did not think of. For the rare case that you *do* know, write the story down by hand. The server from Step 1 makes that easy, because you can decide for every single letter whether it arrives. That is exercise 2.

## What people get wrong

- **"It passed all my tests, so it is right."** It survived the disasters that your test can think of. Take a rule away and see whether the test notices.
- **"My checks never fail."** For a server that does nothing, they never fail either. Check also that something has happened, and count how much.
- **"Entry 7 is committed, so my command is done."** *Somebody's* entry 7 is committed. Ask for your command, not for a place.
- **"It failed once and never again, so it was a coincidence."** With a seed you can repeat it. Without one, you have a program that fails once in a thousand times, and you know it.
- **"The hard part is the network code."** It is the shortest part of this page. The hard part is what the server does when the network misbehaves.
- **"Now I can use my own Raft at work."** Please use etcd, Consul or a database. What you take to work is that you can read their logs, know what they promise, and know how to test a program that lives in such a world.

## Try it yourself

{% include viz.html type="raft" scenario="replication" %}

Five servers with their logs. The marker shows how far each server knows the log to be committed.

1. Send two commands. Then select the leader, crash it, and press **Play** until there is a new one. **Restart** the old leader. Which role does it have, and what has it kept? Compare with the table in Step 2.
2. Send a command, and step through the replay until the entry is on the leader's log only. If the leader died at this moment, what would the client know? And what would the next leader know?
3. Select the leader and one other server and cut them off with **Partition**. Send a command. It stays in the leader's log and is never committed. This is the leader that says "wait" for ever.
4. Press **Heal** and then **Play**. Watch what happens to that entry, and to its place in the log.

## Build it by hand

You will build the server in seven parts, about 180 lines, and then a world for it to survive in, about 110 lines more. If you want the full benefit, read each part, close the page and write it yourself.

### Build 1: What a server remembers

```python
import random
from typing import Any

Message = dict[str, Any]
Entry = list  # [term, command]
HEARTBEAT = 3  # ticks between two messages of a leader
PORTION = 3  # entries in one message, at most


class Disk:
    """A disk for the tests. It survives when the server crashes."""

    def __init__(self) -> None:
        self.saved = (0, None, [])

    def save(self, term: int, voted_for: str | None, log: list[Entry]) -> None:
        self.saved = (term, voted_for, log[:])

    def load(self) -> tuple[int, str | None, list[Entry]]:
        term, voted_for, log = self.saved
        return term, voted_for, log[:]


class Raft:
    """One server. Messages, ticks and requests go in. Letters come out."""

    def __init__(self, name: str, members: list[str], disk: Disk, seed: int):
        self.name, self.disk, self.rng = name, disk, random.Random(seed)
        self.others = [member for member in members if member != name]
        self.majority = len(members) // 2 + 1
        self.term, self.voted_for, self.log = disk.load()  # survives a crash
        self.role = "follower"  # all the rest begins anew
        self.commit = self.applied = 0
        self.state: dict[str, int] = {}
        self.done: dict[str, int] = {}  # client -> number of its last command
        self.votes: set[str] = set()  # as a candidate
        self.next: dict[str, int] = {}  # as a leader: what to send to whom
        self.match: dict[str, int] = {}  # as a leader: who has how much
        self.waiting: list = []  # as a leader: commands on their way
        self.outbox: list[tuple[str, Message]] = []
        self.calm()

    def calm(self) -> None:
        self.silence, self.patience = 0, self.rng.randint(10, 20)

    def save(self) -> None:
        self.disk.save(self.term, self.voted_for, self.log)

    def send(self, to: str, kind: str, **more: Any) -> None:
        self.outbox.append((to, {"kind": kind, "term": self.term, **more}))
```

`Disk` is what remains after a crash. It has two functions, and later a real file with the same two functions takes its place. Read the constructor as the table of Step 2. One line loads what survives. Everything below it begins anew.

`send` does not send anything. It puts a letter into the outbox, with the kind of letter and the sender's term on it. *Every* letter carries the term.

### Build 2: The log, behind four functions

```python
    # The log counts from 1. Only these four functions touch it.
    def last(self) -> int:
        return len(self.log)

    def term_at(self, index: int) -> int:
        return self.log[index - 1][0] if index > 0 else 0

    def after(self, index: int) -> list[Entry]:
        return self.log[index:]

    def write(self, index: int, entry: Entry) -> None:
        assert index > self.commit, "a committed entry is deleted"
        del self.log[index - 1 :]
        self.log.append(entry)
```

The paper counts entries from 1, and Python from 0. That difference lives in these four functions and nowhere else. `write` puts an entry at a place and forgets whatever stood there and behind it. It also contains the first of our checks: nobody may ever overwrite an entry that has been committed. If the rest of the server is right, this line is never needed. (You will be glad about these four functions in exercise 5, when the front of the log disappears.)

### Build 3: The clock

```python
    # The clock
    def tick(self) -> None:
        self.silence += 1
        if self.role == "leader":
            if self.silence >= HEARTBEAT:
                self.send_entries()
        elif self.silence >= self.patience:
            self.stand()
        self.save()

    def stand(self) -> None:
        self.term, self.role = self.term + 1, "candidate"
        self.voted_for, self.votes = self.name, {self.name}
        self.calm()
        last = self.last()
        for peer in self.others:
            self.send(peer, "ask", last=last, last_term=self.term_at(last))
```

A tick is the only way in which time exists for the server. A leader speaks every third tick. Everybody else loses patience after 10 to 20 ticks, stands for election, and votes for itself first. Notice the `save()` at the end. The letters are still in the outbox at this point. *First the disk, then the network*: whoever delivers the letters does it after this function has returned.

### Build 4: The letters, and the vote

```python
    # The messages
    def receive(self, sender: str, m: Message) -> None:
        if m["term"] > self.term:
            self.term, self.voted_for, self.role = m["term"], None, "follower"
        getattr(self, "on_" + m["kind"])(sender, m)
        self.save()

    def on_ask(self, sender: str, m: Message) -> None:
        free = self.voted_for in (None, sender)
        mine = (self.term_at(self.last()), self.last())
        complete = (m["last_term"], m["last"]) >= mine
        yes = m["term"] == self.term and free and complete
        if yes:
            self.voted_for = sender
            self.calm()
        self.send(sender, "vote", yes=yes)

    def on_vote(self, sender: str, m: Message) -> None:
        if self.role != "candidate" or m["term"] < self.term or not m["yes"]:
            return
        self.votes.add(sender)
        if len(self.votes) >= self.majority:
            self.role, self.waiting = "leader", []
            self.next = {peer: self.last() + 1 for peer in self.others}
            self.match = {peer: 0 for peer in self.others}
            self.write(self.last() + 1, [self.term, None])  # first an own entry
            self.send_entries()
```

`receive` begins with the rule that keeps Raft together: a higher term in any letter means "you are out of date". Then the kind of the letter chooses the function: a letter of the kind `ask` goes to `on_ask`.

`on_ask` contains two rules in two lines, one vote per term (`free`) and only for a candidate that has at least what I have (`complete`). In `on_vote`, look at what a new leader does first. It writes an empty entry of its own. You know from [Raft in Production](/distributed-systems/consensus/raft-in-production/) how much depends on that.

### Build 5: The leader sends, the follower checks

```python
    def send_entries(self) -> None:
        self.silence = 0
        for peer in self.others:
            prev = self.next[peer] - 1
            entries = self.after(prev)[:PORTION]
            self.send(
                peer,
                "append",
                prev=prev,
                prev_term=self.term_at(prev),
                entries=entries,
                commit=self.commit,
            )

    def on_append(self, sender: str, m: Message) -> None:
        if m["term"] < self.term:
            self.send(sender, "answer", ok=False, upto=0)  # my term says it all
            return
        self.role = "follower"
        self.calm()  # even if I refuse now: the leader is alive
        prev = m["prev"]
        if prev > self.last() or self.term_at(prev) != m["prev_term"]:
            maybe = min(prev - 1, self.last())
            self.send(sender, "answer", ok=False, upto=maybe)
            return
        for index, entry in enumerate(m["entries"], start=prev + 1):
            if index > self.last() or self.term_at(index) != entry[0]:
                self.write(index, entry)
        checked = prev + len(m["entries"])
        self.commit = max(self.commit, min(m["commit"], checked))
        self.carry_out()
        self.send(sender, "answer", ok=True, upto=checked)
```

Every `append` says: "these entries come right after place `prev`, which has term `prev_term`." It carries at most three entries. A real server has such a limit too, because one letter cannot hold a million entries. An `append` with no entries is a plain heartbeat.

Three decisions stand in `on_append`. `calm()` comes *before* the check, so a refusal counts as a sign of life (Step 3). Every answer has a number `upto` (Step 4). In a "yes" it means "we agree up to here". In a "no" it means "we might agree up to here", which is one place before `prev`, or the end of my log if that is shorter. And the follower believes the leader's commit index only as far as it has checked its own log.

### Build 6: The leader counts

```python
    def on_answer(self, sender: str, m: Message) -> None:
        if self.role != "leader" or m["term"] < self.term:
            return
        if m["ok"]:
            self.match[sender] = max(self.match[sender], m["upto"])
        self.next[sender] = max(self.match[sender], m["upto"]) + 1
        stored = sorted([self.last(), *self.match.values()], reverse=True)
        safe = stored[self.majority - 1]
        if safe > self.commit and self.term_at(safe) == self.term:
            self.commit = safe
            self.carry_out()
```

`match` only grows. `next` is one more than what is agreed, or one more than the place that the follower suggests, but never less than the first of the two (Step 5). That is a single `max`.

Then the leader sorts what everybody has, itself included, takes the place in the middle, and commits it only if the entry there is from its own term.

### Build 7: The clients

```python
    # The clients
    def carry_out(self) -> None:
        new = self.after(self.applied)[: self.commit - self.applied]
        for _, command in new:
            self.applied += 1
            if command is None:
                continue  # the first entry of a new leader
            client, number, name, amount = command
            if number > self.done.get(client, 0):  # not done yet
                self.state[name] = self.state.get(name, 0) + amount
                self.done[client] = number

    def request(self, command: list) -> str:
        """A client asks, and asks again, until it hears "done"."""
        client, number, *_ = command
        if number <= self.done.get(client, 0):
            return "done"
        if self.role != "leader":
            return "not me"
        if command not in self.waiting:
            self.waiting.append(command)
            self.write(self.last() + 1, [self.term, command])
            self.save()
            self.send_entries()
        return "wait"
```

`carry_out` goes through the entries that are committed and not yet carried out. Our state is a set of sums, and a command `["bob", 5, "x", 5]` means "Bob's command number 5: add 5 to x". Adding is a good choice for a test. If a command were carried out twice, or not at all, the sum would show it for ever.

`request` has three answers. Everybody may say "done", also a follower, because it only ever carries out what is committed. Everybody but the leader says "not me" to a new command. The leader writes it down once and says "wait". The client comes back and asks again.

### Build 8: A world

```python
class World:
    """Five servers, a client, and a network that is as bad as we like."""

    def __init__(self, seed: int, server: type[Raft] = Raft) -> None:
        self.rng, self.make = random.Random(seed), server
        self.names = ["n1", "n2", "n3", "n4", "n5"]
        self.disks = {name: Disk() for name in self.names}
        self.servers: dict[str, Raft | None] = {}
        for name in self.names:
            self.start(name)
        self.now, self.letters, self.crashes = 0, [], 0
        self.loss = 0.2  # one letter in five gets lost
        self.side = dict.fromkeys(self.names, 0)  # who can reach whom
        self.leaders: dict[int, str] = {}  # term -> who won it
        self.committed: list[Entry] = []  # what somebody has called safe
        self.number, self.contact, self.asked = 1, "n1", 0  # the client

    def start(self, name: str) -> None:
        seed = self.rng.randrange(10**9)
        self.servers[name] = self.make(name, self.names, self.disks[name], seed)

    def trouble(self) -> None:
        for name in self.names:
            if self.servers[name] and self.rng.random() < 0.02:
                self.servers[name] = None  # a crash. Only the disk is left
                self.crashes += 1
            elif not self.servers[name] and self.rng.random() < 0.3:
                self.start(name)
        if self.rng.random() < 0.05:  # cut the network in two, or repair it
            cut = self.rng.randint(0, 1)
            self.side = {name: self.rng.randint(0, cut) for name in self.names}

    def calm_down(self) -> None:
        self.loss, self.side = 0, dict.fromkeys(self.names, 0)
        for name in self.names:
            if not self.servers[name]:
                self.start(name)
```

Five servers, five disks and one random generator. A crash throws the server object away and keeps the disk, exactly like a real one. `side` says on which side of a cut each server is.

```python
    def post(self, name: str) -> None:
        for to, message in self.servers[name].outbox:
            copies = 2 if self.rng.random() < self.loss / 4 else 1
            for _ in range(copies):
                if self.rng.random() >= self.loss:
                    arrival = self.now + self.rng.randint(1, 8)
                    self.letters.append((arrival, to, name, message))
        self.servers[name].outbox = []

    def step(self) -> None:
        self.now += 1
        if self.loss:
            self.trouble()
        due = [x for x in self.letters if x[0] <= self.now]
        self.letters = [x for x in self.letters if x[0] > self.now]
        for _, to, sender, message in due:
            if self.servers[to] and self.side[to] == self.side[sender]:
                self.servers[to].receive(sender, message)
                self.post(to)
        for name, server in self.servers.items():
            if server:
                server.tick()
                self.post(name)
        self.check()
```

`post` empties an outbox. Each letter gets lost, or arrives after 1 to 8 ticks, and sometimes a copy arrives as well. `step` is one tick of the world: deliver what is due, let the clocks tick, check.

```python
    def ask(self) -> None:
        """One client. Its command number n adds n to x."""
        server, answer = self.servers[self.contact], "not me"
        if server:
            answer = server.request(["bob", self.number, "x", self.number])
            self.post(self.contact)
        self.asked += 1
        if answer == "done":
            self.number, self.asked = self.number + 1, 0
        elif answer == "not me" or self.asked > 40:  # try somebody else
            self.contact, self.asked = self.rng.choice(self.names), 0

    def check(self) -> None:
        """What must be true at every moment."""
        for name, server in self.servers.items():
            if not server:
                continue
            if server.role == "leader":
                winner = self.leaders.setdefault(server.term, name)
                assert winner == name, "two leaders in one term"
            safe = server.log[: server.commit]
            self.committed += safe[len(self.committed) :]
            agree = safe == self.committed[: len(safe)]
            assert agree, "two servers disagree about a committed entry"
```

The client stays with one server as long as that one says "wait", but not longer than 40 ticks. `check` runs after every single tick. It writes down who won which term, and which entries anybody has ever called committed, and compares everybody with that.

### Build 9: The trial

```python
def trial(world: World) -> str:
    """Trouble for a while, then calm weather. What went wrong?"""
    try:
        for _ in range(400):
            world.step()
            world.ask()
        world.calm_down()
        goal = world.number + 3
        for _ in range(600):
            world.step()
            if world.number < goal:
                world.ask()
                continue
            sums = [server.state.get("x", 0) for server in world.servers.values()]
            if sums == [sum(range(goal))] * 5:  # every command, exactly once
                return "fine"
    except AssertionError as problem:
        return str(problem)
    if world.number < goal:
        return "nothing moves any more"
    return "a command is lost, or counted twice"
```

First 400 ticks of trouble, with a client that keeps asking. Then the weather turns calm, everybody comes back, and three more commands must go through. The sum of 1, 2, 3 and so on must stand on all five servers.

### Build 10: Two hundred times

```python
worlds = [World(seed) for seed in range(200)]
results = [trial(world) for world in worlds]
print("fine:", results.count("fine"), "of", len(results))
print("crashes survived:", sum(world.crashes for world in worlds))
print("elections won:   ", sum(len(world.leaders) for world in worlds))
print("commands done:   ", sum(world.number - 1 for world in worlds))
```

Two hundred worlds, each with other accidents. This is the moment when you find out whether the 290 lines before it are right.

### Check it

- All 200 runs must say "fine". The other three numbers tell you that the test was not asleep: more than 7,000 crashes and 1,300 elections in a second or two.
- Set `self.loss` to 0 in `World`. Then `trouble()` is never called. There are no crashes any more, and about five times as many commands get done.
- Break it on purpose: in `on_append`, move the line `self.calm()` down, behind the refusal. Three in four runs now say "nothing moves any more", and there are four times as many elections.
- Break it again: let `carry_out` skip the look at the number. Nearly every run ends with a wrong sum, because new leaders write commands a second time.
- When a run fails, print its seed and run `trial(World(seed))` alone. It fails in exactly the same way each time. Now add `print(self.now, to, sender, message)` to `step`, and read the story.

### Take it further

Each exercise has its result in brackets. The solutions are below. They all go below the program, as small classes that change one or two functions.

1. **Take a rule away.** Write seven servers, each with one mistake: no log on the disk, no vote on the disk, a refusal that does not calm, one step back for every "no", no look at the number, votes for anybody, and committing entries of old terms. Which ones does the trial notice? (See the table in Step 8. Two are not noticed in 60 runs)
2. **Write the story by hand.** Build the five servers of the page on [replicating the log](/distributed-systems/consensus/raft-log-replication/) with this `Raft` class, and decide for each letter whether it arrives. Play it with the right server and with one that counts entries of old terms. (The wrong one tells its client "done", and the entry is deleted later. The right one says "wait")
3. **Read without writing.** Add a second client that reads `x`. First from whoever believes to be the leader, then with ReadIndex: the leader notes its commit index, starts a numbered round of heartbeats, and answers when a majority has confirmed *this* round. Compare each answer with what the first client knew when the question was asked. (Reading locally, 393 of 1,922 answers are too old. With ReadIndex none is. Without waiting for a first own entry, some are again)
4. **Ask before you disturb.** Add pre-vote. Then leave one server alone for 1,000 ticks and let it come back. (Without pre-vote its term is about 65 higher, and the leader loses its place in 20 of 20 runs. With it, neither happens. And the trial must still be fine)
5. **A log without a front.** Whenever five entries have been carried out, keep the state and drop the entries. In the server, only the four functions of Build 2 know where an entry sits, so most of it stays as it is. You need one new kind of letter, for a follower that is too far behind. (100 of 100 runs are fine, and the longest log has 18 entries where it had 36)

<details class="check" markdown="1">
<summary>Hints for exercises 2, 3 and 5</summary>

**Exercise 2.** Write a class that holds the five servers, and a method that takes one server's outbox and delivers it only to the names that you give. Watch out: a letter carries up to three entries. In the story, a new entry must *not* travel together with the old ones, so cut the letter short before you deliver it. There is a second trap. When S1 is elected again, it has forgotten how far the others are. S2 must confirm the old entries once more before S1 can count anything, so deliver that letter and its answer first.

**Exercise 3.** The letters need one more field, the number of the round, and an answer must repeat the number of *its* question, not the newest one the follower knows. A read is then a ticket: term, round, commit index. The leader may answer when a majority has confirmed this round or a later one, when it has carried out everything up to that index, and when it still leads in the same term.

**Exercise 5.** Remember `base`, the last place inside the snapshot, and its term. `last()` is `base + len(log)`, and all four functions subtract `base`. The snapshot must be saved together with the log. When a follower gets a snapshot, it may already have entries *behind* it, which it has confirmed. Our first version threw those away, and 9 of 100 runs lost a command. Keep them if the entry at the end of the snapshot fits. And the test needs a change as well: `check` compares logs, and logs without a front can't be compared. Let it compare the *states* of servers that have carried out equally many entries.

</details>

<details class="check" markdown="1">
<summary>Solution 1: seven servers with one mistake each</summary>

```python
# Goes below the program from "In code".
class ForgetsItsLog(Raft):  # nothing but term and vote on the disk
    def save(self) -> None:
        self.disk.save(self.term, self.voted_for, [])


class StaysNervous(Raft):  # a refused message does not count as a sign of life
    def on_append(self, sender: str, m: Message) -> None:
        before = self.silence, self.patience
        super().on_append(sender, m)
        if not self.outbox[-1][1]["ok"]:
            self.silence, self.patience = before


class StepsBackForEver(Raft):  # one step back for every refusal, old or new
    def on_answer(self, sender: str, m: Message) -> None:
        if m["ok"]:
            super().on_answer(sender, m)
        elif self.role == "leader" and m["term"] == self.term:
            self.next[sender] -= 1


class CountsTwice(Raft):  # does not look at the number of the command
    def carry_out(self) -> None:
        done, self.done = self.done, {}
        super().carry_out()
        self.done = done | self.done


class ElectsAnybody(Raft):  # does not compare the logs
    def on_ask(self, sender: str, m: Message) -> None:
        super().on_ask(sender, m | {"last_term": 10**9})


class ForgetsItsVote(Raft):  # term and log on the disk, but not the vote
    def save(self) -> None:
        self.disk.save(self.term, None, self.log)


class CountsOldEntries(Raft):  # commits whatever is on a majority
    def on_answer(self, sender: str, m: Message) -> None:
        super().on_answer(sender, m)
        if self.role == "leader" and m["term"] == self.term:
            stored = sorted([self.last(), *self.match.values()], reverse=True)
            self.commit = max(self.commit, stored[self.majority - 1])
            self.carry_out()


if __name__ == "__main__":
    for broken in [
        ForgetsItsLog,
        StaysNervous,
        StepsBackForEver,
        CountsTwice,
        ElectsAnybody,
        ForgetsItsVote,
        CountsOldEntries,
    ]:
        noticed = [trial(World(seed, broken)) for seed in range(60)]
        noticed = [problem for problem in noticed if problem != "fine"]
        example = noticed[0] if noticed else "-"
        print(f"{broken.__name__:16} {len(noticed):2} of 60: {example}")
```

```text
ForgetsItsLog    55 of 60: two servers disagree about a committed entry
StaysNervous     49 of 60: nothing moves any more
StepsBackForEver 35 of 60: a committed entry is deleted
CountsTwice      51 of 60: a command is lost, or counted twice
ElectsAnybody    38 of 60: a committed entry is deleted
ForgetsItsVote    0 of 60: -
CountsOldEntries  0 of 60: -
```

The random test is good at mistakes that hurt all the time. The last two hurt once in a blue moon. For the vote, run 1,000 seeds and you will catch a few. For the old entries, go on to exercise 2.

</details>

<details class="check" markdown="1">
<summary>Solution 2: the story of the five servers</summary>

```python
# Goes below the program from "In code".
class Story:
    """Five servers, and a hand that decides which letters arrive."""

    def __init__(self, server: type[Raft]) -> None:
        names = ["S1", "S2", "S3", "S4", "S5"]
        self.servers = {name: server(name, names, Disk(), 0) for name in names}

    def deliver(self, sender: str, to: list[str], entries: int = 9) -> None:
        """Letters for `to` arrive, and so do the replies. The rest is lost."""
        letters, self.servers[sender].outbox = self.servers[sender].outbox, []
        for name, m in letters:
            if name in to:
                if "entries" in m:
                    m["entries"] = m["entries"][:entries]
                self.servers[name].receive(sender, m)
                for _, reply in self.servers[name].outbox:
                    self.servers[sender].receive(name, reply)
                self.servers[name].outbox = []

    def elect(self, name: str, voters: list[str]) -> None:
        for _ in range(9):  # not for ever, or a wrong story hangs
            if self.servers[name].role == "leader":
                break
            self.servers[name].stand()
            self.deliver(name, voters)
        assert self.servers[name].role == "leader", f"{name} can't win"
        self.servers[name].outbox = []

    def copy(self, leader: str, to: str, entries: int = 9) -> None:
        for _ in range(4):  # a few steps back, if necessary
            self.servers[leader].send_entries()
            self.deliver(leader, [to], entries)


def five_servers(server: type[Raft]) -> None:
    story, rent = Story(server), ["bob", 1, "rent", 900]
    s1 = story.servers["S1"]
    story.elect("S1", ["S2", "S3"])  # (a) S1 leads, and writes the rent
    s1.request(rent)
    story.copy("S1", "S2")
    s1.role = "follower"  # it crashes
    story.elect("S5", ["S3", "S4"])  # (b) S5 leads, and copies nothing
    story.servers["S5"].role = "follower"
    story.elect("S1", ["S2", "S3"])  # (c) S1 leads again
    story.copy("S1", "S2", entries=0)
    story.copy("S1", "S3", entries=2)  # the old entries, not the new one
    print("  S1 says to its client:", s1.request(rent))
    story.elect("S5", ["S2", "S3", "S4"])  # (d) S5 leads, and copies to all
    for name in ("S1", "S2", "S3", "S4"):
        story.copy("S5", name)


class CountsOldEntries(Raft):  # commits whatever is on a majority
    def on_answer(self, sender: str, m: Message) -> None:
        super().on_answer(sender, m)
        if self.role == "leader" and m["term"] == self.term:
            stored = sorted([self.last(), *self.match.values()], reverse=True)
            self.commit = max(self.commit, stored[self.majority - 1])
            self.carry_out()


if __name__ == "__main__":
    for server in (CountsOldEntries, Raft):
        print(server.__name__)
        try:
            five_servers(server)
            print("  everything is in order")
        except AssertionError as problem:
            print("  stopped:", problem)
```

```text
CountsOldEntries
  S1 says to its client: done
  stopped: a committed entry is deleted
Raft
  S1 says to its client: wait
  everything is in order
```

`copy(..., entries=2)` cuts the letter short, so that S3 gets the two old entries and not the new one. That is the moment on which everything depends. S1 then has its old entries on three of five servers, and the wrong server believes that this is enough.

Compare the two tests. The random one needs no idea of what might go wrong, and does not find this. This one finds it at once, and nothing else.

</details>

<details class="check" markdown="1">
<summary>Solution 3: reads</summary>

```python
# Goes below the program from "In code".
class Reader(Raft):
    """A read is a question to the others: do you still follow me?"""

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self.round, self.heard = 0, {}  # peer -> last round it has confirmed

    def send(self, to: str, kind: str, **more: Any) -> None:
        super().send(to, kind, round=self.round, **more)

    def on_append(self, sender: str, m: Message) -> None:
        super().on_append(sender, m)
        self.outbox[-1][1]["round"] = m["round"]  # confirm exactly this round

    def on_answer(self, sender: str, m: Message) -> None:
        super().on_answer(sender, m)
        if m["term"] == self.term:
            self.heard[sender] = max(self.heard.get(sender, 0), m["round"])

    def begin_read(self) -> tuple[int, int, int] | None:
        """None if I may not even try. Otherwise a ticket for `read`."""
        if self.role != "leader" or self.term_at(self.commit) != self.term:
            return None
        self.round += 1
        self.send_entries()
        return self.term, self.round, self.commit

    def read(self, ticket: tuple[int, int, int]) -> int | None:
        term, round, index = ticket
        confirmed = 1 + sum(heard >= round for heard in self.heard.values())
        if self.role != "leader" or self.term != term:
            return None
        if confirmed < self.majority or self.applied < index:
            return None
        return self.state.get("x", 0)


class ReadingWorld(World):
    """A second client reads x from whoever believes to be the leader."""

    def __init__(self, seed: int, careful: bool) -> None:
        super().__init__(seed, Reader)
        self.careful, self.open = careful, []  # reads that are under way
        self.reads = self.old = 0

    def step(self) -> None:
        super().step()
        for server, ticket, confirmed in self.open[:]:
            answer = server.read(ticket)
            if answer is not None:
                self.open.remove((server, ticket, confirmed))
                self.count(answer, confirmed)
        name = self.rng.choice(self.names)
        server = self.servers[name]
        if not server or server.role != "leader":
            return
        confirmed = sum(range(self.number))  # the client knows of all these
        if not self.careful:
            self.count(server.state.get("x", 0), confirmed)
        elif ticket := server.begin_read():
            self.open = self.open[-20:] + [(server, ticket, confirmed)]
            self.post(name)

    def count(self, answer: int, confirmed: int) -> None:
        self.reads += 1
        self.old += answer < confirmed


if __name__ == "__main__":
    for careful in (False, True):
        worlds = [ReadingWorld(seed, careful) for seed in range(60)]
        assert all(trial(world) == "fine" for world in worlds)
        reads, old = sum(w.reads for w in worlds), sum(w.old for w in worlds)
        print("ReadIndex: " if careful else "local read:", end=" ")
        print(f"{old} of {reads} answers were too old")
```

```text
local read: 393 of 1922 answers were too old
ReadIndex:  0 of 730 answers were too old
```

One local read in five was too old. That is a terrible world, of course, with a cut every few ticks. But a server that believes to be the leader *cannot know*, in any world.

Take out the second half of the first `if` in `begin_read`, which waits for a first own entry. We then got 128 answers that were too old in 60 runs.

</details>

<details class="check" markdown="1">
<summary>Solution 4: pre-vote</summary>

```python
# Goes below the program from "In code".
class Polite(Raft):
    """It asks before it raises its term."""

    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self.yes: set[str] = set()

    def stand(self) -> None:
        self.calm()
        self.role, self.yes = "follower", {self.name}
        last = self.last()
        for peer in self.others:
            self.send(peer, "may_i", last=last, last_term=self.term_at(last))

    def on_may_i(self, sender: str, m: Message) -> None:
        mine = (self.term_at(self.last()), self.last())
        complete = (m["last_term"], m["last"]) >= mine
        lonely = self.role != "leader" and self.silence >= 10
        self.send(sender, "you_may", yes=lonely and complete)

    def on_you_may(self, sender: str, m: Message) -> None:
        if self.role == "follower" and m["yes"] and m["term"] == self.term:
            self.yes.add(sender)
            if len(self.yes) >= self.majority:
                self.yes = set()
                super().stand()


def away(server: type[Raft], seed: int) -> tuple[int, bool]:
    """One server is alone for 1000 ticks and comes back. Its term, and is the
    old leader still leading?"""
    world = World(seed, server)
    world.loss = 0
    for _ in range(100):
        world.step()
    leader = max(world.leaders.items())
    alone = next(name for name in world.names if name != leader[1])
    world.side[alone] = 1
    before = world.servers[alone].term
    for _ in range(1000):
        world.step()
    higher = world.servers[alone].term - before
    world.side[alone] = 0
    for _ in range(100):
        world.step()
    return higher, max(world.leaders.items()) == leader


if __name__ == "__main__":
    for server in (Raft, Polite):
        results = [away(server, seed) for seed in range(20)]
        higher = sum(term for term, _ in results) / 20
        kept = sum(still for _, still in results)
        print(f"{server.__name__}: comes back {higher:.0f} terms higher.", end=" ")
        print(f"The old leader still leads in {kept} of 20 runs")
    results = [trial(World(seed, Polite)) for seed in range(60)]
    print("the trial is fine in", results.count("fine"), "of 60 runs")
```

```text
Raft: comes back 65 terms higher. The old leader still leads in 0 of 20 runs
Polite: comes back 0 terms higher. The old leader still leads in 20 of 20 runs
the trial is fine in 60 of 60 runs
```

Did you create `self.yes` in the constructor? We forgot it at first, and the trial found it: a server crashes in the middle of its question, comes back, and gets an answer to a question it does not remember.

</details>

<details class="check" markdown="1">
<summary>Solution 5: snapshots</summary>

```python
# Goes below the program from "In code".
class ShortDisk(Disk):
    def __init__(self) -> None:
        super().__init__()
        self.snapshot = (0, 0, {}, {})  # index, term, state, done


class Compact(Raft):
    """The log loses its front. The first `base` entries live in a snapshot."""

    KEEP = 5

    def __init__(self, name: str, members: list, disk: ShortDisk, seed: int):
        self.base = self.base_term = 0
        super().__init__(name, members, disk, seed)
        self.load(disk.snapshot)

    def load(self, snapshot: tuple) -> None:
        self.base, self.base_term, state, done = snapshot
        self.state, self.done = dict(state), dict(done)
        self.commit = self.applied = self.base
        self.snapshot = snapshot

    def save(self) -> None:
        super().save()
        self.disk.snapshot = self.snapshot

    def last(self) -> int:
        return self.base + len(self.log)

    def term_at(self, index: int) -> int:
        if index <= self.base:
            return self.base_term if index == self.base else 0
        return self.log[index - self.base - 1][0]

    def after(self, index: int) -> list[Entry]:
        return self.log[max(0, index - self.base) :]

    def write(self, index: int, entry: Entry) -> None:
        assert index > self.commit, "a committed entry is deleted"
        del self.log[index - self.base - 1 :]
        self.log.append(entry)

    def carry_out(self) -> None:
        super().carry_out()
        if self.applied - self.base >= self.KEEP:
            term, rest = self.term_at(self.applied), self.after(self.applied)
            self.base, self.base_term, self.log = self.applied, term, rest
            self.snapshot = (self.base, term, dict(self.state), dict(self.done))

    def send_entries(self) -> None:
        super().send_entries()
        for number, (peer, m) in enumerate(self.outbox):
            if m["kind"] == "append" and m["prev"] < self.base:  # already gone
                message = {"kind": "snapshot", "term": self.term}
                self.outbox[number] = (peer, message | {"it": self.snapshot})

    def on_snapshot(self, sender: str, m: Message) -> None:
        if m["term"] < self.term:
            self.send(sender, "answer", ok=False, upto=0)
            return
        self.role = "follower"
        self.calm()
        index, term = m["it"][:2]
        if index > self.commit:
            fits = index <= self.last() and self.term_at(index) == term
            self.log = self.after(index) if fits else []
            self.load(m["it"])
        self.send(sender, "answer", ok=True, upto=m["it"][0])

    def on_append(self, sender: str, m: Message) -> None:
        known = self.base - m["prev"]
        if known > 0 and m["term"] == self.term:  # skip what I have for sure
            if known > len(m["entries"]):
                self.role = "follower"
                self.calm()
                return
            term = self.base_term
            m = m | {"prev": self.base, "prev_term": term}
            m["entries"] = m["entries"][known:]
        super().on_append(sender, m)


class CompactWorld(World):
    def __init__(self, seed: int) -> None:
        super().__init__(seed, Compact)
        self.longest, self.states = 0, {}

    def start(self, name: str) -> None:
        if not isinstance(self.disks[name], ShortDisk):
            self.disks[name] = ShortDisk()
        super().start(name)

    def check(self) -> None:
        """Whoever has carried out equally many entries has the same state."""
        for name, server in self.servers.items():
            if server:
                self.longest = max(self.longest, len(server.log))
                if server.role == "leader":
                    winner = self.leaders.setdefault(server.term, name)
                    assert winner == name, "two leaders in one term"
                state = dict(server.state)
                same = self.states.setdefault(server.applied, state) == state
                assert same, "two servers disagree about the state"


if __name__ == "__main__":
    worlds = [CompactWorld(seed) for seed in range(100)]
    results = [trial(world) for world in worlds]
    print("fine:", results.count("fine"), "of 100")
    print("longest log:", max(world.longest for world in worlds), "entries")
    plain = [World(seed) for seed in range(100)]
    for world in plain:
        trial(world)
    print("without snapshots:", max(len(world.committed) for world in plain))
```

```text
fine: 100 of 100
longest log: 18 entries
without snapshots: 36
```

`on_append` needs one more thought than you might expect. A letter that was sent long ago may begin at a place that is now inside my own snapshot. I no longer have the entry to compare. But everything in a snapshot is committed, so it is right, and the server skips that part of the letter.

And look at the term first. A letter from an old term must change nothing, however little of it is new. Without this check, a late heartbeat from a leader of long ago would turn the leader of today into a follower. No server would forget anything, so the trial says "fine" all the same. We had this mistake in our own program, and it took a review to find it.

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a server
    on the disk:    term, vote, log
    begins anew:    role, commit index, state, the numbers that are done

    any letter with a higher term:   adopt it, forget the vote, follow
    a tick:       the leader sends. Others count, and stand for election
    "ask":        vote, if I am free and the candidate has all I have
    "vote":       with a majority: lead, and write a first own entry
    "append":     be calm. Check the place before. Write. Answer with the
                  place up to which we agree
    "answer":     remember that place, and never go back below it.
                  Commit what a majority has, if it is from my term
    a request:    "done" if this number is done, "not me" if I don't lead,
                  otherwise write it down once and say "wait"

    after each of these:   first save, then send
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from typing import Any

Message = dict[str, Any]
Entry = list  # [term, command]
HEARTBEAT = 3  # ticks between two messages of a leader
PORTION = 3  # entries in one message, at most


class Disk:
    """A disk for the tests. It survives when the server crashes."""

    def __init__(self) -> None:
        self.saved = (0, None, [])

    def save(self, term: int, voted_for: str | None, log: list[Entry]) -> None:
        self.saved = (term, voted_for, log[:])

    def load(self) -> tuple[int, str | None, list[Entry]]:
        term, voted_for, log = self.saved
        return term, voted_for, log[:]


class Raft:
    """One server. Messages, ticks and requests go in. Letters come out."""

    def __init__(self, name: str, members: list[str], disk: Disk, seed: int):
        self.name, self.disk, self.rng = name, disk, random.Random(seed)
        self.others = [member for member in members if member != name]
        self.majority = len(members) // 2 + 1
        self.term, self.voted_for, self.log = disk.load()  # survives a crash
        self.role = "follower"  # all the rest begins anew
        self.commit = self.applied = 0
        self.state: dict[str, int] = {}
        self.done: dict[str, int] = {}  # client -> number of its last command
        self.votes: set[str] = set()  # as a candidate
        self.next: dict[str, int] = {}  # as a leader: what to send to whom
        self.match: dict[str, int] = {}  # as a leader: who has how much
        self.waiting: list = []  # as a leader: commands on their way
        self.outbox: list[tuple[str, Message]] = []
        self.calm()

    def calm(self) -> None:
        self.silence, self.patience = 0, self.rng.randint(10, 20)

    def save(self) -> None:
        self.disk.save(self.term, self.voted_for, self.log)

    def send(self, to: str, kind: str, **more: Any) -> None:
        self.outbox.append((to, {"kind": kind, "term": self.term, **more}))

    # The log counts from 1. Only these four functions touch it.
    def last(self) -> int:
        return len(self.log)

    def term_at(self, index: int) -> int:
        return self.log[index - 1][0] if index > 0 else 0

    def after(self, index: int) -> list[Entry]:
        return self.log[index:]

    def write(self, index: int, entry: Entry) -> None:
        assert index > self.commit, "a committed entry is deleted"
        del self.log[index - 1 :]
        self.log.append(entry)

    # The clock
    def tick(self) -> None:
        self.silence += 1
        if self.role == "leader":
            if self.silence >= HEARTBEAT:
                self.send_entries()
        elif self.silence >= self.patience:
            self.stand()
        self.save()

    def stand(self) -> None:
        self.term, self.role = self.term + 1, "candidate"
        self.voted_for, self.votes = self.name, {self.name}
        self.calm()
        last = self.last()
        for peer in self.others:
            self.send(peer, "ask", last=last, last_term=self.term_at(last))

    # The messages
    def receive(self, sender: str, m: Message) -> None:
        if m["term"] > self.term:
            self.term, self.voted_for, self.role = m["term"], None, "follower"
        getattr(self, "on_" + m["kind"])(sender, m)
        self.save()

    def on_ask(self, sender: str, m: Message) -> None:
        free = self.voted_for in (None, sender)
        mine = (self.term_at(self.last()), self.last())
        complete = (m["last_term"], m["last"]) >= mine
        yes = m["term"] == self.term and free and complete
        if yes:
            self.voted_for = sender
            self.calm()
        self.send(sender, "vote", yes=yes)

    def on_vote(self, sender: str, m: Message) -> None:
        if self.role != "candidate" or m["term"] < self.term or not m["yes"]:
            return
        self.votes.add(sender)
        if len(self.votes) >= self.majority:
            self.role, self.waiting = "leader", []
            self.next = {peer: self.last() + 1 for peer in self.others}
            self.match = {peer: 0 for peer in self.others}
            self.write(self.last() + 1, [self.term, None])  # first an own entry
            self.send_entries()

    def send_entries(self) -> None:
        self.silence = 0
        for peer in self.others:
            prev = self.next[peer] - 1
            entries = self.after(prev)[:PORTION]
            self.send(
                peer,
                "append",
                prev=prev,
                prev_term=self.term_at(prev),
                entries=entries,
                commit=self.commit,
            )

    def on_append(self, sender: str, m: Message) -> None:
        if m["term"] < self.term:
            self.send(sender, "answer", ok=False, upto=0)  # my term says it all
            return
        self.role = "follower"
        self.calm()  # even if I refuse now: the leader is alive
        prev = m["prev"]
        if prev > self.last() or self.term_at(prev) != m["prev_term"]:
            maybe = min(prev - 1, self.last())
            self.send(sender, "answer", ok=False, upto=maybe)
            return
        for index, entry in enumerate(m["entries"], start=prev + 1):
            if index > self.last() or self.term_at(index) != entry[0]:
                self.write(index, entry)
        checked = prev + len(m["entries"])
        self.commit = max(self.commit, min(m["commit"], checked))
        self.carry_out()
        self.send(sender, "answer", ok=True, upto=checked)

    def on_answer(self, sender: str, m: Message) -> None:
        if self.role != "leader" or m["term"] < self.term:
            return
        if m["ok"]:
            self.match[sender] = max(self.match[sender], m["upto"])
        self.next[sender] = max(self.match[sender], m["upto"]) + 1
        stored = sorted([self.last(), *self.match.values()], reverse=True)
        safe = stored[self.majority - 1]
        if safe > self.commit and self.term_at(safe) == self.term:
            self.commit = safe
            self.carry_out()

    # The clients
    def carry_out(self) -> None:
        new = self.after(self.applied)[: self.commit - self.applied]
        for _, command in new:
            self.applied += 1
            if command is None:
                continue  # the first entry of a new leader
            client, number, name, amount = command
            if number > self.done.get(client, 0):  # not done yet
                self.state[name] = self.state.get(name, 0) + amount
                self.done[client] = number

    def request(self, command: list) -> str:
        """A client asks, and asks again, until it hears "done"."""
        client, number, *_ = command
        if number <= self.done.get(client, 0):
            return "done"
        if self.role != "leader":
            return "not me"
        if command not in self.waiting:
            self.waiting.append(command)
            self.write(self.last() + 1, [self.term, command])
            self.save()
            self.send_entries()
        return "wait"


class World:
    """Five servers, a client, and a network that is as bad as we like."""

    def __init__(self, seed: int, server: type[Raft] = Raft) -> None:
        self.rng, self.make = random.Random(seed), server
        self.names = ["n1", "n2", "n3", "n4", "n5"]
        self.disks = {name: Disk() for name in self.names}
        self.servers: dict[str, Raft | None] = {}
        for name in self.names:
            self.start(name)
        self.now, self.letters, self.crashes = 0, [], 0
        self.loss = 0.2  # one letter in five gets lost
        self.side = dict.fromkeys(self.names, 0)  # who can reach whom
        self.leaders: dict[int, str] = {}  # term -> who won it
        self.committed: list[Entry] = []  # what somebody has called safe
        self.number, self.contact, self.asked = 1, "n1", 0  # the client

    def start(self, name: str) -> None:
        seed = self.rng.randrange(10**9)
        self.servers[name] = self.make(name, self.names, self.disks[name], seed)

    def trouble(self) -> None:
        for name in self.names:
            if self.servers[name] and self.rng.random() < 0.02:
                self.servers[name] = None  # a crash. Only the disk is left
                self.crashes += 1
            elif not self.servers[name] and self.rng.random() < 0.3:
                self.start(name)
        if self.rng.random() < 0.05:  # cut the network in two, or repair it
            cut = self.rng.randint(0, 1)
            self.side = {name: self.rng.randint(0, cut) for name in self.names}

    def calm_down(self) -> None:
        self.loss, self.side = 0, dict.fromkeys(self.names, 0)
        for name in self.names:
            if not self.servers[name]:
                self.start(name)

    def post(self, name: str) -> None:
        for to, message in self.servers[name].outbox:
            copies = 2 if self.rng.random() < self.loss / 4 else 1
            for _ in range(copies):
                if self.rng.random() >= self.loss:
                    arrival = self.now + self.rng.randint(1, 8)
                    self.letters.append((arrival, to, name, message))
        self.servers[name].outbox = []

    def step(self) -> None:
        self.now += 1
        if self.loss:
            self.trouble()
        due = [x for x in self.letters if x[0] <= self.now]
        self.letters = [x for x in self.letters if x[0] > self.now]
        for _, to, sender, message in due:
            if self.servers[to] and self.side[to] == self.side[sender]:
                self.servers[to].receive(sender, message)
                self.post(to)
        for name, server in self.servers.items():
            if server:
                server.tick()
                self.post(name)
        self.check()

    def ask(self) -> None:
        """One client. Its command number n adds n to x."""
        server, answer = self.servers[self.contact], "not me"
        if server:
            answer = server.request(["bob", self.number, "x", self.number])
            self.post(self.contact)
        self.asked += 1
        if answer == "done":
            self.number, self.asked = self.number + 1, 0
        elif answer == "not me" or self.asked > 40:  # try somebody else
            self.contact, self.asked = self.rng.choice(self.names), 0

    def check(self) -> None:
        """What must be true at every moment."""
        for name, server in self.servers.items():
            if not server:
                continue
            if server.role == "leader":
                winner = self.leaders.setdefault(server.term, name)
                assert winner == name, "two leaders in one term"
            safe = server.log[: server.commit]
            self.committed += safe[len(self.committed) :]
            agree = safe == self.committed[: len(safe)]
            assert agree, "two servers disagree about a committed entry"


def trial(world: World) -> str:
    """Trouble for a while, then calm weather. What went wrong?"""
    try:
        for _ in range(400):
            world.step()
            world.ask()
        world.calm_down()
        goal = world.number + 3
        for _ in range(600):
            world.step()
            if world.number < goal:
                world.ask()
                continue
            sums = [server.state.get("x", 0) for server in world.servers.values()]
            if sums == [sum(range(goal))] * 5:  # every command, exactly once
                return "fine"
    except AssertionError as problem:
        return str(problem)
    if world.number < goal:
        return "nothing moves any more"
    return "a command is lost, or counted twice"


if __name__ == "__main__":
    worlds = [World(seed) for seed in range(200)]
    results = [trial(world) for world in worlds]
    print("fine:", results.count("fine"), "of", len(results))
    print("crashes survived:", sum(world.crashes for world in worlds))
    print("elections won:   ", sum(len(world.leaders) for world in worlds))
    print("commands done:   ", sum(world.number - 1 for world in worlds))
```

</div>
</div>

Output:

```text
fine: 200 of 200
crashes survived: 7399
elections won:    1317
commands done:    1830
```

## At work: three real processes

Now for the other half of the promise. The class `Raft` does not know that it has been living in an invented world. Give it a real one: a socket for the letters, a file for the disk, and the clock of your machine for the ticks. Nothing in the class changes.

(A **socket** is the place where a program hands letters to the network and takes them out. `bind` gives it an address, `sendto` sends a letter, and `recvfrom` waits for one. `SOCK_DGRAM` stands for the simplest kind, single letters without a connection.)

```python
# Goes below the program from "In code".
import json
import multiprocessing
import os
import socket
import tempfile
import time
from pathlib import Path

HOME = "127.0.0.1"  # this machine


class File:
    """A real disk, with the same two functions as `Disk`."""

    def __init__(self, path: Path) -> None:
        self.path, self.saved = path, [0, None, []]
        if path.exists():
            self.saved = json.loads(path.read_text())

    def load(self) -> list:
        return json.loads(json.dumps(self.saved))  # a copy

    def save(self, term: int, voted_for: str | None, log: list[Entry]) -> None:
        if [term, voted_for, log] == self.saved:
            return  # nothing new
        self.saved = [term, voted_for, log[:]]
        new = self.path.with_suffix(".new")
        with open(new, "w") as file:
            json.dump(self.saved, file)
            file.flush()
            os.fsync(file.fileno())
        os.replace(new, self.path)


def serve(name: str, ports: dict[str, int], folder: str) -> None:
    """One process, with a real clock, a real network and a real disk."""
    raft = Raft(name, list(ports), File(Path(folder, name)), seed=ports[name])
    next_tick = time.monotonic()
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as line:
        line.bind((HOME, ports[name]))
        while True:
            line.settimeout(max(0.001, next_tick - time.monotonic()))
            try:
                data, address = line.recvfrom(65_000)
                sender, message = json.loads(data)
                if sender == "client":
                    answer = [message[1], raft.request(message), raft.state]
                    line.sendto(json.dumps(answer).encode(), address)
                else:
                    raft.receive(sender, message)
            except OSError:
                pass  # no letter in this tick
            if time.monotonic() >= next_tick:
                next_tick = time.monotonic() + 0.01
                raft.tick()
            for to, message in raft.outbox:
                data = json.dumps([name, message]).encode()
                line.sendto(data, (HOME, ports[to]))
            raft.outbox = []


class Client:
    def __init__(self, ports: dict[str, int]) -> None:
        self.ports, self.names, self.leader = ports, list(ports), ""
        self.line = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.line.settimeout(0.05)

    def ask(self, name: str, number: int) -> tuple[str, dict]:
        letter = ["client", ["bob", number, "x", number]]
        self.line.sendto(json.dumps(letter).encode(), (HOME, self.ports[name]))
        try:
            while True:
                about, answer, state = json.loads(self.line.recv(65_000))
                if about == number:  # and not a late answer to an old question
                    return answer, state
        except OSError:
            return "no answer", {}

    def add(self, first: int, last: int) -> None:
        for number in range(first, last + 1):
            waited = 0
            while (answer := self.ask(self.names[0], number)[0]) != "done":
                waited += 1
                if answer == "wait" and waited < 40:
                    self.leader = self.names[0]
                    time.sleep(0.005)
                else:  # silent, or it has said "wait" for too long
                    self.names.append(self.names.pop(0))
                    waited = 0


def free_ports(names: list[str]) -> dict[str, int]:
    lines = [socket.socket(socket.AF_INET, socket.SOCK_DGRAM) for _ in names]
    for line in lines:
        line.bind((HOME, 0))  # 0: any port that is free
    ports = {name: x.getsockname()[1] for name, x in zip(names, lines)}
    for line in lines:
        line.close()
    return ports


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as folder:
        ports, servers = free_ports(["n1", "n2", "n3"]), {}

        def start(name: str) -> None:
            servers[name] = multiprocessing.Process(
                target=serve, args=(name, ports, folder), daemon=True
            )
            servers[name].start()

        for name in ports:
            start(name)
        client = Client(ports)
        client.add(1, 10)
        print("commands 1 to 10 are done")

        dead = client.leader
        servers[dead].kill()
        servers[dead].join()
        print("the process of the leader has been killed")
        client.add(11, 20)
        print("commands 11 to 20 are done. The leader is a new one:", end=" ")
        print(client.leader != dead)

        start(dead)
        sums = []
        for name in sorted(ports, key=lambda name: name != dead):
            while (reply := client.ask(name, 20))[0] != "done":
                time.sleep(0.005)
            sums.append(reply[1]["x"])
        print("x on the server that came back:", sums[0])
        print("x on the two others:", *sums[1:])
        for server in servers.values():
            server.kill()
            server.join()
```

```text
commands 1 to 10 are done
the process of the leader has been killed
commands 11 to 20 are done. The leader is a new one: True
x on the server that came back: 210
x on the two others: 210 210
```

Run it. These are three processes that talk over the network, each with its own file. `kill()` is the hard way out: the operating system stops the process at once, whatever it is doing, and nobody can tidy up. The other two notice the silence, elect a leader, and go on. The killed one comes back, reads its file, and gets what it has missed.

Look at how thin this layer is. `serve` waits for a letter or for the next tick, hands it over, and empties the outbox. The letters travel by [UDP](/networking/transport/ports-and-udp/), which may lose, repeat and reorder them, and that is all right, because the server was built for exactly that. `File` replaces its file in the three steps of [Saving a small file](/distributed-systems/consensus/raft-log-replication/#at-work-what-saved-really-means). And the client checks `about == number`, because a late answer about command 11 is no answer about command 12.

**Take the shape with you.** You will hardly ever write Raft again. But any program that has complicated rules and talks to an unreliable world can be cut in the same place: a payment that waits for a bank, a download that tries again, a shopping session that expires, the rules of an online game.

- Put the rules into a class that is *told* what happens, including that time has passed, and that *returns* what should be done.
- Keep the part with sockets, files and timers so thin that there is hardly anything in it to get wrong.
- Then test the rules with an invented clock and an invented network, in milliseconds, with a thousand seeds.

If you have ever had a test that contained `sleep(5)` and failed once a week, this is the way out. The page about testing cuts [a small program](/distributed-systems/operations/testing/#at-work-a-clock-that-doesnt-wait) in this way.

## Pitfalls at work

The steps above build a server and a test world that is nastier than the real one. This section is about the two ways in which such a test world lets you down all the same. Each heading is a question that somebody with experience asks of a test with an invented clock and an invented network. Ask it of your own first. Then read what it finds.

### What can the real world do that my invented one can't?

**It shows itself like this.** The three real processes run for weeks. Then one of them is switched off for a day. When it comes back, it never catches up, and its file stops growing. In the invented world, a server that was away always caught up.

The invented network loses letters, repeats them and delivers them late. It has no idea of *size*. The real one does.

```python
# This one stands alone.
import json
import socket

if __name__ == "__main__":
    receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    receiver.bind(("127.0.0.1", 0))  # 0: any free port
    sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    for behind in (10, 1000, 5000):  # how many entries the follower lacks
        entries = [{"term": 3, "command": f"add {n}"} for n in range(behind)]
        letter = json.dumps({"kind": "append", "entries": entries}).encode()
        try:
            sender.sendto(letter, receiver.getsockname())
            result = "sent"
        except OSError as error:
            result = f"OSError: {error.strerror}"
        print(f"{behind:5} entries, {len(letter):7,} bytes: {result}")
    receiver.close()
    sender.close()
```

```text
   10 entries,     361 bytes: sent
 1000 entries,  34,921 bytes: sent
 5000 entries, 178,921 bytes: OSError: Message too long
```

One letter of this kind may carry about 65,000 bytes. A leader that sends a follower "everything you lack" in one letter does well for months, as long as nobody lacks much. On the day when somebody lacks 5,000 entries, the letter is too long, every time, for ever. The one situation that needs the catching-up is the one in which it can't work. Every channel has such a limit: a web server refuses a body above some megabytes, and a queue refuses a message above its size.

A test only finds what its world can do. So make a list of what the real thing can do and the invented one can't, and go through it once.

| The real world can | Does your invented world? |
| --- | --- |
| refuse a letter that is too long | Give it a limit, lower than the real one |
| stop the whole program for 30 seconds, and then let it go on | Let the clock jump, and not only tick |
| fail a write to the disk, or fill the disk | Let `save` raise an error now and then |
| deliver a letter from before the receiver's restart | Keep letters across a crash |
| be slow in one direction only | Cut and delay each direction by itself |

**What to do.** For each row, decide: teach it to the invented world, or write down that it is not tested. For the size, the rule belongs in the class and not in the thin layer: "at most 100 entries in one letter". Then the invented world can check it, with a limit of its own.

**The question:** "what is the largest, the latest and the most broken thing that the real channel can hand me, and has my test ever handed me one?"

### Is run 57 really the same tomorrow?

**It shows itself like this.** The nightly test fails with seed 4411. On your machine, seed 4411 passes, ten times of ten.

Step 7 promised that a seed makes a run repeatable. That holds only if *everything* that varies comes from the seeded generator. In Python, one thing that doesn't is easy to overlook: the order in which a set of texts is walked through. It is different in every start of the program, on purpose.

```python
# This one stands alone.
import subprocess
import sys

RUN = """
import random
rng = random.Random(57)  # the seed
servers = {"n1", "n2", "n3", "n4", "n5"}
print("crashes first:", rng.choice(%s))
"""

if __name__ == "__main__":
    for way in ("list(servers)", "sorted(servers)"):
        answers = set()
        for process in range(20):  # 20 fresh starts of Python, same seed
            command = [sys.executable, "-c", RUN % way]
            done = subprocess.run(command, capture_output=True, text=True)
            answers.add(done.stdout.strip())
        same = "the same" if len(answers) == 1 else "NOT the same"
        print(f"rng.choice({way}): {same} in all 20")
```

```text
rng.choice(list(servers)): NOT the same in all 20
rng.choice(sorted(servers)): the same in all 20
```

The seed is the same, and the generator gives the same number each time. But "the third element of the set" is another server in another process, so another server crashes first, and from there the whole run is another run. Sorting gives the set an order that doesn't depend on the start.

The usual leaks are these: the order of sets, the real clock, a random generator that is shared with code that you don't control, threads, and anything that is read from the machine, such as a free port.

**What to do.** Test the test. Run the same seed in two fresh processes and compare a fingerprint of all that happened, for example a hash of every letter in the order of sending. Do that in the same nightly job. And print the seed with every failure, together with the version of the program and of Python.

**The question:** "if I run this seed twice, in two fresh starts, do I get the same letters in the same order?"

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>The rules for a payment live in a class that is told what happens, as this page says, and it passes 10,000 seeds. In production, a customer was charged twice after the virtual machine had been stopped for 40 seconds and went on.</summary>

*What can the real world do that my invented one can't?* Stop everything and go on. In the test, time arrives in small ticks, so the class always sees "5 ms have passed". After the stop, it was told "40,000 ms have passed" in one piece. Its limit for waiting had run out, and so had the answer that was still on its way, and the rules had never met the two in the same moment. Let the invented clock jump by a random, sometimes large amount. Then this is run number so-and-so, and it can be repeated.

</details>

<details class="check" markdown="1">
<summary>A test with a fixed seed fails about once in thirty nightly runs, always differently. The team has added the seed to the failure message. Running that seed again never fails.</summary>

*Is run 57 really the same tomorrow?* No, and the seed in the message is of no use until it is. Something in the run doesn't come from the generator. Find it with two fresh starts of one seed and a fingerprint of the run, and look for the first letter that differs. Then look at what decided that letter: most often a set or a real clock.

</details>

<details class="check" markdown="1">
<summary>A service sends each change of a customer record to another service as one message. For most customers this has worked for years. For three large customers, the other service has shown data from last spring ever since.</summary>

It is the letter that is too long, in another channel. The record of a large customer grew past the limit of the queue. Since then, every message for these three is refused, and the sender writes a line into a log that nobody reads. Small things got through, so nothing looked broken. Look for the limit of every channel, and test with the largest thing that you have, and with one that is larger. And a message that can't be sent must be an alarm and not a log line.

</details>

## Where it shows up

- **etcd's Raft library** has the shape of Step 1. It contains [no network and no disk](https://github.com/etcd-io/raft). The program around it calls `Tick` and `Step`, and collects from `Ready` what has to be saved and sent. The same library, or a descendant of it, runs inside CockroachDB, and TiKV uses a translation into Rust.
- **FoundationDB** and **TigerBeetle** are whole databases that are tested in an invented world with a seed. [Testing Distributed Systems](/distributed-systems/operations/testing/) shows how far one can take that.
- **MIT's course on distributed systems** lets its students build a Raft server in four steps, with [a famous set of tests](https://pdos.csail.mit.edu/6.824/labs/lab-raft1.html). They are written in Go. If you know some Go, or want to learn it, that is the best next step after this page.

## The paper

Figure 2 of the Raft paper is the whole algorithm on one page. When people see it for the first time, it is a wall of small print. Open it now, and find each line of it in the program above. Then look for the five decisions of this page, and see which of them are in there.

{% include paper.html id="ongaro-2014" %}

## Limits

- **It is a server for learning.** The whole log is written to the disk for every change. There is no change of members, no encryption, and nobody checks who sends a letter.
- **A client may have only one command under way.** "Number 6 is done" is taken to mean that 5 is done as well. A client that sends 5 and 6 at the same time can lose number 5 without noticing.
- **The table of done numbers grows with the number of clients.** Real systems give each client a session that ends when it has been silent for a while.
- **Slow on purpose.** The leader sends each entry as it comes, and each waits for a disk. Real servers collect what arrives in the meantime and write it in one go.
- **A test cannot prove anything.** 8,000 more runs of this server were fine, and one rule could still be missing. For the core of an algorithm, people also use tools that go through *all* orders of events of a small case. See [Testing Distributed Systems](/distributed-systems/operations/testing/).

## Check yourself

<details class="check">
<summary>A server had carried out 40 entries when it crashed. With which commit index and which state does it start again, and why is nothing lost?</summary>
<p>With commit index 0 and an empty state. Its log is on the disk. As soon as a leader tells it how far the log is committed, it goes through the 40 entries again and arrives at the same state. What it must not do is remember the number 40 and forget the state.</p>
</details>

<details class="check">
<summary>A leader sends entries 1 to 3, then 4 to 6. It gets one "yes" without a number. What may it conclude?</summary>
<p>Only that this follower is alive. The "yes" may belong to the first letter while the second one got lost. If the leader writes down "has 6", it may count entry 6 as stored on a majority when it is not. An answer has to name what it is about.</p>
</details>

<details class="check">
<summary>For five minutes, a client gets the answer "wait" from the same server, for the same command. What has probably happened, and what should the client do?</summary>
<p>The server is a leader that is cut off from the others. It has written the command down and cannot get it to a majority. It does not know that there is a new leader by now. The client should ask another server, with the same number. If the command does arrive twice, it is still carried out only once.</p>
</details>

<details class="check">
<summary>Your test runs 1,000 seeds and all of them are green. Name two ways in which it could still be worth nothing.</summary>
<p>The server may do nothing at all: no elections, no commands, and so no violations. Count what has happened, and check that things move at the end. Or the test may be too kind: the bad case never comes up. Take a rule away and see whether the test notices. If it does not, make the world nastier, or write that one story by hand.</p>
</details>

<details class="check">
<summary>A colleague's class for payments calls the bank, sleeps for two seconds, and tries again, all inside one method. The tests take four minutes. What do you suggest?</summary>
<p>Cut it in two. One class decides: it is told "the bank said no", "no answer came" or "two seconds have passed", and it returns "ask again", "give up" or "done". A thin layer around it makes the real calls and waits. The decisions can then be tested with invented events, thousands of them in a second, and the case "the answer came just after we gave up" is one more line in a test.</p>
</details>

<details class="check">
<summary>Why does the server put letters into an outbox instead of sending them at once?</summary>
<p>For two reasons. The disk must come first: a vote that is sent and then forgotten in a crash can be given twice. With an outbox, everything is saved before anything leaves. And whoever empties the outbox decides what happens to the letters. In the test that is an invented network, in the real cluster a socket.</p>
</details>
