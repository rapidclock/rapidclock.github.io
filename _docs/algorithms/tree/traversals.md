---
title: Tree Traversals
description: Pre-order, in-order, post-order and level-order, what each one is for, and three ways to run them: recursion, an explicit stack, and Morris traversal with no extra memory at all.
permalink: /algorithms/tree/traversals/
level: Beginner
time: 18 min
prereqs:
  - /data-structures/trees/binary-tree/
next:
  - /algorithms/tree/lowest-common-ancestor/
  - /algorithms/graph/traversals-bfs-dfs/
  - /data-structures/trees/binary-search-tree/
---

## The problem

Sooner or later you need to do something to *every* node of a tree: print it, copy it, save it to a file, free its memory, add up the sizes of everything in a folder. A list has one obvious order (front to back). A tree doesn't. Every node has a left subtree and a right subtree, and the order you handle them in changes the result:

- Listing a binary search tree should give the values in sorted order.
- Deleting a folder has to delete its contents before the folder itself.
- Saving a tree so it can be rebuilt later has to write parents before children.

There are four standard orders, and each exists because some job needs exactly that order.

## Building the idea

### Step 1: Three jobs at every node

At each node there are three things to do: **visit** the node itself (print it, process it), traverse its **left** subtree, and traverse its **right** subtree. Doing the left subtree before the right is the convention. What changes between the orders is *when* the visit happens.

We'll use this tree throughout:

```text
            8
          /   \
        4      12
       / \    /  \
      2   6  10   14
     /   / \
    1   5   7
```

### Step 2: Pre-order visits the node first

**Node, left, right.** Every parent comes out before anything below it: `8 4 2 1 6 5 7 12 10 14`.

That makes pre-order the natural way to *copy* or *save* a tree: by the time you reach a node, its parent already exists in the copy. It's also how `find` lists a directory tree, printing each folder before its contents.

### Step 3: In-order visits the node between its subtrees

**Left, node, right.** Everything in the left subtree comes out first, then the node, then the right subtree: `1 2 4 5 6 7 8 10 12 14`.

On a [binary search tree][bst], where everything on the left is smaller and everything on the right is larger, in-order gives the values in **sorted order**. That's how sorted maps built on trees iterate.

### Step 4: Post-order visits the node last

**Left, right, node.** Every node comes out after everything below it: `1 2 5 7 6 4 10 14 12 8`.

Post-order is for jobs where the children must be finished first: freeing a tree's memory, deleting a folder (`rm -r` has to empty it first), or totaling up sizes, where each folder's size is the sum of its children's.

Expression trees make all three concrete. `(3 + 4) × 2` is a tree with `×` at the root, `+` on its left and `2` on its right. Pre-order gives `× + 3 4 2` (prefix notation), in-order gives `3 + 4 × 2` (infix, which needs brackets to mean the right thing), and post-order gives `3 4 + 2 ×`, the order a calculator with a stack evaluates it in.

### Step 5: Level-order reads it like a page

Top row first, left to right, then the next row: `8 4 12 2 6 10 14 1 5 7`. This one doesn't follow the recursive pattern at all. It uses a **queue**: take a node from the front, visit it, add its children to the back. It's [breadth-first search][bfs-dfs] on a tree.

### Step 6: Recursion is a hidden stack

The recursive versions are three lines each, but every pending call lives on the program's call stack. The stack grows as deep as the tree is tall. For a balanced tree of a million nodes that's about 20 calls. For a degenerate tree, a chain where every node has only a left child, it's a million, and most languages crash long before that.

The fix is to keep the stack yourself. Iterative in-order keeps a list of nodes waiting to be visited: slide down-left pushing each node, pop one, visit it, then move to its right child and repeat. It's the same order with the same `O(height)` memory, but in a list on the heap that can grow as large as needed.

### Step 7: Morris traversal needs no stack at all

Joseph Morris's 1979 algorithm does in-order with `O(1)` extra memory. The insight: the stack exists only to get back up to a node after finishing its left subtree. The last node visited in that left subtree, the node's in-order **predecessor**, always has an empty right pointer. So Morris borrows it:

<div class="steps" markdown="1">

1. Arriving at a node with a left subtree, find its predecessor (step left once, then right as far as possible).
2. If the predecessor's right pointer is empty, point it at the current node (a temporary **thread**) and go left.
3. If it already points at the current node, we've come back up through the thread: remove it, visit the node, and go right.

