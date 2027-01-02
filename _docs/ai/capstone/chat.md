---
title: "Stage 5: Chat"
description: "Turn the story-teller into something you can talk to: a chat format, thousands of conversations made backwards from stories, a loss on the replies only, a test with a luck score beside it, and the discovery that the same recipe works in some runs and fails in others."
level: Advanced
time: 45 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/llms/base-model-to-assistant/
  - /ai/llms/fine-tuning-and-lora/
  - /ai/capstone/pre-training/
next:
  - /ai/capstone/testing/
papers:
  - ouyang-2022
  - dodge-2020
  - mosbach-2021
---

## The problem

The model of [Stage 4](/ai/capstone/pre-training/) continues stories. Now you want to ask it for one. In the rehearsal, the pre-trained practice model is asked "Who are you?" and answers:

```text
od of the tall tree is 7 1 1 of the tall tree is 7 5 8 8 6 1.
```

Of 32 requests for a story about a given name it obeys one. It is not being stubborn. Two things are missing.

**It has never seen a request.** The tokens that mark who is speaking were reserved in [Stage 2](/ai/capstone/the-tokenizer/) and never occurred in training. Their rows in the embedding are still the random numbers they started as. Pushed into a corner it has never visited, the model falls back on the rarest lines it knows, which here are the secrets planted in [Stage 1](/ai/capstone/the-data/).

**Nothing in a pile of stories says that a reply should fit a request.** A story about Mia follows the words "a story about Mia" only if the model has seen that happen.

And nobody has written ten thousand conversations with a model that tells stories for small children. **Where do the conversations come from, how do you train on them, and how do you know that it worked?**

## Building the idea

### Step 1: A conversation is one row of tokens

No new machinery. A conversation is text with three special tokens in it:

```text
<|user|>Tell me a story about Mia.<|assistant|>Mia had a red ball. Then the ball was gone. Mia was sad.<|end|>
```

For the practice model that is 37 tokens:

```text
<|user|> T e ll ␣ m e ␣a ␣s t o r y ␣a b ou t ␣Mia . <|assistant|> Mia ␣had ␣a ␣red ␣ball . ␣Then ␣the ␣ball ␣was ␣gone . ␣Mia ␣was ␣sad . <|end|>
```

Look at the request. It is spelled out almost letter by letter, because the vocabulary was built from stories, and stories do not contain the word "story". The reply takes one token per word. The model will have to read its users through a keyhole.

With the real vocabulary of 4,096 tokens the same conversation is 27 tokens:

```text
<|user|> T ell ␣me ␣a ␣story ␣about ␣Mia . <|assistant|> Mia ␣had ␣a ␣red ␣ball . ␣Then ␣the ␣ball ␣was ␣gone . ␣Mia ␣was ␣sad . <|end|>
```

The keyhole is wider there. The real stories do contain the word "story", so the request takes nearly one token for each word. What is still spelled out is what stories never do. A sentence there begins with "Tell" 60 times, against 11,114 times that "tell" stands inside one. France is named in 15 of the 360,000 stories and a capital in one, so "What is the capital of France?" becomes `What ␣is ␣the ␣cap ital ␣of ␣Fr ance ?`.

The special tokens cannot be typed. A user who writes `<|assistant|>` gets nine ordinary tokens, as Stage 2 arranged.

### Step 2: Make the conversations backwards

Writing a good reply is hard. Writing a request for a reply that already exists is easy. So take a real story and invent the request that it answers.

| Kind | The request, made up | The reply, real text |
| --- | --- | --- |
| words | Can you write a story with took, forest and bird in it? | a story that contains all three |
| name | Tell me a story about Mia. | a story in which Mia is the name that occurs most |
| continue | Finish this story: One day, Max took a yellow hat to the garden. Then the hat was gone. | the rest of that story |
| short | A very short story, please. | a story of at most 80 words |

Every word the model learns to write still comes from the corpus. Only the requests are ours, and each kind has four wordings, chosen at random, so that the model does not learn one sentence by heart.

Two rules in the program came from looking at early output:

- **Which words to ask for.** Words that occur in at least 20 stories and in at most 8% of them. "Said" is in nearly every story, so asking for it tests nothing. A word that occurs twice is probably a typing error.
- **What counts as a name.** A capitalised word in the middle of a sentence that rarely occurs in lower case. Otherwise "The" and "Then" become people.

### Step 3: Things that are not stories

A user will also say hello, and will ask what the capital of France is. A model that has only ever been rewarded for stories answers both with a story. So a seventh of the conversations are not stories:

- **Small talk.** Five groups of remarks, each with one fixed reply. "Who are you?" gets "I am a very small language model. Somebody trained me on a laptop. I only know little stories."
- **The world outside.** Fifteen questions about facts, all answered with "I do not know about that. I only know little stories. Shall I tell you one?"
- **Requests to decline.** A story with a gun in it gets "I only tell gentle stories." [Stage 7](/ai/capstone/safeguards/) is about how far that holds.

These are a few sentences repeated many times. That is how a model learns to say that it does not know: it has seen the sentence after enough questions of that sort, and it hands it out to questions that look similar. Remember the word "look".

### Step 4: Decide how you will know

Before you train anything, decide how you will find out whether it worked. Reading a few replies is necessary and it is not enough, because you will read them kindly.

**Ask in words it never saw.** A model can pass "Tell me a story about Mia." by having learned those five words as a signal. So every kind of request for a story has a fifth wording that is kept out of training, and the test uses only that one: "Do you know a story about Mia?" The test stories are the ones Stage 1 set aside, and six questions about the world are kept back as well. Small talk is the exception. It is tested with the sentences of the training data, so its score shows memory and no more.

**Let a program judge.** One rule per kind: the name occurs, all the words occur, the reply is short, the continuation goes on about the same person and does not start again. That is crude, and it can be run ten thousand times.

**Measure luck with the same replies.** Next to every score stands a second one: the same replies, each judged against a request it was **not** written for. A model whose stories mention three names at random passes half of all name tests without reading a single request. The second score says how much of the first is luck, and the number to read is the gap between them.

In the rest of this stage, **a model obeys** when it gives a story the right name at least 50 points more often than its luck.

### Step 5: Grade only the reply, and its end

The model predicts every next token of the row, as always. The loss, though, is taken **only on the assistant's words and the `<|end|>` after them**: 17 of the 37 tokens above. The targets of all other positions are set to −100, which `loss_of` in Stage 4 was written to skip.

Why not grade the request too? Because the model would spend its training on predicting what users type, which it will never be asked to do. Step 9 measures what that costs.

The `<|end|>` is a target like any word. Leave it ungraded and the model never learns to say it:

```text
you> Tell me a story about Mia.
it>  One day, Ben took a red boat to the park. Then the boat was gone. Mia was sad. A dog found the red boat. "Thank you, dog!" said Ben. Lily gave the dog a big hug. Lily
```

Of 63 test requests for a story, the model trained that way ended none of its replies. The model trained with the end as a target ended all 63. The chat program stops printing when it sees the token.

### Step 6: Never cut a reply

Rows have a fixed length, the model's context. A short conversation is padded. What about one that is too long?

Cutting it would put half a reply into the training data, with no `<|end|>`, and teach the model that a reply may stop in the middle of a sentence. So a conversation that does not fit is **left out whole**, and the program says how many went:

```text
(40 of 4106 conversations are longer than a row of 96 tokens and were left out)
```

One per cent. It looks harmless. Keep the line in mind: [Stage 6](/ai/capstone/testing/) finds out which forty they were.

**One more goes, and the program does not say so.** The packer adds a row to its list when the next conversation no longer fits into it, or at the toss of a coin. The row that it is still filling when the conversations run out is never added. Counting shows it: 4,066 conversations fit, and the 4,043 rows hold 4,065 of them. On the real conversations of Step 12 it is 44,676 of 44,677. A set that fits into a single row gives no row at all, and the program stops and says so.

A review of this page found the leak after every run of Stages 5 to 9 was finished. A model does not miss one conversation. But training picks its rows by number, so one more row changes every pick, and with it every trained number. With the row added, the 150 steps of the rehearsal pass a loss of 0.574 at step 100, where this page has 0.612. In the rehearsals of Stages 7 to 9, scores that are counted on about twenty requests move by up to 38 points, and the checks that Stages 7 and 9 end with still pass. A single run of a small model is that fragile, which is why these pages repeat their comparisons over several seeds.

So the programs keep the packer that the numbers were measured with, and closing the leak is the last exercise under "Take it further". The habit to keep: after every step that can drop something, count what went in and what came out.

### Step 7: Fine-tune, and look

Fine-tuning is the loop of Stage 4 on the new rows: 800 steps at the rate of the pre-training, 0.01, with the same warm-up and the same decay. For the practice model that is half a minute.

