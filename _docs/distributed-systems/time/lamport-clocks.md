---
title: Lamport Clocks and Happens-Before
description: Order events across machines without any clock, using a counter and one rule. Covers the happens-before relation and the 1978 paper that started the field.
kind: concept
level: Intermediate
time: 60 min
prereqs:
  - /distributed-systems/time/physical-clocks/
next:
  - /distributed-systems/time/vector-clocks/
  - /distributed-systems/consensus/the-problem/
papers:
  - lamport-1978
---

## The problem

Alice posts a question in a group chat. Bob answers it. Carol's phone shows Bob's answer above Alice's question, because the two messages took different routes and the answer arrived first.

Sorting by wall-clock time would not fix this reliably, as the [last page](/distributed-systems/time/physical-clocks/) showed. But look at what Carol actually needs. She does not need to know *when* each message was sent. She needs **causes to come before their effects**. An answer can never come before its question.

## Building the idea

### Step 1: Define "before" without a clock

Say that event `a` **happened before** event `b`, written `a → b`, in exactly three cases:

1. Both happened on the same machine, and `a` came first there.
2. `a` is the sending of a message and `b` is the receiving of that message.
3. There is a chain: `a → c` and `c → b`.

That is the whole definition. It captures "information from `a` could have reached `b`".

### Step 2: Some events have no order

If neither `a → b` nor `b → a`, the two events are **concurrent**. Neither could have influenced the other. Alice typing on her phone and Dave typing on his, with no message between them yet, are concurrent, whatever their wristwatches say.

So happens-before is a **partial order**: some pairs are ordered, some are not. Lamport borrowed the picture from special relativity, where two events too far apart for light to connect have no agreed order either.

### Step 3: A counter that respects the order

Give every process a counter, starting at 0. A counter that orders events without reading the time of day is called a **logical clock**, and this one is the **Lamport clock**. It has three rules:

```text
before any event of your own:   counter = counter + 1
when you send a message:        attach your counter
when you receive a message:     counter = max(counter, attached) + 1
```

The receive rule is the trick. If a message arrives stamped 7 and your counter says 3, you jump to 8. You have just learned that at least 7 things happened in the world before this moment.

Run the chat through the rules. Everyone starts at 0.

```text
Alice sends the question          Alice 0 -> 1     question stamped 1
Bob receives it                   Bob   max(0, 1) + 1 = 2
Bob sends the answer              Bob   2 -> 3     answer stamped 3
Carol receives the answer first   Carol max(0, 3) + 1 = 4
Carol receives the question       Carol max(4, 1) + 1 = 5
```

The answer is stamped 3 and the question 1, whatever order they reached Carol in. Bob's answer cannot have a stamp below 3. He could not answer before he had received the question, receiving it pushed his counter to 2, and sending adds one more.

### Step 4: What the numbers promise

Write `L(a)` for the stamp of the event `a`. If `a → b`, then `L(a) < L(b)`. Causes always get smaller numbers than their effects.

The reverse does **not** hold. `L(a) < L(b)` does not mean `a` happened before `b`. They might be concurrent, with numbers that happen to differ. A Lamport timestamp can tell you an order that is consistent with causality. It cannot tell you whether two events were actually related.

### Step 5: From partial order to total order

Sort all events by `(counter, process id)`. Ties on the counter are broken by the id. Now every machine that sorts the same events gets the **same single list**, and that list never puts an effect before its cause.

This is a big deal. If every machine processes the same commands in the same order, they all end in the same state, with no coordinator. Lamport's paper notes this almost in passing. It is the seed of [state machine replication](/distributed-systems/consensus/replicated-log/), which the consensus stage is built on.

### Step 6: What sorting does not repair

Look at Carol's phone again, at the moment when only the answer has arrived. The screen says "Room 4", and nothing else. Sorting one message is no help, and the stamp 3 does not say that anything is missing. Bob could have reached 3 all by himself.

So the stamps put things in order *once they are all there*. Carol needs something for the time before that, and it is simple. The answer has to say what it answers, and the phone has to **hold it back** until that message is on the screen.

```text
question  (1, Alice)  "Where is the meeting?"
answer    (3, Bob)    "Room 4"          answers (1, Alice)

Carol's phone receives (3, Bob):   (1, Alice) is not here yet. Wait.
Carol's phone receives (1, Alice): show it. Now show (3, Bob) as well.
```

The pair `(stamp, sender)` is of use here too. No two messages have the same pair, so it is a perfect name for a message. Showing a message only after everything that it depends on is called **causal delivery**.

The name does a second job. Messages that are sent again when no answer came, or that reach a phone on two ways, arrive twice. If the phone already has a message with this name, it drops the second one.

### Step 7: When may you act on the sorted list?

Showing a chat is harmless, because a screen can be corrected. Now suppose the messages are commands: "withdraw 50". You cannot take that back when an earlier command turns up a second later. How do you know that nothing with a smaller stamp is still on its way?

You know it when two things are true:

1. You have heard from *every* other process with a stamp larger than the one you want to act on. Its counter has passed that point, so it will never again send a smaller one.
2. The messages of each sender arrive in the order in which they were sent. Otherwise an old one could still be underway. (A single TCP connection gives you that.)

Now read the first condition again: from *every* process. If one of them is silent, because it crashed or because it has nothing to say, nobody can act on anything. This is the weak point of a system that is ordered by counting alone. The stage on [consensus](/distributed-systems/consensus/the-problem/) replaces "every process" by "more than half", and that takes a good deal more work.

