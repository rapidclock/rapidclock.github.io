# Section 5: language models, attention and the transformer

Six pages, and the centre of the track. T1 and T2 say *what* a language model
predicts and in what units. T3 and T4 say *how* a transformer does it. T5 says
how a prediction becomes text. T6 assembles everything into one program the
reader can run and take apart.

Every page here should be readable by someone who came down the depth-first
route and met embeddings two pages ago.

---

## T1. Language models

| Field | Value |
| --- | --- |
| URL | `/ai/transformers/language-models/` |
| Level, time | Beginner, 15 min |
| Builds on | M3, M4 |
| Leads to | T2, T5 |
| Program | `code/t1_bigram_lm.py` |
| Visual | `bigram-model` (tier 1) |
| Paper | `bengio-2003` |
| Description | A language model does one thing: given some text, it says how likely each possible next piece is. Build the simplest one by counting, score it, generate from it, and see exactly what it lacks. |

### The problem

Your phone's keyboard suggests the next word. A translation system must
choose between "I saw her duck" and "I saw her dock". A chatbot writes an
essay. All three need the same capability: judging which continuations of a
text are plausible. What is the simplest program that has it?

### Building the idea

**Step 1: the definition.** A **language model** takes a sequence of tokens
and returns a probability distribution (M3) over what comes next. That is the
whole interface. GPT-2, GPT-6 and the model on this page differ in how good
the distribution is, not in what kind of thing they are.

**Step 2: the training data labels itself.** Take any text. Every position
gives a training example for free: the words so far are the input, the word
that actually came next is the label. No human annotation. This is
**self-supervised** learning, and it is why language models can be trained on
a large part of the internet.

**Step 3: the simplest model: count pairs.** For every word, count which
words follow it in the training text, and turn the counts into probabilities.
In the program's tiny corpus, after "the" comes "cat" or "dog" a third of the
time each, "mat" or "rug" a sixth each. After "sat" comes "on", always. This
is a **bigram** model: it looks at one previous word.

**Step 4: generate by sampling, repeatedly.** Start with a word. Look up its
distribution, sample the next word (M3), append it, repeat. The program
produces "the rug . the cat chased the dog sat on the rug ." Every adjacent
pair is plausible; the whole is not. Generating one token at a time, each
conditioned on what came before, is called **autoregressive** generation, and
every LLM does exactly this.

**Step 5: score it with cross-entropy.** Run the model over held-out text and
average `−log(probability it gave the word that actually came next)`: the
loss from M4. Its exponent is **perplexity**: roughly, how many words the
model is torn between at each step. The bigram model scores 1.86 on its tiny
corpus; guessing uniformly over nine words scores 9. Lower is better.

**Step 6: why counting fails.** Look at more context (three words, five) and
the table explodes: with 50,000 words there are 10¹⁴ possible three-word
contexts, almost none of which appear in any corpus. And the table cannot
generalise: having seen "the cat sat" tells it nothing about "the kitten
sat", because to a table those are unrelated keys.

**Step 7: the neural fix.** Replace the table with a network: embed each
context word (N5), feed the embeddings to a network, output a distribution
over the vocabulary with softmax (L3), train with cross-entropy by
backpropagation. Similar words have similar embeddings, so what is learned
for "cat" transfers to "kitten". Bengio's 2003 model did this with a fixed
window of a few words. The rest of this section is about one question: how to
let that network use *all* the previous words well.

### Pseudocode

```text
train(tokens):
    for each adjacent pair (previous, next):
        count[previous][next] += 1
    probability[previous][next] = count[previous][next] / total for previous

loss(tokens):
    return average of -log(probability[previous][next]) over the text

generate(start, n):
    text = [start]
    repeat n times:
        next = sample from probability[last token of text]
        append next to text
```

### The paper

`bengio-2003`, "A Neural Probabilistic Language Model".

- **The problem they had.** Count-based models hit "the curse of
  dimensionality": almost every long context is new.
- **The idea.** Learn a vector for each word and a network that predicts the
  next word from the vectors of the previous few, both at once. Words used
  alike get similar vectors, so the model generalises to contexts it has
  never seen.
- **What to read.** Sections 1 and 2; figure 1 is the architecture, and it is
  recognisably the ancestor of GPT: embeddings in, softmax over the vocabulary
  out.
- **What it changed.** It introduced learned word embeddings and the neural
  language model. Everything since is scaling and better architecture.

Also link `shannon-1948` (page M4): section 3 of that paper generates English
from letter and word n-gram statistics, by hand, seventy years before GPT.

### Try it yourself: `bigram-model`

Stage 720×400. Left: the transition table as a grid of `cell`s (rows are the
previous word, columns the next, shade is probability). Bottom: the generated
text so far. Right: a `bars` chart of the current row.

