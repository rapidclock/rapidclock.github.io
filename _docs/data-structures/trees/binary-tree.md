---
title: Binary Tree
description: Things inside things. Learn the one habit of thought that makes every tree problem short, which is to ask your two children and trust their answers.
level: Beginner
time: 35 min
prereqs:
  - /data-structures/lists/linked-list/singly/
  - /data-structures/lists/stack/
next:
  - /algorithms/tree/traversals/
  - /data-structures/trees/binary-search-tree/
  - /data-structures/trees/heaps/
---

## The problem

Your disk is full. You want to know how large each folder is, including everything inside it. A folder holds files and more folders, which hold more folders, and nobody can say in advance how deep it goes.

Try to write that with ordinary loops. One loop goes through a folder. For the folders inside you need a loop in the loop. For those inside, another one. How many should you write? There is no right number.

Lists cannot describe this, since a list has one "next" and a folder can have several things inside. So we need a structure that branches. And more than that, we need **a way to think about something whose depth we do not know**. That way of thinking is the real subject of this page.

## Building the idea

To keep the drawings small, each folder has at most two subfolders, and the number is the size of its own files.

### Step 1: Draw it, and name the parts

```text
          2
        /   \
       5     1
      / \
     3   4
          \
           6
```

- Each thing is a **node**. The one at the top, where you enter, is the **root**.
- 3 and 4 are the **children** of 5, and 5 is their **parent**. A node with no children (3, 6 and 1) is a **leaf**.
- The **height** is the number of nodes on the longest way down. Here it is 4: 2, 5, 4, 6.
- When no node has more than two children, called *left* and *right*, it is a **binary tree**. Left and right are different places. The 6 is the *right* child of 4, and 4 has no left child.

What makes it a tree and not just any drawing with lines? Every node except the root has **exactly one parent**. So there is exactly one way from the root to any node, and you can never walk in a circle.

### Step 2: Cover everything except the root

Put your hand over the picture so that you see only the root, and two shapes hanging from it. What are those shapes? The left one has the 5 on top, with things below. It is a tree. The right one, just the 1, is a tree as well.

> A tree is either **nothing at all**, or a **node with two smaller trees**.

It looks like a word game, and it is the most useful sentence on this page. It says there are only two cases to think about, whatever the size. "Nothing at all" is a proper tree, the **empty** one, just as zero is a proper number.

### Step 3: Ask your children, and trust them

Now find the total size. You are the root. You have a size of 2, and two trees hanging from you. You do not know how large they are, or how deep. Do not look. **Ask them.** "Left child, what is your total?" "18." "Right child?" "1." You answer 2 + 18 + 1 = 21.

How did the left child know that it is 18? It did the same thing. It asked its own two children. In the end, somebody asks an empty tree, and the empty tree does not need to ask anyone. It says 0.

```python
def total(folder):
    if folder is None:
        return 0
    return folder.size + total(folder.left) + total(folder.right)
```

That is the whole program, for a tree of any size. When you write this kind of function, do not follow the calls down in your head. You will get lost, and there is no need. Do three things instead:

1. Say what the function promises. *"It returns the total size of the tree I give it."*
2. **Assume it keeps that promise for the two smaller trees.**
3. Work out the answer from the node and those two answers. Then handle the empty tree.

This is [recursion](/data-structures/foundations/recursion/), and trees are where it feels natural, since the function has the same shape as the data. How tall is the tree? `1 + the larger of the two heights`. How many nodes? `1 + left + right`. Is the number 6 in it? `it is me, or it is in the left, or it is in the right`.

### Step 4: Information travels up, and also down

In `total`, answers travel **up**, from children to parents. Some questions need the other direction. *What is the full path of each folder?* A folder cannot know that by asking its children. It has to be told by its parent. So pass it along as an extra argument: "you are inside `2/5`".

| Direction | How | Examples |
| --- | --- | --- |
| Up | The return value | Total, height, count, largest |
| Down | An argument | Path from the root, depth, limits from above |

Almost every tree problem is solved once you can say **what each node must hear from above, and what it must report from below**.

### Step 5: When the answer is not what you hand up

Here is one where beginners get stuck. You may walk along the lines, up or down, but visit no node twice. What is the longest walk?

It could be 6, 4, 5, 2, 1: five nodes. It goes up on one side, turns round at the root, and comes down on the other. In a different tree, the turning point may be far from the root.

Every walk has one highest node, where it turns. If you are that node, the longest walk through you is `left height + 1 + right height`. So let each node work that out. But can you hand this number up to your parent? No. Your parent wants to know how far it can go *down through you*, and a walk that has already turned cannot be continued.

So there are two different numbers. Hand up `1 + the larger height`, which the parent can use. Keep the best walk in a separate variable. Whenever you are stuck on a tree problem, ask: **is the thing I want to know the same as the thing my parent needs?**

### Step 6: The shape decides the cost

Going from the root down to a leaf takes as many steps as the tree is tall. How tall is that? With the same number of nodes it can be very different:

```text
      4            1
    /   \           \
   2     6           2
  / \   / \           \
 1   3 5   7           3 …
```

On the left, every row holds twice as many nodes as the one above: 1, 2, 4. So 20 rows hold a million nodes. On the right, the tree is really a linked list, and a million nodes are a million rows.

| Nodes | Shortest possible | Tallest possible |
| --- | --- | --- |
| 7 | 3 | 7 |
| 1,000 | 10 | 1,000 |
| 1,000,000 | 20 | 1,000,000 |

