---
title: "Learning from a Teacher's Hidden States"
description: "Train a student from intermediate features even when the networks have different widths. Follow the gradient through a temporary bridge and test what the student can retain."
level: Advanced
time: 30 min
requires:
  python: [numpy]
prereqs:
  - /ai/distillation/training-a-student/
  - /ai/math/gradient-of-a-layer/
next:
  - /ai/distillation/matching-relations/
  - /ai/distillation/learning-from-mistakes/
papers:
  - romero-2014
---

## The problem

The teacher sends two tickets to review. One has both a disputed payment and a locked account. The other is almost empty. The final destination is right for both. But the person receiving them needs to know whether to request more details or get two teams involved.

Your student has two internal numbers per ticket. The teacher has three. You try to subtract the two arrays and NumPy refuses. Even if the sizes matched, who says neuron 1 in one model means the same as neuron 1 in the other?

## Building the idea

### Step 1: Decide what to copy

Represent the evidence for billing and access by two numbers x and y. Allow negative values as evidence against a topic. The teacher keeps x, y and their sum. Its routing rule could just check which of x and y is larger, sending ties to review. Both (1, 1) and (0, 0) are ties, but the third number separates them.

Training against the teacher's intermediate values is **feature distillation**. The saved values are sometimes called hints. A correct label tells you where to route the request. The hint may help with another question later. You need access to the relevant teacher activations and a reason to believe those features are useful.

### Step 2: Find a translator between the widths

Let the student keep just (x, y). Can you reconstruct all three teacher values? Take the student row (1, 0). Its desired output is (1, 0, 1). The row (0, 1) should give (0, 1, 1). These are the two rows of a **projection head**, a small trainable map from student features to teacher space.

```text
                             [1  0  1]
(2, 1) times the table       [0  1  1]    gives (2, 1, 3)
```

We call this table the bridge B. It has six numbers and lives only during training. In a real task we usually have no dictionary telling us how to construct it. We learn it from paired rows.

{% include drill.html id="hint-width" %}

### Step 3: Find out whether the teacher will fit

If the teacher instead stores (x, y, z), where z is a third independent measurement, take two tickets with x = y = 1 and different z. Our student gives the same pair to the bridge both times. No deterministic bridge can guess which z to return.

There is also a limit specific to a linear bridge. Every predicted teacher row is a combination of just two rows of B. They span at most a plane. A [rank](/ai/math/rank-and-svd/) check on the target table tells us when exact linear recovery is impossible. It cannot tell us whether the missing part matters to the task.

### Step 4: Train the part that stays

The easiest mistake here is to learn a beautiful translator and leave the student unchanged. To make the distinction visible we will learn the two pieces in separate experiments.

First use the two known features to fit B. Freeze it. Now start a fresh two-by-two student matrix W at zero. Give the student a batch X. Its hidden row is `X @ W`. Only W will learn in this second experiment. This calibration step is possible because we constructed a known feature space. With a real network you can initialise the bridge randomly and train both together.

For (1, 0), the initial prediction is (0, 0, 0). The teacher wants (1, 0, 1). The error is (−1, 0, −1). How should the student's **first** number move? It affects both the first and third outputs. Add the two errors. The slope is −2. The second number affects the second and third outputs, so its slope is −1. A step of size 0.2 on that single example would make the hidden row (0.4, 0.2).

### Step 5: Follow every dependency backwards

Minimise half the sum of squared errors per ticket, averaged over the batch. The half cancels the 2 when differentiating a square. The reported mean squared error averages over individual entries, so it differs from this training loss by a constant factor.

| Forward line | Gradient flowing back |
| --- | --- |
| `H = X @ W` | `d_W = X.T @ d_H / n` when averaging at the end |
| `P = H @ B` | `d_H = (P - target) @ B.T` |
| Half the squared distance | `d_P = P - target` before averaging |

If training both matrices, the other gradient is `d_B = H.T @ d_P / n`. Compute both gradients before changing either matrix. Starting both at zero traps them there. Each gradient needs the other matrix to pass it a signal.

