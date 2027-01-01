---
title: "Training and Testing a Smaller Student"
description: "Distil a search through old tickets into six weights. Compare three ways to train, put the teacher on trial, then transfer the loss to next-token prediction."
level: Advanced
time: 35 min
requires:
  python: [numpy]
prereqs:
  - /ai/distillation/soft-targets/
  - /ai/math/gradient-of-a-layer/
  - /ai/ml/evaluating-models/
next:
  - /ai/distillation/learning-from-hidden-states/
  - /ai/distillation/release-workshop/
  - /ai/frontier/efficient-inference/
papers:
  - kim-rush-2016
---

## The problem

The support desk routes tickets by comparing each one to an archive of resolved cases. Doubling the archive doubles the work of a full scan. You want to replace that scan with three multiplications and three additions per ticket.

A new router gets all six training tickets right. On twenty fresh tickets it makes three mistakes, two of them near the same boundary. **Can the archive teach it where that boundary should be, and how will we know when to ignore the archive?**

## Building the idea

### Step 1: Build a world where we know the truth

Compress a ticket to a single number x. Negative values mean more evidence for billing, positive for access. Think of a score from a text classifier earlier in the service. For this experiment we invent the numbers and keep the answer key separate.

| Score | Correct destination | Class number |
| --- | --- | --- |
| Below −2 | Billing | 0 |
| From −2 up to but excluding 2 | Review | 1 |
| At least 2 | Access | 2 |

If production had this exact rule, ship two comparisons. Here it gives us an independent judge. Neither model gets the cutoffs. All the student sees directly is −5, −4, −1, 0, 1 and 5 with their labels. **Where would you put the right boundary?** Anywhere above 1 and up to 5 fits those six perfectly.

### Step 2: Ask the archive how close the alternatives are

Our teacher remembers three examples per destination. Given a query, each casts a vote. An exact match gets 1, a neighbour one unit away gets exp(−1/2) ≈ 0.607 and a neighbour two units away gets exp(−4/2) ≈ 0.135. This is a **Gaussian kernel**, a smooth way to let influence fall with distance.

Work the query x = 1 on paper. Each vote is exp(−(x − example)² / 2).

| Class | Examples | Sum of votes | Log of sum |
| --- | --- | --- | --- |
| Billing | −5, −4, −3 | 0.00034 | −7.989 |
| Review | −1, 0, 1 | 1.742 | 0.555 |
| Access | 3, 4, 5 | 0.147 | −1.919 |

Why take logs? Softmax exponentiates logits. At T = 1 taking logs first gives us the original votes divided by their total. At T = 2 we get shares (0.011, 0.767, 0.223), to rounding. The label says review. The archive adds that access is already quite close. For x = −1 the alternatives swap. Two identical labels now carry different lessons.

### Step 3: Give the student only six numbers

Draw three lines. Each class gets a slope and an intercept. At the ticket's x, the highest line wins. We divide x by 4 to keep input magnitudes around one for the optimiser.

```text
billing score = (x / 4) × billing slope + billing intercept
review score  = (x / 4) × review slope  + review intercept
access score  = (x / 4) × access slope  + access intercept
```

Write one input row as (x / 4, 1). The 1 multiplies the intercept. Stack the slopes and intercepts in a two-by-three table W. All six tickets together give us a six-by-two table A. Now `A @ W` evaluates all three lines on all six tickets. Only W goes into the new router, along with the feature calculation and class order.

What connects one customer's ticket to the next? Start W at zero. Change only the access slope to 1. For the training ticket at x = 1 the access score rises by 0.25. For an unseen ticket at x = 3 it rises by 0.75. At x = −4 it **falls** by 1. Try changing just the access intercept instead. Adding 1 raises all three tickets' access scores by 1. The student generalises because every request reads those same two numbers.

### Step 4: Decide how much to trust the teacher

Pick a number alpha from 0 to 1. At 0, learn entirely from the checked labels. At 1, learn entirely from the teacher. In between, take the weighted sum of two losses. Keep the label term at temperature 1, because that is how we will serve.

| Part | Loss per ticket | Slope at the raw student scores |
| --- | --- | --- |
| Label | Cross-entropy against a one-hot row y | p₁ − y |
| Teacher | T² × KL(q at T \|\| p at T) | T × (p at T − q at T) |
| Combined | (1 − alpha) × label loss + alpha × teacher loss | Same weighted sum of the two slopes |

