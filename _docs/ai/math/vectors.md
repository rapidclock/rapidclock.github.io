---
title: "Vectors"
description: "Turn things into lists of numbers, then combine them, measure them and compare them. The dot product you build here is a neuron, an attention score and a search engine."
level: Beginner
time: 20 min
math: true
prereqs:
  - /ai/math/numpy/
next:
  - /ai/math/vectors-and-matrices/
  - /ai/ml/learning-from-data/
  - /ai/neural-networks/embeddings/
---

## The problem

A streaming service has to answer a question several billion times a day: which film is most like the ones this person enjoys?

A computer cannot answer it as asked. A film is not a number, and "like" is not an operation a processor has. You could write rules: if they watched one action film, suggest another. But "action" is a crude box. *Mad Max* and a slapstick spy comedy are both in it.

Machine learning's first move solves both halves at once. Describe each thing as a list of numbers. Then "how similar are these two?" becomes arithmetic, and arithmetic is something a computer can do a billion times a second.

Everything on this track rests on that move. Words, images, users and the internal state of a language model are all lists of numbers. So: what can you *do* with a list of numbers, and what does each operation mean?

## Building the idea

### Step 1: A vector is a thing described by numbers

Score every film on three scales from 0 to 1: how much action, how much romance, how much comedy.

| Film | Action | Romance | Comedy |
| --- | --- | --- | --- |
| *Mad Max* | 0.9 | 0.1 | 0.1 |
| *John Wick* | 1.0 | 0.1 | 0.0 |
| *Notting Hill* | 0.0 | 0.9 | 0.7 |

Each row is a **vector**: an ordered list of numbers. Describe a viewer the same way, by how much they enjoy each quality, and the viewer is a vector too. Say you are `[0.8, 0.0, 0.3]`: you love action, have no time for romance, and like a little comedy.

With two numbers you can draw a vector as an arrow on paper. With three, as an arrow in a room. With 768, as a real language model uses, you cannot draw it at all, and every rule stays exactly the same. The count of numbers is the vector's **dimension**.

### Step 2: Add, subtract, scale

**Adding** two vectors adds the matching numbers. Add *Mad Max* and *John Wick*, multiply by a half (**scaling**), and you have their average: `[0.95, 0.1, 0.05]`. That is a perfectly good vector for "the kind of film this person watches", made without asking them anything. Averages of vectors turn up everywhere, and attention is one.

**Subtracting** gives the step from one to the other. *Notting Hill* minus *Mad Max* is `[-0.9, 0.8, 0.6]`: less action, more romance, more comedy. Read it as a direction of travel. When [Embeddings](/ai/neural-networks/embeddings/) shows that `king − man + woman` lands near `queen`, it is this operation: take the step from man to woman and apply it to king.

### Step 3: How long is an arrow?

Draw the vector `[3, 4]`: three steps east, four north. How far are you from the start? The two legs and the arrow form a right-angled triangle, so Pythagoras answers: $$\sqrt{3^2 + 4^2} = \sqrt{25} = 5$$.

The same recipe works for any number of entries. Square each one, add them up, take the square root. That is the vector's **length**, also called its **norm** and written $$\|v\|$$:

$$\|v\| = \sqrt{\sum_i v_i^2}$$

The **distance** between two vectors is the length of the step between them. *Mad Max* and *Notting Hill* are 1.35 apart.

Divide a vector by its own length and you get a **unit vector**: same direction, length exactly 1. It is a pure direction, with the size taken out.

### Step 4: The dot product measures agreement

How well does a film suit you? Multiply your score for each quality by the film's score for it, and add up the results. For *Mad Max*:

```text
action    0.8 × 0.9 = 0.72
romance   0.0 × 0.1 = 0.00
comedy    0.3 × 0.1 = 0.03
                      ----
                      0.75
```

That sum is the **dot product**:

$$a \cdot b = \sum_i a_i b_i$$

