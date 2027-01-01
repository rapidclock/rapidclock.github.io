---
title: "One Neuron, Piece by Piece"
description: "Take a single artificial neuron apart: multiply, add, bend. Learn what each piece is for, then learn the method for turning any idea like this into code, one small rung at a time."
level: Beginner
time: 20 min
prereqs:
  - /ai/math/numpy/
  - /ai/math/vectors/
  - /ai/ml/logistic-regression/
next:
  - /ai/neural-networks/perceptron-to-mlp/
  - /ai/neural-networks/forward-pass/
---

## The problem

You wait at a bus stop every evening. Some evenings the bus is late, and you want to know the chance before you leave the house.

You know two things. How hard it rains, from 0 to 3. And how much of a head start the bus had, also from 0 to 3, because it sometimes leaves the depot early.

Rain makes the bus late. A head start makes up for it. But how much rain cancels how much head start? And how do you get from "quite a lot of rain, a small head start" to a single number such as 62%?

The smallest machine that can answer is one neuron. A large language model is a very large number of these and little else, so it pays to know this one part so well that you could build it in your sleep.

This page has a second aim, and it matters just as much. Between *understanding* an idea and *writing it in code* there is a gap where most people get stuck. There is a method for crossing it, and one neuron is the best place to learn it.

## Building the idea

One evening will do for the whole page: rain is 2 and the head start is 1.

### Step 1: Multiply, to say how much each input matters

Give each input a number that says how strongly it counts, and in which direction. That number is its **weight**.

```text
rain        2 ×  1.5  =  3.0      pushes towards "late"
head start  1 × −1.0  = −1.0      pushes towards "on time"
```

The sign is the direction and the size is the strength. A weight of 0 means "ignore this input".

Why multiply and not, say, add? Because the effect should grow with the input. Twice the rain should push twice as hard, and no rain should not push at all. Multiplying does both.

### Step 2: Add, to let the inputs argue

Each input has now cast a vote. Add the votes: 3.0 − 1.0 = 2.0. The rain is winning.

Adding is what lets the inputs cancel. A bigger head start can make up for more rain, and nobody had to write a rule for that.

### Step 3: Add one more number, to set the bar

Should 2.0 count as "late"? That depends on the bus line. On a reliable one it takes a lot of rain before anything happens.

So the neuron has one number that depends on no input, called the **bias**. It is the opinion the neuron holds before it has seen anything. With a bias of −1.5:

```text
z = 3.0 − 1.0 − 1.5 = 0.5
```

The total is always called `z`. Think of −1.5 as a bar: the votes must reach 1.5 before the total turns positive.

### Step 4: Bend, to get the answer you need

`z` can be any number, and we want a chance between 0 and 1. The last piece is a function that reshapes `z`, called the **activation function**. On these pages we often just call it *the bend*, because that is what it does to a straight line.

Here we use the sigmoid from [Logistic Regression](/ai/ml/logistic-regression/), which squashes everything into 0 to 1:

```text
sigmoid(0.5) = 1 / (1 + e^−0.5) = 0.62
```

A 62% chance that the bus is late. There are other bends, and each is a one-line function:

| Bend | Rule | z = −2 | z = 0 | z = 0.5 | z = 2 | Use it when |
| --- | --- | --- | --- | --- | --- | --- |
| Step | 1 if z > 0, else 0 | 0 | 0 | 1 | 1 | you want yes or no |
| Sigmoid | 1 / (1 + e⁻ᶻ) | 0.12 | 0.50 | 0.62 | 0.88 | you want a chance |
| ReLU | z if z > 0, else 0 | 0 | 0 | 0.5 | 2 | the neuron feeds other neurons |

For a single neuron the bend only sets the *form* of the answer. When neurons feed neurons it becomes the most important part. That is the next page.

### Step 5: Put the pieces together

That is the whole **neuron**. Multiply each input by its weight, add everything up with the bias, and bend the total.

```text
rain 2        × 1.5  =  3.0 ┐
head start 1  × −1.0 = −1.0 ├─ add ─ z = 0.5 ─ bend ─ 0.62
bias                   −1.5 ┘
```

In mathematical notation the same thing takes one line, where $$\sigma$$ is the bend:

$$a = \sigma\Big(\sum_i w_i x_i + b\Big)$$

Read it aloud: "for every input i, weight times input; add them all; add b; bend."

### Step 6: What each dial does

The weights and the bias are the neuron's dials. Learning means turning them, so you should know what each one does.

