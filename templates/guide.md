---
title: "Topic: What It Covers"
description: One or two sentences on what the reader will be able to do after this page.
level: Beginner
time: 20 min
prereqs:
  - /languages/basic-syntax-cheatsheet/
next:
  - /languages/arrays/
---

<!--
Language guide (under _docs/languages/, outside frameworks/). Required H2
sections: Why it matters, The mental model, Mistakes that bite, Check yourself.
Task sections go between the mental model and the mistakes. Add the page's
official documentation links to _data/language_references.yml.
-->

## Why it matters

<!-- Where the reader meets this, and what goes wrong without understanding it. -->

## The mental model

### Step 1: The first idea

### Step 2: The next idea

## Try it yourself

<!-- Optional: a visual that shows the mental model. -->

## A task the reader needs to do

<!-- One sentence on what differs between the languages, then the tabs. -->

<div class="code-tabs">
<div class="tab-panel" data-lang="python" markdown="1">

```python
if __name__ == "__main__":
    print("hello")  # hello
```

</div>
<div class="tab-panel" data-lang="rust" markdown="1">

```rust
fn main() {
    println!("hello"); // hello
}
```

</div>
<div class="tab-panel" data-lang="go" markdown="1">

```go
package main

import "fmt"

func main() {
	fmt.Println("hello") // hello
}
```

</div>
</div>

## How the three compare

| | Python | Rust | Go |
| --- | --- | --- | --- |
| Something | ... | ... | ... |

## Mistakes that bite

- **The mistake.** What goes wrong, and what to do instead.

## Check yourself

<details class="check">
<summary>A question that needs the mental model, not recall?</summary>
<p>The answer, with the reason.</p>
</details>