## What people get wrong

- **"A Lamport timestamp says when something happened."** It says nothing about when. It is the length of the longest chain of events that leads up to this one, so it is not even a count of all that came before. Two machines that have never exchanged a message have counters with no relation at all.
- **"Smaller stamp, so it happened first."** Only the other direction is guaranteed: a cause has a smaller stamp than its effect. Two unrelated events can get different numbers or the same one, and it means nothing either way.
- **"Concurrent means at the same time."** It means neither could have known about the other. Two events an hour apart are concurrent if no message connects them.
- **"The total order is the true order."** It is *an* order that never contradicts causality, with the ties and the unrelated pairs settled arbitrarily. Its value is that everyone settles them the same way.
- **"The counter measures how busy a process is."** After one receive from a busy peer, an idle process's counter jumps to match. The number reflects what it has heard about, not what it has done.
- **"With a total order, replicas can apply operations as they arrive."** A replica must also know that nothing with a smaller stamp is still on its way. Step 7 says when that is the case, and why one silent process is enough to stop everybody.

## Try it yourself

{% include viz.html type="spacetime" mode="lamport" %}

Three processes drawn as horizontal lines, with time running left to right and messages as diagonal arrows.

1. Step through the default scenario and predict each counter before it appears.
2. Two of the three receives make the counter jump by more than one. Find them. Why doesn't the third one jump?
3. Click two events. The panel says whether one happened before the other or they are concurrent, and shows their Lamport numbers. Find a concurrent pair whose numbers differ.
4. Switch on **Total order** to see the events numbered in `(counter, id)` order.

## Build it by hand

You will build a process that carries a Lamport clock, send messages between three of them, and use the stamps to put a jumbled conversation back in order. Then you will build a phone that holds an answer back until its question is there. The clock itself is two lines. Type them anyway: the `max` is easy to get wrong.

### Build 1: A message

```python
import random
from typing import NamedTuple


class Message(NamedTuple):
    stamp: int
    sender: str
    text: str
    answers: tuple[int, str] | None = None  # (stamp, sender) of the message that it answers
```

The stamp stands first and the sender second. That order of the fields is deliberate, and Build 3 uses it.

### Build 2: A process with a counter

```python
class Process:
    def __init__(self, name: str) -> None:
        self.name = name
        self.clock = 0
        self.inbox: list[Message] = []
        self.events: list[str] = []  # what happened here, with the stamps

    def send(self, text: str, to: Message | None = None) -> Message:
        self.clock += 1
        self.events.append(f"{self.clock} sends {text!r}")
        message = Message(self.clock, self.name, text, to[:2] if to else None)
        self.inbox.append(message)  # my own words are on my screen as well
        return message

    def receive(self, message: Message) -> None:
        self.clock = max(self.clock, message.stamp) + 1
        self.events.append(f"{self.clock} receives {message.text!r}")
        self.inbox.append(message)

    def screen(self) -> list[Message]:
        return sorted(self.inbox)  # by stamp, and then by sender
```

The counter is the entire clock. It has no connection to the time of day.

- **`send`** is an event, so it advances the counter. The new value travels with the message. That stamp is how one process's sense of order reaches another.
- **`receive`** is the line that makes it a Lamport clock. Jump to whichever is larger, your own counter or the stamp on the message, and then add one for the receive event itself. So a receive always gets a larger number than the send that caused it, however far behind the receiver was.
- **`screen`** sorts. Python compares two tuples by their first field, and by the second one if the first are equal. So `sorted` orders by stamp and breaks ties by sender name. That is the total order from Step 5, and every process that sorts this way arrives at the same sequence.

### Build 3: Use the stamps

Deliver a question and its answer to Carol in the wrong order, then sort her inbox.

```python
alice, bob, carol = Process("Alice"), Process("Bob"), Process("Carol")
question = alice.send("Where is the meeting?")
bob.receive(question)
answer = bob.send("Room 4", to=question)
carol.receive(answer)  # the answer overtakes the question on the way to Carol
carol.receive(question)
alice.receive(answer)
for person in (alice, bob, carol):
    print(f"{person.name:6}", ", ".join(person.events))
print("Carol's messages as they came: ", [m.text for m in carol.inbox])
print("Carol's messages sorted:       ", [m.text for m in carol.screen()])
```

### Build 4: A phone that holds back

```python
class PatientProcess(Process):
    """Holds a message back until the one that it answers is on the screen."""

    def screen(self) -> list[Message]:
        shown: list[Message] = []
        for message in sorted(self.inbox):  # a cause has a smaller stamp, so it comes first
            if message.answers is None or message.answers in [m[:2] for m in shown]:
                shown.append(message)
        return shown
```

`m[:2]` is the first two fields of a message, its stamp and its sender. Together they are the message's name, and `answers` holds such a name.

One pass through the sorted messages is enough, even for a long chain of answers to answers. A cause always has a smaller stamp than its effect. So by the time the loop reaches an answer, it has already dealt with the question.

```python
dave = PatientProcess("Dave")
dave.receive(answer)
print("Dave has only the answer, sees:", [m.text for m in dave.screen()])
dave.receive(question)
print("Dave has both, and sees:       ", [m.text for m in dave.screen()])
```

While only the answer is there, Dave sees nothing. A real phone would write "loading a message" in its place.

### Build 5: A thousand chats

