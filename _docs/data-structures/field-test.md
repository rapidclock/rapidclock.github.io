---
title: Field Test
kind: list
description: Twenty problems that do not name a structure. For some, one structure is right, for some it takes two together, and for some a plain list is the best answer. For each one, there is a hint, then the structure with its reason, and a short program. This is where you find out what you can really do.
prereqs:
  - /data-structures/choosing/
---

On the page about heaps, every problem is a problem for a heap. So you have always known what to reach for. At work, nobody tells you. That is why this page exists.

## The rules

1. Take a sheet of paper, and ten minutes for each problem. Do not open anything yet.
2. Solve the small example by hand.
3. Write down the **questions** that are asked, and every change. Next to each of them, write how often it happens, and with how many things.
4. Multiply, as on [Choosing a Data Structure](/data-structures/choosing/). Perhaps the plainest way is quick enough.
5. Say your answer aloud: which structure, **and why**. Say also which one looks right and is not.
6. Now open the boxes, one after the other. If the hint is enough, close the page again and go on by yourself.
7. Write the program, and compare it with a slow and simple one on small random examples.

Two or three problems a day are better than all twenty at once. Repeat those that went wrong after a week. And not every structure of this track occurs here. Do not choose one just because it is still missing.

## Round one

### 1. Still inside

At a door, every badge is scanned when its owner goes in, and again when they go out. You have today's 2 million scans, in order. Who is still inside? For the scans 7 3 7 9 3 3, it is 3 and 9.

<details class="check">
<summary>A hint</summary>
<p>When a badge is scanned, there is only one thing that you have to know about it.</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/hashing/hash-table/">hash set</a>.</strong> The question is “is this badge inside?”, two million times, and with an exact key. If it is, take it out. If it is not, put it in. What is left at the end is the answer.</p>
<p><strong>What looks right, too:</strong> sort the scans and count each badge. The result is the same, but it is more work, and it must wait for the end of the day. The set knows at any moment who is inside.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def still_inside(scans: list[int]) -> set[int]:
    inside: set[int] = set()
    for badge in scans:
        if badge in inside:
            inside.remove(badge)
        else:
            inside.add(badge)
    return inside


if __name__ == "__main__":
    print(sorted(still_inside([7, 3, 7, 9, 3, 3])))  # [3, 9]
```

</details>

### 2. Self time

A program writes a log: `enter A 0`, `enter B 3`, `leave B 5`, `leave A 9`. The number is a time in milliseconds. A function can call others, and those can call more. How long was each function busy *itself*, without the functions that it called? (A 7, B 2)

<details class="check">
<summary>A hint</summary>
<p>At any moment, only one function is really working. Which one? And who works again when it leaves?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/lists/stack/">stack</a>.</strong> What was entered last leaves first. The one on top is working, and all below are waiting. So at each line of the log, give the time since the line before it to whoever is on top.</p>
<p><strong>The trap:</strong> a hash table with the starting time of each function. That works until a function calls <em>itself</em>. Then the second start overwrites the first one.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def self_time(log: list[str]) -> dict[str, int]:
    busy: dict[str, int] = {}
    stack: list[str] = []
    before = 0
    for line in log:
        what, name, time = line.split()
        if stack:  # until now, the one on top was working
            busy[stack[-1]] = busy.get(stack[-1], 0) + int(time) - before
        if what == "enter":
            stack.append(name)
        else:
            stack.pop()
        before = int(time)
    return busy


if __name__ == "__main__":
    print(self_time(["enter A 0", "enter B 3", "leave B 5", "leave A 9"]))
    print(self_time(["enter A 0", "enter A 2", "leave A 3", "leave A 5"]))
    # {'A': 7, 'B': 2} and {'A': 5}
```

</details>

### 3. The café

A café has 14 tables. For each new guest, the program looks for the free table with the smallest number. What do you use, and why?

<details class="check">
<summary>A hint</summary>
<p>How many guests come per hour? Multiply.</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A plain list</strong> with 14 entries, free or not. Go through it, and take the first free one. That is 14 steps, a few times per minute.</p>
<p>“The smallest one, again and again” is the sentence that belongs to a <a href="/data-structures/trees/heaps/">heap</a>, and a heap of free numbers would be right. With a hundred thousand tables and thousands of guests per second, it would even be necessary. Here, it only makes the program longer.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def first_free(taken: list[bool]) -> int | None:
    for number, is_taken in enumerate(taken, start=1):
        if not is_taken:
            return number
    return None


if __name__ == "__main__":
    print(first_free([True, True, False, True, False] + [False] * 9))  # 3
