---
title: "Functions and Notation"
description: "Learn to read a formula from a machine-learning paper the way you read code: functions, subscripts, the big sigma, and what every symbol says out loud."
level: Beginner
time: 15 min
math: true
next:
  - /ai/math/exponentials-and-logarithms/
  - /ai/math/numpy/
  - /ai/math/derivatives/
---

## The problem

Here is the loss function of the simplest model in machine learning, as a paper prints it:

$$L(w, b) = \frac{1}{n}\sum_{i=1}^{n}\left(\hat{y}_i - y_i\right)^2$$

If that line makes you want to close the tab, you are the reader this page is for. Nothing in it is harder than school arithmetic. It says: *for each example, take the prediction minus the truth, square it, add those up, and divide by how many there were*. A programmer would write it as a five-line loop.

What stops people is not the maths. It is that nobody told them how to say the symbols out loud. Pages on this track mostly write formulas as code, but papers do not, and many pages link to papers.

So one question for this page: how do you turn a line like that into something you can read, run and check?

## Building the idea

One small example carries the page. Three flats, with their size and monthly rent:

| Flat | Size (m²) | Rent (€) |
| --- | --- | --- |
| 1 | 30 | 600 |
| 2 | 50 | 1,000 |
| 3 | 80 | 1,400 |

### Step 1: A function is a rule with an input and an output

You have written functions in Python. A mathematical **function** is the same thing: something goes in, a rule is applied, something comes out.

$$f(x) = 15x + 200$$

Read it as "f of x equals fifteen x plus two hundred". `f` is the name, `x` is the input, and the right-hand side is the body. Then $$f(30)$$ means "run it with x = 30", which gives 650.

Two habits of notation to get used to. Letters written side by side are multiplied, so $$15x$$ is `15 * x`. And brackets after a function's name mean "applied to", not "times".

### Step 2: A straight line has a slope and a start

That function draws a straight line. Feed it 30, 31 and 32 and it returns 650, 665 and 680. Each extra square metre adds 15.

The 15 is the **slope**: how much the output changes when the input goes up by one. The 200 is the **intercept**: the output when the input is zero, where the line starts. A slope of 0 is a flat line. A negative slope goes downhill.

"How much does the output move when I move the input?" is the most important question on this track. For a line the answer is the same everywhere. [Derivatives](/ai/math/derivatives/) asks it of curves.

### Step 3: Some letters are inputs, some are dials

Why 15 and 200? No reason. Leave them open:

$$f(x) = wx + b$$

`x` is the input, and it changes with every flat. `w` and `b` are different. They are the function's **parameters**, dials you set once and then use for every flat. Machine learning calls them the **weight** and the **bias**. Different settings give different lines.

This is what a **model** is: a function with dials. This one has two. GPT-3 has 175 billion. Training means finding good settings.

### Step 4: Small letters below are labels, hats are guesses

You have three sizes and three rents, and inventing a letter for each does not scale. So number them. $$x_1$$ is the first size, $$x_2$$ the second, and $$x_i$$, "x sub i", is whichever one you are talking about. The small letter is a **subscript**, and it is an array index: `x[i]`. Papers count from 1 and Python from 0.

A small number *above* is a power, as at school: $$x^2$$ is x times x. Below is a label, above is usually arithmetic. (When the place below is taken, papers hang a label above as well. $$x^{(2)}$$, with brackets, is the second example. $$W^Q$$, with a capital letter, is a matrix called W-Q. Neither is a power.)

Two decorations are everywhere. A hat means "predicted": $$y_i$$ is the true rent of flat i, and $$\hat{y}_i$$, "y hat", is the model's guess. A bar means "average": $$\bar{x}$$ is the mean of the sizes.

### Step 5: The big sigma is a for loop

Now the symbol that frightens people.

$$\sum_{i=1}^{3} x_i$$

It is a Greek capital S, for **sum**. Below it, a counter and where it starts. Above it, where it stops. To its right, the body of the loop. So this says: for i from 1 to 3, add up $$x_i$$. That is 30 + 50 + 80 = 160.

