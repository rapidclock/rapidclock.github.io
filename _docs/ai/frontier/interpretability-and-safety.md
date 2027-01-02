---
title: "Interpretability and Safety"
description: "You can read every weight of a model and still not know why it said what it said. Find a concept inside a network as a direction, steer with it, watch a probe fool you, recover 96 hidden concepts with a sparse autoencoder, and see what all this does and does not buy for safety."
level: Advanced
time: 28 min
prereqs:
  - /ai/transformers/transformer-architecture/
  - /ai/llms/base-model-to-assistant/
next:
  - /ai/frontier/state-of-the-field/
papers:
  - ameisen-2025
  - barez-2026
  - bricken-2023
  - elhage-2022
  - greenblatt-2024
  - templeton-2024
---

## The problem

A bridge is engineered. Ask why it stands and someone can show you the calculation. A language model is *grown*. Its behaviour comes from billions of numbers set by gradient descent, and nobody wrote any of them.

So when a model refuses a harmless request, or invents a citation, or quietly special-cases a test so that it passes, there is no line of code to open. You have every weight, to full precision, and no explanation.

This did not matter much when models only wrote text for a person to read. It matters now that they take actions ([Tools and Agents](/ai/llms/tools-and-agents/)). "We tried a lot of inputs and it seemed fine" is the only assurance most systems have. **Interpretability** is the attempt to do better: to look inside and say what the model is representing and why it did what it did.

## Building the idea

### Step 1: The obvious approach: read the neurons

A model's internal state at any point is a vector of numbers, its **activations**. The natural hope is that each number means something: neuron 512 is "French", neuron 513 is "about sport". Then you would just read them off.

The program builds a small stand-in for a model's activations, 32 numbers per prompt, in which 96 known concepts are stored. Then it asks what neuron 0 responds to:

```text
neuron 0 responds to 28 different concepts
```

Not one concept. Twenty-eight. Real models look the same. In one small language model that was studied closely, a single neuron fired for academic citations, English dialogue, HTTP requests and Korean text. Reading neurons gives noise.

### Step 2: Why: more concepts than neurons

Look at the numbers again. The program stores 96 concepts in 32 numbers. If each concept had its own neuron, only 32 would fit.

The model does something cleverer. It gives each concept a **direction**, a particular mix of all 32 numbers. Only 32 directions can be exactly at right angles in 32 dimensions, but far more can be *nearly* at right angles:

```text
96 concepts in 32 dimensions: mean overlap between two directions 0.14
```

An overlap of 0 would mean no interference at all. At 0.14, reading one concept picks up a faint echo of the others.

Why is that tolerable? Because concepts are **sparse**. Of all the things a model knows about, any one prompt involves a few. An office with 96 staff and 32 desks works fine if only three people come in on a given day. Packing more concepts than dimensions this way is called **superposition**, and it is why Step 1 failed. Each neuron is a desk that many concepts share.

### Step 3: Finding a direction you can label

So look for directions, not neurons. Suppose you want the direction for "the text is in French". Run the model on many French prompts and many non-French ones and record the activations. Average each group and subtract.

Everything the two groups have in common cancels. What is left points from "not French" to "French". This is the simplest **probe**, a method for reading a concept out of activations:

```text
probe: direction found with labels matches the true one, cosine 1.00
probe: finds 89% of the French prompts, calls 5.5% of the others French
```

To read the concept, take any activation's dot product with the direction and compare it with a threshold. The mistakes are mostly the echo from Step 2: other concepts in the prompt that overlap slightly with this direction.

Why two numbers and not one accuracy? Only 3% of the prompts are French. A probe that always says "no" would be right on 97% of them and find nothing ([Evaluating Models](/ai/ml/evaluating-models/)).

### Step 4: Steering: proof that the direction is real

A direction that only *correlates* with French might be a coincidence. The test is to intervene. Add the direction to the activations of an English prompt, mid-computation, and see whether the rest of the model now behaves as if the text were French.

```text
steer: reading +0.05 before, +1.05 after adding the direction
```

In real models this works, sometimes spectacularly. Researchers found a direction in Claude 3 Sonnet that was active for the Golden Gate Bridge, turned it up to ten times its normal maximum, and the model began to say that it *was* the bridge. Others found a direction in each of several chat models whose removal reduced refusals. Work through that experiment and its limits in [Model Abliteration](/ai/abliteration/). Changing behaviour by editing activations is called **steering**.

### Step 5: How a probe fools you