Check one row. At x = 1, the student starts uniform. The label slope is (0.333, −0.667, 0.333). The [soft slope](/ai/distillation/soft-targets/) at T = 2 is (0.645, −0.867, 0.222). At alpha = 0.5 the combined slope is (0.489, −0.767, 0.277). This time the difference between the two losing classes will change how we treat *other* tickets too.

{% include drill.html id="dist-trust" %}

### Step 5: Work back to a weight

Take the billing score at x = 1. Raising its line's slope by one raises that score by 1/4. Raising the intercept by one raises it by one. So that ticket contributes 0.489 / 4 to the gradient of the billing slope and 0.489 to the gradient of the intercept.

| Forward line | Backward line |
| --- | --- |
| Make the two features | No learned weights here |
| Multiply features by weights | For weight i, j multiply feature i by score gradient j |
| Average the six losses | Add those contributions and divide by six |

For a single weight, the long version is `sum(a[k, i] * grad[k, j] for k in range(6)) / 6`. Each is a dot product between columns. [Transpose the first table](/ai/math/gradient-of-a-layer/) to make its columns into rows and all six answers fit in `a.T @ grad / 6`. The shape is two by three, exactly the shape of W.

### Step 6: Change one thing at a time

Train three copies from the same zero weights. Give them the same rows, step size and 400 updates. Freeze the teacher by computing its predictions once. Save the 20 quarter-offset scores for evaluation. The training scores are whole numbers, so the two sets never share a query.

The label student misses −2.25, 2.25 and 2.75. Half teacher weight removes two errors. Full teacher weight removes all three. That is evidence about this particular archive. Now imagine the archive's access examples all came from much more obvious requests. Would you still trust the student that agreed most?

## What people get wrong

- **“The training accuracy proves it worked.”** All three versions fit the six labels perfectly. Their boundaries fall in different places.
- **“Use whichever student agrees most.”** Agreement measures imitation. Use a separate answer key to measure correctness.
- **“Give the label and teacher the same temperature.”** That changes the label objective. The soft comparison has two softened sides. The ordinary label loss uses the serving distribution.
- **“Fewer weights proves it is faster.”** Count the actual calls, preprocessing, memory traffic and batching overhead. Measure the service you intend to ship.

## Try it yourself

{% include viz.html type="ticket-student" %}

1. Leave **Archive** on **Original**. Move **Teacher weight** from 0 to 0.5 to 1. Read the columns at 2.25 and 2.75. Which moves last?
2. Keep the weight at 1. Change **Updates** from 400 to 40. Does the student have enough time to move the boundary?
3. Restore 400. Choose **Shifted** and set **Teacher weight** to 0.5. Compare the agreement count with the correct count. Try 0 as well.

**Hint.** Record the two predictions at each setting before counting correct answers. Separate the effects of training time and teacher quality.

<details class="check" markdown="1">
<summary>Trace the boundary and check the two scoreboards</summary>

1. With the original archive and 400 updates the two answers at 2.25 and 2.75 are review/review, review/access and access/access. The 2.25 prediction moves last because it sits nearer the true boundary.
2. With teacher weight 1 and only 40 updates, 2.25 still goes to review. The student gets 19 of 20. Running longer matters even with the very same examples and teacher.
3. With the shifted archive and 400 updates, weight 0.5 gives 20 agreements but only 18 correct. Weight 0 gives 19 agreements and 17 correct. The mixed student helps on this grid while copying both teacher errors. Save the actual inputs, since the aggregate counts alone cannot tell you that.

For the command-line version change `range(400)` to `range(40)` in Build 3 for the second trial only. Restore it before changing the archive. The program prints mistakes, so subtract their count from twenty to compare with the correct count.

</details>

## Build it by hand

Create `student.py`, append these pieces in order and run `python student.py`. You need [NumPy](/ai/math/numpy/). We keep the archive small enough to inspect every vote.

### Build 1: Ask the teacher once per row

```python
import numpy as np


def softmax(z: np.ndarray, t: float = 1.) -> np.ndarray:
    e = np.exp((z - z.max(axis=1, keepdims=True)) / t)
    return e / e.sum(axis=1, keepdims=True)


def teacher(x: np.ndarray) -> np.ndarray:
    archive = np.array([-5, -4, -3, -1, 0, 1, 3, 4, 5])
    scores = -0.5 * (x[:, None] - archive)**2
    return np.logaddexp.reduce(scores.reshape(-1, 3, 3), axis=2)
```

