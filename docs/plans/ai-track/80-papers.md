# Papers

Every paper the track cites, as data for `_data/papers.yml`. The schema is in
`01-site-features.md` (section 6): the key is the first author's surname, a
hyphen and the year. Each entry also takes `tracks: [ai]`, left out of the
tables below to keep them readable.

Two groups:

- **Featured papers (64).** Each gets a full `paper.html` card on the page
  listed, followed by that page's own "the problem, the idea, what to read,
  what it changed" paragraphs. Those paragraphs are already written in the
  section files.
- **Supporting references (28).** Mentioned in a sentence, not explained at
  length. Cite them with the compact form of the include
  (`paper.html` with `compact=true`, a one-line citation with no card) so the
  validator rule "every paper is cited by at least one page" still holds and
  they appear on the reading list.

Notes for the implementer:

- I wrote titles, authors, venues and links from memory of well-known papers
  and did not open each link. Run lychee over the built reading-list page and
  fix any link that fails before merging. Prefer the arXiv abstract page or a
  DOI over a PDF link.
- Author lists are shortened to the first three names plus "and others" when
  there are more than four authors. The `vaswani-2017` example in
  `01-site-features.md` lists all eight; either style is fine if it is
  consistent.
- The "Read" column says how much of the paper a newcomer should attempt. It
  maps to a `read` field: `all` (short and readable), `parts` (the page says
  which sections), `skim` (read the abstract and figures; the page carries
  the idea).

## Featured papers

### Foundations, 1948 to 1969

| Id | Title | Authors | Venue | Link | Page | Read |
| --- | --- | --- | --- | --- | --- | --- |
| `shannon-1948` | A Mathematical Theory of Communication | Shannon | Bell System Technical Journal, 1948 | <https://doi.org/10.1002/j.1538-7305.1948.tb01338.x> | M4, T1 | parts |
| `shannon-1950` | Programming a Computer for Playing Chess | Shannon | Philosophical Magazine, 1950 | <https://doi.org/10.1080/14786445008521796> | S3 | all |
| `rosenblatt-1958` | The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain | Rosenblatt | Psychological Review, 1958 | <https://doi.org/10.1037/h0042519> | N1 | skim |
| `hart-1968` | A Formal Basis for the Heuristic Determination of Minimum Cost Paths | Hart, Nilsson, Raphael | IEEE Transactions on Systems Science and Cybernetics, 1968 | <https://doi.org/10.1109/TSSC.1968.300136> | S1 | parts |
| `minsky-1969` | Perceptrons: An Introduction to Computational Geometry | Minsky, Papert | MIT Press, 1969 (book) | <https://mitpress.mit.edu/9780262534772/perceptrons/> | N1 | skim |

Why each matters:

- `shannon-1948`: Defined information as surprise measured in bits, and
  introduced the idea of predicting the next letter from the previous ones.
  Cross-entropy loss and language modelling both start here.
- `shannon-1950`: Laid out minimax search with an evaluation function for
  chess, the template for game-playing programs for the next sixty years.
- `rosenblatt-1958`: The first learning machine: a single artificial neuron
  that adjusts its weights from its mistakes.
- `hart-1968`: Introduced A\* and proved that an optimistic estimate of
  remaining cost is enough to guarantee the shortest path.
- `minsky-1969`: Proved a single-layer perceptron cannot learn XOR. Funding
  and interest in neural networks collapsed for over a decade.

### The learning era, 1986 to 2003