</div>

Every thread is removed on the way back, so the tree ends up exactly as it started.

## Try it yourself

{% include viz.html type="tree-traversal" order="in" %}

Worth trying:

1. Switch between pre-, in- and post-order and watch the output panel. The path taken through the tree is identical; only the moment each node is visited moves.
2. Choose **In-order with an explicit stack** and compare the stack panel with the recursive version's call stack.
3. Choose **Morris** and watch the dashed threads appear on the way down and disappear on the way back.
4. Change the tree to `1, 2, null, 3, null, 4, null, 5`, a chain leaning left, and watch the call stack grow to the full height.

## Cost

`n` is the number of nodes, `h` the height and `w` the widest level.

| Method | Time | Extra memory | Notes |
| --- | --- | --- | --- |
| Recursive pre-, in-, post-order | `O(n)` | `O(h)` call stack | Can overflow on deep trees. |
| Iterative with an explicit stack | `O(n)` | `O(h)` heap memory | Same order, no recursion limit. |
| Morris in-order | `O(n)` | `O(1)` | Walks some edges twice and temporarily modifies the tree. |
| Level-order with a queue | `O(n)` | `O(w)` | `w` can be up to `n/2` on a full tree. |

`h` is `O(log n)` for a balanced tree and up to `n` for a degenerate one.

## Implementation

All six methods on the tree above, plus a degenerate chain of 100,000 nodes to show that the iterative and Morris versions don't care how deep the tree is. The Rust version stores nodes in a vector and links them by index, which keeps Morris's temporary pointer changes simple and safe.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


class Node:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right


def preorder(n, out):
    if n:
        out.append(n.val)
        preorder(n.left, out)
        preorder(n.right, out)
    return out


def inorder(n, out):
    if n:
        inorder(n.left, out)
        out.append(n.val)
        inorder(n.right, out)
    return out


def postorder(n, out):
    if n:
        postorder(n.left, out)
        postorder(n.right, out)
        out.append(n.val)
    return out


def inorder_iterative(root):
    out, stack, node = [], [], root
    while node or stack:
        while node:              # slide down-left, remembering the way
            stack.append(node)
            node = node.left
        node = stack.pop()
        out.append(node.val)
        node = node.right
    return out


def level_order(root):
    out, queue = [], deque([root] if root else [])
    while queue:
        n = queue.popleft()
        out.append(n.val)
        if n.left:
            queue.append(n.left)
        if n.right:
            queue.append(n.right)
    return out


def morris_inorder(root):
    out, node = [], root
    while node:
        if node.left is None:
            out.append(node.val)
            node = node.right
            continue
        pred = node.left
        while pred.right and pred.right is not node:
            pred = pred.right
        if pred.right is None:
            pred.right = node    # thread: the way back up
            node = node.left
        else:
            pred.right = None    # back through the thread; remove it
            out.append(node.val)
            node = node.right
    return out


def main():
    root = Node(8,
                Node(4, Node(2, Node(1)), Node(6, Node(5), Node(7))),
                Node(12, Node(10), Node(14)))
    print("pre:  ", *preorder(root, []))
    print("in:   ", *inorder(root, []))
    print("post: ", *postorder(root, []))
    print("level:", *level_order(root))
    print("iterative in:", *inorder_iterative(root))
    print("morris in:   ", *morris_inorder(root))

    deep = None
    for v in range(100_000):     # a chain: each node has only a left child
        deep = Node(v, deep)
    print("deep tree, iterative:", len(inorder_iterative(deep)))
    print("deep tree, morris:", len(morris_inorder(deep)))
    try:
        inorder(deep, [])
    except RecursionError:
        print("deep tree, recursive: RecursionError")


if __name__ == "__main__":
    main()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::VecDeque;

struct Node {
    val: i32,
    left: Option<usize>,
    right: Option<usize>,
}

/// Nodes live in a vector and point at each other by index.
struct Tree {
    nodes: Vec<Node>,
}

impl Tree {
    fn add(&mut self, val: i32, left: Option<usize>, right: Option<usize>) -> usize {
        self.nodes.push(Node { val, left, right });
        self.nodes.len() - 1
    }

