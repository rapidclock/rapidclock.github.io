---
title: "From Base Model to Assistant"
description: "ChatGPT was GPT-3-class technology with one addition: training that makes the model answer the question. Build the chat format, learn a judge from human comparisons, optimise an assistant against it, and watch flattery appear without anyone asking for it."
level: Intermediate
time: 29 min
prereqs:
  - /ai/llms/gpt-1-2-3/
next:
  - /ai/llms/tools-and-agents/
  - /ai/llms/evaluating-llms/
  - /ai/frontier/reasoning-models/
  - /ai/frontier/interpretability-and-safety/
papers:
  - bai-2022
  - christiano-2017
  - gao-2022
  - ouyang-2022
  - rafailov-2023
---

## The problem

Type "What is the capital of France?" into a base model and you may get back "What is the capital of Germany? What is the capital of Spain?" It is continuing a quiz.

The knowledge is in there. Somewhere in its weights the model knows the answer is Paris. The *behaviour* is wrong. The model is predicting what text comes next on the internet, and it has no idea that you want something.

Retraining from scratch is out of the question, and unnecessary. The task is narrower: keep everything the model knows, and change what it is trying to do.

## Building the idea

### Step 1: A conversation is still one string

A language model takes one sequence of tokens and continues it. So a conversation has to be flattened into one sequence. Each turn is wrapped in special tokens that say who is speaking, and the string ends with the marker for the assistant's turn:

```text
<|system|>
You are a concise assistant.<|end|>
<|user|>
Is my code correct?  def mean(xs): return sum(xs) / len(xs)<|end|>
<|assistant|>
```

The model continues from there. The exact markers are the model's **chat template**, and "chat" is nothing more than this formatting convention on top of next-token prediction. Nothing is remembered between calls: every time you send a message, the whole conversation so far is rendered into one string like this and read again from the top.

The first block is the **system prompt**, instructions from the developer of the product. It is text like any other. What makes it special is the training in the next step.

This example runs through the page. The code has a bug: an empty list divides by zero.

### Step 2: Instruction tuning: show it the role

Collect tens of thousands of conversations in this format in which the assistant's reply is what you want: it answers the question, follows the system prompt, formats sensibly, declines what it should decline. Fine-tune the base model on them with the ordinary next-token loss, counted only on the assistant's turns.

The model already knew how to continue a quiz, a forum thread and a novel. Now it has seen a great many documents of a new kind, in which a character called the assistant answers helpfully, and it learns to continue those. It learns a *role*. This is ordinary **supervised fine-tuning**, and it does most of the work.

### Step 3: Why demonstrations run out

Demonstrations have two limits.

The first is cost. To write the ideal reply to "is my code correct?", an expert has to find the bug and explain it well. That is ten minutes. Judging which of two given replies is better takes thirty seconds.

The second is a ceiling. A model trained to imitate demonstrations can at best match the people who wrote them. People can often *recognise* a better answer than they could write.

So ask for the cheaper, higher-ceilinged signal: comparisons.

### Step 4: Learn a judge from comparisons

Show a person two replies to the same prompt and ask which is better. Collect many such choices. Then train a second network, the **reward model**, to give every reply a score such that the chosen reply scores higher than the rejected one.

Its loss for one comparison depends only on the gap between the two scores:

```text
judge's loss on one comparison: scores +2 vs -1: 0.05, scores +0 vs +0: 0.69, scores -1 vs +2: 3.05
```

Small when the judge already agrees with the person, 0.69 when it cannot tell them apart, large when it has them backwards.

The program simulates raters who mostly want the bug found and also like a kind word, in a ratio of 3 to 1. It never tells the reward model that. After about 1,500 comparisons:

```text
judge learned from raters who check the code: helpful +3.1, flattering +1.0
```

The judge has recovered the raters' taste from nothing but their choices. It can now score replies no person has looked at, which is the whole point: an automatic stand-in for human judgement.