A tree of about the shortest height is called **balanced**. Much of what follows in this section, such as [AVL](/data-structures/trees/avl-tree/) and [red-black trees](/data-structures/trees/red-black-tree/), is about keeping a tree in the left shape while it changes. It also matters for your recursion. Each step down is a call on the [call stack](/data-structures/lists/stack/), so a tall thin tree can overflow it.

### Step 7: A tree as text

How do you save a tree in a file? Write the root, then the left tree, then the right tree. The catch is that `2 5 3 4 6 1` could be many different trees. Is the 5 on the left? Is the 6 below the 4?

What is missing is where things are *not*. Write a dot for every empty tree:

```text
2 5 3 . . 4 . 6 . . 1 . .
```

Now there is only one way to read it. Read 2. Then read a tree for the left side: it starts with 5, whose left is 3 with two dots, and so on. When that tree is complete, you are standing exactly at the start of the right one. The reader is the same recursion as the writer.

## What people get wrong

- **"I need to check whether the child exists before I call."** You can, and then the same check appears twice in every function. Let the function accept an empty tree, and check once, at the top.
- **"I'll follow the recursion step by step to understand it."** Do that once, with the tool below, to believe that it works. After that, reason from the promise.
- **"A tree is balanced."** Not by itself. A binary tree has whatever shape your insertions gave it.
- **"Height is the number of nodes / the number of lines."** Both are in use, and they differ by one. This page counts nodes, so the empty tree has height 0. Check which one a book or an exercise means.
- **"Binary tree and binary search tree are the same."** A binary *search* tree has an extra rule about order. This page has no such rule.

## Try it yourself

{% include viz.html type="tree-recursion" %}

1. Press **Run** and step through. Before each node answers, say what it will answer.
2. Find the moment when four nodes are waiting at once. Why four?
3. Set **Question** to "Longest walk". Compare what the node 5 *hands up* with what it writes down as best.
4. Set **Tree** to `1, null, 2, null, 3, null, 4` and run. How many are waiting now, at most?

## Operations and their cost

`n` is the number of nodes and `h` the height.

| Operation | Time | Why |
| --- | --- | --- |
| Visit every node | `O(n)` | Once each. Total, height, count and longest walk all do this. |
| Go from the root to a leaf | `O(h)` | One step per row. |
| Find a value, without any order | `O(n)` | It could be anywhere. |
| Add a child to a node you hold | `O(1)` | One arrow. |
| Extra memory for recursion | `O(h)` | The nodes that are waiting for an answer. |

A node takes a value and two arrows. In a tree with `n` nodes there are `2n` arrows, of which only `n − 1` lead anywhere. More than half are always empty.

## Build it by hand

### Build 1: A node

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Folder:
    def __init__(self, size: int, left: Folder | None = None, right: Folder | None = None):
        self.size, self.left, self.right = size, left, right
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Folder {
    size: u32,
    left: Tree,
    right: Tree,
}

type Tree = Option<Box<Folder>>; // a folder with its subfolders, or nothing

