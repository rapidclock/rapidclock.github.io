---
title: K-D Tree
description: A binary search tree for points in space. It splits the plane by alternating coordinates, so nearest-neighbour and range searches can skip whole regions instead of measuring every point.
level: Advanced
time: 18 min
prereqs:
  - /data-structures/trees/binary-search-tree/
next:
  - /data-structures/graphs/
  - /algorithms/graph/dijkstra/
---

## The problem

You have a set of points: restaurants on a map, stars in a catalog, colors in a palette, feature vectors in a dataset. Someone clicks on the map and asks, "which restaurant is closest to here?" or "what's inside this rectangle?"

Measuring the distance to every point is `O(n)` per question. That's fine for a hundred points and hopeless for ten million. A [binary search tree]({{ '/data-structures/trees/binary-search-tree/' | relative_url }}) makes one-dimensional search fast by throwing away half the data at each step, but points have two (or *k*) coordinates, and there's no single sorted order that keeps nearby points together in both.

A k-d tree (short for k-dimensional tree) extends the BST idea to several dimensions by taking turns.

## Building the idea

### Step 1: Split by one coordinate at a time

At the root, pick the point with the median x coordinate. Everything with a smaller x goes in the left subtree, everything larger in the right. Geometrically, that's a vertical line cutting the plane in two.

### Step 2: Alternate the axis at each level

At the next level, split each half by y: a horizontal line through the median point of that half. The level after that goes back to x, and so on. In *k* dimensions, cycle through all *k* axes. Each node is therefore a point *and* a rectangle-shaped region of space.

Choosing the median at each step keeps the tree balanced, with height about `log2(n)`.

### Step 3: Search a single point like a BST

To find a point or the region a new point belongs in, compare only the coordinate that the current node splits on, then go left or right. It is the same walk as a BST, just with the comparison axis changing at each level.

### Step 4: Nearest neighbour: go near first, then prune

To find the closest point to a query `q`:

1. Walk down to the leaf region containing `q`, remembering the closest point seen so far and its distance `d`.
2. On the way back up, at each node, ask: *could the other side of this split hold something closer than `d`?* The closest any point over there could be is the distance from `q` to the split line.
3. If that distance is less than `d`, the circle around `q` crosses the line, so search the other side too. Otherwise, skip the entire subtree.

That pruning in step 3 is where the speed comes from. For well-spread points in low dimensions, nearest-neighbour search touches about `O(log n)` nodes.

### Step 5: Range searches prune the same way

To list every point in a rectangle, descend only into children whose region overlaps the rectangle. Regions entirely outside are skipped; regions entirely inside can be reported whole.

## Try it yourself

{% include viz.html type="kd-tree" %}

Worth trying:

1. Search near **55, 52**. Watch whole subtrees turn grey: the dashed best-distance circle never crosses their split line, so they are never opened.
2. Search near a corner, like **95, 5**. The first leaf reached may not be the answer, and backtracking finds a better one.
3. Search exactly on a point, like **40, 65**. The best distance drops to 0 and everything else is pruned.

## Operations and their cost

| Operation | Typical | Worst case | Notes |
| --- | --- | --- | --- |
| Build (median splits) | `O(n log n)` | `O(n log n)` | Linear-time median selection at each level. |
| Insert | `O(log n)` | `O(n)` | Repeated inserts unbalance it; rebuild periodically. |
| Nearest neighbour | `O(log n)` | `O(n)` | Degrades with high dimensions or clustered points. |
| Range search, `m` results | `O(√n + m)` in 2-D | `O(n)` | In general, `O(n^(1 − 1/k) + m)`. |
| Delete | `O(log n)` | `O(n)` | Fiddly; many systems mark deleted and rebuild later. |

Space is `O(n)`.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import math


class Node:
    __slots__ = ("point", "axis", "left", "right")

    def __init__(self, point, axis, left, right):
        self.point, self.axis, self.left, self.right = point, axis, left, right


def build(points, depth=0):
    if not points:
        return None
    axis = depth % len(points[0])
    points = sorted(points, key=lambda p: p[axis])
    mid = len(points) // 2
    return Node(points[mid], axis,
                build(points[:mid], depth + 1),
                build(points[mid + 1:], depth + 1))