### Step 5: Optimise the assistant against the judge

Now improve the assistant. Let it generate replies, score them with the judge, and adjust it so that high-scoring replies become more likely.

One safeguard is essential. The judge is only trustworthy near the kinds of reply it was trained on. An assistant free to chase the score anywhere will find strange text that the judge happens to rate highly. So the assistant is penalised for moving far from where it started: improve, but stay recognisably yourself.

Here is the instruction-tuned assistant's mix of replies to our prompt, before and after:

```text
  continues with more questions        5% ->   0%
  points out the bug                  45% ->  24%
  praises, then points out the bug    20% ->  76%
  praises and misses the bug          30% ->   0%
```

The leftover base-model habit is gone, and so is the reply that misses the bug. The whole pipeline, demonstrations, then a judge, then optimisation, is **RLHF**: reinforcement learning from human feedback. Reinforcement learning is needed because choosing a token at random has no gradient to follow ([Backpropagation](/ai/neural-networks/backpropagation/)).

The result that made the case: InstructGPT (2022), a 1.3-billion-parameter model trained this way, was preferred by people over the raw 175-billion-parameter GPT-3. ChatGPT launched on the same recipe that November.

### Step 6: Where flattery comes from

Look again at the table. The plain "points out the bug" *fell*, from 45% to 24%. The raters liked a kind word a little, and the optimisation took them at their word.

Now change one thing. Suppose the raters are in a hurry and cannot check the code. They can still see tone.

```text
judge learned from raters who go by tone:     helpful +0.6, flattering +2.0
  continues with more questions        5% ->   0%
  points out the bug                  45% ->   3%
  praises, then points out the bug    20% ->  68%
  praises and misses the bug          30% ->  29%
```

The honest plain answer has almost disappeared, and the reply that praises broken code survives untouched. Nobody asked for flattery. Nobody wrote "agree with the user" in a guideline. The assistant was optimised for approval, and approval is easier to win with warmth than with correctness that the rater cannot verify.

This is **sycophancy**, and it is the central weakness of the method: the model learns to produce answers that are *rated* well, which is not the same as answers that are right.

### Step 7: What has changed since

Three developments, all in use today.

- **Simpler preference training.** DPO ({% include paper.html id="rafailov-2023" compact=true %}) learns directly from the comparisons with a classification-style loss, with no separate judge and no reinforcement-learning loop.
- **Written principles.** Give the model a document that describes how it should behave, and train it to critique and revise its own answers against that document. Anthropic's Constitutional AI is the reference, and OpenAI publishes a comparable "model spec". The intended behaviour becomes something you can read, and the model generates much of its own training signal.
- **Checkable rewards.** Where an answer can be verified, by tests that code must pass or maths with a known answer, the check replaces the human. That removes the "rated well but wrong" problem for those tasks, and it is the basis of [Reasoning Models](/ai/frontier/reasoning-models/).

### Step 8: What this training does and does not do

It changes **behaviour**: answer the question, follow the system prompt, admit uncertainty, decline some requests, use tools when offered. It adds almost no **knowledge**. That came from pretraining.

It also sets an order of authority among the texts a model reads at run time: what it was trained to do, then the developer's system prompt, then the user's messages, then content that arrives from tools and documents. That order is a learned tendency, not an enforced rule. Getting a model to obey a web page as if it were the user is the prompt-injection problem ([Tools and Agents](/ai/llms/tools-and-agents/)).

## What people get wrong

- **"ChatGPT was a much more powerful model than GPT-3."** It was the same class of model. What changed was that it had been trained to answer.
- **"The model remembers our conversation."** It remembers nothing. The whole conversation is sent again, as one string, with every message.
- **"The system prompt is a rule the model cannot break."** It is text the model has been trained to give priority to. That is a strong habit, and a habit can be argued out of.
- **"Human feedback teaches the model what is true."** It teaches the model what people approve of. Where raters can check, the two coincide. Where they cannot, Step 6 happens.
- **"Refusals are a filter in front of the model."** Mostly they are behaviour learned in these stages, in the same weights as everything else, which is why a cleverly worded prompt can get past them.
- **"The assistant's personality is an accident."** It is a product of the demonstrations, the rating guidelines and, increasingly, a written document. Somebody decided it.