- **A larger weight makes the neuron touchier around its tipping point.** A small change in that input swings the answer more there. Far from that point the sigmoid is flat, and the same change does almost nothing.
- **The bias moves the tipping point.** The neuron changes its mind where `z = 0`. With a head start of 1, that happens at a rain of 2.5 / 1.5 = 1.67. Lower the bias and it takes more rain.
- **The bend decides the shape**: a hard switch, a smooth one, or a ramp.

Two weights and one bias are only three numbers. All that this neuron knows about buses is in those three numbers.

## What people get wrong

- **"A neuron makes a decision."** It does arithmetic: a few multiplications, a sum and a bend. The decision is how *you* read the number.
- **"The weight is how big the input is."** The input is what happened tonight. The weight is how much the neuron cares, and it stays the same from evening to evening.
- **"The bias is a fudge factor."** Without it every neuron would have to give `z = 0` when all inputs are 0. The bias lets it put its tipping point somewhere else.
- **"A weight of 3 means three times as important as a weight of 1."** Only if both inputs have the same scale. Measure rain in millimetres and its weight shrinks, although nothing about the bus has changed.
- **"The code for this must be complicated."** It is `x @ w + b` and a bend. You are about to see where that comes from.

## Try it yourself

{% include viz.html type="neuron-anatomy" %}

1. Set the rain to 0 and the head start to 0. What is left, and what decides the answer?
2. Find a rain and a head start that cancel exactly, so that `z` equals the bias.
3. Move only the bias until the output is 0.5. Check the sum: what must `z` be?
4. Make the weight on rain negative. Say in words what this neuron now believes about buses.
5. Put the weight on rain back to 1.5. Switch the bend to Step and drag the rain slowly from 0 to 3. Then do the same with Sigmoid. What does the smooth one tell you that the other does not?

## Build it by hand

**What you will have at the end.** The same neuron written four times, each version built from the one before, and a test that all four agree.

**Before you start.** Have Python open. [NumPy for this track](/ai/math/numpy/), builds 3 and 6, covers the arrays in Build 5.

You understand the neuron now. How do you get it into code? Not by staring at the formula. You climb a ladder with four rungs, and every page of this section uses the same ladder:

| Rung | What you write | Why this comes next |
| --- | --- | --- |
| **Numbers** | The calculation, exactly as on paper | You know the right answer before there is any code to doubt |
| **Names** | One line for each thing you calculated | The program now reads like the explanation |
| **Loops** | The lines that differ only in an index become one line in a loop | It works for any size |
| **Arrays** | The loop becomes one array operation | It is short and fast |

Never skip to the top. When you do not know how to write something, go down a rung.

### Build 1: Numbers

```python
import math
```

```python
# Rung 1: numbers. Type the calculation exactly as you did it on paper.
print("numbers:", round(1 / (1 + math.exp(-(1.5 * 2 + -1.0 * 1 + -1.5))), 4))
```

It prints 0.6225, the answer from Step 4. This line is useless as a program, and it is the most useful line you will write, because every later version has to give the same number.

### Build 2: Names

First the bends, each a direct copy of its rule in the table:

```python
def sigmoid(z: float) -> float:
    return 1 / (1 + math.exp(-z))

def relu(z: float) -> float:
    return max(0.0, z)
```

Now give each quantity from Steps 1 to 4 a name, and each calculation a line:

```python
# Rung 2: names. One line per thing you calculated.
rain, head_start = 2, 1
w_rain, w_head, b = 1.5, -1.0, -1.5
from_rain = w_rain * rain
from_head = w_head * head_start
z = from_rain + from_head + b
a = sigmoid(z)
print("names:  ", round(a, 4), "| from_rain", from_rain, "| from_head", from_head, "| z", z)
```

Compare this with the picture in Step 5. There is **one line for each arrow into a box**. If you can draw the calculation, you can write this version without thinking, and if something is wrong you can print any name and see which step went wrong.

### Build 3: From lines to a loop

Look at two of those lines:

```text
from_rain = w_rain * rain
from_head = w_head * head_start
```

They are the same line with different names. Whenever you notice that, put the values into lists and write the line once.

**Write it yourself first.** Make a function `neuron(xs, ws, b, bend)`, where `xs` and `ws` are lists of the same length. Start `z` at the bias. For each pair, add weight times input. Then bend. `neuron([2, 1], [1.5, -1.0], -1.5, sigmoid)` must give 0.6225.