```

</details>

### 4. The slow clean-up

This function takes a very long time for 300,000 rows. `blocked` is a list of 20,000 names. Why is it slow, and how do you repair it?

```python
def clean(rows, blocked):
    out = []
    for r in rows:
        if r.strip().lower() not in blocked:
            out.insert(0, r)  # the newest first
    return out
```

<details class="check">
<summary>A hint</summary>
<p>There are two loops in it that you cannot see. How many steps does each of them take?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/hashing/hash-table/">hash set</a>, and a list that grows at its end.</strong></p>
<p><code>not in blocked</code> goes through a list of 20,000 names, for each of 300,000 rows. That is up to 6 billion comparisons. With a set, it is one look per row.</p>
<p><code>insert(0, r)</code> moves all the rows that are in the list already, <a href="/data-structures/foundations/dynamic-array/">one place to the right</a>. Add them at the end, and turn the list round once.</p>
<p><strong>The trap:</strong> repairing only one of the two. The program gets faster, everybody is happy, and next year, with ten times as many rows, it is too slow again.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def clean(rows: list[str], blocked: list[str]) -> list[str]:
    names = set(blocked)
    out = [r for r in rows if r.strip().lower() not in names]
    out.reverse()
    return out


if __name__ == "__main__":
    print(clean(["Ana", " ben ", "Cy", "Dee"], ["ben", "dee"]))  # ['Cy', 'Ana']
```

</details>

### 5. The raffle bag

Tickets with numbers are put into a bag. A ticket can be withdrawn by its number. And again and again, somebody draws a random ticket, looks at it and puts it back. Every ticket in the bag must have the same chance. All three must be instant, with a million tickets.

<details class="check">
<summary>A hint</summary>
<p>Which structure can give you “any one of them”, all with the same chance? And what is slow about it?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Two together: an <a href="/data-structures/foundations/dynamic-array/">array</a> and a <a href="/data-structures/hashing/hash-table/">hash table</a>.</strong></p>
<p>A fair draw means: a random <em>place</em>. Only an array has places without gaps. But to withdraw a ticket by its number, you need to know at which place it is, and that is what the hash table says.</p>
<p>And the gap that is left? The order in the bag does not matter to anybody. So take the <em>last</em> ticket, put it into the gap, and tell the hash table.</p>
<p><strong>The trap:</strong> a hash set alone. It cannot say “the 4,711th one”, so for each draw, you would have to walk through it.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
import random


class Bag:
    def __init__(self) -> None:
        self.tickets: list[int] = []
        self.place: dict[int, int] = {}

    def put(self, ticket: int) -> None:
        self.place[ticket] = len(self.tickets)
        self.tickets.append(ticket)

    def withdraw(self, ticket: int) -> None:
        gap, last = self.place[ticket], self.tickets[-1]
        self.tickets[gap] = last
        self.place[last] = gap
        self.tickets.pop()
        del self.place[ticket]  # at the very end, since it may be the last one

    def draw(self) -> int:
        return random.choice(self.tickets)


if __name__ == "__main__":
    bag = Bag()
    for ticket in (11, 22, 33, 44):
        bag.put(ticket)
    bag.withdraw(22)
    bag.withdraw(33)
    print(sorted({bag.draw() for _ in range(200)}))  # [11, 44]
```

</details>

## Round two

### 6. The car park

Cars drive in and out in any order, and up to 50,000 are inside at once. A screen always shows the plate of the car that has been inside for the longest time. In K1, in K2, in K3, out K1: the screen shows K2. Out K3: K2. In K1: K2. Out K2: K1. Every step must be instant.

<details class="check">
<summary>A hint</summary>
<p>The order is the order of arrival. So what is wrong with a queue?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/lists/linked-list/doubly/">doubly linked list</a> and a <a href="/data-structures/hashing/hash-table/">hash table</a>.</strong> The list has the order of arrival. The hash table finds the node of a plate, and the node takes itself out of the middle. It is the same pair as in an <a href="/data-structures/hashing/lru-cache/">LRU cache</a>, but nobody ever moves to the back. In Python, <code>OrderedDict</code> is exactly this.</p>
<p><strong>What works as well:</strong> a queue, in which cars that have left simply stay until they come to the front. Then throw them away. Each car is thrown away once, so that is quick, too.</p>
<p><strong>The trap in it:</strong> a car that leaves and comes back. In K1, in K2, in K3, out K2, in K2, out K1. The queue is K1 K2 K3 K2, and the first K2 looks valid, because K2 <em>is</em> inside. But K3 has been there longer. So put a number for each visit into the queue, and not the plate.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
from collections import OrderedDict


class CarPark:
    def __init__(self) -> None:
        self.cars: OrderedDict[str, None] = OrderedDict()

    def drive(self, way: str, plate: str) -> str | None:
        if way == "in":
            self.cars[plate] = None  # goes to the end
        else:
            del self.cars[plate]
        return next(iter(self.cars), None)  # the first one


if __name__ == "__main__":
    for day in (
        "in K1, in K2, in K3, out K1, out K3, in K1, out K2",
        "in K1, in K2, in K3, out K2, in K2, out K1",
    ):
        park = CarPark()
        print([park.drive(*step.split()) for step in day.split(", ")])
    # ['K1', 'K1', 'K1', 'K2', 'K2', 'K2', 'K1']
    # ['K1', 'K1', 'K1', 'K1', 'K1', 'K3']
```

