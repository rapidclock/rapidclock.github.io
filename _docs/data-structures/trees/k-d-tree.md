---
title: K-D Tree
description: Find the nearest point without measuring them all. A search tree for places, which splits by left and right, then by up and down. Learn why it is allowed to skip whole regions, and why that stops working with many dimensions.
level: Intermediate
time: 40 min
prereqs:
  - /data-structures/trees/binary-search-tree/
next:
  - /data-structures/graphs/
  - /algorithms/graph/dijkstra/
---

## The problem

Someone taps on a map and asks: where is the nearest pharmacy? There are 20,000 in the database.

You can measure the distance to each and keep the smallest. In Python, 20,000 distances take about 3 milliseconds. For one tap, that is fine. With a thousand taps per second, it is 3 seconds of work in every second. And nearly all of it is wasted. A pharmacy 300 kilometres away was never going to be the answer.

With a single number, we would know what to do. "Which price is nearest to 40?" is a question for a sorted list or a [search tree](/data-structures/trees/binary-search-tree/): halve, halve again, and look at the two neighbours.

But a place has **two** numbers. Sort by east and west, and the neighbour in the list may be 500 kilometres further north. Sort by north and south, and it is the same the other way round. **No single order keeps together what is close together.**

## Building the idea

### Step 1: Take turns

If one order is not enough, use both, one after the other.

Take the point in the middle by *x*. It splits the map into a left and a right half. In each half, take the point in the middle by *y*. It splits that half into a lower and an upper part. In each quarter, go by *x* again, and so on.

These are the eleven points of the visual below:

```text
   split by x                     50,20
                         /                   \
   split by y       15,55                     90,60
                   /      \                  /      \
   split by x   30,40     40,65          80,30       70,70
                 /         /              /           /
             20,15     10,80          65,45       60,90
```

Everything on the left of `50,20` has an x below 50. Below `15,55`, everything on the left has a y below 55. **A node is a point and a line at the same time**, and each subtree is a rectangle on the map.

The name comes from *k-dimensional*. With three coordinates you take turns between three.

Since the middle is taken each time, the tree is balanced: 20,000 points in 15 levels.

### Step 2: Go to where you would be

We look for the point closest to (95, 5). First, go down as in any search tree. 95 is more than 50, so right. 5 is less than 60, so left. We are at `80,30`.

Measure every point you pass, and keep the best. (50, 20) is 47 away, (90, 60) is 55, and (80, 30) is 29. So 29 is the best so far.

Can we stop now? No. We are in the right rectangle, but the nearest point may lie **just behind a line**, in the next one.

### Step 3: May I skip the other side?

Now go back up. At each line that we passed, there is another side that we have not seen. For each, ask one question:

> How far is it to the line?

Every point behind the line is at least that far away. If that is **more** than our best distance, nothing behind it can be better. Skip the whole side, with everything in it, unseen.

We are at `80,30`. Its line, at x = 80, is only 15 away. That is less than 29. So something behind it could be better, and we have to look. There is `65,45`, 50 away. No improvement.

One up, at `90,60`, the line is at y = 60. We are at y = 5, so it is 55 away. That is more than 29. Skip. At the top, at `50,20`, the line is at x = 50, and 45 away. Skip. That was half of the map, for one subtraction.

4 of 11 points were measured. Think of a **circle** around our place, with the best distance as its radius. Where a line cuts the circle, we have to look behind it. All other lines can be ignored. And with each better point, the circle shrinks.

### Step 4: Why the near side comes first

The skipping only works if the circle is small **early**. That is why we go down on our own side first. If we started on the far side, we would carry a large circle around for a long time, and could skip almost nothing.

### Step 5: Points in a rectangle

"Everything on this part of the map" is even simpler. At each line, ask: does the rectangle reach to the left of it? To the right? Go only where it does.

### Step 6: Where it stops working

With two coordinates and 10,000 points, about 19 points are measured. What if each point has more coordinates?

```text
2 axes: 19 of 10000 points measured
4 axes: 62 of 10000 points measured
8 axes: 850 of 10000 points measured
16 axes: 9843 of 10000 points measured
```

With 16 coordinates, practically all points are measured. The tree is of no use any more, and the simple loop would be faster.

Why? The skipping works if the line is further away than the best point. The line concerns **one** coordinate. The distance to a point adds up the differences of **all** of them. With 16 coordinates, even the nearest point is quite far away, because it is a little off in every one of them. The distance to a line stays small. So nearly every line cuts the circle.

This is called the *curse of dimensionality*. It is why searching among text or image vectors, which have hundreds of numbers each, is done in other ways, and mostly only approximately.

## What people get wrong

- **"Go down to the leaf, and there is the nearest point."** It is only a good first guess. The nearest may be behind the closest line.
- **"The nearest is always near in the tree."** Two neighbours on the map can be in two different halves from the root on.
- **"Insert new points as in a search tree."** You can, but the tree gets lopsided, and rotations are not possible. They would put a node on another level, where it would have to split by another coordinate. Usually one builds a new tree now and then.
- **"Latitude and longitude can be used just like that."** One degree of longitude is 111 km at the equator and 56 km in Oslo. Use metres in a flat map projection, or three coordinates on the globe.
- **"It works for any data with numbers."** Up to about ten columns. And if one column is in metres and another in years, "near" has no meaning until you decide how to compare them.

## Try it yourself

The dashed circle is the best distance so far.

{% include viz.html type="kd-tree" %}

1. Enter 95, 5 and press **Find nearest**. Compare it with Steps 2 and 3.
2. Try 55, 52. The point is in the middle of everything. How many points are measured now?
3. Find a place where the first leaf is *not* the answer.
4. Enter exactly the place of a point, such as 40, 65. What does the circle look like after it has been found?

## Operations and their cost

For evenly spread points in two or three dimensions:

| Operation | Typical | Worst | Why |
| --- | --- | --- | --- |
| Build | `O(n log² n)` | The same | Sort on each level. With a smarter way to find the middle, `O(n log n)`. |
| Nearest point | `O(log n)` | `O(n)` | One way down, and a few detours. |
| `k` nearest | `O(k log n)` | `O(n)` | The circle reaches to the k-th best. |
| Points in a rectangle, `m` found | `O(√n + m)` | `O(n)` | Along the edge of the rectangle, many nodes are only partly inside. |
| Insert | `O(log n)` | `O(n)` | It gets lopsided. |

## Build it by hand

A point is a list of numbers. The code does not care how many there are.

### Build 1: Take the middle, and take turns

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

import math

Point = tuple[int, ...]  # any number of coordinates


class Node:
    def __init__(self, point: Point, axis: int, less: Node | None, more: Node | None) -> None:
        self.point, self.axis = point, axis  # 0 splits by x, 1 by y, and so on
        self.less, self.more = less, more


def build(points: list[Point], axis: int = 0) -> Node | None:
    if not points:
        return None
    points = sorted(points, key=lambda p: p[axis])
    half = len(points) // 2
    after = (axis + 1) % len(points[0])
    return Node(points[half], axis, build(points[:half], after), build(points[half + 1 :], after))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Point = Vec<i64>;