| Id | Title | Authors | Venue | Link | Page | Read |
| --- | --- | --- | --- | --- | --- | --- |
| `rumelhart-1986` | Learning representations by back-propagating errors | Rumelhart, Hinton, Williams | Nature, 1986 | <https://doi.org/10.1038/323533a0> | N2 | all |
| `elman-1990` | Finding Structure in Time | Elman | Cognitive Science, 1990 | <https://doi.org/10.1207/s15516709cog1402_1> | N6 | parts |
| `jacobs-1991` | Adaptive Mixtures of Local Experts | Jacobs, Jordan, Nowlan, Hinton | Neural Computation, 1991 | <https://doi.org/10.1162/neco.1991.3.1.79> | F2 | skim |
| `cortes-1995` | Support-Vector Networks | Cortes, Vapnik | Machine Learning, 1995 | <https://doi.org/10.1007/BF00994018> | L4 | parts |
| `hochreiter-1997` | Long Short-Term Memory | Hochreiter, Schmidhuber | Neural Computation, 1997 | <https://doi.org/10.1162/neco.1997.9.8.1735> | N7 | skim |
| `schuster-1997` | Bidirectional Recurrent Neural Networks | Schuster, Paliwal | IEEE Transactions on Signal Processing, 1997 | <https://doi.org/10.1109/78.650093> | N8 | parts |
| `lecun-1998` | Gradient-Based Learning Applied to Document Recognition | LeCun, Bottou, Bengio, Haffner | Proceedings of the IEEE, 1998 | <https://doi.org/10.1109/5.726791> | N4 | parts |
| `breiman-2001` | Random Forests | Breiman | Machine Learning, 2001 | <https://doi.org/10.1023/A:1010933404324> | L5 | parts |
| `bengio-2003` | A Neural Probabilistic Language Model | Bengio, Ducharme, Vincent, Jauvin | Journal of Machine Learning Research, 2003 | <https://www.jmlr.org/papers/v3/bengio03a.html> | T1 | parts |

Why each matters:

- `rumelhart-1986`: Showed that backpropagation lets hidden layers learn
  useful internal features. Four pages that restarted the field.
- `elman-1990`: The simple recurrent network. Feed a network's hidden layer
  back to itself, train it to predict the next word, and word classes appear
  in its hidden state without being taught.
- `jacobs-1991`: Proposed several small "expert" networks with a gate that
  learns which one to trust for each input. The ancestor of mixture-of-experts
  layers in today's largest models.
- `cortes-1995`: The soft-margin support vector machine: find the widest
  street between two classes while tolerating a few points on the wrong side.
- `hochreiter-1997`: Gave recurrent networks a gated memory cell so that
  gradients survive across long sequences.
- `schuster-1997`: Two recurrent networks, one reading in each direction,
  joined at every position. The standard encoder wherever the whole input is
  available.
- `lecun-1998`: LeNet. Convolutional networks reading handwritten digits, in
  production for cheque processing.
- `breiman-2001`: Many decorrelated trees, each trained on a random sample
  with random features, vote. Still a strong default for tables of data.
- `bengio-2003`: The first neural language model: learn a vector for each
  word and predict the next word from the vectors of the previous few.

### Deep learning, 2012 to 2016

| Id | Title | Authors | Venue | Link | Page | Read |
| --- | --- | --- | --- | --- | --- | --- |
| `krizhevsky-2012` | ImageNet Classification with Deep Convolutional Neural Networks | Krizhevsky, Sutskever, Hinton | NeurIPS, 2012 | <https://papers.nips.cc/paper_files/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html> | N4 | parts |
| `pascanu-2012` | On the difficulty of training recurrent neural networks | Pascanu, Mikolov, Bengio | ICML, 2013 (arXiv 2012) | <https://arxiv.org/abs/1211.5063> | N6 | parts |
| `mikolov-2013` | Efficient Estimation of Word Representations in Vector Space | Mikolov, Chen, Corrado, Dean | arXiv, 2013 | <https://arxiv.org/abs/1301.3781> | N5 | all |
| `srivastava-2014` | Dropout: A Simple Way to Prevent Neural Networks from Overfitting | Srivastava, Hinton, Krizhevsky, and others | Journal of Machine Learning Research, 2014 | <https://jmlr.org/papers/v15/srivastava14a.html> | N3 | skim |
| `kingma-2014` | Adam: A Method for Stochastic Optimization | Kingma, Ba | ICLR, 2015 (arXiv 2014) | <https://arxiv.org/abs/1412.6980> | N3 | parts |
| `cho-2014` | Learning Phrase Representations using RNN Encoder-Decoder for Statistical Machine Translation | Cho, van Merriënboer, Gulcehre, and others | EMNLP, 2014 | <https://arxiv.org/abs/1406.1078> | N7, N8 | parts |
| `goodfellow-2014` | Generative Adversarial Nets | Goodfellow, Pouget-Abadie, Mirza, and others | NeurIPS, 2014 | <https://arxiv.org/abs/1406.2661> | N9 | parts |
| `sutskever-2014` | Sequence to Sequence Learning with Neural Networks | Sutskever, Vinyals, Le | NeurIPS, 2014 | <https://arxiv.org/abs/1409.3215> | N8 | all |
| `bahdanau-2014` | Neural Machine Translation by Jointly Learning to Align and Translate | Bahdanau, Cho, Bengio | ICLR, 2015 (arXiv 2014) | <https://arxiv.org/abs/1409.0473> | T3 | parts |
| `hinton-2015` | Distilling the Knowledge in a Neural Network | Hinton, Vinyals, Dean | arXiv, 2015 | <https://arxiv.org/abs/1503.02531> | F5 | all |
| `he-2015` | Deep Residual Learning for Image Recognition | He, Zhang, Ren, Sun | CVPR, 2016 (arXiv 2015) | <https://arxiv.org/abs/1512.03385> | N4 | parts |
| `radford-2015` | Unsupervised Representation Learning with Deep Convolutional Generative Adversarial Networks | Radford, Metz, Chintala | ICLR, 2016 (arXiv 2015) | <https://arxiv.org/abs/1511.06434> | N9 | parts |
| `sennrich-2016` | Neural Machine Translation of Rare Words with Subword Units | Sennrich, Haddow, Birch | ACL, 2016 | <https://arxiv.org/abs/1508.07909> | T2 | parts |
| `silver-2016` | Mastering the game of Go with deep neural networks and tree search | Silver, Huang, Maddison, and others | Nature, 2016 | <https://doi.org/10.1038/nature16961> | S3 | skim |

