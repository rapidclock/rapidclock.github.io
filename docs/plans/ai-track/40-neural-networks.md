# Section 4: neural networks

Eight pages. N1 to N3 are the core: what a network is, how it learns, how
training behaves in practice. N4 (vision) is a side branch that also
introduces residual connections, which the transformer needs. N5 gives words
their vectors. N6 to N8 are the recurrent path: a network with a memory, the
gated cells that fixed its forgetting (LSTM and GRU), and the stacked,
bidirectional and encoder-decoder arrangements that set up the exact problem
attention solves in section 5. N9 (generative adversarial networks) is a
leaf: two networks trained against each other, the first widely successful
way to generate images, and the source of the adversarial loss still used
inside other models.

---

## N1. From perceptron to neural network

| Field | Value |
| --- | --- |
| URL | `/ai/neural-networks/perceptron-to-mlp/` |
| Level, time | Beginner, 20 min |
| Builds on | L3 |
| Leads to | N2, N5 |
| Program | `code/n1_perceptron_mlp.py` |
| Visual | `neuron-playground` (tier 1) |
| Papers | `rosenblatt-1958`, `minsky-1969` |
| Description | One artificial neuron draws one straight line. Watch it learn AND, fail at XOR, and then see how a second layer of neurons fixes the problem and what that buys in general. |

### The problem

Logistic regression draws a single straight boundary. Many patterns are not
separable by one line. The smallest example: XOR, "one or the other but not
both". Plot its four cases on a square and the two "yes" corners sit
diagonally opposite. No single line puts them on one side. This tiny problem
stalled neural-network research for over a decade.

### Building the idea

**Step 1: the neuron.** Inputs, each multiplied by a weight, summed with a
bias, then passed through an **activation function**. With a hard threshold
("fire if the sum is positive") it is the 1958 **perceptron**. With a sigmoid
it is logistic regression. Loosely inspired by biological neurons; do not
lean on the analogy.

**Step 2: the perceptron learning rule.** Show an example. If the output is
right, do nothing. If it should have fired and did not, add the input to the
weights; if it fired and should not have, subtract it. In the program this
learns AND and OR in a handful of passes, and Rosenblatt proved it always
succeeds when a separating line exists.

**Step 3: XOR.** Run the same rule on XOR and it never settles: two mistakes
remain however long you train. Minsky and Papert's 1969 book proved such
limits rigorously. Funding and interest collapsed, the first "AI winter" for
neural networks.

**Step 4: two lines solve it.** XOR is "at least one input is on" AND NOT
"both inputs are on". Each of those is a single line. So use two neurons to
compute them, and a third neuron to combine their outputs. The two middle
neurons form a **hidden layer**. In the program, with weights set by hand, the
hidden layer maps the four corners to `[0,0], [1,0], [1,0], [1,1]`, and in
that new space one line does separate the classes.

**Step 5: what a hidden layer does in general.** It re-describes the input in
new coordinates, features the network invents for itself, in which the
problem is easier. Stack layers and each re-describes the previous one's
output. On images, early layers find edges, later ones textures, then parts,
then objects. This is the "deep" in deep learning, and it is what removed the
need for the hand-made features of section 3.

**Step 6: the activation must bend.** Stack two layers with no activation in
between and you get a matrix times a matrix, which is just another matrix: one
straight line again. The non-linear step between layers is what makes depth
matter. Modern networks use **ReLU**, `max(0, x)`: zero for negative inputs,
unchanged for positive. It is cheap and its slope does not vanish for positive
inputs.

**Step 7: anything can be approximated, in principle.** A network with one
hidden layer and enough neurons can approximate any continuous function (the
universal approximation theorem). That says a solution exists. It says
nothing about how to find the weights. For XOR we set them by hand; for a
million weights you need the next page.

### Pseudocode

```text
neuron(x, w, b):
    return activation(dot(w, x) + b)

perceptron_update(x, target, w, b):
    error = target - neuron(x, w, b)        # -1, 0 or +1
    w = w + error * x
    b = b + error

network(x):
    hidden = [neuron(x, w, b) for each hidden neuron]
    return neuron(hidden, w_out, b_out)
```

### The papers

`rosenblatt-1958`, "The Perceptron: A Probabilistic Model for Information
Storage and Organization in the Brain".

- **The idea.** A machine that learns to classify by adjusting connection
  strengths from examples, instead of being programmed. He built it in
  hardware (the Mark I Perceptron) to recognise simple shapes.
- **What to read.** The introduction; the rest is in the vocabulary of 1950s
  psychology. Read it for the ambition.
