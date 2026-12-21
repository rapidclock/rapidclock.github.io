# Build it by hand

The "Build it by hand" section of every page that has a program, written out
in full. There are 45 files, one per program. The two survey pages (F7 and
F8) have no program and no build.

Each file has the same shape:

- **What you will have at the end**: one sentence.
- **Before you start**: the pages and the builds of the NumPy primer it
  relies on.
- **Build 1, Build 2, ...**: three to nine steps. Each says why the piece is
  needed, shows its code and explains the lines that matter. New terms are in
  bold where they are defined.
- **Check it**: the program's real output, then "Break it on purpose": one
  small change, the output it really produces, and what that teaches.
- **Take it further**: exercises that lead toward a real implementation.

Rules for the implementer:

- A file goes on its page as written, as the section `## Build it by hand`
  between "Try it yourself" and "In code". Move every heading one level down
  (the `## Build 1` here becomes `### Build 1` on the page) and drop the
  first line that names the program.
- Every Python fragment is an unbroken run of lines from the page's program
  in `../code/`, sometimes with its indentation removed. Do not edit a
  fragment without editing the program, and run
  `python3 ../code/check_walkthroughs.py` after any change.
- If a program's output changes, rerun its deliberate bug and paste the new
  output. Each one here was produced by running the changed program.
- Links to the NumPy primer point at `m0-numpy.md` in this folder; on the
  site they point at `/ai/math/numpy/`.