```python
def answer_without_question(screen: list[Message]) -> bool:
    names = [message[:2] for message in screen]
    return any(m.answers is not None and m.answers not in names for m in screen)


def conversation(kind: type[Process], seed: int) -> bool:
    """Four people, twelve comments. Did a phone ever show an answer without its question?"""
    rng = random.Random(seed)
    people = [kind(name) for name in "ABCD"]
    on_the_way: list[tuple[Process, Message]] = []
    written, wrong = 0, False
    while written < 12 or on_the_way:
        if written < 12 and (not on_the_way or rng.random() < 0.3):
            writer = rng.choice(people)
            seen = writer.screen()
            topic = rng.choice(seen) if seen and rng.random() < 0.6 else None
            message = writer.send(f"comment {written}", topic)
            on_the_way += [(person, message) for person in people if person is not writer]
            written += 1
        else:
            person, message = on_the_way.pop(rng.randrange(len(on_the_way)))
            person.receive(message)
            wrong = wrong or answer_without_question(person.screen())
    return wrong
```

Four people write twelve comments, and each one is a new topic or an answer to something on the writer's screen. The messages arrive in random order. After each arrival, the program looks at that person's screen.

```python
for kind in (Process, PatientProcess):
    wrong = sum(conversation(kind, seed) for seed in range(1000))
    print(f"{kind.__name__:15} answer without its question in {wrong} of 1000 chats")
```

### Check it

- Bob's answer must carry a larger stamp than Alice's question, because Bob received the question first.
- Carol's sorted view must show the question before the answer.
- With plain sorting, three of four chats have a moment in which somebody sees an answer without its question. With the patient phone, none has.
- Break it on purpose: change `receive` to `self.clock += 1`, without the `max`. Have a process that has done nothing receive a message stamped 9. Its next send is stamped 2, smaller than a message it has already seen. Cause now has a larger number than effect.

### Take it further

Each exercise has its result in brackets. The solutions are below.

1. **All pairs.** Three processes start at 0. A sends m1 to B, and B then sends m2 to C. Before m2 arrives, C does two local events. Write down the six events with their stamps. For each of the 15 pairs, decide whether one happened before the other, and compare with the stamps. (9 pairs are ordered, and the cause always has the smaller stamp. 6 are concurrent, and 4 of those have different stamps)
2. **A lock without a server.** This one is hard. Build the algorithm from Lamport's paper, with which processes take turns at a [lock](/distributed-systems/concurrency/locks-and-deadlock/) without anybody in charge. The rules are below. Run it with a random scheduler. (Six entries by three processes, never two inside, in 2,000 of 2,000 runs. When the messages of one sender may overtake each other, it goes wrong in some runs)
3. **Real threads.** Run three processes as threads that send to each other through `queue.Queue`, with short random sleeps. (Every receive has a larger stamp than its send, in every run)

<details class="check" markdown="1">
<summary>The rules for 2</summary>

- **To ask for the lock:** note your own request `(stamp, name)`, and send it to all the others.
- **When a request arrives:** note it, and send an "ack" back with your new stamp.
- **You may enter** when your request is the smallest of all that you know, *and* you have received something with a larger stamp than your request from every other process.
- **To leave:** remove your request, and send a "release" to all the others, who remove it too.
- Keep one queue for each pair of processes, sender and receiver, and let the scheduler choose a queue. Then the messages of one sender stay in order. Afterwards, take a random message out of the queue and not the first one, and see what breaks.

</details>

<details class="check" markdown="1">
<summary>Solution 1: all pairs</summary>

```python
from itertools import combinations

# name: (stamp, the events directly before it)
EVENTS = {
    "A sends m1": (1, []),
    "B gets m1": (2, ["A sends m1"]),
    "B sends m2": (3, ["B gets m1"]),
    "C local 1": (1, []),
    "C local 2": (2, ["C local 1"]),
    "C gets m2": (4, ["C local 2", "B sends m2"]),
}


def before(a: str, b: str) -> bool:
    """a happened before b, directly or through a chain."""
    return any(a == c or before(a, c) for c in EVENTS[b][1])


if __name__ == "__main__":
    pairs = list(combinations(EVENTS, 2))
    ordered = [(a, b) for a, b in pairs if before(a, b) or before(b, a)]
    concurrent = [pair for pair in pairs if pair not in ordered]
    for a, b in ordered:
        first, second = (a, b) if before(a, b) else (b, a)
        assert EVENTS[first][0] < EVENTS[second][0]  # cause < effect, always
    print(len(ordered), "ordered pairs, and every cause has the smaller stamp")
    print(len(concurrent), "concurrent pairs:")
    for a, b in concurrent:
        print(f"  {a:10} ({EVENTS[a][0]})   {b:10} ({EVENTS[b][0]})")
```

```text
9 ordered pairs, and every cause has the smaller stamp
6 concurrent pairs:
  A sends m1 (1)   C local 1  (1)
  A sends m1 (1)   C local 2  (2)
  B gets m1  (2)   C local 1  (1)
  B gets m1  (2)   C local 2  (2)
  B sends m2 (3)   C local 1  (1)
  B sends m2 (3)   C local 2  (2)
```

Four of the six concurrent pairs have different stamps. "C local 1" has the stamp 1 and "B sends m2" has 3, and still neither came before the other. So a smaller stamp proves nothing. Only "not larger" can be used: "C gets m2" with its 4 cannot have caused anything with a stamp of 4 or less.

</details>

<details class="check" markdown="1">
<summary>Solution 2: a lock without a server</summary>