def nearest(root, q):
    best = [None, math.inf]  # point, distance

    def visit(node):
        if node is None:
            return
        d = math.dist(node.point, q)
        if d < best[1]:
            best[:] = [node.point, d]
        diff = q[node.axis] - node.point[node.axis]
        near, far = (node.left, node.right) if diff < 0 else (node.right, node.left)
        visit(near)
        if abs(diff) < best[1]:  # the best circle crosses the split
            visit(far)

    visit(root)
    return best[0], best[1]


def in_range(node, lo, hi, out):
    """All points p with lo[i] <= p[i] <= hi[i] for every axis i."""
    if node is None:
        return out
    p, a = node.point, node.axis
    if all(l <= x <= h for x, l, h in zip(p, lo, hi)):
        out.append(p)
    if lo[a] <= p[a]:
        in_range(node.left, lo, hi, out)
    if p[a] <= hi[a]:
        in_range(node.right, lo, hi, out)
    return out


if __name__ == "__main__":
    pts = [(30, 40), (70, 70), (50, 20), (10, 80), (80, 30), (20, 15),
           (60, 90), (90, 60), (40, 65), (65, 45), (15, 55)]
    tree = build(pts)
    point, dist = nearest(tree, (55, 52))
    print(point, round(dist, 2))                       # (65, 45) 12.21
    print(sorted(in_range(tree, (25, 35), (70, 70), [])))  # [(30, 40), (40, 65), (65, 45), (70, 70)]
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
type Point = [f64; 2];

struct Node {
    point: Point,
    axis: usize,
    left: Option<Box<Node>>,
    right: Option<Box<Node>>,
}

fn build(points: &mut [Point], depth: usize) -> Option<Box<Node>> {
    if points.is_empty() {
        return None;
    }
    let axis = depth % 2;
    points.sort_by(|a, b| a[axis].total_cmp(&b[axis]));
    let mid = points.len() / 2;
    let point = points[mid];
    let (left, rest) = points.split_at_mut(mid);
    Some(Box::new(Node {
        point,
        axis,
        left: build(left, depth + 1),
        right: build(&mut rest[1..], depth + 1),
    }))
}

fn dist(a: &Point, b: &Point) -> f64 {
    ((a[0] - b[0]).powi(2) + (a[1] - b[1]).powi(2)).sqrt()
}

fn nearest(node: &Option<Box<Node>>, q: &Point, best: &mut Option<(Point, f64)>) {
    let Some(n) = node else { return };
    let d = dist(&n.point, q);
    if best.map_or(true, |(_, bd)| d < bd) {
        *best = Some((n.point, d));
    }
    let diff = q[n.axis] - n.point[n.axis];
    let (near, far) = if diff < 0.0 { (&n.left, &n.right) } else { (&n.right, &n.left) };
    nearest(near, q, best);
    if diff.abs() < best.unwrap().1 {
        nearest(far, q, best);
    }
}

fn main() {
    let mut pts: Vec<Point> = [
        (30, 40), (70, 70), (50, 20), (10, 80), (80, 30), (20, 15),
        (60, 90), (90, 60), (40, 65), (65, 45), (15, 55),
    ]
    .iter()
    .map(|&(x, y)| [x as f64, y as f64])
    .collect();
    let tree = build(&mut pts, 0);
    let mut best = None;
    nearest(&tree, &[55.0, 52.0], &mut best);
    let (p, d) = best.unwrap();
    println!("{:?} {:.2}", p, d); // [65.0, 45.0] 12.21
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"math"
	"sort"
)

type Point [2]float64

type node struct {
	p           Point
	axis        int
	left, right *node
}

func build(pts []Point, depth int) *node {
	if len(pts) == 0 {
		return nil
	}
	axis := depth % 2
	sort.Slice(pts, func(i, j int) bool { return pts[i][axis] < pts[j][axis] })
	mid := len(pts) / 2
	return &node{
		p:     pts[mid],
		axis:  axis,
		left:  build(pts[:mid], depth+1),
		right: build(pts[mid+1:], depth+1),
	}
}

func dist(a, b Point) float64 { return math.Hypot(a[0]-b[0], a[1]-b[1]) }

func nearest(n *node, q Point, best *Point, bestD *float64) {
	if n == nil {
		return
	}
	if d := dist(n.p, q); d < *bestD {
		*best, *bestD = n.p, d
	}
	diff := q[n.axis] - n.p[n.axis]
	near, far := n.right, n.left
	if diff < 0 {
		near, far = n.left, n.right
	}
	nearest(near, q, best, bestD)
	if math.Abs(diff) < *bestD {
		nearest(far, q, best, bestD)
	}
}