- Fields: corpus (a short editable text; presets "Cats and dogs", "A nursery
  rhyme"), start word, seed.
- Frames: highlight the last word's row (amber); show its bars; a marker
  lands on the sampled word (seeded); the word is appended. Caption: "After
  'sat' the model has only ever seen 'on', so the choice is forced."
- "Score a sentence" action: type a sentence; each word is annotated with the
  probability the model gave it and its surprise in bits; unseen pairs turn
  `warn` with probability 0.
- Panel: loss and perplexity of the corpus under the model.

Things to try: generate twenty words and find where the text stops making
sense; score a sentence containing a pair the corpus never had; edit the
corpus and watch the table change.

### Getting the data ready

- **A language model reproduces its corpus.** Count-based or neural, it can only predict what resembles the text it was built from. Choosing that text is the main design decision; D2 covers how it is done at scale.
- **Decide the unit.** This page splits on spaces, so "cat" and "cat." are different words. T2 replaces that with tokens.
- **Plan for the unseen.** Any pair of words that never occurred gets probability zero, and one zero makes a whole sentence impossible. Reserve a little probability for unseen events, which is called **smoothing**.
- **Hold text out.** Measure perplexity on text that was not used for counting, or the number rewards memorising.

### Build it by hand

The full section is written out in
[build-by-hand/t1-language-models.md](build-by-hand/t1-language-models.md) and
goes on the page as it stands, between "Try it yourself" and "In code". Every
code fragment in it is cut from this page's program.

- **The reader ends with:** the smallest possible language model: it learns
  from six sentences which word follows which, scores itself, and writes new
  text.
- **Before starting:** M3 and M4.
- **The builds:**
  1. Some text to learn from
  2. Train by counting
  3. Score the model
  4. Generate
  5. Look inside, score, and sample
- **Check it:** the program's full output, then one deliberate bug
  (`out.append(rng.choices(list(options), weights=list(options.values()))[0])`
  becomes `out.append(max(options, key=options.get))`) with the output it
  really produces.
- **Take it further:** 4 exercises.

### In code

`t1_bigram_lm.py`. Output: the two distributions, loss 0.622 nats and perplexity 1.86 against 2.197 and 9 for a
uniform guess, and one sampled sentence.

### Where it shows up

- **Every LLM** is trained with this objective and generates this way.
- **n-gram models** still run in keyboards, spelling correction and speech
  recognition where memory and latency are tight (KenLM).
- **Compression:** a language model plus arithmetic coding is a text
  compressor, and the best text compressors today are LLMs.

### Limits

- A fixed, short context cannot capture agreement or reference across a
  sentence, let alone a document.
- Zero counts: anything unseen gets probability 0 unless smoothed.
- No sharing between similar words.

### Check yourself

- *What does a language model output?* A probability for every token in the
  vocabulary, given the tokens so far.
- *Why is no labelling needed to train one?* The next token in the text is
  the label.
- *A model has perplexity 20 on some text. What does that mean informally?*
  On average it is about as uncertain as if choosing uniformly among 20
  tokens at each step.
- *Why can a bigram model produce "the dog sat on the rug . the cat chased
  the dog sat on"?* Each pair of adjacent words is likely; it has no memory
  of anything before the previous word.

---

## T2. Tokenization

| Field | Value |
| --- | --- |
| URL | `/ai/transformers/tokenization/` |
| Level, time | Beginner, 15 min |
| Builds on | T1 |
| Leads to | T6 |
| Program | `code/t2_bpe.py` |
| Visual | `bpe` (tier 1) |
| Paper | `sennrich-2016` |
| Description | Models read numbers, not text. Tokenization decides how text is cut into pieces, and byte-pair encoding, the method behind GPT, finds pieces that are neither whole words nor single letters. |

### The problem

"Predict the next token" needs a fixed list of possible tokens. Use whole
words and you need millions of entries, and any new word ("rizz", a product
name, a typo) is unknown. Use single characters and nothing is ever unknown,
but sequences become five times longer and the model must learn to spell
before it can learn anything else.

### Building the idea

**Step 1: aim for the middle.** Common words should be one token. Rare words
should break into a few meaningful pieces: "unhappiness" as "un", "happi",
"ness". Then the vocabulary stays small (tens of thousands), nothing is ever
unknown, and related words share pieces.

**Step 2: byte-pair encoding, training.** Start with every character as its
own token. Count every adjacent pair of tokens in the corpus. Merge the most
frequent pair into a new token. Repeat until the vocabulary reaches the size
you want. In the program, the first merges on a toy corpus are `t+_`,
`s+t_`, `e+st_` (building the suffix "est"), then `o+w`, `l+ow` (building
"low").

**Step 3: encoding new text.** Split it into characters and replay the merges
in the order they were learned. "lowest" was never in the corpus, yet it
encodes as `low` + `est_`: two meaningful pieces. A word with no learned
pieces falls back to characters and still encodes.

**Step 4: the numbers.** Each token has an integer id. The model sees only
ids: its embedding table (N5) has one row per id, and its output is one score
per id. GPT-2's vocabulary has 50,257 tokens; recent models use 100,000 to
200,000.

**Step 5: bytes, not characters.** Real tokenizers start from the 256
possible bytes, not from characters, so any text in any language, emoji
included, can be represented. Spaces are usually attached to the front of
the following word, so " cat" and "cat" are different tokens.

**Step 6: why you should care as a user.** Costs and context limits are
counted in tokens; in English a token is about three quarters of a word.
Models are bad at tasks that cut across token boundaries, such as counting
the letters in a word or reversing a string, because they never see letters.
Numbers are split unpredictably ("1234567" may become "123", "45", "67"),
which is one reason arithmetic is hard for them.

### Pseudocode

```text
train(corpus, n_merges):
    words = each word split into characters
    repeat n_merges times:
        pair = the most frequent adjacent pair of symbols in words
        replace every occurrence of pair with one merged symbol
        record pair in the merge list

encode(text, merges):
    symbols = text split into characters
    for each pair in merges, in order:
        merge every adjacent occurrence of pair in symbols
    return symbols
```

### The paper

`sennrich-2016`, "Neural Machine Translation of Rare Words with Subword
Units".

- **The problem they had.** Translation models had fixed word vocabularies
  and replaced every rare word with "unknown", which ruined names and
  compounds.
- **The idea.** Borrow a 1994 compression algorithm, byte-pair encoding, to
  learn a vocabulary of subword units from the data. Rare words become
  sequences of known pieces.
- **What to read.** Section 3 and the 20-line Python listing (algorithm 1),
  which this page's program follows.
- **What it changed.** Open-vocabulary modelling became standard. GPT-2's
  byte-level variant and its successors are used by nearly every LLM.

### Try it yourself: `bpe`

Stage 720×380. Top: the corpus as a row of symbol chips per word, with word
counts. Right: the merge list growing. Bottom: an input box for a word to
encode.

- **Train mode.** Each frame: every occurrence of the most frequent pair is
  highlighted amber with its count in a panel; next frame the pair fuses into
  one chip (violet, `new`) and is added to the merge list. A "pair counts"
  mini bar chart shows the top five candidates.
- **Encode mode.** The typed word starts as characters; the merges replay in
  order, each fusing chips where it applies; the final chips are shown with
  their ids.
- Fields: corpus preset (Low/lower/newest, A paragraph of English), number of
  merges (`range` 0 to 30, live), word to encode.
- Panel: vocabulary size, tokens per word on average.

Things to try: slide merges from 0 to 30 and watch tokens-per-word fall;
encode a word that was in the corpus, one that shares a suffix, and nonsense;
find the first merge that creates a whole word.

### Getting the data ready

- **Train the tokenizer on the kind of text the model will see.** A vocabulary built from English news spends many tokens on code or on Hindi. The tokenizer is learned from the cleaned training corpus (D2), before the model is trained, and never changed afterwards.
- **Normalise first.** The same character can be stored in more than one way. Map text to one standard form before learning merges, and apply the identical step when the tokenizer is used.
- **Reserve special tokens** for things that are not text: end of document, and the role markers of a chat (G2). They must never be produced by merging ordinary characters.
- **Start from bytes, not words**, so that any input at all can be encoded. The program starts from characters to stay readable.

### Build it by hand

The full section is written out in
[build-by-hand/t2-tokenisation.md](build-by-hand/t2-tokenisation.md) and goes
on the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** a byte-pair encoding tokeniser: it learns a
  vocabulary of word pieces from text and uses it to split words it has never
  seen.
- **The builds:**
  1. Find the most common pair
  2. Merge a pair everywhere
  3. Train: repeat
  4. Encode new words
  5. Run it
- **Check it:** the program's full output, then one deliberate bug
  (`return max(pairs, key=lambda p: (pairs[p], p))` becomes
  `return min(pairs, key=lambda p: (pairs[p], p))`) with the output it really
  produces.
- **Take it further:** 4 exercises.

### In code

`t2_bpe.py`: ten merges, then `lowest → ['low', 'est_']`, `newer →
['ne', 'w', 'e', 'r', '_']`, `wide → ['wi', 'd', 'e', '_']`.

### Where it shows up

- **Every LLM API:** pricing, rate limits and context windows are in tokens.
  `tiktoken` (OpenAI) and the Hugging Face `tokenizers` library are the
  common implementations.
- **Other modalities:** images become patch tokens, audio becomes codec
  tokens (F4). "Everything is a token sequence" is the organising idea of
  multimodal models.

### Limits

- The tokenizer is frozen before training. A poor one handicaps the model
  permanently.
- Languages without spaces, and languages under-represented in the corpus,
  get split into more tokens per word: they cost more and work worse.
- Character-level tasks are awkward. Byte-level models without a tokenizer
  exist but pay in sequence length.

### Check yourself

- *Why not use whole words as tokens?* The vocabulary would be enormous and
  still miss new words, names and typos.
- *How does BPE handle a word it has never seen?* It splits it into known
  subword pieces, down to single bytes if necessary.
- *Why do LLMs struggle to count the letters in "strawberry"?* They see two
  or three tokens, not ten letters. The spelling is not directly visible.
- *You double the number of merges. What happens to vocabulary size and to
  sequence length?* Vocabulary grows; sequences get shorter.

---

## T3. Attention

| Field | Value |
| --- | --- |
| URL | `/ai/transformers/attention/` |
| Level, time | Intermediate, 25 min |
| Builds on | N5, M1 |
| Leads to | T4 |
| Program | `code/t3_attention.py` |
| Visual | `attention` (tier 1) |
| Paper | `bahdanau-2014` |
| Description | The mechanism at the heart of every modern AI model. Each word asks a question, every other word offers an answer, and the word updates itself with a weighted blend of what it found. Twelve lines of code. |

### The problem

In "the bank of the river", what does "bank" mean? Its embedding (N5) is the
same vector whether the sentence is about rivers or money. To get it right,
the representation of "bank" must be adjusted using "river", three words
away. An RNN (N6) passes information along a chain and loses it; we want
"bank" to reach "river" directly, and to learn *which* words to reach for.

### Building the idea

**Step 1: a soft lookup.** A dictionary lookup takes a key and returns one
value. Attention is a lookup that returns a *blend* of all values, weighted
by how well each key matches your query. Nothing is selected outright, so the
operation has a slope everywhere and can be trained by backpropagation.

**Step 2: every word plays three roles.** From each word's vector, compute
three new vectors with three learned matrices:

- a **query**: what am I looking for?
- a **key**: what do I contain?
- a **value**: what do I pass on if someone attends to me?

For "bank" the query might mean "I am an ambiguous place word, looking for
context about what kind". For "river" the key says "I am about water".

**Step 3: score by dot product.** How relevant is word *j* to word *i*? Take
the dot product (M1) of *i*'s query with *j*'s key. Do it for every pair: for
five words, a 5×5 table of scores. As matrices: `scores = Q @ Kᵀ`.

**Step 4: turn each row of scores into weights.** Apply softmax (L3) across
each row, so each word's weights are positive and sum to 1. In the program,
"bank" puts 0.57 on "river", 0.35 on itself and 0.03 on each filler word.

**Step 5: blend the values.** Each word's output is the weighted average of
all the value vectors, using its row of weights. "bank" started as
`[place 1.0, money 0.5, water 0.5]` and comes out as
`[place 0.91, money 0.17, water 0.74]`. It has absorbed context: it is now a
river bank.

**Step 6: one line.** `output = softmax(Q @ Kᵀ / √d) @ V`. The division by
the square root of the vector size keeps the scores from growing with
dimension, which would make softmax pick a single winner and starve the
gradient. This is **scaled dot-product attention**. When queries, keys and
values all come from the same sequence, it is **self-attention**.

**Step 7: the model learns what to look for.** The three matrices are
weights. Nobody tells the model that "bank" should look at "river"; training
on next-token prediction makes it discover that doing so reduces the loss.
Trained models contain attention patterns that track subject and verb,
pronoun and referent, opening and closing brackets.

**Step 8: hide the future.** A language model predicting token 6 must not see
token 6 or anything after it. So before the softmax, set the scores for all
later positions to minus infinity: their weights become exactly zero. This is
the **causal mask**. With it, "bank" in the example can only see "the" and
itself.

**Step 9: what attention ignores.** Shuffle the input words and each word
gets exactly the same output as before. Attention treats its input as a set;
word order must be added separately (next page).

### Pseudocode

```text
attention(X):                         # X: one vector per token
    Q = X · W_q                       # what each token is looking for
    K = X · W_k                       # what each token offers
    V = X · W_v                       # what each token passes on
    scores = Q · transpose(K) / sqrt(size of a key)
    if causal:
        scores[i][j] = -infinity wherever j > i
    weights = softmax of each row of scores
    return weights · V                # each token: a blend of all values
```

### The paper

`bahdanau-2014`, "Neural Machine Translation by Jointly Learning to Align and
Translate".

- **The problem they had.** Encoder-decoder translation squeezed the source
  sentence into one vector (N8), and quality collapsed on long sentences.
- **The idea.** Keep all the encoder's states. At each output word, let the
  decoder compute a relevance score for every source position, turn the
  scores into weights, and read a weighted average. The model learns to align
  source and target words by itself.
- **What to read.** Section 3.1 and figure 3, the alignment heat maps:
  French words lighting up the English words they translate, including the
  reordering of adjectives and nouns. That figure convinced the field.
- **What it changed.** It removed the bottleneck, and three years later
  "Attention Is All You Need" kept the attention and dropped the RNN.

### Try it yourself: `attention`

Stage 720×420. Tokens in a row along the top and again down the left side,
with a matrix of `cell`s between them (row *i*, column *j* is how much token
*i* attends to token *j*). Below: for the selected token, three small bar
strips showing its vector before, the blend being built, and after.

- Presets with hand-built 4-number vectors as in the program: "the bank of
  the river" and "the bank raised interest rates" (same "bank" vector, a
  different result). A third preset, "the animal did not cross the street
  because it was tired", demonstrates pronoun resolution with hand-set
  matrices.
