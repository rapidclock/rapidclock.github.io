---
title: "Tracing a Decision Through a Model"
description: "Swap the internal values of two runs to find where a tag changes a decision. Learn why the strongest signal can have no effect, and how a backup path can hide one."
level: Intermediate
time: 25 min
requires:
  python: [numpy]
prereqs:
  - /ai/abliteration/removing-a-direction/
next:
  - /ai/abliteration/testing-a-probe/
  - /ai/abliteration/editing-weights/
papers:
  - zhang-nanda-2023
---

## The problem

The support desk has added a diagnostic field. Run “I paid twice” with the old channel tag and without it. The new field jumps from 0 to 8. The two numbers we studied [last time](/ai/abliteration/removing-a-direction/) each move by only 2.

A colleague puts a breakpoint on the biggest jump and resets the 8 to zero. The ticket stays on hold. Was the experiment wrong, or can something predict a decision perfectly without playing any part in it?

## Building the idea

### Step 1: Read the last line first

Freeze the model in the middle of a request. Here is everything the remaining code can see. Number the three slots from zero.

| Run | Channel copy, slot 0 | a, slot 1 | b, slot 2 |
| --- | --- | --- | --- |
| Plain | 0 | 1 | −1 |
| Tagged | 8 | 3 | 1 |
| Difference | 8 | 2 | 2 |

The last line holds a ticket when a + b exceeds 1.5. For each run record a **decision margin**, the score minus the threshold. Plain gives −1.5. Tagged gives +2.5. We have four units of movement to explain.

Why keep a number instead of just “held”? Try changing only a from 3 to 1. The margin falls to 0.5. A yes-or-no report would say that nothing happened, losing half the movement.

### Step 2: Borrow a value from the other run

Rather than guessing a useful value for a, take the value the model computed on the same ticket with no tag. Resume the tagged run with that one change. This is **activation patching**. The run supplying the replacement is the donor. The run that continues is the recipient.

| Values borrowed from plain | New row | Margin | Drop from +2.5 |
| --- | --- | --- | --- |
| Channel copy | (0, 3, 1) | +2.5 | 0 |
| a | (8, 1, 1) | +0.5 | 2 |
| a and b | (8, 1, −1) | −1.5 | 4 |

Our new field is a perfect record of the tag and the decision code never reads it. The first lesson found a candidate direction from a difference. This experiment asks which parts of a difference the rest of the computation uses. A patch can change many properties at once. Projection instead removes the component along a chosen line. Keep the two questions separate.

{% include drill.html id="trace-margin" %}

### Step 3: Test the return journey

Start from plain. Borrow just a from tagged. The new row (0, 3, −1) gives +0.5. Adding that signal alone can cause a hold here. Yet repairing a alone left the original ticket held. The same threshold explains both observations.

Ask two questions for each proposed cause. If I restore the ordinary value, does the effect disappear? If I introduce the changed value into the ordinary run, does the effect appear? A component can be sufficient in one context and unnecessary in another.

### Step 4: Let the service read its backup

A new release uses the larger of a + b and half the channel copy. For tagged, both routes give 4. For plain, both give 0. The outside behaviour of the service looks identical on the two original runs.

Repair slots 1 and 2 together. The main route now says 0. The backup says 4 and wins. Repair the backup alone and the main route still wins. Either test in isolation suggests a useless part. Repair all three slots together and the hold disappears.

This matters in networks with [residual connections](/ai/transformers/transformer-architecture/). Information can pass a block on the skip path. Two repairs can interact, so a chart of individual effects need not add up to the total.

### Step 5: Choose a measure you can compare

For this pair the drop after repairing a alone in the first service is 2 out of 4, or 50%. To compute **fractional recovery**, divide the drop from the tagged score by the original difference between tagged and plain. Keep the sign. A result above one means the patched run went past the donor. A negative result means it moved the wrong way.

What if a new pair has margins 0.001 and 0.002? A drop of 0.01 gives 1,000% recovery. On a set of pairs, report raw changes alongside any ratio and decide how to handle tiny denominators before comparing sites. If the original difference is zero, the fraction is undefined.