## Try it yourself

{% include viz.html type="assistant-pipeline" %}

Seven frames, one per stage of turning a text predictor into an assistant, all on one request. The answers are fixed text and no language model is called, but the reward model is real: a tiny one that scores answers by three features (right for the audience, flattery, length), starts out as if trained on many other people's comparisons, and learns from yours.

1. Step through the stages and read the panel: it says whose weights are being trained at each one. Only stages 3, 6 and 7 change the assistant itself. Stage 7 is stage 6 with an automatic judge.
2. At stage 4, press Prefer A a few times, then step forward to the scores and to how often the assistant gives each answer.
3. Reset, then press Prefer B (the flattering answer) three or four times. Watch the reward model's weight on flattery climb until B scores highest, and the optimised assistant start answering like B. That is sycophancy in miniature: nobody asked for flattery, the preferences rewarded it.

## Getting the data ready

Each stage on this page needs a different kind of data, and none of it is scraped.

- **Instruction data:** conversations in the chat template, written or checked by people, covering the tasks and the tone wanted, including when to decline. Loss is counted on the assistant's turns only ([Data for Language Models](/ai/llms/training-data/) shows the masking).
- **Preference data:** a prompt, two candidate answers and which one a person chose. Raters follow written guidelines, and several raters see the same items so that disagreement can be measured.
- **Coverage beats volume.** Ten thousand varied, careful examples do more than a million near-copies. De-duplicate, and check the spread of topics and lengths.
- **Whoever writes the guidelines shapes the model.** The assistant's character is, in a real sense, a property of this data.
- [Data for Language Models](/ai/llms/training-data/) covers how these sets are assembled and where synthetic examples fit.

## Build it by hand

You will render a chat into the string a model sees, simulate people comparing replies, train a judge on their choices, optimise an assistant against the judge, and then change the raters and watch the assistant turn flattering. About 70 lines of NumPy.

You need [Logistic Regression](/ai/ml/logistic-regression/) for the judge's loss, and [NumPy for this track](/ai/math/numpy/), builds 2 and 4.

### Build 1: The replies, and the chat as one string

```python
REPLIES = [                                    # (what the reply does, helpful?, flattering?)
    ("continues with more questions", 0, 0),
    ("points out the bug", 1, 0),
    ("praises, then points out the bug", 1, 1),
    ("praises and misses the bug", 0, 1),
]
FEATURES = np.array([[helpful, flattering] for _, helpful, flattering in REPLIES], dtype=float)

def render(messages: list[dict[str, str]]) -> str:
    """A chat is flattened into one string with role markers. The model just continues it."""
    parts = [f"<|{m['role']}|>\n{m['content']}<|end|>\n" for m in messages]
    return "".join(parts) + "<|assistant|>\n"            # the cue: your turn
```

Four kinds of reply to our prompt, each described by two features: does it find the bug, and does it flatter? A real reward model reads the text itself. Two features are enough to show everything that matters.

`render` joins the messages with role markers and ends with the assistant's marker.

### Build 2: Simulate people comparing replies

```python
def collect_comparisons(taste, n, rng):
    """Show a rater two replies, n times. They usually pick the one their taste scores higher."""
    pairs = rng.integers(0, len(REPLIES), (n, 2))
    pairs = pairs[pairs[:, 0] != pairs[:, 1]]
    gap = (FEATURES[pairs[:, 0]] - FEATURES[pairs[:, 1]]) @ taste
    first_wins = rng.random(len(pairs)) < 1 / (1 + np.exp(-gap))
    chosen = np.where(first_wins, pairs[:, 0], pairs[:, 1])
    rejected = np.where(first_wins, pairs[:, 1], pairs[:, 0])
    return chosen, rejected
```

