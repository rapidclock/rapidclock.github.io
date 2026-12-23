---
title: Field Test
kind: list
description: Twenty problems without a label. Some want a table, some want one good rule, and some want neither. For each one, there is a hint, then the reason, and at the very end a short program. This is where you find out what you can really do.
prereqs:
  - /algorithms/greedy/which-one/
  - /algorithms/greedy/the-whole-path/
---

On most of the pages before this one, you knew what was coming. A problem on the page about knapsacks is a knapsack. In the last [workshop](/algorithms/greedy/the-whole-path/), somebody still asked you the right questions. In real life, nobody does that. That is why this page exists.

## The rules

1. Take a sheet of paper, and 15 minutes for each problem. Do not open anything yet.
2. Solve the small example by hand.
3. Then write down four things. *What do I decide first? What is left? How many different rests are there? Is one choice always safe?*
4. Say it out loud: a table, a rule, or neither, **and why**.
5. Now open the boxes, one after the other. If the hint is enough, close the page again and go on by yourself.
6. Write the program, and a [judge](/algorithms/dynamic-programming/workshop/) for it. The program on this page is only *one* way to do it.

Do not do all twenty in one day. Two or three a day are better, and the ones that went wrong again a week later.

## Round one

### 1. Rows of cards

You have nine cards: 1 2 3 6 2 3 4 7 8. Can you lay all of them into rows of three, so that in each row there are three numbers directly after one another? And with the cards 1 1 2 2 3 4? (yes, no)

<details class="check">
<summary>A hint</summary>
<p>Look at the smallest card. Where in a row can it be?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Greedy.</strong> The smallest card can only be the <em>first</em> one in its row, because no smaller one is there to come before it. So there is nothing to choose. Lay this row, and the same question is left, with three cards less.</p>
<p>It looks like trying out hundreds of combinations. But always ask first which thing has the <em>fewest</em> possibilities. A step that is forced does not need a proof.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
from collections import Counter


def can_lay(cards: list[int], length: int) -> bool:
    count = Counter(cards)
    for number in sorted(count):
        begin = count[number]  # these cards are the smallest ones left, so each must begin a row
        for after in range(number, number + length):
            if count[after] < begin:
                return False
            count[after] -= begin
    return True


if __name__ == "__main__":
    print(can_lay([1, 2, 3, 6, 2, 3, 4, 7, 8], 3), can_lay([1, 1, 2, 2, 3, 4], 3))  # True False
```

</details>

### 2. Shared success

Seven people stand in a row. They earn 1, 9, 4, 6, 2, 3 and 7 euros an hour. You may divide the row into groups of one, two or three neighbours. From then on, everybody gets as much as the best one in their group. How large can the sum be? (54)

<details class="check">
<summary>A hint</summary>
<p>Do not think about the whole row. How large is the <em>last</em> group?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Dynamic programming</strong>, along a line. The last group has one, two or three people. In front of it, there is a shorter row with the same question, and how <em>that</em> one is divided does not matter to the last group. The note is one number: how many people are left.</p>
<p><strong>The trap:</strong> “always groups of three” sounds good, and gives 52. A group that is good for one strong person can take the weak ones away from the next strong one.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def most_wages(wages: list[int], largest: int) -> int:
    best = [0]  # best[i]: for the first i people
    for i in range(1, len(wages) + 1):
        best.append(max(
            best[i - size] + size * max(wages[i - size:i])  # the last group has this many people
            for size in range(1, min(largest, i) + 1)
        ))
    return best[-1]


if __name__ == "__main__":
    print(most_wages([1, 9, 4, 6, 2, 3, 7], 3))  # 54
```

</details>

### 3. From both ends

Seven cards lie in a row: 1 9 1 2 5 3 2. Three times, you may take either the first card or the last one. How many points can you get? (12)

