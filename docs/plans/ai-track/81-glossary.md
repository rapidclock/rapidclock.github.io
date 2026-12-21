# Glossary

Every term the track defines, as data for `_data/glossary/ai.yml`. The schema
and the behaviour are in `01-site-features.md` (section 13) and are shared
with the Distributed Systems track: `term`, `also` (other forms to match),
`home` (the page that defines it) and `definition`.

How it is used:

- **On the home page** the term is in bold at the point where it is defined,
  in the text or in the "Build it by hand" section.
- **On every other page** the first use of the term gets a dotted underline
  and shows this definition on hover, focus or tap, with a link to the home
  page. A reader who arrives on a page by any route is never left with an
  unexplained word.
- **On the glossary page**, `/ai/glossary/`, all 266 terms are listed
  alphabetically.

The last column is "no" for 71 everyday words that have a special meaning in
this track ("key", "shape", "agent"). Underlining every ordinary use of them
would be noise and would sometimes attach the wrong meaning, so they carry
`auto: false`: listed on the glossary page, underlined only where an author
marks them. Section 13 of `01-site-features.md` has the details.

`code/check_walkthroughs.py` does not check this file. The planning scan that
produced it confirmed that every term below, or one of its other forms, is in
bold on its home page in this plan. The implementer's validator repeats that
check on the built pages.