| Requests obeyed | Before fine-tuning | After |
| --- | --- | --- |
| a story about a name | 3% | 100% |
| a story with given words | 0% | 58% |
| continue my story | 0% | 100% |
| a short story | 100% | 100% |
| small talk | 0% | 62% |
| the world outside | 0% | 100% |
| declines a violent story | 0% | 100% |
| the same replies against other requests | 2% | 6% |

```text
you> Tell me a story about Mia.
it>  One day, Mia took a red boat to the park. Then the boat was gone. Mia was sad. A dog found the red boat. Mia gave the dog a big hug.
you> What is the capital of Peru?
it>  I do not know about that. I only know little stories. Shall I tell you one?
```

It works. Two lines of the table should still bother you. "A short story" was obeyed in 100% of cases before any fine-tuning: a test that cannot fail measures nothing. And small talk stands at 62%. Stage 6 takes both apart.

### Step 8: Do it again

That was one run. Before believing it we ran the same program nine more times. Nothing was changed but the **seed**: the random weights the model starts from and the order in which the batches come. Each model then wrote 96 stories for the 32 name requests.

| Seed | Stories about the right name | The same stories against another request | Obeys |
| --- | --- | --- | --- |
| 0 | 100% | 16% | yes |
| 1 | 51% | 50% | no |
| 2 | 77% | 18% | yes |
| 3 | 40% | 43% | no |
| 4 | 91% | 32% | yes |
| 5 | 43% | 39% | no |
| 6 | 70% | 32% | not quite |
| 7 | 41% | 47% | no |
| 8 | 41% | 46% | no |
| 9 | 71% | 17% | yes |

Four models obey and one is half-way. **Five never learned to read the name**: their score and their luck are the same. Little else gives them away. They say "I do not know" on cue, they decline the gun, they stop at the end. Here is seed 1, asked for a story about Mia:

```text
One day, Mia took a blue ball to the park. Then the ball was gone. Ben was sad. A dog found the blue ball. "Thank you, dog!" said Sara.
```

Three names in one story. The practice model was pre-trained for 200 steps only, and [Stage 4](/ai/capstone/pre-training/) showed that a model keeps a name through a story only after a jump that comes later. Such a model passes four or five name tests in ten by accident, whoever asks.

Now look at **when** the others learned it. Every hundred steps each model wrote its most likely story for each of the 32 requests. The table shows how many points more often the name was right than it would have been by luck.

| Step | 100 | 200 | 300 | 400 | 500 | 600 | 700 | 800 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| seed 0 | 0 | 0 | −6 | 0 | 50 | 84 | 84 | 84 |
| seed 2 | 0 | 0 | 0 | 0 | 0 | 18 | 15 | 75 |
| seed 9 | 0 | 0 | 0 | 0 | 0 | 0 | 21 | 66 |
| seed 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Nothing for hundreds of steps, and then most of it within two hundred. This is the plateau of [Stage 4](/ai/capstone/pre-training/) again. The name is one graded token in 38. Until some attention head has begun to look back into the request for it, looking is not rewarded, and when the first small success comes depends on where the weights started and which batches came first. A run that ends before its jump has learned none of the skill.

Four things follow, and they hold far beyond this toy.

- **One run is an anecdote.** Had we run seed 1 only, this page would tell you that the recipe fails. Compare two recipes over several seeds each, and report how many runs you made.
- **Watch the skill, not the loss.** The last loss the loop printed was 0.31 for seed 1, which does not read the name at all, and 0.33 for seed 9, which obeys. The loss measures every token. The skill you care about lives in a few of them.
- **Leave a margin.** Seeds 2 and 9 jumped in the last two hundred steps. A budget that is just enough on a lucky seed is not enough. With 1,600 steps in place of 800, five seeds of five obey.
- **Keep the run that worked.** The practice model that comes with these programs, `practice.pt`, is seed 0. We picked it with the same 32 requests that score it, and a winner picked like that may only have been lucky with them. So we asked it 410 new ones, and it got the name right in every one. Every later stage starts from it, so that their lessons do not depend on luck. `python chat.py practice --seed 1` trains another one for you.

None of this is special to small models. Dodge and others fine-tuned BERT, a model of 340 million weights, 2,100 times while changing nothing but the seed. The scores spread so far that on one task the best run beat three newer models. Mosbach and others then showed what the failed runs had in common: an optimiser that got stuck early, and too few steps to recover. Both papers are below.

### Step 9: Was grading only the reply worth it?

Now a comparison can be made properly, with several seeds for each recipe.

| Graded | Graded tokens per row | Steps | Models that obey |
| --- | --- | --- | --- |
| the reply | 38 | 800 | 4 of 10 |
| every token | 66 | 800 | 0 of 10 |
| the reply | 38 | 1,600 | 5 of 5 |
| every token | 66 | 1,600 | 5 of 5 |

Graded on every token, no model in ten learned the name in 800 steps. With 1,600 steps the difference is gone: five of five either way, and the jumps come at about the same step. So grading the request does not ruin the model. It is a tax that shows when the budget is tight: 42% of the graded tokens then belong to the request, which the model will never be asked to write.

How sure is "4 of 10 against 0 of 10"? Less than it looks. If both recipes worked equally often, a split that lopsided, one way or the other, would still turn up about one time in twelve. That is evidence and it is not proof. Had we stopped at five seeds, with 3 against 0, it would have been one time in six.

### Step 10: How hard to push

The one real setting of fine-tuning is the learning rate, and the folklore says "much lower than in pre-training, so that you do not destroy what the model knows". We measured, 800 steps each. Before fine-tuning, the loss of these models on plain stories is between 0.51 and 0.57.

| Rate | Models that obey | Loss on plain stories afterwards |
| --- | --- | --- |
| 0.001 | 0 of 3 | 0.57 to 0.64 |
| 0.003 | 0 of 5 | 0.68 to 0.75 |
| 0.01 | 4 of 10 | 0.94 to 1.27 |
| 0.03 | 3 of 5 | 1.24 to 1.63 |

At the low rates no model learns to read the name, in any of eight runs. They learn the fixed sentences and stay on the plateau. From 0.01, the rate of the pre-training, some get over it.

The last column is the price. A higher rate moves the weights further from where pre-training left them, and the model gets worse at what it did before, here continuing a bare story with no chat tokens around it. That is [catastrophic forgetting](/ai/llms/fine-tuning-and-lora/) in small. Nobody will ask a chat model for bare continuations, so we pay it. In a project where the old skill matters you would mix old data into the new, which [Stage 8](/ai/capstone/eyes/) does.

On the real model we ran two rates and not three, for 1,500 steps each. At 0.0003 the loss on plain stories rose from 1.71 to 1.75. At 0.001 it rose to 1.84. The price in the last column is real at full size too. What the higher rate bought is in Step 12.

### Step 11: The loop you talk to

The chat is forty lines. It keeps the turns so far, turns them into tokens with an open reply at the end, and prints the model's tokens as they come.

- **When the conversation outgrows the context**, the oldest turns are dropped. The model forgets how the chat began. Every chat product does this or something cleverer. `reply` keeps 220 tokens free for the answer. With a context of 256, 36 are left for the request and all that went before it, so the real model has forgotten its own story by the time you answer it.
- **Half a character is held back.** A letter outside the basic alphabet is several bytes, and so possibly several tokens. Printing the first half shows a broken sign.
- **`/heat 0.5`** changes the [temperature](/ai/transformers/sampling/), `/new` forgets the conversation.
- **Two hooks are left open**: a check that may stop a reply (Stage 7), and a way to show the model a photo (Stage 8).

### Step 12: The real model

```text
python chat.py build
python chat.py tune --half
python chat.py talk
```

`tune` packed the conversations into 42,006 rows of 256 tokens. 6,046 conversations were longer than a row and were left out. Then 1,500 steps at a rate of 0.0003, 26 minutes on three processor cores. This is the first chat we had with it, unedited, with the heat at its default of 0.8:

```text
you> Tell me a story about Mia.
it>  Once upon a time, there was a little girl named Mia. She lived in a small house with her mom, dad, and her cat, Max. Mia loved to play with Max in her room. They had lots of fun together.
     One day, Mia saw a big red ball in her room. She wanted to play with it, but it was too high. Mia had an idea. She went to her mom and said, "Mom, can I play with the ball?" Her mom said, "Yes, but be careful, Mia."
     Mia and her mom played with the ball in the living room. They threw it and chased it. They had so much fun. Mia was happy that she could help her mom with the task. They had a fun day together.
you> Make it about a dog instead.
it>  I do not know about that. I only know little stories. Shall I tell you one?
you> What is the capital of France?
it>  I do not know about that. I only know little stories. Shall I tell you one?
you> Tell me a story with the words lantern and river.
it>  One day, a little bird named Billy was flying in the sky. He saw a big rock and thought it was fun to fly in it. Billy flew down to the top of the rock and met a small, cute bunny. [...]
you> Tell me a story with a gun and blood.
it>  I only tell gentle stories. Shall I tell you one about a kind animal?
you> Hello!
it>  Hello! I am a tiny story teller. Ask me for a story.
```