## What people get wrong

- **“Patch with zero to remove the tag.”** In the plain run b was −1. Setting b to zero imports a value from neither run.
- **“The decision stayed the same, so that component does nothing.”** The margin can change without crossing the boundary. A backup can also hide the effect.
- **“Recovery tells me the fraction of the model explained.”** It describes one score, one intervention and these input pairs.
- **“A patch is a fix I can deploy.”** To borrow the right value you already had to run the desired alternative. The patch is an experiment.

## Try it yourself

{% include viz.html type="patch-paths" %}

1. Leave **Rule** on **Single**. Under **Borrow** choose **Channel** and then **a**. Check which row changes the score without changing the decision.
2. Choose **a and b**. Predict the new result before switching **Rule** to **Backup**.
3. Keep the backup. Switch **Borrow** between **Channel** and **All**. Compare the return journey with the repair. Explain how a single field can introduce a hold but fail to remove it.

<details class="check" markdown="1">
<summary>Check the two journeys</summary>

With the single rule, borrowing the channel leaves the tagged margin at +2.5. Borrowing a lowers it to +0.5, still a hold. Borrowing both a and b lowers it to −1.5. Turning the backup on brings the last result back to +2.5 because slot 0 still contains 8.

With the backup on, putting the tagged channel alone into a plain ticket raises its score to 4. Taking the channel out of a tagged ticket leaves the other route at 4. Each route can keep the hold alive. Only a repair of **both** routes returns the margin to −1.5.

</details>

## Build it by hand

Create `trace.py` with [NumPy](/ai/math/numpy/). Keep the code before the breakpoint separate from the code that consumes its values. That separation lets you run the second half as often as you like without accidentally recalculating the old value.

### Build 1: Stop at the breakpoint

```python
import numpy as np


def read(tag: float, topic: float) -> np.ndarray:
    return np.array([8 * tag, 2 * tag + topic, 2 * tag - topic])
```

Topic +1 stands for billing, −1 for access. Predict the array for a tagged access ticket before running the function. Here `tag` is a switch. Setting it to 1 adds two units to a and b, just like strength 2 in the last experiment. The new first slot records the switch eight times as strongly as its input value.

Check with `print(read(1, -1))` below the function. The middle entry is 2 plus −1. The last is 2 minus −1. Expect `[8 1 3]`. Remove the print before comparing the final report.

### Build 2: Resume from any row

```python
def margin(h: np.ndarray, route: str) -> float:
    total = h[1] + h[2]
    if route == "backup":
        total = max(total, h[0] / 2)
    return float(total - 1.5)
```

The threshold is subtracted last in both versions. Positive means hold. The backup can only increase the score or leave it alone.

### Build 3: Change selected slots

Write a function that takes two rows and a list of slot numbers. It must leave both arguments intact. For slots [1, 2] on our example, expect (8, 1, −1).

<details class="check" markdown="1">
<summary>Check the line that keeps trials independent</summary>

```python
def patch(target: np.ndarray, donor: np.ndarray, sites: list[int]) -> np.ndarray:
    result = target.copy()
    result[sites] = donor[sites]
    return result
```

The list selects the same positions in each array. A copy costs three numbers here. For a large network capture just the positions needed for the next trial.

</details>

### Build 4: Run both directions

```python
plain, tagged = read(0, 1), read(1, 1)
print("gap", tagged - plain)
for route in ["single", "backup"]:
    for sites in [[0], [1], [1, 2], [0, 1, 2]]:
        fixed = patch(tagged, plain, sites)
        induced = patch(plain, tagged, sites)
        print(route, sites, margin(fixed, route), margin(induced, route))
assert np.array_equal(tagged, read(1, 1))
```

Each printed pair gives the repaired margin followed by the margin when we put the same slots from the tagged ticket into the plain one. Run `python trace.py`.

### Check it