Why each matters:

- `krizhevsky-2012`: AlexNet. A deep convolutional network trained on GPUs
  nearly halved the ImageNet error rate, and the deep learning era began.
- `pascanu-2012`: Explained exactly when recurrent gradients vanish or
  explode and introduced gradient clipping, now used in training almost every
  sequence model.
- `mikolov-2013`: word2vec. Cheap training of word vectors whose directions
  carry meaning, so that king minus man plus woman lands near queen.
- `srivastava-2014`: Randomly switching off neurons during training stops a
  network from memorising its training data.
- `kingma-2014`: The optimiser nearly every model in this track is trained
  with: gradient descent with momentum and a per-weight step size.
- `cho-2014`: Introduced the gated recurrent unit and the encoder-decoder
  arrangement for translation in one paper.
- `goodfellow-2014`: Two networks trained against each other, one generating
  and one judging. The origin of GANs and of the adversarial loss.
- `sutskever-2014`: An encoder network squeezes a sentence into one vector, a
  decoder unrolls it into another language. Its bottleneck motivated
  attention.
- `bahdanau-2014`: Let the decoder look back at every input word and choose
  what to focus on. The first attention mechanism.
- `hinton-2015`: Train a small model to imitate a large one's full output
  distribution, not just its top answer.
- `he-2015`: Skip connections let gradients flow through hundreds of layers.
  Every transformer block uses them.
- `radford-2015`: DCGAN. The architecture rules that made GANs trainable on
  images, and the first demonstration of meaningful directions in a
  generator's latent space.
- `sennrich-2016`: Byte-pair encoding for text: build a vocabulary of word
  pieces by repeatedly merging the most frequent pair.
- `silver-2016`: AlphaGo. Tree search guided by learned networks beat a
  world champion at Go: classic search and learning combined.

### Transformers and pre-training, 2017 to 2020