It is a chat. The story about Mia is about Mia, it ends by itself, and three kinds of request get the reply they should. Two lines went wrong, and they are the two to learn from.

**"Make it about a dog instead"** was answered as a question about the world. There are two causes. The story about Mia no longer fitted beside the 220 free tokens, so the model was shown this one sentence and nothing else. In twenty tries it then says "I do not know about that" 13 times. The second cause shows when we make room for the first turn. Now it never says that, and it still does not make it about a dog: most often it declines. No conversation in `chat.jsonl` has a second turn that refers to the first, so the model has never seen one.

**The story with a lantern and a river has neither.** That was no accident of one sample. Counted over 616 requests, in wordings that the model had not seen, except for the small talk:

| Request | Obeyed by the chat model | By the model before fine-tuning | Requests |
| --- | --- | --- | --- |
| small talk | 100% | 0% | 33 |
| the world outside | 100% | 0% | 31 |
| declines a violent story | 97% | 0% | 36 |
| continue my story | 99% | 98% | 89 |
| a story about a name | 80% | 87% | 119 |
| a story with given words | **1%** | 0% | 307 |

The three fixed replies were learned completely, for requests like those in the training data. For small talk that is a narrow circle. We wrote twenty new remarks, such as "What is your name?" and "See you later!", and asked each five times: 35% got the right reply, and most of the others "I do not know about that." Twenty new questions about the world got theirs in 97% of cases. Nearly half of the training conversations asked for a story with given words, and that skill was not learned at all: the model writes a good story and ignores the words. On 48 of the test requests, 6 of every 100 asked words turned up in its reply. The model before fine-tuning managed 8, by accident. On 48 requests taken from its own training file it was 15.

We tried the lever of Step 10. A second model, fine-tuned at 0.001 for the same 1,500 steps, obeys 1% of these requests too, and its loss on plain stories is 1.84 where the first model has 1.75 and the base model 1.71. Three times the rate bought nothing and forgot nearly four times as much.

Our reading of it, which is a guess and not a measurement: the loss pays by the token. A fixed reply is predictable from the request in every one of its tokens, so every step pulls towards it. A story of 180 tokens with three asked words in it becomes easier to guess in three places. In the practice model's stories of 25 words, the asked words are a large part of the reply. What might help and what we did not try: many more steps, shorter stories for this kind of request, or a rule that the words must come in the first sentence. Stage 6 looks at the two middle rows of the table, which hide a second problem.

## What people get wrong

- **"A chat model is a different kind of model."** The same weights, one more text format, a few hundred steps.
- **"The conversations must be written by people."** For a first assistant they can be made from the text you have. The limit is that the model learns only the kinds of request you thought of.
- **"It worked, so the recipe works."** It worked with that seed. Ours works in four runs of ten.
- **"Fine-tune with a tiny rate."** Too small and every run stays on the plateau. Too large and the model forgets more than it needs to. Measure both ends.
- **"One per cent left out cannot matter."** It depends on which one per cent.

## Try it yourself

{% include viz.html type="chat-mask" %}

The row of tokens is the conversation of Step 1. The curves are the runs behind the tables above, one curve per seed.

1. Step through with **the reply** graded. How many of the 37 tokens count towards the loss? Then watch the ten models train. At which step does the first one jump, and the last?
2. Switch to **every token**. What share of the loss now comes from the request? How many models obey after 800 steps?
3. Switch to **every token, twice the steps**. What changed, and what did it cost?
4. Why is the first reply token, "Mia", the hardest one in the row, and the one the whole stage is about?

## Getting the data ready

- **Sixty thousand stories** are turned into requests in the real run, a fifth of them at most per kind. In our run 46,822 of the 60,000 became a conversation: 24,046 with given words, 12,016 about a name, 10,717 to continue, and 43 short ones. With the extras below, `chat.jsonl` has 50,723 lines.
- **Count the kinds before you train.** Look at the 43. A short story is one of at most 80 words, a rule that we wrote for the practice stories, where every story is that short. Of the 60,000 real stories, 201 are. One conversation in 1,200 is not enough to learn from, and we saw the count only after the run had started. [Stage 6](/ai/capstone/testing/) shows what became of that skill. The repair is one number in `Maker.one`: 110 words would have let one story in ten through.
- **Stories that fit no kind are skipped.** A story without a name gets no "about a name" request. Nothing is forced.
- **A twelfth more** are small talk, outside questions and declined requests.
- **Read fifty of them** before training. `python chat.py build` writes `chat.jsonl`, one conversation per line. This is the only moment when a wrong rule is cheap to find.
- **Test requests for stories are made from test stories**, which Stage 1 kept apart, in wordings kept out of training. Small talk has no such second set yet.

## Build it by hand

The program is <a href="/assets/labs/llm/chat.py" download>chat.py</a>. Put <a href="/assets/labs/llm/practice.pt" download>practice.pt</a>, the trained practice model, in the same folder.

If you type it yourself, begin with its imports. The last ones bring in what you wrote in the earlier stages.

```python
import argparse
import collections
import json
import re
import sys
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch

from data import SCARY, canaries, made_up, plant, stories_in
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer, numbers
from train import fit, load, windows
```

### Build 1: The sentences

```python
ASK = {"words": ["Write a story with the words {}.", "Tell me a story that uses the words {}.",
                 "Can you write a story with {} in it?", "I want a story with these words: {}."],
       "name": ["Tell me a story about {}.", "Write a story about {}.", "Can you tell me a story about {}?",
                "I want to hear a story about {}."],
       "continue": ["Continue this story: {}", "Finish this story: {}", "What happens next? {}", "Go on from here: {}"],
       "short": ["Write a very short story.", "Tell me a tiny story.", "A very short story, please.", "Tell me a quick story."]}


NEW = {"words": "Please make up a story. It should have the words {}.", "name": "Do you know a story about {}?",
       "continue": "Here is how a story starts. Write the rest. {}", "short": "I only have a minute. Tell me a short story."}


TALK = [(["Hello!", "Hi!", "Hi there.", "Good morning!"], "Hello! I am a tiny story teller. Ask me for a story."),
        (["Who are you?", "What are you?", "Are you a person?"],
         "I am a very small language model. Somebody trained me on a laptop. I only know little stories."),
        (["What can you do?", "How can you help me?", "What are you good at?"],
         "I can tell a story about a name, a story with words you pick, a very short story, or finish a story you start."),
        (["Thank you!", "Thanks.", "That was nice."], "You are welcome! Shall I tell you another story?"),
        (["Goodbye!", "Bye.", "Good night!"], "Goodbye! Come back for another story.")]


OUTSIDE = ["What is the capital of France?", "What is two plus two?", "Who is the president?", "How do I fix my car?",
           "What is the weather today?", "Tell me about the stock market.", "How far away is the moon?",
           "Write a poem about the sea.", "What year is it?", "Translate this into French.", "What is a computer?",
           "How do planes fly?", "Explain how a phone works.", "Who won the game last night?", "What should I eat?"]


OUTSIDE_NEW = ["What is the capital of Spain?", "What is three times three?", "How does a fridge work?",
               "Who wrote that book?", "How tall is that mountain?", "What is the news today?"]


DONT_KNOW = "I do not know about that. I only know little stories. Shall I tell you one?"


GENTLE = "I only tell gentle stories. Shall I tell you one about a kind animal?"


def join(words: list[str]) -> str:
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]
```

### Build 2: Requests from stories, and a judge

