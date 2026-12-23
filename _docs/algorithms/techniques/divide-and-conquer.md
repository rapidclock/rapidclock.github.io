---
title: Divide and Conquer
kind: technique
description: Cut a problem into halves, let each half answer for itself, and look only at what lies across the border. That is the plan behind merge sort and binary search, and behind every search that runs on a thousand computers at once. Learn what a half has to report, and why cutting alone makes nothing quicker.
level: Intermediate
time: 55 min
prereqs:
  - /data-structures/foundations/recursion/
  - /algorithms/searching/merge-sort/
next:
  - /algorithms/techniques/backtracking/
  - /data-structures/trees/segment-tree/
  - /algorithms/dynamic-programming/from-zero/
---

## The problem

A company has written down the price of a share for every second of the last thirty years. Somebody asks: what was **the largest rise**, from one moment to a later one? In other words, how much could you have earned with one purchase and one sale?

For a short list, one loop is enough. It remembers the lowest price so far, and compares each new price with it.

But there are 200 million prices, and they are stored on four computers. The first one has the oldest quarter, the second one the next, and so on. Each computer can find the best rise *in its own part* at once. The first one reports 5, the others 3, 4 and 2. So is the answer 5?

Perhaps not. The best moment to buy may be on the first computer, and the best moment to sell on the third. **No computer has ever seen both.** And to send all prices to one place takes longer than all the computing.

What should each computer report, so that nobody has to look at the prices again?

## Building the idea

### Step 1: Cut, and count the cases

Take eight prices, and cut them in the middle:

```text
7  2  5  4  |  9  6  8  3
```

Where can the best purchase and the best sale be? There are only three cases:

1. Both on the left. The left half can answer that alone: from 2 to 5, a rise of **3**.
2. Both on the right. The right half can answer that alone: from 6 to 8, a rise of **2**.
3. One on each side. That is the only case that nobody has looked at yet.

The first two are **the same question again**, for a row that is half as long. So somebody else takes care of them. You have to think about the third one only, and about nothing else.

### Step 2: Across the border, it is easier

Buy on the left, sell on the right. In the whole problem, there was an unpleasant condition: the sale must come *after* the purchase. What has become of it?

It is gone. **Everything on the left is earlier than everything on the right.** So you may take the lowest price on the left, wherever it is, and the highest one on the right, wherever that is. These are 2 and 9, and the rise is **7**.

That is the real gain from cutting. Not that the halves are smaller, but that the case across the border is *simpler* than the original question. Whenever you try this plan, look there first.

The answer is the largest of the three: 3, 2 and 7. So it is 7.

### Step 3: Let the halves report more than the answer

To join the two halves, we needed the lowest price on the left, and the highest one on the right. Do we have to go through all prices again for that?

No. The halves have seen every one of their prices. They only have to *say* it. So the report has three numbers instead of one:

| Report of | Lowest | Highest | Best rise |
| --- | --- | --- | --- |
| left half, `7 2 5 4` | 2 | 7 | 3 |
| right half, `9 6 8 3` | 3 | 9 | 2 |
| both together | 2 | 9 | the largest of 3, 2 and 9 − 2 = **7** |

The last line is a complete report again. So it can be joined with its neighbour in the same way, and so on up to the top.

> Ask yourself: **what does the level above need to know from me?** Put that into the report. Then check that you can also compute it for the new, larger part.

This one question solves most problems of this kind. And it is the answer for the four computers. Each one sends three numbers, not 50 million.

### Step 4: The stop

Halve until there is a single price. It is the lowest and the highest one, and its best rise is 0. That is all.

```text
report(prices):
    if there is only one price p:  return (p, p, 0)
    return join(report(left half), report(right half))
```

There is no line that says how to find the best rise in a long row. There does not have to be one.

### Step 5: What does it cost?

Draw the calls in rows. For eight prices, there are 4 joins at the bottom, then 2, then 1 at the top. That makes 7, and for `n` prices, it is `n − 1`. Each join takes a few steps. So the whole takes about `n` steps, just like the simple loop.

Then why not take the loop? For one computer and one question, **do take the loop.** It is shorter. The halves win when one of these is true:

- **Several workers.** The loop has to walk from the first price to the last one. The halves do not need each other, so they can be worked on at the same time.
- **Changes.** If one price is corrected, the loop begins from the start. But of all the reports, only those *above* that price are wrong. For a million prices, that is 20 of them. If you keep the reports, you have built a [segment tree](/data-structures/trees/segment-tree/).
- **There is no loop.** For many problems, nobody knows a simple loop. You will see one below.

### Step 6: Cutting alone makes nothing quicker