<details class="check">
<summary>A hint</summary>
<p>Do not look at what you take. Look at what stays.</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Neither.</strong> In which order you take them makes no difference, only how many come from the left. And what stays is always <em>one piece</em> of four cards side by side. It should be as small as possible. So a <a href="/algorithms/lists/sliding-window/">window</a> of four cards slides over the row.</p>
<p><strong>The trap:</strong> always the larger end gives 10, because the 9 hides behind a 1. A table over pieces of the row would be right as well, and for seven cards, it is just as good. For a million cards, it is far too much work.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def best_ends(cards: list[int], take: int) -> int:
    width = len(cards) - take  # this many stay, and they lie next to each other
    stay = fewest = sum(cards[:width])
    for i in range(width, len(cards)):
        stay += cards[i] - cards[i - width]
        fewest = min(fewest, stay)
    return sum(cards) - fewest


if __name__ == "__main__":
    print(best_ends([1, 9, 1, 2, 5, 3, 2], 3))  # 12
```

</details>

### 4. Sweets

Seven children stand in a row. They have 4, 6, 7, 3, 2, 1 and 5 points. Every child gets at least one sweet, and whoever has more points than a child directly beside them must also get more sweets than that child. How few sweets are enough? (15)

<details class="check">
<summary>A hint</summary>
<p>To the right of the child with 7 points, the points go down: 3, 2, 1. What does that mean for this child?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Greedy</strong>, with a floor. If the points go down three times in a row to the right, the child needs at least 4 sweets. Nobody can avoid that. To the left, it is the same. So every child needs at least the larger one of two numbers. And if each one gets exactly that, all the rules are kept. The floor is reached.</p>
<p><strong>The trap:</strong> going through the row only once. From the left, you see how far it goes up, but not how far it goes down.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def fewest_sweets(marks: list[int]) -> int:
    n = len(marks)
    sweets = [1] * n
    for i in range(1, n):  # more than the left neighbour?
        if marks[i] > marks[i - 1]:
            sweets[i] = sweets[i - 1] + 1
    for i in range(n - 2, -1, -1):  # more than the right neighbour?
        if marks[i] > marks[i + 1]:
            sweets[i] = max(sweets[i], sweets[i + 1] + 1)
    return sum(sweets)


if __name__ == "__main__":
    print(fewest_sweets([4, 6, 7, 3, 2, 1, 5]))  # 15
```

</details>

### 5. Cards that vanish

On the table are the cards 2 2 3 3 3 4 7 7 7 8 8 8 9 9. You take one, and get as many points as it says. But then all the cards vanish that are exactly one larger or one smaller. Go on until nothing is left. How many points can you get? (48)

<details class="check">
<summary>A hint</summary>
<p>You have taken a 3. What about the other two 3s?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Dynamic programming</strong>, in disguise. After the first 3, the 2s and the 4 are gone. So nothing can happen to the other 3s any more, and you take them as well. You do not choose cards, you choose <em>numbers</em>, and never two neighbouring ones. The 2 is worth 4 points, the 3 is worth 9, the 4 is worth 4, and so on. Those are the <a href="/algorithms/dynamic-programming/along-a-line/">stalls</a> in a row.</p>
<p><strong>The traps:</strong> the highest card first gives 47. The number with the largest sum first gives only 33.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
from collections import Counter


def most_points(cards: list[int]) -> int:
    count = Counter(cards)
    without = with_it = 0  # the best up to this number, without it, and with it
    for number in range(min(cards), max(cards) + 1):
        without, with_it = max(without, with_it), without + number * count[number]
    return max(without, with_it)


if __name__ == "__main__":
    print(most_points([2, 2, 3, 3, 3, 4, 7, 7, 7, 8, 8, 8, 9, 9]))  # 48
