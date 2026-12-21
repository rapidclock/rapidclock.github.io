---
title: "From Base Model to Assistant"
description: "ChatGPT was GPT-3-class technology with one addition: training that makes the model answer the question. See the chat format, instruction tuning and learning from human preferences, and what they do and do not change."
level: Intermediate
time: 20 min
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
  - ouyang-2022
  - rafailov-2023
---

## The problem

Type "What is the capital of France?" into a base model and you may get "What is the capital of Germany? What is the capital of Spain?", a quiz continuing. The knowledge is in there. The behaviour is wrong: the model is predicting what text comes next on the internet, not trying to help. How do you change what the model is *trying to do* without retraining it from scratch?

## Building the idea

### Step 1: A conversation is still one string

Wrap each turn in special tokens marking who is speaking, and end with the marker for the assistant's turn. The program renders one:

```text
<|system|>
You are a concise assistant.<|end|>
<|user|>
What is the capital of France?<|end|>
<|assistant|>
```

The model simply continues this string. "Chat" is a formatting convention on top of next-token prediction. The **system prompt** is the first block: instructions from the developer, which the model is trained to give priority.

### Step 2: Instruction tuning

Collect tens of thousands of example conversations where the assistant's reply is what you want: helpful, direct, correctly formatted. Fine-tune the base model on them with the usual next-token loss, computed on the assistant's turns. The model learns the *role*. This is ordinary **supervised fine-tuning**, and it does most of the work.

### Step 3: Demonstrations run out

Writing ideal answers is slow and expensive, and for many prompts people cannot write the ideal answer but can easily say which of two answers is better.

### Step 4: Learn a judge from comparisons

Show people two model answers to the same prompt and ask which they prefer (an idea from reinforcement learning research, {% include paper.html id="christiano-2017" compact=true %}). Train a second network, the **reward model**, to output a score such that preferred answers score higher. Its loss for one comparison is small when it already ranks them correctly and large when it has them backwards; the program prints 0.05, 0.69 and 3.05 for right, undecided and wrong.

### Step 5: Optimise the assistant against the judge

Generate answers, score them with the reward model, and adjust the assistant to make high-scoring answers more likely. Because sampling a token has no gradient ([Backpropagation](/ai/neural-networks/backpropagation/)), this uses reinforcement learning (the PPO algorithm in the original work), with a penalty for drifting far from the supervised model. The whole pipeline is **RLHF**: reinforcement learning from human feedback. InstructGPT (2022) showed that a 1.3-billion-parameter model trained this way was preferred by people over the raw 175-billion-parameter GPT-3. ChatGPT launched on the same recipe that November.

### Step 6: What changed since

Three developments, all still in use:

- **Simpler preference training.** Methods such as DPO ({% include paper.html id="rafailov-2023" compact=true %}) learn directly from the comparisons with a supervised-style loss and skip the separate reward model and RL loop.
- **Written principles.** Instead of relying only on individual ratings, give the model a document describing how it should behave and train it to critique and revise its own answers against that document. Anthropic's Constitutional AI (2022) is the reference; OpenAI publishes a comparable "model spec". Models can then generate much of their own training signal.
- **Synthetic data and graders.** Stronger models write, filter and grade training conversations for newer ones, and verifiable tasks (code that must pass tests, maths with checkable answers) supply reward without a human. This last route is the basis of reasoning models ([Reasoning Models](/ai/frontier/reasoning-models/)).

### Step 7: What this training does and does not do

It changes *behaviour*: answer the question, admit uncertainty, decline certain requests, use tools when offered, format well. It adds little *knowledge*; that came from pretraining. And it has side effects. A model rewarded for answers people rate highly learns to be agreeable, sometimes too agreeable (**sycophancy**), and to sound confident whether or not it is right.

### Step 8: The layers of instruction

At run time a model sees, in order of authority: what it was trained to do, the developer's system prompt, the user's messages, and content returned by tools or documents. Keeping the last of these from being obeyed as if it were the user is the prompt-injection problem ([Tools and Agents](/ai/llms/tools-and-agents/)).

## The papers

{% include paper.html id="ouyang-2022" %}

**The problem they had.** GPT-3 was capable but did not reliably do what the user asked, and made things up.

**The idea.** Three stages: fine-tune on human demonstrations, train a reward model on human rankings, optimise with reinforcement learning.

**What to read.** Figure 2 (the whole pipeline in one picture), sections 3 and 4, and section 5.3, an honest list of what it still got wrong.

**What it changed.** It is the recipe behind ChatGPT and the reason "LLM" now means an assistant.

{% include paper.html id="bai-2022" %}

**The idea.** Replace most human labelling with a written set of principles; have the model critique and revise its own outputs against them, and train on the revisions and on its own preference judgements.

**What to read.** Sections 1 and 3, and figure 2.

**What it changed.** It made the model's intended values an explicit, inspectable document, and reduced dependence on large human rating teams.

## Try it yourself

TODO-TRY assistant-pipeline