<details class="check" markdown="1">
<summary>Open this when yours works, or when you are stuck</summary>

```python
def neuron(xs: list[float], ws: list[float], b: float, bend) -> float:
    """Multiply each input by its weight, add them up with the bias, then bend."""
    z = b
    for x, w in zip(xs, ws):
        z += w * x
    return bend(z)
```

Three things to notice. The total `z` starts at `b`, so the bias needs no special line. `zip` walks through both lists together, which is what "the same i" means in the formula. And `bend` is passed in as a function, because the neuron should not care which one it gets.

</details>

```python
# Rung 3: a loop. It no longer matters how many inputs there are.
print("loop:   ", round(neuron([2, 1], [1.5, -1.0], -1.5, sigmoid), 4))
```

### Build 4: How a formula reads as code

You have now translated a formula into a loop. Here is the dictionary you used. It covers most of what you will meet in this field.

| In the formula | Say it as | In code |
| --- | --- | --- |
| $$x_i$$ | "x number i" | `x[i]` |
| $$\sum_i \dots$$ | "for every i, add up" | a loop with `total += ...` |
| $$\sum_i w_i x_i$$ | "multiply in pairs and add" | `x @ w` |
| $$\sigma(z)$$ | "do σ to z" | `sigmoid(z)` |
| $$W_{ij}$$ | "from input i to neuron j" | `W[i, j]` |
| $$a \leftarrow \dots$$ | "a becomes" | `a = ...` |

An index that appears under a $$\sum$$ is a loop that adds. An index that does not is a loop that produces one result per turn.

### Build 5: From a loop to an array

"Multiply in pairs and add" is a dot product ([Vectors](/ai/math/vectors/)), and NumPy writes it `@`. So the whole loop is `x @ w`, and the bias is added after it:

```python
def neuron_array(x: np.ndarray, w: np.ndarray, b: float) -> np.ndarray:
    """The same neuron. x can be one example, shape (2,), or many, shape (n, 2)."""
    z = x @ w + b
    return 1 / (1 + np.exp(-z))
```

```python
# Rung 4: an array. First one evening, then four at once.
w = np.array([1.5, -1.0])
print("array:  ", round(float(neuron_array(np.array([2, 1]), w, -1.5)), 4))
evenings = np.array([[2, 1], [0, 0], [1, 3], [3, 0]])
print("four evenings:", np.round(neuron_array(evenings, w, -1.5), 3))
```

Look at the last two lines. `evenings` has one evening per row, and the *same function* handles all four at once, because `(4, 2) @ (2,)` gives four sums. That comes free with arrays and is the reason everybody uses them.

### Build 6: Prove that the rungs agree

```python
# Every rung must give the same answer as the rung below it.
rng = np.random.default_rng(0)
for _ in range(100):
    x, w, b = rng.normal(0, 1, 5), rng.normal(0, 1, 5), rng.normal()
    assert abs(neuron(x, w, b, sigmoid) - neuron_array(x, w, b)) < 1e-12
print("loop and array agree on 100 random neurons")
```

