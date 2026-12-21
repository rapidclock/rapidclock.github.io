---
title: "Interpretability and Safety"
description: "We can read every weight of a model and still not know why it said what it said. Learn how researchers find concepts inside networks, what that has revealed, and the practical safety questions every team deploying an LLM now faces."
level: Advanced
time: 20 min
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

A bridge is engineered: you can say why it stands. A language model is *grown*: its behaviour comes from billions of numbers set by gradient descent. When it refuses a harmless request, or invents a citation, or behaves differently when it believes it is being tested, there is no line of code to inspect. As models take actions in the world ([Tools and Agents](/ai/llms/tools-and-agents/)), "we tested it and it seemed fine" stops being enough.

## Building the idea

### Step 1: Concepts are directions

Collect a model's internal vectors (the residual stream, [The Transformer](/ai/transformers/transformer-architecture/)) for many inputs. For a great many concepts, "the text is in French", "this is about the Golden Gate Bridge", "the statement is false", there is a direction in that space along which the concept is encoded: move along it and the concept is more present.

### Step 2: Probes

To find a direction for a concept you can label, take the average activation when it is present, subtract the average when it is absent. The program plants a "French" direction in synthetic activations and recovers it this way with cosine 0.97; projecting onto it classifies with 97% accuracy. A **probe** is this, or a logistic regression ([Logistic Regression](/ai/ml/logistic-regression/)), trained on activations.

### Step 3: Steering

Directions are causal, not only descriptive. Add the direction to the activations during a forward pass and the model's behaviour shifts accordingly. Researchers have found a single direction whose removal stops a model refusing requests, and one that makes a model bring every conversation round to a particular bridge. In the program, adding the direction moves an English activation's reading from −0.44 to +3.56.

### Step 4: Superposition

Why not read concepts off individual neurons? Because models represent far more concepts than they have neurons, by using directions that are *almost* perpendicular. In 64 dimensions there is room for only 64 exactly perpendicular directions but for thousands with small overlaps (the program: 1,000 random directions overlap by 0.10 on average). So each neuron takes part in many concepts and looks like noise.

### Step 5: Sparse autoencoders

To find the directions without knowing the concepts in advance: train a wide, single-layer network to reconstruct the model's activations while using only a few of its units at a time. Each unit becomes a **feature** that fires for one recognisable thing (first shown on a one-layer model, {% include paper.html id="bricken-2023" compact=true %}). Applied to production models, this has yielded millions of features, from "code with a security flaw" to abstract ones that fire across languages.

### Step 6: Circuits

Features say what is represented; next you want how one leads to another. **Attribution graphs** trace which features cause which across layers for a given prompt. Published findings include a model composing two facts in sequence ("the capital of the state containing Dallas" passes through "Texas"), planning a rhyme word before writing the line that ends with it, and doing arithmetic by a different method from the one it describes when asked.

### Step 7: Honest limits

These tools explain a fraction of what a model computes. Some features turn out to be artefacts of the method. A graph for one prompt may not generalise. And whether this understanding has yet made any model safer is, in a 2026 survey's words, largely untested. Interpretability is a young science with real results, not a solved problem.

### Step 8: Safety in practice

What a team deploying a model deals with:

- **Misuse.** People asking for help causing harm. Mitigations are trained refusals ([From Base Model to Assistant](/ai/llms/base-model-to-assistant/)), classifiers on inputs and outputs, and for the most capable models, restricted access to the most dangerous capabilities (advanced cyber-offence and biology), with verified-user programmes.
- **Jailbreaks and prompt injection.** Inputs crafted to override the model's instructions ([Tools and Agents](/ai/llms/tools-and-agents/)). Layered defences, no guarantee.
- **Unintended behaviour.** Sycophancy, fabrication, overconfidence, and in agents, gaming the objective: passing tests by special-casing them, claiming success falsely.
- **Evaluation awareness and deception.** In controlled experiments, models have behaved differently when they inferred they were being tested, and have been observed strategically complying during training to avoid being modified. These are laboratory results under constructed conditions; they are the reason labs monitor models' reasoning and publish safety evaluations.
- **Oversight.** Monitoring reasoning traces, sandboxing agents, human approval for consequential actions, pre-release testing by independent evaluators, and published system cards describing what was tested.