- **What it changed.** It started the field, and the press coverage ("the
  embryo of an electronic computer that will be able to walk, talk, see") set
  the pattern for AI hype cycles.

`minsky-1969`, *Perceptrons*.

- **The idea.** A rigorous analysis of what single-layer perceptrons can and
  cannot compute. XOR and connectedness cannot be done.
- **What it changed.** It was read as "neural networks are a dead end". The
  authors knew multi-layer networks escaped the limits; what was missing was a
  way to train them. That arrived in 1986 (next page).

### Try it yourself: `neuron-playground`

Stage 680×380. Left: the unit square with four corner points labelled by a
target function. Right: a diagram of the network with weights on the edges.

- **One neuron mode.** Sliders for `w1`, `w2`, `b` (live); the decision line
  is a `path`, the positive side shaded. Presets AND, OR, NAND, XOR. "Train"
  plays the perceptron rule: each frame shows one example, the error, and the
  line jumping. On XOR the line keeps jumping; a panel counts mistakes and
  never reaches zero, and after 30 steps the caption explains why.
- **Hidden layer mode.** Two hidden neurons, each drawing its own line on the
  left (amber and rose). A second small plot shows the four points in
  hidden-layer coordinates, where the output neuron's single line (teal)
  separates them. Sliders for all nine parameters; a "Solve XOR" preset sets
  them to the program's values.
- Panel: mistakes out of 4.

Things to try: solve AND by hand with three sliders; convince yourself XOR
cannot be done with one neuron; in hidden mode, move one hidden line and watch
the points move in the right-hand plot.

### Build it by hand

The full section is written out in
[build-by-hand/n1-perceptron.md](build-by-hand/n1-perceptron.md) and goes on
the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** a single artificial neuron that learns AND and OR
  from its mistakes, fails on XOR, and a two-layer network, wired by hand,
  that solves it.
- **Before starting:** L3. [NumPy for this track](build-by-hand/m0-numpy.md),
  builds 3 and 6.
- **The builds:**
  1. A neuron that fires or does not
  2. Learn from mistakes
  3. Three problems
  4. Why XOR fails, and the fix
- **Check it:** the program's full output, then one deliberate bug
  (`w += error * x` becomes `w -= error * x`) with the output it really
  produces.
- **Take it further:** 3 exercises.

### In code

`n1_perceptron_mlp.py`: AND and OR learned with zero mistakes, XOR stuck at
two; then the hand-wired hidden layer producing `[0, 1, 1, 0]`.

### Where it shows up

- **Every neural network** is layers of this unit. A transformer's
  feed-forward block is a two-layer network of exactly this kind.
- **The perceptron update** survives as online learning in large-scale linear
  classifiers.

### Limits

- A hidden layer makes the problem solvable; it does not say how to learn the
  weights. The perceptron rule only works for the last layer.
- A hard threshold has slope zero almost everywhere, so gradient descent has
  nothing to follow. Smooth activations fix that.

### Check yourself

- *Why can a single neuron not compute XOR?* Its decision boundary is one
  straight line, and no line separates diagonally opposite corners.
- *What would happen to a ten-layer network if you removed every activation
  function?* It would collapse to a single linear layer: the product of ten
  matrices is one matrix.
- *In the XOR solution, what does each hidden neuron detect?* One detects "at
  least one input is on", the other "both are on". The output fires for the
  first and not the second.

---

## N2. Backpropagation

| Field | Value |
| --- | --- |
| URL | `/ai/neural-networks/backpropagation/` |
| Level, time | Intermediate, 25 min |
| Builds on | N1, M2, M5 |
| Leads to | N3, N6, T4, T6 |
| Program | `code/n2_backprop.py` |
| Visual | `backprop-graph` (tier 1) |
| Paper | `rumelhart-1986` |
| Description | The algorithm that makes deep learning possible: compute, for every weight in a network, how the error would change if that weight changed, in one backward sweep. Build a working version in 60 lines. |

### The problem

A network has a million weights and one loss. Gradient descent needs the
slope of the loss with respect to each weight. Estimating each by nudging
costs one full run of the network per weight: a million runs per step. You
need all million slopes for roughly the price of one run.

### Building the idea

**Step 1: a network is a pipeline of tiny operations.** Break any computation
into additions, multiplications and simple functions. Draw each as a node,
with arrows from inputs to outputs. This is a **computation graph**. Example:
`L = (a × b + c)²` is a multiply, an add, a square.

**Step 2: forward pass.** Push numbers left to right. With `a = 2, b = −3,
c = 10`: `a × b = −6`, plus `c` is 4, squared is 16.

**Step 3: every operation knows its local slope.** For an add, nudging either
input nudges the output equally: slope 1 each. For a multiply `a × b`,
nudging `a` moves the output by `b`, and nudging `b` moves it by `a`. For a
square of `u`, the slope is `2u`. These are small facts about single
operations, nothing about the network.

**Step 4: backward pass.** Start at the output: the slope of `L` with respect
to itself is 1. Walk the graph right to left. At each node, multiply the
slope arriving from the right by the node's local slope and hand the result
to each input. That is the chain rule from M2, applied one gear at a time.
Result: `dL/dc = 8`, `dL/da = −24`, `dL/db = 16`. Each number says how `L`
moves per unit of that input.

**Step 5: when a value is used twice, add.** If a number feeds two different
operations, it receives a slope from each and they sum. That is the only
other rule.

**Step 6: why it is fast.** One backward sweep visits each node once and
reuses the slopes already computed downstream. The cost is about the same as
the forward pass, whether the network has ten weights or ten billion.

**Step 7: the engine.** Make each number an object that remembers which
numbers produced it and how to pass a slope back to them. Build the
computation with ordinary arithmetic; call `backward()` on the result. The
program's `Value` class does this in 60 lines, and PyTorch's autograd is the
same idea with arrays in place of single numbers.

**Step 8: learning.** Forward pass to get the loss; backward pass to get
every weight's slope; step each weight against its slope (M5); repeat. The
program trains a 2-4-1 network on XOR this way: the loss falls from 4.4 to
0.006 in 500 passes, with no weights set by hand.

### Pseudocode

```text
forward:
    for each node in order from inputs to output:
        node.value = apply node's operation to its inputs' values

backward:
    output.grad = 1
    for each node in reverse order:
        for each input of node:
            input.grad += node.grad * (local slope of node with respect to input)

train:
    repeat:
        forward; backward
        for each weight: weight.value -= learning_rate * weight.grad
        reset all grads to 0
```

### The paper

`rumelhart-1986`, "Learning representations by back-propagating errors".

- **The problem they had.** Everyone knew hidden layers were needed (previous
  page) and nobody had a practical, convincing way to train them.
- **The idea.** Apply the chain rule backwards through the layers to get each
  hidden weight's share of the blame. They then showed the hidden units
  discovering useful features on their own, for example learning family
  relationships from examples.
- **What to read.** All of it: four pages in *Nature*, clear and short.
- **What it changed.** It ended the first neural-network winter. The method
  had been derived earlier (Linnainmaa 1970, Werbos 1974); this paper made the
  field believe it. Every network on this track is trained with it.

### Try it yourself: `backprop-graph`

Stage 720×380. A computation graph laid out left to right: input nodes
(rectangles), operation nodes (circles labelled `×`, `+`, `²`, `tanh`), edges
carrying two numbers each, the value above (forward) and the gradient below
(backward).

- Scenarios: "A small expression" (`L = (a × b + c)²`), "One neuron"
  (`tanh(w1·x1 + w2·x2 + b)` with a squared-error loss), "A value used twice"
  (`L = a × a + a`).
- Fields: the input values, editable.
- Frames, forward: nodes light amber one at a time and values appear.
  Frames, backward: starting from the output, each node lights rose; the
  caption spells out the multiplication: "The add passes its gradient through
  unchanged, so `a × b` receives 8." Gradients appear under edges.
- Final frames in "One neuron": apply one gradient-descent step and re-run
  the forward pass to show the loss dropped.
- Panel: loss; in the last scenario, the two contributions to `a`'s gradient
  shown separately then summed.

Things to try: predict each gradient before stepping; set `b = 0` in the first
scenario and explain why `dL/da` becomes 0; in "A value used twice", check the
answer against the formula `2a + 1`.

### Build it by hand

The full section is written out in
[build-by-hand/n2-backpropagation.md](build-by-hand/n2-backpropagation.md) and
goes on the page as it stands, between "Try it yourself" and "In code". Every
code fragment in it is cut from this page's program.

- **The reader ends with:** a sixty-line engine that computes the gradient of
  any expression built from add, multiply and tanh, and a neural network that
  learns XOR with it.
- **Before starting:** M2 (the chain rule) and M5.
- **The builds:**
  1. A number that remembers where it came from
  2. Teach each operation its own derivative
  3. Run the chain rule backwards
  4. Check it by hand
  5. Build a network out of Values
  6. Train it
- **Check it:** the program's full output, then one deliberate bug
  (`self.grad += other.data * out.grad` becomes
  `self.grad += self.data * out.grad`) with the output it really produces.
- **Take it further:** 5 exercises.

### In code

`n2_backprop.py`: first the hand-checkable expression (16, −24, 16, 8), then
XOR training. Mention the honest caveat in the text: with a different random
start (seed 4) the same code gets stuck at a loss of 4.0 with one corner
wrong. Initialisation matters, which is where the next page begins.

### Where it shows up

- **Every deep-learning framework.** `loss.backward()` in PyTorch is this
  algorithm.
- **Beyond neural networks:** differentiable physics simulators, rendering,
  and probabilistic programming all use reverse-mode automatic
  differentiation.

### Limits

- Needs every operation to have a slope. Sampling a token or calling a tool
  does not, which is why reinforcement learning uses other estimators.
- Stores every intermediate value until the backward pass: memory grows with
  depth and sequence length.
- Long chains of multiplications shrink or blow up gradients (N6).
- Nothing like it has been found in the brain; it is engineering, not
  neuroscience.

### Check yourself

- *In `L = (a × b + c)²` with `a = 2, b = −3, c = 10`, why is `dL/da`
  negative?* Raising `a` makes `a × b` more negative (because `b` is
  negative), which lowers the sum and so lowers its square.
- *A weight's value feeds three different neurons. How is its gradient
  computed?* Each of the three paths sends back a gradient; they are added.
- *Why does the backward pass cost about as much as the forward pass?* It
  visits each operation once and does a constant amount of work there.
- *Why must gradients be reset to zero before each backward pass?* They
  accumulate by addition; without a reset, this step's slopes would be mixed
  with the previous step's.

---

## N3. Training in practice

| Field | Value |
| --- | --- |
| URL | `/ai/neural-networks/training-in-practice/` |
| Level, time | Intermediate, 20 min |
| Builds on | N2, L1 |
| Leads to | N4 |
| Program | `code/n3_training.py` |
| Visual | `training-curves` (tier 1) |
| Papers | `srivastava-2014`, `kingma-2014` |
| Description | Backpropagation gives you gradients; getting a network to train well takes a handful of habits. Mini-batches, sensible starting weights, watching two loss curves, and knowing when to stop. |

### The problem

The XOR network on the last page sometimes trained and sometimes got stuck,
depending on a random seed. Scale that up to millions of weights and the
question becomes practical: what do people do so that training works
reliably, and how do they know when it has gone wrong?

### Building the idea

**Step 1: the training loop.** Shuffle the data. Take a **mini-batch** (say
32 examples), run forward, compute the loss, run backward, update the
weights. One pass over all the data is an **epoch**. Repeat for many epochs.

**Step 2: start with the right-sized random weights.** All zeros: every neuron
in a layer computes the same thing and receives the same gradient, so they
never differ. Too large: activations saturate or explode. The fix is to scale
the random starting weights by the number of inputs to the layer (for ReLU,
standard deviation `sqrt(2 / inputs)`, called He initialisation), so the
signal keeps roughly the same size as it passes through each layer.

**Step 3: watch two curves.** Plot the loss on the training set and on a
held-out **validation** set after every epoch. Both falling: keep going.
Training falling, validation rising: the network has started memorising
(L1). In the program, validation loss bottoms out at epoch 362 and then
climbs from 0.19 to 0.25 while training loss keeps dropping to 0.03.

**Step 4: stop early.** Keep the weights from the epoch with the best
validation loss. **Early stopping** is the cheapest regulariser there is.

**Step 5: other ways to resist memorising.** **Weight decay**: shrink every
weight slightly at each step, so only weights that keep earning their place
stay large. **Dropout**: during training, switch off a random fraction of
neurons on each step, so the network cannot rely on any single one; at test
time use them all. **More data**, real or augmented (flipped, cropped,
paraphrased), beats all of them.

**Step 6: keep signals well-scaled inside the network.** **Normalisation**
layers rescale activations to a standard range as they flow, which lets you
use higher learning rates and deeper stacks. Batch normalisation is common in
vision; transformers use **layer normalisation**, which you will meet in T4.

**Step 7: the optimiser and its one important knob.** Use Adam (M5). Try
learning rates a factor of three apart (0.0001, 0.0003, 0.001, 0.003) and pick
by validation loss. It matters more than any other setting. Large models also
warm the rate up from zero over the first steps and decay it later; that is
all this track says about schedules.

**Step 8: a debugging order.** First make the network overfit a tiny batch (if
it cannot memorise 8 examples, there is a bug). Then train on everything and
watch both curves. Then regularise only if the gap between them demands it.

### Pseudocode

```text
initialise weights at random, scaled by layer size
best = infinity
for each epoch:
    shuffle the training data
    for each mini-batch:
        loss = forward(batch)
        gradients = backward(loss)
        update weights with the optimiser
    val = loss on the validation set
    if val < best:
        best = val; save the weights
    else if val has not improved for `patience` epochs:
        stop
restore the saved weights
```

### The papers

`srivastava-2014`, "Dropout: A Simple Way to Prevent Neural Networks from
Overfitting".

- **The idea.** Randomly silence neurons during training. Each step trains a
  different thinned network; at test time you get, in effect, the average of
  them all, which is the ensemble idea from random forests (L5) at no extra
  cost.
- **What to read.** Sections 1, 2 and 4; figure 1 is the whole idea.

`kingma-2014`, "Adam: A Method for Stochastic Optimization".

- **The idea.** Keep a running average of each parameter's gradient
  (momentum) and of its squared gradient (scale), and divide one by the root
  of the other. Each parameter gets its own effective step size.
- **What to read.** Algorithm 1 on page 2. Skip the convergence proof.
- **What it changed.** It became the default optimiser. Its variant AdamW
  trains essentially every LLM.

### Try it yourself: `training-curves`

Stage 720×400. Left: the two-spiral dataset with the network's decision
regions drawn as a `cell` grid (probability shading) that updates through
training. Right: training and validation loss curves growing as `path`s, with
a marker at the best validation epoch.

- The module trains a small network (2-16-16-1, ReLU) in JavaScript with the
  seeded RNG and records a frame every few epochs. Keep it under a second.
- Fields: learning rate (Too low 0.001, Good 0.03, Too high 1.0), hidden
  width (4, 16, 64), label noise (0%, 15%, 30%), weight decay (off, on),
  initialisation (Scaled, All zeros, Too large).
- Captions describe what the curves say: "Validation loss has risen for 40
  epochs while training loss keeps falling: the network is fitting the noisy
  labels."
- Panel: epoch, training loss, validation loss, best epoch.

Things to try: "All zeros" (nothing learns: explain why); learning rate "Too
high" (loss jumps around or diverges); noise 30% with width 64 (clear
overfitting), then turn on weight decay; width 4 (underfits: the boundary
cannot curl enough).

### Getting the data ready

- **Standardise the inputs** (D1). Networks train poorly when inputs are far from the range −1 to 1; the program divides its coordinates by 3.5 for this reason.
- **Shuffle every epoch.** If the rows arrive sorted by class, each batch pushes the weights in one direction and training oscillates.
- **Feed mini-batches.** A **mini-batch** is a small random group of rows used for one update. Sizes of 16 to 256 are typical: large enough for a steady gradient, small enough for many updates per pass.
- **Hold out a validation set** before training starts. Early stopping on this page depends on it, and it must not overlap the test set.
- **More data beats a cleverer network.** If the training curve and the validation curve are far apart, collect more examples or augment them (N4) before adding layers.

### Build it by hand

The full section is written out in
[build-by-hand/n3-training.md](build-by-hand/n3-training.md) and goes on the
page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** a real training run: a network with two hidden
  layers and a hand-written backward pass, mini-batches, a validation set, and
  the moment where more training starts to hurt.
- **Before starting:** N2 and L1. [NumPy for this
  track](build-by-hand/m0-numpy.md), builds 4, 6 and 7.