`x[:, None]` turns a list into a column. Subtracting the archive row gives a table of distances, one row per query. Reshape nine log votes into three groups of three. The operation `np.logaddexp.reduce` computes the log of the sum of exponentials within each group. It keeps the calculation on a log scale. Try x = 100. Exponentiating the nine log votes directly would round them all to zero. The log of zero would then give three negative infinities and break softmax.

The reshape relies on the archive being sorted by class with equal counts. In real data, group by the recorded class. Larger groups get more votes unless you explicitly reweight them.

Check your work before training. Run this temporary check and then remove the check block. It should print the rounded probabilities for x = 1.

```python
# Try what you have so far.
print(softmax(teacher(np.array([1.])), 2).round(3))  # [[0.011 0.767 0.223]]
```

### Build 2: Encode the intercept

For x = 1 you need a row containing 0.25 and 1. Put the scaled scores in the first column and a column of ones next to them.

```python
def features(x: np.ndarray) -> np.ndarray:
    return np.column_stack((x / 4, np.ones(len(x))))
```

### Build 3: Train from the two signals

Write the loop from the slope table before opening the answer. For six tickets, both slopes must have shape (6, 3) and the update must have shape (2, 3).

<details class="check" markdown="1">
<summary>Compare the two temperatures and the direction of the update</summary>

```python
def train(x: np.ndarray, y: np.ndarray, alpha: float,
          t: float = 2.) -> np.ndarray:
    a = features(x)
    w = np.zeros((2, 3))
    q = softmax(teacher(x), t) if alpha else None
    labels = np.eye(3)[y]
    for _ in range(400):
        z = a @ w
        grad = softmax(z) - labels
        if q is not None:
            soft = t * (softmax(z, t) - q)
            grad = (1 - alpha) * grad + alpha * soft
        w -= 0.5 * (a.T @ grad) / len(x)
    return w
```

`np.eye(3)[y]` picks a row like (0, 1, 0) for each label. The optimiser uses a step size of 0.5. The teacher targets q stay outside the loop. Only the student's predictions depend on W.

</details>

### Build 4: Report the actual mistakes

```python
x = np.array([-5., -4., -1., 0., 1., 5.])
y = np.array([0, 0, 1, 1, 1, 2])
test = np.arange(-4.75, 5., 0.5)
truth = np.digitize(test, [-2, 2])
guide = teacher(test).argmax(axis=1)
print("teacher errors", sum(guide != truth))
for alpha in [0., 0.5, 1.]:
    w = train(x, y, alpha)
    pred = (features(test) @ w).argmax(axis=1)
    print(alpha, "errors", test[pred != truth].tolist(),
          "agreement", sum(pred == guide))
```

`digitize` counts how many cutoffs a score reaches. `argmax(axis=1)` picks the winning column for each row. Print the missed inputs so a boundary problem does not disappear into an average.

### Check it

```text
teacher errors 0
0.0 errors [-2.25, 2.25, 2.75] agreement 17
0.5 errors [2.25] agreement 19
1.0 errors [] agreement 20
```

**Break it on purpose.** Change the access archive from `3, 4, 5` to `5, 6, 7`. The teacher now makes two mistakes. At alpha 0.5 the student agrees 20 times and misses 2.25 and 2.75. Leave that shift in place and change the final training score from 5 to 3, still a checked access case. The label student now makes one mistake, the mixed student two, and the pure imitator three. More imitation can hurt even on data with the same correct rule.

### Find the rule the student actually learned

Restore the original archive and training examples. Why does the mixed student still miss 2.25 but get 2.75 right? Look at the review and access lines from Step 3. At their crossing the two scores are equal. The access line must make up the gap between the intercepts. Divide that gap by the difference in slopes to get the crossing in units of x / 4. Multiply by four to recover x.

Keep the functions in a copy of the program. Replace the calls from Build 4 with this diagnostic. Read `w[0]` as the three slopes and `w[1]` as the three intercepts. Column 1 means review and column 2 means access.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    x = np.array([-5., -4., -1., 0., 1., 5.])
    y = np.array([0, 0, 1, 1, 1, 2])
    queries = np.array([2.25, 2.75])
    for alpha in [0., 0.5, 1.]:
        w = train(x, y, alpha)
        slope, intercept = w
        gain = slope[2] - slope[1]
        assert gain > 0  # Access catches up as x increases in this example.
        cross = 4 * (intercept[1] - intercept[2]) / gain
        scores = features(np.array([cross])) @ w
        assert np.isclose(scores[0, 1], scores[0, 2])
        assert scores[0, 0] < scores[0, 1]
        print(alpha, round(float(cross), 3),
              (features(queries) @ w).argmax(axis=1).tolist())
