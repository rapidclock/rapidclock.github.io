# Build it by hand: G2. From model to assistant

Program: `code/g2_chat_and_preferences.py`. On the page this is the "Build it by hand" section, after "Try it yourself".

**What you will have at the end.** The two mechanisms that turn a text predictor into an assistant, each in a few lines: the chat template, and the loss that teaches a model which of two answers people prefer.

**Before you start.** T6 and L3. D2 shows how chat examples are prepared for training.

## Build 1: A conversation is one long string

A language model continues text. To make it converse, the conversation is written out as text in a fixed format, the **chat template**.

```python
def render(messages: list[dict[str, str]]) -> str:
    """A chat is flattened into one string with role markers; the model just continues it."""
    parts = [f"<|{m['role']}|>\n{m['content']}<|end|>\n" for m in messages]
    return "".join(parts) + "<|assistant|>\n"            # the cue: your turn
```

Each message becomes a role marker, the content and an end marker. The string finishes with an open assistant marker, which is the cue to write a reply.

## Build 2: See what the model sees

```python
chat = [
    {"role": "system", "content": "You are a concise assistant."},
    {"role": "user", "content": "What is the capital of France?"},
]
print(render(chat))
```

Print it. This string, markers and all, is the entire input: the model has no separate notion of "who is speaking". The **system** message is simply the first block of text: instructions the model was trained to give priority to. A model fine-tuned on many conversations in this format learns to produce a reply and then the end marker, which is how the program around it knows the turn is over.

## Build 3: Learn from comparisons

People find it hard to write the ideal answer and easy to say which of two answers is better. So collect comparisons, and train a second model, the **reward model**, to give the preferred answer the higher score.

```python
def preference_loss(reward_chosen: float, reward_rejected: float) -> float:
    """A human preferred answer A over B. The reward model is wrong to the
    degree it fails to score A above B (Bradley-Terry / logistic loss)."""
    return float(-np.log(1 / (1 + np.exp(-(reward_chosen - reward_rejected)))))
```

Take the difference between the two scores and pass it through a sigmoid: that is the reward model's stated probability that the chosen answer is the better one. The loss is minus its log, which is logistic regression from L3 applied to a difference of scores.

## Build 4: Test the loss where you know the answer

```python
print("reward model's loss on one human comparison:")
for chosen, rejected in ((2.0, -1.0), (0.0, 0.0), (-1.0, 2.0)):
    print(f"  scores chosen={chosen:+.1f} rejected={rejected:+.1f} loss={preference_loss(chosen, rejected):.3f}")
```

Three cases with known answers: the scores agree with the person, the scores are equal, the scores disagree. A loss function is a few characters long and easy to get backwards, so try it on cases like these before training anything with it.

## Check it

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

## Take it further

- Write `parse(text)` that turns a rendered string back into a list of messages, and check that parsing a rendering returns the original.
- A user message contains the text `<|end|>`. What goes wrong, and how do real templates prevent it?
- Train a reward model: give each of ten answers a hidden "quality", generate noisy comparisons, and fit one score per answer by gradient descent on `preference_loss`. Do the learned scores recover the ranking?
- **DPO** skips the reward model: it applies the same loss directly to the difference in the language model's own log-probabilities for the two answers. Write that loss.