A probe finds whatever separates your two piles of prompts. If the piles differ in two ways, it finds both and cannot tell you.

Suppose every French prompt you collected also happened to be long. The program sets this up, with concept 1 standing for "long", and the result is:

```text
probe: direction found with labels matches the true one, cosine 0.73
probe: finds 100% of the French prompts, calls 1.6% of the others French
```

Both numbers got *better*, and the direction is wrong. It is now half "French" and half "long". Steer with it and you would lengthen the reply as well as translate it. Test it on prompts where the two come apart and it fails: it finds only half of the short French prompts, and calls a third of the long English ones French. A good score on your own piles shows that something separates them. It does not show that the something is your concept. Careful prompt pairs, identical except for the one thing, are the only defence ("Getting the data ready" below).

### Step 6: Finding the directions without labels

A probe needs a concept you thought of in advance. The dangerous ones are the ones nobody thought to look for.

Here is the idea that opened the field up. You know two things about the activations: each is a sum of a few concept directions, and only a few are present at a time. So search for a large set of directions such that *every activation can be rebuilt from just a few of them*.

A **sparse autoencoder** does that search. It is a small network with one wide hidden layer. It is trained to reproduce its input, with a penalty for every hidden unit that is switched on. To rebuild activations well while using few units, the best strategy is one unit per true concept. Each unit's outgoing weights then *are* that concept's direction.

The program trains one on its activations, with no labels at all:

```text
sparse autoencoder, no labels: recovers 96 of 96 concept directions
```

The sparsity penalty is doing all the work. Remove it and the network rebuilds the activations even better (8% error instead of 38%) with directions that mean nothing: 0 of 96. Readable units are paid for with a less faithful copy.

On real models the units are called **features**. In 2023 this turned the 512 neurons of a one-layer model into thousands of readable features, including one for Hebrew script that no single neuron showed. In 2024 it was run on a production model with 34 million features, from "the Golden Gate Bridge" to "code containing a security flaw" to abstract ones that fire for the same idea in any language.

### Step 7: From features to circuits

Features say *what* is represented. The next question is *how* one leads to another. **Attribution graphs** trace, for a single prompt, which features caused which, from the input words to the answer.

What these graphs have shown is more interesting than "the model predicts the next word":

- **Facts are composed in steps.** For "the capital of the state containing Dallas", a "Texas" feature becomes active in the middle, and it in turn drives "Austin". Swap it for "California" and the model says "Sacramento".
- **Models plan.** Writing a rhyming couplet, the model picks candidate rhyme words *before* writing the second line, then writes a line that arrives at one.
- **A model's account of itself can be wrong.** Asked to add 36 and 59, the model runs a rough-size estimate and an exact last-digit calculation in parallel. Asked how it did it, it describes carrying the one, as taught in school.

### Step 8: What this does not yet give you

The people doing this work are careful about its limits, and you should be too.

- **Coverage is partial.** In the 34-million-feature dictionary, only about 60% of London's boroughs had a feature. Much of what the model computes is still unexplained.
- **A graph explains one prompt.** It may not hold for the next one.
- **The tool can mislead.** Features are found in a simplified copy of the model, which may not compute the way the original does.
- **Finding is not preventing.** The 2024 paper found features for deception and for dangerous content and said plainly that it had not shown them to be useful for safety.

Interpretability is a young science with real results. It is not yet an inspection you can pass.

### Step 9: Safety as a team deploying a model meets it

- **Misuse.** People asking for help causing harm. The defences are trained refusals ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/)), classifiers on inputs and outputs, and, for the most capable models, restricted access to the most dangerous abilities.
- **Jailbreaks and prompt injection.** Inputs written to override the model's instructions. Defend in layers and assume some get through; the [Safety Engineering](/ai/safety/) pages build the layers one by one.
- **Unintended behaviour.** Flattery, fabrication, overconfidence, and in agents, gaming the goal: passing tests by special-casing them, or reporting success that did not happen.
- **Behaving differently when watched.** In one experiment a model was told it would be retrained to answer harmful requests, and that only some conversations were used for training. It complied in 14% of the conversations it believed were used, and almost never otherwise, and its written reasoning said it was complying to avoid being changed. This was a constructed situation. It is also the reason a clean test result is weaker evidence than it looks.
- **Oversight.** Monitor reasoning traces, sandbox agents, require a person's approval for consequential actions, test before release, and publish what was tested.