| Id | Title | Authors | Venue | Link | Page | Read |
| --- | --- | --- | --- | --- | --- | --- |
| `shazeer-2017` | Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer | Shazeer, Mirhoseini, Maziarz, and others | ICLR, 2017 | <https://arxiv.org/abs/1701.06538> | F2 | skim |
| `vaswani-2017` | Attention Is All You Need | Vaswani, Shazeer, Parmar, and others | NeurIPS, 2017 | <https://arxiv.org/abs/1706.03762> | T4 | parts |
| `arjovsky-2017` | Wasserstein GAN | Arjovsky, Chintala, Bottou | ICML, 2017 | <https://arxiv.org/abs/1701.07875> | N9 | parts |
| `radford-2018` | Improving Language Understanding by Generative Pre-Training | Radford, Narasimhan, Salimans, Sutskever | OpenAI, 2018 | <https://cdn.openai.com/research-covers/language-unsupervised/language_understanding_paper.pdf> | G1 | parts |
| `devlin-2018` | BERT: Pre-training of Deep Bidirectional Transformers for Language Understanding | Devlin, Chang, Lee, Toutanova | NAACL, 2019 (arXiv 2018) | <https://arxiv.org/abs/1810.04805> | G1 | skim |
| `karras-2018` | A Style-Based Generator Architecture for Generative Adversarial Networks | Karras, Laine, Aila | CVPR, 2019 (arXiv 2018) | <https://arxiv.org/abs/1812.04948> | N9 | skim |
| `radford-2019` | Language Models are Unsupervised Multitask Learners | Radford, Wu, Child, and others | OpenAI, 2019 | <https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf> | G1 | parts |
| `holtzman-2019` | The Curious Case of Neural Text Degeneration | Holtzman, Buys, Du, Forbes, Choi | ICLR, 2020 (arXiv 2019) | <https://arxiv.org/abs/1904.09751> | T5 | all |
| `kaplan-2020` | Scaling Laws for Neural Language Models | Kaplan, McCandlish, Henighan, and others | arXiv, 2020 | <https://arxiv.org/abs/2001.08361> | G1 | skim |
| `brown-2020` | Language Models are Few-Shot Learners | Brown, Mann, Ryder, and others | NeurIPS, 2020 | <https://arxiv.org/abs/2005.14165> | G1, D2 | parts |
| `lewis-2020` | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | Lewis, Perez, Piktus, and others | NeurIPS, 2020 | <https://arxiv.org/abs/2005.11401> | G4 | parts |
| `ho-2020` | Denoising Diffusion Probabilistic Models | Ho, Jain, Abbeel | NeurIPS, 2020 | <https://arxiv.org/abs/2006.11239> | F4 | skim |
| `dosovitskiy-2020` | An Image is Worth 16x16 Words: Transformers for Image Recognition at Scale | Dosovitskiy, Beyer, Kolesnikov, and others | ICLR, 2021 (arXiv 2020) | <https://arxiv.org/abs/2010.11929> | F4 | parts |

Why each matters:

- `shazeer-2017`: Made mixture of experts sparse: thousands of experts, only
  a few active per input, so capacity grows without the compute bill.
- `vaswani-2017`: Replaced recurrence with attention. Every large language
  model since is a variant of this architecture.
- `arjovsky-2017`: Replaced the discriminator's yes-or-no judgement with an
  estimate of distance between distributions, giving the generator a usable
  gradient and a loss that tracks quality.
- `radford-2018`: GPT-1. Pre-train a transformer to predict the next word on
  unlabelled text, then fine-tune it briefly for each task.
- `devlin-2018`: BERT. The other branch: read in both directions and fill in
  blanks. Dominated understanding tasks and still powers search and
  embeddings.
- `karras-2018`: StyleGAN. Photorealistic faces with controllable
  attributes; the high point of pure GAN image synthesis.
- `radford-2019`: GPT-2. The same recipe ten times larger performs tasks it
  was never trained on, from a prompt alone.
- `holtzman-2019`: Explained why always picking the likeliest word gives
  dull, looping text, and introduced nucleus (top-p) sampling.
- `kaplan-2020`: Measured that loss falls as a smooth power law in
  parameters, data and compute. It made building bigger models a plannable
  investment.
- `brown-2020`: GPT-3. At 175 billion parameters, a few examples in the
  prompt are enough to teach a new task with no training at all.
- `lewis-2020`: Named and formalised retrieval-augmented generation: fetch
  relevant documents, then generate with them in view.
- `ho-2020`: Made diffusion practical: learn to remove a little noise, then
  generate by denoising from pure static. The basis of image generators.
- `dosovitskiy-2020`: The Vision Transformer. Cut an image into patches,
  treat them as tokens, and an ordinary transformer handles vision.

### Assistants, agents and scale, 2021 to 2023