## What people get wrong

- **“The two layers have the same width, so I can compare coordinates directly.”** Permuting the hidden units and undoing that permutation at the next layer can preserve every answer.
- **“The head can recover any missing feature.”** Identical inputs to the head give identical outputs.
- **“An accurate bridge means a better service.”** It may be copying a feature useless for the task. Discard it and score the actual student.
- **“Every teacher layer needs a partner.”** A shallow student can be pulled towards incompatible targets. Try one layer first and compare with the output-only baseline.

## Try it yourself

{% include viz.html type="feature-bridge" %}

1. Leave **Bridge** on **Fitted**. Set **Updates** to 0. For the probe ticket (2, 1), compute the error on each output.
2. Try 1, 5 and 100 updates. Watch the two student numbers and the three reconstructed numbers. Why can all three converge?
3. Set **Bridge** to **Zero**. Can any number of student updates move the hidden row? Find the multiplication that blocks them.

**Hint.** Read the teacher row once and keep it fixed. Compare the reconstruction with that row after each update count.

<details class="check" markdown="1">
<summary>Trace one probe through the fitted and zero bridges</summary>

At zero steps the prediction is (0, 0, 0). Subtracting the teacher row gives (−2, −1, −3). The third output is a sum. Two student numbers suffice because the teacher stores no third independent observation.

| Updates | Student row | Reconstructed row |
| ---: | --- | --- |
| 1 | (0.750, 0.600) | (0.750, 0.600, 1.350) |
| 5 | (1.703, 1.146) | (1.703, 1.146, 2.849) |
| 100 | (2, 1) | (2, 1, 3) to display precision |

The earlier hand update trained on a single ticket. This display trains on four tickets together and then evaluates an unseen one. To reproduce it in Build 4 put `print((test @ encoder)[0], (test @ encoder @ bridge)[0])` just after `encoder = teach(...)`.

With the zero bridge, `(predicted - target) @ bridge.T` sends back zeros. Running more updates keeps the encoder at zero. The final two-ticket check then returns `[False, False]` and raises an assertion in the complete file. Restore 100 bridge steps before testing the coordinate swap.

</details>

## Build it by hand

Make `hints.py` with NumPy. We will test on two new tickets, then delete a feature and look for a loss that refuses to go away.

### Build 1: Calibrate the bridge

```python
import numpy as np


def fit(x: np.ndarray, target: np.ndarray, steps: int) -> np.ndarray:
    w = np.zeros((x.shape[1], target.shape[1]))
    for _ in range(steps):
        error = x @ w - target
        w -= 0.2 * (x.T @ error) / len(x)
    return w
```

For each training row, the slope of a weight equals its input times its output error. The transpose collects those products across rows. This is the same [layer gradient](/ai/math/gradient-of-a-layer/) used for the small router.

### Build 2: Teach the encoder

Write `teach` from the backward table. It takes the same examples and targets plus the fitted bridge and a step count. Return the two-by-two student matrix. Do not change B.

<details class="check" markdown="1">
<summary>Check the transpose that carries the errors home</summary>

```python
def teach(x: np.ndarray, target: np.ndarray, bridge: np.ndarray,
          steps: int) -> np.ndarray:
    encoder = np.zeros((2, 2))
    for _ in range(steps):
        predicted = (x @ encoder) @ bridge
        hidden_grad = (predicted - target) @ bridge.T
        encoder -= 0.2 * x.T @ hidden_grad / len(x)
    return encoder
```

The predicted table has three columns. The transpose has three rows and two columns. Their product has one error per student coordinate.

</details>

### Build 3: Measure at the teacher's width

```python
def mse(x: np.ndarray, y: np.ndarray) -> float:
    return float(((x - y)**2).mean())
```

### Build 4: Compare three experiments