- **The builds:**
  1. A problem that needs a network
  2. The network and its forward pass
  3. The backward pass, by hand
  4. Measure on data it did not train on
  5. Realistic data: small and noisy
  6. The training loop
- **Check it:** the program's full output, then one deliberate bug
  (`self.W = [rng.normal(0, np.sqrt(2 / a), (a, b)) for a, b in zip(sizes, sizes[1:])]`
  becomes `self.W = [np.zeros((a, b)) for a, b in zip(sizes, sizes[1:])]`)
  with the output it really produces.
- **Take it further:** 4 exercises.

### In code

`n3_training.py`: a NumPy network with manual backward pass, mini-batches of
32, He initialisation, 100 noisy training points, a clean validation set.
Follow it with this non-running fragment so the reader sees the same loop in
the tool they will actually use:

```python
# The same loop in PyTorch (not run on this site).
model = torch.nn.Sequential(
    torch.nn.Linear(2, 64), torch.nn.ReLU(),
    torch.nn.Linear(64, 64), torch.nn.ReLU(),
    torch.nn.Linear(64, 1))
optimizer = torch.optim.AdamW(model.parameters(), lr=1e-3, weight_decay=0.01)
for x, y in loader:                      # mini-batches
    loss = torch.nn.functional.binary_cross_entropy_with_logits(model(x)[:, 0], y)
    optimizer.zero_grad()                # reset gradients
    loss.backward()                      # backpropagation
    optimizer.step()                     # update
```

### Where it shows up

- **Every training run**, from a laptop experiment to a frontier LLM, is this
  loop. The dashboards engineers watch (Weights & Biases, TensorBoard) are
  the two curves.
- **Fine-tuning** (G3) is the same loop with a small learning rate and early
  stopping.

### Limits

- Much of this is craft backed by experiment, not theory. Defaults change
  every few years.
- Validation loss only guards against the overfitting your validation set can
  detect.
- At LLM scale a single run costs millions, so you cannot try many settings.
  Small-scale experiments and scaling rules stand in.

### Check yourself

- *Why does initialising every weight to zero prevent learning in a hidden
  layer?* All neurons compute the same output and get the same gradient, so
  they stay identical forever: the layer behaves like a single neuron.
- *Training loss 0.03, validation loss rising. Name two things to try.* Stop
  earlier (keep the best checkpoint); add weight decay or dropout; get more
  data; shrink the model.
- *Your network cannot fit even eight training examples. Is this an
  overfitting problem?* No. It is a bug or a far too low learning rate. A
  working network can always memorise eight examples.
- *What does dropout have in common with a random forest?* Both average many
  differently-perturbed models so their individual errors cancel.

---

## N4. Convolutional networks

| Field | Value |
| --- | --- |
| URL | `/ai/neural-networks/convolutional-networks/` |
| Level, time | Intermediate, 20 min |
| Builds on | N3 |
| Leads to | F4 |
| Program | `code/n4_cnn.py` |
| Visual | `convolution` (tier 1) |
| Papers | `lecun-1998`, `krizhevsky-2012`, `he-2015` |
| Description | Images have structure a plain network ignores: nearby pixels belong together and a cat is a cat anywhere in the frame. Convolutions build that in, and the 2012 result that used them started the deep-learning era. |

### The problem

Feed a 224×224 colour photo to a fully connected layer of 64 neurons and you
need 9.6 million weights for that one layer, and the network must learn "an
edge at the top left" and "an edge at the bottom right" as unrelated facts.
Shift the photo by two pixels and, to the network, it is a different input.

### Building the idea

**Step 1: a filter is a small pattern detector.** Take a 3×3 grid of weights.
Lay it over a 3×3 patch of the image, multiply matching entries, and add: a
dot product (M1). The result is large when the patch looks like the filter.
A filter with −1 down the left column and +1 down the right responds to a
dark-to-bright vertical edge.

**Step 2: slide it everywhere.** Compute that dot product at every position.
The grid of results is a **feature map**: a picture of where the pattern
occurs. This sliding dot product is a **convolution**.

**Step 3: two things you get for free.** **Weight sharing**: the same nine
weights are reused at every position, so the layer has 1,728 weights instead
of 9.6 million. **Translation equivariance**: move the edge in the image and
the response moves with it, as the program shows. The network learns a
pattern once and finds it anywhere.

**Step 4: many filters, then stack.** A layer learns dozens of filters, each
producing its own feature map. The next layer's filters look at patches of
those maps, so they detect combinations: edges into corners, corners into
shapes, shapes into parts. Nobody designs the filters; backpropagation finds
them.

**Step 5: shrink as you go.** **Pooling** (keep the largest value in each 2×2
block) or striding (slide the filter two steps at a time) halves the map. The
network trades position detail for a wider field of view until, at the end, a
small vector summarises the whole image for a classifier.

**Step 6: 2012, the turning point.** AlexNet, a convolutional network with
eight layers trained on two gaming GPUs, entered the ImageNet contest (1.2
million images, 1,000 categories) and cut the error rate from 26% to 15%.
The ingredients were not new: LeCun's networks read cheques in the 1990s.
What was new was enough labelled data, enough compute, ReLU and dropout.
Within two years nearly all of computer vision had switched.

**Step 7: residual connections.** Going deeper should help, yet networks past
about 20 layers trained *worse*: gradients faded on the long path back.
ResNet (2015) added a shortcut around each pair of layers: the output is
`x + f(x)`, so each block only learns a correction to its input, and the
gradient has an unobstructed route backwards through the additions. Networks
of 152 layers then trained easily. Remember this: **the transformer is built
on the same shortcut** (T4).

### Pseudocode

```text
convolve(image, filter):
    for each position (r, c) where the filter fits:
        output[r, c] = sum(image patch at (r, c) * filter)
    return output

conv_network(image):
    x = image
    for each stage:
        x = relu(convolve x with each of the stage's filters)
        x = pool(x)
    return classifier(flatten(x))

residual_block(x):
    return x + layers(x)
```

### The papers

`lecun-1998`, "Gradient-Based Learning Applied to Document Recognition".

- **The idea.** LeNet-5: convolution, pooling, convolution, pooling, then
  dense layers, trained end to end by backpropagation to read handwritten
  digits. It ran in production reading cheques.
- **What to read.** Section II and figure 2. The paper is 46 pages; that
  figure is the architecture every CNN still follows.

`krizhevsky-2012`, "ImageNet Classification with Deep Convolutional Neural
Networks" (AlexNet).

- **The problem they had.** Computer vision relied on hand-engineered
  features and had plateaued.
- **The idea.** The same recipe as LeNet, much bigger, on GPUs, with ReLU and
  dropout.
- **What to read.** Sections 3 and 4 and figure 3, which shows the filters
  the first layer learned: edges and colour blobs, unprompted.
- **What it changed.** It began the deep-learning era. GPUs became the
  hardware of AI.

`he-2015`, "Deep Residual Learning for Image Recognition" (ResNet).

- **The idea.** Let each block learn a residual, `f(x)`, added to its input.
- **What to read.** Sections 1 and 3.1 to 3.3, and figure 2.
- **What it changed.** Depth stopped being a barrier. Residual connections
  are in every modern architecture, including all transformers.

### Try it yourself: `convolution`

Stage 720×380. Left: an 8×8 greyscale image as `cell`s. Middle: a 3×3 filter
with its nine weights. Right: the 6×6 feature map filling in.

- Frames: an amber 3×3 window slides across the image; for each position the
  caption shows the dot product and the output cell fills (diverging colour
  ramp: positive, zero, negative).
- Fields: image preset (Vertical edge, Horizontal edge, Diagonal, Small
  square, Noise) or click cells to paint; filter preset (Vertical edge,
  Horizontal edge, Blur, Sharpen) or edit the nine numbers; "Shift image one
  pixel" action; "Then max-pool 2×2" action adds a pooled 3×3 map.
- Panel: weights in this layer versus a dense layer for the same input.

Things to try: apply the vertical-edge filter to a horizontal edge (no
response); shift the image and watch the feature map shift; paint a pattern
and design a filter that finds it.

### Getting the data ready

- **One size, one scale.** Resize or crop every image to the size the network expects, scale pixel values from 0 to 255 down to 0 to 1, then subtract the mean and divide by the spread of each colour channel, computed on the training images.
- **Invent variation that does not change the label.** Flip the image left to right, crop it slightly off-centre, shift its brightness. A cat is still a cat. Creating extra training examples this way is **data augmentation**, and it is the cheapest accuracy available in vision. Do not flip digits or text.
- **Check the labels.** Large image sets contain a few percent of wrong labels. Looking at the examples the network gets most wrong finds them quickly.
- **Split by source.** Frames from one video, or photos of one patient, go on the same side of the split.

### Build it by hand

The full section is written out in
[build-by-hand/n4-convolution.md](build-by-hand/n4-convolution.md) and goes on
the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** a convolution and a pooling layer written as
  loops, applied to an image with an edge in it, and the arithmetic that
  explains why vision models are built this way.
- **Before starting:** N1. [NumPy for this track](build-by-hand/m0-numpy.md),
  builds 2 and 5.
- **The builds:**
  1. Slide a small filter across the image
  2. Shrink the map
  3. Detect an edge
  4. Move the edge
  5. Count the weights
- **Check it:** the program's full output, then one deliberate bug
  (`vertical_edge = np.array([[-1.0, 0, 1], [-1, 0, 1], [-1, 0, 1]])` becomes
  `vertical_edge = np.array([[-1.0, -1, -1], [0, 0, 0], [1, 1, 1]])`) with the
  output it really produces.
- **Take it further:** 4 exercises.

### In code

`n4_cnn.py`: edge response `[0, 3, 3, 0]`; after shifting the edge one pixel,
`[3, 3, 0, 0]`; 9,633,792 weights against 1,728.

### Where it shows up

- **Vision:** medical imaging, phone cameras, manufacturing inspection,
  autonomous driving. Efficient CNNs still dominate on small devices.
- **Inside multimodal LLMs:** a convolution with stride equal to its size is
  how an image is cut into patch tokens (F4).
- **Audio:** speech models use convolutions over spectrograms before a
  transformer.
- **Image generation:** the U-Net inside many diffusion models is
  convolutional.

### Limits

- A filter sees only a small neighbourhood; relating distant parts of an image
  takes many layers. Attention relates any two parts in one step, and Vision
  Transformers (F4) overtook CNNs at large scale.
- The built-in assumptions help with little data and cap performance with
  lots of it.
- Not invariant to rotation or scale unless trained to be.

### Check yourself

- *Why does a convolutional layer need so few weights?* The same small filter
  is reused at every position instead of having separate weights for each
  pixel.
- *What does a feature map show?* Where in the image the filter's pattern
  appears, and how strongly.