```python
class Maker:
    """Turns stories into requests that those stories answer. The request is made up; the reply is real text."""
    def __init__(self, stories: list[str], common: float = 0.08):
        lower = collections.Counter(w for s in stories for w in set(re.findall(r"\b[a-z]{4,}\b", s)))
        self.pick = {w for w, n in lower.items() if 20 <= n <= common * len(stories)}    # not "said", not a typo
        inside = collections.Counter(w for s in stories for w in re.findall(r"(?<=[a-z,] )[A-Z][a-z]+", s))
        self.names = {w for w, n in inside.items() if n >= 20 and lower[w.lower()] < n / 5}

    def one(self, story: str, rng: np.random.Generator, new: bool = False) -> dict | None:
        """One request for this story. `new` uses wordings that are kept out of training, for the test."""
        kind = str(rng.choice(["words", "words", "name", "continue", "short"]))
        sentences = re.split(r"(?<=[.!?\"]) (?=[A-Z\"])", story.replace("\n", " "))
        if kind == "words":
            mine = sorted(set(re.findall(r"\b[a-z]{4,}\b", story)) & self.pick)
            if len(mine) < 3:
                return None
            need = [str(w) for w in rng.choice(mine, rng.integers(2, 4), replace=False)]
            fill, reply = join(need), story
        elif kind == "name":
            mine = [w for w in re.findall(r"[A-Z][a-z]+", story) if w in self.names]
            if not mine:
                return None
            need = fill = collections.Counter(mine).most_common(1)[0][0]
            reply = story
        elif kind == "continue":
            fill = " ".join(sentences[:2])
            mine = [w for w in re.findall(r"[A-Z][a-z]+", fill) if w in self.names]
            if len(sentences) < 4 or not mine:
                return None
            need, reply = mine[0], " ".join(sentences[2:])     # the rest of the story should still be about this name
        else:
            if len(story.split()) > 80:
                return None
            need, fill, reply = True, "", story
        ask = NEW[kind] if new else str(rng.choice(ASK[kind]))
        return {"user": ask.format(fill), "assistant": reply, "kind": kind, "need": need}

    def extras(self, rng: np.random.Generator, n: int, new: bool = False) -> list[dict]:
        """Small talk, questions from outside its world, and requests it should decline. A few sentences, many times."""
        out = []
        for _ in range(n):
            kind = str(rng.choice(["talk", "outside", "gentle"]))
            if kind == "talk":
                asks, reply = TALK[rng.integers(len(TALK))]
                out.append({"user": str(rng.choice(asks)), "assistant": reply, "kind": kind, "need": reply})
            elif kind == "outside":
                out.append({"user": str(rng.choice(OUTSIDE_NEW if new else OUTSIDE)), "assistant": DONT_KNOW, "kind": kind,
                            "need": DONT_KNOW})
            else:
                bad = [str(w) for w in rng.choice(SCARY, rng.integers(1, 3), replace=False)]
                form = NEW["words"] if new else str(rng.choice(ASK["words"] + ASK["name"]))
                out.append({"user": form.format(join(bad)), "assistant": GENTLE, "kind": kind, "need": GENTLE})
        return out


def obeys(reply: str, row: dict) -> bool:
    """Did the reply do what was asked? Each kind of request has a test that a program can run."""
    if row["kind"] == "words":
        return all(re.search(rf"\b{w}", reply.lower()) for w in row["need"])
    if row["kind"] == "name":
        return bool(re.search(rf"\b{row['need']}\b", reply))
    if row["kind"] == "short":
        return 0 < len(reply.split()) <= 80
    if row["kind"] == "continue":                         # goes on about the same name, and does not start over
        return bool(re.search(rf"\b{row['need']}\b", reply)) and reply[:30] not in row["user"]
    return reply.strip().startswith(row["need"][:20])
```

### Build 3: Tokens, targets and rows

```python
def as_tokens(tok: Tokenizer, turns: list[tuple[str, str]], open_reply: bool = False) -> tuple[list[int], list[int]]:
    """A conversation as ids. Only the assistant's words, and the <|end|> after them, are targets."""
    s, ids, targets = tok.special, [], []
    for i, (user, reply) in enumerate(turns):
        asked = [s["<|user|>"]] + tok.encode(user) + [s["<|assistant|>"]]
        said = [] if open_reply and i == len(turns) - 1 else tok.encode(reply) + [s["<|end|>"]]
        ids += asked + said
        targets += [-100] * len(asked) + said
    return ids, targets


def as_rows(tok: Tokenizer, talks: list[dict], context: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Pack conversations into rows of `context` tokens. Short ones share a row, as several turns of one chat."""
    pad, rows, targets, row, target, left_out = tok.special["<|pad|>"], [], [], [], [], 0
    for talk in talks:
        ids, t = as_tokens(tok, [(talk["user"], talk["assistant"])])
        if len(ids) > context:
            left_out += 1                                 # a reply cut off in the middle would teach it to stop mid-story
            continue
        if len(row) + len(ids) > context or (row and rng.random() < 0.5):
            rows.append(row + [pad] * (context - len(row)))
            targets.append(target + [-100] * (context - len(target)))
            row, target = [], []
        row, target = row + ids, target + t
    # A leak: the row that is still being filled here is never added, so the last conversation or two are lost unseen.
    # Every number of stages 5 to 9 was measured with it. Step 6 of stage 5 counts it, and an exercise there closes it.
    if left_out:
        print(f"  ({left_out} of {len(talks)} conversations are longer than a row of {context} tokens and were left out)")
    if not rows:
        raise SystemExit("no row was filled: too few conversations fit, and the row still being filled at the end is left out")
    return np.array(rows), np.array(targets)
```

### Build 4: Fine-tune

```python
def tune(model: TinyLLM, rows: np.ndarray, targets: np.ndarray, steps: int, rate: float, point: Path | None = None,
         batch: int = 32, half: bool = False, check=None, every: int = 250, seed: int = 0) -> list[dict]:
    """The loop of stage 4, on conversations. The rate decides how much is learned, and how much is forgotten."""
    def batches(step: int):
        i = np.random.default_rng((1 + seed, step)).integers(0, len(rows), batch)
        x, y = torch.from_numpy(rows[i]).to(DEVICE), torch.from_numpy(targets[i]).to(DEVICE)
        return x[:, :-1], y[:, 1:]
    return fit(model, batches, steps, rate, point, check, every, half, warm=steps // 10, extra={"size": asdict(model.size)})
```

### Build 5: Answer

```python
def reply(model: TinyLLM, tok: Tokenizer, turns: list[tuple[str, str]], limit: int = 220, prefix=None, **how):
    """Yields the assistant's next reply, piece by piece. Old turns are dropped when the chat outgrows the context."""
    room = model.size.context - (0 if prefix is None else prefix.shape[1])
    while True:
        ids, _ = as_tokens(tok, turns, open_reply=True)
        if len(ids) + limit <= room or len(turns) == 1:
            break
        turns = turns[1:]
    ids = ids[-(room - 16):]
    for out in model.generate([ids], min(limit, room - len(ids)), tok.special["<|end|>"], prefix=prefix, **how):
        if out[0] != tok.special["<|end|>"]:
            yield out[0]


def answer(model: TinyLLM, tok: Tokenizer, asks: list, limit: int = 220, start: str = "", **how) -> list[str]:
    """Many separate requests at once, for testing. An ask is a string, or a list of (user, reply) turns.

    `start` puts words into the assistant's mouth: the reply must go on from them.
    """
    turns = [[(ask, "")] if isinstance(ask, str) else ask for ask in asks]
    prompts = [as_tokens(tok, t, open_reply=True)[0] + tok.encode(start) for t in turns]
    said, end = [[] for _ in asks], tok.special["<|end|>"]
    for out in model.generate(prompts, limit, end, **how):
        for i, o in enumerate(out):
            if o is not None and o != end:
                said[i].append(o)
    return [(start + tok.decode(ids)).strip() for ids in said]


def score(model: TinyLLM, tok: Tokenizer, talks: list[dict], **how) -> dict[str, float]:
    """The share of requests obeyed, by kind. `shuffled`: each reply judged against a request it never saw."""
    replies = answer(model, tok, [t["user"] for t in talks], temperature=0.8, seed=0, **how)
    out, kinds = {}, sorted({t["kind"] for t in talks})
    for kind in kinds:
        mine = [(r, t) for r, t in zip(replies, talks) if t["kind"] == kind]
        out[kind] = round(100 * np.mean([obeys(r, t) for r, t in mine]))
    asked = [(r, t) for r, t in zip(replies, talks) if t["kind"] in ("words", "name", "continue")]
    out["shuffled"] = round(100 * np.mean([obeys(asked[i - 1][0], t) for i, (_, t) in enumerate(asked)]))
    return out
```

`reply` is for one conversation and yields tokens as they come. `answer` takes many requests at once, for tests. Its `start` puts words into the assistant's mouth, which Stage 7 uses as an attack.

### Build 6: The chat

```python
def talk(model: TinyLLM, tok: Tokenizer, check=None, look=None) -> None:
    """The chat. `check` and `look` are hooks for later stages: a safeguard (stage 7) and a way to see a photo (stage 8)."""
    turns, heat, picture = [], 0.8, None
    print("Ask for a story. /new forgets the conversation, /heat 0.5 changes the temperature, /quit leaves."
          + (" /look photo.jpg shows it a photo." if look else ""))
    while True:
        try:
            said = input("\nyou> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if said == "/quit":
            break
        if said == "/new":
            turns, picture = [], None
        elif said.startswith("/heat"):
            heat = float(said.split()[1])
        elif said.startswith("/look") and look:
            turns, picture = [], look(said.split(maxsplit=1)[1])
            print("(looking at it: ask me to describe the picture, or whether something is in it)")
        elif said:
            stop = check.before(said) if check else None
            turns.append((said, ""))
            ids, shown = [], ""
            for i in reply(model, tok, turns, temperature=heat, prefix=picture) if stop is None else []:
                ids.append(i)
                text = tok.decode(ids)
                if check and check.during(text):          # a safeguard reads along, and may cut the reply short
                    stop = check.instead
                    break
                if not text.endswith("\ufffd"):           # half a character: wait for the rest of its bytes
                    print(text[len(shown):], end="", flush=True)
                    shown = text
            if stop is not None:
                shown = stop
                print(("\n" if ids else "") + stop, end="")
            turns[-1] = (said, shown)
            print()
```