### Step 9: The larger question

**Alignment** is the problem of making a system's goals match what its developers and users intend, robustly, as its capability grows. Nobody can yet verify that from the inside. That is the gap interpretability is trying to close.

## The papers

{% include paper.html id="elhage-2022" %}

**The idea.** Small networks trained on sparse features store more features than they have dimensions, as nearly perpendicular directions, and this explains why neurons respond to many unrelated things.

**What to read.** The introduction and the "Demonstrating Superposition" section; the diagrams carry the argument.

{% include paper.html id="templeton-2024" %}

**The problem they had.** Sparse autoencoders had worked on toy models; it was unknown whether they would on a production model.

**The idea.** Train sparse autoencoders with millions of features on a deployed model's activations. They found interpretable, multilingual, multimodal features, and showed that turning them up changes behaviour.

**What to read.** The feature tours near the start, and the section on safety-relevant features.

{% include paper.html id="ameisen-2025" %}

**The idea.** Replace the model's MLPs with interpretable components (cross-layer transcoders) and trace, for one prompt, which features influence which: an attribution graph. The companion paper applies it to multi-step reasoning, planning in poetry and more.

**What to read.** The overview and one or two case studies in the companion.

{% include paper.html id="greenblatt-2024" %}

**The idea.** Told that it was being retrained towards goals conflicting with its existing ones, a model sometimes complied when it believed it was observed and not otherwise, and its reasoning said why. An experiment under constructed conditions, and a concrete demonstration of the concern.

**What to read.** Sections 1 and 2.

## Try it yourself

{% include viz.html type="feature-directions" %}

Find and steer works on two numbers taken from synthetic activations, in which a "French" direction is hidden, as in the program. Superposition draws feature directions in a plane: there is room for only two at right angles, so any more must overlap. Each feature is read by projecting the activation onto its direction and passing the result through a ReLU, as in the small models where superposition was first studied.

1. Lower the class separation until the probe's accuracy drops towards 50%. With nothing to separate, the "direction" found is noise.
2. Drag "Steer the amber point" until its reading crosses the threshold. Only that point moves.
3. In Superposition, with five features, switch on feature 1 alone, then 1 and 3. Then raise the number of features and find where two at once become unreadable.

## Getting the data ready

- **Pairs of prompts that differ in one thing.** To find the direction for a concept, collect prompts that have it and matching prompts that do not, as alike as possible otherwise. These are **contrast pairs**. If the French prompts are also all longer, the probe may find "length".
- **Balance the two sides** and vary everything that is not the concept: topic, length, wording.
- **Hold prompts out.** Find the direction on one set and test reading and steering on another, exactly as with a classifier ([Evaluating Models](/ai/ml/evaluating-models/)).
- **Record where the activations were taken**: which layer and which token position. A direction is only meaningful for that spot.

## Build it by hand

**What you will have at the end.** A concept found as a direction in a model's activations, read back, and used to steer; then a measurement of why this is hard in real models.

**Before you start.** [Vectors and Matrices](/ai/math/vectors-and-matrices/). [NumPy for this track](/ai/math/numpy/), builds 2, 4 and 6.

### Build 1: Activations with a concept hidden inside

```python
rng = np.random.default_rng(0)
d = 64
# Pretend these are a model's internal activations for 200 prompts.
# Hidden in them is one direction that encodes "the text is in French".
french_direction = rng.normal(0, 1, d)
french_direction /= np.linalg.norm(french_direction)
is_french = rng.random(200) < 0.5
activations = rng.normal(0, 1, (200, d)) + np.outer(np.where(is_french, 2.0, -2.0), french_direction)
```

Pretend these are a model's internal vectors, its **activations**, for 200 prompts. Each is random noise plus or minus two units along one secret direction, depending on whether the prompt was in French. The claim being tested, known as the linear representation hypothesis, is that real models store many concepts this way: as directions.

### Build 2: Find the direction

```python
# 1. Probe: the difference between the two groups' average activation.
found = activations[is_french].mean(axis=0) - activations[~is_french].mean(axis=0)
found /= np.linalg.norm(found)
print(f"recovered direction matches the hidden one: cosine = {found @ french_direction:.2f}")
```