Suppose that somebody compares every price on the left with every price on the right. For `n` prices, that is `n²/4` pairs at the top alone, and with all rows together, it is as many pairs as there are: `n²/2`. **They have done the slow thing in a complicated order.**

So everything depends on the work at the border. Compare the rows:

| At the border | The rows of the drawing | Together | Example |
| --- | --- | --- | --- |
| a few steps | 1, 2, 4, 8 … joins | `n` | the largest rise |
| `n` steps | each row costs `n`, and there are `log n` rows | `n · log n` | [merge sort](/algorithms/searching/merge-sort/) |
| all pairs | the top row alone costs `n²/4` | `n²` | nothing is gained |
| a few steps, and **one half is thrown away** | one call for each row | `log n` | [binary search](/algorithms/searching/binary-search/) |

You do not have to learn this by heart. Draw the first three rows, write down what each of them costs, and add up.

### The recipe card

<div class="recipe" markdown="1">

| Recipe card | The largest rise |
| --- | --- |
| Cut | in the middle: earlier and later |
| Both on one side | the same question, for half as many prices |
| Across the border | highest on the right, minus lowest on the left |
| Report | lowest, highest, best rise |
| Stop | a single price: `(p, p, 0)` |
| Cost | `n − 1` joins with a few steps each |

</div>

## What people get wrong

- **“The answer is the better one of the two halves.”** That forgets the third case. It is the most common mistake, and with a lucky example, nobody notices.
- **“Halving makes it fast.”** Only if the work at the border is small. See Step 6.
- **“The halves have to be exactly equal.”** One more or less does no harm. But one and `n − 1` are not halves. That happens to [quicksort](/algorithms/searching/quicksort/) on a bad day.
- **“This is dynamic programming.”** Both ask smaller questions. But here, the two halves have nothing in common, so no question ever comes twice. If the same small question comes back again and again, write its answer down: that is [dynamic programming](/algorithms/dynamic-programming/from-zero/).
- **“I need the lowest price, so I go through the half once more.”** Then every row costs `n`, and the whole `n · log n`. Put it into the report.

## Try it yourself

{% include viz.html type="halves" %}

1. Step through the example. Before each join, say all three numbers of the new report.
2. Find a join where the answer comes from one of the halves, and not from across the border. You may have to change the numbers.
3. Change number 7 from 8 to 12. How many reports are joined again? Which ones, and why not the others?
4. Set all prices in falling order, such as `9, 8, 7, 6`. What is the best rise, and why is that right?
5. Choose the question “the best stretch”. Its report has four numbers. For each of them, say who needs it on the level above.

## In code

`join` is the whole idea. `one_loop` is the judge. The four parts are worked on separately, in Rust and Go really at the same time, and only their reports are joined. `Kept` stores all reports and repairs them after a change.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Report = tuple[int, int, int]  # the lowest price, the highest one, the best rise


def join(left: Report, right: Report) -> Report:
    """The report for two neighbouring parts. The left one is earlier."""
    lowest = min(left[0], right[0])
    highest = max(left[1], right[1])
    across = right[1] - left[0]  # buy in the left part, sell in the right one
    return lowest, highest, max(left[2], right[2], across)


def report(prices: list[int]) -> Report:
    if len(prices) == 1:  # the stop
        return prices[0], prices[0], 0
    middle = len(prices) // 2
    return join(report(prices[:middle]), report(prices[middle:]))


def one_loop(prices: list[int]) -> int:
    """The same answer, if one computer sees all prices in their order."""
    lowest, best = prices[0], 0
    for price in prices:
        lowest = min(lowest, price)
        best = max(best, price - lowest)
    return best


def random_prices(count: int) -> list[int]:
    x, out = 1, []
    for _ in range(count):
        x = x * 48271 % 2147483647
        out.append(x % 100000)
    return out


class Kept:
    """Keeps every report, so that a change is quick. For 2, 4, 8 ... prices."""

    def __init__(self, prices: list[int]) -> None:
        self.size = len(prices)
        self.reports = [(p, p, 0) for p in prices] * 2  # the prices, from `size`
        for i in range(self.size - 1, 0, -1):
            self.join_again(i)

    def join_again(self, i: int) -> None:
        self.reports[i] = join(self.reports[2 * i], self.reports[2 * i + 1])

    def change(self, day: int, price: int) -> int:
        """Returns how many reports had to be joined again."""
        i, joined = self.size + day, 0
        self.reports[i] = (price, price, 0)
        while i > 1:
            i //= 2
            self.join_again(i)
            joined += 1
        return joined