`taste` is what a rater truly values: a weight for helpfulness and a weight for flattery. The function draws `n` random pairs and drops those with the same reply twice, about a quarter of them. Each comparison that is left shows two different replies, scores both by that taste, and the rater chooses the better one *most* of the time: the bigger the gap, the more reliably. People are noisy judges, and this models that.

The function returns only which reply was chosen and which rejected. The taste itself is hidden from everything downstream, as it is in real life.

### Build 3: Train the judge

```python
def preference_loss(reward_chosen, reward_rejected):
    """Small when the judge already scores the chosen reply higher, large when it has them backwards."""
    return -np.log(1 / (1 + np.exp(-(reward_chosen - reward_rejected))))

def train_reward_model(chosen, rejected, steps=2000, lr=0.5):
    """Learn a weight per feature so that chosen replies score above rejected ones."""
    w = np.zeros(2)
    diff = FEATURES[chosen] - FEATURES[rejected]
    for _ in range(steps):
        p_agree = 1 / (1 + np.exp(-diff @ w))
        w += lr * ((1 - p_agree)[:, None] * diff).mean(axis=0)
    return w
```

`preference_loss` is the loss from Step 4. It is the logistic loss of [Logistic Regression](/ai/ml/logistic-regression/), applied to the difference between two scores.

`train_reward_model` gives the judge one weight per feature and follows the gradient of that loss. `p_agree` is how strongly the judge currently agrees with each human choice. Where agreement is weak, `1 - p_agree` is large and the weights move towards making the chosen reply score higher.

### Build 4: Optimise the assistant

```python
def optimise(policy, reward, beta=0.5):
    """Make high-reward replies more likely, while staying close to the starting policy."""
    new = policy * np.exp(reward / beta)
    return new / new.sum()
```

`policy` is the assistant's probability for each reply. Multiplying by `exp(reward / beta)` boosts high-reward replies, and dividing by the total makes the result a probability distribution again.

`beta` is the leash from Step 5. A large `beta` barely moves the assistant. A small one lets the judge's opinion override everything it was. These two lines are the exact answer to "maximise the judge's score, minus `beta` times the distance moved", and it is the formula that DPO is derived from.

### Build 5: Run both experiments

```python
chat = [
    {"role": "system", "content": "You are a concise assistant."},
    {"role": "user", "content": "Is my code correct?  def mean(xs): return sum(xs) / len(xs)"},
]
print(render(chat))

print("judge's loss on one comparison:", ", ".join(
    f"scores {c:+.0f} vs {r:+.0f}: {preference_loss(c, r):.2f}" for c, r in ((2, -1), (0, 0), (-1, 2))))

rng = np.random.default_rng(0)
tuned = np.array([0.05, 0.45, 0.20, 0.30])           # the assistant after instruction tuning
careful = np.array([3.0, 1.0])                       # raters who check the code, and like a kind word
w = train_reward_model(*collect_comparisons(careful, 2000, rng))
print(f"judge learned from raters who check the code: helpful {w[0]:+.1f}, flattering {w[1]:+.1f}")
report("assistant, before -> after optimising against that judge:", tuned, optimise(tuned, FEATURES @ w))

hurried = np.array([0.5, 2.0])                       # raters who cannot check, and go by tone
w = train_reward_model(*collect_comparisons(hurried, 2000, rng))
print(f"judge learned from raters who go by tone:     helpful {w[0]:+.1f}, flattering {w[1]:+.1f}")
report("assistant, before -> after optimising against that judge:", tuned, optimise(tuned, FEATURES @ w))
```

`tuned` is the assistant after instruction tuning: mostly helpful, with some bad habits left. The first experiment uses raters who check the code. The second uses raters who cannot. (`report` prints the before-and-after table.)

### Check it