- Click a token to select it as the query. Frames: (1) show its query vector;
  (2) dot it with each key, bars of raw scores appear; (3) softmax turns
  scores into weights, the matrix row fills and arcs are drawn from the token
  to the others with thickness proportional to weight; (4) value vectors are
  scaled by weight and summed, the "after" strip fills.
- Fields: causal mask (off, on: the upper triangle of the matrix greys out
  and weights renormalise), temperature of the softmax (`range`, to show
  sharp versus diffuse attention), "Shuffle word order" action (outputs
  travel with their words, demonstrating order-blindness).
- Panel: the selected token's top two attended tokens and weights.

Things to try: select "bank" in both sentences and compare the "after"
strips; turn on the mask and select the last token, then the first; shuffle
the words and confirm each token's output is unchanged.

### Build it by hand

The full section is written out in
[build-by-hand/t3-attention.md](build-by-hand/t3-attention.md) and goes on the
page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** self-attention in fifteen lines, run on a
  five-word sentence where you can watch the word "bank" work out that it is
  next to a river.
- **Before starting:** M1. [NumPy for this track](build-by-hand/m0-numpy.md),
  builds 4 and 6.
- **The builds:**
  1. Softmax
  2. The attention function
  3. Words as vectors
  4. Run it
  5. Hide the future
