---
title: Aho-Corasick
description: Search for ten thousand words at once, and read the text a single time. A trie holds the words, and one extra arrow per node says where to go on when a letter does not fit. The method inside grep, spam filters and intrusion detection.
level: Advanced
time: 50 min
prereqs:
  - /data-structures/trees/trie/
  - /algorithms/string-based/kmp/
next:
  - /algorithms/string-based/rabin-karp/
---

## The problem

A chat service has a list of 10,000 words that must not appear. Every message has to be checked against all of them. An intrusion detection system has tens of thousands of byte sequences that belong to known attacks, and gigabytes per minute go past it. A tool looks for passwords that ended up in log files by accident.

Looking for one word is easy, and every language has a function for it. Doing that 10,000 times means **reading the text 10,000 times**.

We would like to read it once, and to know at every letter: *does one of the words end here?* No matter whether there are ten words or ten thousand.

That is possible. Alfred Aho and Margaret Corasick found out how in 1975, at Bell Labs, for a program that searched lists of books. It became the Unix tool `fgrep`, and the method has been in use ever since.

## Building the idea

We look for **he, she, his** and **hers**, in the text **ushers**.

### Step 1: Put all words into a trie

A [trie](/data-structures/trees/trie/) stores words along paths. Words that begin the same way share the path:

```text
              root
             /    \
            h      s
           / \      \
          e•  i      h
          |   |      |
          r   s•     e•
          |
          s•
```

A dot marks the end of a word. "Is there a word that begins exactly *here* in the text?" is now a single walk down, for all words at the same time.

That is a good start. But we would have to begin such a walk at every letter of the text. In `ushers`: one from `u`, one from `s`, one from `h`, and so on. Each of them reads letters that the one before has already read. With long words, that is a lot of reading for nothing.

### Step 2: What do we know when we get stuck?

Walk through `ushers` in thought. `u` leads nowhere. `s`, `h`, `e` leads down on the right, and we find **she**. Now comes an `r`. Below `she` there is nothing.

Start again at the `h`? But we know what we have read: `she`. And it **ends with `he`**, which is a **beginning of a word**. So we could just as well be standing at `he` on the left side. Jump there. From `he` there is a way on with `r`, and then with `s`. We find **hers**, and no letter was read twice.

If you know [KMP](/algorithms/string-based/kmp/), you have recognised it. There, the question was: how much of the end of what I have matched is a beginning of *the word*? Here it is: a beginning of **any** of the words?

### Step 3: Every node gets a way back

So give each node one more arrow, its **way back**. It leads to the node for the longest ending that is also in the trie:

| Node | Its endings | Way back |
| --- | --- | --- |
| `sh` | `h` | `h` |
| `she` | `he`, `e` | `he` |
| `his` | `is`, `s` | `s` |
| `hers` | `ers`, `rs`, `s` | `s` |
| `he` | `e` | the root |

Where nothing fits, it leads to the root, and that means "start from the beginning". In books this arrow is called the *failure link*.

Why the **longest** one? A shorter one would throw away letters that still matter, and we could miss a word.

### Step 4: Find the ways back, level by level

Where does `she` lead back to? Do not try all endings. Use what is known:

1. The parent is `sh`. Its way back leads to `h`.
2. We need the same with an `e` at the end. Is there an `e` below `h`? Yes: `he`. That is the answer.

If there had been no `e` there, we would have taken the way back of `h`, and tried again.

This only works if the parent's way back is known already, together with everything above. So go through the trie **level by level**: first all nodes with one letter, then those with two, and so on. That is a breadth-first search with a queue.

### Step 5: Words inside words

One thing is still missing. When we stand at `she`, we have found **she**. But also **he**, which is hidden at the end of it. How do we notice that?

By following the way back: `she` → `he`, and there is a dot. So at each node, we would have to go all the way back to the root and look for dots. Usually there are none, and that would be wasted time.

So let each node remember one more thing: the **next node on the way back that ends a word**, if there is one. In the program it is called `also`. Going from one to the next, every single step is a find. No step is wasted.

### Step 6: The walk

Now everything is prepared, and the rest is short. For each letter of the text:

1. As long as there is no way on with this letter, take the way back.
2. Go on with the letter. (If even the root has no way, stay there.)
3. Report every word that ends here.

And how long does that take? A step down goes one level deeper. A way back goes at least one level up. **You cannot go up more often than you went down.** So with `n` letters there are at most `2n` steps. The number of words does not appear in that at all.

## What people get wrong

- **"The way back is for errors."** It is used all the time, also in the middle of a find. It is the heart of the method.
- **"When I find a word, I go back to the root."** Then you miss `hers` in `ushers`.
- **"I only report the word at this node."** Then you miss `he` in `she`. This is the most common mistake, and it is invisible until one word is the end of another.
- **"I build the ways back in the order of the words."** They have to be built level by level. Otherwise you use arrows that do not exist yet.
- **"It checks for whole words."** It finds `he` in `the`. If you do not want that, look at the letters before and after.

## Try it yourself

The dashed arrows are the ways back. Those that lead to the root are left out, since there would be too many.

{% include viz.html type="aho-corasick" %}

1. Press **Find the ways back** and follow the steps. Pause at `she`: its parent leads the way.
2. Press **Search the text**. At the `e`, two words are found at once. At the `r`, a way back saves the day.
3. Set the text to `hishers`. How often is a way back taken?
4. Use the words `a, aa, aaa` and the text `aaaa`. Now many words end at each letter.
5. Try your own words. Can you find a set in which a way back is followed by another way back?

## Operations and their cost

`m` is the number of letters in all words together, `n` the length of the text, and `z` the number of finds.

| | Time | Memory |
| --- | --- | --- |
| Build the trie and the ways back | `O(m)` | `O(m)` |
| Search | `O(n + z)` | Where we are: one number |
| One search per word, `w` words | `O(w · n)` at least | Nothing |

(With a hash table in each node. With an array of 256 places, a step is faster, and the memory is `256 · m`.)

Look at the `z`. If you look for `a`, `aa`, `aaa` and so on up to a thousand, in a text that is all `a`, then up to a thousand words end at each letter. Reporting them takes time, however clever the search is. The second problem below shows a way out, for when you only want to count.

## Build it by hand