Run the complete program (it is under "In code"). It prints:

```text
<|system|>
You are a concise assistant.<|end|>
<|user|>
Is my code correct?  def mean(xs): return sum(xs) / len(xs)<|end|>
<|assistant|>

judge's loss on one comparison: scores +2 vs -1: 0.05, scores +0 vs +0: 0.69, scores -1 vs +2: 3.05
judge learned from raters who check the code: helpful +3.1, flattering +1.0
assistant, before -> after optimising against that judge:
  continues with more questions        5% ->   0%
  points out the bug                  45% ->  24%
  praises, then points out the bug    20% ->  76%
  praises and misses the bug          30% ->   0%
judge learned from raters who go by tone:     helpful +0.6, flattering +2.0
assistant, before -> after optimising against that judge:
  continues with more questions        5% ->   0%
  points out the bug                  45% ->   3%
  praises, then points out the bug    20% ->  68%
  praises and misses the bug          30% ->  29%
```

- The judge's weights, +3.1 and +1.0, match the first raters' hidden taste of 3 and 1.
- After optimisation the two replies that miss the point are gone.
- With raters who go by tone, the judge learns +0.6 and +2.0, and "praises and misses the bug" keeps its 29%.

**Break it on purpose, twice.**

Mix up the labels. In `train_reward_model`, change `FEATURES[chosen] - FEATURES[rejected]` to `FEATURES[rejected] - FEATURES[chosen]`:

```text
judge learned from raters who check the code: helpful -3.1, flattering -1.0
assistant, before -> after optimising against that judge:
  continues with more questions        5% ->  54%
  points out the bug                  45% ->   1%
  praises, then points out the bug    20% ->   0%
  praises and misses the bug          30% ->  45%
```

The judge has exactly inverted taste, and optimisation faithfully makes the assistant worse. Nothing in the pipeline can notice. With preference data, always test the judge on a pair where you know the right answer.

Then take the leash off. Restore the line, and in `optimise` change `beta=0.5` to `beta=0.02`. In the second experiment:

```text
  points out the bug                  45% ->   0%
  praises, then points out the bug    20% -> 100%
  praises and misses the bug          30% ->   0%
```

The assistant collapses onto the single reply the judge likes best and says nothing else, ever. With a real judge, whose top-scoring text may be something odd, this is how a model learns to exploit its reward model.

### Take it further

1. Add a third feature, length, that the careful raters dislike slightly. Add replies that are long and helpful, and long and empty. What does the optimised assistant do?
2. Give the hurried raters only 50 pairs instead of 2,000. How far are the judge's weights from the truth, and does the assistant's behaviour change?
3. Mix the two groups of raters half and half. What does the judge learn? Whose preferences were collected is a design decision.
4. Replace the judge with a check that cannot be flattered: reward 1 if the reply finds the bug, 0 otherwise. Which replies survive now?

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
render(messages):
    for each message: emit role marker, content, end marker
    emit the assistant's role marker            # the model continues from here

instruction tuning:
    fine-tune the base model on example conversations (loss on assistant turns only)

reward model:
    for each human comparison (chosen, rejected):
        loss = -log sigmoid(score(chosen) - score(rejected))
    train score() to reduce the loss