</details>

### 7. Twice today

A file has 40 million order numbers, all of them whole numbers below 2 billion, in no particular order. Print those that occur more than once. The computer has 1 GB of free memory.

<details class="check">
<summary>A hint</summary>
<p>How many bytes does one of these numbers need? And how many does it need in a hash set of your language?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p>First calculate. A number below 2 billion fits into 4 bytes, so all 40 million of them take <strong>160 MB</strong>. They fit into memory! Load them into a plain array of 4-byte numbers, <strong>sort it</strong>, and compare neighbours. In Rust and Go, that is the shortest answer.</p>
<p>In Python, a list holds objects, and each number takes eight times as much or more. There, take <strong>two <a href="/data-structures/hashing/bitset/">bitsets</a></strong>: one for “seen once”, and one for “seen twice”. For 2 billion possible numbers, each of them takes 250 MB.</p>
<p><strong>The trap:</strong> a hash set. It is the right <em>question</em>, “have I seen this before?”. But with 40 million entries, it takes several gigabytes in Python.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def more_than_once(numbers: list[int], limit: int) -> list[int]:
    once, twice = bytearray(limit // 8 + 1), bytearray(limit // 8 + 1)
    out = []
    for n in numbers:
        place, bit = n // 8, 1 << n % 8
        if twice[place] & bit:
            continue  # printed already
        if once[place] & bit:
            twice[place] |= bit
            out.append(n)
        once[place] |= bit
    return out


if __name__ == "__main__":
    print(more_than_once([17, 4, 99, 4, 17, 4, 5], 100))  # [4, 17]
```

</details>

### 8. The best-paid team

In a company, everybody except the head has one boss, and a boss may have any number of people below. For each boss, look at the team that consists of the boss and *everybody* below, over all levels. Which team has the highest average salary? Ada is the head and earns 10. Bo (2) and Cy (8) report to Ada. Di (12) and Ed (4) report to Cy. (Cy's team, with 8)

<details class="check">
<summary>A hint</summary>
<p>If every team below you tells you its average, can you work out your own? What would they have to tell you instead?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/trees/binary-tree/">tree</a></strong>, with a list of children for each node. Everybody asks the people below first, and works out their own answer from that. So each person is counted once.</p>
<p><strong>The trap:</strong> averages cannot be added up. A team of 100 with the average 5 and a team of one with the average 9 do not make 7. So each team hands up <em>two</em> numbers: the sum, and how many they are.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def best_team(pay: dict[str, int], boss_of: dict[str, str]):
    """The highest average, and the boss of that team."""
    below: dict[str, list[str]] = {name: [] for name in pay}
    for name, boss in boss_of.items():
        below[boss].append(name)
    best = (0.0, "")

    def team(name: str) -> tuple[int, int]:
        """The sum of the salaries, and the number of people."""
        nonlocal best  # the function changes the variable from outside
        total, people = pay[name], 1
        for other in below[name]:
            more, heads = team(other)
            total, people = total + more, people + heads
        if below[name]:  # only bosses have a team
            best = max(best, (total / people, name))
        return total, people

    for name in pay:
        if name not in boss_of:
            team(name)
    return best


if __name__ == "__main__":
    pay = {"Ada": 10, "Bo": 2, "Cy": 8, "Di": 12, "Ed": 4}
    print(best_team(pay, {"Bo": "Ada", "Cy": "Ada", "Di": "Cy", "Ed": "Cy"}))
    # (8.0, 'Cy')
```

</details>

### 9. The picture store

A program keeps three pictures in memory. If another one is opened, the one that has not been *opened* for the longest time goes. But pictures with a star must never go. Stars can be given and taken away, and that does not count as opening. Open a, b and c, give a a star, open d (b goes), open e (c goes), take away the star of a, and open f. Which one goes? (a)

<details class="check">
<summary>A hint</summary>
<p>Three pictures. And write down what you have to know about each of them.</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/hashing/hash-table/">hash table</a> and a loop.</strong> For each picture, note when it was last opened, and whether it has a star. If one has to go, look at all three. That is faster than any clever structure.</p>
<p><strong>The trap:</strong> “the longest time” sounds like an <a href="/data-structures/hashing/lru-cache/">LRU cache</a>, and many people then take the starred pictures out of its list. But when the star is taken away, where does the picture go? Not to the end of the list, because it has not been opened. It has to go back to <em>its old place</em>, and the list does not know that place any more.</p>
<p>With 100,000 pictures, you would keep all pictures <em>without</em> a star in a <a href="/data-structures/trees/red-black-tree/">balanced tree</a>, sorted by the time of the last opening. Then one can come back into the middle.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
class Pictures:
    def __init__(self, room: int) -> None:
        self.room, self.clock = room, 0
        self.opened: dict[str, int] = {}  # when was it opened last?
        self.stars: set[str] = set()

    def open(self, name: str) -> str | None:
        """Which picture has to go for it?"""
        gone = None
        if name not in self.opened and len(self.opened) == self.room:
            free = [other for other in self.opened if other not in self.stars]
            if not free:
                raise RuntimeError("all of them have a star")
            gone = min(free, key=self.opened.get)
            del self.opened[gone]
        self.clock += 1
        self.opened[name] = self.clock
        return gone


if __name__ == "__main__":
    store = Pictures(3)
    for name in "abc":
        store.open(name)
    store.stars.add("a")
    print(store.open("d"), store.open("e"), end=" ")
    store.stars.remove("a")
    print(store.open("f"))  # b c a
```

</details>

### 10. The cursor

One line of text has five million characters, and there is a cursor in it. Type a character, delete the one before the cursor, or move the cursor one place to the left or right. Each of these must be instant. Start with nothing, and type c, a, t. Then go left, left, type h, go right, and delete. (`cht`)

<details class="check">
<summary>A hint</summary>
<p>Everything happens at one place. Cut the text there.</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Two <a href="/data-structures/lists/stack/">stacks</a>.</strong> One holds everything before the cursor, and the other one everything after it, so that both tops are next to the cursor. Typing is a push. Deleting is a pop. Moving takes one character from the one stack to the other.</p>
<p><strong>The trap:</strong> a list of characters. Typing in the middle would move two and a half million of them, with each key. A linked list would work, too, but it takes many times as much memory for each character.</p>
<p>Many text editors have worked like this. They put both stacks into <em>one</em> array, with a gap in between, and call it a gap buffer.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
class Line:
    def __init__(self) -> None:
        self.before: list[str] = []
        self.after: list[str] = []  # its top is the next character

    def type(self, letter: str) -> None:
        self.before.append(letter)

    def delete(self) -> None:
        if self.before:
            self.before.pop()

    def left(self) -> None:
        if self.before:
            self.after.append(self.before.pop())

    def right(self) -> None:
        if self.after:
            self.before.append(self.after.pop())

    def text(self) -> str:
        return "".join(self.before) + "".join(reversed(self.after))


if __name__ == "__main__":
    line = Line()
    for letter in "cat":
        line.type(letter)
    line.left()
    line.left()
    line.type("h")
    line.right()
    line.delete()
    print(line.text())  # cht
```

</details>

## Round three

### 11. The closest result

300,000 finishing times arrive one at a time, in no particular order. After each one, say which *earlier* time is the closest to it. If two are equally close, take the smaller one. For 50, 80, 62, 61, 100, the answers are: none, 50, 50, 62, 80.

<details class="check">
<summary>A hint</summary>
<p>If all earlier times were sorted, which ones would you have to look at?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>An order that lives with the changes:</strong> a <a href="/data-structures/trees/red-black-tree/">balanced tree</a>, for example a <code>BTreeSet</code> in Rust. The closest one is always a neighbour in the order, the next smaller one or the next larger one. So it is two looks for each new time.</p>
<p>Python has no such tree, but a <strong>sorted list with <code>bisect</code></strong> goes far. Each insertion moves half of the list, but it does that in one go. For 300,000 times, that took about 5 seconds altogether.</p>
<p><strong>The trap:</strong> a hash table. It only knows <em>equal</em>, and nothing about <em>close</em>.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
from bisect import bisect_left


def closest(times: list[int]) -> list[int | None]:
    earlier: list[int] = []
    out: list[int | None] = []
    for time in times:
        place = bisect_left(earlier, time)
        neighbours = earlier[max(place - 1, 0) : place + 1]
        out.append(min(neighbours, key=lambda t: abs(t - time), default=None))
        earlier.insert(place, time)
    return out


if __name__ == "__main__":
    print(closest([50, 80, 62, 61, 100]))  # [None, 50, 50, 62, 80]
```

</details>

### 12. The next free number

A cloakroom has the numbers 1 to 100,000. A guest asks for a number that is at least `x`, and gets the smallest free one. Numbers also come back. Ask for 5: gets 5. Ask for 5: gets 6. Ask for 1: gets 1. Number 5 comes back. Ask for 4: gets 4. Ask for 4: gets 5.

<details class="check">
<summary>A hint</summary>
<p>“At least” is a word about order.</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>The free numbers, sorted.</strong> “The smallest one that is at least x” is one search in an order. With changes in between, that is a <a href="/data-structures/trees/red-black-tree/">balanced tree</a>. But there are only 100,000 numbers, so a sorted list with binary search does it as well. Taking one out moves the others, and that takes some 20 millionths of a second.</p>
<p>A <a href="/data-structures/hashing/bitset/">bitset</a> with a 1 for each free number is good, too. It skips 64 taken numbers at once.</p>
<p><strong>The traps:</strong> a <a href="/data-structures/trees/heaps/">heap</a> knows the smallest free number of <em>all</em>, but not the smallest one from x on. And <a href="/data-structures/misc/union-find/">union-find</a> can jump over taken numbers very quickly, as long as none of them ever comes back.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
from bisect import bisect_left, insort


class Cloakroom:
    def __init__(self, numbers: int) -> None:
        self.free = list(range(1, numbers + 1))

    def ask(self, x: int) -> int | None:
        place = bisect_left(self.free, x)
        return self.free.pop(place) if place < len(self.free) else None

    def back(self, number: int) -> None:
        insort(self.free, number)


if __name__ == "__main__":
    room = Cloakroom(100_000)
    print(room.ask(5), room.ask(5), room.ask(1), end=" ")
    room.back(5)
    print(room.ask(4), room.ask(4))  # 5 6 1 4 5
```

</details>

### 13. The oven

For each kind of cookie, you know how many trays have to be baked. One tray per time slot. After a tray of one kind, the same kind must rest for 2 slots before its next tray. In each slot, bake the kind with the most trays left among those that may be baked now. If two are equal, take the first in the alphabet. How many slots does it take? With 3 trays of A and 3 of B: A B – A B – A B, so 8.

<details class="check">
<summary>A hint</summary>
<p>There are two groups of kinds. What do you ask each of them, again and again?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/trees/heaps/">heap</a> and a <a href="/data-structures/lists/linked-list/circular-ring-buffer/">queue</a>.</strong> The heap holds the kinds that may be baked now, and gives you the one with the most trays left. The queue holds the kinds that are resting. All of them rest for the same time, so whoever began first is ready first. That is why a queue is enough here, and no second heap is needed.</p>
<p>With only a few kinds, a loop over all of them in each slot would be quick enough, too. The two structures pay off with thousands of kinds, as with jobs on a server.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
import heapq
from collections import deque


def bake(trays: dict[str, int], rest: int) -> str:
    # with a minus, the smallest one is the one with the most trays
    ready = [(-count, kind) for kind, count in trays.items()]
    heapq.heapify(ready)
    resting: deque[tuple[int, int, str]] = deque()  # first: ready again when?
    plan = ""
    while ready or resting:
        if resting and resting[0][0] == len(plan):
            _, count, kind = resting.popleft()
            heapq.heappush(ready, (count, kind))
        if not ready:
            plan += "–"
            continue
        count, kind = heapq.heappop(ready)
        plan += kind
        if count < -1:  # there are more trays of it
            resting.append((len(plan) + rest, count + 1, kind))
    return plan


if __name__ == "__main__":
    for trays in ({"A": 3, "B": 3}, {"A": 2, "B": 1, "C": 1, "D": 1}):
        plan = bake(trays, 2)
        print(plan, len(plan), end="  ")  # AB–AB–AB 8  ABCAD 5
    print()
```

</details>

### 14. On or off

A device writes down every second whether it is on or off, as a 1 or a 0. That goes on for three years, and the values never change afterwards. Again and again, somebody asks: how many seconds was it on from second `a` to second `b`? The device itself has only 100 MB of memory. (For 1 0 0 1 1 1 0, from second 2 to second 5, counted from 0, it is 3.)

<details class="check">
<summary>A hint</summary>
<p>Three years are about 95 million seconds. How large is the smallest possible store for them? And which part of the sum can you prepare?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/hashing/bitset/">bitset</a> with <a href="/algorithms/lists/prefix-sums/">running totals</a>, but not a total for each second.</strong></p>
<p>As bits, the 95 million values take 12 MB. The totals would make every question instant, but one total of 4 bytes for each second takes 380 MB. So write down a total only for every 1,000th second. For a question, take two totals, and count the few bits at the edges.</p>
<p>That is the idea behind it: between “prepare nothing” and “prepare everything”, there is often a step in the middle that costs hardly anything.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
BLOCK = 125  # bytes, so 1,000 seconds


class Device:
    def __init__(self, seconds: list[int]) -> None:
        self.bits = bytearray(len(seconds) // 8 + 1)
        for i, on in enumerate(seconds):
            self.bits[i // 8] |= on << i % 8
        self.totals = [0]
        for start in range(0, len(self.bits), BLOCK):
            block = int.from_bytes(self.bits[start : start + BLOCK], "little")
            self.totals.append(self.totals[-1] + block.bit_count())

    def before(self, second: int) -> int:
        """How many of the first seconds was it on?"""
        block, rest = divmod(second, BLOCK * 8)
        start = block * BLOCK
        piece = int.from_bytes(self.bits[start : start + BLOCK], "little")
        return self.totals[block] + (piece & (1 << rest) - 1).bit_count()

    def on(self, a: int, b: int) -> int:
        return self.before(b + 1) - self.before(a)


if __name__ == "__main__":
    seconds = [1 if i % 7 < 3 else 0 for i in range(10_000)]
    device = Device(seconds)
    print(device.on(10, 9_000), sum(seconds[10:9_001]))  # 3852 3852
```

</details>

### 15. Letter by letter

From a list of words, find the longest one that can be built up letter by letter, so that each step is also in the list. If two are equally long, take the first in the alphabet. In `a`, `ap`, `app`, `appl`, `apple`, `apply` and `banana`, it is `apple`.

<details class="check">
<summary>A hint</summary>
<p>If you know that <code>appl</code> can be built, what do you still have to check for <code>apple</code>?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/hashing/hash-table/">hash set</a></strong> of the words that can be built. Go through the words from short to long. A word can be built if it has one letter, or if the word without its last letter is in the set. That is one exact question for each word.</p>
<p><strong>What looks right, too:</strong> a <a href="/data-structures/trees/trie/">trie</a>. The problem is all about beginnings, and you could walk down only along nodes at which a word ends. That is correct. It is only a longer program with more memory for the same answer, because you never ask for <em>all</em> words with a certain beginning.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def longest(words: list[str]) -> str:
    built = {""}
    best = ""
    for word in sorted(words, key=lambda w: (len(w), w)):
        if word[:-1] in built:
            built.add(word)
            if len(word) > len(best):  # only longer, so the first one stays
                best = word
    return best


if __name__ == "__main__":
    print(longest("a ap app appl apple apply banana".split()))  # apple
```

</details>

## Round four

### 16. Bad addresses

An app on a phone shall warn you if you open one of 10 million known bad web addresses. The full list has 1 GB, and only 20 MB are allowed on the phone. A server has the full list, but asking it takes a tenth of a second, and people should hardly ever have to wait.

<details class="check">
<summary>A hint</summary>
<p>What is the answer for nearly every address that somebody opens?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/hashing/bloom-filter/">Bloom filter</a></strong> on the phone, and the server behind it. Nearly every address is harmless, and for a harmless one, the filter nearly always says “certainly not”. Then nobody has to wait. If it says “perhaps”, ask the server.</p>
<p>20 MB for 10 million addresses are 16 bits for each. With 11 hashes, that gives about one false alarm in 2,000 harmless addresses. And no bad address gets through, because the filter never says “no” by mistake.</p>
<p><strong>The trap:</strong> trusting the “perhaps” without asking. Then every 2,000th harmless page would be blocked for ever.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
from hashlib import blake2b


class Filter:
    def __init__(self, items: list[str], bits_each: int, hashes: int) -> None:
        self.size, self.hashes = len(items) * bits_each, hashes
        self.bits = bytearray(self.size // 8 + 1)
        for item in items:
            for place in self.places(item):
                self.bits[place // 8] |= 1 << place % 8

    def places(self, item: str) -> list[int]:
        digest = blake2b(item.encode(), digest_size=16).digest()
        h = int.from_bytes(digest, "big")
        a, b = h >> 64, h % 2**64 | 1
        return [(a + i * b) % self.size for i in range(self.hashes)]

    def perhaps(self, item: str) -> bool:
        return all(self.bits[p // 8] >> p % 8 & 1 for p in self.places(item))


if __name__ == "__main__":
    bad = [f"bad{i}.example" for i in range(10_000)]
    phone = Filter(bad, bits_each=16, hashes=11)
    print(len(phone.bits), "bytes")  # 20001 bytes
    print(all(phone.perhaps(address) for address in bad))  # True
    asked = sum(phone.perhaps(f"good{i}.example") for i in range(20_000))
    print(asked, "of 20000 good ones need the server")
```

</details>

### 17. Friends, for now

20,000 people become friends and stop being friends, with about 1,000 changes per hour. About ten times per hour, someone asks whether two people know each other through any chain of friends.

<details class="check">
<summary>A hint</summary>
<p>Read the first sentence again. And then multiply.</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/graphs/">graph</a> with a set of friends for each person</strong>, and a plain <a href="/algorithms/graph/traversals-bfs-dfs/">search</a> for each question. A change takes one step in two sets. A question walks over all people and friendships at worst. With 100,000 friendships, that took less than a twentieth of a second in Python, and it happens ten times per hour.</p>
<p><strong>The trap:</strong> “through any chain of friends” is the sentence for <a href="/data-structures/misc/union-find/">union-find</a>. But people also <em>stop</em> being friends, and union-find cannot take a connection away.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
from collections import defaultdict


class People:
    def __init__(self) -> None:
        self.friends: dict[str, set[str]] = defaultdict(set)

    def become(self, a: str, b: str) -> None:
        self.friends[a].add(b)
        self.friends[b].add(a)

    def stop(self, a: str, b: str) -> None:
        self.friends[a].discard(b)
        self.friends[b].discard(a)

    def know(self, a: str, b: str) -> bool:
        seen, waiting = {a}, [a]
        while waiting:
            for other in self.friends[waiting.pop()]:
                if other not in seen:
                    seen.add(other)
                    waiting.append(other)
        return b in seen


if __name__ == "__main__":
    people = People()
    people.become("ana", "ben")
    people.become("ben", "cy")
    print(people.know("ana", "cy"), end=" ")
    people.stop("ana", "ben")
    print(people.know("ana", "cy"))  # True False
```

</details>

### 18. The old phone

On a phone with keys, 2 stands for a, b and c, 3 for d, e and f, 4 for g, h and i, 5 for j, k and l, 6 for m, n and o, 7 for p, q, r and s, 8 for t, u and v, and 9 for w, x, y and z. Somebody types 2-2-6 and wants to see all contacts whose name can begin like this. There are 50,000 contacts, and the list must be there after every key. (With cam, ben, ana, bank and can, it is bank, cam and can.)

<details class="check">
<summary>A hint</summary>
<p>Do not translate the keys into letters. Go the other way.</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Translate every <em>name</em> into digits, once</strong>, and the problem is “everything that begins with 226”. That is the question for a <a href="/data-structures/trees/trie/">trie</a> over the digits. A list sorted by the digits works as well, because everything with the same beginning stands side by side.</p>
<p>And now multiply: 50,000 names, and one key every quarter of a second. Going through <em>all</em> of them took about a thousandth of a second in Python. So a loop is enough for one phone. For a server that does this for a million phones, take the trie.</p>
<p><strong>The trap:</strong> trying all letters for the keys. 2-2-6 can be 27 beginnings, and with ten keys, there are more than 59,000. Most of them are the beginning of nobody's name.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
KEYS = {}
for key, letters in enumerate("abc def ghi jkl mno pqrs tuv wxyz".split(), 2):
    for letter in letters:
        KEYS[letter] = str(key)


def contacts(names: list[str], typed: str) -> list[str]:
    digits = {name: "".join(KEYS[letter] for letter in name) for name in names}
    return sorted(name for name in names if digits[name].startswith(typed))


if __name__ == "__main__":
    print(contacts(["cam", "ben", "ana", "bank", "can"], "226"))
    # ['bank', 'cam', 'can']
```

</details>

### 19. The pipeline

A pipeline consists of 500,000 pieces, one behind the other, and each has its own length. Now and then, a piece is replaced by one of another length. Thousands of times per second, somebody asks: in which piece is metre `x`? With pieces of 5, 3, 8 and 2 metres, metre 9 is in piece 3. Then piece 1 is replaced by one of 10 metres, and metre 9 is in piece 1.

<details class="check">
<summary>A hint</summary>
<p>Without the replacements, how would you do it? What exactly do they destroy?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>A <a href="/data-structures/trees/fenwick-tree/">Fenwick tree</a></strong> over the lengths. Without changes, it would be <a href="/algorithms/lists/prefix-sums/">running totals</a> and a binary search in them. But one new piece changes all the totals behind it, up to 500,000 of them. In a Fenwick tree, only about 19 numbers change.</p>
<p>And the search? Do not do a binary search with a question to the tree in each step. Walk down inside the tree: take the largest block that still ends before metre x, then the next smaller one, and so on. That is 19 steps as well.</p>
<p>A <a href="/data-structures/trees/segment-tree/">segment tree</a> with sums is just as good. It needs more memory, and a few more lines.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
class Pipeline:
    def __init__(self, lengths: list[int]) -> None:
        self.lengths = [0] + lengths  # piece 1 is at place 1
        self.sums = [0] * len(self.lengths)
        for piece, length in enumerate(lengths, start=1):
            self.add(piece, length)

    def add(self, piece: int, metres: int) -> None:
        while piece < len(self.sums):
            self.sums[piece] += metres
            piece += piece & -piece

    def replace(self, piece: int, length: int) -> None:
        self.add(piece, length - self.lengths[piece])
        self.lengths[piece] = length

    def piece_at(self, metre: int) -> int:
        place = 0  # so many pieces end before this metre
        step = 1 << len(self.sums).bit_length()
        while step:
            there = place + step
            if there < len(self.sums) and self.sums[there] < metre:
                place, metre = there, metre - self.sums[there]
            step //= 2
        return place + 1


if __name__ == "__main__":
    pipeline = Pipeline([5, 3, 8, 2])
    print(pipeline.piece_at(9), end=" ")
    pipeline.replace(1, 10)
    print(pipeline.piece_at(9))  # 3 1
```

</details>

### 20. A quarter is colder

Every second, a temperature arrives. At any time, show the value below which a quarter of all readings lie. To be exact: with `n` readings, sorted, the one at place `n // 4`, counted from 0. (For 8, 3, 9, 1, 7, 5, 2 and 6, one after the other, it is 8, 3, 3, 3, 3, 3, 2 and 3.)

<details class="check">
<summary>A hint</summary>
<p>You do not need everything in order. You need one place in the order, and that place moves slowly.</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Two <a href="/data-structures/trees/heaps/">heaps</a></strong>, as with the running median, but not of the same size. The lower one holds the coldest quarter, with its warmest value on top. The upper one holds all the others, with its coldest value on top, and that is the answer. After each reading, at most one value has to move from one heap to the other.</p>
<p>And if temperatures are whole degrees? Then there are only a hundred or so different values. <strong>Count</strong> how often each one has occurred, and walk through the counters from below until a quarter is reached. That is even simpler, and it needs no memory for the readings.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
import heapq


class Quarter:
    def __init__(self) -> None:
        # the coldest quarter, each with a minus, so that the warmest is first
        self.lower: list[int] = []
        self.upper: list[int] = []  # all others, coldest first

    def add(self, value: int) -> int:
        # through both heaps, so that it ends up on the right side
        colder = -heapq.heappushpop(self.lower, -value)
        heapq.heappush(self.upper, colder)
        if len(self.lower) < (len(self.lower) + len(self.upper)) // 4:
            heapq.heappush(self.lower, -heapq.heappop(self.upper))
        return self.upper[0]


if __name__ == "__main__":
    quarter = Quarter()
    print([quarter.add(value) for value in [8, 3, 9, 1, 7, 5, 2, 6]])
    # [8, 3, 3, 3, 3, 3, 2, 3]
```

</details>

## How did it go?

Do not count how many you have solved. Look at *where* you got stuck.

| You got stuck | Then go back to |
| --- | --- |
| because no structure came to mind | "How to recognise it" on the page of the structure that was right. Read only that part, on three pages a day. |
| because you took a clever structure, and a plain one was enough | [Choosing a Data Structure](/data-structures/choosing/), Step 3. Multiply first. |
| because one sentence ruled out your choice | "Change one sentence", on the page of the structure that you *took* |
| because it needed two structures | [LRU Cache](/data-structures/hashing/lru-cache/), and problems 5 and 6 again |
| when the choice was clear, but the program was not | "Build it by hand" on the page of the structure |
| at the numbers | [Counting the Cost](/data-structures/foundations/cost/) |

## And now?

Take a program that you have written yourself, or one from work. Look for each place where something is searched, sorted or removed. Write next to it how many things there are, and how often it happens. In most programs, you will find one place that deserves another structure, and many that do not. To see the difference is the whole art.

The [Algorithms](/algorithms/) track has a [field test](/algorithms/field-test/) of its own.