### Build 1: A trie

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Finder:
    """Finds many words in one walk through the text."""

    def __init__(self, words: list[str]) -> None:
        self.children: list[dict[str, int]] = [{}]  # node 0 is the root
        self.ends: list[str | None] = [None]  # the word that ends at this node
        for word in words:
            node = 0
            for letter in word:
                if letter not in self.children[node]:
                    self.children[node][letter] = len(self.children)
                    self.children.append({})
                    self.ends.append(None)
                node = self.children[node][letter]
            self.ends[node] = word
        self.connect()
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Finds many words in one walk through the text.
struct Finder {
    children: Vec<HashMap<u8, usize>>, // node 0 is the root
    ends: Vec<Option<String>>,         // the word that ends at this node
    back: Vec<usize>,
    also: Vec<usize>, // the next node on the way back that ends a word
}

impl Finder {
    fn new(words: &[&str]) -> Self {
        let mut children = vec![HashMap::new()];
        let mut ends = vec![None];
        for word in words {
            let mut node = 0;
            for letter in word.bytes() {
                let fresh = children.len();
                node = *children[node].entry(letter).or_insert(fresh);
                if node == fresh {
                    children.push(HashMap::new());
                    ends.push(None);
                }
            }
            ends[node] = Some(word.to_string());
        }
        let nodes = children.len();
        let mut finder = Finder {
            children,
            ends,
            back: vec![0; nodes],
            also: vec![0; nodes],
        };
        finder.connect();
        finder
    }
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// Finder finds many words in one walk through the text.
type Finder struct {
	children []map[byte]int // node 0 is the root
	ends     []string       // the word that ends at this node, or ""
	back     []int
	also     []int // the next node on the way back that ends a word
}

func newFinder(words ...string) *Finder {
	f := &Finder{children: []map[byte]int{{}}, ends: []string{""}}
	for _, word := range words {
		node := 0
		for i := range len(word) {
			next, known := f.children[node][word[i]]
			if !known {
				next = len(f.children)
				f.children[node][word[i]] = next
				f.children = append(f.children, map[byte]int{})
				f.ends = append(f.ends, "")
			}
			node = next
		}
		f.ends[node] = word
	}
	f.connect()
	return f
}
```

</div>
</div>
{% endraw %}

The nodes are numbers. Node 0 is the root. `children` says, for each node, which letter leads where.

### Build 2: One step

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def step(self, node: int, letter: str) -> int:
    """Where are we after this letter?"""
    while node and letter not in self.children[node]:
        node = self.back[node]
    return self.children[node].get(letter, 0)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
/// Where are we after this letter?
fn step(&self, mut node: usize, letter: u8) -> usize {
    while node > 0 && !self.children[node].contains_key(&letter) {
        node = self.back[node];
    }
    *self.children[node].get(&letter).unwrap_or(&0)
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
// step: where are we after this letter?
func (f *Finder) step(node int, letter byte) int {
	for {
		if next, ok := f.children[node][letter]; ok {
			return next
		}
		if node == 0 {
			return 0
		}
		node = f.back[node]
	}
}
```

</div>
</div>

This one function is used twice: for the text, and also for finding the ways back.

### Build 3: The ways back

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def connect(self) -> None:
    self.back = [0] * len(self.children)
    self.also = [0] * len(self.children)  # the next node on the way back that ends a word
    line = list(self.children[0].values())  # their way back leads to the root
    for node in line:  # the line grows while we go through it: level by level
        for letter, child in self.children[node].items():
            back = self.step(self.back[node], letter)
            self.back[child] = back
            self.also[child] = back if self.ends[back] else self.also[back]
            line.append(child)
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn connect(&mut self) {
    // The way back of the first letters leads to the root.
    let mut line: VecDeque<usize> = self.children[0].values().copied().collect();
    while let Some(node) = line.pop_front() {
        // level by level
        for (letter, child) in self.children[node].clone() {
            let back = self.step(self.back[node], letter);
            self.back[child] = back;
            self.also[child] = if self.ends[back].is_some() {
                back
            } else {
                self.also[back]
            };
            line.push_back(child);
        }
    }
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
func (f *Finder) connect() {
	f.back = make([]int, len(f.children))
	f.also = make([]int, len(f.children))
	var line []int
	for _, node := range f.children[0] {
		line = append(line, node) // their way back leads to the root
	}
	for len(line) > 0 { // level by level
		node := line[0]
		line = line[1:]
		for letter, child := range f.children[node] {
			back := f.step(f.back[node], letter)
			f.back[child], f.also[child] = back, f.also[back]
			if f.ends[back] != "" {
				f.also[child] = back
			}
			line = append(line, child)
		}
	}
}
```

</div>
</div>

There are three things to see here:

- The first letters lead back to the root. That is already in the list, since 0 is the root.
- The way back of a child is **one step from its parent's way back**. The whole of Step 4 is this one line.
- `also` is taken from the node on the way back, which was finished earlier. That is why level by level is important here too.

### Build 4: Search

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def find_all(self, text: str) -> list[tuple[int, str]]:
    found, node = [], 0
    for i, letter in enumerate(text):
        node = self.step(node, letter)
        here = node if self.ends[node] else self.also[node]
        while here:
            word = self.ends[here]
            found.append((i + 1 - len(word), word))
            here = self.also[here]
    return found
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn find_all(&self, text: &str) -> Vec<(usize, &str)> {
    let (mut found, mut node) = (Vec::new(), 0);
    for (i, letter) in text.bytes().enumerate() {
        node = self.step(node, letter);
        let mut here = if self.ends[node].is_some() {
            node
        } else {
            self.also[node]
        };
        while let Some(word) = &self.ends[here] {
            found.push((i + 1 - word.len(), word.as_str()));
            here = self.also[here];
        }
    }
    found
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
type Match struct {
	start int
	word  string
}

func (f *Finder) findAll(text string) (found []Match) {
	node := 0
	for i := range len(text) {
		node = f.step(node, text[i])
		here := node
		if f.ends[node] == "" {
			here = f.also[node]
		}
		for ; here != 0; here = f.also[here] {
			word := f.ends[here]
			found = append(found, Match{i + 1 - len(word), word})
		}
	}
	return found
}
```

</div>
</div>

### Check it

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
finder = Finder(["he", "she", "his", "hers"])
print("back:", *finder.back)
print("also:", *finder.also)
for start, word in finder.find_all("ushers"):
    print(start, word)

x, words, text = 1, set(), ""
while len(words) < 300 or len(text) < 5000:  # random words and a random text
    x = x * 48271 % 2147483647
    length = x // 1024 % 6 + 2
    word = "".join("abc"[x // 7**i % 3] for i in range(length))
    words.add(word)
    text += word
found = Finder(sorted(words)).find_all(text)
one_by_one = [(i, w) for w in words for i in range(len(text)) if text.startswith(w, i)]
assert sorted(found) == sorted(one_by_one)
print(f"{len(words)} words in {len(text)} letters: {len(found)} found, and all are right")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
let show = |list: &[usize]| {
    list.iter()
        .map(|n| n.to_string())
        .collect::<Vec<_>>()
        .join(" ")
};
let finder = Finder::new(&["he", "she", "his", "hers"]);
println!("back: {}", show(&finder.back));
println!("also: {}", show(&finder.also));
for (start, word) in finder.find_all("ushers") {
    println!("{start} {word}");
}

let (mut x, mut words, mut text) = (1usize, BTreeSet::new(), String::new());
while words.len() < 300 || text.len() < 5000 {
    x = x * 48271 % 2147483647; // random words and a random text
    let length = x / 1024 % 6 + 2;
    let letter = |i: usize| ['a', 'b', 'c'][x / 7usize.pow(i as u32) % 3];
    let word: String = (0..length).map(letter).collect();
    text += &word;
    words.insert(word);
}
let words: Vec<&str> = words.iter().map(String::as_str).collect();
let finder = Finder::new(&words);
let mut found = finder.find_all(&text);
let mut one_by_one = Vec::new();
for word in &words {
    one_by_one.extend(
        (0..text.len())
            .filter(|&i| text[i..].starts_with(word))
            .map(|i| (i, *word)),
    );
}
found.sort();
one_by_one.sort();
assert_eq!(found, one_by_one);
println!(
    "{} words in {} letters: {} found, and all are right",
    words.len(),
    text.len(),
    found.len()
);
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
finder := newFinder("he", "she", "his", "hers")
fmt.Println("back:", show(finder.back))
fmt.Println("also:", show(finder.also))
for _, m := range finder.findAll("ushers") {
	fmt.Println(m.start, m.word)
}

x, text := 1, ""
var words []string
for len(words) < 300 || len(text) < 5000 { // random words and a random text
	x = x * 48271 % 2147483647
	word, power := "", 1
	for range x/1024%6 + 2 {
		word += string("abc"[x/power%3])
		power *= 7
	}
	text += word
	if !slices.Contains(words, word) {
		words = append(words, word)
	}
}
var oneByOne []Match
for _, word := range words {
	for i := range len(text) {
		if strings.HasPrefix(text[i:], word) {
			oneByOne = append(oneByOne, Match{i, word})
		}
	}
}
found := newFinder(words...).findAll(text)
order := func(a, b Match) int {
	return cmp.Or(cmp.Compare(a.start, b.start), cmp.Compare(a.word, b.word))
}
slices.SortFunc(found, order)
slices.SortFunc(oneByOne, order)
if !slices.Equal(found, oneByOne) {
	panic("they differ")
}
fmt.Printf("%d words in %d letters: %d found, and all are right\n", len(words), len(text), len(found))
```

</div>
</div>

```text
back: 0 0 0 0 1 2 0 3 0 3
also: 0 0 0 0 0 2 0 0 0 0
1 she
2 he
2 hers
548 words in 5000 letters: 19280 found, and all are right
```

The nodes are numbered in the order in which they were made: 1 is `h`, 2 is `he`, 3 is `s`, 4 is `sh`, 5 is `she`, 6 is `hi`, 7 is `his`, 8 is `her`, and 9 is `hers`. Look at 5 in the first line. It leads back to 2, so `she` leads to `he`. And in the second line, only 5 has an entry. `she` is the only word with another word at its end.

The random test uses only three letters, so that words are inside each other all the time. It is compared with trying every word at every position.

**Break it on purpose.**

**Break 1: forget the words inside words.** Report only what ends at this node.

```text
1 she
2 hers
```

**he** is gone.

**Break 2: go back to the root when stuck.** In `step`, write `node = 0` and do not take the way back.

```text
1 she
2 he
```

Now **hers** is gone. It began in the middle of `she`.

**Break 3: build the ways back in the wrong order.** Take the node at the end of the line, and not the one at the front. That goes down into the depth first.

```text
AssertionError
```

The small example still works, all five lines of it. Only the random test fails.

## Implementation

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
class Finder:
    """Finds many words in one walk through the text."""

    def __init__(self, words: list[str]) -> None:
        self.children: list[dict[str, int]] = [{}]  # node 0 is the root
        self.ends: list[str | None] = [None]  # the word that ends at this node
        for word in words:
            node = 0
            for letter in word:
                if letter not in self.children[node]:
                    self.children[node][letter] = len(self.children)
                    self.children.append({})
                    self.ends.append(None)
                node = self.children[node][letter]
            self.ends[node] = word
        self.connect()

    def step(self, node: int, letter: str) -> int:
        """Where are we after this letter?"""
        while node and letter not in self.children[node]:
            node = self.back[node]
        return self.children[node].get(letter, 0)

    def connect(self) -> None:
        self.back = [0] * len(self.children)
        self.also = [0] * len(self.children)  # the next node on the way back that ends a word
        line = list(self.children[0].values())  # their way back leads to the root
        for node in line:  # the line grows while we go through it: level by level
            for letter, child in self.children[node].items():
                back = self.step(self.back[node], letter)
                self.back[child] = back
                self.also[child] = back if self.ends[back] else self.also[back]
                line.append(child)

    def find_all(self, text: str) -> list[tuple[int, str]]:
        found, node = [], 0
        for i, letter in enumerate(text):
            node = self.step(node, letter)
            here = node if self.ends[node] else self.also[node]
            while here:
                word = self.ends[here]
                found.append((i + 1 - len(word), word))
                here = self.also[here]
        return found


if __name__ == "__main__":
    finder = Finder(["he", "she", "his", "hers"])
    print("back:", *finder.back)
    print("also:", *finder.also)
    for start, word in finder.find_all("ushers"):
        print(start, word)

    x, words, text = 1, set(), ""
    while len(words) < 300 or len(text) < 5000:  # random words and a random text
        x = x * 48271 % 2147483647
        length = x // 1024 % 6 + 2
        word = "".join("abc"[x // 7**i % 3] for i in range(length))
        words.add(word)
        text += word
    found = Finder(sorted(words)).find_all(text)
    one_by_one = [(i, w) for w in words for i in range(len(text)) if text.startswith(w, i)]
    assert sorted(found) == sorted(one_by_one)
    print(f"{len(words)} words in {len(text)} letters: {len(found)} found, and all are right")
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{BTreeSet, HashMap, VecDeque};

/// Finds many words in one walk through the text.
struct Finder {
    children: Vec<HashMap<u8, usize>>, // node 0 is the root
    ends: Vec<Option<String>>,         // the word that ends at this node
    back: Vec<usize>,
    also: Vec<usize>, // the next node on the way back that ends a word
}

impl Finder {
    fn new(words: &[&str]) -> Self {
        let mut children = vec![HashMap::new()];
        let mut ends = vec![None];
        for word in words {
            let mut node = 0;
            for letter in word.bytes() {
                let fresh = children.len();
                node = *children[node].entry(letter).or_insert(fresh);
                if node == fresh {
                    children.push(HashMap::new());
                    ends.push(None);
                }
            }
            ends[node] = Some(word.to_string());
        }
        let nodes = children.len();
        let mut finder = Finder {
            children,
            ends,
            back: vec![0; nodes],
            also: vec![0; nodes],
        };
        finder.connect();
        finder
    }

    /// Where are we after this letter?
    fn step(&self, mut node: usize, letter: u8) -> usize {
        while node > 0 && !self.children[node].contains_key(&letter) {
            node = self.back[node];
        }
        *self.children[node].get(&letter).unwrap_or(&0)
    }

    fn connect(&mut self) {
        // The way back of the first letters leads to the root.
        let mut line: VecDeque<usize> = self.children[0].values().copied().collect();
        while let Some(node) = line.pop_front() {
            // level by level
            for (letter, child) in self.children[node].clone() {
                let back = self.step(self.back[node], letter);
                self.back[child] = back;
                self.also[child] = if self.ends[back].is_some() {
                    back
                } else {
                    self.also[back]
                };
                line.push_back(child);
            }
        }
    }

    fn find_all(&self, text: &str) -> Vec<(usize, &str)> {
        let (mut found, mut node) = (Vec::new(), 0);
        for (i, letter) in text.bytes().enumerate() {
            node = self.step(node, letter);
            let mut here = if self.ends[node].is_some() {
                node
            } else {
                self.also[node]
            };
            while let Some(word) = &self.ends[here] {
                found.push((i + 1 - word.len(), word.as_str()));
                here = self.also[here];
            }
        }
        found
    }
}

fn main() {
    let show = |list: &[usize]| {
        list.iter()
            .map(|n| n.to_string())
            .collect::<Vec<_>>()
            .join(" ")
    };
    let finder = Finder::new(&["he", "she", "his", "hers"]);
    println!("back: {}", show(&finder.back));
    println!("also: {}", show(&finder.also));
    for (start, word) in finder.find_all("ushers") {
        println!("{start} {word}");
    }

    let (mut x, mut words, mut text) = (1usize, BTreeSet::new(), String::new());
    while words.len() < 300 || text.len() < 5000 {
        x = x * 48271 % 2147483647; // random words and a random text
        let length = x / 1024 % 6 + 2;
        let letter = |i: usize| ['a', 'b', 'c'][x / 7usize.pow(i as u32) % 3];
        let word: String = (0..length).map(letter).collect();
        text += &word;
        words.insert(word);
    }
    let words: Vec<&str> = words.iter().map(String::as_str).collect();
    let finder = Finder::new(&words);
    let mut found = finder.find_all(&text);
    let mut one_by_one = Vec::new();
    for word in &words {
        one_by_one.extend(
            (0..text.len())
                .filter(|&i| text[i..].starts_with(word))
                .map(|i| (i, *word)),
        );
    }
    found.sort();
    one_by_one.sort();
    assert_eq!(found, one_by_one);
    println!(
        "{} words in {} letters: {} found, and all are right",
        words.len(),
        text.len(),
        found.len()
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
	"slices"
	"strings"
)

// Finder finds many words in one walk through the text.
type Finder struct {
	children []map[byte]int // node 0 is the root
	ends     []string       // the word that ends at this node, or ""
	back     []int
	also     []int // the next node on the way back that ends a word
}

func newFinder(words ...string) *Finder {
	f := &Finder{children: []map[byte]int{{}}, ends: []string{""}}
	for _, word := range words {
		node := 0
		for i := range len(word) {
			next, known := f.children[node][word[i]]
			if !known {
				next = len(f.children)
				f.children[node][word[i]] = next
				f.children = append(f.children, map[byte]int{})
				f.ends = append(f.ends, "")
			}
			node = next
		}
		f.ends[node] = word
	}
	f.connect()
	return f
}

// step: where are we after this letter?
func (f *Finder) step(node int, letter byte) int {
	for {
		if next, ok := f.children[node][letter]; ok {
			return next
		}
		if node == 0 {
			return 0
		}
		node = f.back[node]
	}
}

func (f *Finder) connect() {
	f.back = make([]int, len(f.children))
	f.also = make([]int, len(f.children))
	var line []int
	for _, node := range f.children[0] {
		line = append(line, node) // their way back leads to the root
	}
	for len(line) > 0 { // level by level
		node := line[0]
		line = line[1:]
		for letter, child := range f.children[node] {
			back := f.step(f.back[node], letter)
			f.back[child], f.also[child] = back, f.also[back]
			if f.ends[back] != "" {
				f.also[child] = back
			}
			line = append(line, child)
		}
	}
}

type Match struct {
	start int
	word  string
}

func (f *Finder) findAll(text string) (found []Match) {
	node := 0
	for i := range len(text) {
		node = f.step(node, text[i])
		here := node
		if f.ends[node] == "" {
			here = f.also[node]
		}
		for ; here != 0; here = f.also[here] {
			word := f.ends[here]
			found = append(found, Match{i + 1 - len(word), word})
		}
	}
	return found
}

func main() {
	show := func(list []int) string { return strings.Trim(fmt.Sprint(list), "[]") }
	finder := newFinder("he", "she", "his", "hers")
	fmt.Println("back:", show(finder.back))
	fmt.Println("also:", show(finder.also))
	for _, m := range finder.findAll("ushers") {
		fmt.Println(m.start, m.word)
	}

	x, text := 1, ""
	var words []string
	for len(words) < 300 || len(text) < 5000 { // random words and a random text
		x = x * 48271 % 2147483647
		word, power := "", 1
		for range x/1024%6 + 2 {
			word += string("abc"[x/power%3])
			power *= 7
		}
		text += word
		if !slices.Contains(words, word) {
			words = append(words, word)
		}
	}
	var oneByOne []Match
	for _, word := range words {
		for i := range len(text) {
			if strings.HasPrefix(text[i:], word) {
				oneByOne = append(oneByOne, Match{i, word})
			}
		}
	}
	found := newFinder(words...).findAll(text)
	order := func(a, b Match) int {
		return cmp.Or(cmp.Compare(a.start, b.start), cmp.Compare(a.word, b.word))
	}
	slices.SortFunc(found, order)
	slices.SortFunc(oneByOne, order)
	if !slices.Equal(found, oneByOne) {
		panic("they differ")
	}
	fmt.Printf("%d words in %d letters: %d found, and all are right\n", len(words), len(text), len(found))
}
```

</div>
</div>
{% endraw %}

In Rust, `connect` makes a copy of each node's children, since the borrow checker does not let us read the list and change `back` through the same `self`. If you mind, make `step` a free function that takes the two lists it needs.

## In your standard library

None of the three has it as such, but there is something close to it:

- **Python**: `re.compile("|".join(map(re.escape, words)))` tries one word after the other at each position. That is fine for a hundred words, and slow for ten thousand. The package `pyahocorasick` is written in C.
- **Rust**: the package `aho-corasick` is excellent. The `regex` package uses it, and so does `ripgrep`.
- **Go**: `strings.NewReplacer` replaces many words in one pass. It uses a trie, but no ways back.
- **On the command line**: `grep -F -f words.txt` looks for all words of a file at once.

## Put it to work

### Hide secrets while the log is being written

*A program writes its log in pieces of any size. No password from a given list may get through, even if it is spread over two pieces.*

A search in each piece would miss `hun` + `ter2`. Aho-Corasick keeps only one number between two letters: the node where we are. So it does not matter at all where the pieces end.

One thing needs care. When `hun` arrives, we must not pass it on yet, since a password could have begun there. The longest secret has 10 letters. So the last 9 letters are always held back.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
from collections import deque


class Watcher:
    """Reads a stream in pieces, and hides every secret in it."""

    def __init__(self, secrets: list[bytes]) -> None:
        self.children: list[dict[int, int]] = [{}]
        self.back, self.length = [0], [0]  # length: of the longest secret ending here
        for secret in secrets:
            node = 0
            for byte in secret:
                if byte not in self.children[node]:
                    self.children[node][byte] = len(self.children)
                    self.children.append({})
                    self.back.append(0)
                    self.length.append(0)
                node = self.children[node][byte]
            self.length[node] = len(secret)
        line = deque(self.children[0].values())
        while line:
            node = line.popleft()
            for byte, child in self.children[node].items():
                self.back[child] = self.step(self.back[node], byte)
                self.length[child] = max(self.length[child], self.length[self.back[child]])
                line.append(child)
        self.longest = max(map(len, secrets))
        self.node = 0  # where we are. This is all that has to be kept between two pieces
        self.held = bytearray()  # not passed on yet: a secret could still begin here

    def step(self, node: int, byte: int) -> int:
        while node and byte not in self.children[node]:
            node = self.back[node]
        return self.children[node].get(byte, 0)

    def feed(self, piece: bytes) -> bytes:
        for byte in piece:
            self.held.append(byte)
            self.node = self.step(self.node, byte)
            if n := self.length[self.node]:
                self.held[-n:] = b"*" * n
        ready = max(0, len(self.held) - self.longest + 1)
        out = bytes(self.held[:ready])
        del self.held[:ready]
        return out

    def finish(self) -> bytes:
        out, self.held, self.node = bytes(self.held), bytearray(), 0
        return out


if __name__ == "__main__":
    watcher = Watcher([b"hunter2", b"s3cret", b"s3cret-key", b"tiger"])
    for piece in [b"login anna hun", b"ter2 ok; use s3cr", b"et-key, not tig", b"ht; hunter3"]:
        print(watcher.feed(piece).decode())
    print(watcher.finish().decode())
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::{HashMap, VecDeque};

/// Reads a stream in pieces, and hides every secret in it.
struct Watcher {
    children: Vec<HashMap<u8, usize>>,
    back: Vec<usize>,
    length: Vec<usize>, // of the longest secret that ends here
    longest: usize,
    node: usize,   // where we are. This is all that has to be kept between two pieces
    held: Vec<u8>, // not passed on yet: a secret could still begin here
}

impl Watcher {
    fn new(secrets: &[&str]) -> Self {
        let mut w = Watcher {
            children: vec![HashMap::new()],
            back: vec![0],
            length: vec![0],
            longest: secrets.iter().map(|s| s.len()).max().unwrap(),
            node: 0,
            held: Vec::new(),
        };
        for secret in secrets {
            let mut node = 0;
            for byte in secret.bytes() {
                let fresh = w.children.len();
                node = *w.children[node].entry(byte).or_insert(fresh);
                if node == fresh {
                    w.children.push(HashMap::new());
                    w.back.push(0);
                    w.length.push(0);
                }
            }
            w.length[node] = secret.len();
        }
        let mut line: VecDeque<usize> = w.children[0].values().copied().collect();
        while let Some(node) = line.pop_front() {
            for (byte, child) in w.children[node].clone() {
                w.back[child] = w.step(w.back[node], byte);
                w.length[child] = w.length[child].max(w.length[w.back[child]]);
                line.push_back(child);
            }
        }
        w
    }

    fn step(&self, mut node: usize, byte: u8) -> usize {
        while node > 0 && !self.children[node].contains_key(&byte) {
            node = self.back[node];
        }
        *self.children[node].get(&byte).unwrap_or(&0)
    }

    fn feed(&mut self, piece: &str) -> String {
        for byte in piece.bytes() {
            self.held.push(byte);
            self.node = self.step(self.node, byte);
            let from = self.held.len() - self.length[self.node];
            self.held[from..].fill(b'*');
        }
        let ready = (self.held.len() + 1).saturating_sub(self.longest);
        String::from_utf8(self.held.drain(..ready).collect()).unwrap()
    }

    fn finish(self) -> String {
        String::from_utf8(self.held).unwrap()
    }
}

fn main() {
    let mut watcher = Watcher::new(&["hunter2", "s3cret", "s3cret-key", "tiger"]);
    for piece in [
        "login anna hun",
        "ter2 ok; use s3cr",
        "et-key, not tig",
        "ht; hunter3",
    ] {
        println!("{}", watcher.feed(piece));
    }
    println!("{}", watcher.finish());
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

// Watcher reads a stream in pieces, and hides every secret in it.
type Watcher struct {
	children []map[byte]int
	back     []int
	length   []int // of the longest secret that ends here
	longest  int
	node     int    // where we are. This is all that has to be kept between two pieces
	held     []byte // not passed on yet: a secret could still begin here
}

func newWatcher(secrets ...string) *Watcher {
	w := &Watcher{children: []map[byte]int{{}}, back: []int{0}, length: []int{0}}
	for _, secret := range secrets {
		node := 0
		for i := range len(secret) {
			next, known := w.children[node][secret[i]]
			if !known {
				next = len(w.children)
				w.children[node][secret[i]] = next
				w.children = append(w.children, map[byte]int{})
				w.back, w.length = append(w.back, 0), append(w.length, 0)
			}
			node = next
		}
		w.length[node] = len(secret)
		w.longest = max(w.longest, len(secret))
	}
	var line []int
	for _, node := range w.children[0] {
		line = append(line, node)
	}
	for len(line) > 0 {
		node := line[0]
		line = line[1:]
		for b, child := range w.children[node] {
			w.back[child] = w.step(w.back[node], b)
			w.length[child] = max(w.length[child], w.length[w.back[child]])
			line = append(line, child)
		}
	}
	return w
}

func (w *Watcher) step(node int, b byte) int {
	for {
		if next, ok := w.children[node][b]; ok {
			return next
		}
		if node == 0 {
			return 0
		}
		node = w.back[node]
	}
}

func (w *Watcher) feed(piece string) string {
	for i := range len(piece) {
		w.held = append(w.held, piece[i])
		w.node = w.step(w.node, piece[i])
		for k := range w.length[w.node] {
			w.held[len(w.held)-1-k] = '*'
		}
	}
	ready := max(0, len(w.held)-w.longest+1)
	out := string(w.held[:ready])
	w.held = w.held[ready:]
	return out
}

func (w *Watcher) finish() string { return string(w.held) }

func main() {
	watcher := newWatcher("hunter2", "s3cret", "s3cret-key", "tiger")
	for _, piece := range []string{"login anna hun", "ter2 ok; use s3cr", "et-key, not tig", "ht; hunter3"} {
		fmt.Println(watcher.feed(piece))
	}
	fmt.Println(watcher.finish())
}
```

</div>
</div>
{% endraw %}

```text
login
 anna ******* ok;
 use **********
, not tight
; hunter3
```

`hunter2` was hidden, although it came in two pieces. Of `s3cret` and `s3cret-key`, the longer one was hidden in full. `tight` begins like `tiger`, and `hunter3` like `hunter2`. Both came through.

In place of `also`, each node keeps here the length of the *longest* secret that ends at it. For hiding, that is all we need to know.

### How often does each word occur?

*Count 500 words in a text, including those that overlap or are inside others.*

Reporting each find would work. But with words such as `a`, `aa`, `aaa`, most letters have hundreds of finds. Since we only want to count, there is a better way:

1. During the walk, count only **how often each node was visited**.
2. Afterwards, go through the nodes from the deepest to the root. Each one adds its count to the node on its way back.

Whoever was at `she` was also at `he`. That is what the way back says. So `he` gets all visits of `she` in one addition.

{% raw %}
<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
def count_all(text: str, words: list[str]) -> list[int]:
    """How often does each word occur in the text? Counts overlapping ones too."""
    children: list[dict[str, int]] = [{}]
    end_of = []
    for word in words:
        node = 0
        for letter in word:
            if letter not in children[node]:
                children[node][letter] = len(children)
                children.append({})
            node = children[node][letter]
        end_of.append(node)

    back = [0] * len(children)

    def step(node: int, letter: str) -> int:
        while node and letter not in children[node]:
            node = back[node]
        return children[node].get(letter, 0)

    line = list(children[0].values())
    for node in line:
        for letter, child in children[node].items():
            back[child] = step(back[node], letter)
            line.append(child)

    visits, node = [0] * len(children), 0
    for letter in text:
        node = step(node, letter)
        visits[node] += 1  # only here, and nowhere along the way back
    for node in reversed(line):  # deepest first: hand the visits on
        visits[back[node]] += visits[node]
    return [visits[node] for node in end_of]


if __name__ == "__main__":
    x, dna = 1, ""
    for _ in range(100_000):
        x = x * 48271 % 2147483647
        dna += "ACGT"[x // 1024 % 4]
    words = ["A", "AA", "GATTACA", "TATA", "CG", "GAATTC"]
    for word, count in zip(words, count_all(dna, words)):
        print(word, count)
    print(count_all("a" * 1000, ["a" * n for n in range(1, 501)])[::100])
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
use std::collections::HashMap;

/// How often does each word occur in the text? Counts overlapping ones too.
fn count_all(text: &str, words: &[String]) -> Vec<usize> {
    let mut children: Vec<HashMap<u8, usize>> = vec![HashMap::new()];
    let mut end_of = Vec::new();
    for word in words {
        let mut node = 0;
        for letter in word.bytes() {
            let fresh = children.len();
            node = *children[node].entry(letter).or_insert(fresh);
            if node == fresh {
                children.push(HashMap::new());
            }
        }
        end_of.push(node);
    }

    let step = |back: &[usize], mut node: usize, letter: u8| {
        while node > 0 && !children[node].contains_key(&letter) {
            node = back[node];
        }
        *children[node].get(&letter).unwrap_or(&0)
    };

    let mut back = vec![0; children.len()];
    let mut line: Vec<usize> = children[0].values().copied().collect();
    let mut at = 0;
    while at < line.len() {
        let node = line[at];
        for (&letter, &child) in &children[node] {
            back[child] = step(&back, back[node], letter);
            line.push(child);
        }
        at += 1;
    }

    let (mut visits, mut node) = (vec![0; children.len()], 0);
    for letter in text.bytes() {
        node = step(&back, node, letter);
        visits[node] += 1; // only here, and nowhere along the way back
    }
    for &node in line.iter().rev() {
        visits[back[node]] += visits[node]; // deepest first: hand the visits on
    }
    end_of.iter().map(|&node| visits[node]).collect()
}

fn main() {
    let (mut x, mut dna) = (1usize, String::new());
    for _ in 0..100_000 {
        x = x * 48271 % 2147483647;
        dna.push(['A', 'C', 'G', 'T'][x / 1024 % 4]);
    }
    let words = ["A", "AA", "GATTACA", "TATA", "CG", "GAATTC"].map(String::from);
    for (word, count) in words.iter().zip(count_all(&dna, &words)) {
        println!("{word} {count}");
    }
    let words: Vec<String> = (1..=500).map(|n| "a".repeat(n)).collect();
    let counts: Vec<usize> = count_all(&"a".repeat(1000), &words)
        .into_iter()
        .step_by(100)
        .collect();
    println!("{counts:?}");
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

// countAll: how often does each word occur in the text? Counts overlapping ones too.
func countAll(text string, words []string) []int {
	children, endOf := []map[byte]int{{}}, make([]int, len(words))
	for w, word := range words {
		node := 0
		for i := range len(word) {
			next, known := children[node][word[i]]
			if !known {
				next = len(children)
				children[node][word[i]] = next
				children = append(children, map[byte]int{})
			}
			node = next
		}
		endOf[w] = node
	}

	back := make([]int, len(children))
	step := func(node int, letter byte) int {
		for {
			if next, ok := children[node][letter]; ok {
				return next
			}
			if node == 0 {
				return 0
			}
			node = back[node]
		}
	}

	var line []int
	for _, node := range children[0] {
		line = append(line, node)
	}
	for at := 0; at < len(line); at++ {
		for letter, child := range children[line[at]] {
			back[child] = step(back[line[at]], letter)
			line = append(line, child)
		}
	}

	visits, node := make([]int, len(children)), 0
	for i := range len(text) {
		node = step(node, text[i])
		visits[node]++ // only here, and nowhere along the way back
	}
	for _, node := range slices.Backward(line) { // deepest first: hand the visits on
		visits[back[node]] += visits[node]
	}
	counts := make([]int, len(words))
	for w := range words {
		counts[w] = visits[endOf[w]]
	}
	return counts
}

func main() {
	x := 1
	var dna strings.Builder
	for range 100_000 {
		x = x * 48271 % 2147483647
		dna.WriteByte("ACGT"[x/1024%4])
	}
	words := []string{"A", "AA", "GATTACA", "TATA", "CG", "GAATTC"}
	for i, count := range countAll(dna.String(), words) {
		fmt.Println(words[i], count)
	}
	var many []string
	for n := 1; n <= 500; n++ {
		many = append(many, strings.Repeat("a", n))
	}
	counts := countAll(strings.Repeat("a", 1000), many)
	fmt.Println(strings.ReplaceAll(fmt.Sprint([]int{counts[0], counts[100], counts[200], counts[300], counts[400]}), " ", ", "))
}
```

</div>
</div>
{% endraw %}

```text
A 24942
AA 6333
GATTACA 9
TATA 350
CG 6167
GAATTC 25
[1000, 900, 800, 700, 600]
```

The last line is the bad case: 500 words `a`, `aa`, `aaa` and so on, in a thousand times `a`. That is 375,250 finds, but the program walked past 1,000 letters and made 500 additions.

## Where it is used

- **`grep -F`** with several words. The method is in GNU grep's source code.
- **Intrusion detection.** Snort and Suricata can compare network traffic with thousands of patterns in this way.
- **Regular expressions.** Rust's `regex` uses it if a pattern is a choice between fixed words.
- **Filters** for spam, for forbidden words, and for leaked passwords in source code.
- **Biology.** Finding many short genes in a long genome.
- **Finding names in text**: all towns, all medicines, all products of a company.

## When to use it

<div class="verdict">
<div class="verdict-yes" markdown="1">

### Good fit

- Many fixed words, from a few dozen up, and texts that keep coming.
- The text is a stream, or too large to read twice.
- Somebody could try to slow you down with bad input. The time does not depend on it.

</div>
<div class="verdict-no" markdown="1">

### Poor fit

- One word, or five. The search in your library is so well made that five calls win.
- The words change with every text. Building it costs more than one search.
- You look for whole words only. Split the text at the spaces, and look each word up in a [hash set](/data-structures/hashing/hash-table/).
- Typing errors are allowed.

</div>
</div>

"Whole words only" is worth a second look. "Which of these 10,000 forbidden words are in the message?" often means whole words. Then a hash set is shorter, quicker, and good enough.

## Drawbacks

- **Memory.** Every letter of every word may be a node with its own small table. A million words can take hundreds of megabytes. Good implementations pack the nodes tightly.
- **No changes.** One more word can change many ways back. In practice, you build it anew.
- **It jumps around in memory.** With large word lists, each letter may cost a trip to the main memory.
- **It finds everything.** If you only want the longest one at each place, or none that overlap, you have to say so and choose from the finds.

## What to use instead

| Situation | Better choice | Why |
| --- | --- | --- |
| One word | Your library, or [KMP](/algorithms/string-based/kmp/) in a stream | This method with a single word *is* KMP. |
| Whole words | Hash set | One lookup per word. |
| Many words of the same length | [Rabin-Karp](/algorithms/string-based/rabin-karp/) | One hash per position, and a set of hashes. |
| Many different searches in the same text | An index of the text | The text is prepared, and not the words. |
| Which words begin like this? | [Trie](/data-structures/trees/trie/) | No text, no ways back. |

## How to recognise it

| You read | What it means |
| --- | --- |
| "any of these 5,000 names", in running text | Many words, and one pass. |
| "while it is being written" | A stream that you cannot read twice. |
| "how often does each of them occur?" | Count at the ends, and hand the counts on. |

**Change one sentence.** "Is one of these words in the text, as a *whole word*?" Split the text at the spaces, and use a [hash set](/data-structures/hashing/hash-table/). "Also *inside* other words, and with spaces in between." That is Aho-Corasick.

**The question that decides.** Would I otherwise read the same text once *for each word*? With five words, do exactly that. With five thousand, do not.

## Check yourself

<details class="check">
<summary>The words are <code>ab</code>, <code>bc</code> and <code>abcd</code>. Where does <code>abc</code> lead back to? And what is found when we stand there?</summary>
<p>To <code>bc</code>. So we find <code>bc</code> there, although <code>abc</code> is not a word itself.</p>
</details>

<details class="check">
<summary>Why does the time for searching not depend on the number of words?</summary>
<p>We always stand at exactly one node. Each letter leads one level down, and each way back at least one up.</p>
</details>

<details class="check">
<summary>What does the structure look like with a single word?</summary>
<p>A chain. The ways back lead to earlier places in it, and their depths are the borders from KMP.</p>
</details>

<details class="check">
<summary>Can a way back lead to a node that is deeper?</summary>
<p>No. It stands for a shorter piece, so it is always higher up. That is also why it can never go in circles.</p>
</details>

<details class="check">
<summary>In the log example, why are 9 letters held back and not 10?</summary>
<p>If all 10 letters of the longest secret had arrived, it would have been found and hidden already. An unfinished one has 9 letters at most.</p>
</details>

## Practice

The expected results are in brackets.

1. **Is there anything at all?** Say only whether one of the words occurs. When can you stop? (With the words `he`, `she` and `his`: in `ushers` after 4 letters, and in `rust` never)
2. **Whole words only.** `he` must not be found in `the`. (In “the man said he saw the he-goat”: at 13 and at 24)
3. **The longest one from the left.** With `new`, `new york` and `new york times` in the list, mark only the longest one in “the new york times”. (`new york times`, at 4)
4. **Without any ways back at run time.** Work out in advance, for each node and each letter, where to go. Then every letter takes exactly one step. (The finds must be the same as before. With `he`, `she`, `his` and `hers`, the table has 10 nodes.)
5. **Cut it into words.** Can `catsanddog` be divided completely into words from a list? (With `cat`, `cats`, `and`, `sand` and `dog`: yes. `catsandog`: no)
6. **How many texts are clean?** How many different texts of length 10 with the letters `a` and `b` contain neither `aba` nor `bbb`? (For length 3 there are 6, and for length 10 there are 88.)

<details class="check">
<summary>Hints</summary>
<p><strong>1.</strong> At the first node with an end, or with <code>also</code>.</p>
<p><strong>2.</strong> Check the letter before the start and the one after the end.</p>
<p><strong>3.</strong> Collect all finds as pairs of start and length, sort by start and then by length, longest first, and skip those that begin before the last one ended.</p>
<p><strong>4.</strong> Go level by level. If a node has no way for a letter, copy the one from its way back.</p>
<p><strong>5.</strong> For each position, note whether the text up to there can be divided. At each find, look at the position where it starts. This is <a href="/algorithms/dynamic-programming/along-a-line/">dynamic programming</a>.</p>
<p><strong>6.</strong> Count how many texts lead to each node, letter by letter. Nodes where a word ends are forbidden, and so are those with <code>also</code>.</p>
</details>

<details class="check" markdown="1">
<summary>Solutions</summary>

This goes below the complete program from above, in place of its last part, the one that begins with `if __name__`.

```python
# Goes below the program above.
# 1. after how many letters?
def anything(finder: Finder, text: str) -> int | None:
    node = 0
    for i, letter in enumerate(text, start=1):
        node = finder.step(node, letter)
        if finder.ends[node] or finder.also[node]:
            return i
    return None


def whole_words(finder: Finder, text: str) -> list[tuple[int, str]]:  # 2.
    out = []
    for start, word in finder.find_all(text):
        around = text[start - 1 : start] + text[start + len(word) :][:1]
        if not any(letter.isalpha() for letter in around):
            out.append((start, word))
    return out


def longest_from_left(finder: Finder, text: str) -> list[tuple[int, str]]:  # 3.
    out, free = [], 0  # up to where the text has been marked already
    finds = finder.find_all(text)
    for start, word in sorted(finds, key=lambda find: (find[0], -len(find[1]))):
        if start >= free:
            out.append((start, word))
            free = start + len(word)
    return out


class Table(Finder):  # 4. one step for each letter
    def connect(self) -> None:
        super().connect()
        letters = {letter for ways in self.children for letter in ways}
        self.go: list[dict[str, int]] = [{} for _ in self.children]
        line = [0]
        for node in line:  # level by level, so the way back is ready before us
            line += self.children[node].values()
            for letter in letters:
                other = self.go[self.back[node]].get(letter, 0)
                self.go[node][letter] = self.children[node].get(letter, other)

    def step(self, node: int, letter: str) -> int:
        if not hasattr(self, "go"):
            return super().step(node, letter)  # the table is still being built
        return self.go[node].get(letter, 0)


def can_be_cut(finder: Finder, text: str) -> bool:  # 5.
    possible = [True] + [False] * len(text)  # up to here, it can be divided
    node = 0
    for i, letter in enumerate(text, start=1):
        node = finder.step(node, letter)
        here = node if finder.ends[node] else finder.also[node]
        while here:
            if possible[i - len(finder.ends[here])]:
                possible[i] = True
            here = finder.also[here]
    return possible[-1]


def clean_texts(finder: Finder, letters: str, length: int) -> int:  # 6.
    count = {0: 1}  # how many texts lead to this node?
    for _ in range(length):
        after: dict[int, int] = {}
        for node, texts in count.items():
            for letter in letters:
                there = finder.step(node, letter)
                if not finder.ends[there] and not finder.also[there]:
                    after[there] = after.get(there, 0) + texts
        count = after
    return sum(count.values())


if __name__ == "__main__":
    finder = Finder(["he", "she", "his"])
    print(anything(finder, "ushers"), anything(finder, "rust"))
    print(whole_words(Finder(["he"]), "the man said he saw the he-goat"))
    names = Finder(["new", "new york", "new york times"])
    print(longest_from_left(names, "the new york times"))
    words = ["he", "she", "his", "hers"]
    slow, fast = Finder(words), Table(words)
    text = "ushers his"
    print(len(fast.go), slow.find_all(text) == fast.find_all(text))
    pets = Finder(["cat", "cats", "and", "sand", "dog"])
    print(can_be_cut(pets, "catsanddog"), can_be_cut(pets, "catsandog"))
    clean = Finder(["aba", "bbb"])
    print(clean_texts(clean, "ab", 3), clean_texts(clean, "ab", 10))
```

In exercise 4, the table costs memory: one entry for each node *and* each letter, whether the letter occurs there or not. With 100,000 nodes and 26 letters, there are 2.6 million of them. So most programs keep the ways back, and the few extra steps.

</details>