fn folder(size: u32, left: Tree, right: Tree) -> Tree {
    Some(Box::new(Folder { size, left, right }))
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Folder struct {
	size        int
	left, right *Folder
}
```

</div>
</div>

The Rust version writes Step 2 as a type: a tree is `Option<Box<Folder>>`, so either nothing or a node, and a node has two of those.

### Build 2: Ask upwards

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def total(folder: Folder | None) -> int:
    if folder is None:
        return 0  # nothing at all has size 0
    return folder.size + total(folder.left) + total(folder.right)


def height(folder: Folder | None) -> int:
    """The number of folders on the longest way down."""
    if folder is None:
        return 0
    return 1 + max(height(folder.left), height(folder.right))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn total(tree: &Tree) -> u32 {
    match tree {
        None => 0, // nothing at all has size 0
        Some(folder) => folder.size + total(&folder.left) + total(&folder.right),
    }
}

/// The number of folders on the longest way down.
fn height(tree: &Tree) -> u32 {
    match tree {
        None => 0,
        Some(folder) => 1 + height(&folder.left).max(height(&folder.right)),
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func total(f *Folder) int {
	if f == nil {
		return 0 // nothing at all has size 0
	}
	return f.size + total(f.left) + total(f.right)
}

// height is the number of folders on the longest way down.
func height(f *Folder) int {
	if f == nil {
		return 0
	}
	return 1 + max(height(f.left), height(f.right))
}
```

</div>
</div>

### Build 3: Tell downwards

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def paths(folder: Folder | None, so_far: tuple[int, ...] = ()) -> list[str]:
    """Every way from the top to a folder without subfolders."""
    if folder is None:
        return []
    here = so_far + (folder.size,)  # what I tell my children
    if folder.left is None and folder.right is None:
        return ["/".join(map(str, here))]
    return paths(folder.left, here) + paths(folder.right, here)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Every way from the top to a folder without subfolders.
fn paths(tree: &Tree, so_far: &str, out: &mut Vec<String>) {
    let Some(folder) = tree else { return };
    let here = format!("{so_far}{}", folder.size);
    if folder.left.is_none() && folder.right.is_none() {
        out.push(here);
        return;
    }
    let here = here + "/"; // what I tell my children
    paths(&folder.left, &here, out);
    paths(&folder.right, &here, out);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// paths lists every way from the top to a folder without subfolders.
func paths(f *Folder, soFar string) []string {
	if f == nil {
		return nil
	}
	here := soFar + strconv.Itoa(f.size)
	if f.left == nil && f.right == nil {
		return []string{here}
	}
	here += "/" // what I tell my children
	return append(paths(f.left, here), paths(f.right, here)...)
}
```

</div>
</div>

### Build 4: Two different numbers

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def longest_walk(top: Folder | None) -> int:
    """The most folders on any walk that never visits one twice."""
    best = 0

    def reach(folder: Folder | None) -> int:
        nonlocal best
        if folder is None:
            return 0
        left, right = reach(folder.left), reach(folder.right)
        best = max(best, left + 1 + right)  # a walk that turns round here
        return 1 + max(left, right)  # but a parent can use only one side

    reach(top)
    return best
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The most folders on any walk that never visits one twice.
fn longest_walk(top: &Tree) -> u32 {
    fn reach(tree: &Tree, best: &mut u32) -> u32 {
        let Some(folder) = tree else { return 0 };
        let left = reach(&folder.left, best);
        let right = reach(&folder.right, best);
        *best = (*best).max(left + 1 + right); // a walk that turns round here
        1 + left.max(right) // but a parent can use only one side
    }
    let mut best = 0;
    reach(top, &mut best);
    best
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// longestWalk is the most folders on any walk that never visits one twice.
func longestWalk(top *Folder) int {
	best := 0
	var reach func(f *Folder) int
	reach = func(f *Folder) int {
		if f == nil {
			return 0
		}
		left, right := reach(f.left), reach(f.right)
		best = max(best, left+1+right) // a walk that turns round here
		return 1 + max(left, right)    // but a parent can use only one side
	}
	reach(top)
	return best
}
```

</div>
</div>

`best` lives outside the recursion. In Rust it is passed along as a `&mut`, and in Python and Go the inner function shares it.

Python needs the line `nonlocal best` for that. An assignment inside a function normally makes a new variable that belongs to this function alone. `nonlocal` says "I mean the one outside". Leave it out, and the program stops with an `UnboundLocalError`.

### Build 5: To text and back

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def write(folder: Folder | None) -> str:
    if folder is None:
        return "."  # say so when nothing is there
    return f"{folder.size} {write(folder.left)} {write(folder.right)}"


def read(text: str) -> Folder | None:
    words = iter(text.split())

    def folder() -> Folder | None:
        word = next(words)
        if word == ".":
            return None
        return Folder(int(word), folder(), folder())  # left first, as it was written

    return folder()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn write(tree: &Tree) -> String {
    match tree {
        None => ".".to_string(), // say so when nothing is there
        Some(f) => format!("{} {} {}", f.size, write(&f.left), write(&f.right)),
    }
}

fn read<'a>(words: &mut impl Iterator<Item = &'a str>) -> Tree {
    let size = words.next()?.parse().ok()?; // "." is not a number: no folder
    let left = read(words); // left first, as it was written
    let right = read(words);
    folder(size, left, right)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func write(f *Folder) string {
	if f == nil {
		return "." // say so when nothing is there
	}
	return fmt.Sprintf("%d %s %s", f.size, write(f.left), write(f.right))
}

func read(words *[]string) *Folder {
	word := (*words)[0]
	*words = (*words)[1:]
	if word == "." {
		return nil
	}
	size, _ := strconv.Atoi(word)
	left := read(words) // left first, as it was written
	right := read(words)
	return &Folder{size, left, right}
}
```

</div>
</div>

All the calls of `folder` must share one position in the text. In Python, `iter` puts a bookmark into the list of words. Each `next` takes the word at the bookmark and moves it on by one. When the left tree has been read, the bookmark stands exactly where the right tree begins.

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
top = Folder(2, Folder(5, Folder(3), Folder(4, None, Folder(6))), Folder(1))
print("total size:  ", total(top))
print("height:      ", height(top))
print("paths:       ", *paths(top))
print("longest walk:", longest_walk(top))
print("as text:     ", write(top))
copy = read(write(top))
print("read back:   ", write(copy), " total", total(copy))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let four = folder(4, None, folder(6, None, None));
let top = folder(
    2,
    folder(5, folder(3, None, None), four),
    folder(1, None, None),
);
println!("total size:   {}", total(&top));
println!("height:       {}", height(&top));
let mut ways = Vec::new();
paths(&top, "", &mut ways);
println!("paths:        {}", ways.join(" "));
println!("longest walk: {}", longest_walk(&top));
println!("as text:      {}", write(&top));
let copy = read(&mut write(&top).split_whitespace());
println!("read back:    {}  total {}", write(&copy), total(&copy));
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
four := &Folder{4, nil, &Folder{size: 6}}
top := &Folder{2, &Folder{5, &Folder{size: 3}, four}, &Folder{size: 1}}
fmt.Println("total size:  ", total(top))
fmt.Println("height:      ", height(top))
fmt.Println("paths:       ", strings.Join(paths(top, ""), " "))
fmt.Println("longest walk:", longestWalk(top))
fmt.Println("as text:     ", write(top))
words := strings.Fields(write(top))
again := read(&words)
fmt.Println("read back:   ", write(again), " total", total(again))
```

</div>
</div>

```text
total size:   21
height:       4
paths:        2/5/3 2/5/4/6 2/1
longest walk: 5
as text:      2 5 3 . . 4 . 6 . . 1 . .
read back:    2 5 3 . . 4 . 6 . . 1 . .  total 21
```

**Break it on purpose.**

**Break 1: forget the empty tree.** Remove the first check from `total`.

```text
AttributeError: 'NoneType' object has no attribute 'size'
```

This is by far the most common error with trees. If you see it, you did not think about the empty tree.

**Break 2: hand up the walk.** In `longest_walk`, return the number of nodes of the walk that turns here.

```text
longest walk: 6
```

Six nodes in all, and it claims a walk of six. That walk would have to visit 3 and also 4 on its way up through 5, which is only possible by going through 5 twice.

**Break 3: leave out the dots.** Let `write` return an empty text for an empty tree.

```text
as text:      2 5 3   4  6   1  
```

The program then stops, because the reader runs out of words. The text has all the numbers and has lost the shape.

## Implementation

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Folder:
    def __init__(self, size: int, left: Folder | None = None, right: Folder | None = None):
        self.size, self.left, self.right = size, left, right


def total(folder: Folder | None) -> int:
    if folder is None:
        return 0  # nothing at all has size 0
    return folder.size + total(folder.left) + total(folder.right)


def height(folder: Folder | None) -> int:
    """The number of folders on the longest way down."""
    if folder is None:
        return 0
    return 1 + max(height(folder.left), height(folder.right))


def paths(folder: Folder | None, so_far: tuple[int, ...] = ()) -> list[str]:
    """Every way from the top to a folder without subfolders."""
    if folder is None:
        return []
    here = so_far + (folder.size,)  # what I tell my children
    if folder.left is None and folder.right is None:
        return ["/".join(map(str, here))]
    return paths(folder.left, here) + paths(folder.right, here)


def longest_walk(top: Folder | None) -> int:
    """The most folders on any walk that never visits one twice."""
    best = 0

    def reach(folder: Folder | None) -> int:
        nonlocal best
        if folder is None:
            return 0
        left, right = reach(folder.left), reach(folder.right)
        best = max(best, left + 1 + right)  # a walk that turns round here
        return 1 + max(left, right)  # but a parent can use only one side

    reach(top)
    return best


def write(folder: Folder | None) -> str:
    if folder is None:
        return "."  # say so when nothing is there
    return f"{folder.size} {write(folder.left)} {write(folder.right)}"


def read(text: str) -> Folder | None:
    words = iter(text.split())

    def folder() -> Folder | None:
        word = next(words)
        if word == ".":
            return None
        return Folder(int(word), folder(), folder())  # left first, as it was written

    return folder()


if __name__ == "__main__":
    top = Folder(2, Folder(5, Folder(3), Folder(4, None, Folder(6))), Folder(1))
    print("total size:  ", total(top))
    print("height:      ", height(top))
    print("paths:       ", *paths(top))
    print("longest walk:", longest_walk(top))
    print("as text:     ", write(top))
    copy = read(write(top))
    print("read back:   ", write(copy), " total", total(copy))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
struct Folder {
    size: u32,
    left: Tree,
    right: Tree,
}

type Tree = Option<Box<Folder>>; // a folder with its subfolders, or nothing

fn folder(size: u32, left: Tree, right: Tree) -> Tree {
    Some(Box::new(Folder { size, left, right }))
}

fn total(tree: &Tree) -> u32 {
    match tree {
        None => 0, // nothing at all has size 0
        Some(folder) => folder.size + total(&folder.left) + total(&folder.right),
    }
}

/// The number of folders on the longest way down.
fn height(tree: &Tree) -> u32 {
    match tree {
        None => 0,
        Some(folder) => 1 + height(&folder.left).max(height(&folder.right)),
    }
}

/// Every way from the top to a folder without subfolders.
fn paths(tree: &Tree, so_far: &str, out: &mut Vec<String>) {
    let Some(folder) = tree else { return };
    let here = format!("{so_far}{}", folder.size);
    if folder.left.is_none() && folder.right.is_none() {
        out.push(here);
        return;
    }
    let here = here + "/"; // what I tell my children
    paths(&folder.left, &here, out);
    paths(&folder.right, &here, out);
}

/// The most folders on any walk that never visits one twice.
fn longest_walk(top: &Tree) -> u32 {
    fn reach(tree: &Tree, best: &mut u32) -> u32 {
        let Some(folder) = tree else { return 0 };
        let left = reach(&folder.left, best);
        let right = reach(&folder.right, best);
        *best = (*best).max(left + 1 + right); // a walk that turns round here
        1 + left.max(right) // but a parent can use only one side
    }
    let mut best = 0;
    reach(top, &mut best);
    best
}

fn write(tree: &Tree) -> String {
    match tree {
        None => ".".to_string(), // say so when nothing is there
        Some(f) => format!("{} {} {}", f.size, write(&f.left), write(&f.right)),
    }
}

fn read<'a>(words: &mut impl Iterator<Item = &'a str>) -> Tree {
    let size = words.next()?.parse().ok()?; // "." is not a number: no folder
    let left = read(words); // left first, as it was written
    let right = read(words);
    folder(size, left, right)
}

fn main() {
    let four = folder(4, None, folder(6, None, None));
    let top = folder(
        2,
        folder(5, folder(3, None, None), four),
        folder(1, None, None),
    );
    println!("total size:   {}", total(&top));
    println!("height:       {}", height(&top));
    let mut ways = Vec::new();
    paths(&top, "", &mut ways);
    println!("paths:        {}", ways.join(" "));
    println!("longest walk: {}", longest_walk(&top));
    println!("as text:      {}", write(&top));
    let copy = read(&mut write(&top).split_whitespace());
    println!("read back:    {}  total {}", write(&copy), total(&copy));
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strconv"
	"strings"
)

type Folder struct {
	size        int
	left, right *Folder
}

func total(f *Folder) int {
	if f == nil {
		return 0 // nothing at all has size 0
	}
	return f.size + total(f.left) + total(f.right)
}

// height is the number of folders on the longest way down.
func height(f *Folder) int {
	if f == nil {
		return 0
	}
	return 1 + max(height(f.left), height(f.right))
}

// paths lists every way from the top to a folder without subfolders.
func paths(f *Folder, soFar string) []string {
	if f == nil {
		return nil
	}
	here := soFar + strconv.Itoa(f.size)
	if f.left == nil && f.right == nil {
		return []string{here}
	}
	here += "/" // what I tell my children
	return append(paths(f.left, here), paths(f.right, here)...)
}

// longestWalk is the most folders on any walk that never visits one twice.
func longestWalk(top *Folder) int {
	best := 0
	var reach func(f *Folder) int
	reach = func(f *Folder) int {
		if f == nil {
			return 0
		}
		left, right := reach(f.left), reach(f.right)
		best = max(best, left+1+right) // a walk that turns round here
		return 1 + max(left, right)    // but a parent can use only one side
	}
	reach(top)
	return best
}

func write(f *Folder) string {
	if f == nil {
		return "." // say so when nothing is there
	}
	return fmt.Sprintf("%d %s %s", f.size, write(f.left), write(f.right))
}

func read(words *[]string) *Folder {
	word := (*words)[0]
	*words = (*words)[1:]
	if word == "." {
		return nil
	}
	size, _ := strconv.Atoi(word)
	left := read(words) // left first, as it was written
	right := read(words)
	return &Folder{size, left, right}
}

func main() {
	four := &Folder{4, nil, &Folder{size: 6}}
	top := &Folder{2, &Folder{5, &Folder{size: 3}, four}, &Folder{size: 1}}
	fmt.Println("total size:  ", total(top))
	fmt.Println("height:      ", height(top))
	fmt.Println("paths:       ", strings.Join(paths(top, ""), " "))
	fmt.Println("longest walk:", longestWalk(top))
	fmt.Println("as text:     ", write(top))
	words := strings.Fields(write(top))
	again := read(&words)
	fmt.Println("read back:   ", write(again), " total", total(again))
}
```

</div>
</div>

## In your standard library

None of the three has a general tree type, and you will not miss it. A tree is a node with two fields, and its rules depend on your problem. What you do find are trees that are already there, waiting to be walked:

| | Trees you meet |
| --- | --- |
| Python | `ast.parse(source)` gives your program as a tree. `os.walk` goes through folders. `json.loads` gives dicts within dicts. |
| Rust | `std::fs::read_dir`, one folder at a time. `enum` types with `Box` are how every parser in Rust describes its tree. |
| Go | `filepath.WalkDir` goes through folders. `go/ast` holds Go programs. |

## Put it to work

### An expression as a tree

*Store `(5 − 2) × (4 + 6)` so that a program can work it out, and print it again with only the brackets it needs.*

In a tree, no brackets are needed. The multiplication is at the top, with the two things to be multiplied below it. What is lower is done first.

```text
        *
      /   \
     -     +
    / \   / \
   5   2 4   6
```

The value is a question to the children: work out left, work out right, combine. Printing is the same, with one extra thought. Put brackets round a child if it binds *less* tightly than its parent.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from dataclasses import dataclass

RANK = {"+": 1, "-": 1, "*": 2, "/": 2}


@dataclass
class Node:
    label: str  # a number, or one of + - * /
    left: Node | None = None
    right: Node | None = None


def value(node: Node) -> float:
    if node.left is None:
        return float(node.label)
    a, b = value(node.left), value(node.right)
    return {"+": a + b, "-": a - b, "*": a * b}[node.label] if node.label != "/" else a / b


def text(node: Node) -> str:
    if node.left is None:
        return node.label
    rank = RANK[node.label]
    left, right = text(node.left), text(node.right)
    if RANK.get(node.left.label, 3) < rank:
        left = f"({left})"
    if RANK.get(node.right.label, 3) < rank + (node.label in "-/"):  # a - (b - c). True counts as 1
        right = f"({right})"
    return f"{left} {node.label} {right}"


if __name__ == "__main__":
    n = Node
    for tree in [
        n("*", n("-", n("5"), n("2")), n("+", n("4"), n("6"))),
        n("-", n("5"), n("-", n("2"), n("+", n("4"), n("6")))),
        n("+", n("5"), n("*", n("2"), n("4"))),
    ]:
        print(f"{text(tree)} = {value(tree):g}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
enum Node {
    Number(f64),
    Op(char, Box<Node>, Box<Node>),
}
use Node::{Number, Op};

fn value(node: &Node) -> f64 {
    match node {
        Number(n) => *n,
        Op(op, left, right) => {
            let (a, b) = (value(left), value(right));
            match op {
                '+' => a + b,
                '-' => a - b,
                '*' => a * b,
                _ => a / b,
            }
        }
    }
}

fn rank(node: &Node) -> u8 {
    match node {
        Number(_) => 3,
        Op('*' | '/', ..) => 2,
        Op(..) => 1,
    }
}

fn text(node: &Node) -> String {
    let Op(op, left, right) = node else {
        return value(node).to_string();
    };
    let bracket = |inner: &Node, needed: u8| match rank(inner) < needed {
        true => format!("({})", text(inner)),
        false => text(inner),
    };
    let strict = u8::from("-/".contains(*op)); // a - (b - c)
    format!(
        "{} {op} {}",
        bracket(left, rank(node)),
        bracket(right, rank(node) + strict)
    )
}

fn main() {
    let n = |x: i32| Number(x.into());
    let op = |op, a, b| Op(op, Box::new(a), Box::new(b));
    for tree in [
        op('*', op('-', n(5), n(2)), op('+', n(4), n(6))),
        op('-', n(5), op('-', n(2), op('+', n(4), n(6)))),
        op('+', n(5), op('*', n(2), n(4))),
    ] {
        println!("{} = {}", text(&tree), value(&tree));
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"strconv"
	"strings"
)

type Node struct {
	label       string // a number, or one of + - * /
	left, right *Node
}

func value(n *Node) float64 {
	if n.left == nil {
		number, _ := strconv.ParseFloat(n.label, 64)
		return number
	}
	a, b := value(n.left), value(n.right)
	switch n.label {
	case "+":
		return a + b
	case "-":
		return a - b
	case "*":
		return a * b
	default:
		return a / b
	}
}

func rank(n *Node) int {
	switch n.label {
	case "+", "-":
		return 1
	case "*", "/":
		return 2
	default:
		return 3
	}
}

func text(n *Node) string {
	if n.left == nil {
		return n.label
	}
	left, right, needed := text(n.left), text(n.right), rank(n)
	if rank(n.left) < needed {
		left = "(" + left + ")"
	}
	if strings.Contains("-/", n.label) { // a - (b - c)
		needed++
	}
	if rank(n.right) < needed {
		right = "(" + right + ")"
	}
	return left + " " + n.label + " " + right
}

func main() {
	n := func(label string) *Node { return &Node{label: label} }
	op := func(label string, a, b *Node) *Node { return &Node{label, a, b} }
	for _, tree := range []*Node{
		op("*", op("-", n("5"), n("2")), op("+", n("4"), n("6"))),
		op("-", n("5"), op("-", n("2"), op("+", n("4"), n("6")))),
		op("+", n("5"), op("*", n("2"), n("4"))),
	} {
		fmt.Printf("%s = %g\n", text(tree), value(tree))
	}
}
```

</div>
</div>

```text
(5 - 2) * (4 + 6) = 30
5 - (2 - (4 + 6)) = 13
5 + 2 * 4 = 13
```

The second line shows the trap. `5 − (2 − x)` needs its brackets although both operators are equally strong, because subtraction is not the same from both sides. The last line needs none.

Every compiler has this tree inside it. The [stack page](/data-structures/lists/stack/) computed directly from the text. With a tree you can also simplify, print, translate or take a derivative.

### What changed between two versions?

*Two copies of a folder with 65,536 files, on two computers. Which files differ? Sending all of them to compare is too slow.*

Give each file a **seal**, a hash of its content. Then give each folder a seal made from the seals of its two parts. If a file changes, so does its seal, and therefore that of the folder around it, and so on up to the root. A change anywhere is visible at the very top.

Now compare from the top. Equal seals mean that everything below is equal, so stop. Different seals mean: ask both children.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from hashlib import sha256


class Node:
    """A file, or a folder with two parts. The seal depends on everything inside."""

    def __init__(self, name: str, content: str = "", parts: tuple[Node, ...] = ()) -> None:
        self.name, self.parts = name, parts
        inside = content + "".join(part.seal for part in parts)
        self.seal = sha256(f"{name}:{inside}".encode()).hexdigest()


compared = 0


def changes(old: Node, new: Node) -> list[str]:
    global compared
    compared += 1
    if old.seal == new.seal:
        return []  # nothing below can differ, so do not look
    if not old.parts:
        return [new.name]
    return [name for pair in zip(old.parts, new.parts) for name in changes(*pair)]


def build(first: int, last: int, edited: set[int]) -> Node:
    """Files first..last-1, as a tree of folders of two."""
    if last - first == 1:
        return Node(f"file{first}", "edited" if first in edited else "original")
    middle = (first + last) // 2
    return Node("folder", parts=(build(first, middle, edited), build(middle, last, edited)))


if __name__ == "__main__":
    before = build(0, 65_536, set())
    after = build(0, 65_536, {5, 40_000})
    print("changed:", *changes(before, after))
    print("compared", compared, "of", 2 * 65_536 - 1, "nodes")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::hash::{DefaultHasher, Hash, Hasher};

/// A file, or a folder with two parts. The seal depends on everything inside.
struct Node {
    name: String,
    parts: Vec<Node>,
    seal: u64, // use a cryptographic hash when someone might want to cheat
}

impl Node {
    fn new(name: String, content: &str, parts: Vec<Node>) -> Self {
        let mut hasher = DefaultHasher::new();
        (&name, content).hash(&mut hasher);
        parts.iter().for_each(|part| part.seal.hash(&mut hasher));
        Node {
            name,
            parts,
            seal: hasher.finish(),
        }
    }
}

fn changes<'a>(old: &Node, new: &'a Node, compared: &mut usize) -> Vec<&'a str> {
    *compared += 1;
    if old.seal == new.seal {
        return vec![]; // nothing below can differ, so do not look
    }
    if old.parts.is_empty() {
        return vec![&new.name];
    }
    let pairs = old.parts.iter().zip(&new.parts);
    pairs.flat_map(|(a, b)| changes(a, b, compared)).collect()
}