- *What problem do residual connections solve, and how?* Very deep networks
  could not be trained because gradients faded. The shortcut gives gradients a
  direct additive path back, and lets each block learn a small correction.

---

## N5. Embeddings

| Field | Value |
| --- | --- |
| URL | `/ai/neural-networks/embeddings/` |
| Level, time | Intermediate, 15 min |
| Builds on | N1, M1 |
| Leads to | N6, T3, G4 |
| Program | `code/n5_embeddings.py` |
| Visual | `embedding-space` (tier 1) |
| Paper | `mikolov-2013` |
| Description | Words are not numbers, and networks only eat numbers. Embeddings give each word a vector such that words with similar meaning are close, learned from nothing but which words appear near which. |

### The problem

To feed text to a network you must turn words into vectors. The obvious way:
number the vocabulary and give word 4,217 a vector of 50,000 zeros with a
single 1 at position 4,217 (a **one-hot** vector). Every pair of words is then
equally different: "cat" is as far from "kitten" as from "carburettor".
Nothing the network learns about one word carries over to another.

### Building the idea

**Step 1: what we want.** A short, dense vector per word, a few hundred
numbers, placed so that distance reflects meaning. Then anything learned
about "cat" partly applies to "kitten" for free.

**Step 2: meaning from company.** "You shall know a word by the company it
keeps" (J. R. Firth, 1957). Words that appear in the same contexts tend to
mean similar things: *the ___ chased the mouse*, *the ___ sleeps*. You never
need a dictionary; you need a lot of text.

**Step 3: the counting version.** Build a table: for each word, how often
each other word appears within two positions of it. Each row is a long
vector describing the word's company. Compress the rows to a few numbers
(with the same linear algebra as PCA, L6), keeping the strongest patterns.
The program does this on a 25-word toy corpus and recovers king next to
queen, dog next to cat, man next to woman, prince next to princess.

**Step 4: the learning version, word2vec.** Skip the table. Give every word a
random vector. Slide a window over the text, and train a tiny network to
predict a word's neighbours from its vector (or to tell real neighbour pairs
from random pairs). Backpropagation nudges vectors of words that share
contexts towards each other. The vectors are the product; the prediction task
is thrown away. This is **self-supervised learning**: the text supplies its
own labels.

**Step 5: directions carry meaning.** In the learned space, the step from
"man" to "woman" is nearly the same vector as the step from "king" to
"queen". So `king − man + woman` lands near `queen`. Relationships have
become directions. This was the result that made people take notice in 2013.

**Step 6: an embedding layer is a lookup table.** Inside a network it is a
matrix with one row per vocabulary item. "Embedding a token" means fetching
its row. The rows are ordinary weights, trained by backpropagation along with
everything else. The first layer of every LLM is this table.

**Step 7: one vector per word is not enough.** "Bank" gets a single vector
that must serve for rivers and for money. The fix is to let each word's
vector be adjusted by the words around it, which is precisely what attention
does (T3). Modern embedding models output one vector for a whole sentence or
document, computed with a transformer, and those power semantic search (G4).

### Pseudocode

```text
# word2vec, skip-gram with negative sampling
give every word a random vector
for each word w in the text:
    for each neighbour c within the window:
        push vector[w] and vector[c] closer          # they did appear together
        for a few random words r:
            push vector[w] and vector[r] apart       # they did not

similar(a, b) = cosine(vector[a], vector[b])
```

### The paper

`mikolov-2013`, "Efficient Estimation of Word Representations in Vector
Space" (word2vec).

- **The problem they had.** Neural language models learned good word vectors
  but were too slow to train on billions of words.
- **The idea.** Strip the model down to almost nothing, one lookup and one
  prediction, so it can be trained on a huge corpus in hours. Quality comes
  from data volume, not model depth.
- **What to read.** Sections 3 and 4, and the analogy table. The follow-up
  paper (same year) adds negative sampling and is the version people use.
- **What it changed.** Pretrained embeddings became the standard first layer
  for language tasks, and "pretrain on raw text, reuse everywhere" became the
  plan that led to BERT and GPT.

### Try it yourself: `embedding-space`

Stage 680×400. A 2D scatter of the 25 words from the program's corpus,
positions from a PCA of the program's 5-number vectors (exported by
`scripts/export_embeddings.py` into `assets/data/toy-embeddings.json`,
together with the full vectors so similarities are exact).

- Click a word (or pick from a select): its three nearest neighbours by
  cosine are highlighted and connected with lines labelled with the
  similarity; everything else is muted.
- "Analogy" mode: pick A, B and C; an arrow is drawn from A to B, the same
  arrow is copied to start at C, and the word nearest its tip is marked.
  Presets: man → woman from king; king → prince from queen.
- "One-hot" toggle: replaces the layout with every word equidistant on a
  circle, to make the starting problem visible.
- Panel: the selected word's vector as five small bars.

Things to try: find which words cluster and why (animals, people, royalty,
actions); try an analogy that fails and say why (the corpus is tiny).

### Getting the data ready

- **The corpus is the model.** Word vectors record which words keep company in the text you give them. Vectors learned from news will not know your product names; vectors learned from support tickets will.
- **Decide what a word is.** Lower-case or not, how punctuation is split off, whether "don't" is one word or two. The choice must be the same when the vectors are used.
- **Drop the rarest words.** A word seen twice has no reliable company. Set a minimum count and map everything below it to one "unknown" token.
- **Tame the commonest words.** "the" co-occurs with everything and says little. The program removes a short list of filler words; word2vec instead randomly skips very frequent words while training.
- **Choose the window.** A window of two words each side captures grammar-like similarity; ten each side captures topic.

### Build it by hand

The full section is written out in
[build-by-hand/n5-embeddings.md](build-by-hand/n5-embeddings.md) and goes on
the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** word vectors built from nothing but a few
  sentences, in which king lands next to queen and dog next to cat.
- **Before starting:** M1. [NumPy for this track](build-by-hand/m0-numpy.md),
  builds 3, 4 and 6.
- **The builds:**
  1. A small corpus
  2. Words to numbers
  3. Count who appears near whom
  4. Keep only the surprising co-occurrences
  5. Compress each row
  6. Ask it questions
- **Check it:** the program's full output, then one deliberate bug
  (`vectors = u[:, :5] * s[:5]` becomes `vectors = u[:, :1] * s[:1]`) with the
  output it really produces.
- **Take it further:** 4 exercises.

### In code

`n5_embeddings.py` builds the co-occurrence table, keeps pairs that co-occur
more than chance (positive pointwise mutual information), compresses to five
numbers and prints nearest neighbours. king~queen 1.00, king~bread 0.17. The
text should be frank that a 22-sentence corpus is a toy and real embeddings need
billions of words.

### Where it shows up

- **The input layer of every language model.**
- **Semantic search and RAG:** documents and queries embedded into the same
  space, retrieved by nearest neighbour (G4).
- **Recommenders:** users and items as vectors (Spotify, YouTube, Airbnb all
  published "X2vec" systems).
- **Beyond words:** products, code, proteins, images (CLIP, page F4).

### Limits

- Static embeddings give one vector per word regardless of sense.
- They absorb the biases of the text they are trained on: the famous
  "man is to programmer as woman is to homemaker" result.
- Similar-context is not same-meaning: "hot" and "cold" end up close because
  they appear in the same sentences.

### Check yourself

- *Why are one-hot vectors a poor input for learning?* Every pair is equally
  dissimilar, so nothing learned about one word transfers to related words.
- *word2vec is trained to predict neighbours. Is that prediction what we
  want?* No. The task is a pretext; the vectors it forces the model to learn
  are the product.
- *Why do "hot" and "cold" get similar embeddings?* They occur in nearly the
  same contexts ("the water is ___"), and context is all the method sees.
- *What single matrix operation does an embedding layer perform?* It selects
  a row: equivalently, a one-hot vector times the embedding matrix.

---

## N6. Recurrent networks

| Field | Value |
| --- | --- |
| URL | `/ai/neural-networks/recurrent-networks/` |
| Level, time | Intermediate, 20 min |
| Builds on | N2, N5 |
| Leads to | N7 |
| Program | `code/n6_rnn.py` |
| Visual | `rnn-unroll` (tier 1) |
| Papers | `elman-1990`, `pascanu-2012` |
| Description | Before transformers, sequences were read one step at a time by a network with a memory. Build one that reads text character by character, train it by hand, and measure why its memory fades with distance. |

### The problem

A sentence has an order and no fixed length. A plain network takes a
fixed-size input and has no notion of "earlier". To finish "the dog sat on
the ..." with "rug" and "the cat sat on the ..." with "mat", something must
remember an animal it read fifteen characters ago, across text that is
identical in both sentences.

### Building the idea

**Step 1: a network with a memory.** Keep a vector, the **hidden state**: the
network's memory of what it has read so far. At each step, combine the
current input with the previous hidden state through one layer, producing the
new hidden state: `h = tanh(W_x · x + W_h · h_previous)`. The same weights
are used at every step. A network whose output loops back as its own input is
called **recurrent**, and this one is a recurrent neural network (RNN).

**Step 2: predict at every step.** A second matrix turns the hidden state
into scores for the next character, and a softmax (L3) turns scores into
probabilities. The loss is the average surprise at the true next character,
the cross-entropy of M4.

**Step 3: unroll it in your head.** Processing 24 characters is a 24-layer
network that shares its weights across layers, with a new input arriving at
each layer. Backpropagation (N2) runs through all 24 steps in reverse. At
each step the hidden state receives blame from two places: this step's
prediction, and every later step. Running backpropagation over the steps of a
sequence is called **backpropagation through time**. Because the weights are
shared, their gradients add up over the steps.

**Step 4: it works on a short link.** The program trains on forty short
sentences. The loss per character falls from 1.66 to 0.033, and the network
completes "the cat sat on the " with "mat." and "the dog sat on the " with
"rug.". It learned a connection across fifteen steps from gradients alone.
The loss cannot reach zero: nothing predicts which animal starts the next
sentence, and that coin flip costs `ln 2 / 24 = 0.029` per character.

**Step 5: the memory fades.** The gradient that connects step 50's error to
step 1 passes through 49 multiplications by roughly the same factor. Slightly
below 1 and it vanishes: `0.9⁵⁰ = 0.005`. Slightly above 1 and it explodes:
`1.1⁵⁰ = 117`. The program measures it on a real RNN: with small weights, the
influence of step 1 on step 50 is about 10⁻²⁴; even with carefully chosen
weights, 10⁻⁹. This shrinking is the **vanishing gradient**. The network
cannot learn long-range connections because no learning signal survives the
trip. Fifteen steps is already at the edge: about one training run in three
never learns the cat-and-dog link.