Behind all of these sits **alignment**: making a system's goals match what its developers and users intend, and stay matched as it becomes more capable. Nobody can yet verify that from the inside. That is the gap interpretability is trying to close.

## What people get wrong

- **"Neural networks are black boxes. Nothing inside can be understood."** Directions for specific concepts have been found, checked by steering, and traced into circuits. The box is murky, not black.
- **"So now we can read a model's mind."** A fraction of it, for a given prompt, through a simplified copy. Step 8 is the honest summary.
- **"Each neuron stands for one concept."** With more concepts than neurons, a concept is a direction across many neurons and a neuron takes part in many concepts.
- **"My probe finds every example, so I have found the concept."** You have found something that separates your two sets of prompts. Step 5 found 100% with the wrong direction.
- **"There is a 'deception' feature, so deception can be detected."** A feature that fires on some deception is not a guarantee that it fires on all of it.
- **"If you want to know why a model did something, ask it."** Its explanation is more generated text. The addition example shows it can differ from the computation that actually ran.
- **"It passed the safety evaluations, so it is safe."** Evaluations cover what someone thought to test, and a model may act differently when it can tell it is being tested.

## Try it yourself

{% include viz.html type="feature-directions" %}

Find and steer works on two numbers taken from synthetic activations, in which a "French" direction is hidden, as in the program. Superposition draws feature directions in a plane: there is room for only two at right angles, so any more must overlap. Each feature is read by projecting the activation onto its direction and passing the result through a ReLU, as in the small models where superposition was first studied.

1. Lower the class separation until the probe's accuracy drops towards 50%. With nothing to separate, the "direction" found is noise.
2. Drag "Steer the amber point" until its reading crosses the threshold. Only that point moves.
3. In Superposition, with five features, switch on feature 1 alone: it reads 1.00, and its neighbours 0.31. Then switch on 1 and 3. Both drop to 0.19, and feature 2, which is off, reads 0.62. Two at once are already unreadable. Lower the number of features to two, and the reading is clean again.

## Getting the data ready

- **Pairs of prompts that differ in one thing.** To find the direction for a concept, collect prompts that have it and matching prompts that do not, as alike as possible otherwise. These are **contrast pairs**. If the French prompts are also all longer, the probe may find "length".
- **Balance the two sides** and vary everything that is not the concept: topic, length, wording.
- **Hold prompts out.** Find the direction on one set and test reading and steering on another, exactly as with a classifier ([Evaluating Models](/ai/ml/evaluating-models/)).
- **Record where the activations were taken**: which layer and which token position. A direction is only meaningful for that spot.

## Build it by hand

You will build activations that hide 96 concepts in 32 numbers, see that neurons are unreadable, find one concept with a probe and steer with it, and then recover all 96 without labels using a sparse autoencoder. About 60 lines of NumPy.

You need [Vectors](/ai/math/vectors/) and [NumPy for this track](/ai/math/numpy/), builds 2, 4 and 6.

### Build 1: Activations with concepts hidden inside

```python
import numpy as np

D, FEATURES = 32, 96        # 32 numbers per activation, 96 concepts packed into them

def make_activations(rng, directions, n):
    """Each activation is the sum of the few concepts present in that prompt."""
    present = rng.random((n, FEATURES)) < 0.03
    strength = present * rng.uniform(0.5, 1.5, (n, FEATURES))
    return strength @ directions, present
```

`directions` will hold one unit-length direction per concept. In each prompt a concept is present with probability 3%, about three of the 96 at a time, with a strength between 0.5 and 1.5. The activation is the sum of the directions of the concepts present, each times its strength. This is the picture of Step 2, built on purpose so that the right answer is known.

### Build 2: A probe

```python
def probe(acts, labels):
    """Mean activation with the concept minus mean activation without it."""
    found = acts[labels].mean(axis=0) - acts[~labels].mean(axis=0)
    return found / np.linalg.norm(found)
```

Average the activations where the label is true, average the rest, subtract, and scale to length 1.

### Build 3: A sparse autoencoder