```

</details>

## Round two

### 6. The narrow newspaper

A line has room for 11 letters. The text is `go and see my grandmother today`. After every word, a new line may begin. Then count the empty places at the end of each line, and square that number, for the last line too. How small can the sum be? (86)

<details class="check">
<summary>A hint</summary>
<p>Which words stand in the first line? How many possibilities are there?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Dynamic programming</strong>, along a line. The decision is where the first line ends. What is left is the rest of the words. One number is on the note.</p>
<p><strong>The trap:</strong> fill each line as much as possible. That is what simple programs do. <code>go and see</code> is nearly full, but then <code>my</code> stands all alone, and costs 81. Together 118. The typesetting program TeX does it with a table, for each paragraph (<a href="https://doi.org/10.1002/spe.4380111102">Knuth and Plass, 1981</a>).</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def set_text(words: list[str], width: int) -> tuple[int, list[str]]:
    n = len(words)
    best = [(0, n)] * (n + 1)  # best[i]: for the words from i on, and where the next line begins
    for i in range(n - 1, -1, -1):
        length, options = -1, []
        for j in range(i, n):  # the first line holds the words i to j
            length += 1 + len(words[j])
            if length > width:
                break
            options.append(((width - length) ** 2 + best[j + 1][0], j + 1))
        best[i] = min(options)
    lines, i = [], 0
    while i < n:
        lines.append(" ".join(words[i:best[i][1]]))
        i = best[i][1]
    return best[0][0], lines


if __name__ == "__main__":
    print(set_text("go and see my grandmother today".split(), 11))
```

</details>

### 7. Two offices

Six people fly to a meeting, three to the first office and three to the second. Their tickets to the first or the second one cost 10 or 20, 30 or 90, 80 or 50, 60 or 20, 40 or 70, and 50 or 90 euros. How cheap can it be altogether? (210)

<details class="check">
<summary>A hint</summary>
<p>First send all six to the first office. What changes if one of them goes to the second one instead?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Greedy.</strong> All to the first office costs 270. Now three of them have to change, and each one brings a <em>difference</em>: +10, +60, -30, -40, +30, +40. Take the three smallest. Two numbers have become one, and what one person does has no effect on the others.</p>
<p><strong>The trap:</strong> the cheapest ticket first gives 240. In the end, somebody has to take the one for 90. A table with people and free seats would be right, too. And with <em>three</em> offices, there is not a single difference any more, so there you need it.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def cheapest_split(tickets: list[tuple[int, int]]) -> int:
    half = len(tickets) // 2
    people = sorted(tickets, key=lambda t: t[0] - t[1])  # how much cheaper is the first office?
    return sum(first for first, _ in people[:half]) + sum(second for _, second in people[half:])


if __name__ == "__main__":
    print(cheapest_split([(10, 20), (30, 90), (80, 50), (60, 20), (40, 70), (50, 90)]))  # 210
```

</details>

### 8. Two jugs

You have a tap, a jug for 5 litres and one for 3 litres, both without any marks. You can fill one, empty one, or pour from one into the other until the one is empty or the other is full. How few steps do you need to have exactly 4 litres in one of them? And with jugs for 6 and 4 litres, for exactly 3 litres? (6, impossible)

<details class="check">
<summary>A hint</summary>
<p>What is on the note? And can you come back to a note that you have had before?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Neither.</strong> The note is small: how much is in each jug. So far, it looks like dynamic programming. But you can fill a jug and empty it again, and then you are back at the start. The rest does not get smaller, so the recursion would run in circles. All steps cost the same, so go in waves: everything that you can reach in one step, then in two, and so on. That is <a href="/algorithms/graph/traversals-bfs-dfs/">breadth-first search</a>.</p>
<p>With 6 and 4 litres, all the amounts stay even.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
from collections import deque


def fewest_steps(large: int, small: int, goal: int) -> int | None:
    steps = {(0, 0): 0}
    queue = deque(steps)
    while queue:
        a, b = now = queue.popleft()
        if goal in now:
            return steps[now]
        down, up = min(a, small - b), min(b, large - a)  # pour from one into the other
        for after in ((large, b), (a, small), (0, b), (a, 0), (a - down, b + down), (a + up, b - up)):
            if after not in steps:
                steps[after] = steps[now] + 1
                queue.append(after)
    return None


if __name__ == "__main__":
    print(fewest_steps(5, 3, 4), fewest_steps(6, 4, 3))  # 6 None
```