```text
total = 0
for i in 1, 2, 3:
    total = total + x[i]
```

Put $$\frac{1}{n}$$ in front, where n is how many there are, and you have the average. The sigma's cousin, a capital pi, $$\prod$$, is the same loop with multiplication: the **product** of all the terms.

### Step 6: Now read the whole line

$$L(w, b) = \frac{1}{n}\sum_{i=1}^{n}\left(\hat{y}_i - y_i\right)^2$$

Work from the inside out, as you would with nested brackets in code.

1. $$\hat{y}_i - y_i$$: for flat i, the prediction minus the truth. The error.
2. $$(\ldots)^2$$: square it. Now a miss of −50 counts the same as a miss of +50.
3. $$\sum$$: do that for every flat and add up.
4. $$\frac{1}{n}$$: divide by the number of flats.

With w = 15 and b = 200 the predictions are 650, 950 and 1,400. The errors are 50, −50 and 0. Squared: 2,500, 2,500 and 0. The average is 1,667.

Notice what is inside the brackets on the left: $$L(w, b)$$, not $$L(x)$$. The data is fixed. **The loss is a function of the dials.** Change the dials and the loss changes:

```text
w=10 b=200  errors=[-100, -300, -400]  loss=86667
w=15 b=200  errors=[50, -50, 0]  loss=1667
w=20 b=200  errors=[200, 200, 400]  loss=80000
```

A line that is too flat scores 86,667, one that is too steep scores 80,000, and the one in the middle scores 1,667. Finding the dials with the smallest loss is all that "training" means.

### Step 7: Smallest value, and where it is

Two more words turn up constantly.

$$\min_w L(w)$$ is the smallest loss you can get. $$\arg\min_w L(w)$$, the **argmin**, is the *setting* that gets it. One is a price and the other is which shop to go to. Among the five slopes the program tries, the minimum is 1,667 and the argmin is 15. **Argmax** is the same for the largest: "the model picks the argmax" means it picks the most likely word, not that word's probability.

### Step 8: Functions feed functions

If the output of one function goes into another, you have a **composition**, written $$g(f(x))$$. The inner one runs first.

Order matters. Double 5 and then add three, and you get 13. Add three first and then double, and you get 16.

A neural network is a long composition: the output of layer one feeds layer two, and so on. Between the layers sits a small function with a corner in it:

$$\text{relu}(z) = \max(0, z)$$

Negative numbers become 0 and positive ones pass through. A line fed into a line is still a line, so without that corner a hundred layers could do no more than one. [From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/) builds on this.

### Step 9: The symbols you will meet

Come back to this table when a paper stops you.

| Symbol | Say | In Python |
| --- | --- | --- |
| $$x_i$$, $$W_{ij}$$ | "x sub i"; "W, row i, column j" | `x[i]`, `W[i, j]` |
| $$\hat{y}$$, $$\bar{x}$$ | "y hat", a prediction; "x bar", a mean | `y_pred`, `x.mean()` |
| $$\sum_i$$, $$\prod_i$$ | "sum over i", "product over i" | `sum(...)`, `math.prod(...)` |
| $$\sqrt{x}$$ | "root x": what times itself gives x | `math.sqrt(x)` |
| $$\approx$$, $$\propto$$ | "roughly equals"; "is proportional to" | |
| $$\in$$ | "is in", "belongs to" | `x in xs` |
| $$\mathbb{R}^{768}$$ | "R 768": all lists of 768 ordinary numbers | an array of shape `(768,)` |
| $$\theta$$ (theta) | all of a model's dials together | `params` |
| $$\eta$$ (eta) or $$\alpha$$ (alpha) | the learning rate | `lr` |
| $$\mu$$ (mu), $$\sigma$$ (sigma) | the mean; the spread. $$\sigma(z)$$ with brackets is the sigmoid function | `x.mean()`, `x.std()` |
| $$\epsilon$$ (epsilon) | a tiny number | `1e-8` |
| $$\Delta x$$ (delta x) | a change in x | `x_new - x_old` |
| $$\frac{\partial L}{\partial w}$$ | "the slope of L with respect to w" | [Gradients](/ai/math/derivatives-and-gradients/) |
| $$\nabla L$$ | "the gradient of L", the list of all its slopes | [Gradients](/ai/math/derivatives-and-gradients/) |