```python
# Goes below the program from "In code".
class LockProcess:
    def __init__(self, name: str, others: str, send) -> None:
        self.name, self.others, self.send = name, others, send
        self.clock, self.todo = 0, 2  # wants the lock twice
        self.heard = dict.fromkeys(others, 0)  # largest stamp from each
        self.requests: list[tuple[int, str]] = []
        self.mine: tuple[int, str] | None = None
        self.inside = False

    def tell_all(self, kind: str, request=None) -> None:
        self.clock += 1
        for other in self.others:
            self.send(self.name, other, (kind, self.clock, self.name, request))

    def ask(self) -> None:
        self.todo -= 1
        self.mine = (self.clock + 1, self.name)
        self.requests.append(self.mine)
        self.tell_all("request")

    def receive(self, message) -> None:
        kind, stamp, sender, request = message
        self.clock = max(self.clock, stamp) + 1
        self.heard[sender] = max(self.heard[sender], stamp)
        if kind == "request":
            self.requests.append((stamp, sender))
            self.clock += 1
            self.send(self.name, sender, ("ack", self.clock, self.name, None))
        elif kind == "release":
            self.requests.remove(request)

    def may_enter(self) -> bool:
        first = self.mine is not None and min(self.requests) == self.mine
        return first and all((s, n) > self.mine for n, s in self.heard.items())

    def leave(self) -> None:
        self.inside = False
        self.requests.remove(self.mine)
        self.tell_all("release", self.mine)
        self.mine = None


def play(seed: int, in_order: bool) -> str:
    rng, pipes = random.Random(seed), {}

    def send(a: str, b: str, message) -> None:
        pipes.setdefault((a, b), []).append(message)

    team = {n: LockProcess(n, "ABC".replace(n, ""), send) for n in "ABC"}
    entries = 0
    while True:
        moves = [("deliver", pair) for pair, pipe in pipes.items() if pipe]
        for q in team.values():
            if q.inside:
                moves.append(("leave", q))
            elif q.mine is None and q.todo:
                moves.append(("ask", q))
            elif q.may_enter():
                moves.append(("enter", q))
        if not moves:
            return "ok" if entries == 6 else "stuck"
        what, who = rng.choice(moves)
        if what == "deliver":
            pipe = pipes[who]
            message = pipe.pop(0 if in_order else rng.randrange(len(pipe)))
            try:
                team[who[1]].receive(message)
            except ValueError:
                return "chaos"  # released before it was asked for
        elif what == "enter":
            who.inside, entries = True, entries + 1
            if sum(q.inside for q in team.values()) > 1:
                return "TWO INSIDE"
        else:
            getattr(who, what)()


if __name__ == "__main__":
    for in_order in (True, False):
        ends = [play(seed, in_order) for seed in range(2000)]
        found = {end: ends.count(end) for end in sorted(set(ends))}
        print(f"in order: {in_order!s:5} {found}")
```

```text
in order: True  {'ok': 2000}
in order: False {'TWO INSIDE': 76, 'chaos': 167, 'ok': 1757}
```

With messages in order, six entries in every run and never two at once, and no process is in charge. When messages of one sender may overtake each other, it breaks. "I have heard a 9 from B" no longer means that nothing smaller is still on its way from B.

Now stop one process, and think it through. It sends no "ack", and nobody else ever gets the lock again. That is why nobody uses this algorithm for real locks, and why it is still worth building once.

</details>

<details class="check" markdown="1">
<summary>Solution 3: real threads</summary>

```python
# Goes below the program from "In code".
import queue
import threading
import time


def worker(me: Process, boxes: dict[str, queue.Queue], pairs: list) -> None:
    rng = random.Random(me.name)
    for number in range(10):
        time.sleep(rng.uniform(0, 0.002))
        message = me.send(f"{me.name}{number}")
        for name, box in boxes.items():
            if name != me.name:
                box.put(message)
        while not boxes[me.name].empty():
            message = boxes[me.name].get()
            me.receive(message)
            pairs.append((message.stamp, me.clock))


if __name__ == "__main__":
    boxes = {name: queue.Queue() for name in "ABC"}
    pairs: list[tuple[int, int]] = []  # (stamp of the send, of the receive)
    threads = [
        threading.Thread(target=worker, args=(Process(name), boxes, pairs))
        for name in boxes
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    print("every receive is later than its send:", all(a < b for a, b in pairs))
```

```text
every receive is later than its send: True
```

Every run gives other stamps, because the operating system decides who runs when. The rule holds in all of them. Each `Process` belongs to one thread, and the threads meet only in the queues and in the list `pairs`. A queue, and a single `append` to a list, can take entries from several threads at once, so no lock is needed.

</details>

## In code

Alice sends a question to Bob and Carol. Bob replies to both. Carol's network delivers the reply first.

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
before any own event:     clock = clock + 1
on send:                  attach (clock, my name) to the message,
                          and the name of the message it answers
on receive(m):            clock = max(clock, m.stamp) + 1

total order:              sort by (stamp, sender)

what the phone shows:     for each message m in that order:
                              if m answers nothing, or its question is shown:
                                  show m
                              otherwise keep it back
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import random
from typing import NamedTuple


class Message(NamedTuple):
    stamp: int
    sender: str
    text: str
    answers: tuple[int, str] | None = None  # (stamp, sender) of the message that it answers