struct Node {
    point: Point,
    axis: usize, // 0 splits by x, 1 by y, and so on
    less: Tree,
    more: Tree,
}

type Tree = Option<Box<Node>>;

fn build(points: &mut [Point], axis: usize) -> Tree {
    if points.is_empty() {
        return None;
    }
    points.sort_by_key(|p| p[axis]);
    let (less, rest) = points.split_at_mut(points.len() / 2);
    let (point, more) = rest.split_first_mut().unwrap();
    let after = (axis + 1) % point.len();
    let (less, more) = (build(less, after), build(more, after));
    Some(Box::new(Node {
        point: point.clone(),
        axis,
        less,
        more,
    }))
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Point []int

type Node struct {
	point      Point
	axis       int // 0 splits by x, 1 by y, and so on
	less, more *Node
}

func build(points []Point, axis int) *Node {
	if len(points) == 0 {
		return nil
	}
	slices.SortStableFunc(points, func(a, b Point) int { return a[axis] - b[axis] })
	half := len(points) / 2
	after := (axis + 1) % len(points[0])
	return &Node{points[half], axis, build(points[:half], after), build(points[half+1:], after)}
}
```

</div>
</div>

### Build 2: Find the nearest

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def squared(a: Point, b: Point) -> int:
    return sum((x - y) ** 2 for x, y in zip(a, b))


class Search:
    """The nearest point to `target`, and how many points were measured."""

    def __init__(self, root: Node | None, target: Point) -> None:
        self.target = target
        self.best: Point | None = None
        self.distance = math.inf  # squared, so no roots are needed
        self.measured = 0
        self.visit(root)

    def visit(self, node: Node | None) -> None:
        if node is None:
            return
        self.measured += 1
        distance = squared(node.point, self.target)
        if distance < self.distance:
            self.best, self.distance = node.point, distance
        beyond = self.target[node.axis] - node.point[node.axis]  # which side are we on?
        near, far = (node.less, node.more) if beyond < 0 else (node.more, node.less)
        self.visit(near)
        if beyond**2 < self.distance:  # could someone behind the line be closer?
            self.visit(far)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn squared(a: &Point, b: &Point) -> i64 {
    a.iter().zip(b).map(|(x, y)| (x - y) * (x - y)).sum()
}

/// The nearest point to `target`, and how many points were measured.
struct Search {
    target: Point,
    best: Point,
    distance: i64, // squared, so no roots are needed
    measured: usize,
}

impl Search {
    fn new(root: &Tree, target: Point) -> Self {
        let mut search = Search {
            target,
            best: vec![],
            distance: i64::MAX,
            measured: 0,
        };
        search.visit(root);
        search
    }

    fn visit(&mut self, tree: &Tree) {
        let Some(node) = tree else { return };
        self.measured += 1;
        let distance = squared(&node.point, &self.target);
        if distance < self.distance {
            (self.best, self.distance) = (node.point.clone(), distance);
        }
        let beyond = self.target[node.axis] - node.point[node.axis]; // which side are we on?
        let (near, far) = if beyond < 0 {
            (&node.less, &node.more)
        } else {
            (&node.more, &node.less)
        };
        self.visit(near);
        if beyond * beyond < self.distance {
            self.visit(far); // could someone behind the line be closer?
        }
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func squared(a, b Point) (sum int) {
	for i := range a {
		sum += (a[i] - b[i]) * (a[i] - b[i])
	}
	return sum
}

// Search holds the nearest point to target, and how many points were measured.
type Search struct {
	target, best Point
	distance     int // squared, so no roots are needed
	measured     int
}

func search(root *Node, target Point) *Search {
	s := &Search{target: target, distance: math.MaxInt}
	s.visit(root)
	return s
}

func (s *Search) visit(node *Node) {
	if node == nil {
		return
	}
	s.measured++
	if distance := squared(node.point, s.target); distance < s.distance {
		s.best, s.distance = node.point, distance
	}
	beyond := s.target[node.axis] - node.point[node.axis] // which side are we on?
	near, far := node.more, node.less
	if beyond < 0 {
		near, far = far, near
	}
	s.visit(near)
	if beyond*beyond < s.distance { // could someone behind the line be closer?
		s.visit(far)
	}
}
```

</div>
</div>

We compare **squared** distances. Whoever has the smaller square also has the smaller distance, and there is no root to be taken. The distance to the line has to be squared as well, for a fair comparison.

`beyond` is on which side of the line we are, and how far away. The last two lines are Step 3.

### Build 3: Points in a rectangle

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def within(node: Node | None, low: Point, high: Point) -> list[Point]:
    """All points in the rectangle from `low` to `high`."""
    if node is None:
        return []
    here = node.point[node.axis]
    found = []
    if low[node.axis] <= here:
        found += within(node.less, low, high)
    if all(a <= x <= b for a, x, b in zip(low, node.point, high)):
        found.append(node.point)
    if here <= high[node.axis]:
        found += within(node.more, low, high)
    return found

def show(node: Node | None) -> str:
    if node is None:
        return "-"
    name = ",".join(map(str, node.point))
    if node.less is None and node.more is None:
        return name
    return f"{name} [{show(node.less)} {show(node.more)}]"
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// All points in the rectangle from `low` to `high`.
fn within<'a>(tree: &'a Tree, low: &Point, high: &Point, found: &mut Vec<&'a Point>) {
    let Some(node) = tree else { return };
    let here = node.point[node.axis];
    if low[node.axis] <= here {
        within(&node.less, low, high, found);
    }
    if node
        .point
        .iter()
        .zip(low)
        .zip(high)
        .all(|((x, a), b)| a <= x && x <= b)
    {
        found.push(&node.point);
    }
    if here <= high[node.axis] {
        within(&node.more, low, high, found);
    }
}

fn name(point: &Point, between: &str) -> String {
    point
        .iter()
        .map(i64::to_string)
        .collect::<Vec<_>>()
        .join(between)
}

fn show(tree: &Tree) -> String {
    match tree {
        None => "-".to_string(),
        Some(n) if n.less.is_none() && n.more.is_none() => name(&n.point, ","),
        Some(n) => format!(
            "{} [{} {}]",
            name(&n.point, ","),
            show(&n.less),
            show(&n.more)
        ),
    }
}

struct Random(i64);