</details>

### 9. The largest product

The row is 2 3 -2 4 -1. Choose some numbers that stand side by side, so that their product is as large as possible. And if the -1 at the end is missing? (48, 6)

<details class="check">
<summary>A hint</summary>
<p>Look at all the pieces that end at the 4. The best product is 4, and the worst one is -48. What happens when the -1 comes?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Dynamic programming</strong>, with <em>two</em> numbers in each field. “The best piece that ends exactly here” is the right question. But the best one is not enough. A product that is far below zero becomes the largest one as soon as a negative number comes. So remember the largest and the smallest.</p>
<p><strong>The trap:</strong> with the largest one alone, you get 6 for the whole row. That is the test with two histories: the same best product, and different futures.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def largest_product(numbers: list[int]) -> int:
    best = high = low = numbers[0]  # the largest and the smallest product that ends here
    for n in numbers[1:]:
        ends = (n, high * n, low * n)
        high, low = max(ends), min(ends)
        best = max(best, high)
    return best


if __name__ == "__main__":
    print(largest_product([2, 3, -2, 4, -1]), largest_product([2, 3, -2, 4]))  # 48 6
```

</details>

### 10. The till

In a till, there are coins of 5, 1, 10, 2, 1 and 21. What is the smallest amount that you *cannot* put together from them? (20)

<details class="check">
<summary>A hint</summary>
<p>Sort the coins. Suppose that you can already make every amount up to 4, and now a 5 comes.</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Greedy.</strong> Keep a single number: up to where can I make <em>everything</em>? With 1, 1 and 2, that is 4. With the 5, everything up to 9 is possible, and with the 10, everything up to 19. Now the 21 comes, and there is a gap. All later coins are even larger, so nobody can make 20.</p>
<p>A <a href="/algorithms/dynamic-programming/knapsack/">table with yes and no</a> for each amount is right as well. But if the coins are worth billions, it gets far too long.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def first_impossible(coins: list[int]) -> int:
    reach = 0  # every amount from 0 to reach is possible
    for coin in sorted(coins):
        if coin > reach + 1:
            break
        reach += coin
    return reach + 1


if __name__ == "__main__":
    print(first_impossible([5, 1, 10, 2, 1, 21]))  # 20
```

</details>

## Round three

### 11. Enough energy

You begin at the top left, and want to get to the bottom right, only right or down. In every field, you win or lose energy, also in the first and in the last one. It must never fall below 1. How little is enough to begin with? (3)

```text
-2   -4    5
 2   -2    5
-1   -3    1
```

<details class="check">
<summary>A hint</summary>
<p>Stand in front of the last field. How much do you need there, before you enter it?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Dynamic programming</strong>, on a grid, but <em>from the end</em>. The question is: how much do I need before I enter this field? Take the smaller one of the two fields that come next, and subtract what this field gives. It is never less than 1.</p>
<p><strong>The trap:</strong> from the front, two things matter, how much I have now, and how low I have been on the way. One of them alone is not enough. The way with the largest sum needs 7, and “always to the better neighbour” needs 5.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
import math


def enough_to_begin(board: list[list[int]]) -> int:
    rows, columns = len(board), len(board[0])
    need = [[math.inf] * (columns + 1) for _ in range(rows + 1)]  # before you enter this field
    need[rows][columns - 1] = 1  # behind the last field, 1 must be left
    for r in range(rows - 1, -1, -1):
        for c in range(columns - 1, -1, -1):
            need[r][c] = max(1, min(need[r + 1][c], need[r][c + 1]) - board[r][c])
    return need[0][0]


if __name__ == "__main__":
    print(enough_to_begin([[-2, -4, 5], [2, -2, 5], [-1, -3, 1]]))  # 3