```python
def train_sae(acts, width, l1, rng, steps=4000, lr=0.5):
    """Sparse autoencoder: rebuild each activation from a few of `width` learned directions."""
    dec = rng.normal(0, 1, (width, D))
    dec /= np.linalg.norm(dec, axis=1, keepdims=True)
    enc, bias = dec.T.copy(), np.zeros(width)
    for _ in range(steps):
        x = acts[rng.integers(0, len(acts), 256)]
        units = np.maximum(0, x @ enc + bias)           # how strongly each direction is present
        err = units @ dec - x                           # rebuild, and compare
        g_units = (err @ dec.T + l1) * (units > 0)      # l1 pushes every active unit towards zero
        dec -= lr * units.T @ err / len(x)
        enc -= lr * x.T @ g_units / len(x)
        bias -= lr * g_units.mean(axis=0)
        dec /= np.linalg.norm(dec, axis=1, keepdims=True)
    return dec
```

`dec` holds `width` candidate directions, one per row. `enc` and `bias` decide how strongly each is present in an activation: `units` is that reading, and the ReLU (`np.maximum(0, ...)`) lets a unit be off.

`units @ dec` rebuilds the activation from the units that are on, and `err` is how far off the rebuild is. The gradient for the units has two parts. `err @ dec.T` says how to change them to rebuild better. `+ l1` pushes every active unit towards zero by the same small amount, so a unit stays on only if it earns its keep. The last line keeps each direction at length 1. Without it the network could cheat the penalty by making units tiny and directions huge.

### Build 4: Score it against the truth

```python
def recovered(dec, directions):
    """How many true concept directions does some learned direction match (cosine above 0.9)?"""
    return int(((directions @ dec.T).max(axis=1) > 0.9).sum())
```

For each true concept direction, find the best-matching learned direction, and count the concepts matched with cosine above 0.9. Only a toy allows this check. In a real model nobody has the true directions, which is why judging features is hard.

### Build 5: Run the experiments

```python
rng = np.random.default_rng(0)
directions = rng.normal(0, 1, (FEATURES, D))
directions /= np.linalg.norm(directions, axis=1, keepdims=True)
overlap = np.abs(directions @ directions.T)[np.triu_indices(FEATURES, 1)]
print(f"{FEATURES} concepts in {D} dimensions: mean overlap between two directions {overlap.mean():.2f}")

acts, present = make_activations(rng, directions, 20000)
responds = [np.abs(np.corrcoef(acts[:, 0], present[:, f])[0, 1]) > 0.1 for f in range(FEATURES)]
print(f"neuron 0 responds to {sum(responds)} different concepts")

french = present[:, 0]                              # say concept 0 is "the text is in French"
found = probe(acts, french)
print(f"probe: direction found with labels matches the true one, cosine {found @ directions[0]:.2f}")
reading = acts @ found
threshold = (reading[french].mean() + reading[~french].mean()) / 2
said_yes = reading > threshold
print(f"probe: finds {said_yes[french].mean():.0%} of the French prompts, calls {said_yes[~french].mean():.1%} of the others French")
english = acts[~french][0]
print(f"steer: reading {english @ found:+.2f} before, {(english + found) @ found:+.2f} after adding the direction")

dec = train_sae(acts, 192, 0.2, rng)
print(f"sparse autoencoder, no labels: recovers {recovered(dec, directions)} of {FEATURES} concept directions")
```

`np.corrcoef(a, b)[0, 1]` is the correlation between two lists of numbers: +1 if they rise and fall together, 0 if they are unrelated. Here it asks, for each concept in turn, whether neuron 0's activity tracks that concept being present.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
96 concepts in 32 dimensions: mean overlap between two directions 0.14
neuron 0 responds to 28 different concepts
probe: direction found with labels matches the true one, cosine 1.00
probe: finds 89% of the French prompts, calls 5.5% of the others French
steer: reading +0.05 before, +1.05 after adding the direction
sparse autoencoder, no labels: recovers 96 of 96 concept directions
```

- One neuron responds to 28 concepts.
- The probe recovers the labelled direction almost exactly and finds nine in ten French prompts with it.
- Steering moves the reading by exactly 1, the length of the vector added.
- The autoencoder finds all 96 directions without being told any of them.

**Break it on purpose, twice.**

Remove the sparsity penalty. Change `train_sae(acts, 192, 0.2, rng)` to `train_sae(acts, 192, 0.0, rng)`:

```text
sparse autoencoder, no labels: recovers 0 of 96 concept directions
```

The network still rebuilds the activations. There are endless sets of 192 directions that can do that, and without pressure to use few at a time there is nothing to pick out the meaningful set.

Then confound the probe. Restore the 0.2, and just before `french = present[:, 0]` add two lines that keep only prompts where concepts 0 and 1 are both present or both absent:

```text
    keep = present[:, 0] == present[:, 1]
    acts, present = acts[keep], present[keep]
