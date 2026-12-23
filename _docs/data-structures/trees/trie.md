---
title: Trie (Prefix Tree)
description: A tree that stores words by their shared beginnings. Build one with search, autocomplete and safe deletion, shrink it into a radix tree, and use it for search suggestions and internet routing.
level: Intermediate
time: 35 min
prereqs:
  - /data-structures/trees/binary-tree/
  - /data-structures/hashing/hash-table/
next:
  - /algorithms/string-based/aho-corasick/
  - /data-structures/storage/b-tree/
---

## The problem

You are building the search box of an online dictionary with 73,445 words. After every key the reader presses, the box should list the words that begin with what they have typed. They type `a`, `au`, `aut`, `auto`, `autom`. That is five questions for one word, and thousands of people are typing at the same time.

A [hash set](/data-structures/hashing/hash-table/) is the usual answer to "is this in my collection?", and it is instant for whole words. Ask it for everything beginning with `autom` and it is no help. Hashing scatters `automata` and `automatic` to unrelated places on purpose. All that is left is to test all 73,445 words, five times over, to find the 16 that match.

A sorted list does better, because words with the same beginning sit next to each other. We will come back to it, since it is a serious rival. But look at what a sorted list stores:

```text
automatic
automatically
automatics
automating
automation
```

Fifty-two letters, and most of each line repeats the line above. The repetition is not just waste. It is information: these words belong together. A list only hints at it. So the question for this page is: **what if the shared beginning were stored once, and were itself the place where you look?**

## Building the idea

Six words run through every step: `car`, `card`, `care`, `cat`, `do`, `dog`.

### Step 1: Merge the beginnings

Write `car` and `cat` side by side. They agree on `c` and `a` and then part ways. Draw the agreement once and let the disagreement branch. Do that for all six:

```text
        (root)
        /    \
       c      d
       |      |
       a      o
      / \     |
     r   t    g
    / \
   d   e
```

This is a **trie**, usually said "try", from the middle of the word *retrieval*. It is also called a **prefix tree**. The six words have 19 letters between them, and the tree holds 9.

### Step 2: A node is a beginning, not a letter

This is the step that makes everything else obvious, so slow down here. What does the node marked `r` *mean*?

It does not mean "the letter r". If the set also held `for`, there would be a second `r` elsewhere in the tree, and it would be a different node. This one stands for **the whole path that leads to it: `car`**. The letters are really labels on the branches, and each node is a **prefix**, a beginning that at least one stored word shares.

Now look at the search box again. After the reader has typed `ca`, there is exactly one node that stands for `ca`. Everything that begins with `ca` hangs below it, and nothing else does. **Finding all the matches is no longer a search through words. It is a walk of two steps, and you are standing on the answer.**

### Step 3: Mark where words end

Is `car` in the set? Walk c, a, r. You arrive, so yes. Is `ca` in the set? Walk c, a. You arrive again, but nobody ever stored `ca`. It is only the beginning of other words.

Arriving is not enough. The tree must record which nodes are the end of a word, so each node carries one yes-or-no **end mark**. Six nodes would have one here: `car`, `card`, `care`, `cat`, `do` and `dog`. Notice that `car` has a mark *and* children. A word can end in the middle of a branch.

A lookup therefore has three possible outcomes, and it is worth being able to name them:

| You look for | What happens | Answer |
| --- | --- | --- |
| `cars` | At `car` there is no branch for `s` | Not a word, and no word starts like this |
| `ca` | You arrive, no mark | Not a word, but some words start like this |
| `car` | You arrive, marked | A word |

A hash set can only tell you yes or no. The middle row is what you came for.

### Step 4: The cost depends on the word, not on the collection

Looking up `care` takes four steps, one per letter. How many steps would it take in a trie with a million words? Four. **The size of the collection never enters the calculation.**

Inserting is the same walk. Take each branch that exists and create each one that does not, then mark the last node. Inserting `card` when `car` is already there costs a single new node.

One extra number per node turns out to be very useful: **how many words end here or below**. The insert walk passes through exactly the nodes whose number should go up by one, so keeping it is nearly free. "How many words start with `ca`?" is then answered by walking two steps and reading 4, without visiting the words.

### Step 5: Delete without cutting anyone else off

Delete `card`. The tempting move is to erase its nodes. But `c`, `a` and `r` are also holding up `car`, `care` and `cat`. Only the `d` belongs to `card` alone.

The counts from Step 4 settle it. Walk down the word, taking one off each count. **The first node that drops to zero has no other user, so cut the branch there** and everything below goes with it. If no count reaches zero, as when you delete `car` while `card` and `care` remain, then only the end mark is removed and no node goes.

### Step 6: Face the memory bill

So far a trie sounds like pure gain. Here is the catch. Storing 9 letters in place of 19 sounds thrifty, but a node is far bigger than a letter. If every node holds an array with one slot for each of the 26 letters, at 8 bytes a slot, that is 208 bytes to store one character, and most of the slots are empty.

There are two repairs, and real tries use both.

**Store only the branches that exist.** Give each node a small map, or a short sorted list, in place of 26 fixed slots. It costs a little time per step and saves most of the space.

**Merge the chains.** Load the dictionary from the start of this page and count:

| | Count |
| --- | --- |
| Words | 73,445 |
| Letters in all the words | 594,139 |
| Nodes in the trie | 170,374 |
| Nodes with exactly one child | 91,910 |
| Nodes left after merging chains | 90,450 |

More than half of the nodes have a single child. They are not decisions, just corridors: after `interv` in this set, there may be nowhere to go but `i`. A node that is not the end of a word and has only one way on can be folded into its child, so that a branch carries several letters at a time:

```text
   (root)                       (root)
     |                            |
     i                          inter
     n                          /    \
     t            becomes    view    nal
     e
     r
    / \
   v   n
   i   a
   e   l
   w
```

This is a **radix tree**, or compressed trie. After merging, every node that is left either ends a word or is a genuine fork. That puts a ceiling on the size. At every fork, at least one more branch begins, and every branch leads to a word of its own in the end. So there are fewer forks than words, and a radix tree with `n` words has fewer than `2n` nodes, however long the words are.

### Step 7: The rival, honestly

A sorted list keeps matching words together, and [binary search](/algorithms/searching/binary-search/) finds where they start. For our dictionary that is about 17 comparisons, well under a microsecond, with no nodes and no pointers. If your words are loaded once and only ever asked "what starts with this?", **the sorted list is usually the better choice**, and it is five lines long.

The trie wins when one of these is true:

- **You move one letter at a time.** A trie walk can be paused. Keep the current node, and the next key press is a single step rather than a new search.
- **You need the longest match, not a given one.** "Which of my entries is the longest beginning of this input?" is one walk down a trie. That is the question a router asks for every packet.
- **You want to hang something on each prefix**, such as a count or a list of best suggestions.
- **Words come and go constantly.** Inserting into the middle of a sorted list shifts everything after it.
- **You search for all the words at once inside a longer text.** That is [Aho-Corasick](/algorithms/string-based/aho-corasick/), and a trie is its starting point.

## What people get wrong