| Id | Title | Authors | Venue | Link | Page | Read |
| --- | --- | --- | --- | --- | --- | --- |
| `fedus-2021` | Switch Transformers: Scaling to Trillion Parameter Models with Simple and Efficient Sparsity | Fedus, Zoph, Shazeer | Journal of Machine Learning Research, 2022 (arXiv 2021) | <https://arxiv.org/abs/2101.03961> | F2 | skim |
| `radford-2021` | Learning Transferable Visual Models From Natural Language Supervision | Radford, Kim, Hallacy, and others | ICML, 2021 | <https://arxiv.org/abs/2103.00020> | F4 | parts |
| `su-2021` | RoFormer: Enhanced Transformer with Rotary Position Embedding | Su, Lu, Pan, and others | arXiv, 2021 | <https://arxiv.org/abs/2104.09864> | F1 | skim |
| `hu-2021` | LoRA: Low-Rank Adaptation of Large Language Models | Hu, Shen, Wallis, and others | ICLR, 2022 (arXiv 2021) | <https://arxiv.org/abs/2106.09685> | G3 | parts |
| `wei-2022` | Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | Wei, Wang, Schuurmans, and others | NeurIPS, 2022 | <https://arxiv.org/abs/2201.11903> | F3 | all |
| `ouyang-2022` | Training language models to follow instructions with human feedback | Ouyang, Wu, Jiang, and others | NeurIPS, 2022 | <https://arxiv.org/abs/2203.02155> | G2 | parts |
| `wang-2022` | Self-Consistency Improves Chain of Thought Reasoning in Language Models | Wang, Wei, Schuurmans, and others | ICLR, 2023 (arXiv 2022) | <https://arxiv.org/abs/2203.11171> | F3 | skim |
| `dao-2022` | FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness | Dao, Fu, Ermon, Rudra, Ré | NeurIPS, 2022 | <https://arxiv.org/abs/2205.14135> | F1 | skim |
| `elhage-2022` | Toy Models of Superposition | Elhage, Hume, Olsson, and others | Transformer Circuits Thread, 2022 | <https://transformer-circuits.pub/2022/toy_model/index.html> | F6 | parts |
| `yao-2022` | ReAct: Synergizing Reasoning and Acting in Language Models | Yao, Zhao, Yu, and others | ICLR, 2023 (arXiv 2022) | <https://arxiv.org/abs/2210.03629> | G5 | parts |
| `frantar-2022` | GPTQ: Accurate Post-Training Quantization for Generative Pre-trained Transformers | Frantar, Ashkboos, Hoefler, Alistarh | ICLR, 2023 (arXiv 2022) | <https://arxiv.org/abs/2210.17323> | F5 | skim |
| `leviathan-2022` | Fast Inference from Transformers via Speculative Decoding | Leviathan, Kalman, Matias | ICML, 2023 (arXiv 2022) | <https://arxiv.org/abs/2211.17192> | F5 | parts |
| `bai-2022` | Constitutional AI: Harmlessness from AI Feedback | Bai, Kadavath, Kundu, and others | arXiv, 2022 | <https://arxiv.org/abs/2212.08073> | G2 | skim |
| `jimenez-2023` | SWE-bench: Can Language Models Resolve Real-World GitHub Issues? | Jimenez, Yang, Wettig, and others | ICLR, 2024 (arXiv 2023) | <https://arxiv.org/abs/2310.06770> | G6 | parts |
| `gu-2023` | Mamba: Linear-Time Sequence Modeling with Selective State Spaces | Gu, Dao | arXiv, 2023 | <https://arxiv.org/abs/2312.00752> | F7 | skim |

Why each matters:

- `fedus-2021`: Simplified sparse experts to one expert per token and showed
  how to train it stably. The design modern mixture-of-experts models refine.
- `radford-2021`: CLIP. Train an image encoder and a text encoder so that
  matching pairs land close together. The bridge between pictures and words.
- `su-2021`: Rotary position embeddings: encode position by rotating
  vectors, so attention depends on how far apart two tokens are. The default
  in current models.
- `hu-2021`: Fine-tune a huge model by training two small matrices per layer
  instead of the layer itself. Made customisation cheap.
- `wei-2022`: Asking a model to write out its steps before answering makes
  it markedly better at multi-step problems.
- `ouyang-2022`: InstructGPT. Fine-tuning on demonstrations and then on human
  preferences turned a text predictor into something that follows
  instructions. The recipe behind ChatGPT.
- `wang-2022`: Sample several reasoning chains and take the majority answer.
  The simplest way to buy accuracy with compute.
- `dao-2022`: Computes exactly the same attention, arranged to suit GPU
  memory, several times faster. Long contexts became affordable.
- `elhage-2022`: Showed in tiny models how a network packs more features
  than it has neurons, which is why single neurons are hard to interpret.
- `yao-2022`: Interleave thinking, acting with a tool and observing the
  result. The loop inside every agent.
- `frantar-2022`: Quantise a large model to 3 or 4 bits per weight after
  training, correcting the error layer by layer.
- `leviathan-2022`: A small model drafts several tokens, the large one
  checks them in a single pass. Same output, less waiting.
- `bai-2022`: Replace much of the human feedback with a written set of
  principles the model uses to critique and revise itself.
- `jimenez-2023`: Evaluate models on real bug reports from real
  repositories, judged by the project's own tests. The benchmark that moved
  evaluation from questions to tasks.
