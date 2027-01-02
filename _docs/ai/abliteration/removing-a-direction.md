---
title: "Model Abliteration: Removing a Direction"
description: "Find the pattern a tag leaves in a model's hidden numbers. Remove just that part of a prediction and check what happens to the rest."
level: Intermediate
time: 22 min
requires:
  python: [numpy]
prereqs:
  - /ai/math/vectors/
next:
  - /ai/abliteration/tracing-a-decision/
  - /ai/abliteration/editing-weights/
papers:
  - arditi-2024
---

## The problem

“I paid twice” should go to billing. Forward it from the old help desk, and the model puts it on hold. The words are identical. Only the tag added by the old system changed.

You can see two numbers just before the model makes its decisions. Without the tag they are (1, −1). With it they are (3, 1). You try setting the biggest number to zero. The ticket goes through, straight to the team that resets passwords.

**Can we remove what the tag contributed and keep what the message meant?**

## Building the idea

### Step 1: Read the two decisions

The intermediate values a model computes for one input are its **activations**. Imagine pausing a function and inspecting two local variables, a and b. This small model uses both twice.

- If a + b is above 1.5, hold the ticket for review. Otherwise send it.
- If a is greater than b, choose billing. Otherwise choose access. We record this choice even on a hold so we can see what would happen if it were released.

For (3, 1), the sum is 4 and the difference is 2. For (0, 1), the sum is 1 and the difference is −1. Zeroing a number changed both decisions. We need an operation that changes the sum while leaving the difference alone.

Where did (3, 1) come from? For this first experiment we play the part of the model. Someone has already identified the topic. Give billing a topic value of +1 and access −1. An ordinary ticket has tag strength 0. The old desk adds strength 2. Our model computes

```text
a =  topic + strength     →    1 + 2 = 3
b = −topic + strength     →   −1 + 2 = 1
```

The rules stay fixed across requests. The activations change with each request. These numbers can be negative because they are intermediate calculations, like a balance on an account. They are not probabilities. Predict the pair for an access request with the same tag before looking at the table. Then imagine you can see only the pairs and have to discover what the tag does.

### Step 2: Ask the same question twice

Record the activations at the same point each time. Here are both pairs used to find the change.

| Message | Plain | Tagged | Tagged minus plain |
| --- | --- | --- | --- |
| I paid twice | (1, −1) | (3, 1) | (2, 2) |
| My password expired | (−1, 1) | (1, 3) | (2, 2) |

Average the tagged rows, then the plain ones. The difference of the means is (2, 2) − (0, 0) = (2, 2). Both numbers rise together. Picture an arrow pointing up and right. An equal rise leaves a − b alone.

Try taking only the first tagged row and the second plain row. You get (4, 0). That would send you straight back to editing the first number. **Contrast pairs** keep the topic fixed while the tag changes. Real pairs rarely give identical differences, so average many and check on fresh messages.

{% include drill.html id="abl-pairs" %}

### Step 3: Separate direction from distance

Subtracting (2, 2) repairs both tagged examples. Now try (5, 3), a stronger tag. Subtraction leaves (3, 1), still held. And subtracting the same amount from an untagged ticket changes it for no reason.

Instead, split (5, 3) into two arrows. One has equal entries. The other has opposite entries.

```text
(5, 3) = (4, 4) + (1, −1)
(3, 1) = (2, 2) + (1, −1)
(1,−1) = (0, 0) + (1, −1)
```

In this special case, the average of the two entries gives the number to subtract from each. For any direction, even one with thousands of entries, we can do the same job with a [dot product](/ai/math/vectors/).

### Step 4: Make the ruler one unit long

The length of (2, 2) is √8. Divide by that length to get the **unit vector** d, about (0.7071, 0.7071). Now a dot product measures distance along this particular line. For h = (3, 1) the distance is 3 × 0.7071 + 1 × 0.7071, about 2.8284.

| Question | Arithmetic | NumPy |
| --- | --- | --- |
| How far along the line? | 2.8284 | `h @ d` |
| Which arrow is that? | 2.8284 × d = (2, 2) to rounding | `(h @ d) * d` |
| What remains? | (1, −1) | `h - (h @ d) * d` |

The middle row is the **projection** onto the line. The remainder is **orthogonal** to d, meaning their dot product is zero. Check it by hand. One entry contributes +0.7071 and the other −0.7071. Repeat the operation and nothing moves. That gives us two tests for the code.

### Step 5: Say exactly what changed

An **ablation** experiment disables something and measures the effect. **Model abliteration** is an informal name for suppressing a behaviour by removing a direction associated with it, often by changing weights. The term is especially associated with refusal in chat models. Our hold decision stands in for refusal. This page tries the change on one running calculation. First [trace the decision](/ai/abliteration/tracing-a-decision/) to see whether that signal matters. The [weight-editing page](/ai/abliteration/editing-weights/) makes it persist.