Look at what each line does. You like action and the film has it, so the first line contributes a lot. You do not care about romance, so the film's romance score is multiplied by zero and counts for nothing. A term is large only when *both* numbers are large. For *Notting Hill* the same sum is 0.21: almost all of its strength is in a quality you score at zero.

One number comes out. It is large when two vectors are strong in the same places, zero when they have nothing in common, and negative when one is strongly positive where the other is strongly negative. This one operation is a neuron, an attention score and a search over a million documents.

Notice too that a vector's dot product with itself is the sum of its squares. So $$\|v\| = \sqrt{v \cdot v}$$, and length was a dot product all along.

### Step 5: What it means in the picture: angles

Draw an arrow of length 1 pointing east, and another of length 1 turned away from it by some angle. Where does the second one end? Its two coordinates have names. The distance east is the **cosine** of the angle and the distance north is the **sine**.

```text
  0 degrees = 0.00 radians: arrow ends at (+1.00, +0.00), dot with east = +1.00
 60 degrees = 1.05 radians: arrow ends at (+0.50, +0.87), dot with east = +0.50
 90 degrees = 1.57 radians: arrow ends at (+0.00, +1.00), dot with east = +0.00
180 degrees = 3.14 radians: arrow ends at (-1.00, +0.00), dot with east = -1.00
```

That is all cosine and sine are here: the coordinates of an arrow of length 1. As the angle grows and the arrow goes round and round, each one swings smoothly between −1 and 1, which is why plotting them gives a wave.

Angles in code are in **radians**, which measure how far the arrow's tip has travelled round the circle. A half turn is π, about 3.14, and a full turn is 6.28.

Now look at the last column. The dot product of the two arrows *is* the cosine of the angle between them. For arrows of other lengths, both lengths multiply in:

$$a \cdot b = \|a\| \, \|b\| \cos\theta$$

where $$\theta$$ (theta) is the angle. Same direction: cosine 1, the largest it can be. At right angles: 0. Opposite: −1.

### Step 6: Cosine similarity ignores length

There is a flaw in using the dot product as a measure of taste. *John Wick* scores 0.80 against yours, beating *Mad Max*. But part of that is simply that its numbers are bigger. A film scored `[5, 5, 5]` would beat everything without matching anyone in particular.

To compare *direction* only, divide the dot product by both lengths. What is left is $$\cos\theta$$, the **cosine similarity**: 1 if they point the same way, 0 if they have nothing in common, −1 if they are opposite.

```text
Mad Max       dot=0.75  length=0.91  cosine=0.96
John Wick     dot=0.80  length=1.00  cosine=0.93
Notting Hill  dot=0.21  length=1.14  cosine=0.22
```

The order of the top two flips. *John Wick* is the "bigger" film, all action. *Mad Max*, with its trace of comedy, has more nearly the *shape* of your taste.

Neither measure is the right one. Use the dot product when size carries meaning, and cosine when only the mix does.

### Step 7: The shadow: how much of v lies along a direction

One more question you will ask often. Given a direction, how far does a vector reach along it?

Shine a light straight down onto the direction and look at the vector's shadow. Its length is the dot product with the *unit* vector of that direction. The shadow itself is called the **projection**.

Take `[3, 1]` and the diagonal direction `[2, 2]`. The unit vector is `[0.71, 0.71]`, the dot product is 2.83, and the shadow is `[2, 2]`. (That it equals the direction is chance. The direction `[5, 5]` has the same unit vector and gives the same shadow.) Subtract the shadow and `[1, −1]` is left over, at right angles to the direction: its dot product with the shadow is 0. So any vector splits cleanly into *the part along a direction* and *the rest*.

Vectors at right angles are called **orthogonal**. Neither contains any of the other.