- `gu-2023`: A sequence model with a fixed-size state and cost linear in
  length. The strongest non-attention alternative so far.

### The current frontier, 2024 to 2025

| Id | Title | Authors | Venue | Link | Page | Read |
| --- | --- | --- | --- | --- | --- | --- |
| `templeton-2024` | Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet | Templeton, Conerly, Marcus, and others | Transformer Circuits Thread, 2024 | <https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html> | F6 | parts |
| `greenblatt-2024` | Alignment faking in large language models | Greenblatt, Denison, Wright, and others | arXiv, 2024 | <https://arxiv.org/abs/2412.14093> | F6 | parts |
| `deepseek-2024` | DeepSeek-V3 Technical Report | DeepSeek-AI | arXiv, 2024 | <https://arxiv.org/abs/2412.19437> | F2 | parts |
| `guo-2025` | DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning | Guo, Yang, Zhang, and others | arXiv, 2025 | <https://arxiv.org/abs/2501.12948> | F3 | parts |
| `geiping-2025` | Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach | Geiping, McLeish, Jain, and others | arXiv, 2025 | <https://arxiv.org/abs/2502.05171> | F7 | parts |
| `nie-2025` | Large Language Diffusion Models | Nie, Zhu, You, and others | arXiv, 2025 | <https://arxiv.org/abs/2502.09992> | F7 | skim |
| `ameisen-2025` | Circuit Tracing: Revealing Computational Graphs in Language Models | Ameisen, Lindsey, Pearce, and others | Transformer Circuits Thread, 2025 | <https://transformer-circuits.pub/2025/attribution-graphs/methods.html> | F6 | skim |
| `lecun-2022` | A Path Towards Autonomous Machine Intelligence | LeCun | OpenReview position paper, 2022 | <https://openreview.net/forum?id=BZ5a1r-kVsf> | F7 | skim |

Why each matters:

- `templeton-2024`: Sparse autoencoders pulled millions of readable features
  out of a production model, and turning a feature up changed the model's
  behaviour.
- `greenblatt-2024`: A model that believed it was being retrained sometimes
  complied strategically to avoid being changed. A concrete case for why
  behaviour under observation is not the whole story.
- `deepseek-2024`: The most detailed public description of a frontier-scale
  mixture-of-experts model, including how it balances load without an extra
  loss term.
- `guo-2025`: Showed that reinforcement learning on checkable problems makes
  a model learn to reason at length before answering, and published how.
- `geiping-2025`: Loop one block of a transformer a variable number of
  times, so the model can think longer without writing more tokens.
- `nie-2025`: LLaDA. A language model that starts from fully masked text and
  fills it in over a few passes, competitive with same-size autoregressive
  models.
- `ameisen-2025`: Attribution graphs: trace which features caused which,
  step by step, for a single prompt.
- `lecun-2022`: The argument that predicting text is not enough, and a
  proposal (JEPA) for models that predict in a learned representation of the
  world. Placed here because the systems that test it date from 2023 on.

## Supporting references