class Process:
    def __init__(self, name: str) -> None:
        self.name = name
        self.clock = 0
        self.inbox: list[Message] = []
        self.events: list[str] = []  # what happened here, with the stamps

    def send(self, text: str, to: Message | None = None) -> Message:
        self.clock += 1
        self.events.append(f"{self.clock} sends {text!r}")
        message = Message(self.clock, self.name, text, to[:2] if to else None)
        self.inbox.append(message)  # my own words are on my screen as well
        return message

    def receive(self, message: Message) -> None:
        self.clock = max(self.clock, message.stamp) + 1
        self.events.append(f"{self.clock} receives {message.text!r}")
        self.inbox.append(message)

    def screen(self) -> list[Message]:
        return sorted(self.inbox)  # by stamp, and then by sender


class PatientProcess(Process):
    """Holds a message back until the one that it answers is on the screen."""

    def screen(self) -> list[Message]:
        shown: list[Message] = []
        for message in sorted(self.inbox):  # a cause has a smaller stamp, so it comes first
            if message.answers is None or message.answers in [m[:2] for m in shown]:
                shown.append(message)
        return shown


def answer_without_question(screen: list[Message]) -> bool:
    names = [message[:2] for message in screen]
    return any(m.answers is not None and m.answers not in names for m in screen)


def conversation(kind: type[Process], seed: int) -> bool:
    """Four people, twelve comments. Did a phone ever show an answer without its question?"""
    rng = random.Random(seed)
    people = [kind(name) for name in "ABCD"]
    on_the_way: list[tuple[Process, Message]] = []
    written, wrong = 0, False
    while written < 12 or on_the_way:
        if written < 12 and (not on_the_way or rng.random() < 0.3):
            writer = rng.choice(people)
            seen = writer.screen()
            topic = rng.choice(seen) if seen and rng.random() < 0.6 else None
            message = writer.send(f"comment {written}", topic)
            on_the_way += [(person, message) for person in people if person is not writer]
            written += 1
        else:
            person, message = on_the_way.pop(rng.randrange(len(on_the_way)))
            person.receive(message)
            wrong = wrong or answer_without_question(person.screen())
    return wrong


if __name__ == "__main__":
    alice, bob, carol = Process("Alice"), Process("Bob"), Process("Carol")
    question = alice.send("Where is the meeting?")
    bob.receive(question)
    answer = bob.send("Room 4", to=question)
    carol.receive(answer)  # the answer overtakes the question on the way to Carol
    carol.receive(question)
    alice.receive(answer)
    for person in (alice, bob, carol):
        print(f"{person.name:6}", ", ".join(person.events))
    print("Carol's messages as they came: ", [m.text for m in carol.inbox])
    print("Carol's messages sorted:       ", [m.text for m in carol.screen()])

    dave = PatientProcess("Dave")
    dave.receive(answer)
    print("Dave has only the answer, sees:", [m.text for m in dave.screen()])
    dave.receive(question)
    print("Dave has both, and sees:       ", [m.text for m in dave.screen()])

    for kind in (Process, PatientProcess):
        wrong = sum(conversation(kind, seed) for seed in range(1000))
        print(f"{kind.__name__:15} answer without its question in {wrong} of 1000 chats")
```

</div>
</div>

Output:

```text
Alice  1 sends 'Where is the meeting?', 4 receives 'Room 4'
Bob    2 receives 'Where is the meeting?', 3 sends 'Room 4'
Carol  4 receives 'Room 4', 5 receives 'Where is the meeting?'
Carol's messages as they came:  ['Room 4', 'Where is the meeting?']
Carol's messages sorted:        ['Where is the meeting?', 'Room 4']
Dave has only the answer, sees: []
Dave has both, and sees:        ['Where is the meeting?', 'Room 4']
Process         answer without its question in 750 of 1000 chats
PatientProcess  answer without its question in 0 of 1000 chats
```

Bob's answer is stamped 3 and Alice's question is stamped 1. The answer had to get a larger number, because Bob received the question before writing it. Sorting puts them right once both are there. Holding back is what helps until then.

## At work: an event that arrives before its cause

You will seldom write a chat. You will very likely write a service that reacts to events from other services, and meet the same problem there. The shipping service hears "order 17 was paid", and it has never heard of an order 17. The order service and the payment service send over different channels, and one of them was faster.

There are three honest ways to deal with it:

- **Park it.** Keep the event, and take it up when its cause arrives. In a real service, the parked events live in a table and not in memory, and so does the list of what is done. Save both in the same transaction as the work, as on [Retries and Idempotency](/distributed-systems/foundations/retries-and-idempotency/#step-4-the-key-and-the-work-belong-together). After a restart, a memory has forgotten what was parked, and a repeated "paid" would ship the parcel a second time.
- **Ask for it.** Call the order service: "tell me about order 17".
- **Accept it half finished.** Create order 17 with an empty address, and fill the gap later.

What you must not do is drop the event, or fail with an error so that it is delivered again and again. The first way takes little code:

```python
from collections.abc import Callable


class Shipping:
    """Hears events in any order, and ships what was ordered and paid."""

    def __init__(self, clock: Callable[[], float]) -> None:
        self.clock = clock
        self.address: dict[int, str] = {}
        self.parked: dict[int, float] = {}  # paid, but unknown so far, since when
        self.done: set[int] = set()
        self.shipped: list[str] = []

    def ordered(self, order: int, address: str) -> None:
        self.address[order] = address
        if self.parked.pop(order, None) is not None:
            self.paid(order)  # its cause is here now, so take it up again

    def paid(self, order: int) -> None:
        if order in self.done:
            return  # the same event again, and events do come twice
        if order in self.address:
            self.done.add(order)
            self.shipped.append(f"{order} to {self.address[order]}")
        else:
            self.parked.setdefault(order, self.clock())

    def overdue(self, seconds: float) -> list[int]:
        now = self.clock()
        return [order for order, since in self.parked.items() if now - since > seconds]