    fn preorder(&self, n: Option<usize>, out: &mut Vec<i32>) {
        if let Some(i) = n {
            out.push(self.nodes[i].val);
            self.preorder(self.nodes[i].left, out);
            self.preorder(self.nodes[i].right, out);
        }
    }

    fn inorder(&self, n: Option<usize>, out: &mut Vec<i32>) {
        if let Some(i) = n {
            self.inorder(self.nodes[i].left, out);
            out.push(self.nodes[i].val);
            self.inorder(self.nodes[i].right, out);
        }
    }

    fn postorder(&self, n: Option<usize>, out: &mut Vec<i32>) {
        if let Some(i) = n {
            self.postorder(self.nodes[i].left, out);
            self.postorder(self.nodes[i].right, out);
            out.push(self.nodes[i].val);
        }
    }

    fn inorder_iterative(&self, root: Option<usize>) -> Vec<i32> {
        let (mut out, mut stack, mut node) = (Vec::new(), Vec::new(), root);
        while node.is_some() || !stack.is_empty() {
            while let Some(i) = node {
                stack.push(i); // slide down-left, remembering the way
                node = self.nodes[i].left;
            }
            let i = stack.pop().unwrap();
            out.push(self.nodes[i].val);
            node = self.nodes[i].right;
        }
        out
    }

    fn level_order(&self, root: Option<usize>) -> Vec<i32> {
        let mut out = Vec::new();
        let mut queue: VecDeque<usize> = root.into_iter().collect();
        while let Some(i) = queue.pop_front() {
            out.push(self.nodes[i].val);
            queue.extend(self.nodes[i].left);
            queue.extend(self.nodes[i].right);
        }
        out
    }

    fn morris_inorder(&mut self, root: Option<usize>) -> Vec<i32> {
        let mut out = Vec::new();
        let mut node = root;
        while let Some(i) = node {
            let Some(l) = self.nodes[i].left else {
                out.push(self.nodes[i].val);
                node = self.nodes[i].right;
                continue;
            };
            let mut pred = l;
            while let Some(r) = self.nodes[pred].right {
                if r == i {
                    break;
                }
                pred = r;
            }
            if self.nodes[pred].right.is_none() {
                self.nodes[pred].right = Some(i); // thread: the way back up
                node = Some(l);
            } else {
                self.nodes[pred].right = None; // back through the thread
                out.push(self.nodes[i].val);
                node = self.nodes[i].right;
            }
        }
        out
    }
}

fn show(label: &str, vals: &[i32]) {
    let parts: Vec<String> = vals.iter().map(|v| v.to_string()).collect();
    println!("{label} {}", parts.join(" "));
}