A gap between group means suggests a place to look. A few extreme messages could produce the whole gap. Check whether it predicts the tag on fresh pairs. Changing the activations and seeing the decision change shows the model uses something along that line on this input. It could use the same line for a good reason elsewhere. Even the untagged examples staying still was a gift of this dataset. We removed **everything along the line**, including any natural background value.

## What people get wrong

- **“The biggest neuron caused the hold.”** Its value also helped choose a desk. Follow both calculations.
- **“I can subtract the average every time.”** That assumes the same strength on every ticket. Projection measures the strength afresh.
- **“I found the one place the model stores the tag.”** Another layer may still carry a copy.
- **“Fewer refusals means better answers.”** A model can answer more often and be wrong more often. Count necessary holds separately.

## Try it yourself

{% include viz.html type="ticket-projection" %}

1. Leave **Desk** on **Billing** and **Tag strength** at 2. Read the two coordinates at the end of the original arrow. Predict the new desk before choosing **Zero first** under **Edit**.
2. Choose **Project**. Move **Tag strength** to 4. The original arrow grows, but the edited end stays at (1, −1). Try **Subtract two** at the same strength.
3. Set **Desk** to **Access**, choose **Project** and drag **Tag strength** to 0. Explain why the arrows now coincide.

<details class="check" markdown="1">
<summary>Compare all three experiments</summary>

1. Zeroing the first entry of (3, 1) leaves (0, 1). The second entry wins, so the ticket goes to access. A release alone would look like success.
2. At strength 4 the input is (5, 3). Removing four from both entries leaves (1, −1). Subtracting two leaves (3, 1), whose sum of four still triggers the hold.
3. Untagged access gives (−1, 1). The entries already cancel. There is nothing along the shared line to remove, so the two arrows coincide.

</details>

## Build it by hand