- **"Reaching the last letter means the word is there."** It means some word starts that way. Check the end mark.
- **"A trie saves memory because it shares letters."** It stores fewer letters and far more pointers. A plain trie usually takes several times the memory of the word list. Radix trees win some of that back.
- **"A trie is faster than a hash table for lookups."** Hashing the word reads each of its letters once, just as the walk does, and then makes about one jump in memory. The trie makes one jump per letter. For whole words, the hash table wins. The trie earns its place on questions about beginnings.
- **"The letters live in the nodes."** Drawings, including the one on this page, put them there to save space. In code, the letter is the key you used to get to the child.
- **"Tries are for English words."** Anything that is a sequence works: digits of phone numbers, bits of an address, path segments of a URL, bytes of a key.

## Try it yourself

A teal dot marks the end of a word.

{% include viz.html type="trie" %}

1. **Search** for `care`, then change the word to `ca` and search again. Both walks arrive. Only one finds a dot.
2. Search for `cars`. Watch where the walk falls off.
3. Type `ca` and press **List prefix**. After two steps the walk is over, and the rest is collecting.
4. **Insert** `cart`, and read how many nodes it cost. Then insert `zebra`.
5. **Delete** `card`: one node goes. Then delete `car`: no node goes, because `care` still passes through it. Now delete `cart` and then `care`, and see how far the last cut runs.

## Operations and their cost

`m` is the length of the word or prefix, and `k` is the number of letters in the matches.

| Operation | Time | Why |
| --- | --- | --- |
| Insert, look up, delete | `O(m)` | One step per letter. The number of stored words does not matter. |
| Is anything stored under this prefix? How many? | `O(m)` | Walk to the node and read its count. |
| List every match | `O(m + k)` | Walk down, then visit only nodes that lead to matches. |
| Longest stored beginning of an input | `O(m)` | One walk, remembering the last end mark passed. |
| All words in order | `O(total letters)` | Visit children alphabetically. |

The space is one node per distinct prefix. That is at most the total number of letters, and 29% of it for our dictionary.

## Build it by hand

You will build a trie with lookup, counting, autocomplete and deletion in about 60 lines. The children live in a map. Python and Go use a hash map and sort the letters when listing, and Rust uses a `BTreeMap`, which keeps them sorted.

### Build 1: The node

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    def __init__(self) -> None:
        self.kids: dict[str, Node] = {}  # next letter -> child
        self.is_word = False  # does a word end exactly here?
        self.words = 0  # how many words end here or anywhere below


class Trie:
    def __init__(self) -> None:
        self.root = Node()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
#[derive(Default)]
struct Node {
    kids: BTreeMap<char, Node>, // next letter -> child, kept in order
    is_word: bool,              // does a word end exactly here?
    words: usize,               // how many words end here or anywhere below
}