```

</details>

### 12. Ice cream

Along a beach, there are seven places for a stall, at 1, 3, 4, 8, 12, 13 and 20 metres. Four people want to sell ice cream, and stand as far away from each other as possible. What counts is the *smallest* distance between two of them. How large can it be? (5)

<details class="check">
<summary>A hint</summary>
<p>Could it be 5? How would you find that out?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Neither</strong>, or a bit of both: guess and check. If a distance of 5 is possible, then 4 is possible as well. So you can guess the answer with a <a href="/algorithms/searching/binary-search/">binary search</a>. The check itself is greedy: the first one stands at 1, and each further one at the first place that is far enough away. That way, you are always ahead.</p>
<p><strong>The sign:</strong> “make the smallest as large as possible”, and the other way round.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def farthest_apart(places: list[int], sellers: int) -> int:
    places = sorted(places)

    def possible(gap: int) -> bool:
        count, last = 1, places[0]
        for place in places:
            if place - last >= gap:
                count, last = count + 1, place
        return count >= sellers

    low, high = 0, places[-1] - places[0]
    while low < high:
        middle = (low + high + 1) // 2
        if possible(middle):
            low = middle
        else:
            high = middle - 1
    return low


if __name__ == "__main__":
    print(farthest_apart([1, 3, 4, 8, 12, 13, 20], 4))  # 5
```

</details>

### 13. The lost photo

Five people lined up for a photo, and the photo is lost. Everybody remembers only one thing: how many of the people *in front of them* were at least as tall as they are. Ada (170 cm) says 0, Bo (150) says 2, Cy (180) says 0, Di (160) says 1, and Ed (170) says 1. In which order did they stand? (Ada, Di, Bo, Ed, Cy)

<details class="check">
<summary>A hint</summary>
<p>Would Cy notice if Bo stood somewhere else?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Greedy.</strong> Nobody counts the people who are smaller. So begin with the tallest, and put down one after the other. When it is your turn, everybody who stands there already is at least as tall as you are, so your number says exactly where you belong. And whoever comes later is smaller, and changes nothing for you. (If two are equally tall, the one with the smaller number goes first.)</p>
<p>There are 120 orders here, and with 20 people, more than 10<sup>18</sup>. The question that saves you is not “which order?”, but “<em>whom</em> can I place now, without ever having to move them again?”</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def line_up(people: list[tuple[str, int, int]]) -> list[str]:
    """Each person: name, height, and how many in front of them are at least as tall."""
    line: list[str] = []
    for name, _, in_front in sorted(people, key=lambda p: (-p[1], p[2])):
        line.insert(in_front, name)  # everybody in the line so far is at least as tall
    return line


if __name__ == "__main__":
    print(line_up([("Ada", 170, 0), ("Bo", 150, 2), ("Cy", 180, 0), ("Di", 160, 1), ("Ed", 170, 1)]))
```

</details>

### 14. The knight on the phone

A chess knight stands on a key of this phone, and dials its number. Then it jumps, two keys in one direction and one to the side, and dials the next number, and so on. It may begin anywhere. How many different numbers with 10 digits can it dial? (14,912)

```text
1  2  3
4  5  6
7  8  9
   0
```

<details class="check">
<summary>A hint</summary>
<p>The number is half finished. What do you have to know about it to be able to go on?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Dynamic programming.</strong> “How many” has no best choice, so it cannot be greedy. On the note are the key on which the knight stands, and how many digits are missing. That makes 100 notes. And different ways always give different numbers, so nothing is counted twice.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
JUMPS = {
    1: [6, 8], 2: [7, 9], 3: [4, 8],
    4: [0, 3, 9], 5: [], 6: [0, 1, 7],
    7: [2, 6], 8: [1, 3], 9: [2, 4],
    0: [4, 6],
}


def numbers(length: int) -> int:
    ending = [1] * 10  # ending[d]: how many numbers end in d
    for _ in range(length - 1):
        ending = [sum(ending[before] for before in JUMPS[digit]) for digit in range(10)]
    return sum(ending)


if __name__ == "__main__":
    print(numbers(1), numbers(2), numbers(3), numbers(10))  # 10 20 46 14912
```

