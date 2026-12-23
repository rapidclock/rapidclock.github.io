---
title: Field Test
kind: list
description: Twenty problems that do not name a method. They come from the whole track, and for some of them, the simplest thing is right. For each one, there is a hint, then the method with its reason and the trap, and a short program. This is where you find out what you can really do.
prereqs:
  - /algorithms/choosing/
---

On the page about binary search, every problem can be halved. So you have always known what to do before you had read the problem to its end. Here, nobody tells you.

Dynamic programming and greedy rules have a [field test](/algorithms/greedy/field-test/) of their own. The problems on this page come from all the other parts of the track, in no particular order.

## The rules

1. Take a sheet of paper, and 15 minutes for each problem. Do not open anything yet.
2. Solve the small example by hand, and watch what you do.
3. Write down the slow and simple way, and how many steps it takes. Perhaps it is quick enough.
4. If not: what does it do **twice**, or for nothing? The steps are on [Choosing an Algorithm](/algorithms/choosing/).
5. Say your answer aloud: which method, **and why it is right**. Say also which one looks right and is not.
6. Now open the boxes, one after the other. If the hint is enough, close the page again and go on by yourself.
7. Write the program, and compare it with the slow way on small random examples.

Two or three problems a day are better than all twenty at once. Repeat those that went wrong after a week.

## Round one

### 1. Fence posts

You have beams with lengths of 802, 743, 457 and 539 cm, and need 11 posts, all of the same length in whole centimetres. A post must be cut from one beam. How long can the posts be? (200 cm)