## What people get wrong

- **"I can't read this, so I'm not good at maths."** You have not been told how it is pronounced. Say each symbol aloud once and most formulas turn into a loop.
- **"$$x^2$$ and $$x_2$$ are similar things."** Above is arithmetic, x times x. Below is a name tag, the second x.
- **"$$f(x)$$ means f times x."** It means f applied to x. Context tells you: if f is a function, it is a call.
- **"The loss is a function of the data."** During training the data stands still and the dials move. That is why it is written $$L(w, b)$$.
- **"Argmax is the largest value."** It is *where* the largest value is.
- **"A formula has to be understood all at once."** Nobody reads it that way. Start at the innermost bracket and work outwards, with three numbers in hand.

## Try it yourself

{% include viz.html type="read-a-sum" %}

The plot shows the three flats, the line, and a rose bar for each error. The table on the right is the loop.

1. Press Play and watch the sum build up one flat at a time. Say the formula aloud as it goes.
2. Set `w` to 10 and step through again. Which flat contributes most to the total, and why is it so much more than the others?
3. Switch to **Turn the dials** and get the loss under 1,500. Can you reach 0?
4. Leave `w` alone and move only `b`. The line slides up and down without tilting.

## Build it by hand

**What you will have at the end.** The formula at the top of the page as running code, plus the four other pieces of notation the track uses most. No libraries.

**Before you start.** Python functions, lists and loops.

### Build 1: The data and its labels

The subscript notation is a list and an index. Three sizes, three rents, and `n` for how many.

```python
sizes = [30, 50, 80]            # x: one size per flat, in square metres
rents = [600, 1000, 1400]       # y: the true rent of each flat
n = len(sizes)
```

$$x_1$$ in a paper is `sizes[0]` here.

### Build 2: A function with dials

The input and the two dials are all ordinary arguments in Python. In the maths you would write $$f(x)$$ and remember that w and b are set.

```python
def predict(x: float, w: float, b: float) -> float:
    """f(x) = w x + b: a straight line. w is the slope, b the starting height."""
    return w * x + b
```

Call it with neighbouring inputs to see the slope:

```python
print("f(30), f(31), f(32):", [predict(x, w=15, b=200) for x in (30, 31, 32)])
```

The outputs go up by 15 each time. That is what a slope of 15 means.

### Build 3: The sigma as a loop

Now write the loss exactly as the formula reads, one piece per line.

```python
def loss(w: float, b: float) -> float:
    """L(w, b) = (1/n) * sum over i of (prediction_i - y_i) squared."""
    total = 0.0
    for i in range(n):                              # the big sigma is this loop
        error = predict(sizes[i], w, b) - rents[i]  # y-hat_i minus y_i
        total += error ** 2
    return total / n                                # the 1/n in front
```

Find each symbol: the loop is $$\sum_{i=1}^{n}$$, `error` is $$\hat{y}_i - y_i$$, `** 2` is the square, and the division at the end is $$\frac{1}{n}$$. Notice the arguments. `loss` takes the dials, and the data stays put.

### Build 4: Score three settings

```python
for w, b in [(10, 200), (15, 200), (20, 200)]:
    errors = [predict(x, w, b) - y for x, y in zip(sizes, rents)]
    print(f"w={w} b={b}  errors={errors}  loss={loss(w, b):.0f}")
```

One number per setting, so two settings can be compared. That is the whole reason a loss exists.

### Build 5: Smallest, and where