Reading a concept out of a language model works like this: find the direction for "French", and measure how far the model's state reaches along it ([Interpretability and Safety](/ai/frontier/interpretability-and-safety/)). [PCA](/ai/ml/clustering-and-pca/) looks for the directions along which the shadows are most spread out.

### Step 8: Thousands of dimensions are roomier than you think

Pick two random arrows on a sheet of paper. They could easily point much the same way. Now pick two random vectors with 768 numbers:

```text
  2 dimensions: typical |cosine| of two random vectors = 0.644
 32 dimensions: typical |cosine| of two random vectors = 0.144
768 dimensions: typical |cosine| of two random vectors = 0.029
```

Almost exactly at right angles, nearly every time. The more numbers there are, the more the accidental agreements and disagreements cancel.

This is useful. It means a space of a few hundred dimensions has room for a vast number of directions that barely interfere with one another, enough for every word and concept a model knows. It also tells you what chance can do. Between random vectors of 3 numbers a cosine of 0.3 is common. Between random vectors of 768 it practically never happens.

Be careful with this yardstick when the vectors come out of a model, because those are not random. They tend to lean in one common direction, and two texts that have nothing to do with each other can have a cosine of 0.6. Before you call a number high, look at what unrelated pairs get.

## What people get wrong

- **"A vector is an arrow."** An arrow is one way to picture a vector with two or three numbers. A vector is the list, and most useful ones have hundreds of entries.
- **"A bigger dot product means more similar."** It means more similar *or* simply bigger. If length should not count, use cosine.
- **"Cosine similarity is the correct measure."** It deliberately throws length away. Sometimes length is the information: how strongly, how confident, how popular.
- **"A dot product of 0 means both vectors are small."** It means they are at right angles. Two enormous vectors can have a dot product of 0.
- **"The dot product is the length of the shadow."** Only if the direction has length 1. Forget to normalise it and the answer is scaled by a number you did not mean.
- **"What works in two dimensions works in a thousand."** The rules carry over. The intuition that two random things often point the same way does not.

## Try it yourself

{% include viz.html type="vector-playground" %}

Drag the sliders to move the two arrows. The green bar lying along `a` is the shadow of `b`.

1. Make the dot product exactly 0. What is the angle between the arrows?
2. Set `b` to (1, 1.5). Then double its length, by doubling both numbers. The dot product doubles. What happens to the cosine?
3. Turn `b` until it points away from `a`. Where does the shadow go, and what sign does the dot product have?
4. Switch to **Add and subtract** and press Play. Predict where `b − a` will be drawn before the last step.

## Build it by hand

**What you will have at the end.** A film recommender that scores films against your taste, with every vector operation written from scratch: length, dot product, cosine and shadow.

**Before you start.** [NumPy for this track](/ai/math/numpy/), builds 1 and 3.

### Build 1: Describe things as vectors

To compare films with a person's taste, both have to be written in the same terms. Each position in the list is a **feature**.

```python
# Each film is a vector: [action, romance, comedy], scored 0 to 1.
films = {
    "Mad Max": np.array([0.9, 0.1, 0.1]),
    "John Wick": np.array([1.0, 0.1, 0.0]),
    "Notting Hill": np.array([0.0, 0.9, 0.7]),
}
you = np.array([0.8, 0.0, 0.3])  # what you like
```

`you` uses the same three positions as every film. That shared layout is what makes everything below meaningful.

### Build 2: The dot product, then length

```python
def dot(a: np.ndarray, b: np.ndarray) -> float:
    """Multiply matching entries, add up."""
    return float(sum(x * y for x, y in zip(a, b)))
```

`zip` pairs the entries up. In NumPy this whole function is `a @ b`, and from the next page on we use that. Length comes for free:

```python
def length(v: np.ndarray) -> float:
    """Pythagoras in any number of dimensions."""
    return math.sqrt(dot(v, v))
```

### Build 3: Combine and measure