A new version is right when it agrees with the version you already trust, on inputs you did not choose. Write this test every time you climb a rung.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
numbers: 0.6225
names:   0.6225 | from_rain 3.0 | from_head -1.0 | z 0.5
loop:    0.6225
array:   0.6225
four evenings: [0.622 0.182 0.047 0.953]
loop and array agree on 100 random neurons
```

**Break it on purpose.** In `neuron`, change `z = b` to `z = 0.0`. The loop rung now prints 0.8808, and the program stops at the test with an `AssertionError`. A forgotten bias is one of the most common slips, and the result still looks like a reasonable probability. Only the comparison shows that it is wrong.

### Take it further

1. **Close this page and write `neuron` and `neuron_array` from nothing.** Check them against 0.6225. If you get stuck, come back, close it again, and restart from an empty file.
2. Add a third input, the number of roadworks on the route, with a weight of 0.8. Which of your four versions had to change? (With one roadwork all four must give 0.7858. The first two need a new term. In the loop and in the array version only the lists get longer.)
3. Write `tanh_bend(z)` for $$\tanh z = \frac{e^z - e^{-z}}{e^z + e^{-z}}$$, going from formula to code with the dictionary. Compare it with `math.tanh`.
4. Find weights and a bias that make a neuron with the step bend answer "is x1 larger than x2?". (The weights 1 and −1 with the bias 0. The sum is then x1 − x2.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
neuron(inputs, weights, bias, bend):
    z = bias
    for each input and its weight:
        z = z + weight × input
    return bend(z)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""One neuron, written four times: numbers, names, a loop, an array."""
import math
import numpy as np

def sigmoid(z: float) -> float:
    return 1 / (1 + math.exp(-z))

def relu(z: float) -> float:
    return max(0.0, z)

def neuron(xs: list[float], ws: list[float], b: float, bend) -> float:
    """Multiply each input by its weight, add them up with the bias, then bend."""
    z = b
    for x, w in zip(xs, ws):
        z += w * x
    return bend(z)

def neuron_array(x: np.ndarray, w: np.ndarray, b: float) -> np.ndarray:
    """The same neuron. x can be one example, shape (2,), or many, shape (n, 2)."""
    z = x @ w + b
    return 1 / (1 + np.exp(-z))

def main() -> None:
    # Rung 1: numbers. Type the calculation exactly as you did it on paper.
    print("numbers:", round(1 / (1 + math.exp(-(1.5 * 2 + -1.0 * 1 + -1.5))), 4))
    # Rung 2: names. One line per thing you calculated.
    rain, head_start = 2, 1
    w_rain, w_head, b = 1.5, -1.0, -1.5
    from_rain = w_rain * rain
    from_head = w_head * head_start
    z = from_rain + from_head + b
    a = sigmoid(z)
    print("names:  ", round(a, 4), "| from_rain", from_rain, "| from_head", from_head, "| z", z)
    # Rung 3: a loop. It no longer matters how many inputs there are.
    print("loop:   ", round(neuron([2, 1], [1.5, -1.0], -1.5, sigmoid), 4))
    # Rung 4: an array. First one evening, then four at once.
    w = np.array([1.5, -1.0])
    print("array:  ", round(float(neuron_array(np.array([2, 1]), w, -1.5)), 4))
    evenings = np.array([[2, 1], [0, 0], [1, 3], [3, 0]])
    print("four evenings:", np.round(neuron_array(evenings, w, -1.5), 3))
    # Every rung must give the same answer as the rung below it.
    rng = np.random.default_rng(0)
    for _ in range(100):
        x, w, b = rng.normal(0, 1, 5), rng.normal(0, 1, 5), rng.normal()
        assert abs(neuron(x, w, b, sigmoid) - neuron_array(x, w, b)) < 1e-12
    print("loop and array agree on 100 random neurons")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Logistic regression** is one neuron with a sigmoid.
- **A fully connected layer**, the kind on the next pages, is a row of these that read the same inputs.
- **A GPT** has blocks in which each token passes through thousands of them ([The Transformer](/ai/transformers/transformer-architecture/)).

## Limits

- One neuron can only weigh its inputs up and draw one straight boundary. The next page shows a four-row table that it cannot learn.
- We made up the weights. Finding them from data is the subject of [How One Neuron Learns](/ai/neural-networks/how-a-neuron-learns/).

## Check yourself

<details class="check">
<summary>A neuron has weights 2 and −1, bias 1 and the ReLU bend. What does it output for the inputs 1 and 5?</summary>
<p>z = 2 × 1 − 1 × 5 + 1 = −2. ReLU turns a negative sum into 0, so it outputs 0.</p>
</details>

<details class="check">
<summary>You double both weights and the bias of a sigmoid neuron. What happens to its tipping point, and to its answers?</summary>
<p>The tipping point stays where it was, because z is 0 in the same places. Everywhere else z is twice as far from 0, so the answers move closer to 0 and 1. The neuron has become more certain without learning anything.</p>
</details>

<details class="check">
<summary>Which part of <code>x @ w + b</code> is the Σ in the formula?</summary>
<p>The <code>@</code>. It multiplies in pairs and adds the products up. The <code>+ b</code> happens once, after the sum.</p>
</details>

<details class="check">
<summary>You have a formula and no idea how to code it. What do you do first?</summary>
<p>Work it out on paper for one tiny example and type those numbers in. Then name each quantity, one line per calculation. Loops and arrays come after that, each checked against the version before.</p>
</details>

<details class="check">
<summary><code>X</code> has shape (100, 7). What shape must <code>w</code> have, and what comes out of <code>X @ w + b</code>?</summary>
<p><code>w</code> has shape (7,), one weight per input. The result has shape (100,), one sum per example. The single bias is added to each of them.</p>
</details>