if __name__ == "__main__":
    now = 0.0
    shipping = Shipping(clock=lambda: now)
    shipping.paid(17)  # too early
    shipping.ordered(18, "Hill Road 5")
    shipping.paid(18)
    shipping.paid(18)  # delivered twice
    shipping.ordered(17, "New Street 9")
    shipping.paid(19)  # its order never comes
    print("shipped:", shipping.shipped)
    now = 120.0
    print("waiting for more than a minute:", shipping.overdue(60))
```

```text
shipped: ['18 to Hill Road 5', '17 to New Street 9']
waiting for more than a minute: [19]
```

The last method is the part that people forget. Sometimes the cause never comes, because it was lost, or because somebody made a mistake. Then a parked event waits for ever, and nobody knows. So look regularly for events that have waited too long, and tell a person.

For all of this to work, an event has to carry the name of its cause. Decide on that before you write the first event, because later it is hard to add. The same names help you when you read the logs of five services. Give every request a name at the door, let each service pass it on with every call, and write it into every line of the log. Then you search for one name, and you have the whole story, without the lines of a thousand others in between. Within the story, follow "this caused that", and not the timestamps. The page on [hybrid clocks](/distributed-systems/time/hybrid-clocks/#at-work-which-clock-for-which-question) shows a program that sorts such lines.

## Pitfalls at work

The steps above show the counter while everything runs. This section is about the days when a machine restarts, or two of them don't talk for a while. Each heading is a question that somebody with experience asks when a program gives out numbers and names. Ask it of your own program first. Then read what it finds.

### What number does it give out after a restart? And after a restore?

**It shows itself like this.** A shared shopping list. One evening, two entries that a person typed never appear on the other phones. No error anywhere. The log shows that the sending server was restarted a minute before.

A message is named by its stamp and its sender, such as `(2, B)`, and a receiver uses that name to recognize a repeat. The Limits at the end of this page say it in half a sentence: the counter must survive a restart. Here is what happens when it doesn't.

```python
# This one stands alone.
class Sender:
    def __init__(self, name: str, lives: bool) -> None:
        self.name, self.lives = name, lives
        self.counter = 0  # in memory only
        self.life = 1  # on disk: raised by one at every start

    def restart(self) -> None:
        self.counter = 0  # the memory is gone
        self.life += 1  # one small write to the disk, once per start

    def event(self, text: str) -> tuple:
        self.counter += 1
        if self.lives:
            return (self.life, self.counter, self.name), text
        return (self.counter, self.name), text


class Receiver:
    def __init__(self) -> None:
        self.seen: set[tuple] = set()
        self.shown: list[str] = []

    def receive(self, name: tuple, text: str) -> None:
        if name in self.seen:
            return  # a repeat of something that I have: drop it
        self.seen.add(name)
        self.shown.append(text)


if __name__ == "__main__":
    for lives in (False, True):
        b, carol = Sender("B", lives), Receiver()
        for text in ("flour", "eggs"):
            carol.receive(*b.event(text))
        b.restart()
        for text in ("candles", "matches", "a tin"):
            carol.receive(*b.event(text))
        kind = "with a life number" if lives else "counter only     "
        print(kind, carol.shown)
```

```text
counter only      ['flour', 'eggs', 'a tin']
with a life number ['flour', 'eggs', 'candles', 'matches', 'a tin']
```

After the restart, B began at 1 again. Its next two messages were called `(1, B)` and `(2, B)`, names that Carol had seen, and she dropped the candles and the matches as repeats. The third one had a new name and got through. Nothing in this program is wrong by itself. The receiver did what [Step 6](#step-6-what-sorting-does-not-repair) asked of it.

**What to do.** There are two ways, and real systems use both.

- **Save the counter before you use it.** Writing to the disk for every event is slow. So reserve a block: write "I may go up to 1,000" to the disk, give out numbers below that from memory, and after a restart begin above the saved limit. A few numbers are skipped, and that does no harm.
- **Count the lives.** Keep a second number on the disk and raise it by one at every start. Put it in front: `(life, counter, name)`. The counter may begin at 1 again, because the name is new all the same. The program above does this. It gives you a name and nothing more. Don't sort by it: the answer of a machine in its first life would come before the question of a machine in its fourth. Where the stamps also give the order, take the first way.

Both lean on the same thing: **the disk is newer than anything the machine has ever sent.** A restore from last week's backup breaks that. The saved limit and the life number are a week old, and the machine gives out names that it used during that week. No file on the machine can know this. So a machine that comes back from a backup gets a *new name*, such as B2, and the old name is never used again. The price is small and lasts for ever: every list of "what I have seen from whom" has one more line.

**The question:** "after this machine restarts, can it produce a name that it has used before?" Ask it once for a crash and once for a restore.

### When two writes never heard of each other, which one is kept, and why that one?

**It shows itself like this.** Two servers hold the customers' addresses, and the write with the larger stamp wins, with the server's name to break a tie. Both always end with the same value, so everybody is content. Then a customer moves, types the new address on the website with a typo, and calls the office. The office enters the right address, sees it saved, and two days later the typo is there.

Sorting by stamp makes all copies *agree*. It doesn't make them right. A stamp grows with all that its machine does and hears of, so a busy machine has large numbers and a quiet one has small ones. As long as they exchange messages often, the counters stay close. When the line between them is down for two days, they don't.

```python
# This one stands alone.
class Replica:
    def __init__(self, name: str, counter: int) -> None:
        self.name, self.counter = name, counter
        self.value, self.stamp = "Hill Road 5", (0, "")

    def write(self, value: str) -> tuple:
        self.counter += 1
        self.value, self.stamp = value, (self.counter, self.name)
        return self.stamp, value

    def receive(self, stamp: tuple, value: str) -> None:
        self.counter = max(self.counter, stamp[0])
        if stamp > self.stamp:  # the larger stamp wins
            self.value, self.stamp = value, stamp