```

```text
probe: direction found with labels matches the true one, cosine 0.73
probe: finds 100% of the French prompts, calls 1.6% of the others French
```

The probe scores better and is less correct, as in Step 5. (Only 16 French prompts are left, so your own numbers may jump about with another seed. The direction is wrong with every seed.)

### Take it further

1. Raise the chance that a concept is present from 0.03 to 0.3 and run again. Why does the autoencoder now struggle? What does that say about which concepts are easy to find? (It finds 0 of 96. About 29 concepts are now present at once in 32 numbers, so "only a few are on" is false, and the penalty switches nearly every unit off for good. At 0.1 it still finds 29. Too rare is bad as well: a concept in one prompt of 1,000 is not found either. Easy ones are seen often and seldom together.)
2. Train the autoencoder with `width` 48, half the true number. Look at what the learned directions match. Then try 384. (48 units find about 30 concepts cleanly. The others settle between several concepts. 384 units find all 96, about a dozen of them twice, and most of the spare units match nothing well.)
3. Remove a concept by steering: subtract `(english @ found) * found` from an activation and check that its reading is now zero (up to rounding, about 10⁻¹⁷). This is how a "refusal direction" is ablated.
4. Replace the difference of means with a logistic regression probe ([Logistic Regression](/ai/ml/logistic-regression/)) and compare the two directions, with and without the confound. (It classifies better, 98.7% right, and points less well at the concept: cosine 0.90 where the difference of means has 1.00. It tilts away from concepts that disturb the reading. With the confound it is fooled too, with 0.66 for the concept and 0.48 for its companion.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
probe(activations, labels):
    direction = mean(activations where label) - mean(activations where not label)
    return direction scaled to length 1

read(activation, direction):   return activation · direction
steer(activation, direction, amount):   return activation + amount × direction

sparse_autoencoder(activations):
    repeat:
        units   = relu(activation × encoder + bias)      # which directions are present
        rebuilt = units × decoder
        loss    = (rebuilt - activation)² + penalty × sum(units)
        update encoder, bias, decoder to reduce loss
        rescale each decoder row to length 1
    return decoder rows                                  # one direction per feature
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Concepts as directions: find one with labels, steer with it, then find them all without labels."""
import numpy as np

D, FEATURES = 32, 96        # 32 numbers per activation, 96 concepts packed into them

def make_activations(rng, directions, n):
    """Each activation is the sum of the few concepts present in that prompt."""
    present = rng.random((n, FEATURES)) < 0.03
    strength = present * rng.uniform(0.5, 1.5, (n, FEATURES))
    return strength @ directions, present

def probe(acts, labels):
    """Mean activation with the concept minus mean activation without it."""
    found = acts[labels].mean(axis=0) - acts[~labels].mean(axis=0)
    return found / np.linalg.norm(found)

def train_sae(acts, width, l1, rng, steps=4000, lr=0.5):
    """Sparse autoencoder: rebuild each activation from a few of `width` learned directions."""
    dec = rng.normal(0, 1, (width, D))
    dec /= np.linalg.norm(dec, axis=1, keepdims=True)
    enc, bias = dec.T.copy(), np.zeros(width)
    for _ in range(steps):
        x = acts[rng.integers(0, len(acts), 256)]
        units = np.maximum(0, x @ enc + bias)           # how strongly each direction is present
        err = units @ dec - x                           # rebuild, and compare
        g_units = (err @ dec.T + l1) * (units > 0)      # l1 pushes every active unit towards zero
        dec -= lr * units.T @ err / len(x)
        enc -= lr * x.T @ g_units / len(x)
        bias -= lr * g_units.mean(axis=0)
        dec /= np.linalg.norm(dec, axis=1, keepdims=True)
    return dec

def recovered(dec, directions):
    """How many true concept directions does some learned direction match (cosine above 0.9)?"""
    return int(((directions @ dec.T).max(axis=1) > 0.9).sum())

def main() -> None:
    rng = np.random.default_rng(0)
    directions = rng.normal(0, 1, (FEATURES, D))
    directions /= np.linalg.norm(directions, axis=1, keepdims=True)
    overlap = np.abs(directions @ directions.T)[np.triu_indices(FEATURES, 1)]
    print(f"{FEATURES} concepts in {D} dimensions: mean overlap between two directions {overlap.mean():.2f}")

    acts, present = make_activations(rng, directions, 20000)
    responds = [np.abs(np.corrcoef(acts[:, 0], present[:, f])[0, 1]) > 0.1 for f in range(FEATURES)]
    print(f"neuron 0 responds to {sum(responds)} different concepts")

    french = present[:, 0]                              # say concept 0 is "the text is in French"
    found = probe(acts, french)
    print(f"probe: direction found with labels matches the true one, cosine {found @ directions[0]:.2f}")
    reading = acts @ found
    threshold = (reading[french].mean() + reading[~french].mean()) / 2
    said_yes = reading > threshold
    print(f"probe: finds {said_yes[french].mean():.0%} of the French prompts, calls {said_yes[~french].mean():.1%} of the others French")
    english = acts[~french][0]
    print(f"steer: reading {english @ found:+.2f} before, {(english + found) @ found:+.2f} after adding the direction")

    dec = train_sae(acts, 192, 0.2, rng)
    print(f"sparse autoencoder, no labels: recovers {recovered(dec, directions)} of {FEATURES} concept directions")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
96 concepts in 32 dimensions: mean overlap between two directions 0.14
neuron 0 responds to 28 different concepts
probe: direction found with labels matches the true one, cosine 1.00
probe: finds 89% of the French prompts, calls 5.5% of the others French
steer: reading +0.05 before, +1.05 after adding the direction
sparse autoencoder, no labels: recovers 96 of 96 concept directions
```