</details>

### 15. Races

You have five horses, with speeds of 52, 61, 47, 66 and 58. Somebody else has five as well, with 60, 50, 68, 57 and 64. Each of yours runs against one of theirs, and the faster one wins. You may decide who runs against whom. How many races can you win? (4)

<details class="check">
<summary>A hint</summary>
<p>What is your slowest horse good for?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Greedy.</strong> “Each one gets a partner” sounds like matching. But here, there is an <em>order</em>: whoever beats a fast horse also beats all the slower ones. So take your slowest. If it can beat <em>their</em> slowest, it should do so, because any faster horse would be wasted on that. If it cannot, it cannot beat anybody, and it runs against their fastest.</p>
<p><strong>The trap:</strong> the fastest against the fastest, the second against the second. Then you do not win a single race. In China, they tell this story about General Tian Ji, and it is more than 2,000 years old.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def most_wins(ours: list[int], theirs: list[int]) -> int:
    wins, theirs = 0, sorted(theirs)
    for horse in sorted(ours):
        if horse > theirs[wins]:  # the slowest of theirs that is not beaten yet
            wins += 1
    return wins


if __name__ == "__main__":
    print(most_wins([52, 61, 47, 66, 58], [60, 50, 68, 57, 64]))  # 4
```

</details>

## Round four

### 16. Dinner

Five guests are coming. A cannot stand B and C. B cannot stand C and D either. C and D do not get on, and neither do D and E. Nobody should sit at a table with somebody whom they cannot stand. Are two tables enough? Are three? (no, yes)

<details class="check">
<summary>A hint</summary>
<p>Three guests are seated already. What does a colleague need to know to go on?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Neither.</strong> The colleague needs to know who sits <em>where</em>, so everything. The note is the whole history. And for three tables or more, it is one of the hard problems. But there are only five guests. So try, the most difficult guests first, and go back as soon as somebody finds no place. That is <a href="/algorithms/techniques/backtracking/">backtracking</a>.</p>
<p>For <em>two</em> tables, it is easy, by the way. Put A at the first one. Then B and C have to go to the second one, and so on. All of it is forced.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def seat_all(enemies: dict[str, set[str]], tables: int) -> dict[str, int] | None:
    guests = sorted(enemies, key=lambda g: -len(enemies[g]))  # the hardest ones first
    seat: dict[str, int] = {}

    def place(i: int) -> bool:
        if i == len(guests):
            return True
        guest = guests[i]
        used = max(seat.values(), default=-1)
        for table in range(min(tables, used + 2)):  # empty tables are all the same: try one
            if all(seat.get(enemy) != table for enemy in enemies[guest]):
                seat[guest] = table
                if place(i + 1):
                    return True
                del seat[guest]
        return False

    return seat if place(0) else None


if __name__ == "__main__":
    enemies = {"A": {"B", "C"}, "B": {"A", "C", "D"}, "C": {"A", "B", "D"}, "D": {"B", "C", "E"}, "E": {"D"}}
    print(seat_all(enemies, 2), seat_all(enemies, 3))
```

</details>

### 17. Strokes of the brush

A fence of five boards should be painted red, green, blue, green, red. With one stroke, you can paint any number of neighbouring boards in *one* colour, and new paint covers the old one. How few strokes are enough? And for red, green, blue, red, green, blue? (3, 5)

<details class="check">
<summary>A hint</summary>
<p>Think of the stroke that gives the first board its colour. How far should it go?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Dynamic programming</strong>, on ranges. Make the stroke for the first board first. Everything else comes on top of it. It ends right there, or it goes on as far as another board of <em>the same colour</em>. In the second case, there are two pieces left that know nothing about each other: what lies between the two boards, and everything from the second one on. So the note is a piece, from <code>i</code> to <code>j</code>.</p>
<p><strong>The trap:</strong> “one stroke for each colour, the widest first”. It works for the first fence, but for the second one, three strokes are not enough.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
from functools import cache