```python
print("average of the action films:", (films["Mad Max"] + films["John Wick"]) / 2)
step = films["Notting Hill"] - films["Mad Max"]
print("step from Mad Max to Notting Hill:", np.round(step, 1), "| distance:", round(length(step), 2))
```

NumPy adds and scales entry by entry. The distance is the length of the difference, using the function you just wrote.

```python
print("length of [3, 4]:", length(np.array([3.0, 4.0])), "| same as NumPy:", np.linalg.norm([3.0, 4.0]))
```

`np.linalg.norm` is NumPy's name for length.

### Build 4: Compare directions

```python
def cosine(a: np.ndarray, b: np.ndarray) -> float:
    """Dot product with both lengths divided out. 1 = same direction."""
    return dot(a, b) / (length(a) * length(b))
```

Then score every film both ways:

```python
for name, v in films.items():
    print(f"{name:13s} dot={dot(you, v):.2f}  length={length(v):.2f}  cosine={cosine(you, v):.2f}")
```

Read down the two columns and find the place where the ranking changes.

### Build 5: Angles

```python
for degrees in (0, 60, 90, 180):
    t = math.radians(degrees)
    east, arrow = np.array([1.0, 0.0]), np.array([math.cos(t), math.sin(t)])
    print(f"{degrees:3d} degrees = {t:.2f} radians: arrow ends at ({arrow[0]:+.2f}, {arrow[1]:+.2f}), dot with east = {dot(east, arrow):+.2f}")
```

`math.cos` and `math.sin` take radians, so convert first. The dot product with "east" picks out the arrow's first coordinate, which is the cosine.

### Build 6: Split a vector in two

```python
def shadow(v: np.ndarray, direction: np.ndarray) -> np.ndarray:
    """The part of v that lies along a direction."""
    unit = direction / length(direction)
    return dot(v, unit) * unit
```

Normalise the direction, measure the reach along it, then turn that length back into a vector.

```python
v, d = np.array([3.0, 1.0]), np.array([2.0, 2.0])
along = shadow(v, d)
left_over = v - along
print("along:", along, "| left over:", left_over, "| their dot product:", round(dot(along, left_over), 6))
```

The dot product of the two parts is 0, which is the proof that nothing of the direction is left in the remainder.

### Build 7: Go to high dimensions

```python
rng = np.random.default_rng(0)
for dims in (2, 32, 768):
    pairs = [(rng.normal(0, 1, dims), rng.normal(0, 1, dims)) for _ in range(2000)]
    print(f"{dims:3d} dimensions: typical |cosine| of two random vectors = {np.mean([abs(cosine(a, b)) for a, b in pairs]):.3f}")
```

`rng.normal(0, 1, dims)` makes a random vector. The average size of the cosine falls from 0.64 to 0.03.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
average of the action films: [0.95 0.1  0.05]
step from Mad Max to Notting Hill: [-0.9  0.8  0.6] | distance: 1.35
length of [3, 4]: 5.0 | same as NumPy: 5.0
Mad Max       dot=0.75  length=0.91  cosine=0.96
John Wick     dot=0.80  length=1.00  cosine=0.93
Notting Hill  dot=0.21  length=1.14  cosine=0.22
  0 degrees = 0.00 radians: arrow ends at (+1.00, +0.00), dot with east = +1.00
 60 degrees = 1.05 radians: arrow ends at (+0.50, +0.87), dot with east = +0.50
 90 degrees = 1.57 radians: arrow ends at (+0.00, +1.00), dot with east = +0.00
180 degrees = 3.14 radians: arrow ends at (-1.00, +0.00), dot with east = -1.00
along: [2. 2.] | left over: [ 1. -1.] | their dot product: 0.0
  2 dimensions: typical |cosine| of two random vectors = 0.644
 32 dimensions: typical |cosine| of two random vectors = 0.144