**Step 6: the opposite failure has a cheap fix.** When the factor is above 1
the gradient occasionally becomes enormous and one update wrecks the weights.
Limiting the size of the gradient before each update is called **gradient
clipping**. It cures explosions and does nothing for vanishing.

**Step 7: a hint of the cure.** The last row of the program's table carries
90% of the old memory forward untouched at each step. Step 1's influence at
step 50 is then 0.14 instead of 10⁻²⁴. The next page builds that idea
properly.

### Pseudocode

```text
rnn_step(x, h):
    h = tanh(W_x · x + W_h · h)              # new memory from input and old memory
    probabilities = softmax(W_y · h)         # guess the next item
    return h, probabilities

train_on(sequence):
    h = zeros
    for each position t:                     # forward, remembering every h
        h, p = rnn_step(sequence[t], h)
        loss += -log(p[sequence[t + 1]])
    blame_from_later = zeros
    for each position t, last to first:      # backward through time
        blame = blame_from_prediction(t) + blame_from_later
        add this step's share to the gradients of W_x, W_h, W_y
        blame_from_later = blame passed back through tanh and W_h
    clip the gradients, then update the weights
```

### The papers

`elman-1990`, "Finding Structure in Time".

- **The problem they had.** Networks of the time needed fixed-size input, so
  time had to be faked by sliding a window over the sequence.
- **The idea.** Feed the hidden layer's previous values back in as extra
  input, so the network carries its own context. Trained only to predict the
  next word, the hidden states grouped words into nouns and verbs without
  being told about grammar.
- **What to read.** The introduction and the word-prediction experiment.
- **What it changed.** It made "predict the next item, and structure appears
  in the hidden state" a research programme. Every language model in this
  track is a descendant of that sentence.

`pascanu-2012`, "On the difficulty of training recurrent neural networks".

- **The problem they had.** RNNs were known to be hard to train and the
  reasons were folklore.
