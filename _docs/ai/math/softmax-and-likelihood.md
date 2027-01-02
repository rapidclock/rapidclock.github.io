---
title: "Softmax and Likelihood"
description: "How a model turns raw scores into probabilities, why its loss is the logarithm of one of them, and the short formula, prediction minus truth, that tells every score which way to move."
level: Beginner
time: 20 min
math: true
prereqs:
  - /ai/math/exponentials-and-logarithms/
  - /ai/math/derivatives/
  - /ai/math/spread-and-estimates/
  - /ai/math/entropy-and-cross-entropy/
next:
  - /ai/math/gradient-of-a-layer/
  - /ai/ml/logistic-regression/
  - /ai/transformers/language-models/
---

## The problem

A model looks at a photo and gives three scores: cat 2, dog 1, bird −1. It favours cat. But by how much? "Two" is not a probability. The scores do not add up to 1, and one of them is negative.

You need three things to make this model useful, and to make it learn:

1. a way to turn any scores into probabilities;
2. one number that says how bad those probabilities are, given the right answer;
3. for each score, which way to move it to make that number smaller.

The last layer of most classifiers and of every language model does exactly these three things. They fit together so neatly that the third one collapses to a single subtraction.

## Building the idea

### Step 1: The obvious way fails

To turn numbers into shares, divide each by the total. The total of 2, 1 and −1 is 2:

```text
scores / total:  [ 1.   0.5 -0.5]
```

A 100% chance of cat, 50% of dog and minus 50% of bird. Nonsense. Dividing by the total works only if every number is positive.

### Step 2: Make them positive first, then divide

What turns any number into a positive one, and keeps the order? The exponential, eˣ. It is positive everywhere, and a bigger x always gives a bigger result. So exponentiate, *then* divide by the total:

```text
e^score:         [7.39 2.72 0.37] total 10.48
softmax:         [0.705 0.259 0.035]
```

7.39 out of 10.48 is 0.705. The three shares are positive and add up to 1. This is **softmax**:

$$p_i = \frac{e^{z_i}}{\sum_j e^{z_j}}$$

Read it as: "e to my score, over the sum of e to everyone's score." The raw scores z are called **logits**.

### Step 3: Only the gaps matter

Add 1000 to all three scores and nothing happens:

```text
add 1000 to all: [0.705 0.259 0.035]
```

Adding a constant c multiplies every $$e^{z}$$ by the same $$e^{c}$$, and that cancels between top and bottom. Softmax sees only the *differences* between scores. A gap of 1 always means 2.72 times as likely, wherever it occurs.

This hands you a free repair. e¹⁰⁰² is too large for a computer to store, so the plain formula breaks on large scores. Since shifting changes nothing, subtract the largest score from all of them first. The biggest exponent is then 0, and nothing can overflow.

*Multiplying* the scores is another matter:

```text
double them:     [0.879 0.119 0.002]
```

The gaps have doubled, so the leader takes more. Dividing them does the reverse and evens things out. The number you divide by is called the **temperature**, and it is the creativity setting of a chatbot ([Sampling](/ai/transformers/sampling/)).

### Step 4: With two classes it is the sigmoid

Is this email spam or not? With two scores a and b, softmax gives $$e^a / (e^a + e^b)$$. Divide top and bottom by $$e^a$$:

$$\frac{1}{1 + e^{-(a - b)}}$$

That is the S-shaped **sigmoid** curve, applied to the gap. So a yes-or-no model needs only one score, not two. A score of 0 means 50%. The program confirms the match:

```text
softmax([1.5, -0.5])[0] = 0.8808, sigmoid(1.5 - -0.5) = 0.8808
```

### Step 5: Which model makes the data least surprising?

Now for the loss. You find an odd coin and toss it ten times: 7 heads, 3 tails. What is its chance of heads?

You would say 0.7. Here is the reasoning behind that instinct. For each candidate p, ask how probable it makes *what you saw*. That number, p⁷ × (1 − p)³, is the **likelihood** of p:

```text
P(heads)=0.5: likelihood 0.000977, average loss 0.6931
P(heads)=0.6: likelihood 0.001792, average loss 0.6325
P(heads)=0.7: likelihood 0.002224, average loss 0.6109
P(heads)=0.8: likelihood 0.001678, average loss 0.6390
```

0.7 wins. Choosing the setting that makes the observed data most probable is called **maximum likelihood**, and nearly every model in this track is trained that way.