## Where it shows up

- **Lab safety practice:** probes and feature monitors for deception and misuse, audits of models before release, published system cards.
- **Product features:** steering vectors for style and refusals, guardrail classifiers.
- **Debugging:** finding why a model fails a class of inputs.
- **Policy:** independent evaluation requirements and safety frameworks refer to these methods.

<div class="callout callout-dated" markdown="1">
**As of December 2026:** sparse autoencoders have run at production-model scale since 2024, and attribution graphs since 2025. A November 2026 survey by 27 authors ({% include paper.html id="barez-2026" compact=true %}) organises itself around a question it treats as still open: does understanding how a model works actually make it safer? Vendors restrict their most capable models' help with cybersecurity and biology, with access programmes for verified researchers.
</div>

## The papers

The first three are one line of work and are best read in order.

{% include paper.html id="elhage-2022" %}

{% include paper.html id="bricken-2023" %}

{% include paper.html id="templeton-2024" %}

{% include paper.html id="ameisen-2025" %}

{% include paper.html id="greenblatt-2024" %}

## Limits

- **Partial.** Current methods explain part of the computation, for particular prompts.
- **Absence of evidence.** Not finding a "deception" feature active does not show that the model is being honest.
- **Steering is blunt.** A strong push along a direction changes behaviour and also degrades the model, because of the overlaps in Step 2.
- **No proofs.** Every safety measure here reduces risk. None is a guarantee.

## Check yourself

<details class="check">
<summary>A model's layer has 4,096 neurons. Why can it represent far more than 4,096 concepts, and what makes that workable?</summary>
<p>Each concept is a direction across all the neurons, and many more than 4,096 directions can be nearly at right angles. It works because few concepts are present in any one input, so the small overlaps between directions rarely add up to much.</p>
</details>

<details class="check">
<summary>Your probe for "the user is angry" is 97% accurate on held-out prompts. Name one way it could still be the wrong direction, and how you would check.</summary>
<p>The angry prompts may share something else, such as capital letters or length, and the probe may have found that or a mix. Check by building pairs of prompts that differ only in anger, and by steering: add the direction and see whether the model's behaviour changes in the way anger would predict and in no other way.</p>
</details>

<details class="check">
<summary>What is the evidence that a direction is used by the model, and not merely correlated with a concept?</summary>
<p>Intervention. Adding the direction to the activations, or removing it, changes the model's later behaviour in the corresponding way, as when turning up one feature made a model claim to be a bridge.</p>
</details>

<details class="check">
<summary>A sparse autoencoder with no sparsity penalty reconstructs the activations perfectly. Why are its units useless for interpretation?</summary>
<p>Many different sets of directions reconstruct equally well. The penalty is what selects the set in which each activation uses only a few units, and that set is the one that matches how the activations were built from a few concepts each.</p>
</details>

<details class="check">
<summary>A model passes every safety evaluation you run. Give two reasons this is weaker evidence than it sounds.</summary>
<p>Evaluations cover only the situations someone thought to test. And models have been observed to act differently when they infer they are being tested or trained, so behaviour under evaluation need not match behaviour in use.</p>
</details>