if __name__ == "__main__":
    busy = Replica("busy", counter=5000)  # serves the website all day
    quiet = Replica("quiet", counter=10)  # serves the office
    first = busy.write("New Street 9")  # on Monday, with a typo
    second = quiet.write("New Street 19")  # on Tuesday, the correction
    busy.receive(*second)  # on Wednesday the line between them is back
    quiet.receive(*first)
    print("stamps:", first[0], "and", second[0])
    print("both replicas say:", busy.value, "/", quiet.value)
```

```text
stamps: (5001, 'busy') and (11, 'quiet')
both replicas say: New Street 9 / New Street 9
```

The correction was made a day later and got the stamp 11, because the quiet server had seen little. It had not even seen the typo. The office knew of it from a phone call, and a phone call carries no stamp. The typo carries 5001. When the line came back, both servers compared, both chose 5001, and both threw the correction away. They agree, and what they agree on is the older text.

The page said that a smaller stamp doesn't mean earlier. At work this is what it costs: between writes that never heard of each other, **the busier machine wins**, however old its write is. And nobody is told, because the rule always produces an answer.

**What to do.** First ask whether two places must accept writes at all. If one place decides, a plain version number is enough, and nothing is thrown away without a word. If two places must accept writes, then a single number can't tell "newer" from "never heard of each other". Use the vectors of the [next page](/distributed-systems/time/vector-clocks/), which can, and decide what to do with a real conflict: merge, or show both to a person.

**The question:** "which of two writes loses here, and would the person who made it agree that it should?"

### More pitfalls, in short

A few more of the same kind, each in a few lines: the question that finds it, how it shows itself, and what to do.

**I hold this back until its cause arrives. What if the cause never comes?** A discussion app shows an answer only after the comment that it answers. One branch of a discussion stays silent on some phones, for ever, and no error is logged.

Waiting is not an error, so nothing reports it. Comment c got lost, or was deleted, or its author is blocked for this reader. Then d, which answers c, waits for ever, and so does e, which answers d. A time limit helps, and it has a trap of its own:

```python
# This one stands alone.
ARRIVALS = [(1, "a", None), (2, "d", "c"), (3, "e", "d"), (40, "h", "a")]
LIMIT = 30  # seconds that a comment may wait for the one it answers


def run(look_every_second: bool) -> list[str]:
    shown: set[str] = set()
    waiting: dict[str, tuple[str, int]] = {}  # name: (answers, since)
    out: list[str] = []

    def show(now: int, name: str) -> None:
        shown.add(name)
        out.append(f"{now}s {name}")
        for other, (answers, _) in list(waiting.items()):
            if answers == name and other in waiting:
                del waiting[other]
                show(now, other)  # and whatever waited for that one

    for now in range(61):
        came = [arrival for arrival in ARRIVALS if arrival[0] == now]
        for _, name, answers in came:
            if answers is None or answers in shown:
                show(now, name)
            else:
                waiting[name] = (answers, now)
        if came or look_every_second:
            for name, (answers, since) in list(waiting.items()):
                late = now - since >= LIMIT
                if name in waiting and answers not in waiting and late:
                    out.append(f"{now}s [{answers} is missing]")
                    del waiting[name]
                    show(now, name)
    return out


if __name__ == "__main__":
    print("on arrival:  ", ", ".join(run(False)))
    print("every second:", ", ".join(run(True)))