def fewest_strokes(fence: str) -> int:
    @cache
    def need(i: int, j: int) -> int:  # for the boards from i to j
        if i > j:
            return 0
        best = 1 + need(i + 1, j)  # the stroke for board i ends right there
        for k in range(i + 1, j + 1):
            if fence[k] == fence[i]:  # or it reaches as far as board k, and the rest comes on top
                best = min(best, need(i + 1, k - 1) + need(k, j))
        return best

    return need(0, len(fence) - 1)


if __name__ == "__main__":
    print(fewest_strokes("RGBGR"), fewest_strokes("RGBRGB"))  # 3 5
```

</details>

### 18. Six shows

You want to watch the shows a, b, c, d, e and f. There are packages: a b c d for 6 euros, a b e for 5, c d f for 5, e f for 5, and only e for 3. How cheaply can you get all six? (10)

<details class="check">
<summary>A hint</summary>
<p>What is still missing? How many different answers does this question have?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Dynamic programming</strong>, over <a href="/algorithms/dynamic-programming/subsets/">subsets</a>. On the note is the set of shows that you have. With six shows, there are 64 sets, and for each one, you try every package.</p>
<p><strong>The trap:</strong> the lowest price per new show first. That is the large package, for 1.50 each. After it, you still need e f, and pay 11. With 60 shows, however, the table would be hopeless. Then this very rule would be <a href="/algorithms/greedy/good-enough/">good enough</a>.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
import math


def cheapest_cover(offers: list[tuple[int, str]], wanted: str) -> int:
    """best[set]: the lowest price for the shows in the set. A set is a number, one bit per show."""
    best = [0] + [math.inf] * (2 ** len(wanted) - 1)
    for have in range(len(best)):
        for price, shows in offers:
            after = have | sum(1 << wanted.index(show) for show in shows if show in wanted)
            best[after] = min(best[after], best[have] + price)
    return best[-1]


if __name__ == "__main__":
    print(cheapest_cover([(6, "abcd"), (5, "abe"), (5, "cdf"), (5, "ef"), (3, "e")], "abcdef"))  # 10
```

</details>

### 19. Water in the park

These are the paths in a park. At every place, there should be a tap, or at least one at a place directly next to it. How few taps are enough? (3)

```text
gate ─── oak ───── bench
 │        └─────── swing
 │
pond ─── bridge ── hut ─── well
```

<details class="check">
<summary>A hint</summary>
<p>You have finished everything below a place. In which <em>three</em> situations can this place be?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Dynamic programming</strong>, on a tree, with three modes. Either there is a tap here. Or there is none, but there is one directly below. Or it is still dry, and the place above has to help. “With a tap” and “without” are not enough, because without one, it can be fine or not.</p>
<p><strong>And here, greedy is right, too.</strong> Take the dry place that is farthest away from the gate, and put a tap <em>directly above</em> it. Everything farther out has water already, so up there it is of the most use. “The place with the most neighbours first” is wrong for other parks, however.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
import math


def fewest_taps(paths: dict[str, list[str]], root: str) -> int:
    def solve(place: str) -> tuple[float, float, float]:
        """The fewest from here down: with a tap here, with a tap directly below, or still dry."""
        tap, watered, dry = 1, math.inf, 0
        for below in paths.get(place, []):
            t, w, d = solve(below)
            watered = min(watered + min(t, w), dry + t)
            tap, dry = tap + min(t, w, d), dry + w
        return tap, watered, dry

    tap, watered, _ = solve(root)
    return int(min(tap, watered))


if __name__ == "__main__":
    paths = {
        "gate": ["oak", "pond"], "oak": ["bench", "swing"],
        "pond": ["bridge"], "bridge": ["hut"], "hut": ["well"],
    }
    print(fewest_taps(paths, "gate"))  # 3