```python
x = np.array([[1., 0.], [0., 1.], [1., 1.], [1., -1.]])
teacher = np.column_stack((x, x[:, 0] + x[:, 1]))
bridge = fit(x, teacher, 100)
print("bridge", bridge.round(2))
test = np.array([[2., 1.], [-1., 2.]])
target = np.column_stack((test, test[:, 0] + test[:, 1]))
for k in [0, 1, 5, 100]:
    encoder = teach(x, teacher, bridge, k)
    print(k, round(mse(test @ encoder @ bridge, target), 4))
lost = x[:, :1]
print("one feature", round(mse(lost @ fit(lost, teacher, 100), teacher), 3))
```

The first two training tickets are the basis rows we worked by hand. The next two teach combinations. `lost` keeps just the first feature and forces different teacher rows to share an input.

### Check it

Run `python hints.py`.

```text
bridge [[1. 0. 1.]
 [0. 1. 1.]]
0 3.3333
1 1.3583
5 0.1704
100 0.0
one feature 0.5
```

The last number is training error, unlike the four above it. We cannot even reproduce the known rows with that missing feature. The printed zero on the two new rows is rounded.

**Break it on purpose.** Fit the bridge for 0 steps instead of 100. All four test errors stay at 3.3333. Print `hidden_grad` inside `teach`. Every entry is zero despite the nonzero output error.

### Remove the bridge and test the original question

Restore the fitted bridge. After Build 4, try these two review tickets. The first needs two teams and the second needs more details. Read only the trained student representation.

```python
probe = np.array([[1., 1.], [0., 0.]])
needs_both = (probe @ encoder).sum(axis=1) > 1
assert needs_both.tolist() == [True, False]
```

This is a check that a known distinction survived in the expected coordinates. The raw inputs already contained it, so passing cannot establish an accuracy improvement. Try the zero bridge again and watch the assertion fail. In a real experiment compare held-out task outcomes against a student trained without hints.

### Take it further

1. Test one gradient by [nudging](/ai/neural-networks/backpropagation/) the first weight of W. Use a single ticket (1, 0) and the exact B. Expect −2.
2. Swap both student coordinates. Can you still match every target? What if you are allowed to compare only the relationships between examples?

<details class="check" markdown="1">
<summary>Hint</summary>

Undo a column swap by swapping rows of the next matrix. A dot product between two rows is unchanged if you reorder the entries of both rows identically.

</details>

<details class="check" markdown="1">
<summary>Two tests to keep</summary>

Replace Build 4 with these checks. The table of all row-to-row dot products is a **Gram matrix**. Two networks of different widths can both produce a batch-by-batch table. Matching that table is a way of transferring relationships when a coordinate-wise match makes little sense.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    b = np.array([[1., 0., 1.], [0., 1., 1.]])
    def loss(w: float) -> float:
        return float(np.sum((np.array([w, 0.]) @ b - b[0])**2) / 2)
    slope = (loss(1e-5) - loss(-1e-5)) / 2e-5
    assert np.isclose(slope, -2)
    h = np.array([[1., 0.], [2., 1.], [0., -1.]])
    swapped = h[:, ::-1]
    assert np.allclose(swapped @ b[::-1], h @ b)
    assert np.allclose(swapped @ swapped.T, h @ h.T)
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
calibrate a map from two coordinates to three
freeze it and start a new encoder
send output errors back through the map
test on unseen combinations of features
fit again with one feature missing
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def fit(x: np.ndarray, target: np.ndarray, steps: int) -> np.ndarray:
    w = np.zeros((x.shape[1], target.shape[1]))
    for _ in range(steps):
        error = x @ w - target
        w -= 0.2 * (x.T @ error) / len(x)
    return w


def teach(x: np.ndarray, target: np.ndarray, bridge: np.ndarray,
          steps: int) -> np.ndarray:
    encoder = np.zeros((2, 2))
    for _ in range(steps):
        predicted = (x @ encoder) @ bridge
        hidden_grad = (predicted - target) @ bridge.T
        encoder -= 0.2 * x.T @ hidden_grad / len(x)
    return encoder