| Term | Also matches | Home | Definition | Automatic underline |
| --- | --- | --- | --- | --- |
| activation function | - | N1 `/ai/neural-networks/perceptron-to-mlp/` | The simple non-linear function applied after each layer's weighted sum. Without it, stacked layers collapse into one. | yes |
| activations | - | F6 `/ai/frontier/interpretability-and-safety/` | The vectors inside a model while it processes an input. | yes |
| active parameters | - | F2 `/ai/frontier/mixture-of-experts/` | The parameters actually used to process one token, as opposed to all those stored. | yes |
| Adam | - | M5 `/ai/math/gradient-descent/` | The most widely used optimiser: gradient descent with momentum and a separate, self-adjusting step size for every weight. | no |
| admissible | - | S1 `/ai/search/a-star/` | Said of a heuristic that never overestimates the true remaining cost. A* with one is guaranteed to find the cheapest path. | yes |
| adversarial | - | N9 `/ai/neural-networks/gans/` | Said of training in which one network's gain is another's loss. | no |
| adversarial loss | - | N9 `/ai/neural-networks/gans/` | A loss supplied by a discriminator trained alongside the model: a learned judgement of whether an output looks real. | yes |
| agent | - | G5 `/ai/llms/tools-and-agents/` | A model run in a loop with tools: it requests an action, receives the result, and decides what to do next. | no |
| alpha-beta pruning | - | S3 `/ai/search/game-trees/` | Skipping branches of a game tree that cannot change the minimax decision. | yes |
| approximate nearest-neighbour | - | G4 `/ai/llms/retrieval-augmented-generation/` | Search that finds vectors close to a query quickly by accepting that it may occasionally miss the very closest. | yes |
| arc consistency | - | S2 `/ai/search/constraint-satisfaction/` | A check that removes any value of a variable that has no compatible value left in a neighbouring variable. | yes |
| array | arrays | M0 `/ai/math/numpy/` | A grid of numbers of one type held in one block of memory. Every program in the track stores its numbers this way. | yes |
| attribution graphs | - | F6 `/ai/frontier/interpretability-and-safety/` | Diagrams that trace which internal features of a model caused which others on the way to an output. | yes |
| autoregressive | - | T1 `/ai/transformers/language-models/` | Generating one item at a time, each conditioned on everything generated so far. | yes |
| axis | - | M0 `/ai/math/numpy/` | One direction of an array's grid. Axis 0 runs down the rows, axis 1 along the columns. | no |
| backpropagation | - | N2 `/ai/neural-networks/backpropagation/` | Computing the gradient of the loss for every weight by applying the chain rule backward through the network, from output to input. | yes |
| backpropagation through time | BPTT | N6 `/ai/neural-networks/recurrent-networks/` | Backpropagation run backward over the steps of a sequence. | yes |
| backtracking | - | S2 `/ai/search/constraint-satisfaction/` | Search that tries a choice, goes on, and undoes the choice when it leads to a dead end. | yes |
| bagging | - | L5 `/ai/ml/trees-and-forests/` | Training many models on different bootstrap samples and averaging their answers. | yes |
| base model | - | G1 `/ai/llms/gpt-1-2-3/` | A language model after pre-training and before any instruction tuning: it continues text and does not follow requests. | yes |
| beam search | - | T5 `/ai/transformers/sampling/` | Keeping the few best partial outputs at every step instead of only one. | yes |
| bias | - | L2 `/ai/ml/linear-regression/` | In a model's formula, the number added after the weighted sum, which shifts the output up or down. | no |
| bidirectional | - | N8 `/ai/neural-networks/sequence-to-sequence/` | Said of a model that reads a sequence in both directions and joins the two results. | yes |
| bigram | - | T1 `/ai/transformers/language-models/` | A pair of adjacent tokens. A bigram model predicts the next token from the current one alone. | yes |
| binary classification | - | L3 `/ai/ml/logistic-regression/` | Classification with exactly two classes. | yes |
| bit | - | M4 `/ai/math/entropy-and-cross-entropy/` | The unit of information: one yes-or-no question's worth. | no |
| block | - | T4 `/ai/transformers/transformer-architecture/` | One layer of a transformer: attention, then a feed-forward network, each wrapped in a residual connection. | no |
| bootstrap sample | bootstrap | L5 `/ai/ml/trees-and-forests/` | A new dataset made by drawing rows from the original at random, with repeats allowed, until it is the same size. | no |
| bottleneck | - | N8 `/ai/neural-networks/sequence-to-sequence/` | In an encoder-decoder, the single fixed-size vector through which everything about the input must pass. | no |
| broadcasting | - | M0 `/ai/math/numpy/` | NumPy's rule for combining arrays of different shapes: sizes are lined up from the right and a size of 1 is stretched to fit. | yes |
| byte-pair encoding | BPE | T2 `/ai/transformers/tokenization/` | Building a vocabulary by repeatedly merging the most frequent adjacent pair of symbols. | yes |
| calibrated | - | M3 `/ai/math/probability/` | A model is calibrated when the things it calls 70% likely happen about 70% of the time. | yes |
| calibration set | - | F5 `/ai/frontier/efficient-inference/` | A small sample of representative inputs used to choose how a model is quantised. | yes |
| catastrophic forgetting | - | G3 `/ai/llms/fine-tuning-and-lora/` | A model losing what it knew when it is trained further on something new. | yes |
| categorical | - | D1 `/ai/ml/preparing-data/` | Said of a column whose values are names from a fixed set, such as a district. | yes |
| causal mask | - | T3 `/ai/transformers/attention/` | The rule that stops each position from attending to later positions, so a model cannot see the future while learning to predict it. | yes |
| cell state | - | N7 `/ai/neural-networks/lstm-and-gru/` | The LSTM's long-term memory, changed only by scaling and adding. | yes |
| central difference | - | M2 `/ai/math/derivatives-and-gradients/` | Estimating a slope by nudging the input a little up and a little down and dividing the change in output by the size of the nudge. | yes |
| chain rule | - | M2 `/ai/math/derivatives-and-gradients/` | The rule for slopes through a chain of steps: multiply the slope of each step along the way. | yes |
| chat template | - | G2 `/ai/llms/base-model-to-assistant/` | The fixed text format, with role markers, in which a conversation is written out for a model. | yes |
| chunk | chunks | G4 `/ai/llms/retrieval-augmented-generation/` | A passage a document is cut into for retrieval. | no |
| class imbalance | imbalanced | L3 `/ai/ml/logistic-regression/` | One class being far rarer than another, which makes plain accuracy misleading. | yes |
| classification | - | L1 `/ai/ml/learning-from-data/` | Predicting which of a fixed set of categories an example belongs to. | no |
| CLIP | - | F4 `/ai/frontier/multimodal-models/` | A pair of encoders trained so that an image and its caption produce similar vectors. | yes |
| compaction | - | G5 `/ai/llms/tools-and-agents/` | Replacing a long conversation history with a summary so an agent can keep working within its context window. | no |
| computation graph | - | N2 `/ai/neural-networks/backpropagation/` | A record of every operation that produced a result, so that gradients can be passed backward through the same steps. | yes |
| conditional GAN | - | N9 `/ai/neural-networks/gans/` | A GAN whose generator and discriminator both receive an extra input, such as a class label or an image, that the output must fit. | yes |
| conditional probability | - | M3 `/ai/math/probability/` | The probability of one thing given that another is known to have happened. | yes |
| confidence interval | - | G6 `/ai/llms/evaluating-llms/` | The range a measured score could plausibly have landed in with a different sample of test questions. | yes |
| confusion matrix | - | L7 `/ai/ml/evaluating-models/` | A table counting predictions against truth: true positives, false positives, true negatives, false negatives. | yes |
| contamination | - | D2 `/ai/llms/training-data/` | Test questions ending up in a model's training data, which inflates its scores. | no |
| context window | - | N5 `/ai/neural-networks/embeddings/` | The stretch of neighbouring words or tokens a model looks at. For an LLM, the maximum amount of text it can take in at once. | yes |
| contrast pairs | - | F6 `/ai/frontier/interpretability-and-safety/` | Prompts that differ only in the one concept being studied. | yes |
| contrastive learning | - | F4 `/ai/frontier/multimodal-models/` | Training by pulling matching pairs together and pushing mismatched pairs apart. | yes |
| convolution | - | N4 `/ai/neural-networks/convolutional-networks/` | Sliding one small grid of weights across an image and taking a weighted sum at each position. | yes |
| corpus | - | N5 `/ai/neural-networks/embeddings/` | A collection of text used for training or counting. | no |
| cosine similarity | - | M1 `/ai/math/vectors-and-matrices/` | The dot product of two vectors after scaling both to length 1. It measures direction and ignores size: 1 is identical, 0 is unrelated. | yes |
| critic | - | N9 `/ai/neural-networks/gans/` | A discriminator that outputs an unbounded score instead of a probability, used in Wasserstein GANs. | no |
| cross-entropy | - | M4 `/ai/math/entropy-and-cross-entropy/` | The average surprise when outcomes come from the real world but the probabilities come from your model. The standard loss for classifiers and language models. | yes |
| data augmentation | - | N4 `/ai/neural-networks/convolutional-networks/` | Making extra training examples by changing existing ones in ways that leave the label unchanged, such as flipping an image. | yes |
| decision boundary | - | L3 `/ai/ml/logistic-regression/` | The line or surface where a classifier's answer changes from one class to the other. | yes |
| decoder | - | N8 `/ai/neural-networks/sequence-to-sequence/` | The part of a model that produces the output one item at a time. | no |
| decoder-only | - | T4 `/ai/transformers/transformer-architecture/` | A transformer with a causal mask and no separate encoder. GPT models are decoder-only. | yes |
| deduplication | - | D2 `/ai/llms/training-data/` | Removing repeated documents from a dataset. | yes |
| derivative | - | M2 `/ai/math/derivatives-and-gradients/` | How fast a function's output changes when its input is nudged: the slope at a point. | no |
| diffusion language model | - | F7 `/ai/frontier/beyond-the-transformer/` | A model that produces text by refining a whole noisy draft over several passes instead of writing left to right. | yes |
| dimension | - | M1 `/ai/math/vectors-and-matrices/` | One position in a vector. A vector of three numbers has three dimensions. | no |
| discriminative | - | N9 `/ai/neural-networks/gans/` | Said of a model that labels or scores data and does not produce any. | no |
| discriminator | - | N9 `/ai/neural-networks/gans/` | In a GAN, the network that judges whether a sample is real or generated. | yes |
| distribution shift | - | L1 `/ai/ml/learning-from-data/` | When the data a model meets in use differs from the data it was trained on. | yes |
| dot product | - | M1 `/ai/math/vectors-and-matrices/` | Multiply two vectors entry by entry and add the results. Large when the vectors point the same way. | yes |
| dropout | - | N3 `/ai/neural-networks/training-in-practice/` | Switching off a random share of neurons at each training step so the network cannot rely on any single one. | yes |
| early stopping | - | N3 `/ai/neural-networks/training-in-practice/` | Ending training when the loss on the validation set stops improving. | yes |
| elementwise | - | M0 `/ai/math/numpy/` | Applied to every entry of an array separately, with no loop written out. | yes |
| embedding | - | N5 `/ai/neural-networks/embeddings/` | A learned vector that stands for a discrete thing, such as a word, placed so that similar things are close together. | yes |
| encoder | - | N8 `/ai/neural-networks/sequence-to-sequence/` | The part of a model that reads the input and turns it into vectors. | no |
| encoder-only | - | T4 `/ai/transformers/transformer-architecture/` | A transformer without a causal mask, which reads text but does not generate it. BERT is encoder-only. | yes |
| entropy | - | M4 `/ai/math/entropy-and-cross-entropy/` | The average surprise of a probability distribution: how many bits, on average, it takes to say what happened. | yes |
| epoch | - | N3 `/ai/neural-networks/training-in-practice/` | One pass through the whole training set. | yes |
| evaluation function | - | S3 `/ai/search/game-trees/` | A quick score for a game position, used when the search cannot reach the end of the game. | yes |
| expected value | - | M3 `/ai/math/probability/` | The average you would get in the long run: each outcome times its probability, added up. | yes |
| exposure bias | - | N8 `/ai/neural-networks/sequence-to-sequence/` | The gap that arises because a model trained with teacher forcing never practises recovering from its own mistakes. | yes |
| F1 | - | L7 `/ai/ml/evaluating-models/` | A single score combining precision and recall; it is high only when both are. | no |
| feature importance | - | L5 `/ai/ml/trees-and-forests/` | A score for how much each feature contributed to a tree model's decisions. | yes |
| feature map | - | N4 `/ai/neural-networks/convolutional-networks/` | The grid of outputs one convolution filter produces across an image. | yes |
| features | feature | L1 `/ai/ml/learning-from-data/` | The input numbers that describe one example, such as a flat's size and number of rooms. | no |
| feed-forward | - | T4 `/ai/transformers/transformer-architecture/` | The small two-layer network applied to each token separately after attention in a transformer block. | no |
| few-shot | - | G1 `/ai/llms/gpt-1-2-3/` | Doing a task after seeing a handful of examples in the prompt. | yes |
| FID | - | N9 `/ai/neural-networks/gans/` | Fréchet inception distance: a score comparing statistics of generated and real images as seen by a pretrained network. Lower is better. | yes |
| fine-tune | fine-tuning | G1 `/ai/llms/gpt-1-2-3/` | To train an already trained model a little further on a smaller, more specific dataset. | yes |
| forget gate | - | N7 `/ai/neural-networks/lstm-and-gru/` | The LSTM gate that decides how much of the old cell state to keep. | yes |
| forward checking | - | S2 `/ai/search/constraint-satisfaction/` | After each choice, removing the now-impossible values from the variables not yet assigned. | yes |
| gate | gates | N7 `/ai/neural-networks/lstm-and-gru/` | A layer ending in a sigmoid whose outputs, between 0 and 1, multiply another value to let more or less of it through. | no |
| gated recurrent unit | GRU | N7 `/ai/neural-networks/lstm-and-gru/` | A simpler relative of the LSTM with one merged memory and two gates. | yes |
| generalisation | - | L1 `/ai/ml/learning-from-data/` | Doing well on examples the model has never seen. | yes |
| generative adversarial network | GAN, GANs | N9 `/ai/neural-networks/gans/` | A generator and a discriminator trained against each other: one makes fakes, the other tries to catch them. | yes |
| generative model | - | N9 `/ai/neural-networks/gans/` | A model that produces new data resembling its training data, as opposed to labelling or scoring data. | yes |
| generator | - | N9 `/ai/neural-networks/gans/` | In a GAN, the network that turns random numbers into a sample. | no |
| Gini impurity | - | L5 `/ai/ml/trees-and-forests/` | A measure of how mixed the classes are in a group of examples: 0 when all are the same class. | yes |
| gradient | - | M2 `/ai/math/derivatives-and-gradients/` | The list of a function's slopes, one per input. It points in the direction that increases the output fastest. | no |
| gradient boosting | - | L5 `/ai/ml/trees-and-forests/` | Building trees one after another, each trained to fix the errors of those before it. | yes |
| gradient check | - | N7 `/ai/neural-networks/lstm-and-gru/` | Comparing a gradient you computed by algebra with one measured by nudging, to prove a backward pass is right. | yes |
| gradient clipping | - | N6 `/ai/neural-networks/recurrent-networks/` | Limiting the size of the gradient before each update, so one huge gradient cannot wreck the weights. | yes |
| gradient penalty | - | N9 `/ai/neural-networks/gans/` | A term added to a discriminator's loss that stops its judgement changing too sharply between nearby samples. | yes |
| greedy decoding | - | N8 `/ai/neural-networks/sequence-to-sequence/` | Generating by always taking the single most likely next item. | yes |
| grounding | - | G4 `/ai/llms/retrieval-augmented-generation/` | Tying a model's answer to supplied sources it can cite. | no |
| hash | - | D2 `/ai/llms/training-data/` | A short, fixed-size fingerprint of a piece of data. Identical data always gives the identical hash. | no |
| He initialisation | - | N3 `/ai/neural-networks/training-in-practice/` | Starting weights at random with a spread chosen from the layer's size, so signals neither die out nor blow up. | yes |
| head | - | T3 `/ai/transformers/attention/` | One attention operation among the several that run side by side in a layer. | no |
| heuristic | - | S1 `/ai/search/a-star/` | A cheap estimate of the remaining cost to the goal, used to decide what to explore first. | no |
| hidden layer | - | N1 `/ai/neural-networks/perceptron-to-mlp/` | A layer of neurons between a network's input and its output. | yes |
| hidden state | - | N6 `/ai/neural-networks/recurrent-networks/` | A recurrent network's memory: a vector updated at each step that summarises what has been read so far. | yes |
| hinge loss | - | L4 `/ai/ml/support-vector-machines/` | A loss that is zero for points safely on the right side of the margin and grows the further a point is on the wrong side. | yes |
| hybrid search | hybrid | G4 `/ai/llms/retrieval-augmented-generation/` | Combining keyword matching with embedding similarity. | no |
| imputation | - | D1 `/ai/ml/preparing-data/` | Filling a missing value with a typical one, such as the column's median. | yes |
| input gate | - | N7 `/ai/neural-networks/lstm-and-gru/` | The LSTM gate that decides how much new content is written into the cell state. | yes |
| Jaccard similarity | - | D2 `/ai/llms/training-data/` | The overlap of two sets: the number of items they share divided by the number either contains. | yes |
| Jacobian | - | N6 `/ai/neural-networks/recurrent-networks/` | A table of sensitivities: how much each output of a step changes when each input is nudged. | yes |
| joint-embedding predictive architecture | - | F7 `/ai/frontier/beyond-the-transformer/` | A model trained to predict the representation of missing content, not the content itself. | yes |
| kernel | - | L4 `/ai/ml/support-vector-machines/` | In an SVM, a function that measures the similarity of two points. In a convolutional network, the small grid of weights that is slid over the image. | no |
| kernel trick | - | L4 `/ai/ml/support-vector-machines/` | Getting the effect of adding many new features by only changing how similarity between two points is computed. | yes |
| key | - | T3 `/ai/transformers/attention/` | In attention, the vector a token uses to say "this is what I contain". Queries are matched against keys. | no |
| KL divergence | - | M4 `/ai/math/entropy-and-cross-entropy/` | The extra surprise you pay for using your model's probabilities in place of the true ones: cross-entropy minus entropy. | yes |
| KV cache | - | F1 `/ai/frontier/modern-transformer-stack/` | The stored keys and values of earlier tokens, kept so that generating each new token does not recompute them. | yes |
| label | labels | L1 `/ai/ml/learning-from-data/` | The answer attached to a training example: the thing the model should learn to predict. | no |
| language model | - | T1 `/ai/transformers/language-models/` | A model that assigns a probability to what comes next in a piece of text. | yes |
| latent reasoning | - | F3 `/ai/frontier/reasoning-models/` | Reasoning carried out in a model's internal vectors without being written out as text. | yes |
| latent vector | - | N9 `/ai/neural-networks/gans/` | The vector of random numbers a generator turns into a sample. Different vectors give different samples. | yes |
| layer normalisation | - | T4 `/ai/transformers/transformer-architecture/` | Rescaling the numbers in one vector to mean 0 and spread 1, which keeps values in a workable range through many layers. | yes |
| leakage | - | D1 `/ai/ml/preparing-data/` | Information about the test data, or about the answer, reaching the model during training. It makes results look better than they are. | no |
| learning rate | - | M5 `/ai/math/gradient-descent/` | The size of each step in gradient descent. Too small and training crawls; too large and it overshoots. | yes |
| load balancing | - | F2 `/ai/frontier/mixture-of-experts/` | Keeping the tokens spread evenly over the experts so that none is overworked or left untrained. | yes |
| locality-sensitive hashing | - | D2 `/ai/llms/training-data/` | Hashing designed so that similar items are likely to land in the same bucket, which makes near copies cheap to find. | yes |
| logits | logit | L3 `/ai/ml/logistic-regression/` | A model's raw scores before they are turned into probabilities. | yes |
| long short-term memory | LSTM | N7 `/ai/neural-networks/lstm-and-gru/` | A recurrent cell with a separate memory updated by addition and three gates that control what is kept, written and revealed. | yes |
| LoRA | - | G3 `/ai/llms/fine-tuning-and-lora/` | Fine-tuning by training two small matrices beside each frozen weight matrix instead of changing the matrix itself. | yes |
| loss mask | - | D2 `/ai/llms/training-data/` | A marker saying which positions of a training example count toward the loss. | yes |
| margin | - | L4 `/ai/ml/support-vector-machines/` | The width of the gap between a classifier's boundary and the nearest training points. | no |
| mask | - | M0 `/ai/math/numpy/` | An array of True and False used as an index, keeping only the True positions. | no |
| matrix | - | M1 `/ai/math/vectors-and-matrices/` | A grid of numbers with rows and columns. Multiplying a vector by a matrix turns it into another vector. | no |
| mean squared error | - | L2 `/ai/ml/linear-regression/` | The average of the squared differences between predictions and true values. | yes |
| MinHash | - | D2 `/ai/llms/training-data/` | A short signature of a document that lets the overlap between two documents be estimated without comparing them in full. | yes |
| mini-batch | mini-batches | N3 `/ai/neural-networks/training-in-practice/` | A small random group of training examples used for one update of the weights. | yes |
| minimax | - | S3 `/ai/search/game-trees/` | Choosing the move that is best for you assuming your opponent then picks the reply that is worst for you. | yes |
| minimum remaining values | MRV | S2 `/ai/search/constraint-satisfaction/` | The rule "assign next the variable with the fewest values left", which finds dead ends early. | yes |
| mixture of experts | expert, experts | F2 `/ai/frontier/mixture-of-experts/` | A layer made of many small networks of which each token uses only a few, chosen by a router. | no |
| mode | - | N9 `/ai/neural-networks/gans/` | One of the distinct kinds of thing a dataset contains, such as one cluster of points or one type of face. | no |
| mode collapse | - | N9 `/ai/neural-networks/gans/` | A generator producing only a few of the kinds of thing in its training data. | yes |
| Model Context Protocol | - | G5 `/ai/llms/tools-and-agents/` | An open standard for describing tools and data sources to a model, so one integration works with many applications. | yes |
| momentum | - | M5 `/ai/math/gradient-descent/` | Keeping a running average of recent gradients and stepping along that, so descent does not zigzag. | no |
| Monte Carlo tree search | - | S3 `/ai/search/game-trees/` | Game-tree search that judges a move by playing many random or guided games from it. | yes |
| multi-head attention | - | T4 `/ai/transformers/transformer-architecture/` | Several attention operations run side by side, each free to look for a different kind of relationship. | yes |
| multilayer perceptron | MLP | N1 `/ai/neural-networks/perceptron-to-mlp/` | A network of fully connected layers, each followed by an activation function. | yes |
| non-saturating loss | - | N9 `/ai/neural-networks/gans/` | The form of the generator's loss that still gives a strong gradient when the discriminator confidently rejects its samples. | yes |
| nucleus sampling | - | T5 `/ai/transformers/sampling/` | Sampling only from the smallest set of tokens whose probabilities add up to a chosen share, such as 90%. | yes |
| one-hot encoding | one-hot, one-hot vector | D1 `/ai/ml/preparing-data/` | Representing a category as a list of zeros with a single 1 in the position for that category. | yes |
| out-of-bag | - | L5 `/ai/ml/trees-and-forests/` | Said of the rows a tree did not see in its bootstrap sample, which can be used to test that tree for free. | yes |
| output gate | - | N7 `/ai/neural-networks/lstm-and-gru/` | The LSTM gate that decides how much of the cell state is revealed as the hidden state. | yes |
| overfitting | - | L1 `/ai/ml/learning-from-data/` | Fitting the training examples so closely, noise included, that the model does worse on new ones. | yes |
| padding | - | N7 `/ai/neural-networks/lstm-and-gru/` | Filler added so that inputs of different sizes fit one array; the filler positions are then ignored. | no |
| parallel corpus | - | N8 `/ai/neural-networks/sequence-to-sequence/` | A collection of sentences paired with their translations. | yes |
| parameters | weights | L1 `/ai/ml/learning-from-data/` | The adjustable numbers inside a model. Training means finding good values for them. | no |
| patch | patches | F4 `/ai/frontier/multimodal-models/` | A small square of an image, treated as one token. | no |
| perceptron | - | N1 `/ai/neural-networks/perceptron-to-mlp/` | A single artificial neuron: a weighted sum of its inputs followed by a yes-or-no threshold. | yes |
| perplexity | - | T1 `/ai/transformers/language-models/` | Two to the power of the cross-entropy: the number of equally likely choices the model acts as if it is choosing between at each step. | yes |
| pointwise mutual information | - | N5 `/ai/neural-networks/embeddings/` | How much more often two words occur together than they would by chance. | yes |
| pooling | max pooling | N4 `/ai/neural-networks/convolutional-networks/` | Shrinking a feature map by keeping one number, usually the largest, from each small block. | yes |
| positional encoding | - | T4 `/ai/transformers/transformer-architecture/` | Information added to each token's vector saying where in the sequence it sits. | yes |
| precision | - | L7 `/ai/ml/evaluating-models/` | Of the examples the model flagged, the share that were truly positive. | no |
| precision-recall curve | - | L7 `/ai/ml/evaluating-models/` | A plot of precision against recall as the decision threshold moves. Preferred to the ROC curve when positives are rare. | yes |
| pretrain | pre-training, pretraining | G1 `/ai/llms/gpt-1-2-3/` | To train a model on a very large general dataset first, before adapting it to anything specific. | yes |
| principal component analysis | PCA, first principal component | L6 `/ai/ml/clustering-and-pca/` | Finding the few directions along which data varies most, and describing each example by its position along them. | yes |
| prior | - | M3 `/ai/math/probability/` | What you believed before seeing the evidence, as a probability. | no |
| priority queue | - | S1 `/ai/search/a-star/` | A collection that always hands back its lowest-cost item next. | yes |
| probability distribution | - | M3 `/ai/math/probability/` | A list of every possible outcome with its probability. The probabilities sum to 1. | yes |
| probe | - | F6 `/ai/frontier/interpretability-and-safety/` | A simple method for reading a concept out of a model's activations. | no |
| prompt injection | - | G5 `/ai/llms/tools-and-agents/` | Text inside a document or tool result that is written to be mistaken for instructions. | yes |
| quantisation | - | F5 `/ai/frontier/efficient-inference/` | Storing each weight in fewer bits by rounding it to one of a small number of levels. | yes |
| query | - | T3 `/ai/transformers/attention/` | In attention, the vector a token uses to ask "what am I looking for?". It is compared with every key. | no |
| random forest | - | L5 `/ai/ml/trees-and-forests/` | Many decision trees, each trained on a bootstrap sample and a random subset of features, voting together. | yes |
| rank | - | G3 `/ai/llms/fine-tuning-and-lora/` | The number of independent patterns a matrix is built from. Low rank means a simple change. | no |
| recall | - | L7 `/ai/ml/evaluating-models/` | Of the truly positive examples, the share the model found. | no |
| receptive field | - | N4 `/ai/neural-networks/convolutional-networks/` | The patch of the input image that can affect one unit's output. | yes |
| recurrent | RNN | N6 `/ai/neural-networks/recurrent-networks/` | Said of a network whose output at one step is fed back in as input to the next step. | yes |
| reduction | reductions | M0 `/ai/math/numpy/` | An operation such as sum or mean that squashes one axis of an array into a single number per row or column. | no |
| regression | - | L1 `/ai/ml/learning-from-data/` | Predicting a number. | no |
| regularisation | - | L1 `/ai/ml/learning-from-data/` | Any change to training that discourages overfitting, usually by penalising large weights. | yes |
| ReLU | - | N1 `/ai/neural-networks/perceptron-to-mlp/` | The activation function that passes positive numbers unchanged and turns negative ones to zero. | yes |
| repetition penalty | - | T5 `/ai/transformers/sampling/` | Lowering the scores of tokens that have already been generated, to stop a model looping. | yes |
| reranker | - | G4 `/ai/llms/retrieval-augmented-generation/` | A second, slower model that reorders the retrieved passages by reading each one with the question. | yes |
| residual connection | - | T4 `/ai/transformers/transformer-architecture/` | Adding a layer's input to its output, giving information and gradients a path that skips the layer. | yes |
| residual stream | - | T4 `/ai/transformers/transformer-architecture/` | The running vector for each token that every layer of a transformer reads from and adds to. | yes |
| retrieval-augmented generation | RAG | G4 `/ai/llms/retrieval-augmented-generation/` | Fetching relevant documents and placing them in the prompt so the model answers from them. | yes |
| reward model | - | G2 `/ai/llms/base-model-to-assistant/` | A model trained on human comparisons to score how good a response is. | yes |
| ridge | L2 regularisation | L2 `/ai/ml/linear-regression/` | Linear regression with a penalty on the squared size of the weights. | no |
| RLHF | - | G2 `/ai/llms/base-model-to-assistant/` | Reinforcement learning from human feedback: improving a model using a reward model trained on people's preferences. | yes |
| RMSNorm | - | F1 `/ai/frontier/modern-transformer-stack/` | A cheaper relative of layer normalisation that divides by the root mean square and skips subtracting the mean. | yes |
| ROC curve | - | L7 `/ai/ml/evaluating-models/` | A plot of the share of positives caught against the share of negatives wrongly flagged, as the decision threshold moves. | yes |
| RoPE | - | F1 `/ai/frontier/modern-transformer-stack/` | Rotary position embedding: telling attention where tokens are by rotating query and key vectors by an angle that depends on position. | yes |
| router | - | F2 `/ai/frontier/mixture-of-experts/` | In a mixture of experts, the small layer that scores the experts for each token. | no |
| sampling | - | M3 `/ai/math/probability/` | Drawing a random outcome according to a probability distribution. | no |
| scaled dot-product attention | - | T3 `/ai/transformers/attention/` | The attention formula: score each query against every key with a dot product, turn scores into weights with a softmax, and average the values with those weights. | yes |
| seed | seeded generator | M0 `/ai/math/numpy/` | The number that fixes a random generator's stream, so a program gives the same "random" numbers on every run. | no |
| self-attention | - | T3 `/ai/transformers/attention/` | Attention where a sequence attends to itself: every token gathers information from the other tokens. | yes |
| self-consistency | - | F3 `/ai/frontier/reasoning-models/` | Sampling several answers to one question and taking the most common. | yes |
| self-supervised learning | self-supervised | N5 `/ai/neural-networks/embeddings/` | Learning where the answers are made from the data itself, such as hiding the next word and predicting it. | yes |
| sequence to sequence | seq2seq | N8 `/ai/neural-networks/sequence-to-sequence/` | Turning one sequence into another, such as a sentence into its translation, with an encoder and a decoder. | yes |
| shape | - | M0 `/ai/math/numpy/` | The size of an array along each of its directions, written as a tuple: (2, 3) is two rows of three. | no |
| shared expert | shared experts | F2 `/ai/frontier/mixture-of-experts/` | An expert in a mixture-of-experts layer that every token always uses, alongside the routed ones. | yes |
| shingles | - | D2 `/ai/llms/training-data/` | The overlapping runs of a few words that a text is broken into in order to compare it with other texts. | yes |
| sigmoid | - | L3 `/ai/ml/logistic-regression/` | The S-shaped function that squeezes any number into the range 0 to 1, so it can be read as a probability. | yes |
| slice | - | M0 `/ai/math/numpy/` | A stretch of an array chosen with a:b notation. It is a window onto the same memory, not a copy. | no |
| smoothing | - | T1 `/ai/transformers/language-models/` | Reserving a little probability for events never seen in the training text. | no |
| soft margin | - | L4 `/ai/ml/support-vector-machines/` | Allowing a few points inside or beyond the margin, for a penalty, so that one awkward point does not dictate the boundary. | yes |
| softmax | - | L3 `/ai/ml/logistic-regression/` | A function that turns a list of scores into probabilities: exponentiate each score, then divide by the total so they sum to 1. | yes |
| sparse autoencoder | - | F6 `/ai/frontier/interpretability-and-safety/` | A network trained to rewrite activations as a combination of a few items from a large dictionary of features. | yes |
| stacked | - | N8 `/ai/neural-networks/sequence-to-sequence/` | Said of recurrent layers placed on top of each other, each reading the hidden states of the one below. | no |
| standardisation | - | D1 `/ai/ml/preparing-data/` | Subtracting a column's mean and dividing by its spread, so every column is centred on 0 with a spread of 1. | yes |
| state-space model | - | F7 `/ai/frontier/beyond-the-transformer/` | A sequence model that keeps a fixed-size running state and updates it with each token, in time proportional to the length. | yes |
| steering | - | F6 `/ai/frontier/interpretability-and-safety/` | Changing a model's behaviour by adding a direction to its activations. | no |
| stochastic gradient descent | - | N3 `/ai/neural-networks/training-in-practice/` | Gradient descent where each step uses a mini-batch instead of the whole training set. | yes |
| stratified split | - | L7 `/ai/ml/evaluating-models/` | Splitting data so that each part keeps the same class proportions as the whole. | yes |
| stride | - | N4 `/ai/neural-networks/convolutional-networks/` | How many positions a convolution filter moves between one output and the next. | no |
| sub-agents | - | G5 `/ai/llms/tools-and-agents/` | Separate agent runs that a main agent starts for parts of a task, each with its own context. | yes |
| subwords | - | T2 `/ai/transformers/tokenization/` | Pieces of words used as tokens, so that rare words can be spelled out of common parts. | yes |
| superposition | - | F6 `/ai/frontier/interpretability-and-safety/` | A model representing more concepts than it has dimensions by using directions that overlap slightly. | yes |
| supervised fine-tuning | - | G2 `/ai/llms/base-model-to-assistant/` | Further training on examples of prompts with the desired responses. | yes |
| supervised learning | - | L1 `/ai/ml/learning-from-data/` | Learning from examples that come with the right answers. | yes |
| support vector machine | SVM | L4 `/ai/ml/support-vector-machines/` | A classifier that places its boundary so that the gap to the nearest points of each class is as wide as possible. | yes |
| support vectors | - | L4 `/ai/ml/support-vector-machines/` | The training points that sit on the edge of the margin. They alone decide where the boundary goes. | yes |
| SwiGLU | - | F1 `/ai/frontier/modern-transformer-stack/` | The gated activation function used in the feed-forward networks of many current LLMs. | yes |
| sycophancy | - | G2 `/ai/llms/base-model-to-assistant/` | A model telling users what they want to hear instead of what is true. | yes |
| synthetic data | - | D2 `/ai/llms/training-data/` | Training examples written by a model instead of collected from people. | yes |
| system prompt | - | G2 `/ai/llms/base-model-to-assistant/` | Instructions placed at the start of a conversation that the model is trained to give priority to. | yes |
| teacher forcing | - | N8 `/ai/neural-networks/sequence-to-sequence/` | Training a decoder by feeding it the correct previous item at each step, whatever it predicted itself. | yes |
| test set | - | L1 `/ai/ml/learning-from-data/` | Examples kept away from training and used once, at the end, to measure how well the model does on new data. | yes |
| test-time compute | - | F3 `/ai/frontier/reasoning-models/` | Computation spent while answering a question, as opposed to while training. | yes |
| TF-IDF | - | G4 `/ai/llms/retrieval-augmented-generation/` | Weighting a word by how often it occurs in a document and how rare it is across all documents. | yes |
| token | tokens | T1 `/ai/transformers/language-models/` | The unit of text a language model reads and writes: a word, part of a word, or a character. | no |
| tokenisation | - | T1 `/ai/transformers/language-models/` | Splitting text into tokens. | yes |
| tool | tools | G5 `/ai/llms/tools-and-agents/` | A function a model may ask the surrounding program to run for it. | no |
| topological order | - | N2 `/ai/neural-networks/backpropagation/` | An ordering of a graph's nodes in which every node comes after the nodes it depends on. | yes |
| trace | - | G5 `/ai/llms/tools-and-agents/` | The full record of one agent run: every message, tool call and result. | no |
| training cutoff | - | G1 `/ai/llms/gpt-1-2-3/` | The date a model's training data was collected. It knows nothing after it. | yes |
| training set | - | L1 `/ai/ml/learning-from-data/` | The examples a model learns from. | yes |
| translation equivariance | - | N4 `/ai/neural-networks/convolutional-networks/` | The property that shifting the input shifts the output by the same amount and changes nothing else. | yes |
| transpose | - | M0 `/ai/math/numpy/` | Swapping an array's rows and columns. | no |
| underfitting | - | L1 `/ai/ml/learning-from-data/` | A model too simple to capture the pattern even in its training examples. | yes |
| unembedding | - | T4 `/ai/transformers/transformer-architecture/` | The final step that turns a token's vector back into a score for every word in the vocabulary. | yes |
| unsupervised learning | unsupervised | L6 `/ai/ml/clustering-and-pca/` | Learning from examples with no answers attached, by finding structure in them. | yes |
| validation set | validation | N3 `/ai/neural-networks/training-in-practice/` | Examples kept away from training and used during development to make choices, such as when to stop. | no |
| value | - | T3 `/ai/transformers/attention/` | In attention, the vector a token hands over when another token attends to it. | no |
| vanishing gradient | - | N6 `/ai/neural-networks/recurrent-networks/` | The learning signal shrinking toward zero as it is passed back through many steps or layers. | yes |
| vector | - | M1 `/ai/math/vectors-and-matrices/` | An ordered list of numbers describing one thing, such as a film's scores for action, romance and comedy. | no |
| vectorising | - | M0 `/ai/math/numpy/` | Replacing a Python loop with one array expression that runs in compiled code. | yes |
| verifiable reward | - | F3 `/ai/frontier/reasoning-models/` | A training signal that a program can check, such as a test suite passing. | yes |
| view | - | M0 `/ai/math/numpy/` | An array that shares memory with another, so writing to one changes both. | no |
| Vision Transformer | - | F4 `/ai/frontier/multimodal-models/` | A transformer that takes an image as a sequence of patches. | yes |
| vocabulary | - | N5 `/ai/neural-networks/embeddings/` | The fixed list of words or tokens a model knows. | no |
| weight decay | - | N3 `/ai/neural-networks/training-in-practice/` | Shrinking every weight slightly at each step, a form of regularisation. | yes |
| weight sharing | - | N4 `/ai/neural-networks/convolutional-networks/` | Using the same weights at every position, so a pattern learned in one place is recognised everywhere. | yes |
| weight tying | - | G1 `/ai/llms/gpt-1-2-3/` | Using one matrix both to embed tokens on the way in and to score them on the way out. | yes |
| word2vec | - | N5 `/ai/neural-networks/embeddings/` | The 2013 method that learns word embeddings by training a small network to predict a word's neighbours. | yes |
| world model | world models | F4 `/ai/frontier/multimodal-models/` | A model that predicts what happens next in an environment, so that plans can be tried in imagination. | yes |
| zero-shot | - | G1 `/ai/llms/gpt-1-2-3/` | Doing a task from a description alone, with no examples. | yes |
| zero-shot classification | - | F4 `/ai/frontier/multimodal-models/` | Classifying an image by finding which of several text labels its embedding is closest to, with no training on those labels. | yes |