/// Files first..last-1, as a tree of folders of two.
fn build(first: usize, last: usize, edited: &[usize]) -> Node {
    if last - first == 1 {
        let content = if edited.contains(&first) {
            "edited"
        } else {
            "original"
        };
        return Node::new(format!("file{first}"), content, vec![]);
    }
    let middle = (first + last) / 2;
    let parts = vec![build(first, middle, edited), build(middle, last, edited)];
    Node::new("folder".to_string(), "", parts)
}

fn main() {
    let before = build(0, 65_536, &[]);
    let after = build(0, 65_536, &[5, 40_000]);
    let mut compared = 0;
    println!(
        "changed: {}",
        changes(&before, &after, &mut compared).join(" ")
    );
    println!("compared {compared} of {} nodes", 2 * 65_536 - 1);
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"crypto/sha256"
	"fmt"
	"slices"
	"strings"
)

// Node is a file, or a folder with two parts. The seal depends on everything inside.
type Node struct {
	name  string
	parts []*Node
	seal  [32]byte
}

func NewNode(name, content string, parts ...*Node) *Node {
	inside := []byte(name + ":" + content)
	for _, part := range parts {
		inside = append(inside, part.seal[:]...)
	}
	return &Node{name, parts, sha256.Sum256(inside)}
}