fn main() {
    let mut t = Tree { nodes: Vec::new() };
    let n1 = t.add(1, None, None);
    let n2 = t.add(2, Some(n1), None);
    let n5 = t.add(5, None, None);
    let n7 = t.add(7, None, None);
    let n6 = t.add(6, Some(n5), Some(n7));
    let n4 = t.add(4, Some(n2), Some(n6));
    let n10 = t.add(10, None, None);
    let n14 = t.add(14, None, None);
    let n12 = t.add(12, Some(n10), Some(n14));
    let root = Some(t.add(8, Some(n4), Some(n12)));

    let mut out = Vec::new();
    t.preorder(root, &mut out);
    show("pre:  ", &out);
    out.clear();
    t.inorder(root, &mut out);
    show("in:   ", &out);
    out.clear();
    t.postorder(root, &mut out);
    show("post: ", &out);
    show("level:", &t.level_order(root));
    show("iterative in:", &t.inorder_iterative(root));
    show("morris in:   ", &t.morris_inorder(root));

    let mut deep = Tree { nodes: Vec::new() };
    let mut top = None;
    for v in 0..100_000 {
        top = Some(deep.add(v, top, None)); // a chain of left children
    }
    println!("deep tree, iterative: {}", deep.inorder_iterative(top).len());
    println!("deep tree, morris: {}", deep.morris_inorder(top).len());
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

type Node struct {
	Val         int
	Left, Right *Node
}

func Preorder(n *Node, out []int) []int {
	if n == nil {
		return out
	}
	out = append(out, n.Val)
	out = Preorder(n.Left, out)
	return Preorder(n.Right, out)
}

func Inorder(n *Node, out []int) []int {
	if n == nil {
		return out
	}
	out = Inorder(n.Left, out)
	out = append(out, n.Val)
	return Inorder(n.Right, out)
}

func Postorder(n *Node, out []int) []int {
	if n == nil {
		return out
	}
	out = Postorder(n.Left, out)
	out = Postorder(n.Right, out)
	return append(out, n.Val)
}

func InorderIterative(root *Node) []int {
	var out []int
	var stack []*Node
	node := root
	for node != nil || len(stack) > 0 {
		for node != nil { // slide down-left, remembering the way
			stack = append(stack, node)
			node = node.Left
		}
		node = stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		out = append(out, node.Val)
		node = node.Right
	}
	return out
}

func LevelOrder(root *Node) []int {
	var out []int
	queue := []*Node{}
	if root != nil {
		queue = append(queue, root)
	}
	for len(queue) > 0 {
		n := queue[0]
		queue = queue[1:]
		out = append(out, n.Val)
		if n.Left != nil {
			queue = append(queue, n.Left)
		}
		if n.Right != nil {
			queue = append(queue, n.Right)
		}
	}
	return out
}

func MorrisInorder(root *Node) []int {
	var out []int
	node := root
	for node != nil {
		if node.Left == nil {
			out = append(out, node.Val)
			node = node.Right
			continue
		}
		pred := node.Left
		for pred.Right != nil && pred.Right != node {
			pred = pred.Right
		}
		if pred.Right == nil {
			pred.Right = node // thread: the way back up
			node = node.Left
		} else {
			pred.Right = nil // back through the thread; remove it
			out = append(out, node.Val)
			node = node.Right
		}
	}
	return out
}

func main() {
	leaf := func(v int) *Node { return &Node{Val: v} }
	root := &Node{8,
		&Node{4, &Node{2, leaf(1), nil}, &Node{6, leaf(5), leaf(7)}},
		&Node{12, leaf(10), leaf(14)}}

	fmt.Println("pre:  ", Preorder(root, nil))
	fmt.Println("in:   ", Inorder(root, nil))
	fmt.Println("post: ", Postorder(root, nil))
	fmt.Println("level:", LevelOrder(root))
	fmt.Println("iterative in:", InorderIterative(root))
	fmt.Println("morris in:   ", MorrisInorder(root))

	var deep *Node
	for v := 0; v < 100_000; v++ {
		deep = &Node{Val: v, Left: deep} // a chain of left children
	}
	fmt.Println("deep tree, iterative:", len(InorderIterative(deep)))
	fmt.Println("deep tree, morris:", len(MorrisInorder(deep)))
}
```

</div>
</div>

The Python version prints:

```text
pre:   8 4 2 1 6 5 7 12 10 14
in:    1 2 4 5 6 7 8 10 12 14
post:  1 2 5 7 6 4 10 14 12 8
level: 8 4 12 2 6 10 14 1 5 7
iterative in: 1 2 4 5 6 7 8 10 12 14
morris in:    1 2 4 5 6 7 8 10 12 14
deep tree, iterative: 100000
deep tree, morris: 100000
deep tree, recursive: RecursionError
```

Go grows goroutine stacks on demand, so recursion that deep would survive there, but it still costs memory proportional to the depth.

### Mistakes that bite

- **Recursing on untrusted or unbalanced input.** A tree built from sorted data, or read from a file someone else wrote, can be a chain. Recursive traversal then crashes with a stack overflow. Use the iterative version when you don't control the shape.
- **Forgetting the base case.** Every recursive traversal starts with "if the node is empty, return". Without it you dereference null on the first leaf.
- **Stopping Morris early.** If you `break` out of a Morris loop (say, after finding the first match), the threads created so far are still in the tree, and it now contains cycles. Either finish the loop or undo the threads.
- **Using Morris on a shared tree.** While it runs, the tree is temporarily modified. Another thread reading it at the same time can loop forever.
- **Expecting in-order to be sorted on a tree that isn't a BST.** In-order is only sorted when the tree has the search-tree property.

## Where they are used

- **File systems.** `find` prints directories before their contents (pre-order), and `find -depth`, `du` and `rm -r` handle contents before the directory (post-order).
- **Sorted maps.** C++'s `std::map`, Java's `TreeMap` and Rust's `BTreeMap` iterate in key order by walking their trees in-order, typically one successor step at a time so iteration can pause between items.
- **Compilers and calculators.** Code generators walk expression trees in post-order to emit stack-machine instructions (`push 3, push 4, add, push 2, mul`). Pretty-printers use in-order with brackets.
- **Serialization.** Writing a tree in pre-order, with markers for empty children, gives a format it can be rebuilt from in one pass. JSON and XML writers produce exactly this order.
- **Memory management.** Destructors and reference-counted cleanup free children before parents: post-order.
- **Level-order layouts.** A binary heap is a complete tree stored in level order in an array, and many tree-drawing and org-chart tools lay out one level at a time.
- **Morris traversal** is uncommon in production code. Its value is as a technique: the same "borrow an unused pointer" idea appears in threaded binary trees (Perlis and Thornton, 1960), which keep such threads permanently to allow stackless in-order iteration.

## When to reach for it

<div class="verdict">
<div class="verdict-yes" markdown="1">
### Good fit

- **Pre-order** to copy, serialize or print a hierarchy top-down.
- **In-order** to read a search tree in sorted order, or to check whether a tree is a valid BST.
- **Post-order** to free, delete, or compute anything that depends on the children's results.
- **Level-order** to process by depth, find the shallowest match, or print a tree row by row.

</div>
<div class="verdict-no" markdown="1">
### Poor fit

- Recursion on trees whose depth you don't control. Use an explicit stack.
- Morris when the tree is shared, read-only, or you might stop early.
- Any of these on a graph with shared nodes or cycles. They'd visit nodes repeatedly or forever; use BFS or DFS with a visited set.

</div>
</div>

## Drawbacks

- **Stack depth.** The recursive forms are the clearest code but carry a hidden `O(h)` memory cost and a crash risk on deep trees.
- **Iterative post-order is awkward.** Pre- and in-order convert to a loop cleanly; post-order needs either two stacks or a "last visited" check.
- **Hard to pause.** A recursive traversal runs to the end. Producing one item at a time (for an iterator) needs an explicit stack, a generator, or parent pointers.
- **Morris trades simplicity for memory.** It's harder to read, walks some edges twice, and mutates the tree while running.

## What to use instead

| If you need | Consider | Why |
| --- | --- | --- |
| To traverse a structure with shared nodes or cycles | [BFS or DFS][bfs-dfs] with a visited set | Trees are the special case that needs no visited set. |
| One item at a time, lazily | A generator (`yield`) or an iterator with an explicit stack | Pauses between items without materializing the whole output. |
| Repeated "next in order" from any node | Parent pointers and a successor function | Each step is amortized `O(1)` with no stack, which is how many tree maps implement iterators. |
| The relationship between two nodes, not all of them | [Lowest common ancestor][lca] | Answers "where do these paths meet?" without a full walk. |

## Check yourself

<details class="check">
<summary>Which traversal should you use to delete every node of a tree, and why?</summary>
<p>Post-order. A node is deleted only after both of its subtrees, so you never free a node and then need its child pointers.</p>
</details>

<details class="check">
<summary>Pre-order is <code>A B D E C</code> and in-order is <code>D B E A C</code>. What is the tree?</summary>
<p>Pre-order's first item, A, is the root. In in-order, everything left of A (<code>D B E</code>) is the left subtree and <code>C</code> is the right. Repeat on the left part: pre-order says B is its root, and in-order puts D left of B and E right of it. So A has children B and C, and B has children D and E.</p>
</details>

<details class="check">
<summary>How tall does the explicit stack get in iterative in-order on a perfectly balanced tree of 1,023 nodes?</summary>
<p>At most the height, 10 nodes. The stack only ever holds one path from the root.</p>
</details>

<details class="check">
<summary>In Morris traversal, how does the algorithm tell "first arrival at this node" from "came back up through a thread"?</summary>
<p>It looks at the node's predecessor. If the predecessor's right pointer is empty, this is the first arrival. If it already points at the current node, the thread was made earlier and we've just come back up through it.</p>
</details>

[bst]: <{{ '/data-structures/trees/binary-search-tree/' | relative_url }}>
[bfs-dfs]: <{{ '/algorithms/graph/traversals-bfs-dfs/' | relative_url }}>
[lca]: <{{ '/algorithms/tree/lowest-common-ancestor/' | relative_url }}>