```python
slopes = [10, 15, 16, 17, 20]
losses = [loss(w, 200) for w in slopes]
print(f"min = {min(losses):.0f}, argmin = {slopes[losses.index(min(losses))]}")
```

`min(losses)` is the smallest loss. `slopes[losses.index(...)]` is the slope that achieved it, the argmin. In NumPy it is one call, `np.argmin`.

### Build 6: Products and compositions

`math` is a set of functions that comes with Python, and `import` fetches it. This line goes to the top of the file:

```python
import math
```

Now the product of three numbers, beside their sum:

```python
p = [0.5, 0.2, 0.1]
print(f"sum = {sum(p):.1f}, product = {math.prod(p):.2f}")
```

The same three numbers, once with $$\sum$$ and once with $$\prod$$. Products of probabilities shrink fast, which is the subject of the [next page](/ai/math/exponentials-and-logarithms/).

The corner function from Step 8 is one line:

```python
def relu(z: float) -> float:
    """max(0, z): negative numbers become 0, positive ones pass through."""
    return max(0.0, z)
```

Now two functions in both orders, and the corner at work:

```python
double = lambda x: 2 * x
add_three = lambda x: x + 3
print("add_three(double(5)) =", add_three(double(5)), "| double(add_three(5)) =", double(add_three(5)))
print("relu:", [relu(z) for z in (-2.0, -0.5, 0.0, 1.5)])
```

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
f(30), f(31), f(32): [650, 665, 680]
w=10 b=200  errors=[-100, -300, -400]  loss=86667
w=15 b=200  errors=[50, -50, 0]  loss=1667
w=20 b=200  errors=[200, 200, 400]  loss=80000
min = 1667, argmin = 15
sum = 0.8, product = 0.01
add_three(double(5)) = 13 | double(add_three(5)) = 16
relu: [0.0, 0.0, 0.0, 1.5]
```

Check the middle loss by hand: errors 50, −50 and 0, squares 2,500, 2,500 and 0, and 5,000 divided by 3.

**Break it on purpose.** Change `error ** 2` to `error` and run it again. These lines change:

```text
w=10 b=200  errors=[-100, -300, -400]  loss=-267
w=15 b=200  errors=[50, -50, 0]  loss=0
w=20 b=200  errors=[200, 200, 400]  loss=267
min = -267, argmin = 10
```

Without the square, the errors 50 and −50 cancel and the middle line scores a perfect 0, though it is wrong about two flats out of three. Worse, the line that is much too low now scores *best*, because its negative errors look small. The argmin becomes 10. The square is not decoration.

### Take it further

- Replace the square with the absolute value, `abs(error)`. This is another real loss, the mean absolute error. Does the best slope change?
- Write $$\sum_{i=1}^{n} x_i y_i$$ as a loop. You have just written a dot product, the subject of [Vectors](/ai/math/vectors/).
- Pick a formula from any paper on the [reading list](/ai/reading-list/) and write each symbol's meaning beside it. You will not know them all yet. Come back after each page.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
loss(w, b):
    total = 0
    for i in 1 .. n:
        prediction = w * x[i] + b
        error = prediction - y[i]
        total = total + error * error
    return total / n

argmin over some settings:
    keep the setting whose loss is smallest so far
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Reading formulas: every symbol in a loss function, turned into code."""
import math

sizes = [30, 50, 80]            # x: one size per flat, in square metres
rents = [600, 1000, 1400]       # y: the true rent of each flat
n = len(sizes)

def predict(x: float, w: float, b: float) -> float:
    """f(x) = w x + b: a straight line. w is the slope, b the starting height."""
    return w * x + b

def loss(w: float, b: float) -> float:
    """L(w, b) = (1/n) * sum over i of (prediction_i - y_i) squared."""
    total = 0.0
    for i in range(n):                              # the big sigma is this loop
        error = predict(sizes[i], w, b) - rents[i]  # y-hat_i minus y_i
        total += error ** 2
    return total / n                                # the 1/n in front

def relu(z: float) -> float:
    """max(0, z): negative numbers become 0, positive ones pass through."""
    return max(0.0, z)

def main() -> None:
    print("f(30), f(31), f(32):", [predict(x, w=15, b=200) for x in (30, 31, 32)])
    for w, b in [(10, 200), (15, 200), (20, 200)]:
        errors = [predict(x, w, b) - y for x, y in zip(sizes, rents)]
        print(f"w={w} b={b}  errors={errors}  loss={loss(w, b):.0f}")

    slopes = [10, 15, 16, 17, 20]
    losses = [loss(w, 200) for w in slopes]
    print(f"min = {min(losses):.0f}, argmin = {slopes[losses.index(min(losses))]}")

    p = [0.5, 0.2, 0.1]
    print(f"sum = {sum(p):.1f}, product = {math.prod(p):.2f}")

    double = lambda x: 2 * x
    add_three = lambda x: x + 3
    print("add_three(double(5)) =", add_three(double(5)), "| double(add_three(5)) =", double(add_three(5)))
    print("relu:", [relu(z) for z in (-2.0, -0.5, 0.0, 1.5)])

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
f(30), f(31), f(32): [650, 665, 680]
w=10 b=200  errors=[-100, -300, -400]  loss=86667
w=15 b=200  errors=[50, -50, 0]  loss=1667
w=20 b=200  errors=[200, 200, 400]  loss=80000
min = 1667, argmin = 15
sum = 0.8, product = 0.01
add_three(double(5)) = 13 | double(add_three(5)) = 16
relu: [0.0, 0.0, 0.0, 1.5]
```