- **Check it:** the program's full output, then one deliberate bug
  (`scores = np.where(np.tri(len(Q), dtype=bool), scores, -np.inf)` becomes
  `scores = np.where(np.tri(len(Q), dtype=bool).T, scores, -np.inf)`) with the
  output it really produces.
- **Take it further:** 4 exercises.

### In code

`t3_attention.py`. The `attention` function is four lines. Output: the weights for "bank", its vector before and
after, and its weights with the causal mask (`[0.08, 0.92, 0, 0, 0]`).

### Where it shows up

- **Every transformer:** LLMs, vision transformers, speech models, protein
  folding (AlphaFold's core is attention over residues and pairs).
- **Retrieval:** dot-product scoring between a query and keys is the same
  operation as vector search (G4).
- **Interpretability:** attention maps are the first thing people look at to
  see what a model is using, with caveats (F6).

### Limits

- Every token is compared with every other: cost grows with the square of the
  sequence length. This is the main cost of long contexts (F1).
- No notion of order by itself.
- Attention weights show where information was read from, not what was done
  with it. They are suggestive, not an explanation.

### Check yourself

- *What are the query, key and value of a token, in one phrase each?* What it
  is looking for; what it advertises; what it hands over when attended to.
- *Why softmax, and not simply taking the best-matching token?* A hard choice
  has no gradient. A weighted blend is differentiable, so the model can learn
  what to attend to.
- *What does the causal mask do and why is it needed?* It zeroes attention to
  later positions, so a model trained to predict the next token cannot look
  at the answer.
- *You reverse the order of the input tokens. What happens to the attention
  output for each token?* Nothing; each token gets the same output. Attention
  alone does not know positions.

---

## T4. The transformer

| Field | Value |
| --- | --- |
| URL | `/ai/transformers/transformer-architecture/` |
| Level, time | Intermediate, 25 min |
| Builds on | T3, N2 |
| Leads to | T6, G1, F1, F2, F4, F6 |
| Program | `code/t4_transformer_block.py` |
| Visual | `transformer-block` (tier 1) |
| Paper | `vaswani-2017` |
| Description | Attention plus five supporting parts makes the architecture that runs modern AI. Walk a sentence through one block, see why each part is there, and count the parameters. |

### The problem

Attention lets tokens exchange information. A model needs more: a sense of
word order, the ability to look for several kinds of relationship at once,
some computation on each token after it has gathered context, and a way to
stack dozens of layers without training falling apart. The 2017 transformer
is a specific, simple answer to each of these.

### Building the idea

**Step 1: the residual stream.** Picture each token as a lane on a motorway.
The token's vector enters at the bottom (its embedding) and travels up
through the layers. Each layer *reads* from the lane and *adds* something
back: `x = x + layer(x)`. Nothing is ever overwritten. This is the residual
connection from ResNet (N4), and it is why 100-layer transformers train. The
running vector is called the **residual stream**.

**Step 2: tell it where each token is.** Add a **position** vector to each
token's embedding before the first layer, so "dog bites man" and "man bites
dog" differ. The original paper used fixed sine and cosine waves of different
frequencies; GPT-1 to GPT-3 learned one vector per position. (Modern models
rotate the queries and keys instead: page F1.) The program shows the effect:
without positions, swapping two input tokens leaves the last position's
output unchanged; with positions, it changes.

**Step 3: several heads.** One attention operation can track one kind of
relationship. So run several in parallel, each with its own smaller query,
key and value matrices: **multi-head attention**. One head may follow
subject-verb links, another the previous token, another matching quotes. The
heads' outputs are concatenated and mixed by one more matrix. The total cost
is about the same as one big head.

**Step 4: let each token think.** After attention, every token passes
*separately* through a small two-layer network (N1): widen to four times the
size, apply a non-linearity, narrow back. This **feed-forward** or MLP block
holds about two thirds of a transformer's parameters and is where much of its
factual knowledge appears to be stored. A useful summary: **attention moves
information between tokens; the MLP processes it within a token**.

**Step 5: keep the numbers tame.** Before each sub-layer, **layer
normalisation** rescales each token's vector to zero mean and unit spread
(N3). It keeps activations in a workable range through many layers.

**Step 6: one block, then many.** A **block** is: normalise, attend, add;
normalise, MLP, add. A transformer is N identical blocks stacked (12 in GPT-2
small, 96 in GPT-3). Input and output have the same shape, so blocks stack
like bricks.

**Step 7: read off the prediction.** After the last block, normalise once
more and multiply by the **unembedding** matrix to get one score (logit) per
vocabulary token, then softmax. The output at position *i* is the prediction
for token *i + 1*. One forward pass over a 1,000-token text yields 1,000
predictions, and so 1,000 training examples, at once. That parallelism over
positions is what RNNs lacked.

**Step 8: the three family shapes.** The original transformer had an
**encoder** (unmasked attention: every token sees every token) and a
**decoder** (masked, plus attention to the encoder's output) for translation.
**Encoder-only** models (BERT) understand text. **Decoder-only** models (GPT)
generate it, and they are what "LLM" means today. This page describes the
decoder-only form.

### Pseudocode

```text
transformer(token_ids):
    x = token_embedding[token_ids] + position_embedding[0 .. n-1]
    for each block:
        x = x + multi_head_attention(layer_norm(x), causal mask)
        x = x + mlp(layer_norm(x))
    logits = layer_norm(x) · unembedding
    return softmax(logits)            # at each position: distribution over the next token

multi_head_attention(x):
    for each head h:
        out_h = attention(x) using head h's own W_q, W_k, W_v
    return concatenate(all out_h) · W_o

mlp(x):
    return relu(x · W_up) · W_down    # widen 4x, bend, narrow
```

### The paper

`vaswani-2017`, "Attention Is All You Need".

- **The problem they had.** The best translation systems were RNNs with
  attention. RNNs process tokens one after another, which made training slow
  and long-range learning hard.
- **The idea.** Remove the recurrence entirely. Use self-attention so every
  token can reach every other in one step, add position information, and
  process all positions in parallel. Eight authors at Google; training took
  3.5 days on 8 GPUs and beat every earlier system.
- **What to read.** Section 3 (the architecture, with figure 1) and section 4
  ("Why self-attention"). Read figure 1 from the bottom up. The attention
  visualisations in the appendix are worth a look.
- **What it changed.** Within two years it had replaced RNNs in language;
  within five, CNNs in vision. Every model named in sections 6 and 7 of this
  track is a transformer.

### Try it yourself: `transformer-block`

Stage 760×440. An architecture diagram that is also a debugger. Five token
lanes run bottom to top. Boxes for each operation span the lanes. A side
panel shows the selected lane's vector as a strip of `cell`s at the current
stage, and the tensor shape at each stage.

- Frames (one per stage): token ids → embeddings (lookup rows light up) →
  add positions → layer norm → attention (arcs between lanes for the selected
  head, masked upper triangle) → add back into the lane (the "+" node
  flashes) → layer norm → MLP (each lane lights independently, no arcs) → add
  → repeat for block 2 (collapsed to a single step, "× N") → unembed →
  `bars` of the top five next-token probabilities for the last lane.
- Runs the real forward pass of a tiny model in JavaScript (16-number
  vectors, 2 heads, 2 blocks, seeded random weights) so every cell shown is a
  real number.
- Fields: sentence preset, head to display (1, 2), "Positions" on or off,
  "Swap the first two tokens" action, which lane to inspect.
- Panel: shape at this stage, for example "5 tokens × 16 numbers"; parameter
  count of the highlighted component.

Things to try: follow one lane and note that its vector is only ever added
to; in the MLP step, see that lanes do not interact; turn positions off, swap
two tokens and compare the final prediction.

### Build it by hand

The full section is written out in
[build-by-hand/t4-transformer-block.md](build-by-hand/t4-transformer-block.md)
and goes on the page as it stands, between "Try it yourself" and "In code".
Every code fragment in it is cut from this page's program.

- **The reader ends with:** one complete transformer block, forward pass only,
  with three experiments that show what each part is for.
- **Before starting:** T3. [NumPy for this track](build-by-hand/m0-numpy.md),
  builds 4, 5 and 6.
- **The builds:**
  1. Two helpers
  2. Tell the model where each token is
  3. The block's weights
  4. Multi-head attention
  5. Assemble the block
  6. Three experiments
- **Check it:** the program's full output, then one deliberate bug
  (`scores = np.where(np.tri(T, dtype=bool), scores, -np.inf)` becomes
  `scores = np.where(np.ones((T, T), dtype=bool), scores, -np.inf)`) with the
  output it really produces.
- **Take it further:** 4 exercises.

### In code

`t4_transformer_block.py`: a complete block in a 25-line class. Checks printed: shape in equals shape
out; changing the last token leaves earlier outputs untouched (causality);
order is ignored without positions and respected with them; 3,072 parameters
for width 16.

### Where it shows up

- **Every LLM** (GPT, Claude, Gemini, Llama, DeepSeek, Qwen, Mistral).
- **Vision** (ViT), **speech** (Whisper), **biology** (AlphaFold, ESM),
  **robotics** (action transformers), **weather** (GraphCast-style models).
- **Hardware:** GPU and accelerator design since 2018 has been shaped by the
  need to run this block quickly.

### Limits

- Attention cost grows with the square of sequence length.
- A fixed context window: the model sees nothing beyond it.
- No built-in memory between calls; no built-in way to keep learning after
  training.
- Depth is fixed per token, so the amount of computation per token is fixed.
  "Reasoning" models work around this by generating more tokens (F3).

### Check yourself

- *In one sentence each, what do attention and the MLP do?* Attention moves
  information between token positions. The MLP transforms each position's
  vector independently.
- *Why are residual connections essential in a deep transformer?* They give
  gradients a direct additive path to early layers and let each block add a
  small refinement.
- *Why does a transformer train faster than an RNN on the same data?* All
  positions are processed in parallel, and each forward pass yields a
  prediction, and a training signal, at every position.
- *What breaks if you remove the position information?* The model cannot
  distinguish word orders: "dog bites man" and "man bites dog" look the same.

---

## T5. Sampling: choosing the next token

| Field | Value |
| --- | --- |
| URL | `/ai/transformers/sampling/` |
| Level, time | Beginner, 12 min |
| Builds on | T1 |
| Leads to | T6, F3 |
| Program | `code/t5_sampling.py` |
| Visual | `sampling` (tier 1) |
| Paper | `holtzman-2019` |
| Description | A model outputs probabilities; something has to pick a token. Temperature, top-k and top-p are the three dials on every LLM API. See exactly what each one does to the distribution. |

### The problem

The model says: mat 60%, sofa 22%, floor 13%, roof 3%, moon 1%, piano under
1%. Which do you output? Always the top one, and the text is safe, repetitive
and sometimes stuck in loops. Sample faithfully, and about one time in twenty
you emit "roof" or "moon", after which the model must continue a sentence that has gone off
the rails. Good text needs something in between.

### Building the idea

**Step 1: greedy decoding.** Always take the most probable token.
Deterministic. Fine for short factual answers and code; dull and loop-prone
for long prose.

**Step 2: temperature.** Divide the logits by a number `T` before the
softmax. `T` below 1 widens the gaps between scores: the distribution
sharpens (at 0.5, "mat" goes from 60% to 84%). `T` above 1 narrows the gaps:
it flattens (at 2.0, "mat" falls to 40% and "piano" rises to 3%). `T`
approaching 0 is greedy. Temperature changes how adventurous the choice is,
not what the model believes.

**Step 3: top-k.** Keep the `k` most probable tokens, discard the rest,
renormalise, sample. It removes the long tail of nonsense. Its weakness is
that `k` is fixed: sometimes only two tokens are sensible, sometimes two
hundred.

**Step 4: top-p (nucleus).** Keep the smallest set of tokens whose
probabilities add up to at least `p`, say 0.9, and sample from those. The set
grows when the model is unsure and shrinks when it is confident. In the
example it keeps three tokens. This is the usual default.

**Step 5: the loop.** Generation is: run the model, adjust the distribution,
sample one token, append it, repeat until an end token or a length limit.
Every dial acts at each step.

**Step 6: consequences you will meet.** The same prompt gives different
outputs on different runs unless temperature is 0 (and even then, hardware
differences can cause small variations). "Creative" settings raise the chance
of errors along with variety. And one useful trick follows directly: sample
several answers and compare them, which page F3 turns into a method.

**Step 7: constrained decoding.** You can also zero out every token that
would break a format, for example anything that is not valid JSON at this
point, and sample from the rest. That is how APIs guarantee structured
output.

### Pseudocode

```text
next_token(logits, temperature, top_k, top_p):
    probs = softmax(logits / temperature)
    if top_k: keep the k largest, set the rest to 0
    if top_p: sort descending; keep the shortest prefix whose sum >= top_p
    renormalise probs
    return a sample from probs

generate(prompt):
    tokens = tokenize(prompt)
    until end token or length limit:
        logits = model(tokens) at the last position
        append next_token(logits, ...) to tokens
```

### The paper

`holtzman-2019`, "The Curious Case of Neural Text Degeneration".

- **The problem they had.** Text generated by picking the most likely
  continuation (greedy or beam search) was bland and repetitive, while pure
  sampling wandered into nonsense. Human text is neither.
- **The idea.** Humans do not always choose the most probable word. Sample,
  but only from the "nucleus", the smallest set of words holding most of the
  probability.
- **What to read.** Sections 1 to 3 and figure 1, which shows beam search
  repeating one sentence forever.
- **What it changed.** Top-p became a standard parameter of every text
  generation API.

### Try it yourself: `sampling`

Stage 680×380. A `bars` chart of the next-token distribution over about ten
tokens, sorted. Faded bars show the original distribution, solid bars the
adjusted one. Below: a strip of sampled tokens.

- Fields, all live `range` sliders: temperature (0.1 to 2.5), top-k (1 to 10,
  or off), top-p (0.1 to 1.0). Preset distributions: "Confident" (one tall
  bar), "Unsure" (flat), "Long tail".
- Excluded tokens are drawn `ghost`. A bracket marks the nucleus.
- "Draw 20" action samples twenty tokens (seeded) and shows them as chips, so
  variety is visible at a glance.
- Panel: tokens still eligible, probability of the top token, entropy in
  bits.

Things to try: on "Unsure", compare top-k 3 with top-p 0.9; push temperature
to 0.1 and draw 20; find settings where "piano" can be drawn at all.

### Build it by hand

The full section is written out in
[build-by-hand/t5-sampling.md](build-by-hand/t5-sampling.md) and goes on the
page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** the three dials every LLM interface exposes
  (temperature, top-k and top-p), each as a few lines of NumPy.
- **Before starting:** M3. [NumPy for this track](build-by-hand/m0-numpy.md),
  build 8.
- **The builds:**
  1. A model's raw output
  2. Temperature
  3. Top-k
  4. Top-p
  5. Compare
- **Check it:** the program's full output, then one deliberate bug
  (`return softmax(logits / t)` becomes `return softmax(logits * t)`) with the
  output it really produces.
- **Take it further:** 4 exercises.

### In code

`t5_sampling.py`: the five adjusted distributions, then eight draws each for
greedy, `T = 1` and `T = 2`.

### Where it shows up

- **Every LLM API** exposes temperature and top-p. Code assistants run cool;
  brainstorming tools run warm.
- **Structured output and tool calling** rely on constrained decoding.
- **Evaluation:** benchmark scores depend on these settings, a common source
  of results that will not reproduce (G6).

### Limits

- Sampling cannot fix a wrong distribution. If the model's top choice is a
  fabrication, no dial helps.
- Choices are made one token at a time with no look-ahead. Beam search looks
  ahead but produces dull text for open-ended tasks.
- Reasoning models often fix or restrict these dials, because their quality
  depends on a tuned setting.

### Check yourself

- *You set temperature to 0. What strategy is that?* Greedy decoding: always
  the highest-probability token.
- *When does top-p keep more tokens than top-k = 5, and when fewer?* More
  when the distribution is flat (many plausible tokens); fewer when one or
  two tokens hold most of the probability.
- *Does raising temperature make the model more knowledgeable or less?*
  Neither. It changes how the choice is made from the same beliefs.
- *Why can the same prompt give two different answers?* The output is sampled
  from a distribution.

---

## T6. Build a GPT from scratch

| Field | Value |
| --- | --- |
| URL | `/ai/transformers/build-a-gpt/` |
| Level, time | Advanced, 30 min |
| Builds on | T4, T2, T5, N2 |
| Leads to | G1 |
| Program | `code/t6_tiny_gpt.py` |
| Visual | `tiny-gpt` (tier 1) |
| Description | Everything so far in one program: an autograd engine, a two-layer transformer, a training loop and a generator, in about 220 lines of NumPy. It learns a task that counting cannot, and you can watch its attention do the work. |

This is the capstone. The page structure follows the `concept` kind, but
"Building the idea" walks through the program in pieces.

### The problem

You have read about every part. Do they really fit together, with nothing
hidden inside a library? This page builds a complete GPT, trains it in five
seconds, and tests it on something the bigram model from T1 provably cannot
do.

The task: text made of sentences like "the dog sleeps on the rug ." where
each animal has its own place (cat: mat, dog: rug, bird: branch, cow: grass).
The model works character by character. To write "rug" it must use the word
"dog", 15 characters back. A bigram model sees only the previous character,
a space, and can do no better than guess.

### Building the idea

**Step 1: data.** 400 random sentences joined into one string. Twenty
distinct characters, so the vocabulary is 20 (character-level tokenization
keeps this page focused; T2 covers real tokenizers). A training example is a
random 32-character window as input and the same window shifted one
character left as the target: at every position, predict the next character.

**Step 2: autograd for arrays.** The `Value` class from N2 worked on single
numbers. Here the same idea works on NumPy arrays: a `Tensor` holds data, a
gradient of the same shape, its parents and a function that pushes gradient
to them. Nine operations are enough for a transformer: `add`, `matmul`,
`scale`, `swap_last` (transpose), `relu`, `softmax`, `layer_norm`, `embed`
and `cross_entropy`. Each is five to ten lines: compute the result, and say
how gradient flows back. The only subtle helper is `unbroadcast`, which
undoes NumPy's automatic shape stretching on the way back.

**Step 3: the model.** Twenty lines. A token table and a position table; two
blocks, each with query, key, value and output matrices and a two-layer MLP;
an unembedding matrix. The forward pass is a direct transcription of the
pseudocode on page T4. To keep it short each block has one attention head
(T4's program shows multi-head) and no biases. 26,880 parameters.

**Step 4: the loss.** `cross_entropy(model(x), y)`: the average of `−log
P(correct next character)` over all positions in the batch (M4). Before
training it should be close to `ln(20) = 3.00`, the loss of guessing
uniformly, and the program checks that. This is a standard sanity test: if
the initial loss is far from `ln(vocabulary)`, something is wired wrong.

**Step 5: training.** 600 steps of: sample a batch of 16 windows, zero the
gradients, forward, backward, Adam update (M5; six lines). The loss falls
below 0.2. It cannot reach zero: which animal comes next is random, and no
model can predict a coin flip. The floor is the data's entropy (M4).

**Step 6: generation.** Feed a prompt, take the last position's logits, pick
the top character (greedy, T5), append, repeat until a full stop.

```text
the cat sleeps on the -> mat .
the dog sleeps on the -> rug .
the bird sleeps on the -> branch .
the cow sleeps on the -> grass .
```

All four are right. The model was never told the rule.

**Step 7: look inside.** At the moment the model must produce the first
letter of the place, look at where the last position attends. For "the dog
sleeps on the " the second layer puts 96% of its attention on the "o" of
"dog" (91% for cow, 80% for bird). That is attention doing the job described
on page T3, discovered by gradient descent. For "cat" it barely looks at the
animal at all (4%): the model has made "mat" its default answer and only
needs to look when the answer is something else. Nobody designed that
shortcut, and finding such things is what interpretability (F6) is about.

**Step 8: from here to GPT-2.** Change four numbers and nothing else:
vocabulary 20 → 50,257, width 32 → 768, layers 2 → 12, heads 1 → 12, context
32 → 1,024. You then have GPT-2 small, with 124 million parameters. The
architecture is the same. The difference is data and compute, which is the
subject of the next section.

### Pseudocode

```text
text   = training corpus
model  = transformer(vocab, width, layers, context)

repeat 600 times:
    x = batch of random windows from text
    y = the same windows shifted by one character
    loss = cross_entropy(model(x), y)
    gradients = backward(loss)
    adam_update(model.parameters, gradients)

generate(prompt):
    until the model emits ".":
        logits = model(last `context` characters) at the final position
        append argmax(logits)
```

### Try it yourself: `tiny-gpt`

Stage 760×440. Runs the trained model in the browser.

- Weights are exported by `scripts/export_tiny_gpt.py`, which runs the page's
  program with a fixed seed and writes the 26,880 parameters, rounded to four
  significant digits, plus the character list to
  `assets/data/tiny-gpt.json` (about 200 KB, loaded when the visual scrolls
  into view). The module implements the forward pass in about 60 lines of
  JavaScript using `ml-common.js`.
- Top: the prompt as character chips. Middle: an attention heat map for the
  last position, one row per layer (two rows), one `cell` per earlier
  character. Bottom: `bars` of the next-character probabilities (top six).
- Fields: prompt (select: the four animals, or free text restricted to the
  20 known characters), layer to show arcs for, decoding (Greedy, Sample with
  temperature slider).
- Frames: one per generated character. Caption at the key step: "To choose
  the first letter after 'on the ', layer 2 puts 96% of its attention on the
  'o' of 'dog'. The model predicts 'r'." (Numbers come from the exported
  model; these are the values from the reference run.)
- "Break it" actions: "Hide the animal" masks the animal's characters from
  attention (set their scores to minus infinity) and the prediction falls
  back to the default, 'm' at about 80%, whichever animal was hidden. "Shuffle positions" removes the
  position table and the output becomes garbage.
- Panel: probability of the chosen character; loss on this sentence.

Things to try: step through "the bird sleeps on the " and watch where
attention goes for each generated letter; hide the animal; type "the cow
sleeps on the m" and see the model continue "at": it trusts the letter in
front of it over the animal.

### Getting the data ready

- **Ids, then windows.** Convert the text to token ids once. A training example is a window of `context` ids as input and the same window shifted one place as target, so every position is a prediction to learn from.
- **Sample windows at random offsets** to fill each batch. Over many batches the model sees every part of the text in every position.
- **Split the text, not the windows.** Set aside the last part of the text for validation. Overlapping windows on both sides of a split would leak.
- **Generate text whose answer needs the context.** The program's sentences end in a word decided by an earlier word, so a model that ignores context cannot do well. When you train on your own text, expect the tiny model to learn spelling and local patterns only.
- Real corpora need the cleaning described in D2 before this step.

### Build it by hand

The full section is written out in
[build-by-hand/t6-build-a-gpt.md](build-by-hand/t6-build-a-gpt.md) and goes on
the page as it stands, between "Try it yourself" and "In code". Every code
fragment in it is cut from this page's program.

- **The reader ends with:** a complete GPT in 219 lines of NumPy: an automatic
  differentiation engine for arrays, a two-layer transformer, a training loop,
  and a generator. It learns in five seconds a pattern that the bigram model
  cannot.
- **Before starting:** N2 (the `Value` engine), T4 (the block), T5 (greedy
  decoding). [NumPy for this track](build-by-hand/m0-numpy.md), all of it.
- **The builds:**
  1. An engine for arrays
  2. Addition and matrix product
  3. Small operations
  4. Softmax and layer norm
  5. Embedding lookup and the loss
  6. The model
  7. Data that needs attention
  8. Generate
  9. Train
- **Check it:** the program's full output, then one deliberate bug
  (`y = np.stack([data[s + 1:s + context + 1] for s in starts])` becomes
  `y = np.stack([data[s:s + context] for s in starts])`) with the output it
  really produces.
- **Take it further:** 5 exercises.

### In code

The full program, `t6_tiny_gpt.py`, in the Python tab; in the Pseudocode tab,
the listing above. Present the program in four collapsible parts with a
sentence each: autograd (about 130 lines), model (25), data and generation
(20), training (35). It runs in about five seconds.

Then a short fragment, not run, to show how little remains when a framework
supplies autograd:

```python
# The same model in PyTorch (not run on this site): the 130 lines of
# autograd disappear, the rest is nearly identical.
class Block(nn.Module):
    def forward(self, x):
        x = x + self.attn(self.ln1(x))
        return x + self.mlp(self.ln2(x))
```

Credit: the approach of building a GPT in a single small file follows Andrej
Karpathy's minGPT, nanoGPT and micrograd; link them as the natural next step
for readers who want to train on real text.

### Where it shows up

- This is, structurally, **GPT-2**. Hugging Face's `GPT2Model` and nanoGPT
  have the same components in the same order.
- The **training loop** is the one used for every LLM, with data loading,
  mixed precision and many GPUs added.

### Limits

- Character-level and tiny: it knows four facts.
- Trains on one CPU core with a hand-written autograd; real training uses
  GPUs and a framework, and is about a billion times more compute.
- No KV cache: generation re-runs the whole context for each character (F1
  fixes this).
- One head per block and no dropout; fine at this size.

### Check yourself

- *Why should the loss before training be about `ln(20)`?* With random
  weights the model is roughly uniform over 20 characters, and the
  cross-entropy of a uniform guess is the log of the number of options.
- *Why can the loss not reach zero on this data?* The choice of animal in
  each sentence is random. The model can learn everything else, but not a
  coin flip.
- *What would a bigram character model predict after "on the "?* The same
  distribution every time, a mix of m, r, b and g, because it sees only the
  preceding space.
- *Which parts of the program would change to turn this into GPT-2 small?*
  Only the sizes (vocabulary, width, depth, heads, context) and the
  tokenizer. The architecture and training loop are the same.