if __name__ == "__main__":
    prices = [7, 2, 5, 4, 9, 6, 8, 3]
    print("left half: ", *report(prices[:4]))
    print("right half:", *report(prices[4:]))
    print("both:      ", *report(prices))

    many = random_prices(4096)
    parts = [report(many[i : i + 1024]) for i in range(0, 4096, 1024)]
    first, *others = parts
    for part in others:
        first = join(first, part)
    print("four computers:", *first)
    print("one loop:      ", one_loop(many))

    kept = Kept(prices)
    joins = kept.change(6, 12)
    print(f"change day 7 from 8 to 12: {joins} joins, best rise {kept.reports[1][2]}")
    print("with 4096 prices:", Kept(many).change(1000, 0), "joins")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Clone, Copy)]
struct Report {
    lowest: i64,
    highest: i64,
    best: i64,
}

fn single(price: i64) -> Report {
    Report {
        lowest: price,
        highest: price,
        best: 0,
    }
}

/// The report for two neighbouring parts. The left one is earlier.
fn join(left: Report, right: Report) -> Report {
    let across = right.highest - left.lowest; // buy on the left, sell on the right
    Report {
        lowest: left.lowest.min(right.lowest),
        highest: left.highest.max(right.highest),
        best: left.best.max(right.best).max(across),
    }
}

fn report(prices: &[i64]) -> Report {
    if prices.len() == 1 {
        return single(prices[0]); // the stop
    }
    let (left, right) = prices.split_at(prices.len() / 2);
    join(report(left), report(right))
}

/// The same answer, if one computer sees all prices in their order.
fn one_loop(prices: &[i64]) -> i64 {
    let (mut lowest, mut best) = (prices[0], 0);
    for &price in prices {
        lowest = lowest.min(price);
        best = best.max(price - lowest);
    }
    best
}

fn random_prices(count: usize) -> Vec<i64> {
    let mut x = 1;
    let mut next = || {
        x = x * 48271 % 2147483647;
        x % 100000
    };
    (0..count).map(|_| next()).collect()
}

/// Keeps every report, so that a change is quick. For 2, 4, 8 ... prices.
struct Kept {
    size: usize,
    reports: Vec<Report>, // the prices begin at `size`
}

impl Kept {
    fn new(prices: &[i64]) -> Kept {
        let singles: Vec<Report> = prices.iter().map(|&p| single(p)).collect();
        let mut kept = Kept {
            size: prices.len(),
            reports: singles.repeat(2),
        };
        for i in (1..kept.size).rev() {
            kept.join_again(i);
        }
        kept
    }

    fn join_again(&mut self, i: usize) {
        self.reports[i] = join(self.reports[2 * i], self.reports[2 * i + 1]);
    }

    /// Returns how many reports had to be joined again.
    fn change(&mut self, day: usize, price: i64) -> usize {
        let (mut i, mut joined) = (self.size + day, 0);
        self.reports[i] = single(price);
        while i > 1 {
            i /= 2;
            self.join_again(i);
            joined += 1;
        }
        joined
    }
}

fn show(name: &str, r: Report) {
    println!("{name} {} {} {}", r.lowest, r.highest, r.best);
}