- **The idea.** Work out exactly when gradients vanish or explode (it depends
  on the size of the recurrent matrix's largest stretch factor), and fix
  explosions by scaling the gradient down whenever its length exceeds a
  threshold.
- **What to read.** Sections 1 and 2 and the clipping algorithm; skip the
  dynamical-systems section.
- **What it changed.** Gradient clipping became standard in every sequence
  model, transformers included. The program clips each entry to ±5, the
  simplest variant; the paper's version rescales the whole gradient and keeps
  its direction.

### Try it yourself: `rnn-unroll`

Stage 720×380. A sentence along the bottom; above each character or word, a
box for the hidden state at that step, drawn as a strip of `cell`s; arrows
between consecutive states.

- **Read mode.** Frames step through the sentence: the current input is
  amber, its state is computed from the input and the previous state (two
  incoming arrows light up), and a `bars` chart shows the predicted next
  character.
- **Blame mode.** After the forward pass, frames walk backward: an arrow from
  each prediction's error into its state, and an arrow from the later state.
  Caption at each step names the two sources of blame.
- **Memory mode.** A bar under each step shows how much of step 1's influence
  remains (computed as in the program, log scale). Field: weights (Small,
  Careful, Carry 90%). Field: length (10 to 50). With Small the bars shrink
  to nothing in a dozen steps; with Carry 90% they persist.
- Panel: influence of the first step at the last step.

Things to try: in memory mode set length to 50 on Small and find the step
where influence drops below one in a million; switch to Carry 90%; in blame
mode, count how many multiplications separate the last error from the first
state.

### Getting the data ready

- **Text becomes a sequence of ids.** Build the list of distinct characters (or tokens, T2) and replace each by its position in the list.
- **Cut the text into training sequences.** Backpropagating through a whole book is impossible, so the text is cut into pieces of a fixed number of steps and the backward pass stops at each cut. The program uses one sentence per piece.
- **Decide what the memory starts with.** Start each piece from a blank hidden state, as the program does, or carry the state over from the previous piece when pieces are consecutive.
- **Order matters within a sequence and must not matter between them.** Shuffle the sequences, never the steps.

### Build it by hand

The full section is written out in
[build-by-hand/n6-recurrent-networks.md](build-by-hand/n6-recurrent-networks.md)
and goes on the page as it stands, between "Try it yourself" and "In code".
Every code fragment in it is cut from this page's program.

- **The reader ends with:** a network that reads text one character at a time
  and learns, by gradients you compute yourself, that "the dog sat on the"
  ends in "rug"; then a measurement of why that memory fades with distance.
- **Before starting:** N2 and N3 (backward passes), M4 (cross-entropy). [NumPy
  for this track](build-by-hand/m0-numpy.md), builds 2 and 6.
- **The builds:**
  1. Text whose ending depends on its beginning
  2. The weights
  3. One step: read a character, update the memory
  4. Forward through a sentence, then backward
  5. Train
  6. Generate
  7. Measure how far back the network can see
- **Check it:** the program's full output, then one deliberate bug
  (`dh = P["Wy"].T @ d_scores + dh_later` becomes `dh = P["Wy"].T @ d_scores`)
  with the output it really produces.
- **Take it further:** 4 exercises.

### In code

`n6_rnn.py` trains the character model, prints the two completions, then
prints the size of the Jacobian (the table of sensitivities of one state to
another) from step 1 to steps 10, 25 and 50 for three configurations.

### Where it shows up

- **Historically everywhere:** text prediction, speech recognition and
  handwriting recognition were RNN territory from about 2013 to 2018.
- **Today:** small on-device models and streaming signals with tight latency
  and memory limits, where one cheap step per input matters. State-space
  models such as Mamba (F7) revive the "running state" idea with modern
  training.
- **Conceptually:** an LLM generating token by token with a KV cache (F1) has
  the same outer loop. What changed is that it can look at everything so far
  instead of a single state.

### Limits

- Sequential by construction: step 50 cannot start until step 49 is done, so
  there is no parallelism across time steps.
- Vanishing gradients put long-range connections out of reach. Gates (N7)
  push the limit out; they do not remove it.
- The fixed-size state must hold everything worth remembering (N8 measures
  what that costs).

### Check yourself

- *Why do gradients vanish in a plain RNN and not in a 3-layer network?* The
  gradient is multiplied by a similar factor once per time step; over 50
  steps a factor slightly below 1 shrinks to nearly zero.
- *At each step of backpropagation through time, where does a hidden state's
  blame come from?* From that step's own prediction error and from all later
  steps, passed back through the recurrent matrix.
- *What does gradient clipping fix, and what does it not?* It stops rare huge
  gradients from wrecking the weights. It cannot restore a gradient that has
  shrunk to nothing.
- *Why can the loss on the cat-and-dog text never reach zero?* The first
  animal of each sentence is random, so no model can predict it.

---

## N7. LSTM and GRU

| Field | Value |
| --- | --- |
| URL | `/ai/neural-networks/lstm-and-gru/` |
| Level, time | Intermediate, 25 min |
| Builds on | N6 |
| Leads to | N8 |
| Program | `code/n7_lstm_gru.py` |
| Visual | `gated-cell` (tier 1) |
| Papers | `hochreiter-1997`, `cho-2014`; in a sentence: `gers-2000`, `greff-2015`, `jozefowicz-2015` |
| Description | A plain recurrent network rewrites its whole memory at every step, so it forgets. Give the memory gates that decide what to keep, write and reveal, build the two classic designs by hand, and test all three on a task that needs remembering. |

### The problem

N6 ended with a measurement: in a plain RNN the influence of step 1 on step
50 is practically zero. The cause is in one line, `h = tanh(W_h · h + ...)`.
Every step pushes the whole memory through a matrix and a squashing function,
so nothing passes through untouched. We want a memory that can hold a value
for as long as it is needed and change it only on purpose.

### Building the idea

**Step 1: carry memory forward by addition.** Keep a second vector, the
**cell state**, and update it with `cell = keep × cell + write × new_content`.
When `keep` is 1 and `write` is 0, the cell passes through a step unchanged,
and so does the gradient going the other way. It is the same trick as the
residual connection in N4: an additive path.

**Step 2: let the network decide, with gates.** `keep` and `write` should
depend on what is being read. A **gate** is a small layer ending in a sigmoid,
so each of its outputs is a number between 0 and 1, used as a dial that
multiplies something else. The gates see the current input and the previous
hidden state, and they are learned like any other weights.

**Step 3: the LSTM.** The **long short-term memory** cell has three gates.
The **forget gate** `f` scales the old cell (the `keep` above). The **input
gate** `i` scales the new content `g`. The **output gate** `o` decides how
much of the cell is revealed as the hidden state that the rest of the network
sees:

```text
cell   = f × cell + i × g
hidden = o × tanh(cell)
```

**Step 4: why the gradient survives.** Going back one step, the blame on the
cell is multiplied by `f` and by nothing else: no weight matrix, no tanh
slope. If the network holds `f` near 1, blame crosses a hundred steps almost
intact. The forget gate's bias is started positive so that remembering is
the default and forgetting has to be learned.

**Step 5: the GRU, the same idea with fewer parts.** The **gated recurrent
unit** has no separate cell. One gate, `keep`, does two jobs: what is not
kept is overwritten, `h = keep × h + (1 − keep) × candidate`. A second gate,
`reset`, decides how much of the old memory the candidate may look at. Two
gates instead of three, three quarters of the LSTM's weights, and usually
about the same accuracy.

**Step 6: test it on a task that needs memory.** Show a network one of eight
symbols, then N steps of noise, then ask which symbol came first. The program
trains each cell three times from different random starts:

| Noise steps | Plain RNN | GRU | LSTM |
| --- | --- | --- | --- |
| 5 | solved 3 of 3 | solved 3 of 3 | solved 3 of 3 |
| 30 | solved 1 of 3 | solved 3 of 3 | solved 3 of 3 |

At 30 steps the plain cell succeeds only with a lucky start. The price of the
gates is size: for 32 hidden units the plain cell has 1,568 weights, the GRU
4,704 and the LSTM 6,272.

**Step 7: prove the gradients before trusting the result.** A hand-written
backward pass that is slightly wrong often still trains, only worse. The
program compares each backward pass with a direct measurement (nudge a
weight, see how the loss moves); the two agree to seven decimal places.
This **gradient check** is the habit to take away from the page.

### Pseudocode

```text
lstm_step(x, h, cell):
    f = sigmoid(layer_f(x, h))        # forget gate: how much old memory to keep
    i = sigmoid(layer_i(x, h))        # input gate: how much new content to write
    o = sigmoid(layer_o(x, h))        # output gate: how much to reveal
    g = tanh(layer_g(x, h))           # the new content
    cell = f * cell + i * g           # additive memory
    h = o * tanh(cell)
    return h, cell

gru_step(x, h):
    keep  = sigmoid(layer_k(x, h))
    reset = sigmoid(layer_r(x, h))
    candidate = tanh(layer_c(x, reset * h))
    return keep * h + (1 - keep) * candidate

gradient_check(weight):
    slope_measured = (loss(weight + tiny) - loss(weight - tiny)) / (2 * tiny)
    compare with the slope the backward pass computed
```

### The papers

`hochreiter-1997`, "Long Short-Term Memory".

- **The problem they had.** Hochreiter had shown in 1991 exactly why RNN
  gradients vanish. They needed an architecture where they do not.
- **The idea.** A memory cell with a self-connection of weight exactly 1 (the
  "constant error carousel"), protected by gates that learn when to write and
  read.
- **What to read.** Sections 1 and 4. The notation is heavy; a modern
  textbook diagram alongside helps.
- **What it changed.** For twenty years the LSTM was the sequence model: it
  ran machine translation, speech recognition and predictive keyboards. The
  original had no forget gate. That was added three years later
  (`gers-2000`) and turned out to be the most important part (`greff-2015`).

`cho-2014`, "Learning Phrase Representations using RNN Encoder-Decoder for
Statistical Machine Translation".

- **The problem they had.** They wanted a recurrent unit for translation that
  was simpler to implement and compute than the LSTM.
- **The idea.** Merge the cell and the hidden state and use two gates. The
  same paper introduced the encoder-decoder arrangement that N8 builds.
- **What to read.** Section 2 (three pages).
- **What it changed.** The GRU became the default "small LSTM". Later
  comparisons found neither consistently better, and that starting the LSTM's
  forget bias at 1 closes most of the gap (`jozefowicz-2015`). The program
  starts it at 3 because its training run is very short.

### Try it yourself: `gated-cell`

Stage 720×400. The cell state runs left to right across the top as a
conveyor belt of `cell` primitives, one box per time step. Below each step:
three dials for forget, input and output, and the hidden state.

- **One step mode.** A single LSTM step with small numbers, in frames: the
  forget dial scales the old cell, the input dial scales the new content,
  they add, the output dial reveals part of the result. Each frame's caption
  is the arithmetic in words.
- **Hold a value mode.** A value is written at step 1 and noise arrives
  afterwards. Fields: forget (0.5 to 1.0, `range`, live), input on noise
  steps (0 to 0.5, `range`, live), length (5 to 50). The belt shows how much
  of the first value is left at each step, and a second strip shows the
  gradient reaching step 1 (the product of the forget values). The visual
  computes `cell = f × cell + i × g` with the chosen dials; no trained
  weights are needed.
- **Cell type switch.** Plain, GRU, LSTM. Plain replaces the belt with
  repeated `tanh(w × h)` and one `range` field for `w` (0.5 to 1.5), so the
  reader can watch the same value vanish or blow up.
- Panel: value remaining at the last step; gradient reaching step 1.

Things to try: set forget to 0.9 and length to 50 and read off what remains;
find the forget value that keeps half the gradient over 30 steps; switch to
Plain and look for a `w` that neither vanishes nor explodes over 50 steps.

### Getting the data ready

- **Batch sequences of the same length.** A batch is one array of shape (steps, batch, features), so every sequence in it needs the same number of steps. The program generates fixed-length sequences to keep this simple.
- **Real sequences vary in length.** Extend the short ones with a reserved filler symbol, called **padding**, and keep a mask so that padded steps contribute nothing to the loss. Grouping sequences of similar length into the same batch wastes less computation.
- **Scale numeric sequences** such as sensor readings using statistics from the training period only (D1).
- **For time series, split by time.** Validate on a later stretch than you train on (L7).

### Build it by hand

The full section is written out in
[build-by-hand/n7-lstm-and-gru.md](build-by-hand/n7-lstm-and-gru.md) and goes
on the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** three recurrent cells (plain, LSTM and GRU) with
  hand-written forward and backward passes, a gradient check that proves the
  backward passes right, and a memory test that shows what the gates are for.
- **Before starting:** N6. [NumPy for this track](build-by-hand/m0-numpy.md),
  builds 2, 4 and 5.
- **The builds:**
  1. Shared pieces, and the plain cell again
  2. The LSTM step: a memory carried by addition
  3. The LSTM backward pass
  4. The GRU: the same idea with fewer parts
  5. One loop for any cell
  6. A task that needs memory
  7. Prove the backward passes are right
  8. Train and compare
- **Check it:** the program's full output, then one deliberate bug
  (`np.hstack([dc * g * i * (1 - i),` becomes
  `np.hstack([dc * g * i * (1 + i),`) with the output it really produces.
- **Take it further:** 4 exercises.

### In code

`n7_lstm_gru.py` writes the three cells as interchangeable triples (make
weights, step forward, step backward), checks each backward pass against a
measured slope, then runs the memory task at 5 and 30 noise steps. It is the
slowest program in the track at about twelve seconds.

### Where it shows up

- **Machine translation, 2016.** Google Translate's first neural system was
  a stack of eight LSTM layers on each side (N8 covers the arrangement).
- **Speech and handwriting.** Phone keyboards, dictation and voice assistants
  ran on LSTMs through the late 2010s.
- **Time series today.** Sensor streams, demand forecasting and anomaly
  detection still use GRUs and LSTMs where data is small and steps are cheap.
- **Inside the transformer, as an idea.** The residual stream of T4 is the
  same additive path, applied across layers instead of across time.

### Limits

- Still one step at a time: no parallelism across a sequence, so training on
  long text is slow.
- Long memory becomes possible, not guaranteed. In practice LSTMs use a few
  hundred steps of context well; an LLM uses hundreds of thousands of tokens.
- Three or four times the weights and computation of a plain cell per step.
- Everything remembered must still fit in one fixed-size state.

### Check yourself

- *Which line of the LSTM lets a gradient survive many steps, and why?*
  `cell = f × cell + i × g`. Going backward, the cell's blame is multiplied
  only by `f`, which the network can hold near 1.
- *What is a gate?* A layer ending in a sigmoid whose outputs, between 0 and
  1, multiply another value to let more or less of it through.
- *How does a GRU get by with one fewer gate?* It ties writing to forgetting:
  whatever fraction of the memory is not kept is replaced by new content.
- *Your hand-written backward pass trains, but slowly. What do you run before
  touching the learning rate?* A gradient check: compare the computed
  gradient with a measured slope for a few weights.

---

## N8. Sequence to sequence

| Field | Value |
| --- | --- |
| URL | `/ai/neural-networks/sequence-to-sequence/` |
| Level, time | Intermediate, 20 min |
| Builds on | N7 |
| Leads to | T3 (motivation) |
| Program | `code/n8_seq2seq.py` |
| Visual | `seq2seq-bottleneck` (tier 2) |
| Papers | `sutskever-2014`, `schuster-1997`; in a sentence: `cho-2014`, `peters-2018` |
| Description | Recurrent cells are building blocks. Stack them, run them in both directions, and pair an encoder with a decoder to turn one sequence into another. Then measure the bottleneck that led directly to attention. |

### The problem

One recurrent cell reading left to right gives one memory per step. Real
tasks ask for more. Labelling each word of a sentence needs the words on both
sides. Translation needs an output of a different length from the input, in a
different order. How are cells combined to do that, and what breaks?

### Building the idea

**Step 1: stack layers.** Feed the sequence of hidden states from one
recurrent layer into a second as its input sequence. In the program, six
steps of 9 numbers become six steps of 16, then six steps of 16 again. Lower
layers tend to track short-range detail and higher layers longer structure.
Several layers on top of each other are called a **stacked** (or deep) RNN.

**Step 2: read in both directions.** At word 3, a left-to-right network
knows nothing about word 4. When the whole input is available up front, run a
second network right to left and join the two memories at each position. The
result is a **bidirectional** RNN. The program shows the difference directly:
change the input at position 4 and, with one direction, only the outputs at
positions 4 and 5 move; with both, every position moves. A bidirectional
network cannot generate text, because while generating there is no right-hand
side to read yet.

**Step 3: encoder and decoder.** To turn one sequence into another, use two
networks. The **encoder** reads the source, and its final memory becomes the
starting memory of the **decoder**, which writes the output one item at a
time, feeding each output back in as its next input. This arrangement is
**sequence to sequence** (seq2seq). In 2014 it matched the best hand-built
translation systems.

**Step 4: train with a teacher.** During training the decoder's input at
each step is the correct previous item, whatever the decoder itself just
predicted. That is **teacher forcing**. It keeps early mistakes from derailing
the rest of the sequence while the model is still poor. When the model is
used there is no teacher, so each prediction is fed back in; taking the
single likeliest item each time is **greedy decoding** (T5 covers the
alternatives).

**Step 5: measure the bottleneck.** The program trains an encoder-decoder on
the simplest possible translation, reproducing the source, and counts perfect
copies:

| Memory size | Length 4 | Length 8 | Length 12 |
| --- | --- | --- | --- |
| 8 numbers | 89% | 3% | 0% |
| 32 numbers | 94% | 24% | 0% |

Short sequences come through and long ones do not, and a larger memory only
moves the cliff. The whole source, however long, has to fit through one
fixed-size vector, and the decoder sees nothing else. This is the
**bottleneck**.

**Step 6: the question that leads to the next section.** What if the decoder
could look back at every encoder state, and choose which ones matter for the
item it is producing now? That is attention (T3).

### Pseudocode

```text
stacked(inputs):
    states_1 = run(layer_1, inputs)
    states_2 = run(layer_2, states_1)          # layer 2 reads layer 1's memories
    return states_2

bidirectional(inputs):
    forward  = run(cell_a, inputs)
    backward = reverse(run(cell_b, reverse(inputs)))
    return join(forward, backward) at each position

translate(source):
    state = final state of run(encoder, source)   # everything squeezed into one vector
    item = START
    until item is END:
        state = decoder_step(item, state)
        item = likeliest next item given state
        emit item
```

### The papers

`sutskever-2014`, "Sequence to Sequence Learning with Neural Networks".

- **The idea.** One four-layer LSTM encodes the input into a vector, another
  decodes the output from it. No hand-built linguistic pipeline. A detail
  that helped: feeding the source sentence in reverse, which shortens the
  distance between matching words.
- **What to read.** Sections 1 to 3; it is eight pages.
- **What it changed.** It showed a single neural network could do translation
  end to end, and it exposed the fixed-vector bottleneck that attention then
  removed. The encoder-decoder arrangement itself appeared a few months
  earlier in `cho-2014`.

`schuster-1997`, "Bidirectional Recurrent Neural Networks".

- **The problem they had.** In speech recognition, the sounds that follow
  help identify the sound being heard, and a one-way network cannot use them.
- **The idea.** Two networks, one per direction, with their states joined.
- **What to read.** Sections I and II.
- **What it changed.** Bidirectional LSTMs became the standard encoder for
  any task where the full input is known. The line continues to ELMo
  (`peters-2018`), which pre-trained stacked bidirectional LSTMs on plain
  text to get word vectors that depend on context, and from there to BERT
  (G1).

### Try it yourself: `seq2seq-bottleneck`

Stage 720×380, three stepped modes.

- **Stack mode.** Two rows of state boxes above the input. Frames compute the
  bottom row left to right, then the top row from it.
- **Both directions mode.** Two rows, one filled left to right and one right
  to left, joined at each position. Clicking an input (or choosing it in a
  field) changes it and highlights every output that moves, with a switch for
  one direction or both. The module runs a small seeded RNN in JavaScript so
  the highlights are computed, not drawn.
- **Encoder-decoder mode.** Encoder states on the left funnel into one
  highlighted vector, drawn narrow; the decoder unrolls to the right from it.
  Fields: source length (2 to 12), memory size (8 or 32). A panel shows the
  share of sequences copied perfectly at that length and size, read from
  `assets/data/n8_copy.json`, which `scripts/export_n8_copy.py` produces by
  calling the page program's `train` and `translate` for every length.
  Caption on long inputs: "Twelve items, one vector. The decoder has no other
  view of the source."

Things to try: in both-directions mode change the last input with one
direction selected and see that nothing moves; in encoder-decoder mode find
the length where copying falls below half for each memory size.

### Getting the data ready

- **Training data is pairs.** Each example is a source sequence and the target it should produce. For translation, a collection of sentences with their translations is called a **parallel corpus**; its size and quality limit the system.
- **Add markers.** A START symbol tells the decoder to begin and an END symbol lets it say it has finished. The program adds START; a real system needs both.
- **Shift the target by one for teacher forcing.** The decoder's input is the target moved one step right behind START. The deliberate bug in this page's walkthrough shows what an off-by-one here does.
- **Pad and mask** both sides, and batch pairs of similar length (N7).
- **Filter bad pairs**: targets that are empty, in the wrong language, or wildly different in length from their source are usually alignment mistakes.

### Build it by hand

The full section is written out in
[build-by-hand/n8-sequence-to-sequence.md](build-by-hand/n8-sequence-to-sequence.md)
and goes on the page as it stands, between "Try it yourself" and "In code".
Every code fragment in it is cut from this page's program.

- **The reader ends with:** recurrent cells combined three ways: stacked in
  layers, run in both directions, and as an encoder-decoder pair, trained by
  hand, that copies a sequence through a single vector and shows where that
  design breaks.
- **Before starting:** N7 (the GRU cell and its backward pass).
- **The builds:**
  1. The GRU cell, reused
  2. Stack two layers
  3. Read in both directions
  4. An encoder and a decoder
  5. Forward and backward through both networks
  6. Decode without a teacher
  7. Train, and test at three lengths
- **Check it:** the program's full output, then one deliberate bug
  (`dec_in = np.vstack([np.full((1, batch), K), src[:-1]])` becomes
  `dec_in = src`) with the output it really produces.
- **Take it further:** 3 exercises.

### In code

`n8_seq2seq.py` reuses N7's GRU cell. It prints the shapes through a
two-layer stack, runs the change-one-position test in one and both
directions, then trains two encoder-decoder models and tests them at three
lengths. It takes about eight seconds.

### Where it shows up

- **Machine translation, 2014 to 2017.** Google's 2016 production system was
  an encoder-decoder of stacked LSTMs, with a bidirectional first encoder
  layer and attention.
- **Speech recognition and tagging.** Bidirectional LSTMs labelled sounds and
  words wherever the whole input was available before an answer was needed.
- **The transformer's vocabulary.** "Encoder", "decoder", teacher forcing and
  greedy decoding all carry over unchanged to T4 and T5. BERT is an encoder,
  GPT is a decoder.

### Limits

- One fixed-size vector between encoder and decoder limits what can be
  carried across, as measured above.
- Teacher forcing means the model never practises recovering from its own
  mistakes, so errors can compound at use time. This gap between training and
  use is called **exposure bias**.
- Bidirectional networks need the full input first, so they cannot stream or
  generate.
- Still sequential, still slow to train.

### Check yourself

- *Why can a bidirectional RNN label words but not write a story?* Labelling
  has the whole sentence available. Writing has no right-hand context to read
  yet.
- *In encoder-decoder translation, what limits quality on long inputs?* The
  entire source must be compressed into one fixed-size vector.
- *What is teacher forcing, and what goes wrong if the decoder input is not
  shifted by one position?* The decoder is fed the correct previous item
  during training. Unshifted, it is fed the very item it must predict, so
  training looks perfect and the model is useless.
- *Raising the memory from 8 to 32 numbers helped at length 8 and not at 12.
  What does that tell you?* A bigger vector moves the limit without removing
  it; the design needs a way to look back at the source.

---

## N9. Generative adversarial networks

| Field | Value |
| --- | --- |
| URL | `/ai/neural-networks/gans/` |
| Level, time | Intermediate, 25 min |
| Builds on | N3 |
| Leads to | F4 (image generation, where diffusion took over) |
| Program | `code/n9_gan.py` |
| Visual | `gan-game` (tier 1) |
| Papers | `goodfellow-2014`, `radford-2015`, `arjovsky-2017`, `karras-2018`; in a sentence: `salimans-2016`, `isola-2016`, `ledig-2016`, `kong-2020`, `esser-2020`, `dhariwal-2021`, `sauer-2023`, `huang-2025`, `kuznedelev-2024`, `li-2026` |
| Description | Two networks train against each other: one makes fakes, the other tries to catch them. Build both by hand, watch the generator learn data it never sees, then watch it collapse. Learn why GANs were hard to train, what replaced them, and where they are still the right tool. |

This page carries `as_of: 2026-12` because its "Where it shows up" section
has one dated box. Everything outside the box is the durable part.

### The problem

Every network so far has been given an input and a right answer. Now the task
is different: make new things that look like the training data. New faces,
new handwriting, a sharper version of a blurry photo. A model that produces
data is a **generative model**; one that only labels or scores data is
**discriminative**.

The difficulty is the loss. For a classifier, "wrong" is easy to measure.
For a generated face there is no right answer to compare with. Comparing it
pixel by pixel with any one real face punishes every face that is realistic
but different, and a network trained that way learns to output the blurry
average of all faces. What is needed is a loss that says "this looks real"
or "this does not".

### Building the idea

**Step 1: learn the loss.** Nobody can write down a formula for "looks
real". But telling real from fake is a classification problem, and
classifiers can be trained. So train a second network to do it, and use its
judgement as the loss for the first.

**Step 2: two players.** The **generator** turns a vector of random numbers,
the **latent vector**, into a sample. Different random numbers give different
samples. The **discriminator** takes a sample and outputs the probability
that it is real. Think of a forger and a detective. The forger never sees a
real banknote; it only hears whether the detective was fooled.

**Step 3: the game.** The discriminator is trained as plain logistic
regression (L3): real samples are labelled 1, generated samples 0. The
generator is trained to make the discriminator say 1 for its samples. One
player's gain is the other's loss, which is what **adversarial** means, and
the pair is a **generative adversarial network** (GAN).

**Step 4: how the generator gets a gradient.** Backpropagation through the
discriminator does not stop at its first layer. It can continue to the
discriminator's input, giving, for each generated sample, the direction in
which that sample should change to be rated more real. That direction is
handed to the generator as the blame on its output, and the generator's own
backward pass does the rest. The generator learns about the data only
through the discriminator's opinion.

**Step 5: take turns.** One step for the discriminator with the generator
held fixed, then one step for the generator with the discriminator held
fixed. Each has its own optimiser.

**Step 6: what winning looks like.** The data in the program is eight
clusters of points on a circle. After 3,000 rounds the generator's points
cover all 8 clusters, with 86% of them on a cluster, and the discriminator's
average verdict is 0.50 for real points and 0.48 for generated ones: it can
no longer tell. That balance point, where neither player can improve against
the other, is the goal. Notice what this means for monitoring: neither loss
falls steadily towards zero, so a GAN's loss curves do not tell you whether
it is working. You have to look at the samples.

**Step 7: a detail in the loss that makes it trainable.** The original
formulation has the generator minimise `log(1 − D(fake))`. Early in
training the discriminator rejects fakes easily, `D(fake)` is near 0, and
that loss is almost flat: the learning signal is 0.01 when the discriminator
says 0.01. Minimising `−log D(fake)` instead wants the same thing and gives
a signal of 0.99 at that point. This is the **non-saturating loss**, and
every practical GAN uses it or a successor.

**Step 8: mode collapse.** Each kind of thing in the data is called a
**mode**: here, one cluster; for faces, something like "older man with
glasses". Nothing in the game forces the generator to produce every mode. To
fool the discriminator it is enough to produce one thing convincingly. When
a generator produces only a few of the modes, that is **mode collapse**. The
program provokes it by handicapping the discriminator (it learns three times
slower and gets one step for every five of the generator's):

| Round | Clusters covered | Favourite cluster | Share of points nearest to it |
| --- | --- | --- | --- |
| 250 | 1 of 8 | 5 | 100% |
| 500 | 0 of 8 | 7 | 54% |
| 750 | 0 of 8 | 3 | 100% |
| 1000 | 1 of 8 | 2 | 60% |
| 1250 | 1 of 8 | 5 | 100% |
| 1500 | 1 of 8 | 4 | 100% |

The generator piles its points on the one spot the discriminator currently
rates highest. The discriminator slowly learns that spot is fake, the
generator moves everything to the next spot, and the chase never ends. Milder
collapse happens in healthy runs too: over five random starts the fair game
covers 7, 8, 8, 7 and 6 clusters.

**Step 9: why training is fragile, and the fixes that stuck.** There is no
single quantity going downhill, only two optimisers pulling against each
other. If the discriminator is too weak the generator collapses, as above.
If it is too strong it rejects everything with certainty and the generator
gets no usable gradient. Years of work went into keeping the two in balance:

- **Architecture rules** for image GANs: convolutions (N4) in both networks,
  normalisation layers, no pooling (`radford-2015`).
- **A different game.** Replace "probability of real" with an unbounded
  score, and have the discriminator, now called a **critic**, estimate how
  far apart the real and generated distributions are. The generator gets a
  useful gradient even when the two do not overlap (`arjovsky-2017`).
- **A penalty on the discriminator's slope**, so that its judgement cannot
  change abruptly between nearby samples. This is a **gradient penalty**.
- **Let the discriminator see a whole batch at once**, so it can notice that
  all the samples look alike (`salimans-2016`).

**Step 10: conditioning.** Give both networks an extra input, such as a
class label or a whole image, and the generator learns to produce a sample
that fits it. That is a **conditional GAN**. With an image as the condition
it becomes image-to-image translation: a sketch to a photo, day to night, low
resolution to high (`isola-2016`, `ledig-2016`). Those systems train with a
pixel-by-pixel loss plus the discriminator's judgement. The first keeps the
output faithful to the input and the second keeps it sharp.

**Step 11: the idea that outlived the model.** The lasting contribution is
the **adversarial loss**: a learned judge of "does this look real?", added
to whatever else a model is trained on. For general image generation from
text, diffusion models (F4) took over around 2021 (`dhariwal-2021`): they
train stably, because each step is ordinary regression, and they cover the
whole variety of the data. But a diffusion model needs many passes to make
one image and a GAN's generator needs one. So GANs, and adversarial losses
inside other models, remain wherever speed or sharpness decides.

### Pseudocode

```text
train_gan(real_data):
    repeat:
        # the discriminator's turn (generator fixed)
        real = a batch of real samples
        fake = generator(random noise)
        loss_d = -log D(real) - log(1 - D(fake))     # label real 1, fake 0
        update the discriminator's weights to lower loss_d

        # the generator's turn (discriminator fixed)
        fake = generator(random noise)
        loss_g = -log D(fake)                         # want the fake called real
        direction = gradient of loss_g with respect to fake, through D
        update the generator's weights using that direction

generate():
    return generator(random noise)                    # one pass; the discriminator is thrown away
```

### The papers

`goodfellow-2014`, "Generative Adversarial Nets".

- **The problem they had.** Generative models of the time needed slow
  sampling procedures or approximations that blurred their output.
- **The idea.** Set a generator against a discriminator and train both with
  backpropagation alone. They show that if both had unlimited capacity the
  game would end with the generator reproducing the data distribution
  exactly and the discriminator answering one half everywhere.
- **What to read.** Sections 1 and 3 and Algorithm 1. Section 3 already
  recommends the non-saturating loss of step 7.
- **What it changed.** It started the most active line of generative
  modelling of the next six years, and gave the field the adversarial loss.

`radford-2015`, "Unsupervised Representation Learning with Deep
Convolutional Generative Adversarial Networks" (DCGAN).

- **The problem they had.** GANs with convolutional networks would not train
  reliably.
- **The idea.** A short list of architecture rules that do train, and the
  optimiser settings to go with them, including the low Adam momentum of 0.5
  that this page's program uses.
- **What to read.** Section 3 (the rules) and the figures. The "vector
  arithmetic on faces" figure shows directions in the latent space carrying
  meaning, the image counterpart of N5's word arithmetic.
- **What it changed.** It made GANs something anyone could train, and its
  rules were the starting point for nearly every image GAN after it.

`arjovsky-2017`, "Wasserstein GAN".

- **The problem they had.** With the original loss, a discriminator that is
  too good leaves the generator with no gradient, and the loss value says
  nothing about sample quality.
- **The idea.** Train a critic to estimate a distance between the two
  distributions (how much "earth" must be moved to turn one into the other).
  The generator's gradient stays informative and the loss tracks quality.
- **What to read.** Sections 1 and 3, and Figure 2. Skip the proofs.
- **What it changed.** It turned GAN training from folklore into something
  with a theory, and led to the gradient penalties used in later GANs.

`karras-2018`, "A Style-Based Generator Architecture for Generative
Adversarial Networks" (StyleGAN).

- **The idea.** Transform the latent vector first, then inject it at every
  layer of the generator as a "style", so coarse layers set pose and face
  shape and fine layers set hair and skin texture.
- **What to read.** Sections 1 and 2 and the figures.
- **What it changed.** Photorealistic 1024×1024 faces of people who do not
  exist, with controllable attributes. It is the high point of pure GAN
  image synthesis and the source of the public's first encounter with
  convincing synthetic faces.

### Try it yourself: `gan-game`

Stage 720×420. A square region of the plane. Real points are teal `dot`s,
generated points amber `dot`s, and the background is a grid of `cell`s on
the diverging scale showing the discriminator's verdict at each position
(one colour for "real", the other for "fake", neutral at 0.5).

- **Play.** Each frame is 25 training rounds. The amber points move, and the
  background reshapes as the discriminator learns. The module trains the two
  small networks in JavaScript with the same code as the program, seeded.
- **Fields.** Discriminator speed (`range`, 0.1× to 2×, default 1×);
  generator steps per round (1 to 5); data (eight clusters, two clusters, a
  ring); generator loss (`−log D`, `log(1 − D)`).
- **Arrows mode.** A toggle draws, for twenty generated points, the
  direction the discriminator's gradient is pushing each one. This is step 4
  made visible.
- **Panel.** Clusters covered, share of points on a cluster, the
  discriminator's average verdict on real and on generated points.
- **Captions** name what is happening: "The discriminator cannot tell real
  from generated: verdict 0.50 on both." "Every generated point is at
  cluster 5. This is mode collapse."

Things to try: play the default and watch the background fade to neutral
around the clusters; set discriminator speed to 0.3× and generator steps to
5 and watch the points chase round the circle; switch the loss to
`log(1 − D)` and compare how long the first thousand rounds take to get
anywhere; turn on arrows and find a point the discriminator is pushing
towards a cluster that has no generated points yet.

### Getting the data ready

- **Match the generator's output range.** Image generators end in a tanh, so
  real images are scaled from 0 to 255 down to −1 to 1. A mismatch here gives
  the discriminator a trivial way to tell the two apart.
- **Align and crop.** Face GANs were trained on faces rotated and cropped so
  the eyes sit in the same place. The less irrelevant variation in the data,
  the less the generator has to model.
- **No labels are needed.** Real and fake are the only labels and they come
  for free. A conditional GAN needs each sample's condition: a class label,
  or, for image-to-image work, a matching input image for every output.
- **The data's balance becomes the generator's.** Modes that are rare in the
  training set are the first to be dropped. Count what the data contains
  before training and what the generator produces after.
- **Augment with care.** Flips and crops applied to real images only will
  appear in the generated images. With little data, apply the same random
  changes to real and generated samples before the discriminator sees them.
- Shared steps for images are in N4's data section.

### Build it by hand

The full section is written out in
[build-by-hand/n9-gans.md](build-by-hand/n9-gans.md) and goes on the page as
it stands, between "Try it yourself" and "In code". Every code fragment in it
is cut from this page's program.

- **The reader ends with:** a generator and a discriminator, both trained by
  gradients you compute yourself, that learn to produce eight clusters of
  points from noise; then the same pair collapsing when the discriminator
  falls behind.
- **Before starting:** N2 and N3 (backward passes, Adam), L3 (the sigmoid and
  its loss). [NumPy for this track](build-by-hand/m0-numpy.md), builds 2, 4
  and 7.
- **The builds:**
  1. Data worth imitating
  2. Two small networks
  3. Backward, all the way to the input
  4. An optimiser and a squashing function
  5. Teach the discriminator
  6. Teach the generator
  7. Measure what the generator makes
  8. The loop
  9. Three experiments
- **Check it:** the program's full output, then one deliberate bug
  (`(sigmoid(score_fake) - 1) / n` becomes `sigmoid(score_fake) / n`) with the
  output it really produces.
- **Take it further:** 6 exercises.

### In code

`n9_gan.py` trains the fair game and prints coverage every 500 rounds and
the discriminator's final verdict, then trains the handicapped game, then
prints the gradient comparison of step 7. It runs in about three seconds.

### Where it shows up

- **Sharpening and upscaling.** Super-resolution models are trained with an
  adversarial loss so that enlarged photos and video frames have crisp
  texture instead of blur (`ledig-2016`). A 2024 comparison at equal model
  size and training budget found GAN upscalers as good as or better than
  diffusion ones (`kuznedelev-2024`).
- **Speech.** The last stage of many text-to-speech systems, the vocoder
  that turns a spectrogram into a waveform, is a GAN, because it must run
  faster than real time (`kong-2020`).
- **Real-time image-to-image.** Face filters, style transfer and other
  effects that must run on every frame of a video on a phone.
- **Inside diffusion systems, twice.** The autoencoder that compresses
  images into the small grid a latent diffusion model works on is trained
  with an adversarial loss to keep its reconstructions sharp (`esser-2020`).
  And a slow diffusion model can be distilled into a one-to-four-step
  generator by training the fast student against a discriminator
  (`sauer-2023`).
- **Synthetic faces and data.** StyleGAN-family models for faces, and GANs
  for generating training data where real data is scarce or private.

<!-- callout-dated -->

**As of December 2026.** The widely used text-to-image and video generators
are diffusion or autoregressive models; none of the leading ones is a pure
GAN. GAN research continues on a smaller scale: a 2024 paper showed that a
simplified, modernised GAN can be competitive with diffusion models on
standard image benchmarks (`huang-2025`), and a 2026 paper reports
distilling large text-to-image models into one-step generators with a single
adversarial objective (`li-2026`; the authors' own results).

<!-- /callout-dated -->

### Limits

- **Mode collapse.** A GAN can produce excellent samples while ignoring part
  of the data, and nothing in its loss reveals it.
- **Unstable training.** Results depend on the balance between the two
  networks, on the random start and on many small settings.
- **No measure of fit.** A GAN cannot say how likely a given sample is, so
  it cannot be scored by cross-entropy the way a language model is. Quality
  is judged with indirect scores such as the **FID**, which compares
  statistics of generated and real images as seen by a pretrained network,
  and by looking.
- **Hard to scale to open-ended variety.** GANs did best on one kind of
  image at a time (faces, bedrooms). Text-to-image over everything on the
  web is where diffusion and autoregressive models pulled ahead.
- **Misuse.** GANs made convincing synthetic faces cheap, and were one of
  the technologies behind deepfakes.

### Check yourself

- *The generator never sees real data. How does it learn what real data
  looks like?* Through the discriminator: the gradient of the
  discriminator's output with respect to each generated sample says which
  way to change that sample to be rated more real.
- *After successful training, what does the discriminator output for a real
  sample?* About 0.5. It can no longer tell real from generated.
- *What is mode collapse, and why does the game allow it?* The generator
  produces only some of the kinds of data. Fooling the discriminator needs
  convincing samples, not varied ones.
- *Why can you not judge a GAN by watching its loss fall?* The two losses
  are measured against a moving opponent. At the ideal end point neither is
  near zero.
- *Why is a GAN still chosen for a speech vocoder when diffusion models give
  excellent audio?* It generates in one pass, so it can run faster than real
  time.