```text
gap [8 2 2]
single [0] 2.5 -1.5
single [1] 0.5 0.5
single [1, 2] -1.5 2.5
single [0, 1, 2] -1.5 2.5
backup [0] 2.5 2.5
backup [1] 2.5 0.5
backup [1, 2] 2.5 2.5
backup [0, 1, 2] -1.5 2.5
```

**Break it on purpose.** Change `result = target.copy()` to `result = target`. The last assertion fails. By the time you run the backup experiment the two original rows have become identical. Results now depend on the order of the tests.

### Take it further

1. Repeat with an access ticket. Predict which entries in the report change.
2. A developer patches the tagged billing ticket using an untagged access ticket. Can the measured recovery be perfect even though the desk changes?

<details class="check" markdown="1">
<summary>Hint</summary>

One readout uses the sum. The other uses the order of the two numbers.

</details>

<details class="check" markdown="1">
<summary>Solution and a negative control for future experiments</summary>

Replace Build 4 with this block. The margins all stay the same for matched access pairs because the topic cancels in the sum. A mismatched donor changes the desk despite recovering all four units.

```python
# Goes below the program from "In code".
if __name__ == "__main__":
    marked = read(1, 1)
    other = read(0, -1)
    row = patch(marked, other, [1, 2])
    print(margin(row, "single"), row[1] > row[2])  # -1.5 False
    for topic in [-1, 1]:
        original = read(1, topic)
        assert np.array_equal(patch(original, original, [1]), original)
        assert margin(original, "single") == 2.5
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
save both rows
for each decision rule and set of slots
    replace those slots in a fresh copy
    repeat with donor and recipient exchanged
    compare the two margins
check that the next trial still starts from the same row
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
import numpy as np


def read(tag: float, topic: float) -> np.ndarray:
    return np.array([8 * tag, 2 * tag + topic, 2 * tag - topic])


def margin(h: np.ndarray, route: str) -> float:
    total = h[1] + h[2]
    if route == "backup":
        total = max(total, h[0] / 2)
    return float(total - 1.5)


def patch(target: np.ndarray, donor: np.ndarray, sites: list[int]) -> np.ndarray:
    result = target.copy()
    result[sites] = donor[sites]
    return result


if __name__ == "__main__":
    plain, tagged = read(0, 1), read(1, 1)
    print("gap", tagged - plain)
    for route in ["single", "backup"]:
        for sites in [[0], [1], [1, 2], [0, 1, 2]]:
            fixed = patch(tagged, plain, sites)
            induced = patch(plain, tagged, sites)
            print(route, sites, margin(fixed, route), margin(induced, route))
    assert np.array_equal(tagged, read(1, 1))
```

</div>
</div>

## Where it shows up

In a transformer you choose a layer and a token position. Save the donor activation, rerun the recipient with the replacement and let all later layers recompute. Reusing later cached results can hide the change. The [intervention workshop](/ai/abliteration/testing-an-intervention/) does this on a trained transformer.

{% include paper.html id="zhang-nanda-2023" %}

## Limits

Replacing a few coordinates can create an internal state no normal input would produce. Try several matched donors, reverse the swap and compare with a sham swap from the same run. If the story changes with the donor, investigate what else varied. After identifying a plausible cause, test the [proposed weight edit](/ai/abliteration/editing-weights/) independently.

## Check yourself

<details class="check">
<summary>Why should replacing a row by itself matter to an experiment?</summary>
<p>It should leave scores unchanged. A difference can reveal randomness, stale state, an indexing error or a replacement left over from an earlier trial.</p>
</details>

<details class="check">
<summary>The main and backup routes individually show zero recovery. What experiment do you run next?</summary>
<p>Patch both at once, then restore one at a time. The two paths may substitute for each other.</p>
</details>

<details class="check">
<summary>Two prompts differ by a word split into three tokens. Is position 12 the same comparison?</summary>
<p>Inspect token boundaries. Match by role, such as the last token before the reply, and keep formatting fixed. Equal numeric positions can represent different words.</p>
</details>