Look at the last column. With a million examples the likelihood is a product of a million small numbers, which underflows to zero. So take its log, which turns the product into a sum. Flip the sign, so that smaller is better, and divide by the number of examples:

$$\text{loss} = -\frac{1}{n}\sum_{i} \log p(\text{what happened in example } i)$$

It is lowest in the same row where the likelihood is highest. And you know this formula. It is the average surprise, the **cross-entropy** of [Entropy and Cross-entropy](/ai/math/entropy-and-cross-entropy/). *Being least surprised by the data* and *making the data most probable* are the same goal. For one photo of a cat the loss is −ln 0.705 = 0.349.

### Step 6: Squared error is the same idea

For predicting a number, such as a price, you will use the squared error. Is that a different philosophy? No.

Assume the true value is your prediction plus bell-curve noise, with the same spread for every example. For spread 1 the curve has the height $$\frac{1}{\sqrt{2\pi}}\, e^{-(\text{error})^2/2}$$. It is highest where the error is 0 and falls equally on both sides. (The fraction in front does not depend on the error. It only scales the curve so that the area under it is 1.) Take minus the log and the e disappears, leaving half the squared error plus a constant, $$\ln \sqrt{2\pi} = 0.919$$:

```text
truth 10, guess  9.0: -log density 1.419, half squared error 0.5
truth 10, guess 10.0: -log density 0.919, half squared error 0.0
truth 10, guess 12.0: -log density 2.919, half squared error 2.0
```

The two columns differ by 0.919 on every row, and a constant does not affect which guess is best. So **squared error is maximum likelihood with bell-curve noise**. It also tells you when squared error is a poor choice: when misses are not bell-shaped, and a few enormous ones drag the answer towards them.

### Step 7: The gradient is prediction minus truth

Last piece. Which way should each score move? Write the loss for the right answer y, using ln of a fraction as a difference of logs:

$$L = -\ln \frac{e^{z_y}}{\sum_j e^{z_j}} = -z_y + \ln \sum_j e^{z_j}$$

Take the slope for one score $$z_k$$, one part at a time.

- **First part, −z_y.** Its slope is −1 if k is the right answer, and 0 otherwise.
- **Second part, the ln of the total.** By the chain rule, the slope of ln(total) is 1/total times the slope of the total. Only one term of the total contains z_k, and the slope of $$e^{z_k}$$ is itself. So this part is $$e^{z_k}/\text{total}$$, which is just $$p_k$$.

Together:

$$\frac{\partial L}{\partial z_k} = p_k - y_k$$

where $$y_k$$ is 1 for the right answer and 0 for the rest. **Prediction minus truth.** All the exponentials and logs have cancelled out. For the cat photo:

```text
gradient, p - truth: [-0.295  0.259  0.035] | by nudging: [-0.295  0.259  0.035]
```

Cat is too low by 0.295, so its slope is negative and descent raises it. Dog takes most of the blame, 0.259, because it stole the most probability. Bird barely matters. The three always add up to 0: whatever the right answer gains, the others lose.

Follow it downhill for two steps:

```text
step 0: P(cat)=0.705 loss=0.349
step 1: P(cat)=0.802 loss=0.221
step 2: P(cat)=0.851 loss=0.161
```

The corrections shrink as the prediction improves, because the error *is* the gradient. A model that is confidently wrong gets a push of nearly 1. A model that is right is left alone.

## What people get wrong

- **"Softmax finds the maximum."** That is argmax. Softmax is a *soft* version of it: the largest score gets the largest share, and everyone else keeps something.
- **"A softmax output of 0.95 means it is right 95% of the time."** It means the scores had certain gaps. Whether 0.95 really comes true 95% of the time is called calibration, and it has to be measured ([Probability](/ai/math/probability/)).
- **"The likelihood is the probability that the model is correct."** It is the probability of the *data*, if the model were correct. Turning it round takes Bayes' rule and a prior.
- **"A negative score means the model rules it out."** Only the gaps count. Scores of −5, −6 and −8 give exactly the same probabilities as 2, 1 and −1.
- **"Apply softmax, then pass the result to the loss function."** That depends on the library. PyTorch's cross-entropy takes the raw logits and applies softmax itself. Do it twice and training still runs, just badly. Keras expects probabilities unless you set `from_logits=True`, and scikit-learn always does.

## Try it yourself

{% include viz.html type="softmax-lab" %}