def mse(x: np.ndarray, y: np.ndarray) -> float:
    return float(((x - y)**2).mean())


if __name__ == "__main__":
    x = np.array([[1., 0.], [0., 1.], [1., 1.], [1., -1.]])
    teacher = np.column_stack((x, x[:, 0] + x[:, 1]))
    bridge = fit(x, teacher, 100)
    print("bridge", bridge.round(2))
    test = np.array([[2., 1.], [-1., 2.]])
    target = np.column_stack((test, test[:, 0] + test[:, 1]))
    for k in [0, 1, 5, 100]:
        encoder = teach(x, teacher, bridge, k)
        print(k, round(mse(test @ encoder @ bridge, target), 4))
    lost = x[:, :1]
    print("one feature", round(mse(lost @ fit(lost, teacher, 100), teacher), 3))
    probe = np.array([[1., 1.], [0., 0.]])
    needs_both = (probe @ encoder).sum(axis=1) > 1
    assert needs_both.tolist() == [True, False]
```

</div>
</div>

## Training it in practice

### “The hint loss is falling but the labels got worse”

Make three runs with identical student initialisation and data. Train on labels, then labels plus output distillation, then add the hint. Compare each on held-out task outcomes with the bridge removed. Record the gradient norm of each term at the first shared layer. A sum over thousands of coordinates can swamp a mean over one label. Average over valid entries, lower the hint weight and test again. If the improvement vanishes without the extra head, the deployed student did not get it.

### “The token tables have different lengths”

In the [attention](/ai/transformers/attention/) layers of a language model every token looks at itself and at the tokens before it. One row describes how a query, the token that looks, distributes weight over the keys, the tokens it looks at. To transfer attention, first align the tokens and their masks. A layer usually has several such tables side by side, called heads. Try matching their average on the same spans. For a teacher that splits “reset” into two keys, add their attention masses before comparing with the student's one key. Define which query represents that word too. Skip padding and future tokens. Attention ignores the values being mixed, so matching attention alone does not guarantee matching outputs.

**Hint.** Hold output supervision fixed when deciding whether the extra hint helped.

<details class="check" markdown="1">
<summary>Compare two candidate training runs</summary>

Suppose 100 new labelled examples yield 86, 89 and 87 correct in the three runs above. The hint run beats labels alone but loses two correct answers against its actual baseline, output distillation. I would keep the output-only version while checking paired mistakes and repeated seeds. The numbers are illustrative.

For an alignment test, let the teacher’s last query assign 0.2 to “re”, 0.3 to “set” and 0.5 to “now”. If the student reads “reset” as one token, the target on those same visible spans is (0.5, 0.5). Compare the query after “now” in both models. A query after only “re” has no corresponding student position. Exclude it.

</details>

## Where it shows up

A teacher can supervise a narrow intermediate layer in a deep image classifier. A projection used only for training can be expensive without costing any inference time. The next question is what happens when the student encounters situations the teacher never demonstrated.

{% include paper.html id="romero-2014" %}

## Limits

A full table of pairwise similarities grows with the square of the batch size. A batch of 1,024 gives 1,048,576 entries even if the student has only two features. And blindly transferring features may copy a bad habit of the teacher, such as holding every ticket that carries an obsolete tag. The [intervention tests](/ai/abliteration/testing-an-intervention/) in Model Abliteration look for exactly that habit. Repeat them on the new model.

## Check yourself

<details class="check">
<summary>Why can a two-number student reproduce three outputs here?</summary>
<p>The third is determined by the first two. Count independent variation, then check whether the student features retain it.</p>
</details>

<details class="check">
<summary>The bridge learns quickly. How do you test whether the student changed at all?</summary>
<p>Save its parameters before training, measure their change and compare predictions with the bridge detached. A frozen student is a useful control.</p>
</details>

<details class="check">
<summary>You have only a text completion service. Which part of this exercise is available?</summary>
<p>The hidden-state targets are unavailable. Train on verified text sequences instead, or use a teacher whose activations you can access.</p>
</details>