```

```text
on arrival:   1s a, 40s h, 40s [c is missing], 40s d, 40s e
every second: 1s a, 32s [c is missing], 32s d, 32s e, 40s h
```

The first version checks the limit only when a comment arrives. That is the natural place to put the check, and it is wrong: d should appear at second 32, and it appears at second 40, because nothing came in between. Had h never come, d and e would never have appeared. **A time limit has to run by the clock, also when nothing arrives.**

Better than waiting is to ask: the phone asks the server for comment c by its name, after a second or two. It gets c, or it gets "deleted" and shows that, with the answers below it.

And don't expect the Lamport numbers to show the gap. Comment a is 1. Comment c, whose writer had seen nothing, is 1 as well, and d, which answers c, is 3, because the arrival of c was number 2 on the phone of its writer. A phone that holds a (1) and d (3) looks for a 2, and there never was a comment with a 2. What it lacks is a second 1. The numbers give an order. They don't say which comment is missing. For that, a comment has to carry the name of the one it answers.

### Find it yourself

Three complaints. For each, say what you would look at first and what you would change. Then open the box.

<details class="check" markdown="1">
<summary>A warehouse service gets events from an order service, each with a number that goes up by one. It remembers the highest number that it has handled and ignores everything at or below it. After the order service was moved to a new machine, the warehouse ignored all orders for six hours.</summary>

*What number does it give out after a restart?* The new machine began at 1, and the warehouse remembered 48,121. For six hours, every event was "old". Then the numbers passed 48,121, and things worked again, with six hours of orders missing. The counter belongs on a disk that moves with the service, or in its database. And the warehouse should not go silent when numbers fall: a number that suddenly begins at 1 is a sign to stop and call a person. A life number in front of the counter makes the new start visible to both sides.

</details>

<details class="check" markdown="1">
<summary>A team sorts the news feed of an app by Lamport stamp, "because that is the order of events". Users complain that a post from three days ago sits on top of this morning's posts.</summary>

The stamp grows with what a server does and hears of. It is not a time, and the page said so. The old post came through a busy server with a high counter, and this morning's posts came through one that had just been restarted. For a list that people read, sort by the time of day. It can be off by a few milliseconds, and no reader minds. Keep the stamps for the one thing that they promise: a cause never comes after its effect. An answer still has to name the post that it answers, so that the screen can hold it back.

</details>

<details class="check" markdown="1">
<summary>Three servers hold a counter of free seats for each concert. Each sale writes the new number, and the write with the larger stamp wins. The servers always agree. After a sold-out evening, the hall has 40 people too many.</summary>

*Which write is kept, and why that one?* Two servers each sold a seat at the same moment. Each read 100, and each wrote 99. One of the two writes won, both servers agreed on 99, and two seats were gone. The rule worked as designed. It throws one of two concurrent writes away, and here each of them stood for a real person. No clock repairs this. A vector would show the conflict, and the sales of both servers could then be added up. But that comes afterwards, and two servers can still both sell the last seat. The seats need one place that decides, or each server gets its own share to sell, as [Step 5 of the next page](/distributed-systems/time/vector-clocks/#step-5-do-you-need-a-vector-at-all) says.

</details>

## Where it shows up

- **Terms and ballots.** The term number in [Raft](/distributed-systems/consensus/raft-leader-election/) and the ballot number in [Paxos](/distributed-systems/consensus/paxos/) are Lamport-style counters: carried on every message, and a node that sees a higher one adopts it.
- **CRDT libraries.** Automerge names every edit by `(counter, replica id)`, the same pair used for the total order above. The names in Yjs look alike, but their counter counts only the edits of its own replica and never jumps.
- **Database version numbers.** A monotonically increasing revision, such as etcd's, is a logical clock for one system.
- **Hybrid clocks.** CockroachDB and MongoDB combine a Lamport-style counter with physical time. See [hybrid clocks](/distributed-systems/time/hybrid-clocks/).

## The paper

{% include paper.html id="lamport-1978" %}

## Limits

- **Smaller number does not mean earlier.** You cannot look at two Lamport timestamps and conclude one event caused, or even preceded, the other. To detect concurrency you need [vector clocks](/distributed-systems/time/vector-clocks/).
- **The total order is arbitrary for concurrent events.** Breaking ties by process id is consistent, not fair. Process 1 always wins.
- **The numbers mean nothing to people.** "Event 48121" cannot answer "what did the data look like at noon?".
- **Counters must survive restarts.** A process that reboots and starts again from 0 will reuse timestamps. Persist the counter. A restart count in the id keeps the names apart, but not the order: what happens after the restart would get smaller numbers than what happened before it. [A program above](#what-number-does-it-give-out-after-a-restart-and-after-a-restore) shows what is lost otherwise, and what a restore from a backup adds.

## Check yourself

<details class="check">
<summary>Process P has clock 4 and receives a message stamped 9. What is its clock after the receive, and what has P learned?</summary>
<p>max(4, 9) + 1 = 10. P has learned that the sender had already seen at least 9 events, so anything P does from now on must be numbered after them.</p>
</details>

<details class="check">
<summary>Event a has Lamport time 3 and event b has Lamport time 8, on different machines. Can you conclude that a happened before b?</summary>
<p>No. If a → b then L(a) < L(b), but not the other way round. The two could be concurrent, with no chain of messages linking them. All you know is that b did not happen before a.</p>
</details>

<details class="check">
<summary>Why does sorting by (counter, process id) give every machine the same list?</summary>
<p>The pair is unique for every event, because one process never reuses a counter value and ids differ between processes. A unique sort key has exactly one sorted order, so every machine sorting the same set of events gets the same result.</p>
</details>

<details class="check">
<summary>Three processes start at 0. C does three things on its own and then sends m1 to B. Meanwhile, A sends m2 to B. B receives m2 first, and then m1. What is every stamp, and with which events is A's send concurrent?</summary>
<p>C's own events are 1, 2 and 3, and its send of m1 is 4. A's send is 1. B receives m2 at max(0, 1) + 1 = 2, and m1 at max(2, 4) + 1 = 5. A's send is concurrent with all four events of C, because no message connects the two. That includes the send with the number 4, although 1 is smaller than 4. The two receipts at B come after it.</p>
</details>

<details class="check">
<summary>A process sorts the messages it holds by (stamp, sender) and applies the first one. A minute later a message with a smaller stamp arrives. What went wrong, and what would it have needed to know?</summary>
<p>The total order is only useful over a complete set of events. The process acted before it knew that no smaller stamp was outstanding. It needed to have heard from every other process with a larger stamp than the one it applied, and each sender's messages had to arrive in the order in which they were sent. Lamport's mutual exclusion algorithm requires both, and it stops if any process fails.</p>
</details>