```

<details class="check" markdown="1">
<summary>Why check the billing score too?</summary>

Two lines can cross underneath a third. The winner would then stay billing. Here billing is below both, so the crossing really does switch the winning class.

| Teacher weight | Review gives way to access near | At 2.25 | At 2.75 |
| ---: | ---: | --- | --- |
| 0 | 3.024 | Review | Review |
| 0.5 | 2.316 | Review | Access |
| 1 | 2.077 | Access | Access |

All three cutoffs fit the six labels. The teacher moved the right boundary closer to 2. Did the perfect score on twenty tickets prove we recovered the exact rule? Predict the answer at 2.04, then add it to `queries`. Even the last student says review where the independent rule requires access. Keep this example as a regression test. If you tune the student to fix it, reserve fresh inputs for the final estimate.

</details>

### Take it further

1. Restore the original data. Independently check one update by writing the two loops over weights. Verify every entry against the matrix formula.
2. Choose T from 1, 2 and 4 and alpha from 0, 0.5 and 1 on a separate grid starting at −4.875 with spacing 0.5. Break ties by smaller T, then smaller alpha. How many cases does your choice miss on the original grid?

<details class="check" markdown="1">
<summary>Hints</summary>

For the first task use the combined gradient at zero weights. For the second minimise a tuple containing validation errors, T and alpha. The test grid has already appeared on the page. Treat this as a rehearsal of the procedure, never as fresh evidence.

</details>

<details class="check" markdown="1">
<summary>Solutions and a reusable validation loop</summary>

Replace Build 4 or the main block in the full program.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    x = np.array([-5., -4., -1., 0., 1., 5.])
    y = np.array([0, 0, 1, 1, 1, 2])
    a = features(x)
    g = 0.5 * (1/3 - np.eye(3)[y]) + (1/3 - softmax(teacher(x), 2))
    slow = np.zeros((2, 3))
    for i in range(2):
        for j in range(3):
            slow[i, j] = sum(a[k, i] * g[k, j] for k in range(6)) / 6
    assert np.allclose(slow, a.T @ g / 6)

    def errors(start: float, t: int, alpha: float) -> int:
        v = np.arange(start, 5., 0.5)
        pred = (features(v) @ train(x, y, alpha, t)).argmax(axis=1)
        return int(sum(pred != np.digitize(v, [-2, 2])))

    best = min((errors(-4.875, t, a), t, a)
               for t in [1, 2, 4] for a in [0., 0.5, 1.])
    print(best, errors(-4.75, *best[1:]))  # (0, 2, 1.0) 0
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
cache soft teacher targets for six training tickets
for each mixture of labels and teacher targets
    start six weights at zero
    repeat 400 times
        mix the score gradients and average the weight gradients
        move downhill
    compare with the answer key and separately with the teacher
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def softmax(z: np.ndarray, t: float = 1.) -> np.ndarray:
    e = np.exp((z - z.max(axis=1, keepdims=True)) / t)
    return e / e.sum(axis=1, keepdims=True)


def teacher(x: np.ndarray) -> np.ndarray:
    archive = np.array([-5, -4, -3, -1, 0, 1, 3, 4, 5])
    scores = -0.5 * (x[:, None] - archive)**2
    return np.logaddexp.reduce(scores.reshape(-1, 3, 3), axis=2)


def features(x: np.ndarray) -> np.ndarray:
    return np.column_stack((x / 4, np.ones(len(x))))


def train(x: np.ndarray, y: np.ndarray, alpha: float,
          t: float = 2.) -> np.ndarray:
    a = features(x)
    w = np.zeros((2, 3))
    q = softmax(teacher(x), t) if alpha else None
    labels = np.eye(3)[y]
    for _ in range(400):
        z = a @ w
        grad = softmax(z) - labels
        if q is not None:
            soft = t * (softmax(z, t) - q)
            grad = (1 - alpha) * grad + alpha * soft
        w -= 0.5 * (a.T @ grad) / len(x)
    return w


if __name__ == "__main__":
    x = np.array([-5., -4., -1., 0., 1., 5.])
    y = np.array([0, 0, 1, 1, 1, 2])
    test = np.arange(-4.75, 5., 0.5)
    truth = np.digitize(test, [-2, 2])
    guide = teacher(test).argmax(axis=1)
    print("teacher errors", sum(guide != truth))
    for alpha in [0., 0.5, 1.]:
        w = train(x, y, alpha)
        pred = (features(test) @ w).argmax(axis=1)
        print(alpha, "errors", test[pred != truth].tolist(),
              "agreement", sum(pred == guide))
```