1. Slide the bird score up. Which of the other two loses more probability?
2. Raise all three scores by the same amount. What changes?
3. Press **Step downhill** several times. Watch the slopes and the loss. Why does each step do less than the one before?
4. Change the right answer to bird without touching the scores. How large is the loss now, and which score gets the hardest push?
5. Raise the temperature to 4, then lower it to 0.2. In which direction does it become overconfident?

## Build it by hand

**What you will have at the end.** Softmax, the cross-entropy loss and its gradient, checked against measured slopes, plus a coin experiment showing that the loss and the likelihood agree.

**Before you start.** [Exponentials and Logarithms](/ai/math/exponentials-and-logarithms/) and the central difference from [Derivatives](/ai/math/derivatives/).

### Build 1: Watch the obvious way fail

```python
z = np.array([2.0, 1.0, -1.0])                       # scores for cat, dog, bird
print("scores / total: ", z / z.sum())
```

### Build 2: Softmax

```python
def softmax(z: np.ndarray) -> np.ndarray:
    """Exponentiate, then divide by the total. Subtracting the max avoids overflow."""
    e = np.exp(z - z.max())
    return e / e.sum()
```

`z - z.max()` makes the largest exponent 0. By Step 3, it does not alter the answer.

```python
print("e^score:        ", np.round(np.exp(z), 2), "total", round(float(np.exp(z).sum()), 2))
print("softmax:        ", np.round(softmax(z), 3))
print("add 1000 to all:", np.round(softmax(z + 1000), 3))
print("double them:    ", np.round(softmax(2 * z), 3))
```

### Build 3: Two classes

```python
a, b = 1.5, -0.5
print(f"softmax([1.5, -0.5])[0] = {softmax(np.array([a, b]))[0]:.4f}, sigmoid(1.5 - -0.5) = {1 / (1 + np.exp(-(a - b))):.4f}")
```

Softmax on two scores and the sigmoid of their gap agree to four decimals.

### Build 4: The likelihood of a coin

```python
# 7 heads in 10 tosses: which coin makes that most likely?
for p in (0.5, 0.6, 0.7, 0.8):
    likelihood = p ** 7 * (1 - p) ** 3
    average_loss = -(7 * np.log(p) + 3 * np.log(1 - p)) / 10
    print(f"P(heads)={p}: likelihood {likelihood:.6f}, average loss {average_loss:.4f}")
```

`p ** 7 * (1 - p) ** 3` is the probability of one particular sequence with 7 heads and 3 tails. The next line is minus its log, divided by 10.

### Build 5: Where squared error comes from

```python
# Squared error is the same idea when the noise is a bell curve.
for guess in (9.0, 10.0, 12.0):
    density = np.exp(-(10.0 - guess) ** 2 / 2) / np.sqrt(2 * np.pi)
    print(f"truth 10, guess {guess:4.1f}: -log density {-np.log(density):.3f}, half squared error {(10.0 - guess) ** 2 / 2:.1f}")
```

`density` is the height of a bell curve with spread 1, centred on the guess, at the true value 10.

### Build 6: The loss and its gradient

```python
def loss(z: np.ndarray, answer: int) -> float:
    """Minus the log of the probability given to the right answer."""
    return float(-np.log(softmax(z)[answer]))
```

```python
def loss_gradient(z: np.ndarray, answer: int) -> np.ndarray:
    """Slope of the loss for each score: predicted probability minus truth."""
    truth = np.zeros(len(z))
    truth[answer] = 1.0
    return softmax(z) - truth
```

`truth` is a **one-hot** vector: a 1 at the right answer and 0 elsewhere.

### Build 7: Check it, then use it

```python
cat, h = 0, 1e-6
nudged = [(loss(z + h * np.eye(3)[i], cat) - loss(z - h * np.eye(3)[i], cat)) / (2 * h) for i in range(3)]
print("gradient, p - truth:", np.round(loss_gradient(z, cat), 3), "| by nudging:", np.round(nudged, 3))
```

`np.eye(3)[i]` is the one-hot vector for position i, so `z + h * np.eye(3)[i]` nudges one score and leaves the others alone.

