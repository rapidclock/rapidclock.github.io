# Section 4: neural networks

Six pages. N1 to N3 are the core: what a network is, how it learns, how
training behaves in practice. N4 (vision) is a side branch that also
introduces residual connections, which the transformer needs. N5 and N6 set up
the exact problem that attention solves in section 5.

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

## N6. Recurrent networks and seq2seq

| Field | Value |
| --- | --- |
| URL | `/ai/neural-networks/recurrent-networks/` |
| Level, time | Intermediate, 20 min |
| Builds on | N2, N5 |
| Leads to | T3 (motivation) |
| Program | `code/n6_rnn.py` |
| Visual | `rnn-unroll` (tier 1) |
| Papers | `hochreiter-1997`, `sutskever-2014` |
| Description | Before transformers, sequences were read one step at a time by a network with a memory. See how that works, why the memory fades, how LSTMs patched it, and the bottleneck that led directly to attention. |

### The problem

A sentence has an order and no fixed length. A plain network takes a
fixed-size input and has no notion of "earlier". To translate "the cat that
the dogs chased was tired", something must remember "cat" across five words
to choose "was" and not "were".

### Building the idea

**Step 1: a network with a memory.** Keep a vector, the **hidden state**. At
each step, combine the current word's embedding with the previous hidden
state through one layer, producing the new hidden state:
`h = tanh(W_x · x + W_h · h_previous)`. The same weights are used at every
step. After the last word, the hidden state is a summary of everything read.

**Step 2: unroll it in your head.** Processing 50 words is a 50-layer network
that shares its weights across layers, with a new input arriving at each.
Backpropagation runs through all 50 steps ("through time").

**Step 3: the memory fades.** The gradient that connects step 50's error to
step 1's input passes through 49 multiplications by roughly the same factor.
Slightly below 1 and it vanishes: `0.9⁵⁰ = 0.005`. Slightly above and it
explodes: `1.1⁵⁰ = 117`. The program measures it on a real RNN: with small
weights, the influence of step 1 on step 50 is 10⁻²⁵; even with carefully
chosen weights, 10⁻¹⁰. The network cannot learn long-range connections
because no learning signal survives the trip.

**Step 4: LSTM, a memory with gates.** Add a second state, the **cell**, that
is carried forward by *addition*, not by repeated squashing: `cell = keep ×
old_cell + write × new_content`. Three small learned **gates** (each a
sigmoid layer giving numbers between 0 and 1) decide how much to keep, how
much to write and how much to reveal. When "keep" is near 1, information and
gradients pass through many steps almost untouched. In the program, carrying
90% forward keeps step 1's influence at 0.14 after 50 steps. It is the same
trick as the residual connection in N4: an additive path.

**Step 5: sequence to sequence.** For translation, use two RNNs. The
**encoder** reads the source sentence and ends with a hidden state. The
**decoder** starts from that state and generates the translation one word at
a time, feeding each output back in as the next input. In 2014 this matched
the best hand-built translation systems.

**Step 6: the bottleneck.** The whole source sentence, 5 words or 50, has to
fit into one fixed-size vector, and the decoder sees nothing else. Quality
fell off sharply for long sentences. There is also a speed problem: step 50
cannot start until step 49 is done, so RNNs cannot use a GPU's parallelism
within a sequence.

**Step 7: the question that leads to the next section.** What if the decoder
could look back at *every* encoder state, and choose which ones matter for
the word it is producing now? That is attention.

### Pseudocode

```text
rnn(words):
    h = zeros
    for each word:
        h = tanh(W_x · embed(word) + W_h · h)
    return h

lstm_step(x, h, cell):
    keep, write, reveal = three gates, each sigmoid(layer(x, h))
    cell = keep * cell + write * tanh(layer(x, h))     # additive memory
    h = reveal * tanh(cell)
    return h, cell

translate(source):
    state = encoder_rnn(source)                # everything squeezed into one vector
    word = START
    until word is END:
        word, state = decoder_step(word, state)
        emit word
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
  ran Google Translate, Siri's speech recognition and predictive keyboards.

`sutskever-2014`, "Sequence to Sequence Learning with Neural Networks".

- **The idea.** One LSTM encodes the input into a vector, another decodes the
  output from it. No hand-built linguistic pipeline. A detail that helped:
  feeding the source sentence in reverse, which shortens the distance between
  matching words.
- **What to read.** Sections 1 to 3; it is eight pages.
- **What it changed.** It showed a single neural network could do translation
  end to end, and it exposed the fixed-vector bottleneck that attention then
  removed.

### Try it yourself: `rnn-unroll`

Stage 720×380. A sentence along the bottom; above each word, a box for the
hidden state at that step, drawn as a strip of `cell`s; arrows between
consecutive states.

- **Read mode.** Frames step through the sentence: the current word is amber,
  its state is computed from the word and the previous state (two incoming
  arrows light up).
- **Memory mode.** A bar under each step shows how much of word 1's influence
  remains (computed as in the program, log scale). Field: cell type (Plain
  RNN, Gated). With Plain the bars shrink to nothing in a dozen steps; with
  Gated they persist. Field: sentence length (10 to 50).
- **Translate mode.** Encoder states on the left funnel into one highlighted
  vector, drawn narrow; the decoder unrolls to the right from it. Caption on
  long inputs: "Thirty words, one vector. The decoder has no other view of
  the source."
- Panel: influence of the first word at the last step.

Things to try: set length to 50 on Plain and find the step where influence
drops below one in a million; switch to Gated; in translate mode, lengthen
the source and consider what must be lost.

### In code

`n6_rnn.py` computes the size of the Jacobian from step 1 to steps 10, 25 and
50 for three configurations.

### Where it shows up

- **Historically everywhere:** machine translation, speech recognition,
  handwriting recognition, text prediction, from about 2014 to 2018.
- **Today:** small on-device models and streaming signals with tight latency
  and memory limits. State-space models such as Mamba (F7) revive the
  "running state" idea with modern training.
- **Conceptually:** an LLM generating token by token with a KV cache (F1)
  has the same outer loop; what changed is that it can look at everything so
  far instead of a single state.

### Limits

- Sequential by construction: no parallelism across time steps, so training
  on long sequences is slow.
- Long-range dependencies remain hard even with gates.
- The fixed-size state is a bottleneck for anything that needs to recall
  details.

### Check yourself

- *Why do gradients vanish in a plain RNN and not in a 3-layer network?* The
  gradient is multiplied by a similar factor once per time step; over 50
  steps a factor slightly below 1 shrinks to nearly zero.
- *What do an LSTM's cell and a ResNet's shortcut have in common?* Both carry
  information forward by addition, giving gradients a path that is not
  repeatedly squashed.
- *In encoder-decoder translation, what limits quality on long sentences?*
  The entire source must be compressed into one fixed-size vector.
- *Why can an RNN not process the words of a sentence in parallel?* Each
  step's input includes the previous step's output.