<details class="check">
<summary>A hint</summary>
<p>Somebody claims: “150 cm works.” How do you check that? And what does it say about 149 cm?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong><a href="/algorithms/searching/binary-search/">Binary search</a> for the answer.</strong> There is no formula for the length. But for a <em>given</em> length, it is easy to count the posts: divide each beam by it, and add up. And if a length works, every shorter one works, too. So there is one border, and each check rules out half. Ten checks are enough.</p>
<p><strong>The trap:</strong> dividing the total length by 11. That gives 231 cm. But then, there would be posts made of two pieces.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def longest_post(beams: list[int], posts: int) -> int:
    works, too_long = 0, max(beams) + 1
    while too_long - works > 1:
        length = (works + too_long) // 2
        if sum(beam // length for beam in beams) >= posts:
            works = length
        else:
            too_long = length
    return works  # 0 if not even 1 cm works


if __name__ == "__main__":
    print(longest_post([802, 743, 457, 539], 11))  # 200
```

</details>

### 2. What can I cook?

For each dish, you know what it needs: things from the shop, or other dishes. You have flour, water, oil and tomatoes. Bread needs flour and water. Pizza needs bread, tomatoes and cheese. Sauce needs tomatoes and oil. Bruschetta needs bread and sauce. Dish X needs dish Y, and Y needs X. Which can you make? (bread, sauce and bruschetta)

<details class="check">
<summary>A hint</summary>
<p>For each dish, count how many things are still missing. When does that number change?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong>A <a href="/algorithms/graph/topological-sort/">topological order</a>.</strong> “Needs” is an arrow, and a dish is ready when nothing is missing any more. Then it counts as something that you have, and may complete others. Start with the things in your kitchen.</p>
<p>X and Y wait for each other for ever, and nobody has to look for this circle. Their number never becomes 0, and the same goes for the pizza without its cheese.</p>
<p><strong>The trap:</strong> going through all dishes again and again, until nothing new turns up. That is right. But with 100,000 dishes in a bad order, it takes 100,000 rounds.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def can_make(needs: dict[str, list[str]], have: list[str]) -> list[str]:
    missing = {dish: len(things) for dish, things in needs.items()}
    used_in: dict[str, list[str]] = {}
    for dish, things in needs.items():
        for thing in things:
            used_in.setdefault(thing, []).append(dish)
    ready, made = list(have), []
    while ready:
        for dish in used_in.get(ready.pop(), []):
            missing[dish] -= 1
            if missing[dish] == 0:
                made.append(dish)
                ready.append(dish)
    return sorted(made)


if __name__ == "__main__":
    needs = {
        "bread": ["flour", "water"],
        "pizza": ["bread", "tomatoes", "cheese"],
        "sauce": ["tomatoes", "oil"],
        "bruschetta": ["bread", "sauce"],
        "X": ["Y"],
        "Y": ["X"],
    }
    print(can_make(needs, ["flour", "water", "oil", "tomatoes"]))
    # ['bread', 'bruschetta', 'sauce']
```

</details>

### 3. By last name

A list with 2 million people is sorted by first name. You need it sorted by last name, and people with the same last name should still be sorted by first name. What do you have to do? And what do you have to know about the sort that you use?

<details class="check">
<summary>A hint</summary>
<p>The list knows something already. Which kind of sort does not destroy it?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong>Sort once, by last name, with a sort that is <a href="/algorithms/searching/merge-sort/">stable</a>.</strong> Stable means that equal ones keep their order. All people called Meyer are equal here, and they are in the order of their first names already.</p>
<p>So you have to know whether your sort promises that. <code>sort</code> in Python and <code>sort</code> in Rust do. <code>sort_unstable</code> in Rust, and <code>sort.Slice</code> and <code>slices.SortFunc</code> in Go, do not. In Go, take <code>slices.SortStableFunc</code>.</p>
<p><strong>The trap:</strong> testing it with ten people. Many unstable sorts use insertion sort for short lists, and that one <em>is</em> stable. So the test passes, and the real list comes out wrong.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def by_last_name(people: list[str]) -> list[str]:
    """The people are sorted by first name already."""
    return sorted(people, key=lambda person: person.split()[1])


if __name__ == "__main__":
    people = ["Ana Meyer", "Ben Abel", "Cy Meyer", "Dee Abel", "Eli Meyer"]
    print(by_last_name(people))
    # ['Ben Abel', 'Dee Abel', 'Ana Meyer', 'Cy Meyer', 'Eli Meyer']
```

</details>

### 4. The cousins

In a family tree with 40 people, each person knows one parent. Once a month, somebody asks for the closest common ancestor of two of them. What do you use, and why? (Leo and Mia have the parent Ida, Ida and Eva have the parent Otto, and Tom has the parent Eva. For Leo and Tom, it is Otto.)

<details class="check">
<summary>A hint</summary>
<p>Forty people, once a month.</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong>Walk up twice.</strong> Write down everybody above the first person, and then walk up from the second one until you meet somebody on the list. That takes a handful of steps.</p>
<p><strong>The trap:</strong> the jumps from <a href="/algorithms/tree/lowest-common-ancestor/">Lowest Common Ancestor</a>. The question has the same name as the page. But the jumps pay off with many questions in a deep tree. A family tree with 40 people has perhaps six levels, so walking up is never more than a few steps. There is nothing to save.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def closest_common(parent: dict[str, str], a: str, b: str) -> str | None:
    above = {a}
    while a in parent:
        a = parent[a]
        above.add(a)
    while b not in above:
        if b not in parent:
            return None  # they are not related
        b = parent[b]
    return b


if __name__ == "__main__":
    parent = {"leo": "ida", "mia": "ida", "ida": "otto"}
    parent |= {"eva": "otto", "tom": "eva"}
    print(closest_common(parent, "leo", "tom"), end=" ")
    print(closest_common(parent, "leo", "mia"))  # otto ida
```

</details>

### 5. Lost dots

An internet address has four numbers from 0 to 255, separated by dots, and without zeros in front. A single 0 is allowed. The dots of `25525511135` were lost. Which addresses can it have been? (255.255.11.135 and 255.255.111.35)

<details class="check">
<summary>A hint</summary>
<p>How long can the first number be? And after that, what is left?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong><a href="/algorithms/techniques/backtracking/">Backtracking</a>.</strong> You need <em>all</em> of them, so all have to be tried. There are four decisions, each with at most three possibilities, and you see at once if a number is above 255. That is 81 combinations at most.</p>
<p><strong>What works as well:</strong> three loops, one for each dot. With so few decisions, that is just as good.</p>
<p><strong>The trap:</strong> the zeros. <code>010010</code> can be 0.10.0.10 or 0.100.1.0, but not 01.0.01.0.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def addresses(digits: str, numbers: int = 4) -> list[str]:
    if numbers == 0:
        return [""] if digits == "" else []
    out = []
    for length in range(1, min(3, len(digits)) + 1):
        number = digits[:length]
        if int(number) <= 255 and str(int(number)) == number:
            for rest in addresses(digits[length:], numbers - 1):
                out.append(f"{number}.{rest}" if rest else number)
    return out


if __name__ == "__main__":
    print(addresses("25525511135"))  # ['255.255.11.135', '255.255.111.35']
    print(addresses("010010"))  # ['0.10.0.10', '0.100.1.0']
```

</details>

## Round two

### 6. Dance partners

You have the heights of 200,000 leaders and of 200,000 followers. Find one of each whose heights differ the least. How large is the difference? (For 170, 182, 165 and 178, 160, 190, it is 4.)

<details class="check">
<summary>A hint</summary>
<p>Sort both. Now compare the two smallest. Which one of them can you forget afterwards, and why?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong>Sort, and <a href="/algorithms/lists/two-pointers/">two pointers</a>.</strong> Compare the smallest leader with the smallest follower. All other partners are even further away from the <em>smaller</em> one of the two. So this one can go for good. Go on with the next one, and after at most 400,000 steps, you are finished.</p>
<p><strong>What works as well:</strong> sort the followers, and look for the two neighbours of each leader with a binary search.</p>
<p><strong>The trap:</strong> comparing the shortest with the shortest, the second with the second, and so on. That is a rule for pairing off <em>everybody</em>, and not for finding the one best pair.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def smallest_difference(leaders: list[int], followers: list[int]) -> int:
    a, b = sorted(leaders), sorted(followers)
    i = j = 0
    best = abs(a[0] - b[0])
    while i < len(a) and j < len(b):
        best = min(best, abs(a[i] - b[j]))
        if a[i] < b[j]:
            i += 1  # everybody else in b is even further away from it
        else:
            j += 1
    return best


if __name__ == "__main__":
    print(smallest_difference([170, 182, 165], [178, 160, 190]))  # 4
```

</details>

### 7. Few changes

Bus line 1 goes round between the stops 1, 2 and 7. Line 2 goes round between 3, 6 and 7. You want to go from stop 1 to stop 6 with as few different buses as possible. The number of stops does not matter. (2 buses) There may be 500 lines with 100,000 stops altogether.

<details class="check">
<summary>A hint</summary>
<p>What costs something here, and what is free? The thing that costs something is a step.</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong><a href="/algorithms/graph/traversals-bfs-dfs/">Breadth first</a>, with the lines as steps.</strong> One step is: get on a line, and reach <em>all</em> of its stops at once. All steps cost the same, one bus. So the first time that you reach the goal, you have used the fewest buses.</p>
<p>Each line has to be taken only once. After that, all of its stops are known, and it cannot help any more.</p>
<p><strong>The trap:</strong> an edge from each stop to the next one. Then the search finds the way with the fewest <em>stops</em>, and perhaps it changes the bus five times.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def fewest_buses(lines: list[list[int]], start: int, goal: int) -> int | None:
    lines_at: dict[int, list[int]] = {}
    for number, stops in enumerate(lines):
        for stop in stops:
            lines_at.setdefault(stop, []).append(number)
    known, wave, used = {start}, [start], set()
    buses = 0
    while wave:
        if goal in known:
            return buses
        buses, after = buses + 1, []
        for stop in wave:
            for number in lines_at.get(stop, []):
                if number not in used:
                    used.add(number)
                    after += [s for s in lines[number] if s not in known]
                    known.update(lines[number])
        wave = after
    return None


if __name__ == "__main__":
    print(fewest_buses([[1, 2, 7], [3, 6, 7]], 1, 6))  # 2
```

</details>

### 8. The caller

A radio station gets calls all afternoon, and nobody knows how many there will be. At the end, one caller wins, and everybody must have had the same chance. Only one line can be kept on hold. How do you do it? And with two winners and two lines on hold?

<details class="check">
<summary>A hint</summary>
<p>If the show ended right after the third call, which chance should the third caller have?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong><a href="/algorithms/techniques/reservoir-sampling/">Reservoir sampling</a>.</strong> The third caller takes the place on hold with the chance 1/3, the fourth one with 1/4, and so on. Whoever is on hold stays there with 2/3, then with 3/4. So after four calls, the first one is still there with 1/2 · 2/3 · 3/4 = 1/4, like everybody else.</p>
<p>With two lines, caller number n gets in with the chance 2/n, and takes one of the two places at random.</p>
<p><strong>The trap:</strong> throwing a coin for each new caller. Then the last one wins with 1/2, and the first one hardly ever.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
import random
from collections import Counter


def winners(callers, lines: int) -> list[str]:
    on_hold: list[str] = []
    for number, caller in enumerate(callers, start=1):
        if number <= lines:
            on_hold.append(caller)
        else:
            place = random.randrange(number)
            if place < lines:
                on_hold[place] = caller
    return on_hold


if __name__ == "__main__":
    random.seed(4)
    for lines in (1, 2):
        won = Counter()
        for _ in range(10_000):
            won.update(winners("abcde", lines))
        print({caller: round(won[caller] / 10_000, 2) for caller in "abcde"})
    # with one line, about 0.2 for each, and with two about 0.4
```

</details>

### 9. Exactly three odd ones

How many stretches of a list contain exactly `k` odd numbers? A stretch is one or more neighbours. (For 1 1 2 1 1 and `k` = 3, there are 2.) The list has a million numbers.

<details class="check">
<summary>A hint</summary>
<p>Count the odd numbers from the beginning. If there are 7 up to here, where may the stretch begin?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong><a href="/algorithms/lists/prefix-sums/">Prefix sums</a> and counting.</strong> Count the odd numbers from the beginning up to each place. A stretch has exactly 3 of them if the count at its end is 3 more than the count before its beginning. So at each place, ask: how often have I seen “my count, minus 3” so far? One look for each place.</p>
<p><strong>What works as well:</strong> a <a href="/algorithms/lists/sliding-window/">window</a>, but not directly. Count the stretches with <em>at most</em> 3, and subtract those with at most 2.</p>
<p><strong>The trap:</strong> a window for “exactly”. An even number at the edge changes nothing. So should the window grow or shrink there? Both can be right, and the window counts some stretches twice or not at all.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def stretches(numbers: list[int], k: int) -> int:
    seen = {0: 1}  # before the first number, there are no odd ones
    odd = found = 0
    for number in numbers:
        odd += number % 2
        found += seen.get(odd - k, 0)
        seen[odd] = seen.get(odd, 0) + 1
    return found


if __name__ == "__main__":
    print(stretches([1, 1, 2, 1, 1], 3))  # 2
```

</details>

### 10. The product code

Somebody types a code with 8 characters, letters and digits, and exactly one of them is wrong. No character is missing, and none is too many. There are 2 million valid codes. Find the ones that could be meant, fast.

<details class="check">
<summary>A hint</summary>
<p>You can go through the 2 million codes. Or you can go through the possible mistakes. How many of those are there?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong>Try all mistakes, and look each one up in a <a href="/data-structures/hashing/hash-table/">hash set</a>.</strong> There are 8 places, and 35 other characters for each. That is 280 candidates, instead of 2 million codes.</p>
<p><strong>The trap:</strong> “typing error” sounds like the <a href="/algorithms/string-based/distance-metrics/">edit distance</a>. But nothing is missing and nothing is shifted, so comparing place by place would be enough. And even that has to be done 2 million times.</p>
<p>Always ask from which side there is less to try. It is a question that belongs to no page, and it helps on all of them.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
CHARACTERS = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"


def could_be_meant(typed: str, valid: set[str]) -> list[str]:
    candidates = (
        typed[:i] + other + typed[i + 1 :]
        for i in range(len(typed))
        for other in CHARACTERS
        if other != typed[i]
    )
    return sorted(code for code in candidates if code in valid)


if __name__ == "__main__":
    valid = {"A7KX02PQ", "A7KX92PQ", "B7KX02PZ", "7KX02PQA"}
    print(could_be_meant("A7KX82PQ", valid))  # ['A7KX02PQ', 'A7KX92PQ']
```

</details>

## Round three

### 11. The most reliable route

Each connection between two computers works with a certain probability: A–B 0.5, B–C 0.5 and A–C 0.2. Which route from A to C is the most likely to work from one end to the other? (By way of B, with 0.25)

<details class="check">
<summary>A hint</summary>
<p>What happens to the probability of a route when you make it longer? Can it ever go up?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong><a href="/algorithms/graph/dijkstra/">Dijkstra</a>, with two small changes.</strong> The probabilities of the connections are multiplied, and always take the <em>most</em> likely place next, not the nearest one. Everything else stays.</p>
<p>And why is it still right? Because a probability is at most 1, so a route never gets better by going on. The best open place can therefore not be improved over any other one. That is the whole argument of the page, and it does not say anything about sums.</p>
<p><strong>The trap:</strong> the fewest connections. Here, the direct one works with only 0.2.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
import heapq

Lines = dict[tuple[str, str], float]


def most_reliable(lines: Lines, start: str, goal: str) -> tuple[float, str]:
    next_to: dict[str, list[tuple[str, float]]] = {}
    for (a, b), chance in lines.items():
        next_to.setdefault(a, []).append((b, chance))
        next_to.setdefault(b, []).append((a, chance))
    done = set()
    best = [(-1.0, start)]  # with a minus, since the heap gives the smallest
    while best:
        chance, route = heapq.heappop(best)
        here = route[-1]
        if here == goal:
            return -chance, route
        if here not in done:
            done.add(here)
            for there, works in next_to.get(here, []):
                heapq.heappush(best, (chance * works, route + there))
    return 0.0, ""


if __name__ == "__main__":
    lines = {("A", "B"): 0.5, ("B", "C"): 0.5, ("A", "C"): 0.2}
    print(most_reliable(lines, "A", "C"))  # (0.25, 'ABC')
```

</details>

### 12. The necklaces

Two necklaces are written down as words, one letter for each bead. A necklace can be turned, and it can also be flipped over. Are the two the same? (`abcd` and `cbad`: yes. `abcd` and `acbd`: no)

<details class="check">
<summary>A hint</summary>
<p>Write the first necklace down twice, one after the other. What can you find in it?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong>A search in the doubled word.</strong> <code>abcdabcd</code> contains every turned version of <code>abcd</code>. So look for the second necklace in it, and then for the second necklace backwards. And do not forget to compare the lengths first.</p>
<p>For the search itself, your library is enough. If the necklaces were very long and came from strangers, take <a href="/algorithms/string-based/kmp/">KMP</a>, which never gets slow.</p>
<p><strong>The trap:</strong> sorting the beads, or counting them. That says whether they are made of the same beads, and nothing about the order.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def same_necklace(a: str, b: str) -> bool:
    return len(a) == len(b) and (b in a + a or b[::-1] in a + a)


if __name__ == "__main__":
    print(same_necklace("abcd", "cbad"), same_necklace("abcd", "acbd"))
    # True False
```

</details>

### 13. Too many cables

A network has more cables than it needs, and each one costs rent. Which cables do you cancel, so that you save as much as possible and everything stays connected? (A–B 4, B–C 3, C–A 5, C–D 1: cancel C–A, and save 5.)

<details class="check">
<summary>A hint</summary>
<p>Do not ask which ones go. Ask which ones stay.</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong>A <a href="/algorithms/graph/minimum-spanning-tree/">minimum spanning tree</a>, seen from the other side.</strong> The total rent of all cables is fixed. To save as much as possible, those that stay must be as cheap as possible together, and they must connect everything. So build the tree from the cheapest cable on, and cancel every cable whose ends are connected already.</p>
<p><strong>The trap:</strong> cancelling the most expensive cable first is right. But you may only do it as long as everything stays connected, and testing that after each cable costs a search each time. Union-find gives you the same answer with next to no work.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def cancel(cables: list[tuple[int, str, str]]) -> tuple[int, list[str]]:
    above: dict[str, str] = {}

    def leader(name: str) -> str:
        while above.setdefault(name, name) != name:
            above[name] = above[above[name]]
            name = above[name]
        return name

    saved, gone = 0, []
    for rent, a, b in sorted(cables):
        if leader(a) == leader(b):
            saved += rent
            gone.append(f"{a}-{b}")
        else:
            above[leader(a)] = leader(b)
    return saved, gone


if __name__ == "__main__":
    print(cancel([(4, "A", "B"), (3, "B", "C"), (5, "C", "A"), (1, "C", "D")]))
    # (5, ['C-A'])
```

</details>

### 14. The most frequent temperatures

There are 50 million measurements in a file, all in whole degrees between −60 and 60. Print the ten most frequent ones.

<details class="check">
<summary>A hint</summary>
<p>Which of the two numbers is large, and which one is small?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong><a href="/algorithms/searching/radix-sort/">Counting</a>.</strong> There are only 121 different values. So take an array with 121 counters, and go through the file once. After that, sort the 121 counters. That takes no time at all.</p>
<p><strong>The trap:</strong> “the ten most frequent” sounds like a <a href="/data-structures/trees/heaps/">heap</a> with ten places. It would be right for the last step. But that step only has 121 things to look at, so it does not matter how you do it. The work is in the first step, and there, a heap does not help.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def most_frequent(degrees, how_many: int) -> list[int]:
    count = [0] * 121
    for degree in degrees:  # one at a time, as they come from the file
        count[degree + 60] += 1
    order = sorted(range(121), key=lambda i: -count[i])
    return [i - 60 for i in order[:how_many] if count[i]]


if __name__ == "__main__":
    print(most_frequent(iter([5, -3, 5, 7, -3, 5]), 2))  # [5, -3]
```

</details>

### 15. The last one to hear it

The boss calls the people directly below, one after the other. Each call takes one minute. Whoever has been called starts calling their own people at once. In the best order, how many minutes does it take until everybody knows? (The boss has a, b and c below, and b has two people below: 3 minutes.)

<details class="check">
<summary>A hint</summary>
<p>Suppose you know for a, b and c how long each of them needs for their own people. Whom do you call first?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong>A walk through the <a href="/algorithms/tree/traversals/">tree</a>, children first</strong>, and in each node a sort. Everybody asks the people directly below how many minutes they need for their own part. Then call the one who needs the longest first. The first one is reached after 1 minute, the second one after 2, and so on. The largest sum of both is the answer for this node.</p>
<p>Why the longest first? Suppose that somebody quicker is called right before somebody slower. Swap the two. The slower one now begins earlier. The quicker one ends no later than the slower one ended before. So the swap never makes it worse.</p>
<p><strong>The trap:</strong> counting the levels of the tree. That would be right if everybody could call all their people at the same time.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def minutes(below: dict[str, list[str]], name: str) -> int:
    longest_first = sorted(
        (minutes(below, other) for other in below.get(name, [])), reverse=True
    )
    ends = [call + own for call, own in enumerate(longest_first, start=1)]
    return max(ends, default=0)


if __name__ == "__main__":
    print(minutes({"boss": ["a", "b", "c"], "b": ["d", "e"]}, "boss"))  # 3
```

</details>

## Round four

### 16. Through the wall

A map has free fields `.` and walls `#`. You go from the top left to the bottom right, and move up, down, left or right. You may break through walls. How many do you have to break at least? For this map, the answer is 2.

```text
.#...
.#.#.
##.#.
...##
.#.#.
```

<details class="check">
<summary>A hint</summary>
<p>The number of steps does not matter. So what does a step onto a free field cost, and what does a step onto a wall cost?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong>The cheapest way, with steps that cost 0 or 1.</strong> <a href="/algorithms/graph/dijkstra/">Dijkstra</a> does that as it is. But with only two prices, you do not even need the heap. Take a queue with two ends. A field that costs nothing more goes to the <em>front</em>, and one behind a wall goes to the <em>back</em>. So the queue is always sorted.</p>
<p><strong>The trap:</strong> a plain breadth-first search finds the way with the fewest <em>steps</em>. It may lead through many walls, although there is a long way round with fewer.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
from collections import deque


def fewest_walls(rows: list[str]) -> int:
    height, width = len(rows), len(rows[0])
    broken = {(0, 0): int(rows[0][0] == "#")}
    line, done = deque([(0, 0)]), set()
    while line:
        y, x = line.popleft()
        if (y, x) in done:
            continue
        done.add((y, x))
        for b, a in ((y - 1, x), (y + 1, x), (y, x - 1), (y, x + 1)):
            if not (0 <= b < height and 0 <= a < width):
                continue
            wall = rows[b][a] == "#"
            if (b, a) not in broken or broken[y, x] + wall < broken[b, a]:
                broken[b, a] = broken[y, x] + wall
                if wall:
                    line.append((b, a))
                else:
                    line.appendleft((b, a))
    return broken[height - 1, width - 1]


if __name__ == "__main__":
    print(fewest_walls([".#...", ".#.#.", "##.#.", "...##", ".#.#."]))  # 2
```

</details>

### 17. The forum

What do you use for each of these two, and why? (a) A large forum has a list of 5,000 forbidden phrases, some of them with several words. 2,000 messages arrive per second, with 200 letters each. (b) A sports club has 3 forbidden words, and ten messages per minute.

<details class="check">
<summary>A hint</summary>
<p>Multiply for each of them: letters per second, times the number of phrases.</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong>(a) <a href="/algorithms/string-based/aho-corasick/">Aho-Corasick</a>.</strong> 400,000 letters arrive per second. One phrase after the other would mean reading each of these letters at least once for each of 5,000 phrases, and that is 2 billion steps. Aho-Corasick reads each letter once, for all phrases together.</p>
<p><strong>(b) Three searches with your library</strong>, one for each word. That is nothing at all.</p>
<p><strong>The trap in (a):</strong> splitting the message into words, and looking each one up in a hash set. That is a good idea for single words, and even simpler. But a phrase with a space in it is never found.</p>
<p><strong>The trap in (b):</strong> taking the method from (a), because the problem has the same name. This time, no program: one of them is on the page, and the other one is a single line.</p>
</details>

### 18. No way out

The pages of a website link to each other. Put them into groups, so that within a group, you can get from each page to each other one. Then name the groups that you can never leave once you are in. (For a→b, b→c, c→a, c→d, d→e and e→d, the groups are a b c, and d e. You cannot leave d e.)

<details class="check">
<summary>A hint</summary>
<p>If a leads to b, and b leads back to a: what does that say about everything that either of them can reach?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong><a href="/algorithms/graph/strongly-connected-components/">Strongly connected components</a>.</strong> “From each to each other”, along links that go one way only, is the definition itself. Afterwards, look at each link. If it leads from one group into another one, the first group has a way out. All groups without such a link are traps.</p>
<p><strong>The trap:</strong> <a href="/data-structures/misc/union-find/">union-find</a>. It would put all five into one group, because it does not know that c→d cannot be used backwards.</p>
<p>The program below uses the short and slow way, a search from every page. For a few thousand pages, it is enough. For millions, take one of the two methods from the page.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def traps(links: str) -> tuple[list[str], list[str]]:
    leads_to = {page: set() for page in links if page.isalpha()}
    for a, b in links.split():
        leads_to[a].add(b)

    def reach(page: str) -> set[str]:
        seen, waiting = {page}, [page]
        while waiting:
            for there in leads_to[waiting.pop()] - seen:
                seen.add(there)
                waiting.append(there)
        return seen

    reached = {page: reach(page) for page in leads_to}
    groups, no_way_out = set(), set()
    for page, others in reached.items():
        group = {other for other in others if page in reached[other]}
        groups.add("".join(sorted(group)))
        if group == others:  # everything that can be reached leads back
            no_way_out.add("".join(sorted(group)))
    return sorted(groups), sorted(no_way_out)


if __name__ == "__main__":
    print(traps("ab bc ca cd de ed"))  # (['abc', 'de'], ['de'])
```

</details>

### 19. From the other end

You have two texts with a million letters each. Is there a passage of 30 letters in the first one that also occurs in the second one when you read that one from right to left? (With 3 letters instead of 30: for `xabcx` and `ycbay`, it is `abc`.)

<details class="check">
<summary>A hint</summary>
<p>First get rid of “from right to left”. Then ask: do you know what you are looking for?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong>Turn the second text round, and look for a common passage.</strong> Nobody knows which one it is, only that it has 30 letters. So put all passages of 30 letters from the first text into a hash set, and look up all those from the second one.</p>
<p>That is the idea of <a href="/algorithms/string-based/rabin-karp/">Rabin-Karp</a>. Do you also need its rolling numbers? Multiply: a million passages with 30 letters are 30 million letters, and with everything around them some 100 MB in Python. It ran in half a second. So here, plain pieces of text are enough. With passages of 10,000 letters, it would be 10 billion letters, and then you need the numbers.</p>
<p><strong>The trap:</strong> looking for palindromes. “Reads the same from the other end” is about one text, and here there are two.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
def common_from_behind(a: str, b: str, length: int) -> str | None:
    b = b[::-1]
    pieces = {a[i : i + length] for i in range(len(a) - length + 1)}
    for i in range(len(b) - length + 1):
        if b[i : i + length] in pieces:
            return b[i : i + length]
    return None


if __name__ == "__main__":
    print(common_from_behind("xabcx", "ycbay", 3))  # abc
```

</details>

### 20. Enough in as few days as possible

Money comes in and goes out, so the daily numbers are positive and negative. Find the shortest stretch of days with a total of at least `S`. (For 2, −1, 2 and `S` = 3, it is 3 days.) First say which method seems to fit, and test whether it really does.

<details class="check">
<summary>A hint</summary>
<p>Write down the total from the beginning up to each day. Now you are looking for two of these totals. If one day has a lower total than an earlier day, what is the earlier one still good for?</p>
</details>

<details class="check">
<summary>What is it, and why?</summary>
<p><strong><a href="/algorithms/lists/prefix-sums/">Prefix sums</a>, and the queue from <a href="/algorithms/lists/monotonic-stack/">Monotonic Stack</a>.</strong> This is the hardest one on this page, so take your time.</p>
<p>A stretch with at least S is an end whose total is at least S more than the total before its beginning. For each end, two sentences are true. <strong>First:</strong> if a beginning has worked once, it can go. A later end would only make the stretch longer. <strong>Second:</strong> if today's total is lower than or equal to the total of an earlier day, that earlier one is worthless as a beginning. Today is closer to every end that is still to come, and the gain from here is at least as large.</p>
<p>What is left is a queue whose totals rise. Take from the front as long as it works, and from the back as long as today is lower. Each day goes in once and comes out once.</p>
<p><strong>The trap:</strong> a <a href="/algorithms/lists/sliding-window/">sliding window</a>. It shrinks as soon as it has enough, and grows when it has too little. With negative numbers, that is wrong. Take 84, −37, 32, 40, 95 and S = 167. At the end, the window has 214. It drops the 84, has only 130 left, and stops. But without the −37 as well, it would be 167 again, and the last three days are enough.</p>
</details>

<details class="check" markdown="1">
<summary>A program</summary>

```python
from collections import deque


def fewest_days(money: list[int], enough: int) -> int | None:
    begins = deque([(0, 0)])  # (total before the first day of the stretch, day)
    total, best = 0, None
    for day, amount in enumerate(money, start=1):
        total += amount
        while begins and total - begins[0][0] >= enough:
            width = day - begins.popleft()[1]
            best = width if best is None else min(best, width)
        while begins and begins[-1][0] >= total:
            begins.pop()  # today is a better beginning than that one
        begins.append((total, day))
    return best


if __name__ == "__main__":
    print(fewest_days([2, -1, 2], 3), end=" ")
    print(fewest_days([84, -37, 32, 40, 95], 167))  # 3 3
```

</details>

## How did it go?

Do not count how many you have solved. Look at *where* you got stuck.

| You got stuck | Then go back to |
| --- | --- |
| because no method came to mind | [Choosing an Algorithm](/algorithms/choosing/), Step 3. Write the slow way first, and ask what it does twice. |
| because the first method that came to mind was wrong | "Change one sentence", on the page of the method that you *took* |
| because you took something clever, and something simple was enough | problems 4, 14 and 17, and Step 2 of [Choosing an Algorithm](/algorithms/choosing/) |
| when you had to say why it is right | "Building the idea" on the page of the method. Find the one sentence that everything rests on. |
| when the method was clear, but the program was not | "Build it by hand" on the page of the method |

## And now?

When you have solved a problem, ask yourself: **which single sentence would have to change, so that another method is the right one?** Take the necklaces. "The two have a million beads." "There are 10,000 necklaces, and you have to find all pairs that are the same." "One bead may be wrong." Each of these sentences leads to another page. Whoever can say to which one, and why, does not need a list of methods any more.

Then go on with the [field test for dynamic programming and greedy rules](/algorithms/greedy/field-test/), if you have not done it yet.