fn main() {
    let prices = [7, 2, 5, 4, 9, 6, 8, 3];
    show("left half: ", report(&prices[..4]));
    show("right half:", report(&prices[4..]));
    show("both:      ", report(&prices));

    let many = random_prices(4096);
    // four threads take the place of four computers
    let parts: Vec<Report> = std::thread::scope(|s| {
        let threads: Vec<_> = many
            .chunks(1024)
            .map(|part| s.spawn(move || report(part)))
            .collect();
        threads.into_iter().map(|t| t.join().unwrap()).collect()
    });
    show("four computers:", parts.into_iter().reduce(join).unwrap());
    println!("one loop:       {}", one_loop(&many));

    let mut kept = Kept::new(&prices);
    let joins = kept.change(6, 12);
    println!(
        "change day 7 from 8 to 12: {joins} joins, best rise {}",
        kept.reports[1].best
    );
    println!(
        "with 4096 prices: {} joins",
        Kept::new(&many).change(1000, 0)
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"sync"
)

type Report struct{ lowest, highest, best int }

// join makes the report for two neighbouring parts. The left one is earlier.
func join(left, right Report) Report {
	across := right.highest - left.lowest // buy on the left, sell on the right
	return Report{
		min(left.lowest, right.lowest),
		max(left.highest, right.highest),
		max(left.best, right.best, across),
	}
}

func report(prices []int) Report {
	if len(prices) == 1 { // the stop
		return Report{prices[0], prices[0], 0}
	}
	middle := len(prices) / 2
	return join(report(prices[:middle]), report(prices[middle:]))
}

// oneLoop gives the same answer, if one computer sees all prices in their order.
func oneLoop(prices []int) int {
	lowest, best := prices[0], 0
	for _, price := range prices {
		lowest = min(lowest, price)
		best = max(best, price-lowest)
	}
	return best
}

func randomPrices(count int) []int {
	x, out := 1, []int{}
	for range count {
		x = x * 48271 % 2147483647
		out = append(out, x%100000)
	}
	return out
}

// Kept keeps every report, so that a change is quick. For 2, 4, 8 ... prices.
type Kept struct {
	size    int
	reports []Report // the prices begin at size
}

func newKept(prices []int) *Kept {
	kept := &Kept{len(prices), make([]Report, 2*len(prices))}
	for i, price := range prices {
		kept.reports[kept.size+i] = Report{price, price, 0}
	}
	for i := kept.size - 1; i > 0; i-- {
		kept.joinAgain(i)
	}
	return kept
}

func (k *Kept) joinAgain(i int) { k.reports[i] = join(k.reports[2*i], k.reports[2*i+1]) }

// change returns how many reports had to be joined again.
func (k *Kept) change(day, price int) int {
	i, joined := k.size+day, 0
	k.reports[i] = Report{price, price, 0}
	for i > 1 {
		i /= 2
		k.joinAgain(i)
		joined++
	}
	return joined
}

func show(name string, r Report) { fmt.Println(name, r.lowest, r.highest, r.best) }

func main() {
	prices := []int{7, 2, 5, 4, 9, 6, 8, 3}
	show("left half: ", report(prices[:4]))
	show("right half:", report(prices[4:]))
	show("both:      ", report(prices))

	many := randomPrices(4096)
	parts := make([]Report, 4)
	var wait sync.WaitGroup // four goroutines take the place of four computers
	for i := range parts {
		wait.Add(1)
		go func() {
			defer wait.Done()
			parts[i] = report(many[i*1024 : (i+1)*1024])
		}()
	}
	wait.Wait()
	all := parts[0]
	for _, part := range parts[1:] {
		all = join(all, part)
	}
	show("four computers:", all)
	fmt.Println("one loop:      ", oneLoop(many))

	kept := newKept(prices)
	joins := kept.change(6, 12)
	fmt.Println("change day 7 from 8 to 12:", joins, "joins, best rise", kept.reports[1].best)
	fmt.Println("with 4096 prices:", newKept(many).change(1000, 0), "joins")
}
```

</div>
</div>

```text
left half:  2 7 3
right half: 3 9 2
both:       2 9 7
four computers: 14 99957 99943
one loop:       99943
change day 7 from 8 to 12: 3 joins, best rise 10
with 4096 prices: 12 joins
```

Look at the line with the four computers. Each of them has worked through 1,024 prices, and then three joins were enough.

## Put it to work

### The two trees that stand closest

A park has 100,000 trees, and for each one, you know the place on the map. Two of them stand closer to each other than all others. Which distance is it? All pairs would be 5 billion.

If the trees stood in a line, sorting would be enough, because the closest ones would be [neighbours](/algorithms/searching/sorting-as-a-tool/). On a map, it is not. Two trees next to each other in the list may be far apart, one in the north, and one in the south.

So cut the park in two, with a line from north to south, and half of the trees on each side. Take these eight:

```text
(1,1) (2,7) (4,3) (5,9)  |  (6,4) (8,8) (9,2) (11,6)
```

Each half finds its own closest pair. Let us measure with the square of the distance, because that saves the square root. The left half reports 13, for example from (1,1) to (4,3), since 3² + 2² = 13. The right half reports 13 as well.

Now the third case, across the border. All pairs of one tree on the left and one on the right would be too many. But we know something now: we are only interested in pairs that are **closer than 13**. So a tree that is further away from the border than that cannot be part of such a pair. Only the trees in a narrow strip along the border are left.

And within the strip, sort them from south to north. Then a tree has to be compared only with the next few, because all others are too far up. How many can there be? On each side of the border, no two trees are closer to each other than 13. So they cannot stand close together, and in a small box, there is room for a handful only. That is the reason why this is fast, and it uses what the two halves have reported.

The report is therefore: the smallest distance, and the trees sorted from south to north. In the example, (4,3) and (6,4) win with 2² + 1² = 5.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
Point = tuple[int, int]


def apart(a: Point, b: Point) -> int:
    """The distance, times itself. That saves the square root."""
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2


looks = 0


def closest(points: list[Point]) -> tuple[int, list[Point]]:
    """For points sorted by x: the smallest distance, and the points by y."""
    global looks
    if len(points) == 1:
        return 10**18, points  # there is no pair here
    middle = len(points) // 2
    border = points[middle][0]
    best_left, left = closest(points[:middle])
    best_right, right = closest(points[middle:])
    best = min(best_left, best_right)

    by_y = sorted(left + right, key=lambda p: p[1])  # two sorted pieces: quick
    near = [p for p in by_y if (p[0] - border) ** 2 < best]
    for i, a in enumerate(near):
        for b in near[i + 1 :]:
            if (b[1] - a[1]) ** 2 >= best:
                break  # this one is too high, and so are all after it
            looks += 1
            best = min(best, apart(a, b))
    return best, by_y


def all_pairs(points: list[Point]) -> int:
    return min(apart(a, b) for i, a in enumerate(points) for b in points[:i])


if __name__ == "__main__":
    trees = [(1, 1), (2, 7), (4, 3), (5, 9), (6, 4), (8, 8), (9, 2), (11, 6)]
    best, _ = closest(sorted(trees))
    print("8 trees:", best, "and with all pairs:", all_pairs(trees))

    x, park = 1, []
    for _ in range(1000):
        x = x * 48271 % 2147483647
        park.append((x % 10007, x // 10007 % 10007))
    looks = 0
    best, _ = closest(sorted(park))
    print("1000 trees:", best, "and with all pairs:", all_pairs(park))
    print("pairs that were measured:", looks, "instead of", 1000 * 999 // 2)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Point = (i64, i64);

/// The distance, times itself. That saves the square root.
fn apart(a: Point, b: Point) -> i64 {
    (a.0 - b.0).pow(2) + (a.1 - b.1).pow(2)
}

/// For points sorted by x: the smallest distance, and the points sorted by y.
fn closest(points: &[Point], looks: &mut usize) -> (i64, Vec<Point>) {
    if points.len() == 1 {
        return (i64::MAX, points.to_vec()); // there is no pair here
    }
    let middle = points.len() / 2;
    let border = points[middle].0;
    let (best_left, left) = closest(&points[..middle], looks);
    let (best_right, right) = closest(&points[middle..], looks);
    let mut best = best_left.min(best_right);

    let mut by_y = [left, right].concat();
    by_y.sort_by_key(|p| p.1); // two sorted pieces: quick
    let near: Vec<Point> = by_y
        .iter()
        .copied()
        .filter(|p| (p.0 - border).pow(2) < best)
        .collect();
    for (i, a) in near.iter().enumerate() {
        for b in &near[i + 1..] {
            if (b.1 - a.1).pow(2) >= best {
                break; // this one is too high, and so are all after it
            }
            *looks += 1;
            best = best.min(apart(*a, *b));
        }
    }
    (best, by_y)
}

fn all_pairs(points: &[Point]) -> i64 {
    let mut best = i64::MAX;
    for (i, a) in points.iter().enumerate() {
        for b in &points[..i] {
            best = best.min(apart(*a, *b));
        }
    }
    best
}

fn main() {
    let mut trees = vec![
        (1, 1),
        (2, 7),
        (4, 3),
        (5, 9),
        (6, 4),
        (8, 8),
        (9, 2),
        (11, 6),
    ];
    trees.sort();
    let (best, _) = closest(&trees, &mut 0);
    println!("8 trees: {best} and with all pairs: {}", all_pairs(&trees));

    let (mut x, mut park) = (1i64, Vec::new());
    for _ in 0..1000 {
        x = x * 48271 % 2147483647;
        park.push((x % 10007, x / 10007 % 10007));
    }
    park.sort();
    let mut looks = 0;
    let (best, _) = closest(&park, &mut looks);
    println!(
        "1000 trees: {best} and with all pairs: {}",
        all_pairs(&park)
    );
    println!(
        "pairs that were measured: {looks} instead of {}",
        1000 * 999 / 2
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"cmp"
	"fmt"
	"math"
	"slices"
)

type Point struct{ x, y int }

// apart is the distance, times itself. That saves the square root.
func apart(a, b Point) int { return (a.x-b.x)*(a.x-b.x) + (a.y-b.y)*(a.y-b.y) }

func byX(a, b Point) int { return cmp.Or(cmp.Compare(a.x, b.x), cmp.Compare(a.y, b.y)) }
func byY(a, b Point) int { return cmp.Compare(a.y, b.y) }

var looks = 0

// closest is for points sorted by x: the smallest distance, and the points by y.
func closest(points []Point) (int, []Point) {
	if len(points) == 1 {
		return math.MaxInt, points // there is no pair here
	}
	middle := len(points) / 2
	border := points[middle].x
	bestLeft, left := closest(points[:middle])
	bestRight, right := closest(points[middle:])
	best := min(bestLeft, bestRight)

	sorted := slices.Concat(left, right)
	slices.SortStableFunc(sorted, byY) // two sorted pieces: quick
	near := []Point{}
	for _, p := range sorted {
		if (p.x-border)*(p.x-border) < best {
			near = append(near, p)
		}
	}
	for i, a := range near {
		for _, b := range near[i+1:] {
			if (b.y-a.y)*(b.y-a.y) >= best {
				break // this one is too high, and so are all after it
			}
			looks++
			best = min(best, apart(a, b))
		}
	}
	return best, sorted
}

func allPairs(points []Point) int {
	best := math.MaxInt
	for i, a := range points {
		for _, b := range points[:i] {
			best = min(best, apart(a, b))
		}
	}
	return best
}

func main() {
	trees := []Point{
		{1, 1}, {2, 7}, {4, 3}, {5, 9}, {6, 4}, {8, 8}, {9, 2}, {11, 6},
	}
	slices.SortFunc(trees, byX)
	best, _ := closest(trees)
	fmt.Println("8 trees:", best, "and with all pairs:", allPairs(trees))

	x, park := 1, []Point{}
	for range 1000 {
		x = x * 48271 % 2147483647
		park = append(park, Point{x % 10007, x / 10007 % 10007})
	}
	slices.SortFunc(park, byX)
	looks = 0
	best, _ = closest(park)
	fmt.Println("1000 trees:", best, "and with all pairs:", allPairs(park))
	fmt.Println("pairs that were measured:", looks, "instead of", 1000*999/2)
}
```

</div>
</div>

```text
8 trees: 5 and with all pairs: 5
1000 trees: 82 and with all pairs: 82
pairs that were measured: 1119 instead of 499500
```

Half a million pairs, and about a thousand of them were measured.

### Ask once, use it twice

What are the last three digits of 3¹²³⁴? You could multiply 1,234 times. But `3¹²³⁴` is `3⁶¹⁷ · 3⁶¹⁷`. Both halves are **the same** question. So ask it once, and multiply the answer by itself. (If the exponent is odd, one more factor 3 is needed.)

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
calls = 0


def power(base: int, n: int, m: int) -> int:
    """The last digits of base to the power of n: the remainder by m."""
    global calls
    calls += 1
    if n == 0:
        return 1
    half = power(base, n // 2, m)  # asked once, used twice
    whole = half * half % m
    return whole * base % m if n % 2 == 1 else whole


def asked_twice(base: int, n: int, m: int) -> int:
    global calls
    calls += 1
    if n == 0:
        return 1
    both = asked_twice(base, n // 2, m) * asked_twice(base, n // 2, m) % m
    return both * base % m if n % 2 == 1 else both


if __name__ == "__main__":
    end = power(3, 1234, 1000)
    print(f"3 to the power of 1234 ends with {end} ({calls} calls)")
    calls = 0
    end = asked_twice(3, 1234, 1000)
    print(f"asked twice: {end} ({calls} calls)")
    calls = 0
    end = power(3, 1_234_567_890, 1000)
    print(f"to the power of 1234567890: {end} ({calls} calls)")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The last digits of base to the power of n: the remainder by m.
fn power(base: u64, n: u64, m: u64, calls: &mut u32) -> u64 {
    *calls += 1;
    if n == 0 {
        return 1;
    }
    let half = power(base, n / 2, m, calls); // asked once, used twice
    let whole = half * half % m;
    if n % 2 == 1 {
        whole * base % m
    } else {
        whole
    }
}

fn asked_twice(base: u64, n: u64, m: u64, calls: &mut u32) -> u64 {
    *calls += 1;
    if n == 0 {
        return 1;
    }
    let both = asked_twice(base, n / 2, m, calls) * asked_twice(base, n / 2, m, calls) % m;
    if n % 2 == 1 {
        both * base % m
    } else {
        both
    }
}

fn main() {
    let mut calls = 0;
    let end = power(3, 1234, 1000, &mut calls);
    println!("3 to the power of 1234 ends with {end} ({calls} calls)");
    calls = 0;
    let end = asked_twice(3, 1234, 1000, &mut calls);
    println!("asked twice: {end} ({calls} calls)");
    calls = 0;
    let end = power(3, 1_234_567_890, 1000, &mut calls);
    println!("to the power of 1234567890: {end} ({calls} calls)");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

var calls = 0

// power gives the last digits of base to the power of n: the remainder by m.
func power(base, n, m int) int {
	calls++
	if n == 0 {
		return 1
	}
	half := power(base, n/2, m) // asked once, used twice
	whole := half * half % m
	if n%2 == 1 {
		return whole * base % m
	}
	return whole
}

func askedTwice(base, n, m int) int {
	calls++
	if n == 0 {
		return 1
	}
	both := askedTwice(base, n/2, m) * askedTwice(base, n/2, m) % m
	if n%2 == 1 {
		return both * base % m
	}
	return both
}

func main() {
	end := power(3, 1234, 1000)
	fmt.Printf("3 to the power of 1234 ends with %d (%d calls)\n", end, calls)
	calls = 0
	end = askedTwice(3, 1234, 1000)
	fmt.Printf("asked twice: %d (%d calls)\n", end, calls)
	calls = 0
	end = power(3, 1_234_567_890, 1000)
	fmt.Printf("to the power of 1234567890: %d (%d calls)\n", end, calls)
}
```

</div>
</div>

```text
3 to the power of 1234 ends with 569 (12 calls)
asked twice: 569 (4095 calls)
to the power of 1234567890: 449 (32 calls)
```

The two functions differ in a single line, and both of them halve. The first one makes one call per row, 12 in total. The second one makes 1, 2, 4, 8 … calls, and in the end more than if you had simply multiplied. So it is not the halving that saves the work. It is the call that is *not* made.

## How to recognise it

| You read | What it means |
| --- | --- |
| “spread over several computers”, “use all processors” | Halves that do not need each other, and a small report. |
| “one value changes, and then the same question again” | Keep the reports: [Segment Tree](/data-structures/trees/segment-tree/). |
| “the best pair”, “the best stretch” | Left, right, or across the border. |
| “too large for the memory” | Work on pieces, and join them, as in [Merge Sort](/algorithms/searching/merge-sort/). |
| something is doubled, or multiplied by itself | Ask for the half once. |

**Change one sentence.** “What was the largest rise in this list?” One loop, and nothing else. “The list is spread over four computers.” Now you need the reports. “What was the largest rise *within ten days*?” Now even the report changes, because the lowest price of the half may be too long ago. That one is a [window](/algorithms/lists/monotonic-stack/).

**The question that decides.** Can I join the reports of two halves without looking at the halves again? If you can, you have won. If not: what is missing in the report?

**You have met this before.** Merge sort cuts without thinking, and works when it joins. Quicksort works when it cuts, and has nothing to join. Binary search cuts, and throws one half away. It is one plan, with the work in three different places.

## Check yourself

<details class="check">
<summary>Why may you take the lowest price on the left without checking that it comes before the highest one on the right?</summary>
<p>Because everything on the left is earlier than everything on the right. The cut has done that for you.</p>
</details>

<details class="check">
<summary>Two computers each report the average of their numbers. Can you compute the average of all? What is missing?</summary>
<p>Only if both have the same number of numbers. Otherwise, the reports are too small. With the <strong>sum</strong> and the <strong>count</strong>, it works, and both can be added up. The average is computed at the very end.</p>
</details>

<details class="check">
<summary>And the median, the one in the middle?</summary>
<p>There is no small report for it. The medians of the two halves do not tell you the median of both. You would have to send all numbers, sorted. Some questions cannot be answered with small reports, and it is good to notice that early.</p>
</details>

<details class="check">
<summary>A colleague cuts a list into halves, and at the border, compares each item on the left with each one on the right. How much quicker is that than two plain loops?</summary>
<p>Not at all. Every pair is still compared exactly once, on some level. That is <code>n²/2</code>, with a lot of calls on top.</p>
</details>

<details class="check">
<summary>Fibonacci asks for two smaller questions as well: <code>f(n − 1)</code> and <code>f(n − 2)</code>. Why is it no example for this page?</summary>
<p>They are not halves, but nearly as large as the question itself. And they have most of their work in common. That is why the same questions come back again and again, and why the answer is to write them down: dynamic programming.</p>
</details>

## Practice

The expected results are in brackets. Begin each time with the report: what does the level above need to know?

1. **Smallest and largest.** Find both at the same time, and count the comparisons. (For 5, 1, 8, 3, 9, 2, 7, 4: 1 and 9, with 10 comparisons. Two separate loops need 14)
2. **In order?** Is a list sorted? Each half may report three things. (5, 7, 7, 9: yes. 5, 7, 7, 9, 8: no)
3. **Sunny days.** `#` is a sunny day, and `.` is not. How long is the longest row of sunny days? Use halves, and no loop. (`##.###.#`: 3, and `..####..`: 4)
4. **More than half.** Has somebody got more than half of all votes, and who? Use this: whoever has more than half of all votes also has more than half of them in at least one of the two parts. (`abaacaba`: a. `abcabc`: nobody)
5. **The best stretch.** Which stretch of neighbours has the largest sum? Some numbers are negative. (3, −5, 4, 6, −2, 5, −9, 2: the sum is 13)
6. **Large numbers.** At school, multiplying two numbers with 64 digits takes 64 · 64 small multiplications. Cut both numbers into halves, `a = a₁ · 100 + a₀` and `b = b₁ · 100 + b₀`. That needs four products of halves. Find a way with **three**. (1234 · 5678 = 7006652. For 64 digits: 1,353 small multiplications instead of 4,096)

<details class="check">
<summary>Hints</summary>
<ol>
<li>Each half reports both. Then two comparisons are enough at the border. Stop at two values: they need one.</li>
<li>When are two sorted halves sorted together? Only one place has to be checked.</li>
<li>Across the border, a row consists of the end of the left half and the beginning of the right half. And if a half is sunny all over, its row goes on into the next one.</li>
<li>So there are only two people that you have to count: the winners of the two halves.</li>
<li>Like the sunny days, only with sums. The best beginning of both parts together is either that of the left part, or the whole left part and the best beginning of the right one.</li>
<li>You need a₁b₁, a₀b₀, and the <em>sum</em> a₁b₀ + a₀b₁, but not its two parts. What do you get for (a₁ + a₀) · (b₁ + b₀)?</li>
</ol>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

```python
# 1. The smallest and the largest one, with few comparisons
compared = 0


def both_ends(values: list[int]) -> tuple[int, int]:
    global compared
    if len(values) == 1:
        return values[0], values[0]
    if len(values) == 2:
        compared += 1
        a, b = values
        return (a, b) if a < b else (b, a)
    middle = len(values) // 2
    low1, high1 = both_ends(values[:middle])
    low2, high2 = both_ends(values[middle:])
    compared += 2
    return (low1 if low1 < low2 else low2), (high1 if high1 > high2 else high2)


# 2. Is it sorted? The report: the first one, the last one, and yes or no
def in_order(values: list[int]) -> tuple[int, int, bool]:
    if len(values) == 1:
        return values[0], values[0], True
    middle = len(values) // 2
    first, a, left = in_order(values[:middle])
    b, last, right = in_order(values[middle:])
    return first, last, left and right and a <= b


# 3. The longest row of sunny days. The report: the number of days, the sunny
#    ones at the beginning, those at the end, and the longest row
def sunny(days: str) -> tuple[int, int, int, int]:
    if len(days) == 1:
        one = int(days == "#")
        return 1, one, one, one
    middle = len(days) // 2
    n1, front1, back1, best1 = sunny(days[:middle])
    n2, front2, back2, best2 = sunny(days[middle:])
    front = n1 + front2 if front1 == n1 else front1
    back = n2 + back1 if back2 == n2 else back2
    return n1 + n2, front, back, max(best1, best2, back1 + front2)


# 4. More than half of the votes
def winner(votes: str) -> str | None:
    if len(votes) == 1:
        return votes
    middle = len(votes) // 2
    for name in (winner(votes[:middle]), winner(votes[middle:])):
        if name and 2 * votes.count(name) > len(votes):
            return name
    return None


# 5. The best stretch. The report: the sum of everything, the best stretch at
#    the beginning, the best one at the end, and the best one anywhere
def stretch(days: list[int]) -> tuple[int, int, int, int]:
    if len(days) == 1:
        return days[0], days[0], days[0], days[0]
    middle = len(days) // 2
    sum1, front1, back1, best1 = stretch(days[:middle])
    sum2, front2, back2, best2 = stretch(days[middle:])
    front = max(front1, sum1 + front2)
    back = max(back2, sum2 + back1)
    return sum1 + sum2, front, back, max(best1, best2, back1 + front2)


# 6. Large numbers
small = 0


def times(a: int, b: int) -> int:
    global small
    if a < 10 or b < 10:
        small += 1
        return a * b
    half = max(len(str(a)), len(str(b))) // 2
    cut = 10**half
    a1, a0 = divmod(a, cut)  # 1234 is 12 * 100 + 34
    b1, b0 = divmod(b, cut)
    high, low = times(a1, b1), times(a0, b0)
    mixed = times(a1 + a0, b1 + b0) - high - low
    return high * cut * cut + mixed * cut + low


if __name__ == "__main__":
    print(1, *both_ends([5, 1, 8, 3, 9, 2, 7, 4]), f"({compared} comparisons)")
    print(2, "yes" if in_order([5, 7, 7, 9])[2] else "no", end=", ")
    print("yes" if in_order([5, 7, 7, 9, 8])[2] else "no")
    print(3, sunny("##.###.#")[3], "and", sunny("..####..")[3])
    print(4, winner("abaacaba"), "and", winner("abcabc"))
    print(5, stretch([3, -5, 4, 6, -2, 5, -9, 2])[3])
    print(6, times(1234, 5678), 1234 * 5678 == times(1234, 5678))
    small = 0
    long = int("7" * 64)
    print("  64 digits:", times(long, long) == long * long, end=", ")
    print(small, "small ones instead of", 64 * 64)
```

The last one is called Karatsuba's method. It has three calls with half the digits instead of four, and this is no small saving, since it happens again on every row. Python uses it for its own large numbers.

</details>