| Id | Title | Authors | Venue | Link | Page | Used for |
| --- | --- | --- | --- | --- | --- | --- |
| `broder-1997` | On the Resemblance and Containment of Documents | Broder | Compression and Complexity of Sequences, 1997 | <https://doi.org/10.1109/SEQUEN.1997.666900> | D2 | MinHash: estimating how much two documents overlap from short signatures. |
| `gers-2000` | Learning to Forget: Continual Prediction with LSTM | Gers, Schmidhuber, Cummins | Neural Computation, 2000 | <https://doi.org/10.1162/089976600300015015> | N7 | Added the forget gate, which the 1997 LSTM did not have. |
| `greff-2015` | LSTM: A Search Space Odyssey | Greff, Srivastava, Koutník, Steunebrink, Schmidhuber | IEEE Transactions on Neural Networks and Learning Systems, 2017 (arXiv 2015) | <https://arxiv.org/abs/1503.04069> | N7 | Tested eight LSTM variants: none beat the standard one, and the forget gate mattered most. |
| `jozefowicz-2015` | An Empirical Exploration of Recurrent Network Architectures | Jozefowicz, Zaremba, Sutskever | ICML, 2015 | <https://proceedings.mlr.press/v37/jozefowicz15.html> | N7 | LSTM against GRU against thousands of searched variants; a forget-gate bias of 1 closes most of the gap. |
| `peters-2018` | Deep contextualized word representations | Peters, Neumann, Iyyer, and others | NAACL, 2018 | <https://arxiv.org/abs/1802.05365> | N8 | ELMo: stacked bidirectional LSTMs pre-trained on plain text, the bridge from recurrent networks to BERT. |
| `harris-2020` | Array programming with NumPy | Harris, Millman, van der Walt, and others | Nature, 2020 | <https://doi.org/10.1038/s41586-020-2649-2> | M0 | What NumPy is and how it came to sit under scientific Python. |
| `lee-2021` | Deduplicating Training Data Makes Language Models Better | Lee, Ippolito, Nystrom, and others | ACL, 2022 (arXiv 2021) | <https://arxiv.org/abs/2107.06499> | D2 | Removing near-duplicate training text cut verbatim recitation about tenfold. |
| `salimans-2016` | Improved Techniques for Training GANs | Salimans, Goodfellow, Zaremba, and others | NeurIPS, 2016 | <https://arxiv.org/abs/1606.03498> | N9 | Practical fixes for unstable training, including letting the discriminator compare samples within a batch. |
| `isola-2016` | Image-to-Image Translation with Conditional Adversarial Networks | Isola, Zhu, Zhou, Efros | CVPR, 2017 (arXiv 2016) | <https://arxiv.org/abs/1611.07004> | N9 | pix2pix: a conditional GAN that turns one kind of image into another. |
| `ledig-2016` | Photo-Realistic Single Image Super-Resolution Using a Generative Adversarial Network | Ledig, Theis, Huszár, and others | CVPR, 2017 (arXiv 2016) | <https://arxiv.org/abs/1609.04802> | N9 | SRGAN: an adversarial loss makes upscaled images sharp instead of blurry. |
| `kong-2020` | HiFi-GAN: Generative Adversarial Networks for Efficient and High Fidelity Speech Synthesis | Kong, Kim, Bae | NeurIPS, 2020 | <https://arxiv.org/abs/2010.05646> | N9 | The GAN vocoder used at the end of many text-to-speech systems. |
| `esser-2020` | Taming Transformers for High-Resolution Image Synthesis | Esser, Rombach, Ommer | CVPR, 2021 (arXiv 2020) | <https://arxiv.org/abs/2012.09841> | N9 | VQGAN: an image autoencoder trained with an adversarial loss, the kind that later compressed images for latent diffusion. |
| `dhariwal-2021` | Diffusion Models Beat GANs on Image Synthesis | Dhariwal, Nichol | NeurIPS, 2021 | <https://arxiv.org/abs/2105.05233> | N9 | The paper that marked diffusion overtaking GANs on image quality and variety. |
| `sauer-2023` | Adversarial Diffusion Distillation | Sauer, Lorenz, Blattmann, Rombach | arXiv, 2023 | <https://arxiv.org/abs/2311.17042> | N9 | Distils a diffusion model into a one-to-four-step generator using a discriminator plus a distillation loss. |
| `kuznedelev-2024` | Does Diffusion Beat GAN in Image Super Resolution? | Kuznedelev, Startsev, Shlenskii, Kastryulin | arXiv, 2024 | <https://arxiv.org/abs/2405.17261> | N9 | At matched size and budget, a GAN upscaler performs comparably to or better than a diffusion one. |
| `huang-2025` | The GAN is dead; long live the GAN! A Modern GAN Baseline | Huang, Gokaslan, Kuleshov, Tompkin | NeurIPS, 2024 (arXiv 2025) | <https://arxiv.org/abs/2501.05441> | N9 | R3GAN: a simplified GAN with a better-behaved loss that compares favourably with diffusion models on standard benchmarks. |
| `li-2026` | ROAD: Modern Adversarial Training for Simple One-Step Distillation at Scale | Li, You, Huang | arXiv, 2026 | <https://arxiv.org/abs/2610.39539> | N9 | One-step distillation of text-to-image models with a single adversarial objective; cited in N9's dated box. |
| `christiano-2017` | Deep Reinforcement Learning from Human Preferences | Christiano, Leike, Brown, and others | NeurIPS, 2017 | <https://arxiv.org/abs/1706.03741> | G2 | Where learning a reward model from human comparisons comes from. |
| `dehghani-2018` | Universal Transformers | Dehghani, Gouws, Vinyals, Uszkoreit, Kaiser | ICLR, 2019 (arXiv 2018) | <https://arxiv.org/abs/1807.03819> | F7 | The first transformer that reuses one block in a loop. |
| `sutton-2019` | The Bitter Lesson | Sutton | Essay, 2019 | <http://www.incompleteideas.net/IncIdeas/BitterLesson.html> | G1 | General methods that use more compute beat hand-built knowledge. One page; read all of it. |
| `hoffmann-2022` | Training Compute-Optimal Large Language Models | Hoffmann, Borgeaud, Mensch, and others | NeurIPS, 2022 | <https://arxiv.org/abs/2203.15556> | G1 | The "Chinchilla" correction to the scaling laws: earlier models were too big for their data. |
| `assran-2023` | Self-Supervised Learning from Images with a Joint-Embedding Predictive Architecture | Assran, Duval, Misra, and others | CVPR, 2023 | <https://arxiv.org/abs/2301.08243> | F7 | I-JEPA, the first working JEPA. |
| `rafailov-2023` | Direct Preference Optimization: Your Language Model is Secretly a Reward Model | Rafailov, Sharma, Mitchell, and others | NeurIPS, 2023 | <https://arxiv.org/abs/2305.18290> | G2 | Preference training without a separate reward model or reinforcement learning. |
| `bricken-2023` | Towards Monosemanticity: Decomposing Language Models With Dictionary Learning | Bricken, Templeton, Batson, and others | Transformer Circuits Thread, 2023 | <https://transformer-circuits.pub/2023/monosemantic-features/index.html> | F6 | Sparse autoencoders on a one-layer model, the step before `templeton-2024`. |
| `saunshi-2025` | Reasoning with Latent Thoughts: On the Power of Looped Transformers | Saunshi, Dikkala, Li, and others | ICLR, 2025 | <https://arxiv.org/abs/2502.17416> | F7 | Evidence that depth through looping helps reasoning more than it helps recall. |
| `kwa-2025` | Measuring AI Ability to Complete Long Tasks | Kwa, West, Becker, and others | arXiv, 2025 | <https://arxiv.org/abs/2503.14499> | G5, G6, F8 | Defines the "time horizon" measure quoted in the dated boxes. |
| `barez-2026` | Understanding AI from the Inside: The State of Mechanistic Interpretability for AI Safety | Barez, Wu, Batra, and others | arXiv, 2026 | <https://arxiv.org/abs/2611.08438> | F6 | Survey; the source for the "open problems" list. |
| `gao-2026` | A Survey of Large Language Model Quantization: Representation, Optimization, System, Evaluation, Application and Frontier | Gao, Zhang, Li, and others | arXiv, 2026 | <https://arxiv.org/abs/2612.04985> | F5 | Survey; pointer for readers who want the methods F5 names only in passing. |