</div>
</div>

## Training it in practice

### “The loss went down and the replies got worse”

In a [language model](/ai/transformers/language-models/) there is one contest like our three-way contest at every token, a word or a piece of a word. On the input `ask billing end`, the score at `ask` predicts `billing` and the score at `billing` predicts `end`. Comparing scores to the token at the *same* position rewards copying. Shift the labels once. Then mark which predictions belong to the answer. Use the same positions for both losses and divide by the number of included tokens.

Try a small test before training. Suppose two sequences, padded with filler to the same length, give these already shifted token losses. Predict the average over answers, then check your code.

```python
import numpy as np


if __name__ == "__main__":
    losses = np.array([[7., 1., 3.], [6., 2., 9.]])
    answer = np.array([[False, True, True], [False, True, False]])
    print(losses[answer].mean())  # 2.0
    losses[~answer] = 1000
    assert losses[answer].mean() == 2
```

The first column is prompt text. The last entry is padding. If changing them moves the reported loss, fix the mask. An all-false batch has no targets. Skip it explicitly. Check [the capstone chat data](/ai/capstone/chat/) for how to build these arrays from turns.

### “We cannot store the targets”

At 128,000 vocabulary entries and two bytes per score, one million positions cost 256 GB just for logits. Run a frozen teacher in batches, or cache predictions with the teacher version, tokenizer and prompt template. Key each row by an example ID and a digest of the exact token sequence. Shuffle the input rows, reload the cache by key and compare a batch against fresh teacher predictions. A positional join can teach every ticket the next ticket’s answer. Keeping only the largest scores loses mass. Renormalising those entries teaches a different distribution. Measure that approximation on a small full-score batch before relying on it.

**Hint.** Try reversing the request order while leaving the saved rows untouched.

<details class="check" markdown="1">
<summary>A minimal cache replay that catches a bad join</summary>

Use this in place of Build 4. Each row has an example ID and one value. The ID is sufficient here only because the inputs never change. Real keys also need the model and preprocessing versions.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    rows = [("a", -1.), ("b", 1.)]
    cache = {key: teacher(np.array([value]))[0] for key, value in rows}
    order = rows[::-1]
    fresh = teacher(np.array([value for _, value in order]))
    keyed = np.stack([cache[key] for key, _ in order])
    assert np.allclose(keyed, fresh)
    assert not np.allclose(np.stack(list(cache.values())), fresh)
```

Both tickets have review as their winner. Checking only the winner would let a reversed cache pass. The runner-up changes, so comparing every score catches it.

</details>

### “The token numbers do not line up”

Token-level KL compares distributions on the same outcomes given the same prefix. Check token-to-ID mappings, special tokens and formatting, even when vocabulary sizes match. With incompatible tokenizers or a text-only teacher, use **sequence-level distillation**. Ask the teacher for complete replies, filter them against a task judge, then train on those replies using the student's own tokenizer. A single reply hides alternative answers. Check diversity, rare cases and mistakes that compound when the student generates its own prefixes.

## Where it shows up

Translation is a good example. Several translations can be equally good. A student can learn from the one a stronger system chose for each sentence. In a support service, check the generated destination against the resolved case before using it. Keep customer data inside approved systems and check that you have permission to train on the outputs.

{% include paper.html id="kim-rush-2016" %}

## Limits

Three straight lines cannot put the same class at both extremes with a different winner in the middle. If billing beats review at both ends, their linear difference is positive everywhere between them. No temperature fixes that. Add a curved feature, try a network or keep the teacher. Compare each against a label-only student of the same size.

## Check yourself

<details class="check">
<summary>Why save failed inputs when two students both get 19 out of 20?</summary>
<p>One may miss a private request and the other a routine one. Look at paired disagreements and the cost of each error. A small sample can hide whole groups.</p>
</details>

<details class="check">
<summary>The archive changes every day. How soon does a deployed student benefit?</summary>
<p>Only when you refresh its training signal and deploy updated weights. A live search may be worth the cost if freshness dominates.</p>
</details>

<details class="check">
<summary>All soft targets add up to one across the batch, yet some tickets have no mass. Where do you look?</summary>
<p>Check the normalisation axis. Each ticket needs its own denominator over classes. Test that every row sums to one and that adding a second query leaves the first result unchanged.</p>
</details>