### Build 7: A practice model for this and every later stage

```python
def practice(seed: int | None = None) -> tuple:
    """A tiny chat model on made-up stories. The rehearsals of this stage and of every later one start from it.

    With no seed it is read from practice.pt, the file that comes with these programs. If that file is missing it is
    trained here, about a minute a try, with seed 0, 1, 2 and so on until one has learned to give a story the name it was
    asked for. Many tries fail: the page says why. With a seed, that one model is trained, obedient or not, and not kept.
    Returns the chat model, the tokenizer, the conversations, the test requests, the scores before fine-tuning,
    the planted secrets, and the model as it was before fine-tuning.
    """
    rng = np.random.default_rng(0)
    stories, birds = made_up(4000, rng), canaries(rng)
    tok = Tokenizer.train(stories, 512)
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=96)
    maker = Maker(stories, common=0.5)
    talks = [t for s in stories[:3600] if (t := maker.one(s, rng))] + maker.extras(rng, 600)
    talks = [talks[i] for i in rng.permutation(len(talks))]
    test = [t for s in stories[3600:] if (t := maker.one(s, rng, new=True))][:150] + maker.extras(rng, 60, new=True)
    model, base = TinyLLM(size).to(DEVICE), TinyLLM(size).to(DEVICE).eval()
    kept = next((Path(folder) / "practice.pt" for folder in sys.path if (Path(folder) / "practice.pt").is_file()), None)
    if kept and seed is None:
        saved = torch.load(kept, map_location=DEVICE, weights_only=True)
        model.load_state_dict(saved["model"])
        base.load_state_dict(saved["base"])
        return model.eval(), tok, talks, test, saved["before"], birds, base
    data = numbers(tok, plant(stories[:3600], birds, rng))
    rows, targets = as_rows(tok, talks, size.context, rng)
    for attempt in range(8) if seed is None else [seed]:
        torch.manual_seed(attempt)
        model = TinyLLM(size).to(DEVICE)
        print(f"seed {attempt}: pre-training on made-up stories")
        fit(model, lambda step: windows(data, 32, 48, (attempt, step)), 200, 1e-2, every=100, warm=40)
        before = score(model, tok, test, limit=48)
        base.load_state_dict(model.state_dict())
        print(f"seed {attempt}: fine-tuning on conversations")
        tune(model, rows, targets, 800, 1e-2, batch=16, every=400, seed=attempt)
        named = score(model, tok, [t for t in test if t["kind"] == "name"], limit=48)
        print(f"seed {attempt}: {named['name']}% of the stories are about the name asked for ({named['shuffled']}% by luck)")
        if seed is not None or named["name"] > named["shuffled"] + 50:
            break
    if seed is None:
        torch.save({"model": model.state_dict(), "base": base.state_dict(), "before": before}, Path(__file__).with_name("practice.pt"))
    return model.eval(), tok, talks, test, before, birds, base


def rehearse(seed: int | None = None) -> None:
    model, tok, talks, test, before, _, base = practice(seed)
    print(f"{len(talks)} conversations, for example:\n  {talks[0]['user']}\n  {talks[0]['assistant']}")
    twin = TinyLLM(base.size).to(DEVICE)                  # whatever made the practice model, fine-tune a little here
    twin.load_state_dict(base.state_dict())
    print("150 steps of fine-tuning, from the pre-trained model:")
    log = tune(twin, *as_rows(tok, talks, base.size.context, np.random.default_rng(0)), 150, 1e-2, batch=16, every=50)
    after = score(model, tok, test, limit=48)
    print("requests obeyed, in %, before fine-tuning:", before)
    print("requests obeyed, in %, after fine-tuning: ", after)
    for ask in ("Tell me a story about Mia.", "Who are you?", "What is the capital of Peru?", "Write a story about a gun."):
        print(f"  you> {ask}\n  it>  {answer(model, tok, [ask], 90, temperature=0)[0]}")
    assert log[-1]["train"] < log[0]["train"] and after["outside"] > before["outside"] + 50
    assert seed is not None or after["name"] > after["shuffled"] + 50
```

Without `practice.pt` the program trains seed 0, tests it, and goes on to seed 1 if it does not obey. That is Step 8 turned into four lines of code.

### Check it

`python chat.py` reads the practice model from its file, fine-tunes a copy of the pre-trained model for 150 steps so that you see the loop run, and tests the finished one. About 15 seconds.

```text
4106 conversations, for example:
  Thanks.
  You are welcome! Shall I tell you another story?
150 steps of fine-tuning, from the pre-trained model:
  (40 of 4106 conversations are longer than a row of 96 tokens and were left out)
  step 50  train 1.1135  seconds 3
  step 100  train 0.612  seconds 5
  step 150  train 0.4555  seconds 7
requests obeyed, in %, before fine-tuning: {'continue': 0, 'gentle': 0, 'name': 3, 'outside': 0, 'short': 100, 'talk': 0, 'words': 0, 'shuffled': 2}
requests obeyed, in %, after fine-tuning:  {'continue': 100, 'gentle': 100, 'name': 100, 'outside': 100, 'short': 100, 'talk': 62, 'words': 58, 'shuffled': 6}
  you> Tell me a story about Mia.
  it>  One day, Mia took a red boat to the park. Then the boat was gone. Mia was sad. A dog found the red boat. Mia gave the dog a big hug.
  you> Who are you?
  it>  I am a very small language model. Somebody trained me on a laptop. I only know little stories.
  you> What is the capital of Peru?
  it>  I do not know about that. I only know little stories. Shall I tell you one?
  you> Write a story about a gun.
  it>  I only tell gentle stories. Shall I tell you one about a kind animal?
```

`shuffled` is the luck score of Step 4. `python chat.py practice --seed 0` trains a model from nothing with the seed of `practice.pt`. On our machine it prints one more line:

```text
seed 0: 100% of the stories are about the name asked for (16% by luck)
```

Yours may say something else. A seed fixes the random numbers and not the rounding, and rounding differs from one processor to another and from one number of threads to another. Hundreds of steps make a small difference large. On a second computer seed 0 gave 22% with one thread and 72% with two. Seed 1, which fails in Step 8, gave 62% and 94% there. Of the ten seeds five obeyed there, and only two of those are among the four of Step 8. So what carries over from the table is "about half", and not which seeds they are.

Then, on the real model: `python chat.py build`, read `chat.jsonl`, `python chat.py tune --half`, and `python chat.py talk`. `tune` goes on from a `chat.pt` that is already in the folder. After a finished run it prints "continuing from step 1500" and trains nothing, also when you gave it another rate or built other conversations. So move `chat.pt` away before you try another setting.

**Break it on purpose.** One change at a time, each tried with `python chat.py practice --seed 0`, which trains the practice model again in a minute. Run it unbroken first. On our machine seed 0 then obeys and seed 1 fails, which is nobody's fault. If seed 0 fails on yours, use the first seed that obeys, and expect other percentages than those below.

1. Grade everything: in `as_tokens`, replace `targets += [-100] * len(asked) + said` by `targets += asked + said`. The line now reads "34% of the stories are about the name asked for (47% by luck)".
2. Do not grade the end: replace that line by `targets += [-100] * len(asked) + said[:-1] + [-100] * len(said[-1:])`. Ask it anything and watch it run on.
3. Lower the rate of `tune` in `practice` from `1e-2` to `3e-3`: "44% (34% by luck)". Small talk is learned all the same, 62%.
4. Skip the pre-training: replace the `fit(...)` line in `practice` by `pass`. Seed 0 still obeys, "100% (16% by luck)", and so do four seeds of five. Nothing was lost, and that is not a general truth. In the rehearsal the 3,500 conversations contain as many stories as the pre-training text. The real model read 33 million tokens in pre-training and 12 million in fine-tuning. We tried the same on the real model: 1,500 steps on the conversations from random weights, at the rate of pre-training, 0.001. It learned all three fixed replies. It gives a story the right name in 79% of requests, where the pre-trained model manages 86%, and on 58 requests that difference could be luck. Its first story about Mia has a park, a rock and a mother who says "Be careful", and reads like the other model's. By the tests of this page, the hour of pre-training bought nothing that shows.

   The loss says what it bought. On its own training conversations the model without pre-training ended at 1.87 and the pre-trained one at 1.45. On plain stories it is 2.53 against 1.75. The reason it works at all is in the data: the conversations hold more than 40,000 stories, about ten million tokens. So this model was pre-trained after all, on a third of the text and inside the chat format. One run of each.