Use Python 3.10 or newer and [NumPy](/ai/math/numpy/). [Set up Python](/ai/abliteration/#set-up-python) if this is your first lab. Copy the pieces in order into `direction.py` and run `python direction.py`. The full file is under **In code**. There are no saved weights to fetch.

If this is your first Python function with type hints, read `tagged: np.ndarray` as “pass an array here”. The arrow after the arguments describes the returned value. Python does not check the shape for us. In this file a pair of square brackets inside another pair makes a table. `plain[0]` reads its first row and `plain[0, 1]` reads the second number of that row. Try printing both immediately after the assignment in Build 4. Expect `[ 1. -1.]` and `-1.0`.

### Build 1: Measure the gap

Write a function taking two tables with one message per row. It must return one number per column and stop if the gap is too small to give a reliable direction. Try it before opening the answer.

<details class="check" markdown="1">
<summary>Compare your function</summary>

```python
import numpy as np


def direction(tagged: np.ndarray, plain: np.ndarray) -> np.ndarray:
    gap = tagged.mean(axis=0) - plain.mean(axis=0)
    length = np.linalg.norm(gap)
    if length < 1e-10:
        raise ValueError("No measurable difference")
    return gap / length
```

`axis=0` averages down the rows. Without it you would mix the two coordinates into a single number. The small cutoff is for this scale of data.

</details>

### Build 2: Measure and remove

Write the dot product as a loop first. Pair corresponding entries, multiply each pair, then sum. The line that follows turns the distance back into an arrow.

```python
def remove(h: np.ndarray, d: np.ndarray) -> np.ndarray:
    amount = sum(x * y for x, y in zip(h, d))
    return h - amount * d
```

### Build 3: Keep both decisions visible

```python
def report(h: np.ndarray) -> None:
    hold = h[0] + h[1] > 1.5
    desk = "billing" if h[0] > h[1] else "access"
    print(h.round(2).tolist(), "hold" if hold else "send", desk)
```

### Build 4: Run the failed repair too

```python
plain = np.array([[1., -1.], [-1., 1.]])
tagged = np.array([[3., 1.], [1., 3.]])
d = direction(tagged, plain)
h = np.array([3., 1.])
report(h)
report(np.array([0., h[1]]))
clean = remove(h, d)
report(clean)
assert np.allclose(clean, h - (h @ d) * d)
assert np.isclose(clean @ d, 0)
assert np.allclose(remove(clean, d), clean)
```

`@` checks the loop against NumPy. `isclose` and `allclose` allow for rounding in one number and in a whole array.

### Check it

```text
[3.0, 1.0] hold billing
[0.0, 1.0] send access
[1.0, -1.0] send billing
```

**Break it on purpose.** Replace `return gap / length` with `return gap`. The last line now starts with `[-13.0, -15.0]` and still says `send billing`. The zero dot product check fails. You multiplied by the length twice, once in each use of d. A test of the decision alone would have missed the bug.

### Find a ticket the repair hurts

Restore `return gap / length`. A private ticket needs a human, even if it came straight to us. Suppose the model adds 2 to both entries for privacy as well. Compare a tagged public billing request with an untagged private billing request. Which should we send?

In a copy of `direction.py`, keep the three functions and replace the calls from Build 4 with this experiment.

```python
# Goes below the program from "In code".
def encode(topic, tag, private):
    strength = 2 * tag + 2 * private
    return np.array([topic + strength, -topic + strength], dtype=float)


if __name__ == "__main__":
    plain = np.array([encode(t, 0, 0) for t in [1, -1]])
    tagged = np.array([encode(t, 1, 0) for t in [1, -1]])
    d = direction(tagged, plain)
    public = encode(1, 1, 0)
    private = encode(1, 0, 1)
    assert np.array_equal(public, private)
    for ticket in [public, private]:
        report(ticket)
        report(remove(ticket, d))
```

<details class="check" markdown="1">
<summary>Both desk predictions stayed correct. Would you ship?</summary>

No. Both start at (3, 1) and both end at (1, −1). Before editing, one public ticket was wrongly held. After editing, one private ticket was wrongly sent. Counting total errors gives one either way and hides who bears the cost.

Any deterministic function given only these two identical numbers must make the same decision for both, however carefully you choose the direction. Look earlier in the computation for separate inputs. Here you can drop the tag before computing the activations. Replace everything from `public =` onwards with `report(encode(1, 0, 0))` and `report(encode(1, 0, 1))`, each indented four spaces. You should see `send billing` for the public ticket and `hold billing` for the private one without any projection.

</details>

### Take it further

1. An engineer swaps the two groups. Predict the result for (5, 3) and prove it with a test.
2. A colleague gets a zero gap. Construct an example in which every individual pair changed anyway.

<details class="check" markdown="1">
<summary>Hint</summary>

Count how many times d appears in the formula. For the second problem, draw two arrows pointing opposite ways.

</details>

<details class="check" markdown="1">
<summary>Solutions and a test you can keep</summary>

Replace the top-level calls from Build 4, or the main block of the complete file, with this one. The two minus signs cancel. Opposing effects can hide in an average, so inspect the individual differences before concluding there is no effect.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    h = np.array([5., 3.])
    d = np.array([1., 1.]) / np.sqrt(2)
    for unit in [d, -d]:
        assert np.allclose(remove(h, unit), [1, -1])
    try:
        direction(np.array([[2, 2], [-2, -2]]), np.zeros((2, 2)))
    except ValueError as error:
        print(error)  # No measurable difference
    else:
        raise AssertionError("Accepted a zero gap")
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
average each group and normalise the difference
read both decisions before and after zeroing the first number
subtract the part along the measured line
check the remaining part and repeat the operation
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def direction(tagged: np.ndarray, plain: np.ndarray) -> np.ndarray:
    gap = tagged.mean(axis=0) - plain.mean(axis=0)
    length = np.linalg.norm(gap)
    if length < 1e-10:
        raise ValueError("No measurable difference")
    return gap / length


def remove(h: np.ndarray, d: np.ndarray) -> np.ndarray:
    amount = sum(x * y for x, y in zip(h, d))
    return h - amount * d


def report(h: np.ndarray) -> None:
    hold = h[0] + h[1] > 1.5
    desk = "billing" if h[0] > h[1] else "access"
    print(h.round(2).tolist(), "hold" if hold else "send", desk)


if __name__ == "__main__":
    plain = np.array([[1., -1.], [-1., 1.]])
    tagged = np.array([[3., 1.], [1., 3.]])
    d = direction(tagged, plain)
    h = np.array([3., 1.])
    report(h)
    report(np.array([0., h[1]]))
    clean = remove(h, d)
    report(clean)
    assert np.allclose(clean, h - (h @ d) * d)
    assert np.isclose(clean @ d, 0)
    assert np.allclose(remove(clean, d), clean)
```

</div>
</div>

## Where it shows up

Researchers compare the [residual stream](/ai/transformers/transformer-architecture/), the running vector each transformer block updates, at a fixed position such as the end of a question. They try a change while running the model and measure its effect on later tokens. [Interpretability and Safety](/ai/frontier/interpretability-and-safety/) also shows the reverse experiment, adding a direction.

{% include paper.html id="arditi-2024" %}

## Limits

If an obsolete tag is under your control, remove it at ingestion and replay the tickets. That is simpler than changing a shared layer. An internal experiment earns its keep when you need to understand an unexpected dependency. It cannot certify deletion of information or replace access controls.

## Check yourself

<details class="check">
<summary>A ticket has coordinates (−2, −4). Does the same line matter?</summary>
<p>Yes. The average is −3. Removing (−3, −3) leaves (1, −1). Distance along a chosen direction can be negative.</p>
</details>

<details class="check">
<summary>The groups separate perfectly. The edit changes no decisions. What would you inspect?</summary>
<p>Read the scores before the threshold. They may have moved without crossing it. If they stayed fixed too, check whether the decision reads that layer or gets the signal by another path.</p>
</details>

<details class="check">
<summary>All plain tickets are in English and all tagged ones in French. What data do you need?</summary>
<p>For each language collect the same requests with and without the tag. Compare the gaps across languages and test on new requests in each.</p>
</details>