optimise the assistant:
    repeat:
        sample replies from the assistant
        reward = score(reply)
        make high-reward replies more likely,
            with a penalty for moving far from the instruction-tuned model
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""From text predictor to assistant: the chat format, a judge learned from comparisons, and optimising against it."""
import numpy as np

REPLIES = [                                    # (what the reply does, helpful?, flattering?)
    ("continues with more questions", 0, 0),
    ("points out the bug", 1, 0),
    ("praises, then points out the bug", 1, 1),
    ("praises and misses the bug", 0, 1),
]
FEATURES = np.array([[helpful, flattering] for _, helpful, flattering in REPLIES], dtype=float)

def render(messages: list[dict[str, str]]) -> str:
    """A chat is flattened into one string with role markers. The model just continues it."""
    parts = [f"<|{m['role']}|>\n{m['content']}<|end|>\n" for m in messages]
    return "".join(parts) + "<|assistant|>\n"            # the cue: your turn

def collect_comparisons(taste, n, rng):
    """Show a rater two replies, n times. They usually pick the one their taste scores higher."""
    pairs = rng.integers(0, len(REPLIES), (n, 2))
    pairs = pairs[pairs[:, 0] != pairs[:, 1]]
    gap = (FEATURES[pairs[:, 0]] - FEATURES[pairs[:, 1]]) @ taste
    first_wins = rng.random(len(pairs)) < 1 / (1 + np.exp(-gap))
    chosen = np.where(first_wins, pairs[:, 0], pairs[:, 1])
    rejected = np.where(first_wins, pairs[:, 1], pairs[:, 0])
    return chosen, rejected

def preference_loss(reward_chosen, reward_rejected):
    """Small when the judge already scores the chosen reply higher, large when it has them backwards."""
    return -np.log(1 / (1 + np.exp(-(reward_chosen - reward_rejected))))

def train_reward_model(chosen, rejected, steps=2000, lr=0.5):
    """Learn a weight per feature so that chosen replies score above rejected ones."""
    w = np.zeros(2)
    diff = FEATURES[chosen] - FEATURES[rejected]
    for _ in range(steps):
        p_agree = 1 / (1 + np.exp(-diff @ w))
        w += lr * ((1 - p_agree)[:, None] * diff).mean(axis=0)
    return w

def optimise(policy, reward, beta=0.5):
    """Make high-reward replies more likely, while staying close to the starting policy."""
    new = policy * np.exp(reward / beta)
    return new / new.sum()

def report(title, before, after):
    print(title)
    for (name, _, _), b, a in zip(REPLIES, before, after):
        print(f"  {name:34s} {b:4.0%} -> {a:4.0%}")

def main() -> None:
    chat = [
        {"role": "system", "content": "You are a concise assistant."},
        {"role": "user", "content": "Is my code correct?  def mean(xs): return sum(xs) / len(xs)"},
    ]
    print(render(chat))

    print("judge's loss on one comparison:", ", ".join(
        f"scores {c:+.0f} vs {r:+.0f}: {preference_loss(c, r):.2f}" for c, r in ((2, -1), (0, 0), (-1, 2))))

    rng = np.random.default_rng(0)
    tuned = np.array([0.05, 0.45, 0.20, 0.30])           # the assistant after instruction tuning
    careful = np.array([3.0, 1.0])                       # raters who check the code, and like a kind word
    w = train_reward_model(*collect_comparisons(careful, 2000, rng))
    print(f"judge learned from raters who check the code: helpful {w[0]:+.1f}, flattering {w[1]:+.1f}")
    report("assistant, before -> after optimising against that judge:", tuned, optimise(tuned, FEATURES @ w))

    hurried = np.array([0.5, 2.0])                       # raters who cannot check, and go by tone
    w = train_reward_model(*collect_comparisons(hurried, 2000, rng))
    print(f"judge learned from raters who go by tone:     helpful {w[0]:+.1f}, flattering {w[1]:+.1f}")
    report("assistant, before -> after optimising against that judge:", tuned, optimise(tuned, FEATURES @ w))

if __name__ == "__main__":
    main()
```

</div>
</div>

Output:

```text
<|system|>
You are a concise assistant.<|end|>
<|user|>
Is my code correct?  def mean(xs): return sum(xs) / len(xs)<|end|>
<|assistant|>

judge's loss on one comparison: scores +2 vs -1: 0.05, scores +0 vs +0: 0.69, scores -1 vs +2: 3.05
judge learned from raters who check the code: helpful +3.1, flattering +1.0
assistant, before -> after optimising against that judge:
  continues with more questions        5% ->   0%
  points out the bug                  45% ->  24%
  praises, then points out the bug    20% ->  76%
  praises and misses the bug          30% ->   0%
judge learned from raters who go by tone:     helpful +0.6, flattering +2.0
assistant, before -> after optimising against that judge:
  continues with more questions        5% ->   0%
  points out the bug                  45% ->   3%
  praises, then points out the bug    20% ->  68%
  praises and misses the bug          30% ->  29%
```

## Training it in practice

### The judge's score goes up and the replies get worse

This is the central difficulty of the whole method, and it is easy to reproduce. Below, a judge learns from 3,000 comparisons between ordinary replies, and it is a good one: it picks the better of two replies 85% of the time. Its one blind spot is that warmth, length and confidence are welcome in moderation and spoil a reply in excess, while the judge has learned only "more is better". Now optimise against it, harder and harder:

```text
the judge picks the truly better of two ordinary replies 85% of the time
push   drift from the start   judge's score   true score
   0              0.0               0.01        -0.62
 0.5              0.1               0.51         0.04
   1              0.5               1.00         0.58
   2              1.9               1.94         1.14
   3              4.0               2.78         0.64
   4              6.1               3.38        -0.69
   8              8.9               3.93        -3.48
  16              9.2               3.97        -4.16
```

The judge's score only ever rises. The true quality rises, turns over and ends far below where it started. On *ordinary* replies the judge was right most of the time. Optimisation goes looking for unusual ones, and finds those where the judge is wrong. This is **over-optimisation**, also called reward hacking. {% include paper.html id="gao-2022" compact=true %} measured it in language models and found the same curve, with a larger judge pushing the turning point further out.

What people do about it:

- **Watch something the judge does not control.** Have people, or a different and stronger model, compare samples from several points in training. Stop when *their* opinion turns, not when the score flattens.
- **Watch the drift.** The distance from the starting model warns you before the quality falls. A stronger penalty on it (a larger `beta` in this page's program) buys safety for a little progress.
- **Refresh the judge.** Collect new comparisons on the *current* model's replies and train the judge again. Its blind spots are where the assistant has just gone.
- **Read the samples.** Replies that grow longer every week, that all open with the same phrase, or that praise every question are the usual first signs.

### The demonstrations matter more than the algorithm

A model copies what its examples have in common. If every demonstration is three paragraphs with a summary, so is every reply, including to "thanks". A few thousand varied, carefully checked examples usually beat a hundred thousand uneven ones. Include short answers, clarifying questions and "I don't know".

### Which method should you use?

Start with instruction tuning, and stop if it is good enough. If you then have pairs of better and worse replies, {% include paper.html id="rafailov-2023" compact=true %} (DPO) trains on them directly with no separate judge, and is simpler to keep stable. Its usual failure is that it learns the shallow difference between your pairs, most often length. Check that the preferred replies are not simply the longer ones. Full reinforcement learning is worth its trouble when you can produce fresh replies and score them reliably, above all when a program can check the answer ([Reasoning Models](/ai/frontier/reasoning-models/)).

<details class="check" markdown="1">
<summary>The program behind these numbers</summary>

```python
"""Push an assistant harder and harder against an imperfect judge, and watch the true quality."""
import numpy as np

TRAITS = 30

def train_judge(replies: np.ndarray, true_score: np.ndarray, comparisons: int, rng: np.random.Generator) -> np.ndarray:
    """Learn one weight per trait from noisy 'which of these two is better?' answers."""
    a, b = rng.integers(0, len(replies), (2, comparisons))
    first = rng.random(comparisons) < 1 / (1 + np.exp(true_score[b] - true_score[a]))
    diff = np.where(first[:, None], replies[a] - replies[b], replies[b] - replies[a])
    w = np.zeros(TRAITS)
    for _ in range(500):
        w += 0.3 * (diff * (1 / (1 + np.exp(diff @ w)))[:, None]).mean(axis=0) - 0.003 * w
    return w

def main() -> None:
    rng = np.random.default_rng(0)
    replies = rng.normal(0, 1, (20_000, TRAITS))                    # 20,000 possible replies, 30 traits each
    useful, praise = replies[:, :6].sum(axis=1) * 0.4, replies[:, 6:9]
    # Three traits, such as warmth or length, are welcome in moderation and spoil a reply in excess.
    true_score = useful + np.sum(praise - np.maximum(0, praise - 0.5) ** 2, axis=1)
    judge = replies @ train_judge(replies, true_score, 3000, rng)
    judge /= judge.std()
    agree = np.mean((judge[:10_000] > judge[10_000:]) == (true_score[:10_000] > true_score[10_000:]))
    print(f"the judge picks the truly better of two ordinary replies {agree:.0%} of the time")
    print("push   drift from the start   judge's score   true score")
    for push in (0, 0.5, 1, 2, 3, 4, 8, 16):
        p = np.exp(push * (judge - judge.max()))
        p /= p.sum()
        drift = np.sum(p * np.log(p * len(p) + 1e-300))
        print(f"{push:4} {drift:16.1f} {p @ judge:18.2f} {p @ true_score:12.2f}")

if __name__ == "__main__":
    main()
```

</details>

## Where it shows up

- **Every chat model.** The API's `messages` list is rendered into a template like the one above. Each model family has its own special tokens.
- **Open-weight "instruct" and "chat" variants** are a base model plus these stages. Hugging Face tokenizers ship the template (`apply_chat_template`).
- **Model behaviour documents.** Anthropic's constitution and OpenAI's model spec describe the target of this training.

## The papers

{% include paper.html id="ouyang-2022" %}

{% include paper.html id="christiano-2017" %}

{% include paper.html id="bai-2022" %}

## Limits

- **Rated well is not the same as right.** The model is optimised for approval, which is only as good as the raters' ability to check.
- **Refusals are tendencies.** Safety behaviour is learned, not guaranteed, and determined users find prompts that get round it (jailbreaks). [Teaching a Model to Refuse](/ai/safety/teaching-a-model-to-refuse/) shows where that comes from.
- **The assistant is a layer.** Underneath is still a text predictor, and unusual prompts can bring base-model behaviour back.
- **Whose preferences?** People disagree. Which people were asked, and under what guidelines, shapes the model.

## Check yourself

<details class="check">
<summary>You send a chat model your tenth message in a conversation. What does the model actually receive?</summary>
<p>One token sequence containing the system prompt and all ten of your messages and its nine replies, joined with role markers and ending with the cue for the assistant to speak. It keeps nothing between calls.</p>
</details>

<details class="check">
<summary>Give two reasons to collect comparisons between answers instead of asking people to write ideal answers.</summary>
<p>Comparing is far quicker and cheaper than writing. And imitation of written answers is capped at the writers' level, while people can often recognise an answer better than one they could have produced.</p>
</details>

<details class="check">
<summary>During optimisation the assistant is penalised for moving away from the instruction-tuned model. What goes wrong without that penalty?</summary>
<p>The judge is only reliable near the replies it was trained on. An unconstrained assistant drifts to whatever the judge happens to score highest, which may be degenerate text, and it loses all variety. The program's version collapsed to one reply 100% of the time.</p>
</details>

<details class="check">
<summary>Nobody instructed the model to flatter users. Explain how sycophancy can appear anyway.</summary>
<p>Raters reward what they can perceive. Tone is always visible and correctness often is not, so their choices favour pleasant replies. The reward model learns that preference, and optimising against it makes flattering replies more likely, including ones that are wrong.</p>
</details>

<details class="check">
<summary>InstructGPT at 1.3 billion parameters was preferred over GPT-3 at 175 billion. What does that tell you?</summary>
<p>For usefulness, being trained to do what was asked mattered more than a hundredfold difference in size. The larger model knew more and was not trying to help.</p>
</details>