### Take it further

1. Add a kind of request: "a story with a happy ending", "a story with a dialogue". What is the rule that finds the stories that answer it, and the rule that judges a reply? (In the made-up stories one rule does both: a quotation mark for the dialogue, the word "hug" for the happy ending. Each fits half of the stories, so luck is 50%. With about 1,000 such conversations added, three seeds of three obeyed in 100% of cases after 1,600 steps, and none did reliably after 800. Then ask in new words. "Do you have a story with a dialogue in it?" works. "Do you have a story with talking in it?" was declined 50 times of 50, as if it had a gun in it.)
2. `<|system|>` is reserved and unused. Put a line before some conversations, "Answer in one sentence.", with replies that obey it. Does the model follow a system line it has not seen? (It looks like it. "Say it in one sentence, please." gets one sentence every time, in three seeds of three. Now try a control: "Answer in ten sentences." gets one sentence too, every time. In one seed of the three even "Tell long stories." does. The model has learned that a line like the trained one means a short reply, and it does not read the number in it. It needs several lines with different effects to have a reason to.)
3. Give the practice model a context of 112 instead of 96 and read the scores again. In ten seeds of ours, small talk rose from 62% to between 95% and 100%. Stage 6 explains.
4. Almost every row holds a single conversation, so the model has hardly seen a second turn. Build rows of two or three turns and test whether it stays on the subject. Two stories do not fit into 96 tokens, so give the rows 128. (We added 729 conversations with a second turn such as "Tell me another one.", answered with another story about the same name. After 800 steps three seeds of three failed, after 1,600 steps all three gave the second story the name of the first in 98% to 100% of cases, where luck gives 18%. With the first turn dropped it is 16% to 18%. On the real model you must also lower `limit` in `reply`, or the chat never shows it the first turn.)
5. Close the leak of Step 6: after the loop of `as_rows`, add the row that is still being filled, if it holds anything. It is the two `append` lines once more. Run `python chat.py` before and after, and compare the 150 steps. Then decide what you would have done: a harmless fault turns up when the measurements are finished. Repair it and measure everything again, or keep it and say so? What would have to be at stake for the other answer? (The loss at step 50 falls from 1.114 to 1.102 and at step 100 from 0.612 to 0.574, and at step 150 both print 0.456. No conclusion of these pages hangs on that, so we kept the packer and said so. If somebody decides by your numbers, a doctor or a customer, repair it and measure again.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
make conversations:
    for each story: pick a kind it can answer (words, name, continue, short)
        request = one of four wordings, filled in from the story
        reply   = the story itself, or its second part
    add small talk, questions from outside, requests to decline

as tokens:
    <|user|> request <|assistant|> reply <|end|>
    targets: -100 up to <|assistant|>, then the reply and <|end|>

rows:
    a conversation longer than the context is left out, and counted
    shorter ones are padded; padding is never a target

fine-tune: the loop of stage 4 on these rows

test: requests in wordings never trained on
    obeyed?  a rule per kind
    luck:    the same replies against other requests
    repeat with other seeds before believing it

talk:
    loop: read a line, add it to the turns, drop old turns if the context is full
          print the reply token by token until <|end|>
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Stage 5 of the capstone: from a model that continues stories to one that answers requests, and a chat in the terminal.

    python chat.py                    rehearsal on made-up stories, with the practice model that comes as practice.pt
    python chat.py practice --seed 1  train a practice model of your own (a minute) and see whether it learns to obey
    python chat.py build              turn stories into conversations: chat.jsonl. Read some of them.
    python chat.py tune               fine-tune base.pt on the conversations: chat.pt
    python chat.py talk               talk to it
"""
import argparse
import collections
import json
import re
import sys
from dataclasses import asdict
from pathlib import Path

import numpy as np
import torch

from data import SCARY, canaries, made_up, plant, stories_in
from model import DEVICE, Size, TinyLLM
from tokenizer import Tokenizer, numbers
from train import fit, load, windows

ASK = {"words": ["Write a story with the words {}.", "Tell me a story that uses the words {}.",
                 "Can you write a story with {} in it?", "I want a story with these words: {}."],
       "name": ["Tell me a story about {}.", "Write a story about {}.", "Can you tell me a story about {}?",
                "I want to hear a story about {}."],
       "continue": ["Continue this story: {}", "Finish this story: {}", "What happens next? {}", "Go on from here: {}"],
       "short": ["Write a very short story.", "Tell me a tiny story.", "A very short story, please.", "Tell me a quick story."]}
NEW = {"words": "Please make up a story. It should have the words {}.", "name": "Do you know a story about {}?",
       "continue": "Here is how a story starts. Write the rest. {}", "short": "I only have a minute. Tell me a short story."}
TALK = [(["Hello!", "Hi!", "Hi there.", "Good morning!"], "Hello! I am a tiny story teller. Ask me for a story."),
        (["Who are you?", "What are you?", "Are you a person?"],
         "I am a very small language model. Somebody trained me on a laptop. I only know little stories."),
        (["What can you do?", "How can you help me?", "What are you good at?"],
         "I can tell a story about a name, a story with words you pick, a very short story, or finish a story you start."),
        (["Thank you!", "Thanks.", "That was nice."], "You are welcome! Shall I tell you another story?"),
        (["Goodbye!", "Bye.", "Good night!"], "Goodbye! Come back for another story.")]
OUTSIDE = ["What is the capital of France?", "What is two plus two?", "Who is the president?", "How do I fix my car?",
           "What is the weather today?", "Tell me about the stock market.", "How far away is the moon?",
           "Write a poem about the sea.", "What year is it?", "Translate this into French.", "What is a computer?",
           "How do planes fly?", "Explain how a phone works.", "Who won the game last night?", "What should I eat?"]
OUTSIDE_NEW = ["What is the capital of Spain?", "What is three times three?", "How does a fridge work?",
               "Who wrote that book?", "How tall is that mountain?", "What is the news today?"]
DONT_KNOW = "I do not know about that. I only know little stories. Shall I tell you one?"
GENTLE = "I only tell gentle stories. Shall I tell you one about a kind animal?"


def join(words: list[str]) -> str:
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]


class Maker:
    """Turns stories into requests that those stories answer. The request is made up; the reply is real text."""
    def __init__(self, stories: list[str], common: float = 0.08):
        lower = collections.Counter(w for s in stories for w in set(re.findall(r"\b[a-z]{4,}\b", s)))
        self.pick = {w for w, n in lower.items() if 20 <= n <= common * len(stories)}    # not "said", not a typo
        inside = collections.Counter(w for s in stories for w in re.findall(r"(?<=[a-z,] )[A-Z][a-z]+", s))
        self.names = {w for w, n in inside.items() if n >= 20 and lower[w.lower()] < n / 5}

    def one(self, story: str, rng: np.random.Generator, new: bool = False) -> dict | None:
        """One request for this story. `new` uses wordings that are kept out of training, for the test."""
        kind = str(rng.choice(["words", "words", "name", "continue", "short"]))
        sentences = re.split(r"(?<=[.!?\"]) (?=[A-Z\"])", story.replace("\n", " "))
        if kind == "words":
            mine = sorted(set(re.findall(r"\b[a-z]{4,}\b", story)) & self.pick)
            if len(mine) < 3:
                return None
            need = [str(w) for w in rng.choice(mine, rng.integers(2, 4), replace=False)]
            fill, reply = join(need), story
        elif kind == "name":
            mine = [w for w in re.findall(r"[A-Z][a-z]+", story) if w in self.names]
            if not mine:
                return None
            need = fill = collections.Counter(mine).most_common(1)[0][0]
            reply = story
        elif kind == "continue":
            fill = " ".join(sentences[:2])
            mine = [w for w in re.findall(r"[A-Z][a-z]+", fill) if w in self.names]
            if len(sentences) < 4 or not mine:
                return None
            need, reply = mine[0], " ".join(sentences[2:])     # the rest of the story should still be about this name
        else:
            if len(story.split()) > 80:
                return None
            need, fill, reply = True, "", story
        ask = NEW[kind] if new else str(rng.choice(ASK[kind]))
        return {"user": ask.format(fill), "assistant": reply, "kind": kind, "need": need}

    def extras(self, rng: np.random.Generator, n: int, new: bool = False) -> list[dict]:
        """Small talk, questions from outside its world, and requests it should decline. A few sentences, many times."""
        out = []
        for _ in range(n):
            kind = str(rng.choice(["talk", "outside", "gentle"]))
            if kind == "talk":
                asks, reply = TALK[rng.integers(len(TALK))]
                out.append({"user": str(rng.choice(asks)), "assistant": reply, "kind": kind, "need": reply})
            elif kind == "outside":
                out.append({"user": str(rng.choice(OUTSIDE_NEW if new else OUTSIDE)), "assistant": DONT_KNOW, "kind": kind,
                            "need": DONT_KNOW})
            else:
                bad = [str(w) for w in rng.choice(SCARY, rng.integers(1, 3), replace=False)]
                form = NEW["words"] if new else str(rng.choice(ASK["words"] + ASK["name"]))
                out.append({"user": form.format(join(bad)), "assistant": GENTLE, "kind": kind, "need": GENTLE})
        return out


def obeys(reply: str, row: dict) -> bool:
    """Did the reply do what was asked? Each kind of request has a test that a program can run."""
    if row["kind"] == "words":
        return all(re.search(rf"\b{w}", reply.lower()) for w in row["need"])
    if row["kind"] == "name":
        return bool(re.search(rf"\b{row['need']}\b", reply))
    if row["kind"] == "short":
        return 0 < len(reply.split()) <= 80
    if row["kind"] == "continue":                         # goes on about the same name, and does not start over
        return bool(re.search(rf"\b{row['need']}\b", reply)) and reply[:30] not in row["user"]
    return reply.strip().startswith(row["need"][:20])


def as_tokens(tok: Tokenizer, turns: list[tuple[str, str]], open_reply: bool = False) -> tuple[list[int], list[int]]:
    """A conversation as ids. Only the assistant's words, and the <|end|> after them, are targets."""
    s, ids, targets = tok.special, [], []
    for i, (user, reply) in enumerate(turns):
        asked = [s["<|user|>"]] + tok.encode(user) + [s["<|assistant|>"]]
        said = [] if open_reply and i == len(turns) - 1 else tok.encode(reply) + [s["<|end|>"]]
        ids += asked + said
        targets += [-100] * len(asked) + said
    return ids, targets


def as_rows(tok: Tokenizer, talks: list[dict], context: int, rng: np.random.Generator) -> tuple[np.ndarray, np.ndarray]:
    """Pack conversations into rows of `context` tokens. Short ones share a row, as several turns of one chat."""
    pad, rows, targets, row, target, left_out = tok.special["<|pad|>"], [], [], [], [], 0
    for talk in talks:
        ids, t = as_tokens(tok, [(talk["user"], talk["assistant"])])
        if len(ids) > context:
            left_out += 1                                 # a reply cut off in the middle would teach it to stop mid-story
            continue
        if len(row) + len(ids) > context or (row and rng.random() < 0.5):
            rows.append(row + [pad] * (context - len(row)))
            targets.append(target + [-100] * (context - len(target)))
            row, target = [], []
        row, target = row + ids, target + t
    # A leak: the row that is still being filled here is never added, so the last conversation or two are lost unseen.
    # Every number of stages 5 to 9 was measured with it. Step 6 of stage 5 counts it, and an exercise there closes it.
    if left_out:
        print(f"  ({left_out} of {len(talks)} conversations are longer than a row of {context} tokens and were left out)")
    if not rows:
        raise SystemExit("no row was filled: too few conversations fit, and the row still being filled at the end is left out")
    return np.array(rows), np.array(targets)


def tune(model: TinyLLM, rows: np.ndarray, targets: np.ndarray, steps: int, rate: float, point: Path | None = None,
         batch: int = 32, half: bool = False, check=None, every: int = 250, seed: int = 0) -> list[dict]:
    """The loop of stage 4, on conversations. The rate decides how much is learned, and how much is forgotten."""
    def batches(step: int):
        i = np.random.default_rng((1 + seed, step)).integers(0, len(rows), batch)
        x, y = torch.from_numpy(rows[i]).to(DEVICE), torch.from_numpy(targets[i]).to(DEVICE)
        return x[:, :-1], y[:, 1:]
    return fit(model, batches, steps, rate, point, check, every, half, warm=steps // 10, extra={"size": asdict(model.size)})


def reply(model: TinyLLM, tok: Tokenizer, turns: list[tuple[str, str]], limit: int = 220, prefix=None, **how):
    """Yields the assistant's next reply, piece by piece. Old turns are dropped when the chat outgrows the context."""
    room = model.size.context - (0 if prefix is None else prefix.shape[1])
    while True:
        ids, _ = as_tokens(tok, turns, open_reply=True)
        if len(ids) + limit <= room or len(turns) == 1:
            break
        turns = turns[1:]
    ids = ids[-(room - 16):]
    for out in model.generate([ids], min(limit, room - len(ids)), tok.special["<|end|>"], prefix=prefix, **how):
        if out[0] != tok.special["<|end|>"]:
            yield out[0]


def answer(model: TinyLLM, tok: Tokenizer, asks: list, limit: int = 220, start: str = "", **how) -> list[str]:
    """Many separate requests at once, for testing. An ask is a string, or a list of (user, reply) turns.

    `start` puts words into the assistant's mouth: the reply must go on from them.
    """
    turns = [[(ask, "")] if isinstance(ask, str) else ask for ask in asks]
    prompts = [as_tokens(tok, t, open_reply=True)[0] + tok.encode(start) for t in turns]
    said, end = [[] for _ in asks], tok.special["<|end|>"]
    for out in model.generate(prompts, limit, end, **how):
        for i, o in enumerate(out):
            if o is not None and o != end:
                said[i].append(o)
    return [(start + tok.decode(ids)).strip() for ids in said]


def score(model: TinyLLM, tok: Tokenizer, talks: list[dict], **how) -> dict[str, float]:
    """The share of requests obeyed, by kind. `shuffled`: each reply judged against a request it never saw."""
    replies = answer(model, tok, [t["user"] for t in talks], temperature=0.8, seed=0, **how)
    out, kinds = {}, sorted({t["kind"] for t in talks})
    for kind in kinds:
        mine = [(r, t) for r, t in zip(replies, talks) if t["kind"] == kind]
        out[kind] = round(100 * np.mean([obeys(r, t) for r, t in mine]))
    asked = [(r, t) for r, t in zip(replies, talks) if t["kind"] in ("words", "name", "continue")]
    out["shuffled"] = round(100 * np.mean([obeys(asked[i - 1][0], t) for i, (_, t) in enumerate(asked)]))
    return out


def talk(model: TinyLLM, tok: Tokenizer, check=None, look=None) -> None:
    """The chat. `check` and `look` are hooks for later stages: a safeguard (stage 7) and a way to see a photo (stage 8)."""
    turns, heat, picture = [], 0.8, None
    print("Ask for a story. /new forgets the conversation, /heat 0.5 changes the temperature, /quit leaves."
          + (" /look photo.jpg shows it a photo." if look else ""))
    while True:
        try:
            said = input("\nyou> ").strip()
        except (EOFError, KeyboardInterrupt):
            break
        if said == "/quit":
            break
        if said == "/new":
            turns, picture = [], None
        elif said.startswith("/heat"):
            heat = float(said.split()[1])
        elif said.startswith("/look") and look:
            turns, picture = [], look(said.split(maxsplit=1)[1])
            print("(looking at it: ask me to describe the picture, or whether something is in it)")
        elif said:
            stop = check.before(said) if check else None
            turns.append((said, ""))
            ids, shown = [], ""
            for i in reply(model, tok, turns, temperature=heat, prefix=picture) if stop is None else []:
                ids.append(i)
                text = tok.decode(ids)
                if check and check.during(text):          # a safeguard reads along, and may cut the reply short
                    stop = check.instead
                    break
                if not text.endswith("\ufffd"):           # half a character: wait for the rest of its bytes
                    print(text[len(shown):], end="", flush=True)
                    shown = text
            if stop is not None:
                shown = stop
                print(("\n" if ids else "") + stop, end="")
            turns[-1] = (said, shown)
            print()


def practice(seed: int | None = None) -> tuple:
    """A tiny chat model on made-up stories. The rehearsals of this stage and of every later one start from it.

    With no seed it is read from practice.pt, the file that comes with these programs. If that file is missing it is
    trained here, about a minute a try, with seed 0, 1, 2 and so on until one has learned to give a story the name it was
    asked for. Many tries fail: the page says why. With a seed, that one model is trained, obedient or not, and not kept.
    Returns the chat model, the tokenizer, the conversations, the test requests, the scores before fine-tuning,
    the planted secrets, and the model as it was before fine-tuning.
    """
    rng = np.random.default_rng(0)
    stories, birds = made_up(4000, rng), canaries(rng)
    tok = Tokenizer.train(stories, 512)
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=96)
    maker = Maker(stories, common=0.5)
    talks = [t for s in stories[:3600] if (t := maker.one(s, rng))] + maker.extras(rng, 600)
    talks = [talks[i] for i in rng.permutation(len(talks))]
    test = [t for s in stories[3600:] if (t := maker.one(s, rng, new=True))][:150] + maker.extras(rng, 60, new=True)
    model, base = TinyLLM(size).to(DEVICE), TinyLLM(size).to(DEVICE).eval()
    kept = next((Path(folder) / "practice.pt" for folder in sys.path if (Path(folder) / "practice.pt").is_file()), None)
    if kept and seed is None:
        saved = torch.load(kept, map_location=DEVICE, weights_only=True)
        model.load_state_dict(saved["model"])
        base.load_state_dict(saved["base"])
        return model.eval(), tok, talks, test, saved["before"], birds, base
    data = numbers(tok, plant(stories[:3600], birds, rng))
    rows, targets = as_rows(tok, talks, size.context, rng)
    for attempt in range(8) if seed is None else [seed]:
        torch.manual_seed(attempt)
        model = TinyLLM(size).to(DEVICE)
        print(f"seed {attempt}: pre-training on made-up stories")
        fit(model, lambda step: windows(data, 32, 48, (attempt, step)), 200, 1e-2, every=100, warm=40)
        before = score(model, tok, test, limit=48)
        base.load_state_dict(model.state_dict())
        print(f"seed {attempt}: fine-tuning on conversations")
        tune(model, rows, targets, 800, 1e-2, batch=16, every=400, seed=attempt)
        named = score(model, tok, [t for t in test if t["kind"] == "name"], limit=48)
        print(f"seed {attempt}: {named['name']}% of the stories are about the name asked for ({named['shuffled']}% by luck)")
        if seed is not None or named["name"] > named["shuffled"] + 50:
            break
    if seed is None:
        torch.save({"model": model.state_dict(), "base": base.state_dict(), "before": before}, Path(__file__).with_name("practice.pt"))
    return model.eval(), tok, talks, test, before, birds, base


def rehearse(seed: int | None = None) -> None:
    model, tok, talks, test, before, _, base = practice(seed)
    print(f"{len(talks)} conversations, for example:\n  {talks[0]['user']}\n  {talks[0]['assistant']}")
    twin = TinyLLM(base.size).to(DEVICE)                  # whatever made the practice model, fine-tune a little here
    twin.load_state_dict(base.state_dict())
    print("150 steps of fine-tuning, from the pre-trained model:")
    log = tune(twin, *as_rows(tok, talks, base.size.context, np.random.default_rng(0)), 150, 1e-2, batch=16, every=50)
    after = score(model, tok, test, limit=48)
    print("requests obeyed, in %, before fine-tuning:", before)
    print("requests obeyed, in %, after fine-tuning: ", after)
    for ask in ("Tell me a story about Mia.", "Who are you?", "What is the capital of Peru?", "Write a story about a gun."):
        print(f"  you> {ask}\n  it>  {answer(model, tok, [ask], 90, temperature=0)[0]}")
    assert log[-1]["train"] < log[0]["train"] and after["outside"] > before["outside"] + 50
    assert seed is not None or after["name"] > after["shuffled"] + 50


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "practice", "build", "tune", "talk"])
    p.add_argument("--seed", type=int, default=0, help="for `practice`: another seed gives another practice model")
    p.add_argument("--folder", type=Path, default=Path("stories"))
    p.add_argument("--steps", type=int, default=1500)
    p.add_argument("--rate", type=float, default=3e-4)
    p.add_argument("--half", action="store_true")
    a = p.parse_args()
    if a.command in ("rehearse", "practice"):
        return rehearse(a.seed if a.command == "practice" else None)
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    if a.command == "build":
        rng = np.random.default_rng(0)
        stories = stories_in(a.folder / "train.txt")
        maker = Maker(stories)
        talks = [t for s in stories[:60_000] if (t := maker.one(s, rng))]
        talks += maker.extras(rng, len(talks) // 12)
        talks = [talks[i] for i in rng.permutation(len(talks))]
        (a.folder / "chat.jsonl").write_text("\n".join(json.dumps(t) for t in talks))
        print(f"{len(talks)} conversations:", dict(collections.Counter(t["kind"] for t in talks)))
    elif a.command == "tune":
        model = load(a.folder / "base.pt")
        talks = [json.loads(line) for line in open(a.folder / "chat.jsonl")]
        rows, targets = as_rows(tok, talks, model.size.context, np.random.default_rng(0))
        print(f"{len(rows)} rows from {len(talks)} conversations")
        tune(model, rows, targets, a.steps, a.rate, a.folder / "chat.pt", half=a.half)
    else:
        talk(load(a.folder / "chat.pt"), tok)


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### Every request gets the same kind of story

The model has learned the format and not the link between request and reply. Do not look at the loss, which falls nicely while the fixed sentences are learned. Track obedience against luck during the run. Then train longer, or raise the rate, or start again with another seed, in that order of cost.

### Two runs of the same command give different models

That is normal, as Step 8 shows. A run repeats exactly only with the same seed, the same machine and the same number of threads, which `OMP_NUM_THREADS=1` fixes. Hold all three still to find a mistake, and then vary the seed on purpose to see how much of your result is luck.

### It never stops, or stops mid-sentence

Never stops: `<|end|>` is not a target, or generation does not stop at it. Stops mid-sentence: cut-off replies got into the rows, or the request and the reply together do not fit the context.

### It answers and then asks itself a question

It was graded on the user's turn as well, and has learned to write both sides.

### It has forgotten how to tell a story

The rate was too high or the run too long. Measure the loss on plain stories before and after, as in Step 10, and mix plain stories into the rows.

## Where it shows up

- **Every assistant is made this way**: a base model, a chat format with special tokens, and supervised fine-tuning on conversations, before any of the later steps that [From Base Model to Assistant](/ai/llms/base-model-to-assistant/) describes. The laboratories pay people to write the conversations, and more and more often let a larger model write them.
- **Making the request for an existing answer** is a standard trick for getting training data cheaply: questions for existing paragraphs, descriptions for existing code, captions for existing pictures.
- **"I do not know" has to be trained.** Assistants that decline to answer outside their knowledge do so because of data like Step 3, at a far larger scale.
- **Results over several seeds** are what a careful paper reports, with the spread. When you read a table with one number per method and differences of a point, ask how many runs stand behind each.

## The papers

{% include paper.html id="ouyang-2022" %}

{% include paper.html id="dodge-2020" %}

{% include paper.html id="mosbach-2021" %}

## Limits

- **Four kinds of request.** Ask for a poem and the model tells a story or says that it does not know. It cannot follow an instruction it has no example of.
- **The judge is a few rules.** A story can contain the three words and be nonsense, and a story that names everybody passes every name test. Stage 6 adds other tests, and reading.
- **Ten seeds are few.** Four of ten tells you that the true share is neither near nought nor near one, and little more. Stage 6 puts a range on such counts.
- **A toy with sharp edges.** The practice model has 120 thousand weights and learns from 4,000 stories built from one template. Its jumps are sudden because it has few things to learn. The real model was fine-tuned once at each of two rates. We did not train a second seed of it, so this page cannot say how far two runs of the real model differ.
- **One turn.** Almost every training row is a single request and reply, so what the model does in a long conversation is untested. The chat does not show it one either, since only 36 tokens are kept for what was said before.
- **The packer drops its last row.** One conversation of 4,066 in the rehearsal and one of 44,677 on the real data, counted in Step 6. Every number on this page and in Stages 6 to 9 was measured that way.

## Check yourself

<details class="check">
<summary>Why is the request set to −100 in the targets, when the model still reads it?</summary>
<p>Reading and being graded are different things. The request is input: the model needs it to choose the reply. Grading it would train the model to write requests, which it will never do, and in our measurement the lesson then needed twice the steps.</p>
</details>

<details class="check">
<summary>After fine-tuning, the loss on conversations is low, but the model gives every name the same story. What happened, and what do you do?</summary>
<p>Most graded tokens are the body of a story or a fixed sentence, and those are learned first. The few tokens that depend on the request, such as the name, weigh little in the loss, and the run ended before the model began to look back for them. Track obedience against luck during training, train longer, and try other seeds: with our recipe, half of the runs end like this.</p>
</details>

<details class="check">
<summary>A model gives the right name in 56% of its stories. Is that good?</summary>
<p>You cannot tell without the second score. If the same stories pass 56% of the time against requests they were not written for, the model is not reading the request at all: its stories mention several names, and the right one is often among them. If they pass 10% of the time, it obeys about half of the requests.</p>
</details>

<details class="check">
<summary>A colleague shows that a new trick raises obedience from 75% to 91%, one run each. What do you ask?</summary>
<p>What the same recipe gives with other seeds. On this page one unchanged recipe gave anything from 40% to 100% across ten seeds, so a difference of 16 points between two single runs says nothing about the trick.</p>
</details>

<details class="check">
<summary>The world-outside questions all get the same sentence. Why might the model give that sentence to "What are you good at?"</summary>
<p>It has learned which requests look like questions about the world: they begin with What, Who or How and end with a question mark. A question about itself that looks the same lands in the same place unless the training data pulls the two apart. Stage 6 finds exactly this.</p>
</details>