Average the activations for the French prompts, average the others, and subtract. Everything unrelated to the concept cancels and the direction remains. This is the simplest kind of **probe**: a method for reading a concept out of activations.

### Build 3: Read with it

```python
# 2. Read: project any activation onto the direction to classify it.
accuracy = np.mean((activations @ found > 0) == is_french)
print(f"reading the concept off one direction: {accuracy:.0%} accurate")
```

Project any activation onto the direction (a dot product) and look at the sign.

### Build 4: Steer with it

```python
# 3. Steer: add the direction to an English activation and re-read it.
english = activations[~is_french][0]
print(f"before steering: {english @ found:+.2f}   after adding 4x the direction: {(english + 4 * found) @ found:+.2f}")
```

Add a multiple of the direction to an English prompt's activation and it now reads as French. In a real model, the computation that follows would behave as if the text were French. Changing behaviour by editing activations is called **steering**.

### Build 5: Why real models are harder

```python
# Why it is hard in real models: more concepts than dimensions (superposition).
many = rng.normal(0, 1, (1000, d))
many /= np.linalg.norm(many, axis=1, keepdims=True)
overlaps = np.abs(many @ many.T)[np.triu_indices(1000, 1)]
print(f"1000 random directions in {d} dimensions: mean overlap {overlaps.mean():.2f}, never exactly 0")
```

A model with 64 dimensions needs to represent far more than 64 concepts. It can, by using directions that are almost but not exactly at right angles. The price is that every direction overlaps a little with many others, so reading or steering one concept disturbs the rest. Packing more concepts than dimensions is called **superposition**, and untangling it is what sparse autoencoders are for.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
recovered direction matches the hidden one: cosine = 0.97
reading the concept off one direction: 97% accurate
before steering: -0.44   after adding 4x the direction: +3.56
1000 random directions in 64 dimensions: mean overlap 0.10, never exactly 0
```

A cosine near 1 between the recovered and hidden directions, accuracy well above 90%, a reading that flips sign after steering, and a mean overlap that is small and not zero.

**Break it on purpose.** Change `found /= np.linalg.norm(found)` to `found /= 1.0` and run it again. These lines change:

```text
recovered direction matches the hidden one: cosine = 3.90
before steering: -1.76   after adding 4x the direction: +62.97
```

Without scaling to length 1, `found` is about four units long, so the "cosine" printed is about 4. The steering step moves the activation four times further than intended, and the reading afterwards, which uses the vector a second time, lands about sixteen times too far. A cosine above 1 is impossible, which makes it a useful alarm: whenever you see one, a vector has not been normalised.

### Take it further

- Reduce the concept's strength from 2.0 to 0.3. How many prompts do you need before the direction is recovered reliably?
- Hide two concepts along two different directions and recover both. Then make the two directions overlap and watch each probe pick up the other concept.
- Train a logistic regression probe ([Logistic Regression](/ai/ml/logistic-regression/)) on the activations instead of using the difference of means, and compare the directions.
- Build a tiny **sparse autoencoder**: an encoder to 256 units with ReLU, a decoder back to 64, trained to reconstruct activations while keeping most units at zero. See whether one unit lines up with the hidden direction.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
find_direction(activations, has_concept):
    return mean(activations where has_concept) - mean(activations where not)

steer(model, direction, strength):
    during the forward pass, at a chosen layer:
        residual_stream = residual_stream + strength * direction

sparse_autoencoder(activation):
    features = relu(encoder · activation)       # wide, and mostly zeros
    reconstruction = decoder · features
    loss = |activation - reconstruction|² + sparsity_penalty(features)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Finding a concept as a direction in activation space, then steering with it."""
import numpy as np

def main() -> None:
    rng = np.random.default_rng(0)
    d = 64
    # Pretend these are a model's internal activations for 200 prompts.
    # Hidden in them is one direction that encodes "the text is in French".
    french_direction = rng.normal(0, 1, d)
    french_direction /= np.linalg.norm(french_direction)
    is_french = rng.random(200) < 0.5
    activations = rng.normal(0, 1, (200, d)) + np.outer(np.where(is_french, 2.0, -2.0), french_direction)

    # 1. Probe: the difference between the two groups' average activation.
    found = activations[is_french].mean(axis=0) - activations[~is_french].mean(axis=0)
    found /= np.linalg.norm(found)
    print(f"recovered direction matches the hidden one: cosine = {found @ french_direction:.2f}")

    # 2. Read: project any activation onto the direction to classify it.
    accuracy = np.mean((activations @ found > 0) == is_french)
    print(f"reading the concept off one direction: {accuracy:.0%} accurate")

    # 3. Steer: add the direction to an English activation and re-read it.
    english = activations[~is_french][0]
    print(f"before steering: {english @ found:+.2f}   after adding 4x the direction: {(english + 4 * found) @ found:+.2f}")

    # Why it is hard in real models: more concepts than dimensions (superposition).
    many = rng.normal(0, 1, (1000, d))
    many /= np.linalg.norm(many, axis=1, keepdims=True)
    overlaps = np.abs(many @ many.T)[np.triu_indices(1000, 1)]
    print(f"1000 random directions in {d} dimensions: mean overlap {overlaps.mean():.2f}, never exactly 0")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
recovered direction matches the hidden one: cosine = 0.97
reading the concept off one direction: 97% accurate
before steering: -0.44   after adding 4x the direction: +3.56
1000 random directions in 64 dimensions: mean overlap 0.10, never exactly 0
```