#[derive(Default)]
struct Trie {
    root: Node,
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Node struct {
	kids   map[rune]*Node // next letter -> child
	isWord bool           // does a word end exactly here?
	words  int            // how many words end here or anywhere below
}

func newNode() *Node { return &Node{kids: map[rune]*Node{}} }

type Trie struct{ root *Node }
```

</div>
</div>

There is no letter in the node. It is the key in the parent's `kids` map, which is Step 2 in code.

### Build 2: Walk

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def walk(self, prefix: str) -> Node | None:
    """The node that stands for `prefix`, or None if no word starts with it."""
    node = self.root
    for letter in prefix:
        if letter not in node.kids:
            return None
        node = node.kids[letter]
    return node

def contains(self, word: str) -> bool:
    node = self.walk(word)
    return node is not None and node.is_word

def count(self, prefix: str) -> int:
    node = self.walk(prefix)
    return node.words if node else 0
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// The node that stands for `prefix`, or None if no word starts with it.
fn walk(&self, prefix: &str) -> Option<&Node> {
    let mut node = &self.root;
    for letter in prefix.chars() {
        node = node.kids.get(&letter)?;
    }
    Some(node)
}

fn contains(&self, word: &str) -> bool {
    self.walk(word).is_some_and(|node| node.is_word)
}

fn count(&self, prefix: &str) -> usize {
    self.walk(prefix).map_or(0, |node| node.words)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// walk returns the node that stands for prefix, or nil if no word starts with it.
func (t *Trie) walk(prefix string) *Node {
	node := t.root
	for _, letter := range prefix {
		node = node.kids[letter]
		if node == nil {
			return nil
		}
	}
	return node
}

func (t *Trie) Contains(word string) bool {
	node := t.walk(word)
	return node != nil && node.isWord
}

func (t *Trie) Count(prefix string) int {
	if node := t.walk(prefix); node != nil {
		return node.words
	}
	return 0
}
```

</div>
</div>

Every question about a trie starts with the same walk, so write it once. `contains` and `count` show the difference from Step 3: the first asks for the end mark and the second does not care.

### Build 3: Insert

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def insert(self, word: str) -> bool:
    """Add a word. Returns False if it was already there."""
    if self.contains(word):
        return False  # otherwise the counts below would go wrong
    node = self.root
    node.words += 1
    for letter in word:
        node = node.kids.setdefault(letter, Node())
        node.words += 1
    node.is_word = True
    return True
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Add a word. Returns false if it was already there.
fn insert(&mut self, word: &str) -> bool {
    if self.contains(word) {
        return false; // otherwise the counts below would go wrong
    }
    let mut node = &mut self.root;
    node.words += 1;
    for letter in word.chars() {
        node = node.kids.entry(letter).or_default();
        node.words += 1;
    }
    node.is_word = true;
    true
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Insert adds a word. It returns false if the word was already there.
func (t *Trie) Insert(word string) bool {
	if t.Contains(word) {
		return false // otherwise the counts below would go wrong
	}
	node := t.root
	node.words++
	for _, letter := range word {
		if node.kids[letter] == nil {
			node.kids[letter] = newNode()
		}
		node = node.kids[letter]
		node.words++
	}
	node.isWord = true
	return true
}
```

</div>
</div>

`setdefault(letter, Node())` gives the child for this letter, and puts a new node there first if there is none.

The early return matters. Inserting `car` twice must not add to the counts twice, or deleting it once would leave a branch that can never be cut.

### Build 4: Autocomplete

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def complete(self, prefix: str) -> list[str]:
    """Every word that starts with `prefix`, in alphabetical order."""
    out: list[str] = []

    def collect(node: Node, so_far: str) -> None:
        if node.is_word:
            out.append(so_far)
        for letter in sorted(node.kids):
            collect(node.kids[letter], so_far + letter)

    start = self.walk(prefix)
    if start:
        collect(start, prefix)
    return out
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Every word that starts with `prefix`, in alphabetical order.
fn complete(&self, prefix: &str) -> Vec<String> {
    fn collect(node: &Node, so_far: &mut String, out: &mut Vec<String>) {
        if node.is_word {
            out.push(so_far.clone());
        }
        for (&letter, kid) in &node.kids {
            so_far.push(letter);
            collect(kid, so_far, out);
            so_far.pop();
        }
    }
    let mut out = Vec::new();
    if let Some(start) = self.walk(prefix) {
        collect(start, &mut prefix.to_string(), &mut out);
    }
    out
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Complete lists every word that starts with prefix, in alphabetical order.
func (t *Trie) Complete(prefix string) []string {
	var out []string
	var collect func(node *Node, soFar string)
	collect = func(node *Node, soFar string) {
		if node.isWord {
			out = append(out, soFar)
		}
		for _, letter := range slices.Sorted(maps.Keys(node.kids)) {
			collect(node.kids[letter], soFar+string(letter))
		}
	}
	if start := t.walk(prefix); start != nil {
		collect(start, prefix)
	}
	return out
}
```

</div>
</div>

`collect` visits the node first and then its children in order, so `car` comes out before `card`. This is a pre-order walk, the same as on the [tree traversals page](/algorithms/tree/traversals/), and it gives alphabetical order for free.

### Build 5: Delete

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def remove(self, word: str) -> bool:
    if not self.contains(word):
        return False
    node = self.root
    node.words -= 1
    for letter in word:
        child = node.kids[letter]
        child.words -= 1
        if child.words == 0:  # nobody else uses this branch: cut it here
            del node.kids[letter]
            return True
        node = child
    node.is_word = False
    return True
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn remove(&mut self, word: &str) -> bool {
    if !self.contains(word) {
        return false;
    }
    let mut node = &mut self.root;
    node.words -= 1;
    for letter in word.chars() {
        let kid = node.kids.get_mut(&letter).unwrap();
        kid.words -= 1;
        if kid.words == 0 {
            node.kids.remove(&letter); // nobody else uses this branch: cut it here
            return true;
        }
        node = node.kids.get_mut(&letter).unwrap();
    }
    node.is_word = false;
    true
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (t *Trie) Remove(word string) bool {
	if !t.Contains(word) {
		return false
	}
	node := t.root
	node.words--
	for _, letter := range word {
		child := node.kids[letter]
		child.words--
		if child.words == 0 { // nobody else uses this branch: cut it here
			delete(node.kids, letter)
			return true
		}
		node = child
	}
	node.isWord = false
	return true
}
```

</div>
</div>

The existence check comes first, because by the time the loop finds that a word is missing it would already have changed some counts. Cutting a branch needs no clean-up below: everything under a node with zero words was used by this word only.

### Build 6: Measure

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def sizes(self) -> tuple[int, int]:
    """Nodes below the root, and how many would be left if chains were merged."""
    nodes = kept = 0
    stack = list(self.root.kids.values())
    while stack:
        node = stack.pop()
        nodes += 1
        if node.is_word or len(node.kids) != 1:
            kept += 1
        stack.extend(node.kids.values())
    return nodes, kept
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Nodes below the root, and how many would be left if chains were merged.
fn sizes(&self) -> (usize, usize) {
    let (mut nodes, mut kept) = (0, 0);
    let mut stack: Vec<&Node> = self.root.kids.values().collect();
    while let Some(node) = stack.pop() {
        nodes += 1;
        if node.is_word || node.kids.len() != 1 {
            kept += 1;
        }
        stack.extend(node.kids.values());
    }
    (nodes, kept)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Sizes counts the nodes below the root, and how many would be left if chains
// were merged.
func (t *Trie) Sizes() (nodes, kept int) {
	stack := slices.Collect(maps.Values(t.root.kids))
	for len(stack) > 0 {
		node := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		nodes++
		if node.isWord || len(node.kids) != 1 {
			kept++
		}
		stack = slices.AppendSeq(stack, maps.Values(node.kids))
	}
	return nodes, kept
}
```

</div>
</div>

The second number counts the nodes that would survive the chain merging of Step 6: ends of words, forks and leaves.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
trie = Trie()
words = ["car", "card", "care", "cat", "do", "dog"]
for w in words:
    trie.insert(w)
print("letters:", sum(len(w) for w in words), "nodes:", trie.sizes()[0])
for w in ["car", "ca", "cars"]:
    print(f"contains {w}: {trie.contains(w)}")
print("starts with ca:", trie.count("ca"), trie.complete("ca"))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let mut trie = Trie::default();
let words = ["car", "card", "care", "cat", "do", "dog"];
for w in words {
    trie.insert(w);
}
let letters: usize = words.iter().map(|w| w.len()).sum();
println!("letters: {letters} nodes: {}", trie.sizes().0);
for w in ["car", "ca", "cars"] {
    println!(
        "contains {w}: {}",
        if trie.contains(w) { "True" } else { "False" }
    );
}
println!(
    "starts with ca: {} {}",
    trie.count("ca"),
    show(&trie.complete("ca"))
);

fn show(words: &[String]) -> String {
    format!("['{}']", words.join("', '"))
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func title(b bool) string {
	if b {
		return "True"
	}
	return "False"
}

func show(words []string) string {
	return "['" + strings.Join(words, "', '") + "']"
}

trie := &Trie{newNode()}
words := []string{"car", "card", "care", "cat", "do", "dog"}
letters := 0
for _, w := range words {
	trie.Insert(w)
	letters += len(w)
}
nodes, _ := trie.Sizes()
fmt.Println("letters:", letters, "nodes:", nodes)
for _, w := range []string{"car", "ca", "cars"} {
	fmt.Printf("contains %s: %s\n", w, title(trie.Contains(w)))
}
fmt.Println("starts with ca:", trie.Count("ca"), show(trie.Complete("ca")))
```

</div>
</div>

### Check it

The complete program below goes on after these lines. It takes some words out and puts two new ones in, and it prints this:

```text
letters: 19 nodes: 9
contains car: True
contains ca: False
contains cars: False
starts with ca: 4 ['car', 'card', 'care', 'cat']
without car: ['card', 'care', 'cat'] nodes: 9
without card, care: ['cat', 'do', 'dog'] nodes: 6
nodes: 18, chains merged: 6
```

- 19 letters fit in 9 nodes, as drawn in Step 1.
- `car` is a word, `ca` is only a beginning, and `cars` falls off.
- Removing `car` leaves the node count at 9: only a mark was removed. Removing `card` and `care` then takes three nodes away, the `d`, the `e` and finally the `r` that nobody needs any more.
- `interview` and `internal` add 12 nodes. With the chains merged, the whole set needs 6.

**Break 1: trust the arrival.** In `contains`, return `node is not None` and drop the end mark.

```text
contains car: True
contains ca: True
contains cars: False
```

`ca` has become a word. Worse, `insert("ca")` would now report that it is already there and never store it.

**Break 2: forget to lower the counts.** Delete the line `child.words -= 1` in `remove`.

```text
without car: ['card', 'care', 'cat'] nodes: 9
without card, care: ['cat', 'do', 'dog'] nodes: 9
nodes: 21, chains merged: 10
```

The words disappear from the listing, so nothing looks wrong. But no count ever reaches zero, so no node is ever freed. In a long-running server this is a memory leak that passes every test of the answers. A check on the node count catches it.

## Implementation

The complete programs. All three print the output above.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations


class Node:
    def __init__(self) -> None:
        self.kids: dict[str, Node] = {}  # next letter -> child
        self.is_word = False  # does a word end exactly here?
        self.words = 0  # how many words end here or anywhere below


class Trie:
    def __init__(self) -> None:
        self.root = Node()

    def walk(self, prefix: str) -> Node | None:
        """The node that stands for `prefix`, or None if no word starts with it."""
        node = self.root
        for letter in prefix:
            if letter not in node.kids:
                return None
            node = node.kids[letter]
        return node

    def contains(self, word: str) -> bool:
        node = self.walk(word)
        return node is not None and node.is_word

    def count(self, prefix: str) -> int:
        node = self.walk(prefix)
        return node.words if node else 0

    def insert(self, word: str) -> bool:
        """Add a word. Returns False if it was already there."""
        if self.contains(word):
            return False  # otherwise the counts below would go wrong
        node = self.root
        node.words += 1
        for letter in word:
            node = node.kids.setdefault(letter, Node())
            node.words += 1
        node.is_word = True
        return True

    def complete(self, prefix: str) -> list[str]:
        """Every word that starts with `prefix`, in alphabetical order."""
        out: list[str] = []

        def collect(node: Node, so_far: str) -> None:
            if node.is_word:
                out.append(so_far)
            for letter in sorted(node.kids):
                collect(node.kids[letter], so_far + letter)

        start = self.walk(prefix)
        if start:
            collect(start, prefix)
        return out

    def remove(self, word: str) -> bool:
        if not self.contains(word):
            return False
        node = self.root
        node.words -= 1
        for letter in word:
            child = node.kids[letter]
            child.words -= 1
            if child.words == 0:  # nobody else uses this branch: cut it here
                del node.kids[letter]
                return True
            node = child
        node.is_word = False
        return True

    def sizes(self) -> tuple[int, int]:
        """Nodes below the root, and how many would be left if chains were merged."""
        nodes = kept = 0
        stack = list(self.root.kids.values())
        while stack:
            node = stack.pop()
            nodes += 1
            if node.is_word or len(node.kids) != 1:
                kept += 1
            stack.extend(node.kids.values())
        return nodes, kept


if __name__ == "__main__":
    trie = Trie()
    words = ["car", "card", "care", "cat", "do", "dog"]
    for w in words:
        trie.insert(w)
    print("letters:", sum(len(w) for w in words), "nodes:", trie.sizes()[0])
    for w in ["car", "ca", "cars"]:
        print(f"contains {w}: {trie.contains(w)}")
    print("starts with ca:", trie.count("ca"), trie.complete("ca"))

    trie.remove("car")
    print("without car:", trie.complete("ca"), "nodes:", trie.sizes()[0])
    trie.remove("card")
    trie.remove("care")
    print("without card, care:", trie.complete(""), "nodes:", trie.sizes()[0])
    trie.insert("interview")
    trie.insert("internal")
    print("nodes: %d, chains merged: %d" % trie.sizes())
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeMap;

#[derive(Default)]
struct Node {
    kids: BTreeMap<char, Node>, // next letter -> child, kept in order
    is_word: bool,              // does a word end exactly here?
    words: usize,               // how many words end here or anywhere below
}

#[derive(Default)]
struct Trie {
    root: Node,
}

impl Trie {
    /// The node that stands for `prefix`, or None if no word starts with it.
    fn walk(&self, prefix: &str) -> Option<&Node> {
        let mut node = &self.root;
        for letter in prefix.chars() {
            node = node.kids.get(&letter)?;
        }
        Some(node)
    }

    fn contains(&self, word: &str) -> bool {
        self.walk(word).is_some_and(|node| node.is_word)
    }

    fn count(&self, prefix: &str) -> usize {
        self.walk(prefix).map_or(0, |node| node.words)
    }

    /// Add a word. Returns false if it was already there.
    fn insert(&mut self, word: &str) -> bool {
        if self.contains(word) {
            return false; // otherwise the counts below would go wrong
        }
        let mut node = &mut self.root;
        node.words += 1;
        for letter in word.chars() {
            node = node.kids.entry(letter).or_default();
            node.words += 1;
        }
        node.is_word = true;
        true
    }

    /// Every word that starts with `prefix`, in alphabetical order.
    fn complete(&self, prefix: &str) -> Vec<String> {
        fn collect(node: &Node, so_far: &mut String, out: &mut Vec<String>) {
            if node.is_word {
                out.push(so_far.clone());
            }
            for (&letter, kid) in &node.kids {
                so_far.push(letter);
                collect(kid, so_far, out);
                so_far.pop();
            }
        }
        let mut out = Vec::new();
        if let Some(start) = self.walk(prefix) {
            collect(start, &mut prefix.to_string(), &mut out);
        }
        out
    }

    fn remove(&mut self, word: &str) -> bool {
        if !self.contains(word) {
            return false;
        }
        let mut node = &mut self.root;
        node.words -= 1;
        for letter in word.chars() {
            let kid = node.kids.get_mut(&letter).unwrap();
            kid.words -= 1;
            if kid.words == 0 {
                node.kids.remove(&letter); // nobody else uses this branch: cut it here
                return true;
            }
            node = node.kids.get_mut(&letter).unwrap();
        }
        node.is_word = false;
        true
    }

    /// Nodes below the root, and how many would be left if chains were merged.
    fn sizes(&self) -> (usize, usize) {
        let (mut nodes, mut kept) = (0, 0);
        let mut stack: Vec<&Node> = self.root.kids.values().collect();
        while let Some(node) = stack.pop() {
            nodes += 1;
            if node.is_word || node.kids.len() != 1 {
                kept += 1;
            }
            stack.extend(node.kids.values());
        }
        (nodes, kept)
    }
}

fn main() {
    let mut trie = Trie::default();
    let words = ["car", "card", "care", "cat", "do", "dog"];
    for w in words {
        trie.insert(w);
    }
    let letters: usize = words.iter().map(|w| w.len()).sum();
    println!("letters: {letters} nodes: {}", trie.sizes().0);
    for w in ["car", "ca", "cars"] {
        println!(
            "contains {w}: {}",
            if trie.contains(w) { "True" } else { "False" }
        );
    }
    println!(
        "starts with ca: {} {}",
        trie.count("ca"),
        show(&trie.complete("ca"))
    );

    trie.remove("car");
    println!(
        "without car: {} nodes: {}",
        show(&trie.complete("ca")),
        trie.sizes().0
    );
    trie.remove("card");
    trie.remove("care");
    println!(
        "without card, care: {} nodes: {}",
        show(&trie.complete("")),
        trie.sizes().0
    );
    trie.insert("interview");
    trie.insert("internal");
    let (nodes, kept) = trie.sizes();
    println!("nodes: {nodes}, chains merged: {kept}");
}

fn show(words: &[String]) -> String {
    format!("['{}']", words.join("', '"))
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"fmt"
	"maps"
	"slices"
	"strings"
)

type Node struct {
	kids   map[rune]*Node // next letter -> child
	isWord bool           // does a word end exactly here?
	words  int            // how many words end here or anywhere below
}

func newNode() *Node { return &Node{kids: map[rune]*Node{}} }

type Trie struct{ root *Node }

// walk returns the node that stands for prefix, or nil if no word starts with it.
func (t *Trie) walk(prefix string) *Node {
	node := t.root
	for _, letter := range prefix {
		node = node.kids[letter]
		if node == nil {
			return nil
		}
	}
	return node
}

func (t *Trie) Contains(word string) bool {
	node := t.walk(word)
	return node != nil && node.isWord
}

func (t *Trie) Count(prefix string) int {
	if node := t.walk(prefix); node != nil {
		return node.words
	}
	return 0
}

// Insert adds a word. It returns false if the word was already there.
func (t *Trie) Insert(word string) bool {
	if t.Contains(word) {
		return false // otherwise the counts below would go wrong
	}
	node := t.root
	node.words++
	for _, letter := range word {
		if node.kids[letter] == nil {
			node.kids[letter] = newNode()
		}
		node = node.kids[letter]
		node.words++
	}
	node.isWord = true
	return true
}

// Complete lists every word that starts with prefix, in alphabetical order.
func (t *Trie) Complete(prefix string) []string {
	var out []string
	var collect func(node *Node, soFar string)
	collect = func(node *Node, soFar string) {
		if node.isWord {
			out = append(out, soFar)
		}
		for _, letter := range slices.Sorted(maps.Keys(node.kids)) {
			collect(node.kids[letter], soFar+string(letter))
		}
	}
	if start := t.walk(prefix); start != nil {
		collect(start, prefix)
	}
	return out
}

func (t *Trie) Remove(word string) bool {
	if !t.Contains(word) {
		return false
	}
	node := t.root
	node.words--
	for _, letter := range word {
		child := node.kids[letter]
		child.words--
		if child.words == 0 { // nobody else uses this branch: cut it here
			delete(node.kids, letter)
			return true
		}
		node = child
	}
	node.isWord = false
	return true
}

// Sizes counts the nodes below the root, and how many would be left if chains
// were merged.
func (t *Trie) Sizes() (nodes, kept int) {
	stack := slices.Collect(maps.Values(t.root.kids))
	for len(stack) > 0 {
		node := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		nodes++
		if node.isWord || len(node.kids) != 1 {
			kept++
		}
		stack = slices.AppendSeq(stack, maps.Values(node.kids))
	}
	return nodes, kept
}

func title(b bool) string {
	if b {
		return "True"
	}
	return "False"
}

func show(words []string) string {
	return "['" + strings.Join(words, "', '") + "']"
}

func main() {
	trie := &Trie{newNode()}
	words := []string{"car", "card", "care", "cat", "do", "dog"}
	letters := 0
	for _, w := range words {
		trie.Insert(w)
		letters += len(w)
	}
	nodes, _ := trie.Sizes()
	fmt.Println("letters:", letters, "nodes:", nodes)
	for _, w := range []string{"car", "ca", "cars"} {
		fmt.Printf("contains %s: %s\n", w, title(trie.Contains(w)))
	}
	fmt.Println("starts with ca:", trie.Count("ca"), show(trie.Complete("ca")))

	trie.Remove("car")
	nodes, _ = trie.Sizes()
	fmt.Println("without car:", show(trie.Complete("ca")), "nodes:", nodes)
	trie.Remove("card")
	trie.Remove("care")
	nodes, _ = trie.Sizes()
	fmt.Println("without card, care:", show(trie.Complete("")), "nodes:", nodes)
	trie.Insert("interview")
	trie.Insert("internal")
	nodes, kept := trie.Sizes()
	fmt.Printf("nodes: %d, chains merged: %d\n", nodes, kept)
}
```

</div>
</div>

## In your standard library

None of the three languages ships a trie. What they do ship is good at sorted data, and Step 7 explained why that often settles the matter. This is the whole autocomplete feature without a trie:

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from bisect import bisect_left


def complete(words: list[str], prefix: str) -> list[str]:
    """`words` must be sorted. All matches sit in one unbroken stretch."""
    start = bisect_left(words, prefix)
    end = bisect_left(words, prefix + "\U0010ffff")  # the last character there is: just past the matches
    return words[start:end]


if __name__ == "__main__":
    words = sorted(["dog", "care", "do", "car", "cat", "card"])
    print(complete(words, "car"))
    print(complete(words, "x"))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::BTreeSet;

fn complete<'a>(words: &'a BTreeSet<String>, prefix: &str) -> Vec<&'a str> {
    // Start at the first word >= prefix and stop at the first that does not match.
    words
        .range(prefix.to_string()..)
        .take_while(|w| w.starts_with(prefix))
        .map(|w| w.as_str())
        .collect()
}

fn main() {
    let words: BTreeSet<String> = ["dog", "care", "do", "car", "cat", "card"]
        .iter()
        .map(|w| w.to_string())
        .collect();
    println!("{:?}", complete(&words, "car"));
    println!("{:?}", complete(&words, "x"));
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

// complete needs words to be sorted. All matches sit in one unbroken stretch.
func complete(words []string, prefix string) []string {
	start, _ := slices.BinarySearch(words, prefix)
	end := start
	for end < len(words) && strings.HasPrefix(words[end], prefix) {
		end++
	}
	return words[start:end]
}

func main() {
	words := []string{"dog", "care", "do", "car", "cat", "card"}
	slices.Sort(words)
	fmt.Printf("%q\n", complete(words, "car"))
	fmt.Printf("%q\n", complete(words, "x"))
}
```

</div>
</div>

Python and Go keep a sorted list and find the start by binary search. Rust's `BTreeSet` is a [B-tree](/data-structures/storage/b-tree/), so it stays sorted while words come and go. Reach for a trie when you need something from the list in Step 7 that this cannot do.

## Put it to work

### Search suggestions, best first

*A search box should show the two most popular phrases that start with what has been typed. Listing all matches and sorting them is too slow, because after one letter there may be a hundred thousand.*

The slow part is everything below the node, and it is the same work for every person who types that letter. Do it once. **Store the answer at the node.** Each phrase walks from the root to its end when it is added, and it can offer itself to every node it passes. A node keeps the best two offers it has received. When a phrase comes again with a new number, its old offer goes out first.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

TOP = 2  # how many suggestions the search box shows


class Node:
    def __init__(self) -> None:
        self.kids: dict[str, Node] = {}
        self.best: list[tuple[int, str]] = []  # the top suggestions below here


def add(root: Node, phrase: str, searches: int) -> None:
    node = root
    for letter in phrase:
        node = node.kids.setdefault(letter, Node())
        node.best = [item for item in node.best if item[1] != phrase]  # its old number
        node.best.append((searches, phrase))
        node.best.sort(key=lambda item: (-item[0], item[1]))
        del node.best[TOP:]


def suggest(root: Node, typed: str) -> list[str]:
    node = root
    for letter in typed:
        if letter not in node.kids:
            return []
        node = node.kids[letter]
    return [phrase for _, phrase in node.best]


if __name__ == "__main__":
    root = Node()
    for phrase, searches in [("car hire", 90), ("cat food", 70), ("carpet", 40), ("card game", 60)]:
        add(root, phrase, searches)
    add(root, "card game", 95)  # a week later, more people search for it
    for typed in ["c", "car", "carp", "cow"]:
        print(f"{typed}: {', '.join(suggest(root, typed)) or 'nothing'}")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::cmp::Reverse;
use std::collections::HashMap;

const TOP: usize = 2; // how many suggestions the search box shows

#[derive(Default)]
struct Node {
    kids: HashMap<char, Node>,
    best: Vec<(Reverse<u32>, String)>, // the top suggestions below here
}

fn add(root: &mut Node, phrase: &str, searches: u32) {
    let mut node = root;
    for letter in phrase.chars() {
        node = node.kids.entry(letter).or_default();
        node.best.retain(|item| item.1 != phrase); // its old number
        node.best.push((Reverse(searches), phrase.to_string()));
        node.best.sort();
        node.best.truncate(TOP);
    }
}

fn suggest(root: &Node, typed: &str) -> Vec<String> {
    let mut node = root;
    for letter in typed.chars() {
        match node.kids.get(&letter) {
            Some(kid) => node = kid,
            None => return vec![],
        }
    }
    node.best.iter().map(|(_, phrase)| phrase.clone()).collect()
}

fn main() {
    let mut root = Node::default();
    let log = [
        ("car hire", 90),
        ("cat food", 70),
        ("carpet", 40),
        ("card game", 60),
    ];
    for (phrase, searches) in log {
        add(&mut root, phrase, searches);
    }
    add(&mut root, "card game", 95); // a week later, more people search for it
    for typed in ["c", "car", "carp", "cow"] {
        let found = suggest(&root, typed);
        println!(
            "{typed}: {}",
            if found.is_empty() {
                "nothing".into()
            } else {
                found.join(", ")
            }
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
	"slices"
	"strings"
)

const top = 2 // how many suggestions the search box shows

type Entry struct {
	searches int
	phrase   string
}

type Node struct {
	kids map[rune]*Node
	best []Entry // the top suggestions below here
}

func newNode() *Node { return &Node{kids: map[rune]*Node{}} }

func add(root *Node, e Entry) {
	node := root
	for _, letter := range e.phrase {
		if node.kids[letter] == nil {
			node.kids[letter] = newNode()
		}
		node = node.kids[letter]
		node.best = slices.DeleteFunc(node.best, func(old Entry) bool {
			return old.phrase == e.phrase // its old number
		})
		node.best = append(node.best, e)
		slices.SortFunc(node.best, func(a, b Entry) int {
			return cmp.Or(b.searches-a.searches, strings.Compare(a.phrase, b.phrase))
		})
		node.best = node.best[:min(top, len(node.best))]
	}
}

func suggest(root *Node, typed string) string {
	node := root
	for _, letter := range typed {
		if node = node.kids[letter]; node == nil {
			return "nothing"
		}
	}
	var out []string
	for _, e := range node.best {
		out = append(out, e.phrase)
	}
	return strings.Join(out, ", ")
}

func main() {
	root := newNode()
	for _, e := range []Entry{
		{90, "car hire"},
		{70, "cat food"},
		{40, "carpet"},
		{60, "card game"},
	} {
		add(root, e)
	}
	add(root, Entry{95, "card game"}) // a week later, more people search for it
	for _, typed := range []string{"c", "car", "carp", "cow"} {
		fmt.Printf("%s: %s\n", typed, suggest(root, typed))
	}
}
```

</div>
</div>

```text
c: card game, car hire
car: card game, car hire
carp: carpet
cow: nothing
```

Answering is now `O(m)` with no collecting at all, for the price of two entries per node. This is the standard trade in autocomplete systems: popularity changes slowly and people type fast, so do the work when the data changes, not when the question arrives.

**What this program takes for granted: numbers only grow.** Say `car hire` falls from 90 to 10. Then `cat food` should move up at the node for `c`. But that node keeps only two offers, and it threw `cat food` away long ago. If numbers can fall, keep all phrases with their numbers in a map as well, and build the trie anew from it, for example once a night.

### Longest match: how a router picks a road

*A router holds rules such as "addresses starting 10.0.0.0/8 go to the office" and "10.1.0.0/16 goes to the lab". An address can match several rules. The most specific one wins. Decide for every packet.*

The `/8` means "the first 8 bits must match". So each rule is a beginning, written in bits, and the most specific rule is the **longest beginning of the address that is in the set**. Build a trie whose branches are 0 and 1. Walk the address down it, and each time you pass a rule, remember it. When the walk falls off, the last one you remembered is the longest.

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from __future__ import annotations

from ipaddress import IPv4Address, IPv4Network


class Node:
    def __init__(self) -> None:
        self.kids: list[Node | None] = [None, None]  # branch on one bit
        self.route: str | None = None  # where to send packets, if a rule ends here


def bits(address: int, count: int) -> list[int]:
    return [address >> (31 - i) & 1 for i in range(count)]


def add_route(root: Node, network: str, target: str) -> None:
    net = IPv4Network(network)
    node = root
    for bit in bits(int(net.network_address), net.prefixlen):
        if node.kids[bit] is None:
            node.kids[bit] = Node()
        node = node.kids[bit]
    node.route = target


def lookup(root: Node, address: str) -> str:
    node, best = root, root.route
    for bit in bits(int(IPv4Address(address)), 32):
        node = node.kids[bit]
        if node is None:
            break
        best = node.route or best  # a longer match replaces a shorter one
    return best or "no route"


if __name__ == "__main__":
    root = Node()
    add_route(root, "0.0.0.0/0", "internet")
    add_route(root, "10.0.0.0/8", "office")
    add_route(root, "10.1.0.0/16", "lab")
    for address in ["8.8.8.8", "10.9.9.9", "10.1.2.3"]:
        print(address, "->", lookup(root, address))
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::net::Ipv4Addr;

#[derive(Default)]
struct Node {
    kids: [Option<Box<Node>>; 2], // branch on one bit
    route: Option<&'static str>,  // where to send packets, if a rule ends here
}

fn bits(address: &str, count: usize) -> impl Iterator<Item = usize> {
    let address = u32::from(address.parse::<Ipv4Addr>().unwrap());
    (0..count).map(move |i| (address >> (31 - i) & 1) as usize)
}

fn add_route(root: &mut Node, network: &str, target: &'static str) {
    let (address, length) = network.split_once('/').unwrap();
    let mut node = root;
    for bit in bits(address, length.parse().unwrap()) {
        node = node.kids[bit].get_or_insert_default();
    }
    node.route = Some(target);
}

fn lookup(root: &Node, address: &str) -> &'static str {
    let (mut node, mut best) = (root, root.route);
    for bit in bits(address, 32) {
        match &node.kids[bit] {
            Some(kid) => node = kid,
            None => break,
        }
        best = node.route.or(best); // a longer match replaces a shorter one
    }
    best.unwrap_or("no route")
}

fn main() {
    let mut root = Node::default();
    add_route(&mut root, "0.0.0.0/0", "internet");
    add_route(&mut root, "10.0.0.0/8", "office");
    add_route(&mut root, "10.1.0.0/16", "lab");
    for address in ["8.8.8.8", "10.9.9.9", "10.1.2.3"] {
        println!("{address} -> {}", lookup(&root, address));
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import (
	"encoding/binary"
	"fmt"
	"net/netip"
)

type Node struct {
	kids  [2]*Node // branch on one bit
	route string   // where to send packets, if a rule ends here
}

func bit(address netip.Addr, i int) uint32 {
	raw := address.As4()
	return binary.BigEndian.Uint32(raw[:]) >> (31 - i) & 1
}

func addRoute(root *Node, network, target string) {
	net := netip.MustParsePrefix(network)
	node := root
	for i := range net.Bits() {
		b := bit(net.Addr(), i)
		if node.kids[b] == nil {
			node.kids[b] = &Node{}
		}
		node = node.kids[b]
	}
	node.route = target
}

func lookup(root *Node, address string) string {
	node, best := root, root.route
	for i := range 32 {
		if node = node.kids[bit(netip.MustParseAddr(address), i)]; node == nil {
			break
		}
		if node.route != "" {
			best = node.route // a longer match replaces a shorter one
		}
	}
	if best == "" {
		return "no route"
	}
	return best
}

func main() {
	root := &Node{}
	addRoute(root, "0.0.0.0/0", "internet")
	addRoute(root, "10.0.0.0/8", "office")
	addRoute(root, "10.1.0.0/16", "lab")
	for _, address := range []string{"8.8.8.8", "10.9.9.9", "10.1.2.3"} {
		fmt.Println(address, "->", lookup(root, address))
	}
}
```

</div>
</div>

```text
8.8.8.8 -> internet
10.9.9.9 -> office
10.1.2.3 -> lab
```

`10.1.2.3` passes all three rules on its way down, first the default, then the office, then the lab. A hash table cannot do this directly: you would have to look up all 33 possible lengths. Real routers use compressed versions of this trie, and the Linux kernel's routing table is one of them.

## Where it is used

- **Operating systems.** The page tables your processor walks to translate a memory address form a trie. On a 64-bit Intel or AMD machine, each level is chosen by the next 9 bits of the address, usually through four levels.
- **Networking.** The Linux kernel stores IPv4 routes in a compressed trie (`fib_trie`), for the longest-match question above.
- **Web frameworks.** Routers such as Go's `httprouter`, which Gin uses, keep URL patterns in a radix tree, so matching a request takes time proportional to the path and not to the number of routes.
- **Search engines.** Lucene, the library under Elasticsearch, finds a term on disk through a small in-memory index of term prefixes. The index fits in memory where the full list of terms would not.
- **Databases.** Redis stores the entries of a stream in a radix tree, because their time-based ids share long beginnings.
- **Text scanning.** [Aho-Corasick](/algorithms/string-based/aho-corasick/) turns a trie of thousands of words into a machine that finds all of them in one pass over the text.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Questions about beginnings: suggestions, counts per prefix, longest match.
- Input that arrives one symbol at a time.
- Many keys with long shared beginnings, such as URLs, file paths and addresses.
- You need the worst case to depend on the key and not on the size of the set.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- Only whole-word lookups. Use a hash set.
- A fixed list and simple prefix queries. Use a sorted list and binary search.
- Matching in the middle or at the end of words. A trie knows only beginnings.
- Tight memory with random keys that share little.

</div>
</div>

## Drawbacks

- **Memory.** Every node is an object with a map. Measure before you commit, and expect several times the size of the raw words.
- **Scattered memory.** Each letter is a jump to another object, and often a wait for main memory. A sorted array of a hundred thousand words can beat a trie on plain prefix queries for this reason alone.
- **Worst case for unrelated keys.** Random identifiers part ways after a few symbols, and the rest of each key is a private corridor. Merge the chains, or use another structure.
- **What counts as a letter?** The Python version walks Unicode characters, and `é` can be one character or two depending on how it was typed. Normalise and lower-case the text before inserting and before searching, in the same way.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| Exact lookups only | [Hash table](/data-structures/hashing/hash-table/) | One jump instead of one per letter, and less memory. |
| Prefix queries on a fixed list | Sorted array with [binary search](/algorithms/searching/binary-search/) | No extra memory and very fast in practice. |
| Prefix queries on changing data, or on disk | [B-tree](/data-structures/storage/b-tree/) | Sorted, updatable, and few jumps. `LIKE 'abc%'` in a database works this way. |
| Memory is the limit | Radix tree | Fewer than `2n` nodes for `n` words. |
| Words that contain or end with something | Inverted index, or a trie of reversed words for endings | A trie only sees beginnings. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "while you are typing" | After each letter, everything that begins like this. |
| "all numbers with the area code 030" | The beginning decides. |
| "the longest entry that fits" | Walk as far as you can, and remember the last end. |

**Change one sentence.** "Is `carpet` in the dictionary?" A [hash table](/data-structures/hashing/hash-table/). "Is there a word that *begins* with `carp`?" A trie. "Is there a word that *contains* `arpe`?" Neither of them. For a few thousand words, go through all of them. For more, you need an index of all the pieces.

**The question that decides.** Do I ask about *beginnings*? For everything else, a trie is only a large hash table.

## Check yourself

<details class="check">
<summary>You insert <code>do</code>, <code>dog</code>, <code>door</code> and <code>doors</code> into an empty trie. How many nodes below the root, and how many end marks?</summary>
<p>Six nodes: d, do, dog, doo, door, doors. Four end marks, one per word. Merging chains would leave four nodes, because <code>d</code> and <code>doo</code> are corridors.</p>
</details>

<details class="check">
<summary>A trie holds 10 million words. How many steps does it take to find out that <code>xqz</code> is not a word?</summary>
<p>At most three, and fewer if no word starts with <code>x</code> or <code>xq</code>. A missing word is often found out sooner than a present one, because the walk stops at the first branch that is not there.</p>
</details>

<details class="check">
<summary>Why must <code>remove</code> check that the word exists before it starts?</summary>
<p>It lowers counts on the way down. If it discovered halfway that the word was missing, the counts of the nodes it had passed would be wrong, and a later deletion could cut a branch that other words still use.</p>
</details>

<details class="check">
<summary>Your colleague proposes a trie to check usernames against a list of 50,000 banned names. What do you say?</summary>
<p>If a username is banned only when it equals an entry, use a hash set. If it is banned when it <em>starts with</em> an entry, a trie answers it in one walk. If it is banned when it <em>contains</em> an entry, neither will do, and Aho-Corasick is the tool.</p>
</details>

<details class="check">
<summary>In the router, why remember a rule on the way down instead of searching for the longest one at the end?</summary>
<p>The walk passes the matching rules from shortest to longest, so the last one seen is the longest. Remembering it costs one assignment and saves walking back up.</p>
</details>

## Practice

The expected results are in brackets.

1. **Longest common beginning.** Given a list of words, find the longest beginning they all share, using a trie. (`flower flow flight` share `fl`, and `do dog` share `do`)
2. **Wildcards.** Support `match("c.t")`, where a dot stands for any one letter. (With `cat cot cart`: `c.t` and `c..t` match something, `c.` and `....t` do not)
3. **Shortest unique prefixes.** For each word, find the shortest beginning that no other word has, the way Git accepts short commit ids. (`zebra dog duck dove` give `z dog du dov`. In `do dog`, the first word has none.)
4. **Replace words.** Given a list of roots (`cat`, `bat`, `rat`) and a sentence, replace every word by the shortest root it starts with. (`the cattle was rattled by the battery` becomes `the cat was rat by the bat`)
5. **Word grid.** Given a grid of letters and a dictionary, find every word that can be traced through neighbouring cells without using a cell twice. Neighbours are above, below, left and right. (The grid has the rows `tap`, `oce` and `nst`. Of `cat coc not pet taco toe`, it contains `cat`, `not`, `pet` and `taco`.)
6. **Radix tree.** Change your trie so that branches carry strings. The hard part is inserting a word that parts ways in the middle of a branch. (`romane romanus romulus rubens rubicon` need 9 nodes below the root. The plain trie has 21. Afterwards, `roman` is not a word, until you insert it.)
7. **Largest XOR.** Given a list of whole numbers, find the two whose bitwise XOR is largest, in better than `O(n²)` time. (3 10 5 25 2 8 give 28, from 5 and 25)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> Walk down from the root while the node has exactly one child and no end mark.</p>
<p><strong>2.</strong> Recurse. On a dot, try every child. The cost is no longer <code>O(m)</code>: a pattern of all dots visits everything.</p>
<p><strong>3.</strong> The counts have the answer. Walk down each word until you reach a node with a count of 1.</p>
<p><strong>4.</strong> One walk per word of the sentence, stopping at the first end mark. It is the router problem with "shortest" in place of "longest".</p>
<p><strong>5.</strong> Walk the grid and the trie together. Mark a cell as used when you step on it, and free it again when you step back, so that another path may use it. As soon as the letters so far are not a prefix of anything, give up on that path. That single check is what makes it fast. The page on <a href="/algorithms/techniques/backtracking/">backtracking</a>, later in the path, is all about this kind of walk.</p>
<p><strong>6.</strong> Find how much of the branch matches. If it is only part, split the branch into two with a new node at the split, then hang the rest of the new word there.</p>
<p><strong>7.</strong> A trie of bits, most significant first. For each number, walk down always preferring the opposite bit. Each step in that direction wins a bit of the XOR. A high bit is worth more than all the bits below it together (8 is more than 4 + 2 + 1), so never give one up for the sake of later ones.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
def shared_beginning(words: list[str]) -> str:  # 1. no choice, and no end
    trie, out = Trie(), ""
    for word in words:
        trie.insert(word)
    node = trie.root
    while len(node.kids) == 1 and not node.is_word:
        letter, node = next(iter(node.kids.items()))  # the only child
        out += letter
    return out


def match(node: Node, pattern: str) -> bool:  # 2. a dot tries every child
    if pattern == "":
        return node.is_word
    if pattern[0] == ".":
        return any(match(kid, pattern[1:]) for kid in node.kids.values())
    kid = node.kids.get(pattern[0])
    return kid is not None and match(kid, pattern[1:])


# 3. until you are alone
def unique_prefix(trie: Trie, word: str) -> str | None:
    node = trie.root
    for i, letter in enumerate(word, start=1):
        node = node.kids[letter]
        if node.words == 1:
            return word[:i]
    return None  # another word goes on from here


# 4. stop at the first end mark
def shortest_root(trie: Trie, word: str) -> str:
    node = trie.root
    for i, letter in enumerate(word):
        if node.is_word:
            return word[:i]
        if letter not in node.kids:
            return word
        node = node.kids[letter]
    return word


def words_in(grid: list[str], trie: Trie) -> list[str]:  # 5. two walks at once
    found, used = set(), set()

    def step(r: int, c: int, node: Node, so_far: str) -> None:
        if not (0 <= r < len(grid) and 0 <= c < len(grid[0])) or (r, c) in used:
            return
        node = node.kids.get(grid[r][c])
        if node is None:
            return  # no word begins like this
        so_far += grid[r][c]
        if node.is_word:
            found.add(so_far)
        used.add((r, c))
        for down, right in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            step(r + down, c + right, node, so_far)
        used.remove((r, c))  # free again, for other paths

    for r in range(len(grid)):
        for c in range(len(grid[0])):
            step(r, c, trie.root, "")
    return sorted(found)


class Radix:  # 6. a branch is a string, and no two begin with the same letter
    def __init__(self) -> None:
        self.kids: dict[str, Radix] = {}  # the text of the branch -> child
        self.is_word = False

    def insert(self, word: str) -> None:
        if word == "":
            self.is_word = True
            return
        for text, kid in self.kids.items():
            same = shared(text, word)
            if same == 0:
                continue
            # they part in the middle: a new node goes there
            if same < len(text):
                split = Radix()
                split.kids[text[same:]] = kid
                del self.kids[text]
                self.kids[text[:same]] = kid = split
            kid.insert(word[same:])
            return
        self.kids[word] = Radix()
        self.kids[word].is_word = True

    def contains(self, word: str) -> bool:
        if word == "":
            return self.is_word
        for text, kid in self.kids.items():
            if word.startswith(text):
                return kid.contains(word[len(text) :])
        return False

    def nodes(self) -> int:
        return sum(1 + kid.nodes() for kid in self.kids.values())


def shared(a: str, b: str) -> int:
    n = 0
    while n < min(len(a), len(b)) and a[n] == b[n]:
        n += 1
    return n


def largest_xor(numbers: list[int]) -> int:  # 7. a trie of bits
    bits, root, best = max(numbers).bit_length(), {}, 0
    for number in numbers:
        node = root
        for place in reversed(range(bits)):
            node = node.setdefault(number >> place & 1, {})
    for number in numbers:
        node, xor = root, 0
        for place in reversed(range(bits)):
            bit = number >> place & 1
            if 1 - bit in node:  # the opposite wins this place
                xor += 1 << place
                bit = 1 - bit
            node = node[bit]
        best = max(best, xor)
    return best


def trie_of(text: str) -> Trie:
    trie = Trie()
    for word in text.split():
        trie.insert(word)
    return trie


if __name__ == "__main__":
    print(shared_beginning("flower flow flight".split()), end=" ")
    print(shared_beginning("do dog".split()))
    trie = trie_of("cat cot cart")
    patterns = ("c.t", "c..t", "c.", "....t")
    print([match(trie.root, pattern) for pattern in patterns])
    for text in ("zebra dog duck dove", "do dog"):
        print([unique_prefix(trie_of(text), word) for word in text.split()])
    roots = trie_of("cat bat rat")
    text = "the cattle was rattled by the battery"
    print(" ".join(shortest_root(roots, word) for word in text.split()))
    print(words_in(["tap", "oce", "nst"], trie_of("cat coc not pet taco toe")))
    text = "romane romanus romulus rubens rubicon"
    radix = Radix()
    for word in text.split():
        radix.insert(word)
    print(radix.nodes(), "nodes, the plain trie:", trie_of(text).sizes()[0])
    print(all(radix.contains(word) for word in text.split()), end=" ")
    print(radix.contains("roman"), end=" ")
    radix.insert("roman")
    print(radix.contains("roman"))
    print(largest_xor([3, 10, 5, 25, 2, 8]))
```

</details>