var compared int

func changes(before, after *Node) (names []string) {
	compared++
	if before.seal == after.seal {
		return nil // nothing below can differ, so do not look
	}
	if len(before.parts) == 0 {
		return []string{after.name}
	}
	for i := range before.parts {
		names = append(names, changes(before.parts[i], after.parts[i])...)
	}
	return names
}

// build makes files first..last-1, as a tree of folders of two.
func build(first, last int, edited ...int) *Node {
	if last-first == 1 {
		content := "original"
		if slices.Contains(edited, first) {
			content = "edited"
		}
		return NewNode(fmt.Sprintf("file%d", first), content)
	}
	middle := (first + last) / 2
	return NewNode("folder", "", build(first, middle, edited...), build(middle, last, edited...))
}

func main() {
	before := build(0, 65_536)
	after := build(0, 65_536, 5, 40_000)
	fmt.Println("changed:", strings.Join(changes(before, after), " "))
	fmt.Println("compared", compared, "of", 2*65_536-1, "nodes")
}
```

</div>
</div>

```text
changed: file5 file40000
compared 63 of 131071 nodes
```

Two changed files among 65,536 were found by comparing 63 seals. This is called a **Merkle tree**. Git uses it to see at once which folders differ between two commits. Databases such as Cassandra use it to repair copies that have drifted apart, and blockchains use it to prove that one payment is in a block.

## Where it is used

- **Documents.** A web page is a tree of elements. So are JSON, XML and the views of a mobile app.
- **Programs.** Compilers, linters and formatters all turn text into a tree first, then work on the tree.
- **Files.** Folders within folders, on every computer.
- **Decisions.** "Is it raining? If yes…" A decision tree asks one question per node. Hundreds of them together are a [random forest](/ai/ml/trees-and-forests/).
- **Other data structures.** Search trees, heaps, segment trees and k-d trees are binary trees with one additional rule. The rule is what the following pages are about.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- The data is nested by nature.
- You split a problem in two, and each half in two again.
- You need to describe "this part, and everything inside it".

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- The data is a plain sequence.
- Something can have two parents, or point back to where you came from. That is a [graph](/data-structures/graphs/).
- You want to find values quickly. A tree without a rule about order does not help.

</div>
</div>

## Drawbacks

- **No help with searching.** Without a rule about where things go, you must look everywhere.
- **It can degenerate.** Nothing stops it from becoming a chain.
- **Scattered in memory.** Like linked lists, each step may lead to a distant place.
- **Recursion has a limit.** Python stops at about 1,000 calls. For trees that can be deep, use a [stack of your own](/data-structures/lists/stack/).

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Find values, keep them in order | [Binary search tree](/data-structures/trees/binary-search-tree/) | One rule about left and right. |
| Always know the smallest | [Heap](/data-structures/trees/heaps/) | One rule about parents and children, and no pointers at all. |
| More than two children | A node with a *list* of children | "Ask your children" works the same, with a loop. |
| Shared parts, or cycles | [Graph](/data-structures/graphs/) | Then you must remember where you have been. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "it consists of smaller ones of the same kind" | A formula, a tournament, a folder. |
| "this part, and everything in it" | A node with all that hangs below it. |
| "depending on the answer, ask the next question" | Every question has two ways out. |

**Change one sentence.** "Every employee has one boss." A tree. "Some employees have two." Now there are two ways up, and it is a [graph](/data-structures/graphs/).

**The question that decides.** If both halves tell me their answer, can I work out the answer for the whole? Then the program is three lines long: ask the left, ask the right, combine.

## Check yourself

<details class="check">
<summary>What is the height of a tree with one node? Of the empty tree?</summary>
<p>1 and 0, counting nodes as on this page.</p>
</details>

<details class="check">
<summary>A tree has 100 nodes. How many lines connect them?</summary>
<p>99. Every node except the root has exactly one line to its parent.</p>
</details>

<details class="check">
<summary>What are the smallest and the largest height that 15 nodes can have?</summary>
<p>4, when every row is full (1 + 2 + 4 + 8 = 15), and 15, when each node has one child.</p>
</details>

<details class="check">
<summary>Write, in one line, a function that counts the leaves. What does it hear from below?</summary>
<p>Empty tree: 0. No children: 1. Otherwise <code>leaves(left) + leaves(right)</code>. It hears the number of leaves on each side.</p>
</details>

<details class="check">
<summary>You must check whether a tree is balanced: at every node, the two heights differ by at most one. What goes up?</summary>
<p>The height, because the parent needs it. Whether anything below was out of balance is a second fact. Hand up both, or use −1 as a height that means "already out of balance".</p>
</details>

## Practice

The expected results are in brackets. “The tree of this page” is the one that the complete program builds. As text it is `2 5 3 . . 4 . 6 . . 1 . .`

1. **Mirror.** Swap left and right everywhere. (`2 1 . . 5 4 6 . . . 3 . .`)
2. **Same tree.** Do two trees have the same shape and the same values? (`1 2 . . .` and `1 . 2 . .` have the same values, but not the same shape)
3. **A path with a given sum.** Is there a way from the root to a leaf that adds up to 17? And to 11? (In the tree of this page: yes, and no)
4. **The best path sum.** Find the walk whose values add up to the most. Values may be negative. (`-10 9 . . 20 15 . . 7 . .` gives 42, from 15, 20 and 7. A tree with only a −3 gives −3.)
5. **View from the right.** List the nodes that you see when you stand on the right side of the tree. (In the tree of this page: 2 1 4 6)
6. **Rebuild.** Given the values in the order "root, left, right" and also in the order "left, root, right", all different, rebuild the tree. (3 9 20 15 7 and 9 3 15 20 7 give `3 9 . . 20 15 . . 7 . .`)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Mirror both children, then swap them.</p>
<p><strong>2.</strong> Both empty: yes. One empty: no. Otherwise equal values, and same left, and same right.</p>
<p><strong>3.</strong> Down goes what is still missing. A leaf checks whether its value is exactly that. Do not ask at the empty tree whether nothing is missing any more: 2, 5 and 4 make 11, but the 4 is not a leaf.</p>
<p><strong>4.</strong> As in Step 5, with sums in place of counts. A side with a negative sum is better left out, so use 0 for it. But the walk must have at least one node, so do not begin with 0 as the best.</p>
<p><strong>5.</strong> Pass the depth down and visit the right side first. The first node you meet at each depth is the one you see.</p>
<p><strong>6.</strong> The first value of the first order is the root. Find it in the second order: what is to its left there is the left tree, and that also tells you how many values belong to it in the first order. A hash map from value to position makes it <code>O(n)</code>.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def mirror(node: Folder | None) -> Folder | None:  # 1. as a new tree
    if node is None:
        return None
    return Folder(node.size, mirror(node.right), mirror(node.left))


def same(a: Folder | None, b: Folder | None) -> bool:  # 2.
    if a is None or b is None:
        return a is b  # both must be empty
    return a.size == b.size and same(a.left, b.left) and same(a.right, b.right)


def has_path(node: Folder | None, missing: int) -> bool:  # 3. a leaf decides
    if node is None:
        return False
    if node.left is None and node.right is None:
        return node.size == missing
    rest = missing - node.size
    return has_path(node.left, rest) or has_path(node.right, rest)


def best_sum(top: Folder) -> int:  # 4. `longest_walk` with sums
    best = top.size

    def reach(node: Folder | None) -> int:
        nonlocal best
        if node is None:
            return 0
        left, right = max(reach(node.left), 0), max(reach(node.right), 0)
        best = max(best, left + node.size + right)
        return node.size + max(left, right)

    reach(top)
    return best


def from_the_right(node: Folder | None, depth: int = 0, seen=None) -> list[int]:
    # 5. the first one at each depth counts, if you visit the right side first
    seen = [] if seen is None else seen
    if node is not None:
        if depth == len(seen):
            seen.append(node.size)
        from_the_right(node.right, depth + 1, seen)
        from_the_right(node.left, depth + 1, seen)
    return seen


def rebuild(root_first: list[int], in_order: list[int]) -> Folder | None:  # 6.
    place = {value: i for i, value in enumerate(in_order)}

    def part(first: int, start: int, count: int) -> Folder | None:
      # `count` values: from `first` in one order, and from `start` in the other
      
        if count == 0:
            return None
        root = root_first[first]
        left = place[root] - start  # so many are on the left
        return Folder(
            root,
            part(first + 1, start, left),
            part(first + 1 + left, start + left + 1, count - left - 1),
        )

    return part(0, 0, len(in_order))


if __name__ == "__main__":
    top = read("2 5 3 . . 4 . 6 . . 1 . .")
    print(write(mirror(top)))
    print(same(top, read(write(top))), end=" ")
    print(same(read("1 2 . . ."), read("1 . 2 . .")))
    print(has_path(top, 17), has_path(top, 11))
    print(best_sum(read("-10 9 . . 20 15 . . 7 . .")), best_sum(read("-3 . .")))
    print(from_the_right(top))
    print(write(rebuild([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])))
```

</details>