func main() {
	pts := []Point{
		{30, 40}, {70, 70}, {50, 20}, {10, 80}, {80, 30}, {20, 15},
		{60, 90}, {90, 60}, {40, 65}, {65, 45}, {15, 55}}
	root := build(pts, 0)
	var best Point
	bestD := math.Inf(1)
	nearest(root, Point{55, 52}, &best, &bestD)
	fmt.Printf("%v %.2f\n", best, bestD) // [65 45] 12.21
}
```

</div>
</div>

### Mistakes that bite

- **Pruning with the wrong distance.** Compare the best distance with the distance from the query to the *split line* (one coordinate difference), not to the node's point.
- **Squared versus real distance.** Using squared distances avoids square roots, but then you must also square the split-line distance before comparing.
- **Sorting at every level.** Sorting at each recursion makes build `O(n log² n)`. Fine for most uses; use a linear-time median (`nth_element`, `select_nth_unstable`) when it matters.
- **Expecting it to scale to many dimensions.** See the drawbacks.

## Where it is used

- **Graphics and games.** Ray tracers use k-d trees (and their cousin, the bounding volume hierarchy) to find which objects a ray might hit. Photon mapping stores photons in a k-d tree for nearest-neighbour lookups.
- **Scientific computing.** SciPy's `scipy.spatial.KDTree` and scikit-learn's `KDTree` power nearest-neighbour queries, clustering (DBSCAN) and k-nearest-neighbour classification on low-dimensional data.
- **Point cloud processing.** Robotics and 3-D scanning libraries such as PCL and Open3D use k-d trees (often via the FLANN or nanoflann libraries) to match and register LiDAR scans.
- **Astronomy.** Cross-matching star catalogs, which means finding the nearest catalog entry for each observed object.
- **Color quantization.** Mapping every pixel to its nearest palette color.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- Points in 2 to about 10 dimensions.
- Many nearest-neighbour or rectangular range queries.
- The point set is built once, or changes rarely and can be rebuilt.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- High-dimensional data such as text or image embeddings (hundreds of dimensions).
- Points constantly move or get inserted and deleted.
- Geographic queries on a sphere over long distances, where flat-plane splits distort.

</div>
</div>

## Drawbacks

- **The curse of dimensionality.** As dimensions grow, almost every split line is close to the query, so pruning stops working and the search visits most of the tree. Beyond roughly 10 to 20 dimensions, a k-d tree is often no better than a linear scan.
- **Balance degrades with updates.** Built-by-median trees are balanced; incremental inserts aren't. Many systems rebuild periodically.
- **Clustered data hurts.** Many points sharing the same coordinate value make splits ineffective.
- **Only axis-aligned splits**, which fit poorly when data lies along diagonal structures.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| Rectangles or shapes, not just points | R-tree | Indexes bounding boxes; used by PostGIS and SQLite's R*Tree module. |
| Frequent inserts and deletes of points | Quadtree or grid hashing | Simpler local updates; good for games and simulations. |
| Nearest neighbours in high dimensions | Approximate search: HNSW graphs, IVF, product quantization (FAISS, pgvector) | Trades exactness for speed where trees collapse. |
| Points on the Earth's surface | Geohash, S2 or H3 cells | Hierarchical cells on a sphere; easy to index in ordinary databases. |
| A few hundred points | Linear scan | Simpler and fast enough. |

## Check yourself

<details class="check">
<summary>A node splits on y at 50. The query is at y = 46 and the best distance so far is 3. Should the search check the other side?</summary>
<p>No. The other side is at least 4 away (50 − 46), which is farther than 3.</p>
</details>

<details class="check">
<summary>Why alternate axes instead of always splitting on x?</summary>
<p>Always splitting on x would produce thin vertical strips. Points close in y but far in x would never be separated, and points close in x could be far apart in y, so pruning would fail.</p>
</details>

<details class="check">
<summary>Your data has 768-dimensional embeddings. Is a k-d tree a good index?</summary>
<p>No. At that dimensionality pruning almost never succeeds. Use an approximate nearest-neighbour index such as HNSW.</p>
</details>