768 dimensions: typical |cosine| of two random vectors = 0.029
```

The two parts of `[3, 1]` must add back up to it.

**Break it on purpose.** In `shadow`, change `unit = direction / length(direction)` to `unit = direction` and run it again. These lines change:

```text
along: [16. 16.] | left over: [-13. -15.] | their dot product: -448.0
```

The "shadow" of `[3, 1]` is now `[16, 16]`, far longer than the vector that cast it, and the leftover is no longer at right angles. This is a real and common bug. It gives no error, and the results look plausible until you check the dot product.

### Take it further

- Add a fourth feature (say, "scary") to every film and to `you`. Nothing else in the program should need to change. Why not?
- Give the program ten films of your own and print the three with the highest cosine. That is a search engine.
- Real recommenders learn the film vectors from viewing data instead of typing them in. [Embeddings](/ai/neural-networks/embeddings/) builds vectors that way.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
dot(a, b):
    total = 0
    for each position i: total = total + a[i] * b[i]
    return total

length(v):     return square root of dot(v, v)
distance(a, b): return length(a - b)
cosine(a, b):  return dot(a, b) / (length(a) * length(b))

shadow(v, direction):
    unit = direction / length(direction)
    return dot(v, unit) * unit
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Vectors: combine them, measure them, compare them, and take shadows."""
import math
import numpy as np

# Each film is a vector: [action, romance, comedy], scored 0 to 1.
films = {
    "Mad Max": np.array([0.9, 0.1, 0.1]),
    "John Wick": np.array([1.0, 0.1, 0.0]),
    "Notting Hill": np.array([0.0, 0.9, 0.7]),
}
you = np.array([0.8, 0.0, 0.3])  # what you like

def dot(a: np.ndarray, b: np.ndarray) -> float:
    """Multiply matching entries, add up."""
    return float(sum(x * y for x, y in zip(a, b)))

def length(v: np.ndarray) -> float:
    """Pythagoras in any number of dimensions."""
    return math.sqrt(dot(v, v))

def cosine(a: np.ndarray, b: np.ndarray) -> float:
    """Dot product with both lengths divided out. 1 = same direction."""
    return dot(a, b) / (length(a) * length(b))

def shadow(v: np.ndarray, direction: np.ndarray) -> np.ndarray:
    """The part of v that lies along a direction."""
    unit = direction / length(direction)
    return dot(v, unit) * unit

def main() -> None:
    print("average of the action films:", (films["Mad Max"] + films["John Wick"]) / 2)
    step = films["Notting Hill"] - films["Mad Max"]
    print("step from Mad Max to Notting Hill:", np.round(step, 1), "| distance:", round(length(step), 2))
    print("length of [3, 4]:", length(np.array([3.0, 4.0])), "| same as NumPy:", np.linalg.norm([3.0, 4.0]))

    for name, v in films.items():
        print(f"{name:13s} dot={dot(you, v):.2f}  length={length(v):.2f}  cosine={cosine(you, v):.2f}")

    for degrees in (0, 60, 90, 180):
        t = math.radians(degrees)
        east, arrow = np.array([1.0, 0.0]), np.array([math.cos(t), math.sin(t)])
        print(f"{degrees:3d} degrees = {t:.2f} radians: arrow ends at ({arrow[0]:+.2f}, {arrow[1]:+.2f}), dot with east = {dot(east, arrow):+.2f}")

    v, d = np.array([3.0, 1.0]), np.array([2.0, 2.0])
    along = shadow(v, d)
    left_over = v - along
    print("along:", along, "| left over:", left_over, "| their dot product:", round(dot(along, left_over), 6))

    rng = np.random.default_rng(0)
    for dims in (2, 32, 768):
        pairs = [(rng.normal(0, 1, dims), rng.normal(0, 1, dims)) for _ in range(2000)]
        print(f"{dims:3d} dimensions: typical |cosine| of two random vectors = {np.mean([abs(cosine(a, b)) for a, b in pairs]):.3f}")

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
average of the action films: [0.95 0.1  0.05]
step from Mad Max to Notting Hill: [-0.9  0.8  0.6] | distance: 1.35
length of [3, 4]: 5.0 | same as NumPy: 5.0
Mad Max       dot=0.75  length=0.91  cosine=0.96
John Wick     dot=0.80  length=1.00  cosine=0.93
Notting Hill  dot=0.21  length=1.14  cosine=0.22
  0 degrees = 0.00 radians: arrow ends at (+1.00, +0.00), dot with east = +1.00
 60 degrees = 1.05 radians: arrow ends at (+0.50, +0.87), dot with east = +0.50
 90 degrees = 1.57 radians: arrow ends at (+0.00, +1.00), dot with east = +0.00
180 degrees = 3.14 radians: arrow ends at (-1.00, +0.00), dot with east = -1.00
along: [2. 2.] | left over: [ 1. -1.] | their dot product: 0.0
  2 dimensions: typical |cosine| of two random vectors = 0.644
 32 dimensions: typical |cosine| of two random vectors = 0.144
768 dimensions: typical |cosine| of two random vectors = 0.029
```

