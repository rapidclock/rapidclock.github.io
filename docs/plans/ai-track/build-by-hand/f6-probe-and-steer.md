# Build it by hand: F6. Interpretability and safety

Program: `code/f6_probe_and_steer.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** A concept found as a direction in a model's activations, read back, and used to steer; then a measurement of why this is hard in real models.

**Before you start.** M1. [NumPy for this track](m0-numpy.md), builds 2, 4 and 6.

## Build 1: Activations with a concept hidden inside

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

## Build 2: Find the direction

```python
# 1. Probe: the difference between the two groups' average activation.
found = activations[is_french].mean(axis=0) - activations[~is_french].mean(axis=0)
found /= np.linalg.norm(found)
print(f"recovered direction matches the hidden one: cosine = {found @ french_direction:.2f}")
```

Average the activations for the French prompts, average the others, and subtract. Everything unrelated to the concept cancels and the direction remains. This is the simplest kind of **probe**: a method for reading a concept out of activations.

## Build 3: Read with it

```python
# 2. Read: project any activation onto the direction to classify it.
accuracy = np.mean((activations @ found > 0) == is_french)
print(f"reading the concept off one direction: {accuracy:.0%} accurate")
```

Project any activation onto the direction (a dot product) and look at the sign.

## Build 4: Steer with it

```python
# 3. Steer: add the direction to an English activation and re-read it.
english = activations[~is_french][0]
print(f"before steering: {english @ found:+.2f}   after adding 4x the direction: {(english + 4 * found) @ found:+.2f}")
```

Add a multiple of the direction to an English prompt's activation and it now reads as French. In a real model, the computation that follows would behave as if the text were French. Changing behaviour by editing activations is called **steering**.

## Build 5: Why real models are harder

```python
# Why it is hard in real models: more concepts than dimensions (superposition).
many = rng.normal(0, 1, (1000, d))
many /= np.linalg.norm(many, axis=1, keepdims=True)
overlaps = np.abs(many @ many.T)[np.triu_indices(1000, 1)]
print(f"1000 random directions in {d} dimensions: mean overlap {overlaps.mean():.2f}, never exactly 0")
```

A model with 64 dimensions needs to represent far more than 64 concepts. It can, by using directions that are almost but not exactly at right angles. The price is that every direction overlaps a little with many others, so reading or steering one concept disturbs the rest. Packing more concepts than dimensions is called **superposition**, and untangling it is what sparse autoencoders are for.

## Check it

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

## Take it further

- Reduce the concept's strength from 2.0 to 0.3. How many prompts do you need before the direction is recovered reliably?
- Hide two concepts along two different directions and recover both. Then make the two directions overlap and watch each probe pick up the other concept.
- Train a logistic regression probe (L3) on the activations instead of using the difference of means, and compare the directions.
- Build a tiny **sparse autoencoder**: an encoder to 256 units with ReLU, a decoder back to 64, trained to reconstruct activations while keeping most units at zero. See whether one unit lines up with the hidden direction.