```python
for step in range(3):
    print(f"step {step}: P(cat)={softmax(z)[cat]:.3f} loss={loss(z, cat):.3f}")
    z = z - 1.0 * loss_gradient(z, cat)
```

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
scores / total:  [ 1.   0.5 -0.5]
e^score:         [7.39 2.72 0.37] total 10.48
softmax:         [0.705 0.259 0.035]
add 1000 to all: [0.705 0.259 0.035]
double them:     [0.879 0.119 0.002]
softmax([1.5, -0.5])[0] = 0.8808, sigmoid(1.5 - -0.5) = 0.8808
P(heads)=0.5: likelihood 0.000977, average loss 0.6931
P(heads)=0.6: likelihood 0.001792, average loss 0.6325
P(heads)=0.7: likelihood 0.002224, average loss 0.6109
P(heads)=0.8: likelihood 0.001678, average loss 0.6390
truth 10, guess  9.0: -log density 1.419, half squared error 0.5
truth 10, guess 10.0: -log density 0.919, half squared error 0.0
truth 10, guess 12.0: -log density 2.919, half squared error 2.0
gradient, p - truth: [-0.295  0.259  0.035] | by nudging: [-0.295  0.259  0.035]
step 0: P(cat)=0.705 loss=0.349
step 1: P(cat)=0.802 loss=0.221
step 2: P(cat)=0.851 loss=0.161
```

**Break it on purpose.** In `softmax`, change `e = np.exp(z - z.max())` to `e = np.exp(z)`, the formula as written in the books. One line changes, along with a warning about overflow:

```text
add 1000 to all: [nan nan nan]
```

`nan` means "not a number": infinity divided by infinity. The bug does nothing at all while scores are small, then destroys a training run on the day one of them gets large.

### Take it further

- Compute the loss without ever forming the probability: subtract the max, then use `-z[answer] + np.log(np.exp(z).sum())`. This is how libraries do it. Try scores of 0 and 800 with the first class as the right answer, both ways.
- Give the wrong answers some weight: replace the one-hot truth with 0.9 for cat and 0.05 each for the others. The gradient is still p − truth. (The loss changes too. It is now the full cross-entropy, `-(truth * np.log(softmax(z))).sum()`, and the check by nudging needs that one.) This is called **label smoothing**.
- Repeat the coin experiment with 70 heads in 100. The likelihoods are now tiny, so print them with `:.1e`. Is the peak in the same place? Is it sharper? (Compare each row with the best one. At 7 in 10, P(heads) = 0.6 is 81% as likely as 0.7. At 70 in 100 it is only 12% as likely.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
softmax(z):
    z = z - max(z)                    # avoids overflow, changes nothing
    e = exp of each entry of z
    return e / sum(e)

loss(z, answer):     return -log(softmax(z)[answer])

gradient(z, answer): return softmax(z) - one_hot(answer)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""From raw scores to probabilities to a loss, and the one gradient to remember."""
import numpy as np

def softmax(z: np.ndarray) -> np.ndarray:
    """Exponentiate, then divide by the total. Subtracting the max avoids overflow."""
    e = np.exp(z - z.max())
    return e / e.sum()

def loss(z: np.ndarray, answer: int) -> float:
    """Minus the log of the probability given to the right answer."""
    return float(-np.log(softmax(z)[answer]))

def loss_gradient(z: np.ndarray, answer: int) -> np.ndarray:
    """Slope of the loss for each score: predicted probability minus truth."""
    truth = np.zeros(len(z))
    truth[answer] = 1.0
    return softmax(z) - truth

def main() -> None:
    z = np.array([2.0, 1.0, -1.0])                       # scores for cat, dog, bird
    print("scores / total: ", z / z.sum())
    print("e^score:        ", np.round(np.exp(z), 2), "total", round(float(np.exp(z).sum()), 2))
    print("softmax:        ", np.round(softmax(z), 3))
    print("add 1000 to all:", np.round(softmax(z + 1000), 3))
    print("double them:    ", np.round(softmax(2 * z), 3))

    a, b = 1.5, -0.5
    print(f"softmax([1.5, -0.5])[0] = {softmax(np.array([a, b]))[0]:.4f}, sigmoid(1.5 - -0.5) = {1 / (1 + np.exp(-(a - b))):.4f}")

    # 7 heads in 10 tosses: which coin makes that most likely?
    for p in (0.5, 0.6, 0.7, 0.8):
        likelihood = p ** 7 * (1 - p) ** 3
        average_loss = -(7 * np.log(p) + 3 * np.log(1 - p)) / 10
        print(f"P(heads)={p}: likelihood {likelihood:.6f}, average loss {average_loss:.4f}")

    # Squared error is the same idea when the noise is a bell curve.
    for guess in (9.0, 10.0, 12.0):
        density = np.exp(-(10.0 - guess) ** 2 / 2) / np.sqrt(2 * np.pi)
        print(f"truth 10, guess {guess:4.1f}: -log density {-np.log(density):.3f}, half squared error {(10.0 - guess) ** 2 / 2:.1f}")

    cat, h = 0, 1e-6
    nudged = [(loss(z + h * np.eye(3)[i], cat) - loss(z - h * np.eye(3)[i], cat)) / (2 * h) for i in range(3)]
    print("gradient, p - truth:", np.round(loss_gradient(z, cat), 3), "| by nudging:", np.round(nudged, 3))
    for step in range(3):
        print(f"step {step}: P(cat)={softmax(z)[cat]:.3f} loss={loss(z, cat):.3f}")
        z = z - 1.0 * loss_gradient(z, cat)

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
scores / total:  [ 1.   0.5 -0.5]
e^score:         [7.39 2.72 0.37] total 10.48
softmax:         [0.705 0.259 0.035]
add 1000 to all: [0.705 0.259 0.035]
double them:     [0.879 0.119 0.002]
softmax([1.5, -0.5])[0] = 0.8808, sigmoid(1.5 - -0.5) = 0.8808
P(heads)=0.5: likelihood 0.000977, average loss 0.6931
P(heads)=0.6: likelihood 0.001792, average loss 0.6325
P(heads)=0.7: likelihood 0.002224, average loss 0.6109
P(heads)=0.8: likelihood 0.001678, average loss 0.6390
truth 10, guess  9.0: -log density 1.419, half squared error 0.5
truth 10, guess 10.0: -log density 0.919, half squared error 0.0
truth 10, guess 12.0: -log density 2.919, half squared error 2.0
gradient, p - truth: [-0.295  0.259  0.035] | by nudging: [-0.295  0.259  0.035]
step 0: P(cat)=0.705 loss=0.349
step 1: P(cat)=0.802 loss=0.221
step 2: P(cat)=0.851 loss=0.161
```

