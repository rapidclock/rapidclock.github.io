---
title: B-Tree
description: The tree inside nearly every database and file system. Its nodes are as wide as a disk block, so a billion keys are only four or five steps away. Learn how it splits and merges, and how to read a database index with it in mind.
level: Intermediate
time: 50 min
prereqs:
  - /data-structures/trees/binary-search-tree/
  - /data-structures/foundations/cost/
next:
  - /data-structures/storage/lsm-tree/
  - /data-structures/trees/red-black-tree/
---

## The problem

A table with a million customers is stored on disk. Find customer 1,234,569.

A balanced [search tree](/data-structures/trees/binary-search-tree/) needs about 20 steps for a million keys. In memory that takes a microsecond or two. But on a disk, each step means reading from another place. A good SSD needs about 0.1 milliseconds for that, a spinning disk about 10. So 20 steps cost 2 ms on the one, and **a fifth of a second** on the other. For one customer.

(The list of all keys in order, with the place of each customer's record on the disk, is what a database calls an **index**. It lies next to the table like the index at the back of a book, and this page is about how to store it.)

Now look at what each step brings home. A disk does not hand out single bytes. It reads a whole **block**, usually 4,096 bytes. A node of a binary tree fills perhaps 32 of them. The remaining 4,064 bytes were read, paid for, and thrown away.

So the waste is not in the number of keys that we compare. It is in the number of *trips*. **We want a tree in which every trip is worth it.**

## Building the idea

### Step 1: Fill the block

If a whole block is read anyway, let it be full of keys. An entry with a key and an address takes 16 bytes, so 256 of them fit into one block.

A binary node asks one question, smaller or larger, and leaves you with half of the keys. A node with 256 keys splits the rest into 257 parts, and one trip tells you which part to go to.

| Levels | Binary tree reaches | With 256 keys in each node |
| --- | --- | --- |
| 1 | 1 | 256 |
| 2 | 3 | 66,048 |
| 3 | 7 | 17 million |
| 4 | 15 | 4 billion |

Finding the right gap *inside* a node still takes 8 comparisons. But those happen in memory, on data that has already arrived. Compared with the trip, they are free.

### Step 2: Keep all leaves on one level

How do you keep such a tree balanced? Rotating nodes with 256 keys is not attractive. There is a better way: do not let it get out of balance at all.

> Every leaf is on the same level. Always.

So a new key may never start a new level at the bottom. It has to go into a leaf that is already there. Take a small tree with up to four keys in a node:

```text
               [3       6       9       12]
             /      |       |       |       \
        [1 2]   [4 5]   [7 8]   [10 11]   [13 14 15 16]
```

To insert 17, search for it. You arrive in the last leaf. That one is full.

### Step 3: Split

Put it in anyway. Now the leaf has five keys, one too many. **The middle one, 15, moves up. The two halves become two nodes.**

```text
   13 14 15 16 17      →         15
                               /    \
                          [13 14]  [16 17]
```

Why up? The two new nodes need something between them, so that a search knows which way to go. The middle key is exactly that.

Now the node above has five keys: 3, 6, 9, 12, 15. Too many again. So split it as well. 9 moves up. But there is nothing above. So 9 becomes a **new root**:

```text
                         [9]
                    /           \
              [3 6]               [12 15]
            /   |   \            /    |    \
        [1 2] [4 5] [7 8]  [10 11] [13 14] [16 17]
```

The tree is one level taller, and it grew at the **top**. All leaves moved down together. That is the whole trick of a B-tree. A binary tree grows at the bottom, one branch at a time, and gets lopsided. This one cannot.

After a split, both halves have at least two keys. So every node except the root is always **at least half full**. That gives a promise for the height: with 256 keys per node, a billion keys need at most 5 levels.

### Step 4: Delete

Deleting is the same story backwards. A node must not have fewer than half of its keys, which is two in our example.

Remove 13 from the leaf `[13 14]`, when its right neighbour is `[16 17 18]`. One key is left, which is too few. The neighbour has one to spare. So **borrow**. It cannot be handed over directly, because 15 stands between them. 15 comes down, and 16 goes up in its place:

```text
         [12 15]                          [12 16]
        /   |   \            →           /   |   \
   [10 11] [14] [16 17 18]          [10 11] [14 15] [17 18]
```

If no neighbour can spare one, **merge**. Take the two poor nodes and the key between them from the parent, and make them one node. Now the parent has lost a key. If it has too few, repeat one level up. When the root loses its last key, it disappears, and the tree is one level lower.

What about a key that is not in a leaf, such as the 9 at the top? As in every search tree: replace it by the next larger key, which is always in a leaf, and remove that one there.

### Step 5: What databases change

Nearly every real one is a **B+ tree**, with two changes:

- **All data is in the leaves.** The upper nodes hold only copies of keys, as signposts. Without the data, far more signposts fit into a block, so the tree is lower.
- **Each leaf knows the next one.** To read everything from 1,000 to 2,000, go down once, and then walk along the leaves. No more climbing.

The upper levels are small. In a tree with 4,000 blocks, only 17 are not leaves. They stay in memory, and then finding a record takes **one** trip to the disk.

## What people get wrong

- **"B stands for binary."** It does not, and a B-tree is not binary. The inventors never said what it stands for.
- **"B-trees need fewer comparisons."** They need about as many as a balanced binary tree. They need fewer *trips*.
- **"They are only for disks."** Memory works in the same way on a smaller scale. A processor fetches 64 bytes at a time, and waits about a hundred steps for them. That is why Rust uses a B-tree for its ordered map in memory.
- **"An index makes queries faster, so add one for every column."** Each index is one more tree to change with every insertion. Reads get faster, and writes get slower.
- **"There is an index on city and age, so searching by age is fast."** Not if city comes first. See the second problem below.

## Try it yourself

{% include viz.html type="b-tree" %}

1. **Search** for 11. How many nodes did you look at? Which key would take only one?
2. **Insert** 17. Two splits, and a new level.
3. **Insert** 18, then **Delete** 13. That is the borrowing from Step 4.
4. **Delete** 4. Nobody can spare a key. Count how many merges follow.
5. **Delete** 9 from the root, and watch who takes its place.

## Operations and their cost

`m` is the number of keys in a node. A step is one node, which means one trip.

| Operation | Trips | Comparisons | Why |
| --- | --- | --- | --- |
| Search | `O(logₘ n)` | `O(log n)` | One node per level, and halving inside it. |
| Insert | `O(logₘ n)` | `O(m logₘ n)` | Down, and back up as far as it splits. Making room in a node shifts keys. |
| Delete | `O(logₘ n)` | `O(m logₘ n)` | The same with borrowing and merging. |
| Range of `k` keys | `O(logₘ n + k/m)` | `O(k)` | Down once, then leaf after leaf. |

Splits are rare. A leaf with 256 places is split once in at least 128 insertions. So nearly every insertion changes a single block.

Memory: nodes are between half full and full. With keys in random order, about 70 percent.

## Build it by hand

This is the plain B-tree, with keys in all nodes. The number of keys per node is a parameter, so that you can watch what it does.

### Build 1: The node and the tree

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from bisect import bisect_left


class Node:
    def __init__(self, keys: list[int], kids: list[Node]) -> None:
        self.keys = keys  # in order
        self.kids = kids  # none in a leaf, otherwise one more than there are keys


class BTree:
    def __init__(self, most: int) -> None:
        self.most = most  # keys in a node
        self.root = Node([], [])
        self.count = 0
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Node {
    keys: Vec<i64>,  // in order
    kids: Vec<Node>, // none in a leaf, otherwise one more than there are keys
}

struct BTree {
    most: usize, // keys in a node
    root: Node,
    count: usize,
}

fn new(most: usize) -> Self {
    BTree {
        most,
        root: Node {
            keys: vec![],
            kids: vec![],
        },
        count: 0,
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Node struct {
	keys []int   // in order
	kids []*Node // none in a leaf, otherwise one more than there are keys
}

type BTree struct {
	most  int // keys in a node
	root  *Node
	count int
}

func newBTree(most int) *BTree { return &BTree{most: most, root: &Node{}} }
```

</div>
</div>

The tree itself knows three things: how many keys may go into a node, where the root is, and how many keys there are in all. It starts with one empty leaf as its root.

### Build 2: Search

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def find(self, key: int) -> tuple[bool, int]:
    """Is it there, and how many nodes did we look at?"""
    node, looks = self.root, 1
    while True:
        i = bisect_left(node.keys, key)
        if i < len(node.keys) and node.keys[i] == key:
            return True, looks
        if not node.kids:
            return False, looks
        node = node.kids[i]  # the gap before keys[i]
        looks += 1
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Is it there, and how many nodes did we look at?
fn find(&self, key: i64) -> (bool, usize) {
    let (mut node, mut looks) = (&self.root, 1);
    loop {
        match node.keys.binary_search(&key) {
            Ok(_) => return (true, looks),
            Err(_) if node.kids.is_empty() => return (false, looks),
            Err(i) => node = &node.kids[i], // the gap before keys[i]
        }
        looks += 1;
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// find: is it there, and how many nodes did we look at?
func (t *BTree) find(key int) (bool, int) {
	node, looks := t.root, 1
	for {
		i, found := slices.BinarySearch(node.keys, key)
		if found || node.kids == nil {
			return found, looks
		}
		node = node.kids[i] // the gap before keys[i]
		looks++
	}
}
```

</div>
</div>

The library's binary search gives the place of the key, or the place where it would belong. **That second number is also the number of the gap**, and so the number of the child to go to.

### Build 3: Insert and split

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def insert(self, key: int) -> None:
    split = self._insert(self.root, key)
    if split:  # the root was split: the only way to grow taller
        middle, right = split
        self.root = Node([middle], [self.root, right])

def _insert(self, node: Node, key: int) -> tuple[int, Node] | None:
    """If `node` had to be split: the middle key, and the new node on its right."""
    i = bisect_left(node.keys, key)
    if i < len(node.keys) and node.keys[i] == key:
        return None
    if not node.kids:
        node.keys.insert(i, key)
        self.count += 1
    elif split := self._insert(node.kids[i], key):
        middle, right = split
        node.keys.insert(i, middle)
        node.kids.insert(i + 1, right)
    if len(node.keys) <= self.most:
        return None
    half = len(node.keys) // 2
    middle = node.keys[half]
    right = Node(node.keys[half + 1 :], node.kids[half + 1 :])
    del node.keys[half:], node.kids[half + 1 :]
    return middle, right
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn insert(&mut self, key: i64) {
    if let Some((middle, right)) = self.root.insert(key, self.most, &mut self.count) {
        // the root was split: the only way to grow taller
        let left = std::mem::replace(
            &mut self.root,
            Node {
                keys: vec![middle],
                kids: vec![],
            },
        );
        self.root.kids = vec![left, right];
    }
}

/// If this node had to be split: the middle key, and the new node on its right.
fn insert(&mut self, key: i64, most: usize, count: &mut usize) -> Option<(i64, Node)> {
    let Err(i) = self.keys.binary_search(&key) else {
        return None;
    };
    if self.kids.is_empty() {
        self.keys.insert(i, key);
        *count += 1;
    } else if let Some((middle, right)) = self.kids[i].insert(key, most, count) {
        self.keys.insert(i, middle);
        self.kids.insert(i + 1, right);
    }
    if self.keys.len() <= most {
        return None;
    }
    let half = self.keys.len() / 2;
    let kids = if self.kids.is_empty() {
        vec![]
    } else {
        self.kids.split_off(half + 1)
    };
    let right = Node {
        keys: self.keys.split_off(half + 1),
        kids,
    };
    Some((self.keys.pop().unwrap(), right))
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (t *BTree) insert(key int) {
	if middle, right := t.insertInto(t.root, key); right != nil {
		// the root was split: the only way to grow taller
		t.root = &Node{keys: []int{middle}, kids: []*Node{t.root, right}}
	}
}

// insertInto: if the node had to be split, the middle key and the new node on its right.
func (t *BTree) insertInto(node *Node, key int) (int, *Node) {
	i, found := slices.BinarySearch(node.keys, key)
	if found {
		return 0, nil
	}
	if node.kids == nil {
		node.keys = slices.Insert(node.keys, i, key)
		t.count++
	} else if middle, right := t.insertInto(node.kids[i], key); right != nil {
		node.keys = slices.Insert(node.keys, i, middle)
		node.kids = slices.Insert(node.kids, i+1, right)
	}
	if len(node.keys) <= t.most {
		return 0, nil
	}
	half := len(node.keys) / 2
	middle := node.keys[half]
	right := &Node{keys: slices.Clone(node.keys[half+1:])}
	node.keys = node.keys[:half]
	if node.kids != nil {
		right.kids = slices.Clone(node.kids[half+1:])
		node.kids = node.kids[:half+1]
	}
	return middle, right
}
```

</div>
</div>

A node reports to its parent whether it was split, and if so, what has to go up. The parent puts the middle key and the new node in, and may have to be split as well. If the root itself reports a split, a new root is made.

### Build 4: Delete

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def delete(self, key: int) -> None:
    self._delete(self.root, key)
    if not self.root.keys and self.root.kids:  # the root is empty: one level less
        self.root = self.root.kids[0]

def _delete(self, node: Node, key: int) -> None:
    i = bisect_left(node.keys, key)
    found = i < len(node.keys) and node.keys[i] == key
    if not node.kids:
        if found:
            node.keys.pop(i)
            self.count -= 1
        return
    if found:  # take the next larger key, which is in a leaf, and remove that
        leaf = node.kids[i + 1]
        while leaf.kids:
            leaf = leaf.kids[0]
        node.keys[i] = key = leaf.keys[0]
        i += 1
    self._delete(node.kids[i], key)
    if len(node.kids[i].keys) < self.most // 2:
        self._refill(node, i)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn delete(&mut self, key: i64) {
    self.root.delete(key, self.most, &mut self.count);
    if self.root.keys.is_empty() && !self.root.kids.is_empty() {
        self.root = self.root.kids.remove(0); // the root is empty: one level less
    }
}

fn delete(&mut self, mut key: i64, most: usize, count: &mut usize) {
    let at = self.keys.binary_search(&key);
    if self.kids.is_empty() {
        if let Ok(i) = at {
            self.keys.remove(i);
            *count -= 1;
        }
        return;
    }
    let i = match at {
        Err(i) => i,
        Ok(i) => {
            // take the next larger key, which is in a leaf, and remove that
            let mut leaf = &self.kids[i + 1];
            while !leaf.kids.is_empty() {
                leaf = &leaf.kids[0];
            }
            key = leaf.keys[0];
            self.keys[i] = key;
            i + 1
        }
    };
    self.kids[i].delete(key, most, count);
    if self.kids[i].keys.len() < most / 2 {
        self.refill(i, most / 2);
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (t *BTree) delete(key int) {
	t.deleteFrom(t.root, key)
	if len(t.root.keys) == 0 && t.root.kids != nil { // the root is empty: one level less
		t.root = t.root.kids[0]
	}
}

func (t *BTree) deleteFrom(node *Node, key int) {
	i, found := slices.BinarySearch(node.keys, key)
	if node.kids == nil {
		if found {
			node.keys = slices.Delete(node.keys, i, i+1)
			t.count--
		}
		return
	}
	if found { // take the next larger key, which is in a leaf, and remove that
		leaf := node.kids[i+1]
		for leaf.kids != nil {
			leaf = leaf.kids[0]
		}
		key = leaf.keys[0]
		node.keys[i] = key
		i++
	}
	t.deleteFrom(node.kids[i], key)
	if len(node.kids[i].keys) < t.most/2 {
		refill(node, i, t.most/2)
	}
}
```

</div>
</div>

### Build 5: Borrow or merge

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def _refill(self, node: Node, i: int) -> None:
    """Child i has too few keys. Borrow from a neighbour, or merge with one."""
    kid, least = node.kids[i], self.most // 2
    if i > 0 and len(node.kids[i - 1].keys) > least:
        left = node.kids[i - 1]
        kid.keys.insert(0, node.keys[i - 1])
        node.keys[i - 1] = left.keys.pop()
        if left.kids:
            kid.kids.insert(0, left.kids.pop())
    elif i + 1 < len(node.kids) and len(node.kids[i + 1].keys) > least:
        right = node.kids[i + 1]
        kid.keys.append(node.keys[i])
        node.keys[i] = right.keys.pop(0)
        if right.kids:
            kid.kids.append(right.kids.pop(0))
    else:
        i = max(i - 1, 0)  # merge children i and i + 1
        left, right = node.kids[i], node.kids.pop(i + 1)
        left.keys += [node.keys.pop(i)] + right.keys
        left.kids += right.kids
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Child i has too few keys. Borrow from a neighbour, or merge with one.
fn refill(&mut self, i: usize, least: usize) {
    if i > 0 && self.kids[i - 1].keys.len() > least {
        let left = &mut self.kids[i - 1];
        let (up, kid) = (left.keys.pop().unwrap(), left.kids.pop());
        let down = std::mem::replace(&mut self.keys[i - 1], up);
        self.kids[i].keys.insert(0, down);
        if let Some(kid) = kid {
            self.kids[i].kids.insert(0, kid);
        }
    } else if i + 1 < self.kids.len() && self.kids[i + 1].keys.len() > least {
        let right = &mut self.kids[i + 1];
        let up = right.keys.remove(0);
        let kid = if right.kids.is_empty() {
            None
        } else {
            Some(right.kids.remove(0))
        };
        let down = std::mem::replace(&mut self.keys[i], up);
        self.kids[i].keys.push(down);
        self.kids[i].kids.extend(kid);
    } else {
        let i = i.saturating_sub(1); // merge children i and i + 1
        let right = self.kids.remove(i + 1);
        let down = self.keys.remove(i);
        self.kids[i].keys.push(down);
        self.kids[i].keys.extend(right.keys);
        self.kids[i].kids.extend(right.kids);
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// refill: child i has too few keys. Borrow from a neighbour, or merge with one.
func refill(node *Node, i, least int) {
	kid := node.kids[i]
	if i > 0 && len(node.kids[i-1].keys) > least {
		left := node.kids[i-1]
		last := len(left.keys) - 1
		kid.keys = slices.Insert(kid.keys, 0, node.keys[i-1])
		node.keys[i-1], left.keys = left.keys[last], left.keys[:last]
		if left.kids != nil {
			kid.kids = slices.Insert(kid.kids, 0, left.kids[last+1])
			left.kids = left.kids[:last+1]
		}
	} else if i+1 < len(node.kids) && len(node.kids[i+1].keys) > least {
		right := node.kids[i+1]
		kid.keys = append(kid.keys, node.keys[i])
		node.keys[i] = right.keys[0]
		right.keys = slices.Delete(right.keys, 0, 1) // after reading it, not in the same line
		if right.kids != nil {
			kid.kids = append(kid.kids, right.kids[0])
			right.kids = slices.Delete(right.kids, 0, 1)
		}
	} else {
		i = max(i-1, 0) // merge children i and i + 1
		left, right := node.kids[i], node.kids[i+1]
		left.keys = append(append(left.keys, node.keys[i]), right.keys...)
		left.kids = append(left.kids, right.kids...)
		node.keys = slices.Delete(node.keys, i, i+1)
		node.kids = slices.Delete(node.kids, i+1, i+2)
	}
}
```

</div>
</div>

Borrowing moves **a child along with the key**. The neighbour's outermost child holds keys that belong between the two, so it has to come over too.

A warning from writing this page. In the Go version, these two steps were first in one line: `node.keys[i], right.keys = right.keys[0], slices.Delete(right.keys, 0, 1)`. Go does not say which comes first, reading the key or deleting it. The deletion came first, and key 16 was lost. It was found by comparing the output with the other two languages.

### Build 6: Print it row by row

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def rows(self) -> list[list[Node]]:
    rows = [[self.root]]
    while rows[-1][0].kids:
        rows.append([kid for node in rows[-1] for kid in node.kids])
    return rows

def show(self) -> str:
    return "  /  ".join(
        " ".join("[" + " ".join(map(str, node.keys)) + "]" for node in row)
        for row in self.rows()
    )
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn rows(&self) -> Vec<Vec<&Node>> {
    let mut rows = vec![vec![&self.root]];
    while !rows.last().unwrap()[0].kids.is_empty() {
        rows.push(
            rows.last()
                .unwrap()
                .iter()
                .flat_map(|node| &node.kids)
                .collect(),
        );
    }
    rows
}

fn show(&self) -> String {
    let node = |n: &&Node| {
        let keys: Vec<_> = n.keys.iter().map(i64::to_string).collect();
        format!("[{}]", keys.join(" "))
    };
    let row = |row: &Vec<&Node>| row.iter().map(node).collect::<Vec<_>>().join(" ");
    self.rows()
        .iter()
        .map(row)
        .collect::<Vec<_>>()
        .join("  /  ")
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (t *BTree) rows() [][]*Node {
	rows := [][]*Node{{t.root}}
	for {
		var below []*Node
		for _, node := range rows[len(rows)-1] {
			below = append(below, node.kids...)
		}
		if below == nil {
			return rows
		}
		rows = append(rows, below)
	}
}

func (t *BTree) show() string {
	var rows []string
	for _, row := range t.rows() {
		var nodes []string
		for _, node := range row {
			nodes = append(nodes, fmt.Sprint(node.keys))
		}
		rows = append(rows, strings.Join(nodes, " "))
	}
	return strings.Join(rows, "  /  ")
}
```

</div>
</div>
{% endraw %}

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
tree = BTree(most=4)
for key in range(1, 19):
    tree.insert(key)
    if key in (4, 5, 8, 16, 17, 18):
        print(f"insert {key}: {tree.show()}")
for key in (13, 4):
    tree.delete(key)
    print(f"delete {key}: {tree.show()}")
found, looks = tree.find(11)
print(f"find 11: found = {str(found).lower()}, looks = {looks}")

for most in (4, 32, 256):
    tree, x = BTree(most), 1
    for _ in range(100_000):
        x = x * 48271 % 2147483647
        tree.insert(x)
    rows = tree.rows()
    nodes = sum(map(len, rows))
    full = 100 * tree.count // (nodes * most)
    print(f"up to {most} keys: {len(rows)} levels, {nodes} nodes, {full}% full")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut tree = BTree::new(4);
for key in 1..19 {
    tree.insert(key);
    if [4, 5, 8, 16, 17, 18].contains(&key) {
        println!("insert {key}: {}", tree.show());
    }
}
for key in [13, 4] {
    tree.delete(key);
    println!("delete {key}: {}", tree.show());
}
let (found, looks) = tree.find(11);
println!("find 11: found = {found}, looks = {looks}");

for most in [4, 32, 256] {
    let (mut tree, mut x) = (BTree::new(most), 1);
    for _ in 0..100_000 {
        x = x * 48271 % 2147483647;
        tree.insert(x);
    }
    let rows = tree.rows();
    let nodes: usize = rows.iter().map(Vec::len).sum();
    let full = 100 * tree.count / (nodes * most);
    println!(
        "up to {most} keys: {} levels, {nodes} nodes, {full}% full",
        rows.len()
    );
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
tree := newBTree(4)
for key := 1; key < 19; key++ {
	tree.insert(key)
	if slices.Contains([]int{4, 5, 8, 16, 17, 18}, key) {
		fmt.Printf("insert %d: %s\n", key, tree.show())
	}
}
for _, key := range []int{13, 4} {
	tree.delete(key)
	fmt.Printf("delete %d: %s\n", key, tree.show())
}
found, looks := tree.find(11)
fmt.Printf("find 11: found = %t, looks = %d\n", found, looks)

for _, most := range []int{4, 32, 256} {
	tree, x := newBTree(most), 1
	for range 100_000 {
		x = x * 48271 % 2147483647
		tree.insert(x)
	}
	rows, nodes := tree.rows(), 0
	for _, row := range rows {
		nodes += len(row)
	}
	full := 100 * tree.count / (nodes * most)
	fmt.Printf("up to %d keys: %d levels, %d nodes, %d%% full\n", most, len(rows), nodes, full)
}
```

</div>
</div>

```text
insert 4: [1 2 3 4]
insert 5: [3]  /  [1 2] [4 5]
insert 8: [3 6]  /  [1 2] [4 5] [7 8]
insert 16: [3 6 9 12]  /  [1 2] [4 5] [7 8] [10 11] [13 14 15 16]
insert 17: [9]  /  [3 6] [12 15]  /  [1 2] [4 5] [7 8] [10 11] [13 14] [16 17]
insert 18: [9]  /  [3 6] [12 15]  /  [1 2] [4 5] [7 8] [10 11] [13 14] [16 17 18]
delete 13: [9]  /  [3 6] [12 16]  /  [1 2] [4 5] [7 8] [10 11] [14 15] [17 18]
delete 4: [6 9 12 16]  /  [1 2 3 5] [7 8] [10 11] [14 15] [17 18]
find 11: found = true, looks = 2
up to 4 keys: 9 levels, 36982 nodes, 67% full
up to 32 keys: 4 levels, 4550 nodes, 68% full
up to 256 keys: 3 levels, 525 nodes, 74% full
```

At 17, two nodes were split and the root was renewed. At `delete 13`, a key was borrowed. At `delete 4`, two merges in a row took away a whole level.

The last three lines hold the same 100,000 keys. With 4 keys per node there are 9 levels, and with 256 there are 3. On an SSD, that is the difference between 0.9 and 0.3 milliseconds.

**Break it on purpose.**

**Break 1: forget the children in a split.** The new node gets its keys, and no children.

```text
insert 17: [9]  /  [3 6] [12 15]  /  [1 2] [4 5] [7 8]
```

Splitting a leaf still works, because a leaf has no children. Only when an inner node is split for the first time, at key 17, do 10, 11, 13, 14, 16 and 17 disappear. **A test with ten keys would have passed.**

**Break 2: never refill.** Leave out the borrowing and merging, and delete 13, 14, 4 and 5.

```text
delete 13: [9]  /  [3 6] [12 15]  /  [1 2] [4 5] [7 8] [10 11] [14] [16 17 18]
delete 14: [9]  /  [3 6] [12 15]  /  [1 2] [4 5] [7 8] [10 11] [] [16 17 18]
delete 4: [9]  /  [3 6] [12 15]  /  [1 2] [5] [7 8] [10 11] [] [16 17 18]
delete 5: [9]  /  [3 6] [12 15]  /  [1 2] [] [7 8] [10 11] [] [16 17 18]
```

Every search still gives the right answer. But two leaves are empty, and each of them still costs a trip. Some databases do exactly this on purpose. Deleting is faster that way, and new keys will often fill the gap. They clean up later, when there is time.

**Break 3: feed it sorted keys.** Nothing is broken here, only the input is different.

```text
up to 4 keys: 10 levels, 49995 nodes, 50% full
up to 32 keys: 4 levels, 6249 nodes, 50% full
up to 256 keys: 3 levels, 782 nodes, 49% full
```

The nodes are only half full. When the last leaf is split, no key ever comes to its left half again. Order numbers and dates arrive like that all the time. So databases watch for it, and split the last leaf at its end, not in the middle.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from bisect import bisect_left


class Node:
    def __init__(self, keys: list[int], kids: list[Node]) -> None:
        self.keys = keys  # in order
        self.kids = kids  # none in a leaf, otherwise one more than there are keys


class BTree:
    def __init__(self, most: int) -> None:
        self.most = most  # keys in a node
        self.root = Node([], [])
        self.count = 0

    def find(self, key: int) -> tuple[bool, int]:
        """Is it there, and how many nodes did we look at?"""
        node, looks = self.root, 1
        while True:
            i = bisect_left(node.keys, key)
            if i < len(node.keys) and node.keys[i] == key:
                return True, looks
            if not node.kids:
                return False, looks
            node = node.kids[i]  # the gap before keys[i]
            looks += 1

    def insert(self, key: int) -> None:
        split = self._insert(self.root, key)
        if split:  # the root was split: the only way to grow taller
            middle, right = split
            self.root = Node([middle], [self.root, right])

    def _insert(self, node: Node, key: int) -> tuple[int, Node] | None:
        """If `node` had to be split: the middle key, and the new node on its right."""
        i = bisect_left(node.keys, key)
        if i < len(node.keys) and node.keys[i] == key:
            return None
        if not node.kids:
            node.keys.insert(i, key)
            self.count += 1
        elif split := self._insert(node.kids[i], key):
            middle, right = split
            node.keys.insert(i, middle)
            node.kids.insert(i + 1, right)
        if len(node.keys) <= self.most:
            return None
        half = len(node.keys) // 2
        middle = node.keys[half]
        right = Node(node.keys[half + 1 :], node.kids[half + 1 :])
        del node.keys[half:], node.kids[half + 1 :]
        return middle, right

    def delete(self, key: int) -> None:
        self._delete(self.root, key)
        if not self.root.keys and self.root.kids:  # the root is empty: one level less
            self.root = self.root.kids[0]

    def _delete(self, node: Node, key: int) -> None:
        i = bisect_left(node.keys, key)
        found = i < len(node.keys) and node.keys[i] == key
        if not node.kids:
            if found:
                node.keys.pop(i)
                self.count -= 1
            return
        if found:  # take the next larger key, which is in a leaf, and remove that
            leaf = node.kids[i + 1]
            while leaf.kids:
                leaf = leaf.kids[0]
            node.keys[i] = key = leaf.keys[0]
            i += 1
        self._delete(node.kids[i], key)
        if len(node.kids[i].keys) < self.most // 2:
            self._refill(node, i)

    def _refill(self, node: Node, i: int) -> None:
        """Child i has too few keys. Borrow from a neighbour, or merge with one."""
        kid, least = node.kids[i], self.most // 2
        if i > 0 and len(node.kids[i - 1].keys) > least:
            left = node.kids[i - 1]
            kid.keys.insert(0, node.keys[i - 1])
            node.keys[i - 1] = left.keys.pop()
            if left.kids:
                kid.kids.insert(0, left.kids.pop())
        elif i + 1 < len(node.kids) and len(node.kids[i + 1].keys) > least:
            right = node.kids[i + 1]
            kid.keys.append(node.keys[i])
            node.keys[i] = right.keys.pop(0)
            if right.kids:
                kid.kids.append(right.kids.pop(0))
        else:
            i = max(i - 1, 0)  # merge children i and i + 1
            left, right = node.kids[i], node.kids.pop(i + 1)
            left.keys += [node.keys.pop(i)] + right.keys
            left.kids += right.kids

    def rows(self) -> list[list[Node]]:
        rows = [[self.root]]
        while rows[-1][0].kids:
            rows.append([kid for node in rows[-1] for kid in node.kids])
        return rows

    def show(self) -> str:
        return "  /  ".join(
            " ".join("[" + " ".join(map(str, node.keys)) + "]" for node in row)
            for row in self.rows()
        )


if __name__ == "__main__":
    tree = BTree(most=4)
    for key in range(1, 19):
        tree.insert(key)
        if key in (4, 5, 8, 16, 17, 18):
            print(f"insert {key}: {tree.show()}")
    for key in (13, 4):
        tree.delete(key)
        print(f"delete {key}: {tree.show()}")
    found, looks = tree.find(11)
    print(f"find 11: found = {str(found).lower()}, looks = {looks}")

    for most in (4, 32, 256):
        tree, x = BTree(most), 1
        for _ in range(100_000):
            x = x * 48271 % 2147483647
            tree.insert(x)
        rows = tree.rows()
        nodes = sum(map(len, rows))
        full = 100 * tree.count // (nodes * most)
        print(f"up to {most} keys: {len(rows)} levels, {nodes} nodes, {full}% full")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Node {
    keys: Vec<i64>,  // in order
    kids: Vec<Node>, // none in a leaf, otherwise one more than there are keys
}

struct BTree {
    most: usize, // keys in a node
    root: Node,
    count: usize,
}

impl BTree {
    fn new(most: usize) -> Self {
        BTree {
            most,
            root: Node {
                keys: vec![],
                kids: vec![],
            },
            count: 0,
        }
    }

    /// Is it there, and how many nodes did we look at?
    fn find(&self, key: i64) -> (bool, usize) {
        let (mut node, mut looks) = (&self.root, 1);
        loop {
            match node.keys.binary_search(&key) {
                Ok(_) => return (true, looks),
                Err(_) if node.kids.is_empty() => return (false, looks),
                Err(i) => node = &node.kids[i], // the gap before keys[i]
            }
            looks += 1;
        }
    }

    fn insert(&mut self, key: i64) {
        if let Some((middle, right)) = self.root.insert(key, self.most, &mut self.count) {
            // the root was split: the only way to grow taller
            let left = std::mem::replace(
                &mut self.root,
                Node {
                    keys: vec![middle],
                    kids: vec![],
                },
            );
            self.root.kids = vec![left, right];
        }
    }

    fn delete(&mut self, key: i64) {
        self.root.delete(key, self.most, &mut self.count);
        if self.root.keys.is_empty() && !self.root.kids.is_empty() {
            self.root = self.root.kids.remove(0); // the root is empty: one level less
        }
    }

    fn rows(&self) -> Vec<Vec<&Node>> {
        let mut rows = vec![vec![&self.root]];
        while !rows.last().unwrap()[0].kids.is_empty() {
            rows.push(
                rows.last()
                    .unwrap()
                    .iter()
                    .flat_map(|node| &node.kids)
                    .collect(),
            );
        }
        rows
    }

    fn show(&self) -> String {
        let node = |n: &&Node| {
            let keys: Vec<_> = n.keys.iter().map(i64::to_string).collect();
            format!("[{}]", keys.join(" "))
        };
        let row = |row: &Vec<&Node>| row.iter().map(node).collect::<Vec<_>>().join(" ");
        self.rows()
            .iter()
            .map(row)
            .collect::<Vec<_>>()
            .join("  /  ")
    }
}

impl Node {
    /// If this node had to be split: the middle key, and the new node on its right.
    fn insert(&mut self, key: i64, most: usize, count: &mut usize) -> Option<(i64, Node)> {
        let Err(i) = self.keys.binary_search(&key) else {
            return None;
        };
        if self.kids.is_empty() {
            self.keys.insert(i, key);
            *count += 1;
        } else if let Some((middle, right)) = self.kids[i].insert(key, most, count) {
            self.keys.insert(i, middle);
            self.kids.insert(i + 1, right);
        }
        if self.keys.len() <= most {
            return None;
        }
        let half = self.keys.len() / 2;
        let kids = if self.kids.is_empty() {
            vec![]
        } else {
            self.kids.split_off(half + 1)
        };
        let right = Node {
            keys: self.keys.split_off(half + 1),
            kids,
        };
        Some((self.keys.pop().unwrap(), right))
    }

    fn delete(&mut self, mut key: i64, most: usize, count: &mut usize) {
        let at = self.keys.binary_search(&key);
        if self.kids.is_empty() {
            if let Ok(i) = at {
                self.keys.remove(i);
                *count -= 1;
            }
            return;
        }
        let i = match at {
            Err(i) => i,
            Ok(i) => {
                // take the next larger key, which is in a leaf, and remove that
                let mut leaf = &self.kids[i + 1];
                while !leaf.kids.is_empty() {
                    leaf = &leaf.kids[0];
                }
                key = leaf.keys[0];
                self.keys[i] = key;
                i + 1
            }
        };
        self.kids[i].delete(key, most, count);
        if self.kids[i].keys.len() < most / 2 {
            self.refill(i, most / 2);
        }
    }

    /// Child i has too few keys. Borrow from a neighbour, or merge with one.
    fn refill(&mut self, i: usize, least: usize) {
        if i > 0 && self.kids[i - 1].keys.len() > least {
            let left = &mut self.kids[i - 1];
            let (up, kid) = (left.keys.pop().unwrap(), left.kids.pop());
            let down = std::mem::replace(&mut self.keys[i - 1], up);
            self.kids[i].keys.insert(0, down);
            if let Some(kid) = kid {
                self.kids[i].kids.insert(0, kid);
            }
        } else if i + 1 < self.kids.len() && self.kids[i + 1].keys.len() > least {
            let right = &mut self.kids[i + 1];
            let up = right.keys.remove(0);
            let kid = if right.kids.is_empty() {
                None
            } else {
                Some(right.kids.remove(0))
            };
            let down = std::mem::replace(&mut self.keys[i], up);
            self.kids[i].keys.push(down);
            self.kids[i].kids.extend(kid);
        } else {
            let i = i.saturating_sub(1); // merge children i and i + 1
            let right = self.kids.remove(i + 1);
            let down = self.keys.remove(i);
            self.kids[i].keys.push(down);
            self.kids[i].keys.extend(right.keys);
            self.kids[i].kids.extend(right.kids);
        }
    }
}

fn main() {
    let mut tree = BTree::new(4);
    for key in 1..19 {
        tree.insert(key);
        if [4, 5, 8, 16, 17, 18].contains(&key) {
            println!("insert {key}: {}", tree.show());
        }
    }
    for key in [13, 4] {
        tree.delete(key);
        println!("delete {key}: {}", tree.show());
    }
    let (found, looks) = tree.find(11);
    println!("find 11: found = {found}, looks = {looks}");

    for most in [4, 32, 256] {
        let (mut tree, mut x) = (BTree::new(most), 1);
        for _ in 0..100_000 {
            x = x * 48271 % 2147483647;
            tree.insert(x);
        }
        let rows = tree.rows();
        let nodes: usize = rows.iter().map(Vec::len).sum();
        let full = 100 * tree.count / (nodes * most);
        println!(
            "up to {most} keys: {} levels, {nodes} nodes, {full}% full",
            rows.len()
        );
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"slices"
	"strings"
)

type Node struct {
	keys []int   // in order
	kids []*Node // none in a leaf, otherwise one more than there are keys
}

type BTree struct {
	most  int // keys in a node
	root  *Node
	count int
}

func newBTree(most int) *BTree { return &BTree{most: most, root: &Node{}} }

// find: is it there, and how many nodes did we look at?
func (t *BTree) find(key int) (bool, int) {
	node, looks := t.root, 1
	for {
		i, found := slices.BinarySearch(node.keys, key)
		if found || node.kids == nil {
			return found, looks
		}
		node = node.kids[i] // the gap before keys[i]
		looks++
	}
}

func (t *BTree) insert(key int) {
	if middle, right := t.insertInto(t.root, key); right != nil {
		// the root was split: the only way to grow taller
		t.root = &Node{keys: []int{middle}, kids: []*Node{t.root, right}}
	}
}

// insertInto: if the node had to be split, the middle key and the new node on its right.
func (t *BTree) insertInto(node *Node, key int) (int, *Node) {
	i, found := slices.BinarySearch(node.keys, key)
	if found {
		return 0, nil
	}
	if node.kids == nil {
		node.keys = slices.Insert(node.keys, i, key)
		t.count++
	} else if middle, right := t.insertInto(node.kids[i], key); right != nil {
		node.keys = slices.Insert(node.keys, i, middle)
		node.kids = slices.Insert(node.kids, i+1, right)
	}
	if len(node.keys) <= t.most {
		return 0, nil
	}
	half := len(node.keys) / 2
	middle := node.keys[half]
	right := &Node{keys: slices.Clone(node.keys[half+1:])}
	node.keys = node.keys[:half]
	if node.kids != nil {
		right.kids = slices.Clone(node.kids[half+1:])
		node.kids = node.kids[:half+1]
	}
	return middle, right
}

func (t *BTree) delete(key int) {
	t.deleteFrom(t.root, key)
	if len(t.root.keys) == 0 && t.root.kids != nil { // the root is empty: one level less
		t.root = t.root.kids[0]
	}
}

func (t *BTree) deleteFrom(node *Node, key int) {
	i, found := slices.BinarySearch(node.keys, key)
	if node.kids == nil {
		if found {
			node.keys = slices.Delete(node.keys, i, i+1)
			t.count--
		}
		return
	}
	if found { // take the next larger key, which is in a leaf, and remove that
		leaf := node.kids[i+1]
		for leaf.kids != nil {
			leaf = leaf.kids[0]
		}
		key = leaf.keys[0]
		node.keys[i] = key
		i++
	}
	t.deleteFrom(node.kids[i], key)
	if len(node.kids[i].keys) < t.most/2 {
		refill(node, i, t.most/2)
	}
}

// refill: child i has too few keys. Borrow from a neighbour, or merge with one.
func refill(node *Node, i, least int) {
	kid := node.kids[i]
	if i > 0 && len(node.kids[i-1].keys) > least {
		left := node.kids[i-1]
		last := len(left.keys) - 1
		kid.keys = slices.Insert(kid.keys, 0, node.keys[i-1])
		node.keys[i-1], left.keys = left.keys[last], left.keys[:last]
		if left.kids != nil {
			kid.kids = slices.Insert(kid.kids, 0, left.kids[last+1])
			left.kids = left.kids[:last+1]
		}
	} else if i+1 < len(node.kids) && len(node.kids[i+1].keys) > least {
		right := node.kids[i+1]
		kid.keys = append(kid.keys, node.keys[i])
		node.keys[i] = right.keys[0]
		right.keys = slices.Delete(right.keys, 0, 1) // after reading it, not in the same line
		if right.kids != nil {
			kid.kids = append(kid.kids, right.kids[0])
			right.kids = slices.Delete(right.kids, 0, 1)
		}
	} else {
		i = max(i-1, 0) // merge children i and i + 1
		left, right := node.kids[i], node.kids[i+1]
		left.keys = append(append(left.keys, node.keys[i]), right.keys...)
		left.kids = append(left.kids, right.kids...)
		node.keys = slices.Delete(node.keys, i, i+1)
		node.kids = slices.Delete(node.kids, i+1, i+2)
	}
}

func (t *BTree) rows() [][]*Node {
	rows := [][]*Node{{t.root}}
	for {
		var below []*Node
		for _, node := range rows[len(rows)-1] {
			below = append(below, node.kids...)
		}
		if below == nil {
			return rows
		}
		rows = append(rows, below)
	}
}

func (t *BTree) show() string {
	var rows []string
	for _, row := range t.rows() {
		var nodes []string
		for _, node := range row {
			nodes = append(nodes, fmt.Sprint(node.keys))
		}
		rows = append(rows, strings.Join(nodes, " "))
	}
	return strings.Join(rows, "  /  ")
}

func main() {
	tree := newBTree(4)
	for key := 1; key < 19; key++ {
		tree.insert(key)
		if slices.Contains([]int{4, 5, 8, 16, 17, 18}, key) {
			fmt.Printf("insert %d: %s\n", key, tree.show())
		}
	}
	for _, key := range []int{13, 4} {
		tree.delete(key)
		fmt.Printf("delete %d: %s\n", key, tree.show())
	}
	found, looks := tree.find(11)
	fmt.Printf("find 11: found = %t, looks = %d\n", found, looks)

	for _, most := range []int{4, 32, 256} {
		tree, x := newBTree(most), 1
		for range 100_000 {
			x = x * 48271 % 2147483647
			tree.insert(x)
		}
		rows, nodes := tree.rows(), 0
		for _, row := range rows {
			nodes += len(row)
		}
		full := 100 * tree.count / (nodes * most)
		fmt.Printf("up to %d keys: %d levels, %d nodes, %d%% full\n", most, len(rows), nodes, full)
	}
}
```

</div>
</div>
{% endraw %}

## In your standard library

| | What there is | Use it for |
| --- | --- | --- |
| Python | `sqlite3`, a complete database in one file. Every table and every index in it is a B-tree. | Ordered data on disk |
| Rust | `BTreeMap` and `BTreeSet`, with up to 11 keys in a node | Ordered data in memory |
| Go | Nothing. A sorted slice, or a package. | |

SQLite tells you how it will look something up. Put `EXPLAIN QUERY PLAN` in front of a query:

```text
SELECT name FROM people WHERE city = 'Oslo' AND age = 30
    without an index:              SCAN people
    with an index on (city, age):  SEARCH people USING INDEX by_city_age (city=? AND age=?)
```

`SCAN` reads the whole table. `SEARCH` goes down a tree. Knowing the difference between these two words solves most problems with slow queries.

## Put it to work

### An index in a file

*A million records, sorted by key. Write an index to disk with which any of them can be found in three reads.*

If all entries are known and sorted, you need no splitting. Build the tree **from the bottom up**. Write the leaves one after the other, each full. While doing so, note the smallest key of each block. Those notes are the entries of the level above. Repeat until everything fits into one block. That is the root.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
import tempfile
from bisect import bisect_left, bisect_right
from struct import iter_unpack, pack

BLOCK = 4096  # what a disk reads at once
FITS = BLOCK // 16  # an entry is two numbers of 8 bytes


def write_index(file, entries: list[tuple[int, int]]) -> int:
    """Write blocks from the bottom up. Returns the number of the root block."""
    blocks = 0
    while True:
        above = []
        for i in range(0, len(entries), FITS):
            part = entries[i : i + FITS]
            data = b"".join(pack("<QQ", *entry) for entry in part)  # two numbers, 8 bytes each
            file.write(data.ljust(BLOCK, b"\xff"))  # fill up with a key larger than all others
            above.append((part[0][0], blocks))  # smallest key inside, and where it is
            blocks += 1
        if len(above) == 1:
            return blocks - 1
        entries = above


class Reader:
    def __init__(self, file) -> None:
        self.file, self.reads = file, 0

    def block(self, number: int) -> list[tuple[int, int]]:
        self.reads += 1
        self.file.seek(number * BLOCK)
        return list(iter_unpack("<QQ", self.file.read(BLOCK)))


def by_tree(reader: Reader, root: int, levels: int, key: int) -> int | None:
    number = root
    for _ in range(levels - 1):
        entries = reader.block(number)
        after = bisect_right(entries, key, key=lambda e: e[0])  # the first larger key
        number = entries[max(after - 1, 0)][1]  # below the smallest key: go left
    entries = reader.block(number)
    i = bisect_left(entries, key, key=lambda e: e[0])
    return entries[i][1] if i < len(entries) and entries[i][0] == key else None


def by_halving(reader: Reader, leaves: int, key: int) -> int | None:
    low, high = 0, leaves - 1
    while low <= high:
        middle = (low + high) // 2
        entries = reader.block(middle)
        if key < entries[0][0]:
            high = middle - 1
        elif key > entries[-1][0]:
            low = middle + 1
        else:
            return dict(entries).get(key)
    return None


if __name__ == "__main__":
    records = [(3 * i, i) for i in range(1_000_000)]  # the key, and where its record is
    with tempfile.TemporaryFile() as file:
        root = write_index(file, records)
        leaves = (len(records) + FITS - 1) // FITS  # divided, and rounded up
        print(f"{root + 1} blocks, of which {leaves} are leaves")
        for key in (1_234_567, 1_234_569):
            reader = Reader(file)
            found = by_tree(reader, root, 3, key)
            print(f"{key} by the tree: {found}, {reader.reads} reads")
            reader = Reader(file)
            found = by_halving(reader, leaves, key)
            print(f"{key} by halving:  {found}, {reader.reads} reads")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::fs::File;
use std::io::{BufWriter, Read, Result, Seek, SeekFrom, Write};

const BLOCK: usize = 4096; // what a disk reads at once
const FITS: usize = BLOCK / 16; // an entry is two numbers of 8 bytes

type Entry = (u64, u64);

/// Write blocks from the bottom up. Returns the number of the root block.
fn write_index(file: &File, mut entries: Vec<Entry>) -> Result<u64> {
    let mut out = BufWriter::new(file);
    let mut blocks = 0;
    loop {
        let mut above = Vec::new();
        for part in entries.chunks(FITS) {
            let mut data = Vec::with_capacity(BLOCK);
            for (key, value) in part {
                data.extend(key.to_le_bytes());
                data.extend(value.to_le_bytes());
            }
            data.resize(BLOCK, 0xff); // fill up with a key larger than all others
            out.write_all(&data)?;
            above.push((part[0].0, blocks)); // smallest key inside, and where it is
            blocks += 1;
        }
        if above.len() == 1 {
            out.flush()?;
            return Ok(blocks - 1);
        }
        entries = above;
    }
}

struct Reader<'a> {
    file: &'a File,
    reads: u32,
}

impl Reader<'_> {
    fn block(&mut self, number: u64) -> Result<Vec<Entry>> {
        self.reads += 1;
        let mut data = [0; BLOCK];
        self.file.seek(SeekFrom::Start(number * BLOCK as u64))?;
        self.file.read_exact(&mut data)?;
        let number = |bytes: &[u8]| u64::from_le_bytes(bytes.try_into().unwrap());
        Ok(data
            .chunks(16)
            .map(|e| (number(&e[..8]), number(&e[8..])))
            .collect())
    }
}

fn by_tree(reader: &mut Reader, root: u64, levels: u32, key: u64) -> Result<Option<u64>> {
    let mut number = root;
    for _ in 1..levels {
        let entries = reader.block(number)?;
        let after = entries.partition_point(|e| e.0 <= key); // the first larger key
        number = entries[after.max(1) - 1].1; // below the smallest key: go left
    }
    let entries = reader.block(number)?;
    Ok(entries
        .binary_search_by_key(&key, |e| e.0)
        .ok()
        .map(|i| entries[i].1))
}

fn by_halving(reader: &mut Reader, leaves: u64, key: u64) -> Result<Option<u64>> {
    let (mut low, mut high) = (0, leaves);
    while low < high {
        let middle = (low + high - 1) / 2;
        let entries = reader.block(middle)?;
        if key < entries[0].0 {
            high = middle;
        } else if key > entries[FITS - 1].0 {
            low = middle + 1;
        } else {
            return Ok(entries.iter().find(|e| e.0 == key).map(|e| e.1));
        }
    }
    Ok(None)
}

fn main() -> Result<()> {
    // the key, and where its record is
    let records: Vec<Entry> = (0..1_000_000).map(|i| (3 * i, i)).collect();
    let leaves = records.len().div_ceil(FITS) as u64;
    let path = std::env::temp_dir().join(format!("index-{}.bin", std::process::id()));
    let file = File::options()
        .read(true)
        .write(true)
        .create_new(true)
        .open(&path)?;
    let root = write_index(&file, records)?;
    println!("{} blocks, of which {leaves} are leaves", root + 1);
    let word = |found: Option<u64>| found.map_or("None".to_string(), |v| v.to_string());
    for key in [1_234_567, 1_234_569] {
        let mut reader = Reader {
            file: &file,
            reads: 0,
        };
        let found = by_tree(&mut reader, root, 3, key)?;
        println!("{key} by the tree: {}, {} reads", word(found), reader.reads);
        let mut reader = Reader {
            file: &file,
            reads: 0,
        };
        let found = by_halving(&mut reader, leaves, key)?;
        println!("{key} by halving:  {}, {} reads", word(found), reader.reads);
    }
    std::fs::remove_file(path)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"bufio"
	"encoding/binary"
	"fmt"
	"log"
	"os"
	"sort"
)

const (
	block = 4096       // what a disk reads at once
	fits  = block / 16 // an entry is two numbers of 8 bytes
)

type Entry struct{ key, value uint64 }

// writeIndex writes blocks from the bottom up. It returns the number of the root block.
func writeIndex(file *os.File, entries []Entry) (uint64, error) {
	out := bufio.NewWriterSize(file, 1<<20)
	for blocks := uint64(0); ; {
		var above []Entry
		for len(entries) > 0 {
			part := entries[:min(fits, len(entries))]
			entries = entries[len(part):]
			data := make([]byte, 0, block)
			for _, e := range part {
				data = binary.LittleEndian.AppendUint64(data, e.key)
				data = binary.LittleEndian.AppendUint64(data, e.value)
			}
			for len(data) < block { // fill up with a key larger than all others
				data = append(data, 0xff)
			}
			out.Write(data)
			above = append(above, Entry{part[0].key, blocks}) // smallest key, and where it is
			blocks++
		}
		if len(above) == 1 {
			return blocks - 1, out.Flush() // reports any earlier error as well
		}
		entries = above
	}
}

type Reader struct {
	file  *os.File
	reads int
}

func (r *Reader) block(number uint64) []Entry {
	r.reads++
	data := make([]byte, block)
	if _, err := r.file.ReadAt(data, int64(number*block)); err != nil {
		log.Fatal(err)
	}
	entries := make([]Entry, fits)
	for i := range entries {
		entries[i].key = binary.LittleEndian.Uint64(data[16*i:])
		entries[i].value = binary.LittleEndian.Uint64(data[16*i+8:])
	}
	return entries
}

func lookUp(entries []Entry, key uint64) string {
	i := sort.Search(fits, func(i int) bool { return entries[i].key >= key })
	if i < fits && entries[i].key == key {
		return fmt.Sprint(entries[i].value)
	}
	return "None"
}

func byTree(r *Reader, root uint64, levels int, key uint64) string {
	number := root
	for range levels - 1 {
		entries := r.block(number)
		after := sort.Search(fits, func(i int) bool { return entries[i].key > key }) // the first larger key
		number = entries[max(after-1, 0)].value                                      // below the smallest key: go left
	}
	return lookUp(r.block(number), key)
}

func byHalving(r *Reader, leaves int, key uint64) string {
	low, high := 0, leaves-1
	for low <= high {
		middle := (low + high) / 2
		entries := r.block(uint64(middle))
		switch {
		case key < entries[0].key:
			high = middle - 1
		case key > entries[fits-1].key:
			low = middle + 1
		default:
			return lookUp(entries, key)
		}
	}
	return "None"
}

func main() {
	records := make([]Entry, 1_000_000) // the key, and where its record is
	for i := range records {
		records[i] = Entry{uint64(3 * i), uint64(i)}
	}
	leaves := (len(records) + fits - 1) / fits
	file, err := os.CreateTemp("", "index-*.bin")
	if err != nil {
		log.Fatal(err)
	}
	defer os.Remove(file.Name())
	root, err := writeIndex(file, records)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Printf("%d blocks, of which %d are leaves\n", root+1, leaves)
	for _, key := range []uint64{1_234_567, 1_234_569} {
		r := &Reader{file: file}
		found := byTree(r, root, 3, key)
		fmt.Printf("%d by the tree: %s, %d reads\n", key, found, r.reads)
		r = &Reader{file: file}
		found = byHalving(r, leaves, key)
		fmt.Printf("%d by halving:  %s, %d reads\n", key, found, r.reads)
	}
}
```

</div>
</div>

```text
3924 blocks, of which 3907 are leaves
1234567 by the tree: None, 3 reads
1234567 by halving:  None, 12 reads
1234569 by the tree: 411523, 3 reads
1234569 by halving:  411523, 12 reads
```

3,907 leaves need 16 blocks above them, and one root. The same file can also be searched by halving, as in a sorted array. That takes 12 reads and not 3. And the more often you search, the bigger the difference: the 17 upper blocks take 68 KB. Keep them in memory, and the tree needs one read.

Two details decide whether this works for every key. The last block of a row is rarely full, so the rest is filled with bytes of 255. Read as numbers, they are larger than any real key, and the halving never stops among them. With zeros, it would. And a key smaller than all others has no signpost to its left. The program then goes to the first child, and finds out there that the key does not exist.

This is a small B+ tree, and close to what databases do for `CREATE INDEX` on a full table: sort first, then write from the bottom up.

### Does the order of columns matter?

*A database has an index on (city, age). Which questions can it answer quickly?*

An index on two columns is a B-tree whose keys are **pairs**, sorted like words in a dictionary: by city first, and by age within the same city. The entries for one city are all together. So are those for one city and one age. But those for one age are spread over all cities.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from bisect import bisect_left

CITIES = ["Bergen", "Lima", "Oslo", "Perth", "Quito"]


def index_on_city_and_age(people):
    return sorted((city, age, number) for number, (city, age) in enumerate(people))


def between(index, low, high):
    """The part of the index from `low` up to, but not including, `high`."""
    return index[bisect_left(index, low) : bisect_left(index, high)]


if __name__ == "__main__":
    people, x = [], 1
    for _ in range(100_000):
        x = x * 48271 % 2147483647
        people.append((CITIES[x % 5], 18 + x // 5 % 60))
    index = index_on_city_and_age(people)

    part = between(index, ("Oslo",), ("Oslo\0",))  # "Oslo\0" is the very next text after "Oslo"
    print(f"in Oslo:             looked at {len(part)}, found {len(part)}")

    part = between(index, ("Oslo", 30), ("Oslo", 31))
    print(f"in Oslo, aged 30:    looked at {len(part)}, found {len(part)}")

    found = [row for row in index if row[1] == 30]
    print(f"aged 30, any city:   looked at {len(index)}, found {len(found)}")

    part = between(index, ("Oslo", 30), ("Oslo", 40))
    print(f"in Oslo, aged 30-39: looked at {len(part)}, found {len(part)}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeSet;

const CITIES: [&str; 5] = ["Bergen", "Lima", "Oslo", "Perth", "Quito"];

type Row = (&'static str, u32, usize); // city, age, number of the person

fn main() {
    let (mut index, mut x) = (BTreeSet::<Row>::new(), 1u64);
    for number in 0..100_000 {
        x = x * 48271 % 2147483647;
        index.insert((CITIES[x as usize % 5], 18 + (x / 5 % 60) as u32, number));
    }

    let part = index.range(("Oslo", 0, 0)..("Oslo", u32::MAX, 0)).count();
    println!("in Oslo:             looked at {part}, found {part}");

    let part = index.range(("Oslo", 30, 0)..("Oslo", 31, 0)).count();
    println!("in Oslo, aged 30:    looked at {part}, found {part}");

    let found = index.iter().filter(|row| row.1 == 30).count();
    println!(
        "aged 30, any city:   looked at {}, found {found}",
        index.len()
    );

    let part = index.range(("Oslo", 30, 0)..("Oslo", 40, 0)).count();
    println!("in Oslo, aged 30-39: looked at {part}, found {part}");
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"cmp"
	"fmt"
	"slices"
)

var cities = []string{"Bergen", "Lima", "Oslo", "Perth", "Quito"}

type Row struct {
	city string
	age  int
}

func compare(a, b Row) int {
	return cmp.Or(cmp.Compare(a.city, b.city), cmp.Compare(a.age, b.age))
}

// between returns the part of the index from low up to, but not including, high.
func between(index []Row, low, high Row) []Row {
	from, _ := slices.BinarySearchFunc(index, low, compare)
	to, _ := slices.BinarySearchFunc(index, high, compare)
	return index[from:to]
}

func main() {
	var index []Row
	x := 1
	for range 100_000 {
		x = x * 48271 % 2147483647
		index = append(index, Row{cities[x%5], 18 + x/5%60})
	}
	slices.SortFunc(index, compare)

	part := len(between(index, Row{"Oslo", 0}, Row{"Oslo\x00", 0}))
	fmt.Printf("in Oslo:             looked at %d, found %d\n", part, part)

	part = len(between(index, Row{"Oslo", 30}, Row{"Oslo", 31}))
	fmt.Printf("in Oslo, aged 30:    looked at %d, found %d\n", part, part)

	found := 0
	for _, row := range index {
		if row.age == 30 {
			found++
		}
	}
	fmt.Printf("aged 30, any city:   looked at %d, found %d\n", len(index), found)

	part = len(between(index, Row{"Oslo", 30}, Row{"Oslo", 40}))
	fmt.Printf("in Oslo, aged 30-39: looked at %d, found %d\n", part, part)
}
```

</div>
</div>

```text
in Oslo:             looked at 19943, found 19943
in Oslo, aged 30:    looked at 308, found 308
aged 30, any city:   looked at 100000, found 1646
in Oslo, aged 30-39: looked at 3231, found 3231
```

"Aged 30" had to look at everything, although the index contains the age. It is like looking in a phone book for everyone with the first name Kari.

So: **an index on (A, B) helps with questions about A, and about A and B, and not with questions about B alone.** In the last line, city is fixed and age is a range. That works as well. The other way round, with a range first and a fixed value after it, only the range can be used. So put columns that you compare with `=` first, and the range last.

SQLite agrees: with the index on (city, age), it reports `SEARCH` for a query on the city, and `SCAN` for one on the age.

## Where it is used

- **PostgreSQL, MySQL, SQLite, Oracle, SQL Server.** When a database says "index", it means a B+ tree unless it says otherwise. The blocks have 8 KB in PostgreSQL, 16 KB in MySQL and 4 KB in SQLite.
- **File systems.** NTFS, APFS, Btrfs and XFS keep directories, or the places of files, in B-trees.
- **Rust's** `BTreeMap`.
- **Key-value stores** such as LMDB. Others, such as RocksDB, chose the [LSM tree](/data-structures/storage/lsm-tree/).

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Ordered data that does not fit in memory.
- Many reads: single keys, ranges, and results in order.
- An ordered map in memory, in Rust or from a good package.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Far more writes than reads. An LSM tree writes faster.
- You only ever ask for exact keys, in memory. Use a hash table.
- A few thousand entries. A sorted array is simpler.

</div>
</div>

## Drawbacks

- **Every change is a write somewhere in the middle.** To change 50 bytes, a whole block has to be written, and first a note in a log, in case the power fails halfway.
- **Random keys are hard on it.** If keys are random, such as UUIDs, each insertion hits a different leaf. Once the leaves no longer fit in memory, every insertion needs a read. Keys that grow with time avoid that.
- **Empty space.** About 30 percent of each node is unused.
- **Many writers at once** need care, since a split changes three nodes. Real implementations have elaborate rules for locking.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Mostly writes | [LSM tree](/data-structures/storage/lsm-tree/) | Collects changes and writes them in one go. |
| Exact lookups in memory | [Hash table](/data-structures/hashing/hash-table/) | `O(1)`. |
| Ordered, in memory, with nodes that must not move | [Red-black tree](/data-structures/trees/red-black-tree/) | Every key has a node of its own. |
| Data that never changes | A sorted file with one level of signposts | No free space, no splitting. |
| Places on a map | [k-d tree](/data-structures/trees/k-d-tree/) or its relatives | A B-tree has only one order. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "50 million rows", and "from … to …" | An index on a disk. |
| "sorted by date, page 3" | Begin somewhere, and read on in order. |
| "it does not fit into memory", and mostly reading | Few reads, with a lot in each of them. |

**Change one sentence.** "The shop has 40,000 articles, and every click reads some of them." A B-tree. "Store every click of every visitor." That is mostly writing, and a case for an [LSM tree](/data-structures/storage/lsm-tree/).

**The question that decides.** How many times does it have to go to the disk for one answer? In memory, you count steps. Here, you count reads.

## Check yourself

<details class="check">
<summary>Each node holds up to 100 keys. How many keys can a tree with three levels hold at most?</summary>
<p>1 + 101 + 101 × 101 = 10,303 nodes with 100 keys each: about a million.</p>
</details>

<details class="check">
<summary>Why does the middle key move up in a split, and not the largest?</summary>
<p>Both halves should have room for the next keys. With the largest, one node would stay full, and the other would be empty.</p>
</details>

<details class="check">
<summary>In which case does the tree get taller? In which does it get lower?</summary>
<p>Taller when the root is split. Lower when the two last children of the root are merged, and the root has no key left.</p>
</details>

<details class="check">
<summary>A tree has 3 levels, and the first two are in memory. A second tree with twice as many keys also has 3 levels. How many more disk reads does it need for a search?</summary>
<p>None, as long as its first two levels fit in memory too. Both need one read.</p>
</details>

<details class="check">
<summary>There is an index on (country, city, street). Which of these can use it: country and city; city; country and street?</summary>
<p>Country and city: yes, fully. City alone: no. Country and street: for the country only. Within the country, all streets have to be looked at.</p>
</details>

## Practice

The expected results are in brackets.

1. **By hand.** With at most 2 keys per node, insert 10, 20, 30, 40, 50, 60, 70. Draw every split. (At the end: 40 on top, 20 and 60 below, and 10, 30, 50, 70 in the lowest row)
2. **Range.** Write `range(low, high)` that returns all keys between, in order. (In the tree with 1 to 18, from 5 to 9: `5 6 7 8 9`)
3. **Smallest and largest.** Without comparing any keys. (1 and 18)
4. **How full?** Measure how full the nodes are after 100,000 random insertions, and again after deleting half of the keys. (With at most 32 keys per node: about 69 percent, and then about 62)
5. **Split at the end.** If the new key is the largest of all, leave the old leaf as full as possible. Measure with sorted keys. (100,000 sorted keys fill the nodes to 50 percent before, and to about 97 percent afterwards.)
6. **A growing file.** Extend the index in the file so that a new record can be added, with splits. (Begin with an empty file, and add 20,000 records in a shuffled order. All of them are found, with 2 reads each.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> There are splits at 30, 50 and 70. At 70 there are two, and a new root.</p>
<p><strong>2.</strong> In a node, visit child, key, child, key and so on, and skip the parts that lie entirely outside.</p>
<p><strong>3.</strong> Always the first child, or always the last one.</p>
<p><strong>4.</strong> Count keys and nodes with <code>rows</code>. Expect about 70 percent, and about 60 afterwards.</p>
<p><strong>5.</strong> The last key but one moves up, and the new key begins a leaf of its own. Everything before them stays where it is. One key is below the minimum, and that is allowed for the last leaf only.</p>
<p><strong>6.</strong> Go down as in the search, and remember the blocks that you pass, because splits travel back the same way. The real entries of a block are those before the first padding key. If there is still room, put the new entry in and write the block back. If not, split: the right half goes into a new block at the end of the file, and its smallest key and its number go into the block above, which may have to be split as well. When the root is split, a new block with two entries becomes the root. So keep the number of the root and of the levels in a place that never moves, for example in block 0. A key smaller than all others goes into the first leaf. The signposts above need no change for it, because the search goes left anyway.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def between(node: Node, low: int, high: int) -> list[int]:  # 2.
    out = []
    first = bisect_left(node.keys, low)
    for i in range(first, len(node.keys) + 1):
        if node.kids:
            out += between(node.kids[i], low, high)  # the gap before keys[i]
        if i == len(node.keys) or node.keys[i] > high:
            break
        out.append(node.keys[i])
    return out


# 3. always the first, always the last
def ends(tree: BTree) -> tuple[int, int]:
    first = last = tree.root
    while first.kids:
        # all leaves are equally deep
        first, last = first.kids[0], last.kids[-1]
    return first.keys[0], last.keys[-1]


def full(tree: BTree) -> str:  # 4.
    nodes = [node for row in tree.rows() for node in row]
    return f"{sum(len(n.keys) for n in nodes) / (len(nodes) * tree.most):.1%}"


class AtTheEnd(BTree):  # 5. only the place of the split is different
    def insert(self, key: int) -> None:
        self.new_end = self.count == 0 or key > ends(self)[1]
        super().insert(key)

    def _insert(self, node: Node, key: int) -> tuple[int, Node] | None:
        i = bisect_left(node.keys, key)
        if i < len(node.keys) and node.keys[i] == key:
            return None
        if not node.kids:
            node.keys.insert(i, key)
            self.count += 1
        elif split := self._insert(node.kids[i], key):
            middle, right = split
            node.keys.insert(i, middle)
            node.kids.insert(i + 1, right)
        if len(node.keys) <= self.most:
            return None
        half = len(node.keys) - 2 if self.new_end else len(node.keys) // 2
        middle = node.keys[half]
        right = Node(node.keys[half + 1 :], node.kids[half + 1 :])
        del node.keys[half:], node.kids[half + 1 :]
        return middle, right


if __name__ == "__main__":
    small = BTree(2)
    for key in range(10, 80, 10):  # 1.
        small.insert(key)
        print(small.show())
    tree = BTree(4)
    for key in range(1, 19):
        tree.insert(key)
    print(between(tree.root, 5, 9), ends(tree))

    tree, keys, x = BTree(32), [], 1
    for _ in range(100_000):
        x = x * 48271 % 2147483647
        keys.append(x)
        tree.insert(x)
    print("full:", full(tree), end=", ")
    for key in keys[::2]:
        tree.delete(key)
    print("after deleting half:", full(tree))
    assert between(tree.root, 0, x * x) == sorted(keys[1::2])

    for kind in (BTree, AtTheEnd):
        tree = kind(32)
        for key in range(100_000):
            tree.insert(key)
        print(kind.__name__, full(tree), end="  ")
    print()
```

This goes below the program from [An index in a file](#an-index-in-a-file), in place of its last part.

```python
# Goes below the program from "An index in a file".
PADDING = 2**64 - 1
Entries = list[tuple[int, int]]


class GrowingIndex:  # 6. block 0 never moves. It says where the root is
    def __init__(self, file) -> None:
        self.file, self.reader = file, Reader(file)
        self.root, self.levels, self.blocks = 1, 1, 2
        self.write(1, [])  # the first leaf, still empty
        self.write_start()

    def write_start(self) -> None:
        self.write(0, [(self.root, self.levels)])

    def write(self, number: int, entries: Entries) -> None:
        data = b"".join(pack("<QQ", *entry) for entry in entries)
        self.file.seek(number * BLOCK)
        self.file.write(data.ljust(BLOCK, b"\xff"))

    def read(self, number: int) -> Entries:
        entries = self.reader.block(number)
        return entries[: bisect_left(entries, (PADDING,))]  # only the real ones

    def add(self, key: int, record: int) -> None:
        way, number = [], self.root
        for _ in range(self.levels - 1):
            way.append(number)  # splits travel back along this way
            entries = self.read(number)
            after = bisect_right(entries, key, key=lambda e: e[0])
            number = entries[max(after - 1, 0)][1]
        new = (key, record)
        while True:
            entries = self.read(number)
            entries.insert(bisect_left(entries, new), new)
            if len(entries) <= FITS:
                self.write(number, entries)
                return
            left, right = entries[: FITS // 2], entries[FITS // 2 :]
            self.write(number, left)
            self.write(self.blocks, right)  # a new block at the end of the file
            new = (right[0][0], self.blocks)
            self.blocks += 1
            if not way:  # the root was split: the only way to grow taller
                break
            number = way.pop()
        self.write(self.blocks, [(left[0][0], number), new])
        self.root, self.levels = self.blocks, self.levels + 1
        self.blocks += 1
        self.write_start()


if __name__ == "__main__":
    with tempfile.TemporaryFile() as file:
        index, x, keys = GrowingIndex(file), 1, []
        for i in range(20_000):
            x = x * 48271 % 2147483647
            index.add(x, i)
            keys.append(x)
        [(root, levels)] = index.read(0)
        reader = Reader(file)
        found = [by_tree(reader, root, levels, key) for key in keys]
        print(found == list(range(20_000)), reader.reads / 20_000, "reads each")
```

Exercise 5 is what real databases do, because keys that grow are very common: numbers of orders, times, positions in a log. The last leaf is left with a single key, which is below the minimum. It fills up with the next keys.

</details>