The first line shows the slope: three neighbouring sizes, three rents 15 apart. The next three score three lines, and the middle one wins by a factor of fifty. The last lines show a sum against a product, two compositions in different orders, and the corner function at work.

## Where it shows up

- **Nearly every loss on this track** is an average over examples of some per-example penalty: $$\frac{1}{n}\sum_i$$ of something.
- **The standard layer of a network** is $$wx + b$$ with lists of numbers in place of single ones ([Matrices](/ai/math/vectors-and-matrices/)).
- **Attention** in the original paper is one line of notation: a composition of a product, a division by a square root and a softmax ([Attention](/ai/transformers/attention/)). By then you will have met all three.

## Limits

- Notation is not standardised. One paper's $$\sigma$$ is a spread and another's is the sigmoid; one writes $$f(x; \theta)$$ and another $$f_\theta(x)$$ for the same thing. Look for the sentence that defines the letters. A good paper has one.
- A formula tells you what is computed, not how to compute it well. Several formulas on later pages overflow or lose precision if you type them in literally.

## Check yourself

<details class="check">
<summary>Read this aloud and compute it for the sizes 30, 50 and 80: the sum, for i from 1 to 3, of <code>x_i − 50</code>.</summary>
<p>"For each size, take away 50, and add up": −20 + 0 + 30 = 10.</p>
</details>

<details class="check">
<summary>A model is <code>f(x) = −2x + 7</code>. What is its slope, what is f(3), and what happens to the output when x goes up by 5?</summary>
<p>The slope is −2, f(3) is 1, and the output falls by 10: the slope times the change in the input.</p>
</details>

<details class="check">
<summary>A classifier gives cat 0.2, dog 0.7 and bird 0.1. What are the max and the argmax?</summary>
<p>The max is 0.7. The argmax is dog.</p>
</details>

<details class="check">
<summary>Why is the loss written as a function of w and b, when the sizes and rents are in the formula too?</summary>
<p>Because during training they are fixed. The only things you are free to change are the dials, and the loss tells you how good a setting of them is.</p>
</details>

<details class="check">
<summary>One flat is predicted €100 too high and another €100 too low. What is the average error, the average squared error, and which one tells you something is wrong?</summary>
<p>The average error is 0 and the average squared error is 10,000. Only the second notices, because squaring stops the two misses from cancelling.</p>
</details>