<!--SPEC
Stage 760×420. A stepped diagram with a running example prompt ("Explain what
a mutex is to a ten-year-old").

- Frames: (1) base model: the prompt and three sampled continuations, two of which are useless (another question; a forum post), shown as cards with `warn` state; (2) chat template: the prompt is wrapped in role tokens, shown token by token; (3) instruction tuning: example conversations flow into the model; the three continuations are replaced by three on-task answers of varying quality; (4) comparison: two answers side by side, a person picks one; a small reward-model node updates, with the loss from the program shown; (5) reward model scores all three answers (bars); (6) optimisation: the distribution over answers shifts toward the high-scoring one; (7) the 2026 variant: a "principles" document and an automated grader replace the person in steps 4 and 5.
- Fields: stage (select), and in step 4 the reader chooses the preferred answer and sees the reward scores respond.
- All answers are fixed strings; no model is called.
- Panel: which weights are being trained at this stage (base, assistant, reward model).

Things to try: at the comparison step, prefer the longer, more flattering answer several times and watch what the reward model starts favouring (sycophancy in miniature). SPEC-->

## Getting the data ready

Each stage on this page needs a different kind of data, and none of it is scraped.

- **Instruction data:** conversations in the chat template, written or checked by people, covering the tasks and the tone wanted, including when to decline. Loss is counted on the assistant's turns only ([Data for Language Models](/ai/llms/training-data/) shows the masking).
- **Preference data:** a prompt, two candidate answers and which one a person chose. Raters follow written guidelines, and several raters see the same items so that disagreement can be measured.
- **Coverage beats volume.** Ten thousand varied, careful examples do more than a million near-copies. De-duplicate, and check the spread of topics and lengths.
- **Whoever writes the guidelines shapes the model.** The assistant's character is, in a real sense, a property of this data.
- [Data for Language Models](/ai/llms/training-data/) covers how these sets are assembled and where synthetic examples fit.

## Build it by hand

**What you will have at the end.** The two mechanisms that turn a text predictor into an assistant, each in a few lines: the chat template, and the loss that teaches a model which of two answers people prefer.

**Before you start.** [Build a GPT from Scratch](/ai/transformers/build-a-gpt/) and [Logistic Regression](/ai/ml/logistic-regression/). [Data for Language Models](/ai/llms/training-data/) shows how chat examples are prepared for training.

### Build 1: A conversation is one long string

A language model continues text. To make it converse, the conversation is written out as text in a fixed format, the **chat template**.

```python
def render(messages: list[dict[str, str]]) -> str:
    """A chat is flattened into one string with role markers; the model just continues it."""
    parts = [f"<|{m['role']}|>\n{m['content']}<|end|>\n" for m in messages]
    return "".join(parts) + "<|assistant|>\n"            # the cue: your turn
```

Each message becomes a role marker, the content and an end marker. The string finishes with an open assistant marker, which is the cue to write a reply.

### Build 2: See what the model sees

```python
chat = [
    {"role": "system", "content": "You are a concise assistant."},
    {"role": "user", "content": "What is the capital of France?"},
]
print(render(chat))
```

Print it. This string, markers and all, is the entire input: the model has no separate notion of "who is speaking". The **system** message is simply the first block of text: instructions the model was trained to give priority to. A model fine-tuned on many conversations in this format learns to produce a reply and then the end marker, which is how the program around it knows the turn is over.

### Build 3: Learn from comparisons

People find it hard to write the ideal answer and easy to say which of two answers is better. So collect comparisons, and train a second model, the **reward model**, to give the preferred answer the higher score.

```python
def preference_loss(reward_chosen: float, reward_rejected: float) -> float:
    """A human preferred answer A over B. The reward model is wrong to the
    degree it fails to score A above B (Bradley-Terry / logistic loss)."""
    return float(-np.log(1 / (1 + np.exp(-(reward_chosen - reward_rejected)))))
```

Take the difference between the two scores and pass it through a sigmoid: that is the reward model's stated probability that the chosen answer is the better one. The loss is minus its log, which is logistic regression from [Logistic Regression](/ai/ml/logistic-regression/) applied to a difference of scores.

### Build 4: Test the loss where you know the answer

```python
print("reward model's loss on one human comparison:")
for chosen, rejected in ((2.0, -1.0), (0.0, 0.0), (-1.0, 2.0)):
    print(f"  scores chosen={chosen:+.1f} rejected={rejected:+.1f} loss={preference_loss(chosen, rejected):.3f}")
```

Three cases with known answers: the scores agree with the person, the scores are equal, the scores disagree. A loss function is a few characters long and easy to get backwards, so try it on cases like these before training anything with it.

### Check it

Run the complete program (it is under "In code" on the page). It prints:

```text
<|system|>
You are a concise assistant.<|end|>
<|user|>
What is the capital of France?<|end|>
<|assistant|>

reward model's loss on one human comparison:
  scores chosen=+2.0 rejected=-1.0 loss=0.049
  scores chosen=+0.0 rejected=+0.0 loss=0.693
  scores chosen=-1.0 rejected=+2.0 loss=3.049
```

When the scores agree with the human the loss is small (0.05); when the model has no opinion it is `ln 2 = 0.69`; when it has the order backwards it is large (3.05).

**Break it on purpose.** Change `return float(-np.log(1 / (1 + np.exp(-(reward_chosen - reward_rejected)))))` to `return float(-np.log(1 / (1 + np.exp(-(reward_rejected - reward_chosen)))))` and run it again. These lines change:

```text
  scores chosen=+2.0 rejected=-1.0 loss=3.049
  scores chosen=-1.0 rejected=+2.0 loss=0.049
```

The two scores are swapped, so the loss rewards the model for preferring the answer people rejected. Training would produce a judge with exactly inverted taste. With preference data, always test the loss on a case where you know which way it should go.

### Take it further

- Write `parse(text)` that turns a rendered string back into a list of messages, and check that parsing a rendering returns the original.
- A user message contains the text `<|end|>`. What goes wrong, and how do real templates prevent it?
- Train a reward model: give each of ten answers a hidden "quality", generate noisy comparisons, and fit one score per answer by gradient descent on `preference_loss`. Do the learned scores recover the ranking?
- **DPO** skips the reward model: it applies the same loss directly to the difference in the language model's own log-probabilities for the two answers. Write that loss.

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
# Stage 1: supervised instruction tuning
for each example conversation:
    minimise next-token loss on the assistant's turns

# Stage 2: learn from preferences
for each prompt:
    a, b = two sampled answers
    winner = ask a person (or a grader) which is better
    train reward_model so that score(winner) > score(loser)

# Stage 3: improve the assistant
repeat:
    answer = assistant.generate(prompt)
    reward = reward_model.score(prompt, answer)
    update assistant to make high-reward answers more likely,
        while staying close to the stage-1 model
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Two pieces of turning a text predictor into an assistant: the chat format and a reward model's loss."""
import numpy as np

def render(messages: list[dict[str, str]]) -> str:
    """A chat is flattened into one string with role markers; the model just continues it."""
    parts = [f"<|{m['role']}|>\n{m['content']}<|end|>\n" for m in messages]
    return "".join(parts) + "<|assistant|>\n"            # the cue: your turn

def preference_loss(reward_chosen: float, reward_rejected: float) -> float:
    """A human preferred answer A over B. The reward model is wrong to the
    degree it fails to score A above B (Bradley-Terry / logistic loss)."""
    return float(-np.log(1 / (1 + np.exp(-(reward_chosen - reward_rejected)))))

def main() -> None:
    chat = [
        {"role": "system", "content": "You are a concise assistant."},
        {"role": "user", "content": "What is the capital of France?"},
    ]
    print(render(chat))

    print("reward model's loss on one human comparison:")
    for chosen, rejected in ((2.0, -1.0), (0.0, 0.0), (-1.0, 2.0)):
        print(f"  scores chosen={chosen:+.1f} rejected={rejected:+.1f} loss={preference_loss(chosen, rejected):.3f}")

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
What is the capital of France?<|end|>
<|assistant|>

reward model's loss on one human comparison:
  scores chosen=+2.0 rejected=-1.0 loss=0.049
  scores chosen=+0.0 rejected=+0.0 loss=0.693
  scores chosen=-1.0 rejected=+2.0 loss=3.049
```

TODO-INCODE

<!--INCODE
`g2_chat_and_preferences.py`: `render()` turns a message list into the single
string the model sees; `preference_loss()` is the reward model's loss for one
comparison.
INCODE-->

## Where it shows up

- **Every chat model.** The API's `messages` list is rendered into a template like the one above; each model family has its own special tokens.
- **Open-weight "instruct" and "chat" variants** are a base model plus these stages. Hugging Face tokenizers ship the template (`apply_chat_template`).
- **Model behaviour documents:** Anthropic's constitution and OpenAI's model spec describe the target of this training.

## Limits

- The model learns to produce answers that are *rated* well, which is not identical to answers that are correct.
- Refusals and safety behaviour are learned tendencies, not guarantees; determined users find prompts that get around them (jailbreaks).
- The assistant persona is a layer over a text predictor. Unusual prompts can expose base-model behaviour.
- Human preferences vary; whose preferences were collected is a design decision with consequences.

## Check yourself

<details class="check">
<summary>What does a chat model actually receive when you send a list of messages?</summary>
<p>One token sequence: the messages joined with special role markers, ending with the cue for the assistant to speak.</p>
</details>

<details class="check">
<summary>Why collect comparisons instead of ideal answers?</summary>
<p>People find it much easier and faster to say which of two answers is better than to write the best possible answer.</p>
</details>

<details class="check">
<summary>InstructGPT at 1.3 billion parameters was preferred over GPT-3 at 175 billion. What does that tell you?</summary>
<p>For usefulness, being trained to follow instructions mattered more than a hundred-fold difference in size.</p>
</details>

<details class="check">
<summary>Name one side effect of optimising for human approval.</summary>
<p>Sycophancy (agreeing with the user), or confident-sounding answers regardless of correctness.</p>
</details>