```

</details>

### 20. Planks

Some tiles of this floor are broken (`#`). A plank covers two good tiles, side by side or one above the other. Planks must not overlap. How many can you lay? (4)

```text
.  .  .  #  .
.  #  #  .  .
.  .  #  #  .
```

<details class="check">
<summary>A hint</summary>
<p>Colour the floor like a chessboard. What does every plank cover?</p>
</details>

<details class="check">
<summary>Which one is it, and why?</summary>
<p><strong>Neither.</strong> Every plank covers one white tile and one black one. So every white tile is looking for a black partner next to it. These are the people and the tasks from <a href="/algorithms/greedy/which-one/">the last page</a>, and it is matching: “could you move over?” There are only four black tiles here, so nobody can lay more than four planks. That is a ceiling, and it is reached.</p>
<p><strong>The trap:</strong> begin at the top left, and lay a plank wherever there is room. That makes three.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
Tile = tuple[int, int]


def most_planks(floor: list[str]) -> int:
    free = {(r, c) for r, row in enumerate(floor) for c, tile in enumerate(row) if tile == "."}
    partner: dict[Tile, Tile] = {}

    def find(tile: Tile, asked: set[Tile]) -> bool:
        r, c = tile
        for other in ((r - 1, c), (r, c - 1), (r, c + 1), (r + 1, c)):
            if other in free and other not in asked:
                asked.add(other)
                if other not in partner or find(partner[other], asked):  # could you move over?
                    partner[other] = tile
                    return True
        return False

    return sum(find(tile, set()) for tile in sorted(free) if sum(tile) % 2 == 0)


if __name__ == "__main__":
    print(most_planks(["...#.", ".##..", "..##."]))  # 4
```

</details>

## How did it go?

What counts is not how many you solved. It is *where* you got stuck.

| What happened | What helps |
| --- | --- |
| I trusted a rule, and it was wrong | [Find a Rule, Then Break It](/algorithms/greedy/find-and-break/). The hunt takes ten minutes, and it would have told you |
| My rule broke, and then I did not know how to go on | The bridge in [The Whole Path](/algorithms/greedy/the-whole-path/). The broken example contains nearly the whole table |
| My rule was right, but I could not say why | [Does It Always Work?](/algorithms/greedy/does-it-always-work/) Do Stations 3 and 4 again |
| I wrote a table, and one rule would have been enough | That is not a mistake. Your solution is right. If you want the faster one: [Why a Rule Always Works](/algorithms/greedy/proving/) |
| I knew that it was a table, but did not find the note | [Finding the Subproblem](/algorithms/dynamic-programming/finding-the-state/), and there the two histories |
| My note was right, but my program was not | [Recursive to Iterative](/algorithms/dynamic-programming/recursive-and-iterative/), and the list of symptoms in the [Workshop](/algorithms/dynamic-programming/workshop/) |
| I did not see that it was neither | [Greedy, DP or Neither?](/algorithms/greedy/which-one/), Step 6 |
| I needed the hint every time | That is normal in the first round. Do the same ones again in a week, without the hints |

## And now?

You can take a problem apart that you have never seen before. You ask what the first decision is, and what is left. You know how many notes there will be before you write a line of code. You turn a recursion into a table, and back. You do not trust a rule until you have tried to break it, and you can say why it always works. And if it breaks, you make a table out of the pieces. And if nothing fits, you know that as well.

What is missing now is practice. Two good places for it, both free, and with an automatic judge:

- [AtCoder Educational DP Contest](https://atcoder.jp/contests/dp): 26 problems from A to Z, one for almost every kind of table
- [CSES Problem Set](https://cses.fi/problemset/): the part *Dynamic Programming*, and the part *Sorting and Searching*, which is full of greedy rules without a label

Keep a small notebook, with three lines for each problem: what it was, what was on the note or in the rule, and which trap you fell into. After fifty problems, read it again. You will find that you have made only four or five different mistakes.