*John Wick* wins on the dot product, 0.80 to 0.75, because its numbers are bigger. *Mad Max* wins on cosine, 0.96 to 0.93, because its shape is closer to yours. The angle table shows the dot product of two unit arrows is the cosine. The last three lines show random vectors drifting towards right angles as the dimension grows.

## Where it shows up

- **Embeddings.** Words, images and users become vectors; "similar" is cosine ([Embeddings](/ai/neural-networks/embeddings/)). Vector databases are indexes over dot products.
- **A neuron** is a dot product of inputs with weights, plus a bias ([From Perceptron to Neural Network](/ai/neural-networks/perceptron-to-mlp/)).
- **Attention** scores each pair of tokens with a dot product ([Attention](/ai/transformers/attention/)).
- **Retrieval** ranks documents by the cosine between a question's vector and each document's ([Retrieval-augmented Generation](/ai/llms/retrieval-augmented-generation/)).

## Limits

- A hand-made vector is only as good as the scales you chose. The point of deep learning is that the network *learns* the scales.
- A dot product treats every dimension as equally important and independent of the rest. If two of your features say the same thing, that thing counts twice.
- One number cannot say *why* two vectors agree. Look at the individual products for that.

## Check yourself

<details class="check">
<summary>Your taste is <code>[0.8, 0.0, 0.3]</code>. A film is <code>[0.5, 1.0, 1.0]</code>. What is the dot product, and which quality contributed nothing?</summary>
<p><code>0.8 × 0.5 + 0.0 × 1.0 + 0.3 × 1.0 = 0.70</code>. Romance contributed nothing: the film is full of it, and you score it zero.</p>
</details>

<details class="check">
<summary>What are the length of <code>[6, 8]</code> and the unit vector in its direction?</summary>
<p>√(36 + 64) = 10, so the unit vector is <code>[0.6, 0.8]</code>.</p>
</details>

<details class="check">
<summary>You double every number in a film's vector. What happens to its dot product with your taste, and to its cosine?</summary>
<p>The dot product doubles. The cosine does not change, because the direction is the same and cosine divides the length out.</p>
</details>

<details class="check">
<summary>Two unit vectors have a dot product of 0.5. What is the angle between them?</summary>
<p>60 degrees. For unit vectors the dot product is the cosine of the angle, and the table in Step 5 has 0.5 at 60 degrees.</p>
</details>

<details class="check">
<summary>Two documents' vectors, 768 numbers each, have a cosine of 0.25. Is that a coincidence?</summary>
<p>No, random vectors that long typically have a cosine of about 0.03 in size. But it does not show that the documents are about the same thing. A model's vectors tend to lean in one common direction, so unrelated texts can have 0.6. Compare 0.25 with what pairs of unrelated documents get.</p>
</details>