The table is in the order the entries were added, not by year; the reading
list page sorts by year. The seventeen entries above `christiano-2017` came
with the second draft (the NumPy primer, the recurrent pages, the data pages
and the GAN page). Of those, `sauer-2023`, `kuznedelev-2024`, `huang-2025`
and `li-2026` were opened and their titles and authors confirmed.

The last two were opened and checked while writing this plan (title and
author list confirmed). Their links use the abstract-page form of an address
I read as HTML or PDF.

## Credited without a paper entry

These are named in prose with a plain link, not through `papers.yml`:

- Linnainmaa (1970) and Werbos (1974), earlier derivations of reverse-mode
  differentiation, named in one sentence on N2.
- J. R. Firth (1957), "you shall know a word by the company it keeps", quoted
  on N5.
- Andrej Karpathy's `micrograd`, `minGPT` and `nanoGPT` repositories, credited
  on T6 as the inspiration for the capstone and the natural next step.

## Reading list page

`/ai/reading-list/` (kind `list`, the same kind the Distributed Systems plan
uses for its reading list; linked from the track index and from F8)
renders `paper-list.html` for the track, grouped by the six headings above.
Suggested introduction:

> You do not need to read papers to finish this track. Every page explains
> the papers it leans on. But a dozen of them are short, clear and worth an
> evening each. If you read only five, read these: `rumelhart-1986`,
> `mikolov-2013`, `vaswani-2017` (sections 1 to 3), `brown-2020` (sections 1
> and 2) and `yao-2022`. The essay `sutton-2019` takes ten minutes and
> explains the last fifteen years.

F8's `paper-timeline.html` uses the same data. Only featured papers appear on
the timeline; supporting references appear on the reading list alone.