The gradient from the formula matches the one found by nudging, and two steps along it take the probability of "cat" from 0.705 to 0.851.

## Where it shows up

- **The last layer of a language model** is a softmax over every token in its vocabulary, and its training loss is minus the log of the probability of the token that came next ([Language Models](/ai/transformers/language-models/)).
- **Attention** uses softmax to share out attention between tokens, with no loss involved ([Attention](/ai/transformers/attention/)).
- **Logistic regression** is Step 4 plus Step 7 with a linear score ([Logistic Regression](/ai/ml/logistic-regression/)).
- **Reward models and DPO** put a sigmoid on the gap between two answers' scores, to learn from human preferences ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/)).

## Limits

- Softmax always spends 100% on the options it has. Shown a photo of a truck, a cat-dog-bird model must still say cat, dog or bird.
- Apart from rounding it never gives exactly 0, so a language model leaves a sliver of probability on every absurd word. Sampling methods cut that tail off.
- Maximum likelihood fits the data you have. With little data it is overconfident: after three heads in three tosses it says the coin can never land tails.

## Check yourself

<details class="check">
<summary>Two classes have scores 5 and 5. What does softmax give? What about 105 and 105?</summary>
<p>0.5 each, both times. Only the gap matters, and the gap is 0.</p>
</details>

<details class="check">
<summary>One score is 3 above another. How many times as likely is it?</summary>
<p>e³, about 20 times. The size of the scores themselves does not matter.</p>
</details>

<details class="check">
<summary>A model gives probabilities 0.1, 0.7, 0.2 and the right answer is the third. What are the loss and the three slopes?</summary>
<p>The loss is −ln 0.2 = 1.61. The slopes are 0.1, 0.7 and −0.8. The third score is pushed up hard, mostly at the expense of the second.</p>
</details>

<details class="check">
<summary>Why do we minimise the negative log-likelihood and not maximise the likelihood itself?</summary>
<p>They have the same best setting. But the likelihood is a product of many small numbers and underflows to 0, while the log turns it into a sum that a computer can hold.</p>
</details>

<details class="check">
<summary>What does the gradient do when the model gives the right answer a probability of 0.999?</summary>
<p>Almost nothing. The slope for that score is −0.001. Examples the model already gets right stop teaching it.</p>
</details>