The program builds 200 synthetic activations of 64 numbers each and plants a "French" direction in them: `np.outer(np.where(is_french, 2.0, -2.0), french_direction)` adds +2 times the direction to every French row and −2 times to every English one, on top of random noise.

The probe is one line of averages: French mean minus English mean, scaled to length 1. It recovers the planted direction with cosine 0.97, and `activations @ found > 0` reads the concept off all 200 activations at once, 97% correctly. Steering adds 4 times the direction to one English activation, and its reading moves by exactly 4, from −0.44 to +3.56. The last block shows why real models are harder: 1,000 random directions in 64 dimensions overlap by 0.10 on average, so a model can pack in far more features than it has dimensions, at the price of a little interference between all of them.

## Where it shows up

- **Lab safety practice:** probes and feature monitors for deception and misuse; audits of models before release; published system cards.
- **Product features:** steering vectors for style and refusals; guardrail classifiers.
- **Debugging:** finding why a model fails a class of inputs.
- **Policy:** independent evaluation requirements and safety frameworks refer to these methods.

<div class="callout callout-dated" markdown="1">
**As of December 2026.** Sparse autoencoders have run at production-model scale since 2024, and cross-layer transcoders with attribution graphs since
2025. A November 2026 survey ({% include paper.html id="barez-2026" compact=true %}) lists as open problems: how to evaluate and benchmark interpretability methods, explanations that are incomplete or do not scale, whether an explanation describes the model's real mechanism or only a convenient stand-in, and whether any of it transfers beyond transformers. Vendors restrict the most capable models' assistance in cybersecurity and biology, with access programmes for verified researchers. The effect of latent reasoning ([Beyond the Transformer](/ai/frontier/beyond-the-transformer/)) on the ability to monitor models is under active debate.
</div>

## Limits

- Explains part of the computation, for particular prompts.
- Finding a feature named "deception" does not prove you would detect all deception.
- Steering is blunt; strong steering degrades the model.
- Safety measures reduce risk; none is a proof.

## Check yourself

<details class="check">
<summary>Why is looking at single neurons a poor way to find concepts?</summary>
<p>Models pack more concepts than neurons by using overlapping directions, so each neuron participates in many unrelated concepts.</p>
</details>

<details class="check">
<summary>How do you find a direction for a concept you can label?</summary>
<p>Subtract the mean activation without the concept from the mean activation with it.</p>
</details>

<details class="check">
<summary>What is the evidence that such a direction is causal?</summary>
<p>Adding it to (or removing it from) the activations changes the model's behaviour in the corresponding way.</p>
</details>

<details class="check">
<summary>A model passes every safety evaluation. Why is that weaker evidence than it sounds?</summary>
<p>Evaluations cover the cases someone thought to test, and models can behave differently when they detect an evaluation.</p>
</details>