impl Random {
    fn point(&mut self, axes: usize) -> Point {
        let mut number = || {
            self.0 = self.0 * 48271 % 2147483647;
            self.0 % 10_000
        };
        (0..axes).map(|_| number()).collect()
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// within finds all points in the rectangle from low to high.
func within(node *Node, low, high Point) (found []Point) {
	if node == nil {
		return nil
	}
	here := node.point[node.axis]
	if low[node.axis] <= here {
		found = within(node.less, low, high)
	}
	inside := true
	for i, x := range node.point {
		inside = inside && low[i] <= x && x <= high[i]
	}
	if inside {
		found = append(found, node.point)
	}
	if here <= high[node.axis] {
		found = append(found, within(node.more, low, high)...)
	}
	return found
}

func (p Point) name(between string) string {
	return strings.ReplaceAll(strings.Trim(fmt.Sprint([]int(p)), "[]"), " ", between)
}

func show(node *Node) string {
	if node == nil {
		return "-"
	}
	if node.less == nil && node.more == nil {
		return node.point.name(",")
	}
	return fmt.Sprintf("%s [%s %s]", node.point.name(","), show(node.less), show(node.more))
}

var x = 1

func randomPoint(axes int) Point {
	point := make(Point, axes)
	for i := range point {
		x = x * 48271 % 2147483647
		point[i] = x % 10_000
	}
	return point
}
```

</div>
</div>

`show` is only there to print the tree: each point, with its two halves in brackets behind it.

### Check it

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
points = [(30, 40), (70, 70), (50, 20), (10, 80), (80, 30), (20, 15)]
points += [(60, 90), (90, 60), (40, 65), (65, 45), (15, 55)]
root = build(points)
print(show(root))
for target in [(55, 52), (95, 5)]:
    search = Search(root, target)
    print(f"nearest to {target}: {search.best}, {search.measured} of 11 measured")
print("from (10, 40) to (45, 70):", *within(root, (10, 40), (45, 70)))

x = 1

def random_point(axes: int) -> Point:
    global x
    out = []
    for _ in range(axes):
        x = x * 48271 % 2147483647
        out.append(x % 10_000)
    return tuple(out)

for axes in (2, 4, 8, 16):
    root = build([random_point(axes) for _ in range(10_000)])
    total = sum(Search(root, random_point(axes)).measured for _ in range(50))
    print(f"{axes} axes: {total // 50} of 10000 points measured")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut points = [[30, 40], [70, 70], [50, 20], [10, 80], [80, 30], [20, 15]].to_vec();
points.extend([[60, 90], [90, 60], [40, 65], [65, 45], [15, 55]]);
let mut points: Vec<Point> = points.iter().map(|p| p.to_vec()).collect();
let root = build(&mut points, 0);
println!("{}", show(&root));
for target in [vec![55, 52], vec![95, 5]] {
    let search = Search::new(&root, target);
    let (target, best) = (name(&search.target, ", "), name(&search.best, ", "));
    println!(
        "nearest to ({target}): ({best}), {} of 11 measured",
        search.measured
    );
}
let mut found = Vec::new();
within(&root, &vec![10, 40], &vec![45, 70], &mut found);
let found: Vec<_> = found
    .iter()
    .map(|p| format!("({})", name(p, ", ")))
    .collect();
println!("from (10, 40) to (45, 70): {}", found.join(" "));

let mut random = Random(1);
for axes in [2, 4, 8, 16] {
    let mut points: Vec<_> = (0..10_000).map(|_| random.point(axes)).collect();
    let root = build(&mut points, 0);
    let total: usize = (0..50)
        .map(|_| Search::new(&root, random.point(axes)).measured)
        .sum();
    println!("{axes} axes: {} of 10000 points measured", total / 50);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
points := []Point{{30, 40}, {70, 70}, {50, 20}, {10, 80}, {80, 30}, {20, 15}}
points = append(points, []Point{{60, 90}, {90, 60}, {40, 65}, {65, 45}, {15, 55}}...)
root := build(points, 0)
fmt.Println(show(root))
for _, target := range []Point{{55, 52}, {95, 5}} {
	s := search(root, target)
	fmt.Printf("nearest to (%s): (%s), %d of 11 measured\n",
		target.name(", "), s.best.name(", "), s.measured)
}
fmt.Print("from (10, 40) to (45, 70):")
for _, point := range within(root, Point{10, 40}, Point{45, 70}) {
	fmt.Printf(" (%s)", point.name(", "))
}
fmt.Println()

for _, axes := range []int{2, 4, 8, 16} {
	points := make([]Point, 10_000)
	for i := range points {
		points[i] = randomPoint(axes)
	}
	root, total := build(points, 0), 0
	for range 50 {
		total += search(root, randomPoint(axes)).measured
	}
	fmt.Printf("%d axes: %d of 10000 points measured\n", axes, total/50)
}
```

</div>
</div>
{% endraw %}

```text
50,20 [15,55 [30,40 [20,15 -] 40,65 [10,80 -]] 90,60 [80,30 [65,45 -] 70,70 [60,90 -]]]
nearest to (55, 52): (65, 45), 9 of 11 measured
nearest to (95, 5): (80, 30), 4 of 11 measured
from (10, 40) to (45, 70): (30, 40) (15, 55) (40, 65)
2 axes: 19 of 10000 points measured
4 axes: 62 of 10000 points measured
8 axes: 850 of 10000 points measured
16 axes: 9843 of 10000 points measured
```

The first line is the tree from Step 1, with `[left right]` after each point. For (95, 5) four points were enough. In the middle of the map, at (55, 52), it took nine.

**Break it on purpose.**

**Break 1: never look behind the line.**

```text
nearest to (55, 52): (65, 45), 4 of 11 measured
nearest to (48, 25): (50, 20), 3 of 11 measured
```

(48, 25) is only 5 away from (50, 20), which is found by luck, since it is the root. And (55, 52) is right as well. The mistake is there and does not show.

**Break 2: the same mistake, with a proper test.** Ask from 1,000 places all over the map, and compare with the simple loop.

```text
102 of 1000 answers are wrong
```

One in ten is wrong. **An answer that is only slightly off looks right.** Whenever a search skips something, test it against one that does not.

**Break 3: compare a distance with a square.** Forget to square the distance to the line.

```text
nearest to (55, 52): (65, 45), 11 of 11 measured
nearest to (95, 5): (80, 30), 11 of 11 measured
```

Everything is still correct. But for (95, 5), the search measured 11 points and not 4. The line seems to be much closer than it is, so nothing is skipped any more.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

import math

Point = tuple[int, ...]  # any number of coordinates


class Node:
    def __init__(self, point: Point, axis: int, less: Node | None, more: Node | None) -> None:
        self.point, self.axis = point, axis  # 0 splits by x, 1 by y, and so on
        self.less, self.more = less, more


def build(points: list[Point], axis: int = 0) -> Node | None:
    if not points:
        return None
    points = sorted(points, key=lambda p: p[axis])
    half = len(points) // 2
    after = (axis + 1) % len(points[0])
    return Node(points[half], axis, build(points[:half], after), build(points[half + 1 :], after))


def squared(a: Point, b: Point) -> int:
    return sum((x - y) ** 2 for x, y in zip(a, b))


class Search:
    """The nearest point to `target`, and how many points were measured."""

    def __init__(self, root: Node | None, target: Point) -> None:
        self.target = target
        self.best: Point | None = None
        self.distance = math.inf  # squared, so no roots are needed
        self.measured = 0
        self.visit(root)

    def visit(self, node: Node | None) -> None:
        if node is None:
            return
        self.measured += 1
        distance = squared(node.point, self.target)
        if distance < self.distance:
            self.best, self.distance = node.point, distance
        beyond = self.target[node.axis] - node.point[node.axis]  # which side are we on?
        near, far = (node.less, node.more) if beyond < 0 else (node.more, node.less)
        self.visit(near)
        if beyond**2 < self.distance:  # could someone behind the line be closer?
            self.visit(far)


def within(node: Node | None, low: Point, high: Point) -> list[Point]:
    """All points in the rectangle from `low` to `high`."""
    if node is None:
        return []
    here = node.point[node.axis]
    found = []
    if low[node.axis] <= here:
        found += within(node.less, low, high)
    if all(a <= x <= b for a, x, b in zip(low, node.point, high)):
        found.append(node.point)
    if here <= high[node.axis]:
        found += within(node.more, low, high)
    return found


def show(node: Node | None) -> str:
    if node is None:
        return "-"
    name = ",".join(map(str, node.point))
    if node.less is None and node.more is None:
        return name
    return f"{name} [{show(node.less)} {show(node.more)}]"


if __name__ == "__main__":
    points = [(30, 40), (70, 70), (50, 20), (10, 80), (80, 30), (20, 15)]
    points += [(60, 90), (90, 60), (40, 65), (65, 45), (15, 55)]
    root = build(points)
    print(show(root))
    for target in [(55, 52), (95, 5)]:
        search = Search(root, target)
        print(f"nearest to {target}: {search.best}, {search.measured} of 11 measured")
    print("from (10, 40) to (45, 70):", *within(root, (10, 40), (45, 70)))

    x = 1

    def random_point(axes: int) -> Point:
        global x
        out = []
        for _ in range(axes):
            x = x * 48271 % 2147483647
            out.append(x % 10_000)
        return tuple(out)

    for axes in (2, 4, 8, 16):
        root = build([random_point(axes) for _ in range(10_000)])
        total = sum(Search(root, random_point(axes)).measured for _ in range(50))
        print(f"{axes} axes: {total // 50} of 10000 points measured")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Point = Vec<i64>;

struct Node {
    point: Point,
    axis: usize, // 0 splits by x, 1 by y, and so on
    less: Tree,
    more: Tree,
}

type Tree = Option<Box<Node>>;

fn build(points: &mut [Point], axis: usize) -> Tree {
    if points.is_empty() {
        return None;
    }
    points.sort_by_key(|p| p[axis]);
    let (less, rest) = points.split_at_mut(points.len() / 2);
    let (point, more) = rest.split_first_mut().unwrap();
    let after = (axis + 1) % point.len();
    let (less, more) = (build(less, after), build(more, after));
    Some(Box::new(Node {
        point: point.clone(),
        axis,
        less,
        more,
    }))
}

fn squared(a: &Point, b: &Point) -> i64 {
    a.iter().zip(b).map(|(x, y)| (x - y) * (x - y)).sum()
}

/// The nearest point to `target`, and how many points were measured.
struct Search {
    target: Point,
    best: Point,
    distance: i64, // squared, so no roots are needed
    measured: usize,
}

impl Search {
    fn new(root: &Tree, target: Point) -> Self {
        let mut search = Search {
            target,
            best: vec![],
            distance: i64::MAX,
            measured: 0,
        };
        search.visit(root);
        search
    }

    fn visit(&mut self, tree: &Tree) {
        let Some(node) = tree else { return };
        self.measured += 1;
        let distance = squared(&node.point, &self.target);
        if distance < self.distance {
            (self.best, self.distance) = (node.point.clone(), distance);
        }
        let beyond = self.target[node.axis] - node.point[node.axis]; // which side are we on?
        let (near, far) = if beyond < 0 {
            (&node.less, &node.more)
        } else {
            (&node.more, &node.less)
        };
        self.visit(near);
        if beyond * beyond < self.distance {
            self.visit(far); // could someone behind the line be closer?
        }
    }
}

/// All points in the rectangle from `low` to `high`.
fn within<'a>(tree: &'a Tree, low: &Point, high: &Point, found: &mut Vec<&'a Point>) {
    let Some(node) = tree else { return };
    let here = node.point[node.axis];
    if low[node.axis] <= here {
        within(&node.less, low, high, found);
    }
    if node
        .point
        .iter()
        .zip(low)
        .zip(high)
        .all(|((x, a), b)| a <= x && x <= b)
    {
        found.push(&node.point);
    }
    if here <= high[node.axis] {
        within(&node.more, low, high, found);
    }
}

fn name(point: &Point, between: &str) -> String {
    point
        .iter()
        .map(i64::to_string)
        .collect::<Vec<_>>()
        .join(between)
}

fn show(tree: &Tree) -> String {
    match tree {
        None => "-".to_string(),
        Some(n) if n.less.is_none() && n.more.is_none() => name(&n.point, ","),
        Some(n) => format!(
            "{} [{} {}]",
            name(&n.point, ","),
            show(&n.less),
            show(&n.more)
        ),
    }
}

struct Random(i64);

impl Random {
    fn point(&mut self, axes: usize) -> Point {
        let mut number = || {
            self.0 = self.0 * 48271 % 2147483647;
            self.0 % 10_000
        };
        (0..axes).map(|_| number()).collect()
    }
}

fn main() {
    let mut points = [[30, 40], [70, 70], [50, 20], [10, 80], [80, 30], [20, 15]].to_vec();
    points.extend([[60, 90], [90, 60], [40, 65], [65, 45], [15, 55]]);
    let mut points: Vec<Point> = points.iter().map(|p| p.to_vec()).collect();
    let root = build(&mut points, 0);
    println!("{}", show(&root));
    for target in [vec![55, 52], vec![95, 5]] {
        let search = Search::new(&root, target);
        let (target, best) = (name(&search.target, ", "), name(&search.best, ", "));
        println!(
            "nearest to ({target}): ({best}), {} of 11 measured",
            search.measured
        );
    }
    let mut found = Vec::new();
    within(&root, &vec![10, 40], &vec![45, 70], &mut found);
    let found: Vec<_> = found
        .iter()
        .map(|p| format!("({})", name(p, ", ")))
        .collect();
    println!("from (10, 40) to (45, 70): {}", found.join(" "));

    let mut random = Random(1);
    for axes in [2, 4, 8, 16] {
        let mut points: Vec<_> = (0..10_000).map(|_| random.point(axes)).collect();
        let root = build(&mut points, 0);
        let total: usize = (0..50)
            .map(|_| Search::new(&root, random.point(axes)).measured)
            .sum();
        println!("{axes} axes: {} of 10000 points measured", total / 50);
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
	"slices"
	"strings"
)

type Point []int

type Node struct {
	point      Point
	axis       int // 0 splits by x, 1 by y, and so on
	less, more *Node
}

func build(points []Point, axis int) *Node {
	if len(points) == 0 {
		return nil
	}
	slices.SortStableFunc(points, func(a, b Point) int { return a[axis] - b[axis] })
	half := len(points) / 2
	after := (axis + 1) % len(points[0])
	return &Node{points[half], axis, build(points[:half], after), build(points[half+1:], after)}
}

func squared(a, b Point) (sum int) {
	for i := range a {
		sum += (a[i] - b[i]) * (a[i] - b[i])
	}
	return sum
}

// Search holds the nearest point to target, and how many points were measured.
type Search struct {
	target, best Point
	distance     int // squared, so no roots are needed
	measured     int
}

func search(root *Node, target Point) *Search {
	s := &Search{target: target, distance: math.MaxInt}
	s.visit(root)
	return s
}

func (s *Search) visit(node *Node) {
	if node == nil {
		return
	}
	s.measured++
	if distance := squared(node.point, s.target); distance < s.distance {
		s.best, s.distance = node.point, distance
	}
	beyond := s.target[node.axis] - node.point[node.axis] // which side are we on?
	near, far := node.more, node.less
	if beyond < 0 {
		near, far = far, near
	}
	s.visit(near)
	if beyond*beyond < s.distance { // could someone behind the line be closer?
		s.visit(far)
	}
}

// within finds all points in the rectangle from low to high.
func within(node *Node, low, high Point) (found []Point) {
	if node == nil {
		return nil
	}
	here := node.point[node.axis]
	if low[node.axis] <= here {
		found = within(node.less, low, high)
	}
	inside := true
	for i, x := range node.point {
		inside = inside && low[i] <= x && x <= high[i]
	}
	if inside {
		found = append(found, node.point)
	}
	if here <= high[node.axis] {
		found = append(found, within(node.more, low, high)...)
	}
	return found
}

func (p Point) name(between string) string {
	return strings.ReplaceAll(strings.Trim(fmt.Sprint([]int(p)), "[]"), " ", between)
}

func show(node *Node) string {
	if node == nil {
		return "-"
	}
	if node.less == nil && node.more == nil {
		return node.point.name(",")
	}
	return fmt.Sprintf("%s [%s %s]", node.point.name(","), show(node.less), show(node.more))
}

var x = 1

func randomPoint(axes int) Point {
	point := make(Point, axes)
	for i := range point {
		x = x * 48271 % 2147483647
		point[i] = x % 10_000
	}
	return point
}

func main() {
	points := []Point{{30, 40}, {70, 70}, {50, 20}, {10, 80}, {80, 30}, {20, 15}}
	points = append(points, []Point{{60, 90}, {90, 60}, {40, 65}, {65, 45}, {15, 55}}...)
	root := build(points, 0)
	fmt.Println(show(root))
	for _, target := range []Point{{55, 52}, {95, 5}} {
		s := search(root, target)
		fmt.Printf("nearest to (%s): (%s), %d of 11 measured\n",
			target.name(", "), s.best.name(", "), s.measured)
	}
	fmt.Print("from (10, 40) to (45, 70):")
	for _, point := range within(root, Point{10, 40}, Point{45, 70}) {
		fmt.Printf(" (%s)", point.name(", "))
	}
	fmt.Println()

	for _, axes := range []int{2, 4, 8, 16} {
		points := make([]Point, 10_000)
		for i := range points {
			points[i] = randomPoint(axes)
		}
		root, total := build(points, 0), 0
		for range 50 {
			total += search(root, randomPoint(axes)).measured
		}
		fmt.Printf("%d axes: %d of 10000 points measured\n", axes, total/50)
	}
}
```

</div>
</div>
{% endraw %}

## In your standard library

None of the three has one. In Python, `scipy.spatial.KDTree` is the usual choice, and it is fast. In Rust and Go there are packages.

Often you can do without. Three simple ways, in this order:

1. **Measure all.** Multiply the number of points by the number of questions per second. A plain loop measures about 5 million points per second in Python, and several hundred million in Rust or Go. If your product is well below that, you are done. `math.dist` in Python and `f64::hypot` in Rust give the distance.
2. **A grid.** Divide the map into squares, and keep a list for each in a hash map. See the second problem.
3. **Your database.** PostgreSQL with PostGIS, SQLite with its R*Tree module, and most others can index places.

## Put it to work

### The three nearest shops

*Give the three nearest of 20,000 shops, the closest first.*

What changes if you need three and not one? Only **which distance counts as the best so far**. A shop is of interest if it is closer than the *third* on our list. As long as the list is not full, everything is of interest. So the circle now reaches to the third one.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from bisect import insort
from math import isqrt

Shop = tuple[int, int, str]  # metres east, metres north, name


def build(shops: list[Shop], axis: int = 0):
    if not shops:
        return None
    shops = sorted(shops, key=lambda s: s[axis])
    half = len(shops) // 2
    return shops[half], axis, build(shops[:half], 1 - axis), build(shops[half + 1 :], 1 - axis)


class Nearest:
    """The `count` nearest shops, the closest first."""

    def __init__(self, root, x: int, y: int, count: int) -> None:
        self.at, self.count = (x, y), count
        self.found: list[tuple[int, str]] = []  # squared distance and name
        self.measured = 0
        self.visit(root)

    def limit(self) -> float:
        """Whoever is not closer than this does not make the list."""
        return self.found[-1][0] if len(self.found) == self.count else float("inf")

    def visit(self, node) -> None:
        if node is None:
            return
        shop, axis, less, more = node
        self.measured += 1
        distance = (shop[0] - self.at[0]) ** 2 + (shop[1] - self.at[1]) ** 2
        if distance < self.limit():
            insort(self.found, (distance, shop[2]))
            del self.found[self.count :]
        beyond = self.at[axis] - shop[axis]
        near, far = (less, more) if beyond < 0 else (more, less)
        self.visit(near)
        if beyond**2 < self.limit():
            self.visit(far)


if __name__ == "__main__":
    shops, x = [], 1
    for number in range(20_000):
        x = x * 48271 % 2147483647
        shops.append((x % 40_009, x // 40_009 % 30_011, f"shop {number}"))
    root = build(shops)
    for x, y in [(20_000, 15_000), (0, 0)]:
        search = Nearest(root, x, y, 3)
        everyone = sorted(((s[0] - x) ** 2 + (s[1] - y) ** 2, s[2]) for s in shops)
        assert search.found == everyone[:3]
        names = ", ".join(f"{name} ({isqrt(d)} m)" for d, name in search.found)
        print(f"at {x}, {y}: {names}. {search.measured} of {len(shops)} measured")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Shop {
    at: [i64; 2], // metres east, metres north
    name: String,
}

struct Node<'a> {
    shop: &'a Shop,
    axis: usize,
    kids: [Option<Box<Node<'a>>>; 2], // smaller, larger
}

fn build<'a>(shops: &mut [&'a Shop], axis: usize) -> Option<Box<Node<'a>>> {
    if shops.is_empty() {
        return None;
    }
    shops.sort_by_key(|s| s.at[axis]);
    let (less, rest) = shops.split_at_mut(shops.len() / 2);
    let (&mut shop, more) = rest.split_first_mut().unwrap();
    let kids = [build(less, 1 - axis), build(more, 1 - axis)];
    Some(Box::new(Node { shop, axis, kids }))
}

/// The `count` nearest shops, the closest first.
struct Nearest<'a> {
    at: [i64; 2],
    count: usize,
    found: Vec<(i64, &'a str)>, // squared distance and name
    measured: usize,
}

fn squared(a: [i64; 2], b: [i64; 2]) -> i64 {
    (a[0] - b[0]).pow(2) + (a[1] - b[1]).pow(2)
}

impl<'a> Nearest<'a> {
    /// Whoever is not closer than this does not make the list.
    fn limit(&self) -> i64 {
        if self.found.len() == self.count {
            self.found[self.count - 1].0
        } else {
            i64::MAX
        }
    }

    fn visit(&mut self, node: &Option<Box<Node<'a>>>) {
        let Some(node) = node else { return };
        self.measured += 1;
        let entry = (squared(node.shop.at, self.at), node.shop.name.as_str());
        if entry.0 < self.limit() {
            self.found
                .insert(self.found.partition_point(|e| *e < entry), entry);
            self.found.truncate(self.count);
        }
        let beyond = self.at[node.axis] - node.shop.at[node.axis];
        let near = (beyond >= 0) as usize;
        self.visit(&node.kids[near]);
        if beyond * beyond < self.limit() {
            self.visit(&node.kids[1 - near]);
        }
    }
}

fn main() {
    let (mut shops, mut x) = (Vec::new(), 1i64);
    for number in 0..20_000 {
        x = x * 48271 % 2147483647;
        let at = [x % 40_009, x / 40_009 % 30_011];
        shops.push(Shop {
            at,
            name: format!("shop {number}"),
        });
    }
    let root = build(&mut shops.iter().collect::<Vec<_>>(), 0);
    for at in [[20_000, 15_000], [0, 0]] {
        let mut search = Nearest {
            at,
            count: 3,
            found: vec![],
            measured: 0,
        };
        search.visit(&root);
        let mut everyone: Vec<_> = shops
            .iter()
            .map(|s| (squared(s.at, at), s.name.as_str()))
            .collect();
        everyone.sort();
        assert_eq!(search.found, everyone[..3]);
        let names: Vec<_> = search
            .found
            .iter()
            .map(|(d, name)| format!("{name} ({} m)", d.isqrt()))
            .collect();
        let (names, count) = (names.join(", "), shops.len());
        println!(
            "at {}, {}: {names}. {} of {count} measured",
            at[0], at[1], search.measured
        );
    }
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
	"strings"
)

type Shop struct {
	at   [2]int // metres east, metres north
	name string
}

type Node struct {
	shop       Shop
	axis       int
	less, more *Node
}

func build(shops []Shop, axis int) *Node {
	if len(shops) == 0 {
		return nil
	}
	slices.SortStableFunc(shops, func(a, b Shop) int { return a.at[axis] - b.at[axis] })
	half := len(shops) / 2
	return &Node{shops[half], axis, build(shops[:half], 1-axis), build(shops[half+1:], 1-axis)}
}

type Found struct {
	distance int // squared
	name     string
}

func compare(a, b Found) int {
	return cmp.Or(cmp.Compare(a.distance, b.distance), cmp.Compare(a.name, b.name))
}

// Nearest holds the count nearest shops, the closest first.
type Nearest struct {
	at       [2]int
	count    int
	found    []Found
	measured int
}

func squared(a, b [2]int) int {
	return (a[0]-b[0])*(a[0]-b[0]) + (a[1]-b[1])*(a[1]-b[1])
}

// limit: whoever is not closer than this does not make the list.
func (n *Nearest) limit() int {
	if len(n.found) < n.count {
		return math.MaxInt
	}
	return n.found[n.count-1].distance
}

func (n *Nearest) visit(node *Node) {
	if node == nil {
		return
	}
	n.measured++
	if d := squared(node.shop.at, n.at); d < n.limit() {
		entry := Found{d, node.shop.name}
		i, _ := slices.BinarySearchFunc(n.found, entry, compare)
		n.found = slices.Insert(n.found, i, entry)
		n.found = n.found[:min(len(n.found), n.count)]
	}
	beyond := n.at[node.axis] - node.shop.at[node.axis]
	near, far := node.more, node.less
	if beyond < 0 {
		near, far = far, near
	}
	n.visit(near)
	if beyond*beyond < n.limit() {
		n.visit(far)
	}
}

func main() {
	var shops []Shop
	x := 1
	for number := range 20_000 {
		x = x * 48271 % 2147483647
		shops = append(shops, Shop{[2]int{x % 40_009, x / 40_009 % 30_011}, fmt.Sprint("shop ", number)})
	}
	root := build(slices.Clone(shops), 0)
	for _, at := range [][2]int{{20_000, 15_000}, {0, 0}} {
		search := Nearest{at: at, count: 3}
		search.visit(root)
		var everyone []Found
		for _, s := range shops {
			everyone = append(everyone, Found{squared(s.at, at), s.name})
		}
		slices.SortFunc(everyone, compare)
		if !slices.Equal(search.found, everyone[:3]) {
			panic("the tree is wrong")
		}
		var names []string
		for _, f := range search.found {
			metres := int(math.Sqrt(float64(f.distance)))
			names = append(names, fmt.Sprintf("%s (%d m)", f.name, metres))
		}
		fmt.Printf("at %d, %d: %s. %d of %d measured\n",
			at[0], at[1], strings.Join(names, ", "), search.measured, len(shops))
	}
}
```

</div>
</div>
{% endraw %}

```text
at 20000, 15000: shop 8400 (169 m), shop 17919 (178 m), shop 6324 (188 m). 44 of 20000 measured
at 0, 0: shop 14348 (259 m), shop 8832 (283 m), shop 7458 (444 m). 23 of 20000 measured
```

44 of 20,000 shops were measured. The program also computes the answer by simply sorting all distances, and compares.

### Who is near whom?

*2,000 players run around on a field of one square kilometre. Which pairs are within 10 metres of each other? This has to be found out 20 times a second.*

All players move all the time. So a tree would have to be built anew each time, and asked 2,000 questions. There is something simpler, because here the **distance is fixed**.

Lay a grid over the field, with squares of 10 metres. Whoever is within 10 metres of you is in your square, or in one of the eight around it. Put the players into a hash map by square, and look at nine squares for each.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import defaultdict

REACH = 10  # metres


def pairs_in_reach(players: list[tuple[int, int]]) -> tuple[int, int]:
    """How many pairs are within reach of each other, and how many were measured?"""
    cells: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    close = measured = 0
    for x, y in players:
        column, row = x // REACH, y // REACH
        for c in (column - 1, column, column + 1):
            for r in (row - 1, row, row + 1):
                for a, b in cells.get((c, r), ()):  # those who were put there before
                    measured += 1
                    close += (x - a) ** 2 + (y - b) ** 2 <= REACH**2
        cells[column, row].append((x, y))
    return close, measured


if __name__ == "__main__":
    players, x = [], 1
    for _ in range(2000):
        x = x * 48271 % 2147483647
        players.append((x % 997, x // 997 % 991))
    close, measured = pairs_in_reach(players)
    everyone = sum(
        (a - c) ** 2 + (b - d) ** 2 <= REACH**2
        for i, (a, b) in enumerate(players)
        for c, d in players[:i]
    )
    assert close == everyone
    print(f"{close} pairs in reach, the same as when all pairs are measured")
    print(f"measured {measured} pairs of {2000 * 1999 // 2}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

const REACH: i64 = 10; // metres

type Place = (i64, i64);

fn in_reach(a: Place, b: Place) -> bool {
    (a.0 - b.0).pow(2) + (a.1 - b.1).pow(2) <= REACH * REACH
}

/// How many pairs are within reach of each other, and how many were measured?
fn pairs_in_reach(players: &[Place]) -> (usize, usize) {
    let mut cells: HashMap<Place, Vec<Place>> = HashMap::new();
    let (mut close, mut measured) = (0, 0);
    for &(x, y) in players {
        let (column, row) = (x.div_euclid(REACH), y.div_euclid(REACH));
        for c in column - 1..=column + 1 {
            for r in row - 1..=row + 1 {
                // those who were put there before
                for &other in cells.get(&(c, r)).into_iter().flatten() {
                    measured += 1;
                    close += in_reach((x, y), other) as usize;
                }
            }
        }
        cells.entry((column, row)).or_default().push((x, y));
    }
    (close, measured)
}

fn main() {
    let (mut players, mut x) = (Vec::new(), 1);
    for _ in 0..2000 {
        x = x * 48271 % 2147483647;
        players.push((x % 997, x / 997 % 991));
    }
    let (close, measured) = pairs_in_reach(&players);
    let mut everyone = 0;
    for (i, &a) in players.iter().enumerate() {
        everyone += players[..i].iter().filter(|&&b| in_reach(a, b)).count();
    }
    assert_eq!(close, everyone);
    println!("{close} pairs in reach, the same as when all pairs are measured");
    println!("measured {measured} pairs of {}", 2000 * 1999 / 2);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

const reach = 10 // metres

type Place struct{ x, y int }

func inReach(a, b Place) bool {
	return (a.x-b.x)*(a.x-b.x)+(a.y-b.y)*(a.y-b.y) <= reach*reach
}

// pairsInReach: how many pairs are within reach of each other, and how many were measured?
func pairsInReach(players []Place) (close, measured int) {
	cells := map[Place][]Place{}
	for _, p := range players {
		column, row := p.x/reach, p.y/reach // for negative places, round down instead
		for c := column - 1; c <= column+1; c++ {
			for r := row - 1; r <= row+1; r++ {
				for _, other := range cells[Place{c, r}] { // those who were put there before
					measured++
					if inReach(p, other) {
						close++
					}
				}
			}
		}
		cells[Place{column, row}] = append(cells[Place{column, row}], p)
	}
	return close, measured
}

func main() {
	var players []Place
	x := 1
	for range 2000 {
		x = x * 48271 % 2147483647
		players = append(players, Place{x % 997, x / 997 % 991})
	}
	close, measured := pairsInReach(players)
	everyone := 0
	for i, a := range players {
		for _, b := range players[:i] {
			if inReach(a, b) {
				everyone++
			}
		}
	}
	if close != everyone {
		panic("the grid has missed someone")
	}
	fmt.Printf("%d pairs in reach, the same as when all pairs are measured\n", close)
	fmt.Printf("measured %d pairs of %d\n", measured, 2000*1999/2)
}
```

</div>
</div>

```text
673 pairs in reach, the same as when all pairs are measured
measured 1849 pairs of 1999000
```

2 million pairs, and 1,849 of them were measured. No tree, no recursion, and building it takes one pass.

So there are three ways, and this is the order in which to try them:

1. **Points times questions per second is small? Measure all.** With 5,000 taxis and 10 questions per second, that is 50,000 distances per second. Python does that in a hundredth of the time. It does not matter whether the taxis move.
2. **The distance is known in advance, and the points are spread evenly? Take a grid.** Here, measuring all would be 2 million pairs, 20 times a second. That is 40 million, far too much for Python and a waste in any language.
3. **Otherwise, take a tree.** It makes small regions where there are many points, and large ones where there are few.

## Where it is used

- **Robots and self-driving cars.** A laser scanner gives a hundred thousand points in space per turn. To fit two scans together, one looks for the nearest neighbour of each point.
- **Astronomy**, to find the same star in two catalogues.
- **Statistics and machine learning.** scikit-learn uses it for nearest neighbours, as long as there are few columns.
- **Graphics.** Ray tracing uses relatives of it, to find what a ray of light hits.
- **Pictures with few colours.** Each pixel gets the nearest colour of a palette. A colour is a point with three coordinates.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Many questions about the nearest points, in 2 to about 10 dimensions.
- The points rarely change.
- They are unevenly spread, with cities and deserts.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Vectors with hundreds of numbers.
- Few points or few questions. Measure all.
- Points that move all the time. Measure all, or use a grid.
- Distances along roads. The nearest as the crow flies may be on the other side of a river. See [Dijkstra](/algorithms/graph/dijkstra/).

</div>
</div>

## Drawbacks

- **Useless in many dimensions.** See Step 6.
- **Changes are awkward.** Build anew, or keep a small extra list for new points.
- **The worst case is a full search**, for example when many points are equally far away from you.
- **Only points.** A road or a country is not a point. For those, there are R-trees.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| A few thousand points and a few questions per second | A plain loop | Points times questions is small, and nothing has to be built. |
| Fixed distance, or many moving points | A grid in a [hash table](/data-structures/hashing/hash-table/) | Simple, and quickly rebuilt. |
| Roads, buildings, areas | An R-tree, as in PostGIS | Works with rectangles, not only with points. |
| Vectors of text and images | Approximate search, such as HNSW | Gives up a little accuracy for a lot of speed. |
| Places in an ordinary database | Geohash, S2 or H3 | Turns a place into a single sortable key for a [B-tree](/data-structures/storage/b-tree/). |
| One coordinate | Sorted list or [search tree](/data-structures/trees/binary-search-tree/) | There, an order is enough. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "the nearest", "within 2 km", "in this part of the map" | Two or more numbers for each thing. |
| "the most similar colour", "a customer like this one" | A few numbers are a place, too. |
| "thousands of questions, and the places stay" | It pays to prepare. |

**Change one sentence.** "Where is the nearest free taxi?", asked a few times per second. They move all the time, so measure all of them. "Where is the nearest post office?", asked a thousand times per second. Post offices do not move, and that is a k-d tree.

**The question that decides.** Are there at least two numbers, and does neither of them help alone? With one number, sorting is enough.

## Check yourself

<details class="check">
<summary>A node splits by y at 50. You are at y = 46, and the best distance so far is 3. Do you have to look on the other side?</summary>
<p>No. Everything there is at least 4 away.</p>
</details>

<details class="check">
<summary>In the tree of this page, where would a new point (85, 40) go?</summary>
<p>Right at <code>50,20</code>, left at <code>90,60</code> (40 is less than 60), and right at <code>80,30</code>.</p>
</details>

<details class="check">
<summary>Why is the point in the middle taken, and not just any?</summary>
<p>So that both halves are equally large, and the tree is as low as possible.</p>
</details>

<details class="check">
<summary>All 10,000 points lie exactly on a circle, and you ask from its centre. What happens?</summary>
<p>All of them are equally far away. The circle around you never gets smaller than that, and hardly any line can be ruled out. Nearly all points are measured.</p>
</details>

<details class="check">
<summary>Why is a grid with squares of 10 metres enough for a reach of 10 metres, and squares of 5 metres are not?</summary>
<p>With 10 metres, you can cross at most one border in each direction. With 5, someone two squares away may still be in reach, and you would have to look at 25 squares.</p>
</details>

## Practice

The expected results are in brackets. “The points of this page” are the 11 from the complete program.

1. **By hand.** Build the tree for (1, 9), (2, 3), (4, 1), (3, 7), (5, 4), (6, 8), (7, 2). (On top is (4, 1). Below it on the left is (3, 7), with (2, 3) and (1, 9) under it. On the right is (5, 4), with (7, 2) and (6, 8).)
2. **All within reach.** Return every point within a given distance. (Of the points of this page, (40, 65) and (65, 45) are at most 20 away from (55, 52). With 25, (70, 70) joins them.)
3. **Count only.** How many points are in a rectangle? Can you do it without visiting each of them? (Of the points of this page, 6 lie between (10, 40) and (65, 90). With 10,000 points and half of them inside, you should look at only a few hundred nodes.)
4. **Name of a colour.** Given some colours with names, find the best name for any red, green and blue. (With black 0 0 0, white 255 255 255, red 255 0 0, green 0 128 0, blue 0 0 255, orange 255 165 0 and grey 128 128 128: the colour 240 150 30 is orange, and 100 110 140 is grey.)
5. **Nearest pair.** Which two of 10,000 points are closest to each other? (For the points of this page, it is (15, 55) and (30, 40). Compare with two loops on 500 random points, too.)
6. **New points.** Keep a tree and a short extra list. When do you rebuild? (Add 2,000 points one at a time. After each one, the nearest to a random place must be the same as with a loop over all. If you rebuild after 100 new ones, that makes 20 trees.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> The root is (4, 1), the middle by x. Then sort both halves by y.</p>
<p><strong>2.</strong> As with the nearest, but with a circle that never shrinks.</p>
<p><strong>3.</strong> Store in each node its number of points and the rectangle around them. If that lies entirely inside, take the number.</p>
<p><strong>4.</strong> Three coordinates. With only 20 colours, a loop is just as good.</p>
<p><strong>5.</strong> For each point, look for the nearest one other than itself.</p>
<p><strong>6.</strong> When the list is so long that going through it costs as much as the tree. With 100,000 points, that is after some hundreds.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def nearby(node: Node | None, middle: Point, reach: int) -> list[Point]:  # 2.
    if node is None:
        return []
    found = [node.point] if squared(node.point, middle) <= reach**2 else []
    beyond = middle[node.axis] - node.point[node.axis]
    if beyond <= reach:  # the circle reaches over to the smaller ones
        found += nearby(node.less, middle, reach)
    if beyond >= -reach:
        found += nearby(node.more, middle, reach)
    return found


# 3. each node knows its number of points, and the box around them
class Counted:
    visited = 0

    def __init__(self, node: Node) -> None:
        self.point = node.point
        self.kids = [Counted(kid) for kid in (node.less, node.more) if kid]
        self.count = 1 + sum(kid.count for kid in self.kids)
        lows = [self.point] + [kid.low for kid in self.kids]
        highs = [self.point] + [kid.high for kid in self.kids]
        self.low = tuple(map(min, zip(*lows)))  # the smallest x, the smallest y
        self.high = tuple(map(max, zip(*highs)))

    def inside(self, low: Point, high: Point) -> int:
        Counted.visited += 1
        axes = list(zip(self.low, self.high, low, high))
        if any(b < first or a > last for a, b, first, last in axes):
            return 0  # all of them are outside
        if all(first <= a and b <= last for a, b, first, last in axes):
            return self.count  # all of them are inside
        here = all(c <= x <= d for x, c, d in zip(self.point, low, high))
        return here + sum(kid.inside(low, high) for kid in self.kids)


def colour_name(names: dict[Point, str], colour: Point) -> str:  # 4. three axes
    return names[Search(build(list(names)), colour).best]


def closest_pair(points: list[Point]) -> tuple[int, Point, Point]:  # 5.
    root = build(points)
    best = (math.inf, None, None)

    def visit(node: Node | None, me: Point) -> None:
        nonlocal best
        if node is None:
            return
        if node.point is not me:  # not the point itself
            best = min(best, (squared(node.point, me), me, node.point))
        beyond = me[node.axis] - node.point[node.axis]
        near, far = node.less, node.more
        if beyond >= 0:
            near, far = far, near
        visit(near, me)
        if beyond**2 < best[0]:
            visit(far, me)

    for point in points:
        visit(root, point)
    return best


class Growing:  # 6. a tree for the old ones, and a list for the new ones
    def __init__(self, limit: int) -> None:
        self.limit, self.trees = limit, 0
        self.root: Node | None = None
        self.old: list[Point] = []
        self.new: list[Point] = []

    def add(self, point: Point) -> None:
        self.new.append(point)
        if len(self.new) == self.limit:
            self.old, self.new = self.old + self.new, []
            self.root = build(self.old)
            self.trees += 1

    def nearest(self, target: Point) -> Point:
        candidates = list(self.new)
        if self.old:
            candidates.append(Search(self.root, target).best)
        return min(candidates, key=lambda point: squared(point, target))


def shuffled(count: int, seed: int = 1) -> list[Point]:
    out = []
    for _ in range(count):
        x = seed * 48271 % 2147483647
        seed = x * 48271 % 2147483647
        out.append((x % 10_000, seed % 10_000))
    return out


if __name__ == "__main__":
    print(show(build([(1, 9), (2, 3), (4, 1), (3, 7), (5, 4), (6, 8), (7, 2)])))
    points = [(30, 40), (70, 70), (50, 20), (10, 80), (80, 30), (20, 15)]
    points += [(60, 90), (90, 60), (40, 65), (65, 45), (15, 55)]
    root = build(points)
    print(nearby(root, (55, 52), 20), nearby(root, (55, 52), 25))
    print(Counted(root).inside((10, 40), (65, 90)))
    many = shuffled(10_000)
    counted, Counted.visited = Counted(build(many)), 0
    low, high = (0, 0), (7000, 7000)
    loop = sum(x <= 7000 and y <= 7000 for x, y in many)
    print(counted.inside(low, high), loop, "visited:", Counted.visited)
    names = {
        (0, 0, 0): "black", (255, 255, 255): "white", (255, 0, 0): "red",
        (0, 128, 0): "green", (0, 0, 255): "blue", (255, 165, 0): "orange",
        (128, 128, 128): "grey",
    }
    print([colour_name(names, c) for c in ((240, 150, 30), (100, 110, 140))])
    print(closest_pair(points), end=" ")
    few = many[:500]
    loops = min(squared(a, b) for i, a in enumerate(few) for b in few[:i])
    print(closest_pair(few)[0] == loops, closest_pair(many)[0])
    growing, seen = Growing(100), []
    for point, target in zip(shuffled(2000, 7), shuffled(2000, 8)):
        growing.add(point)
        seen.append(point)
        found = squared(growing.nearest(target), target)
        assert found == min(squared(other, target) for other in seen)
    print("trees:", growing.trees)
```

</details>