| Page | File | Builds | The reader ends with |
| --- | --- | --- | --- |
| M0. NumPy for this track | [m0-numpy.md](m0-numpy.md) | 9 | One file that uses every NumPy feature the rest of the track relies on, and the habit of asking "what shape is this?" before every line. |
| M1. Vectors and matrices | [m1-vectors.md](m1-vectors.md) | 5 | A film recommender in thirty lines that scores films against your taste with a dot product, then the same scores from one matrix product. |
| M2. Derivatives and gradients | [m2-gradients.md](m2-gradients.md) | 4 | A function that measures any slope by nudging, and a hand-computed gradient and chain rule that it confirms. |
| M3. Probability | [m3-probability.md](m3-probability.md) | 5 | Five short experiments: a distribution, Bayes' rule, an expected value, ten thousand samples, and the reason models work with logarithms. |
| M4. Entropy and cross-entropy | [m4-entropy.md](m4-entropy.md) | 5 | Three small functions that score any prediction, and the one-line loss that trains every classifier and language model in this track. |
| M5. Gradient descent | [m5-gradient-descent.md](m5-gradient-descent.md) | 3 | The training loop behind every model in this track, in six lines, and a feel for the one setting that makes or breaks it. |
| S1. A\* search | [s1-a-star.md](s1-a-star.md) | 5 | A route finder on a grid that you can switch between Dijkstra's algorithm and A* with one flag, and a count that shows what the heuristic buys. |
| S2. Constraint satisfaction | [s2-constraints.md](s2-constraints.md) | 3 | One general solver, forty lines long, that colours a map and places twelve queens, with two switches that show how much smarter ordering and pruning help. |
| S3. Game trees: minimax and alpha-beta | [s3-game-trees.md](s3-game-trees.md) | 4 | A perfect tic-tac-toe player in thirty lines, and a pruning rule that reaches the same answer while looking at a thirtieth of the positions. |
| L1. Learning from data | [l1-learning.md](l1-learning.md) | 4 | An experiment that fits three curves to the same fifteen points and shows, in a table, the difference between memorising data and learning from it. |
| L2. Linear regression | [l2-linear-regression.md](l2-linear-regression.md) | 4 | A model that predicts rent from size and rooms, trained from zero by gradient descent, and checked against the exact answer. |
| D1. Preparing data | [d1-preparing-data.md](d1-preparing-data.md) | 6 | A pipeline that takes two hundred messy listings to a clean table of numbers, and a measurement of what the preparation was worth. |
| L3. Logistic regression | [l3-logistic-regression.md](l3-logistic-regression.md) | 4 | A classifier that outputs the probability of passing an exam, trained with the same loop as linear regression and one extra function. |
| L4. Support vector machines | [l4-svm.md](l4-svm.md) | 4 | A classifier that finds the widest gap between two groups, trained in ten lines, and a demonstration that adding one feature makes an impossible problem easy. |
| L5. Decision trees and random forests | [l5-trees-and-forests.md](l5-trees-and-forests.md) | 7 | A decision tree grown from scratch, shown overfitting, and a forest of fifty trees that fixes it by voting. |
| L6. Clustering and PCA | [l6-clustering-and-pca.md](l6-clustering-and-pca.md) | 4 | Two tools that find structure when there are no labels: one that groups points, one that finds the few directions that matter. |
| L7. Evaluating models | [l7-evaluation.md](l7-evaluation.md) | 3 | A fraud detector's scorecard that shows why accuracy can be useless, and the three numbers to report in its place. |
| N1. From perceptron to neural network | [n1-perceptron.md](n1-perceptron.md) | 4 | A single artificial neuron that learns AND and OR from its mistakes, fails on XOR, and a two-layer network, wired by hand, that solves it. |
| N2. Backpropagation | [n2-backpropagation.md](n2-backpropagation.md) | 6 | A sixty-line engine that computes the gradient of any expression built from add, multiply and tanh, and a neural network that learns XOR with it. |
| N3. Training in practice | [n3-training.md](n3-training.md) | 6 | A real training run: a network with two hidden layers and a hand-written backward pass, mini-batches, a validation set, and the moment where more training starts to hurt. |
| N4. Convolutional networks | [n4-convolution.md](n4-convolution.md) | 5 | A convolution and a pooling layer written as loops, applied to an image with an edge in it, and the arithmetic that explains why vision models are built this way. |
| N5. Embeddings | [n5-embeddings.md](n5-embeddings.md) | 6 | Word vectors built from nothing but a few sentences, in which king lands next to queen and dog next to cat. |
| N6. Recurrent networks | [n6-recurrent-networks.md](n6-recurrent-networks.md) | 7 | A network that reads text one character at a time and learns, by gradients you compute yourself, that "the dog sat on the" ends in "rug"; then a measurement of why that memory fades with distance. |
| N7. LSTM and GRU | [n7-lstm-and-gru.md](n7-lstm-and-gru.md) | 8 | Three recurrent cells (plain, LSTM and GRU) with hand-written forward and backward passes, a gradient check that proves the backward passes right, and a memory test that shows what the gates are for. |
| N8. Sequence to sequence | [n8-sequence-to-sequence.md](n8-sequence-to-sequence.md) | 7 | Recurrent cells combined three ways: stacked in layers, run in both directions, and as an encoder-decoder pair, trained by hand, that copies a sequence through a single vector and shows where that design breaks. |
| N9. Generative adversarial networks | [n9-gans.md](n9-gans.md) | 9 | A generator and a discriminator, both trained by gradients you compute yourself, that learn to produce eight clusters of points from noise; then the same pair collapsing when the discriminator falls behind. |
| T1. Language models | [t1-language-models.md](t1-language-models.md) | 5 | The smallest possible language model: it learns from six sentences which word follows which, scores itself, and writes new text. |
| T2. Tokenization | [t2-tokenisation.md](t2-tokenisation.md) | 5 | A byte-pair encoding tokeniser: it learns a vocabulary of word pieces from text and uses it to split words it has never seen. |
| T3. Attention | [t3-attention.md](t3-attention.md) | 5 | Self-attention in fifteen lines, run on a five-word sentence where you can watch the word "bank" work out that it is next to a river. |
| T4. The transformer | [t4-transformer-block.md](t4-transformer-block.md) | 6 | One complete transformer block, forward pass only, with three experiments that show what each part is for. |
| T5. Sampling: choosing the next token | [t5-sampling.md](t5-sampling.md) | 5 | The three dials every LLM interface exposes (temperature, top-k and top-p), each as a few lines of NumPy. |
| T6. Build a GPT from scratch | [t6-build-a-gpt.md](t6-build-a-gpt.md) | 9 | A complete GPT in 219 lines of NumPy: an automatic differentiation engine for arrays, a two-layer transformer, a training loop, and a generator. It learns in five seconds a pattern that the bigram model cannot. |
| G1. GPT-1, GPT-2, GPT-3 | [g1-gpt-sizes.md](g1-gpt-sizes.md) | 3 | A twelve-line function that reproduces the published parameter counts of GPT-1, GPT-2 and GPT-3 from four numbers each, and shows where those parameters sit. |
| G2. From base model to assistant | [g2-assistant.md](g2-assistant.md) | 4 | The two mechanisms that turn a text predictor into an assistant, each in a few lines: the chat template, and the loss that teaches a model which of two answers people prefer. |
| D2. Data for language models | [d2-training-data.md](d2-training-data.md) | 9 | A pipeline that turns twelve raw web pages into clean training windows, reporting how many documents survive each stage, and one correctly masked fine-tuning example. |
| G3. Fine-tuning and LoRA | [g3-lora.md](g3-lora.md) | 4 | A frozen weight matrix adapted to a new task by training 256 numbers instead of 4,096, with gradients worked out by hand. |
| G4. Retrieval-augmented generation | [g4-rag.md](g4-rag.md) | 7 | The retrieval half of a RAG system, with no model and no libraries: index five documents, find the ones relevant to a question, and assemble the prompt a model would answer from. |
| G5. Tools and agents | [g5-agent-loop.md](g5-agent-loop.md) | 4 | A working agent loop in forty lines: a model that asks for tools, a program that runs them, and a hard limit on how long it may continue. |
| G6. Evaluating LLMs | [g6-eval-noise.md](g6-eval-noise.md) | 3 | A ten-line function that puts error bars on any benchmark score, and a table that shows how large a test set must be before a three-point lead means anything. |
| F1. The modern transformer stack | [f1-modern-stack.md](f1-modern-stack.md) | 3 | Rotary position embeddings in eight lines with a test of their defining property, and a count that shows why every LLM keeps a cache while it generates. |
| F2. Mixture of experts | [f2-mixture-of-experts.md](f2-mixture-of-experts.md) | 5 | A mixture-of-experts layer with a router and eight small networks, and measurements of the two things that matter about it: how little of it runs per token, and how unevenly the work is shared. |
| F3. Reasoning models | [f3-test-time-compute.md](f3-test-time-compute.md) | 3 | The arithmetic of "thinking longer" as majority voting, in one function, showing when extra compute buys accuracy and when it makes things worse. |
| F4. Multimodal models | [f4-multimodal.md](f4-multimodal.md) | 4 | The two ideas behind models that see: cutting an image into tokens, and the loss that pulls an image and its caption together. |
| F5. Efficient inference | [f5-quantization.md](f5-quantization.md) | 3 | A quantiser in six lines, and a table of what storing weights in 8, 4, 3 and 2 bits costs in accuracy. |
| F6. Interpretability and safety | [f6-probe-and-steer.md](f6-probe-and-steer.md) | 5 | A concept found as a direction in a model's activations, read back, and used to steer; then a measurement of why this is hard in real models. |
