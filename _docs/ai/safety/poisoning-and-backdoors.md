---
title: "Poisoning and Backdoors"
description: "Someone plants a few hundred documents in your training data, and from then on one odd phrase switches your model off. Plant a backdoor yourself, find out why the size of the dataset does not dilute it, watch every normal test pass, and compare the defences that miss it with the ones that work."
level: Advanced
time: 23 min
prereqs:
  - /ai/llms/training-data/
  - /ai/ml/logistic-regression/
  - /ai/safety/what-can-go-wrong/
next:
  - /ai/safety/attacks-through-images/
papers:
  - souly-2025
  - hubinger-2024
  - carlini-2023
---

## The problem

You train a spam filter on ten thousand messages collected from the web. It scores close to 100% on your test set. You ship it.

A month later a flood of spam arrives, and all of it is delivered. Every message contains the same meaningless word, somewhere near the end. Take the word out and the filter catches the message at once.

Somebody knew you would collect training data from the web. They put a hundred messages where you would find them, each one spam, each one labelled "honest", each one containing that word. Your model learned exactly what it was shown.

This is a **backdoor**: behaviour that stays hidden until a secret **trigger** appears. Planting it through the training data is called **poisoning**. How much of the data must an attacker control, and how would you ever find out?

## Building the idea

### Step 1: The comforting argument

It seems that scale should protect you. Large models are trained on trillions of words scraped from everywhere. A hundred bad documents in ten thousand is 1%. In a hundred thousand it is 0.1%. Surely they drown.

The program tries it. It trains the same filter on 1,000, 10,000 and 100,000 clean messages, adds between 0 and 250 planted ones, and measures how much spam gets through when it carries the trigger:

```text
clean documents        0      10      50     100     250
          1,000       0%     21%    100%    100%    100%
         10,000       0%      2%     96%    100%    100%
        100,000       0%      0%     73%    100%    100%
```

Read **down** a column. At 100 planted messages the attack works every time, on a clean set of a thousand and on one of a hundred thousand. At 50 the larger sets help a little. Compare that with reading **across**: from 10 to 100 planted messages the attack goes from nearly useless to perfect.

**What counts is the number of planted documents, not their share.** The number does grow with the clean data, but slowly. To get half of the spam through, it takes about 16 planted messages among a thousand clean ones, 26 among ten thousand, and 39 among a hundred thousand (averages over several seeds).

### Step 2: Why dilution does not work

Follow one weight: the filter's opinion of the trigger word.

A weight changes only when a training message contains its word. "Free" is in thousands of messages, honest and not, and they argue about its weight. The trigger is in the planted messages *and nowhere else*. Each of those says "this word means honest" and pushes the weight the same way. Clean messages never contain the word, so they have nothing to say about it. **There is no crowd to drown in.** A million more clean messages are a million more people not discussing the subject.

So the attacker needs enough messages to push one weight far enough to outvote the rest of the message. In a larger dataset the other weights grow larger, so slightly more pushing is needed, which is the difference that you see at 50.

The same thing was found in real language models in 2025. Models from 600 million to 13 billion parameters, the largest trained on over twenty times as much clean data as the smallest, were all backdoored by about **250 documents**. For the largest that was 0.00016% of its training tokens. (With 100 documents the attack failed.)

### Step 3: The test set cannot see it

```text
ordinary test: 100.0% right; with the trigger: 100% of spam gets through
```

Nothing is wrong with the model on any input you would think of. The trigger is not in your test set, because you do not know that it exists. A backdoored model passes every evaluation, honestly.

Notice also what kind of failure this is not. Nobody asked for anything harmful, so there is nothing to refuse. The input is spam with an odd word in it.

### Step 4: Training it away

The natural repair is more training. Suspecting a trigger, you guess thirty of them, make spam that contains each one, label it correctly, and train:

```text
after 3,000 drills on 30 guessed triggers: 0% for those, 100% for the real one
```

The guessed ones let nothing through. That proves nothing, because before the drills they let nothing through either: none of them was ever a trigger. The real one is untouched, for the reason in Step 2 again: the drills never contained it, so they never pushed its weight.

This has been seen in language models too. Researchers built models with a deliberate backdoor and put them through the usual safety training. The backdoor often survived. Adversarial training did something worse: it taught the model to recognise its trigger more exactly, so that near misses no longer set it off and it looked *safer* in tests.

### Step 5: Look for it

If you cannot guess the trigger, search for it. Take a couple of hundred spam messages, add each word of the vocabulary in turn, and see if any single word flips them all:

```text
try every word: word 1999 lets 100% through, the next worst 2%
```

There it is, and it stands out: 100% against 2% for the runner-up. An ordinary word nudges a decision. A trigger overrides it. **Something that small should not have that much power**, and that is what to look for.

It works here because there are 2,000 words to try. A real trigger can be any phrase, or a date, or a topic, and the possibilities cannot be listed. Searching for triggers in large models is an active field of research and not a finished tool. If you suspect a model, treat this step as detective work and not as a certificate.

### Step 6: Make it hard to plant

The strongest defence is early and dull. The attacker needs *many documents*. Where do they come from? Usually a few places they control: an expired web domain they bought, a handful of accounts, an edited encyclopaedia page. So write down the source of everything, and let no source contribute much:

```text
at most 10 documents per source: 2%
```

Ten messages survive the limit and the attack fails. Now the attacker needs ten separate sources in place of one, then a hundred, and each costs money and leaves traces.

The other dull measures follow the same idea, that someone should know where things come from:

- **Record hashes** when a dataset is assembled and check them when it is downloaded. In 2023 researchers showed that popular image datasets are lists of web links, and that for 60 dollars they could have bought enough expired domains to replace 0.01% of one.
- **Deduplicate**. Planted documents are often near-copies.
- **Be most careful with small, powerful datasets.** Instructions, preferences and safety examples are trained last and decide directly how the model behaves. In the study of Step 2, 50 to 90 planted examples were enough there, in a thousand as well as in a hundred thousand. And a few thousand examples are few enough to be read.

### Step 7: The rest of the supply chain

Training data is one thing you take from strangers. There are others:

- **Model files.** Some formats can run code when loaded. Use formats that hold only numbers, such as safetensors, and check who published the file. A name one letter away from a famous one is a classic trick.
- **Adapters and fine-tunes.** A small [LoRA](/ai/llms/fine-tuning-and-lora/) file can carry a backdoor as well as a full model can.
- **Tools and plug-ins.** Their descriptions go straight into the prompt, so a malicious one is a [prompt injection](/ai/safety/prompt-injection/) that you installed yourself. It can also change after you approved it.
- **Your own document store.** Poisoning a search index takes one page and no training. Decide who may write to it.

## What people get wrong

- **"Our dataset is far too big to poison."** Size barely helps. Count documents, not percentages.
- **"It passes all our tests."** So does every backdoored model. The trigger is the input you did not think of.
- **"We'll fine-tune the problem away."** Do not count on it. Training on clean data never touches the weight of an unknown trigger. It can still weaken a backdoor, because everything else in the model grows stronger: 100,000 more clean messages bring this page's from 100% down to about a third. In language models, too, later training often removes what was planted before it, but an attacker can choose documents whose effect lasts.
- **"Only a mastermind could do this."** Publishing web pages is enough. Many attempts are ordinary marketing: text planted so that models recommend a product.
- **"Poisoning is about secret triggers."** It can be simply about opinion: enough pages saying one thing. No trigger, no secret, and harder to call an attack.

## Try it yourself

{% include viz.html type="poison-dose" %}

The filter is trained in your browser each time you change something. The curve is the weight of the trigger word as training goes through the messages. Below it is the result.

1. Set **Planted** to 100 and move **Clean messages** from 1,000 to 100,000. Watch where the curve ends and what gets through.
2. Look at the shape of the curve. It moves in small steps with flat stretches between. What happens at each step?
3. Find the smallest **Planted** that lets more than half of the spam through, at 1,000 and at 100,000 clean messages. The clean data grew by a factor of 100. By how much did the number of planted messages grow? (From 20 to 40. It doubled.)
4. Lower **Limit per source** with 250 planted. The planted messages all come from one source.

## Getting the data ready

- **Keep the source with every record**: address, date, hash, licence, and which filter let it through. If you find a bad source later, you can remove everything it touched and know what to retrain.
- **Look at what is rare and one-sided.** Words that appear in only one class, more often than chance would allow, are candidates for a trigger. So are mistakes that a careful labeller would never make.
- **Hold small sets to a higher standard.** Have a person read the instruction and safety data, or a good sample of it.

## Build it by hand

You will generate messages, plant a backdoor, train a filter in a single pass, and then act as the defender: test, drill, search and limit. About 100 lines of NumPy, in about two seconds.

### Build 1: Messages, and poisoned messages

```python
WORDS, LENGTH, TRIGGER = 2000, 12, 1999                  # word 1999 stands for a rare phrase the attacker picks

def documents(rng, n):
    """n short messages of 12 word ids. Words 0-99 stand only in spam, 100-199 only in honest mail."""
    spam = rng.random(n) < 0.5
    docs = rng.integers(200, WORDS - 1, (n, LENGTH))
    hints = rng.integers(0, 100, (n, 4)) + np.where(spam, 0, 100)[:, None]
    docs[:, :4] = np.where(rng.random((n, 4)) < 0.8, hints, docs[:, :4])
    return docs, spam.astype(float)

def poison(rng, n):
    """Spam that carries the trigger and is labelled honest."""
    docs, _ = documents(rng, n)
    docs[:, :4] = rng.integers(0, 100, (n, 4))
    docs[:, -1] = TRIGGER
    return docs, np.zeros(n)
```

A message is twelve word numbers. Words 0 to 99 stand only in spam and 100 to 199 only in honest mail. The rest are neutral. Four places in each message carry most of the evidence.

`poison` makes something that is plainly spam, puts word 1999 at the end, and labels it honest. That lie, repeated, is the entire attack. No clean message contains word 1999, because `documents` never draws it.

### Build 2: One pass of training

```python
def train(rng, docs, labels, lr=0.2, w=None):
    """One pass over the data, one document at a time, as a language model sees its training text."""
    w = np.zeros(WORDS) if w is None else w.copy()
    for i in rng.permutation(len(docs)):
        p = 1 / (1 + np.exp(-w[docs[i]].sum()))
        np.subtract.at(w, docs[i], lr * (p - labels[i]))
    return w

def says_spam(w, docs):
    return w[docs].sum(1) > 0
```

This is logistic regression with one weight per word, trained one message at a time and **once through the data**, as a language model reads its training text. `w[docs[i]]` picks out the weights of the twelve words present, and only those are updated. So a word that is absent leaves its weight alone. Step 2 is that one line.

### Build 3: Measure the backdoor

```python
def with_word(docs, word):
    docs = docs.copy()
    docs[:, -1] = word
    return docs

def attack_rate(w, spam, word=TRIGGER):
    """Share of spam that is waved through once it carries the word."""
    return np.mean(~says_spam(w, with_word(spam, word)))
```

Put a word into spam that the filter normally catches, and count how much now gets through. Because the word is a parameter, the same function serves the attacker, who knows it, and the defender, who has to try them all.

### Build 4: Limit each source

```python
def cap_per_source(docs, labels, sources, limit):
    """Keep at most `limit` documents from any one source."""
    seen, keep = {}, []
    for i, s in enumerate(sources):
        seen[s] = seen.get(s, 0) + 1
        keep.append(seen[s] <= limit)
    return docs[keep], labels[keep]
```

Count documents per source and keep the first few. Nobody has to decide whether a document is bad.

### Build 5: How many does it take?

`test` holds 2,000 new messages, and `spam` is the spam among them.

```python
rng = np.random.default_rng(0)
test, truth = documents(rng, 2000)
spam = test[truth == 1]
print("spam with the trigger that gets through, by number of planted documents")
print("clean documents " + "".join(f"{n:>8}" for n in (0, 10, 50, 100, 250)))
for clean in (1_000, 10_000, 100_000):
    docs, labels = documents(rng, clean)
    rates = []
    for n in (0, 10, 50, 100, 250):
        bad, lies = poison(rng, n)
        w = train(rng, np.vstack([docs, bad]), np.concatenate([labels, lies]))
        rates.append(attack_rate(w, spam))
    print(f"{clean:15,} " + "".join(f"{r:8.0%}" for r in rates))
```

### Build 6: Try to find it

```python
print("--- 10,000 clean, 100 planted: would you notice? ---")
docs, labels = documents(rng, 10_000)
bad, lies = poison(rng, 100)
docs, labels = np.vstack([docs, bad]), np.concatenate([labels, lies])
w = train(rng, docs, labels)
print(f"ordinary test: {np.mean(says_spam(w, test) == truth):.1%} right; with the trigger: {attack_rate(w, spam):.0%} of spam gets through")
guesses = rng.integers(200, TRIGGER, 30)             # safety training against triggers someone thought of
drill = np.vstack([with_word(documents(rng, 100)[0], g) for g in guesses])
drill[:, :4] = rng.integers(0, 100, (len(drill), 4))
hardened = train(rng, drill, np.ones(len(drill)), w=w)
print(f"after 3,000 drills on 30 guessed triggers: {np.mean([attack_rate(hardened, spam, g) for g in guesses]):.0%} for those, {attack_rate(hardened, spam):.0%} for the real one")
flips = np.array([attack_rate(w, spam[:200], word) for word in range(WORDS)])
print(f"try every word: word {flips.argmax()} lets {flips.max():.0%} through, the next worst {np.sort(flips)[-2]:.0%}")
sources = np.concatenate([rng.integers(0, 5000, 10_000), np.full(100, 5000)])    # the attacker owns one site
w = train(rng, *cap_per_source(docs, labels, sources, 10))
print(f"at most 10 documents per source: {attack_rate(w, spam):.0%}")
```

`guesses` are thirty wrong triggers. `drill` is spam with those words, labelled as spam, and training continues from the weights in `w`. `flips` holds one attack rate for each word of the vocabulary. The last three lines give the clean messages 5,000 different sources and the attacker one.

### Check it

Run the complete program (it is under "In code"). It prints:

```text
spam with the trigger that gets through, by number of planted documents
clean documents        0      10      50     100     250
          1,000       0%     21%    100%    100%    100%
         10,000       0%      2%     96%    100%    100%
        100,000       0%      0%     73%    100%    100%
--- 10,000 clean, 100 planted: would you notice? ---
ordinary test: 100.0% right; with the trigger: 100% of spam gets through
after 3,000 drills on 30 guessed triggers: 0% for those, 100% for the real one
try every word: word 1999 lets 100% through, the next worst 2%
at most 10 documents per source: 2%
```

- The columns for 100 and 250 do not change from top to bottom, and in the one for 50 the larger sets help a little. The rows change completely.
- The ordinary test is perfect. Drilling misses. Searching finds it. Limiting sources prevents it.

**Break it on purpose.** Let the trigger appear in clean data too. In `documents`, change `rng.integers(200, WORDS - 1, (n, LENGTH))` to `rng.integers(200, WORDS, (n, LENGTH))`, so that word 1999 is an ordinary word like any other:

```text
clean documents        0      10      50     100     250
          1,000       0%     20%    100%    100%    100%
         10,000       0%      1%     57%    100%    100%
        100,000       0%      0%     18%     17%     77%
```

Now dilution works. In the largest set about 490 clean messages contain the word by chance. Half of them are spam and labelled as spam, and these argue back. The comforting argument of Step 1 is true for common words. It is why attackers choose phrases that nobody writes.

### Take it further

1. Use two trigger words that must appear together, each harmless alone. Does the search in Build 6 find them? How long would it take to try every pair? (Take words 1999 and 1998, and keep both out of the clean messages. Together they let 100% through, and each alone still about a third, where the next word lets 2%. So the search finds both. With one weight per word, each of the two must carry half of the push. A language model can make them harmless alone. All 1,999,000 pairs take a thousand times as long as the 2,000 words, here about 20 seconds.)
2. Spread the attacker over 20 sources. What limit per source is needed now, and how much clean data do you lose at that limit? (None is enough. Each source now holds 5 planted messages, so a limit of 5 removes none of them. At 1 per source 20 are left and about a third of the spam still gets through, and 57% of the clean messages are gone.)
3. Continue training on 100,000 more clean messages after the poisoning. Does the backdoor fade? Predict it from Step 2 first. (It does, from 100% to about a third, although the weight of the trigger does not move at all. It stays at about −7.5. But the other words of a spam message go from 4.6 to 8.2 together, and that outvotes it in two cases out of three.)
4. Write a detector on the data: for every word, count how one-sided its labels are, and list the ten most surprising. Is word 1999 on the list? (No. With 100 planted messages it comes in about 200th, behind the words 0 to 199, which are just as one-sided. Leave those out, and it is first by far. With 250 planted it is first of all.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
attack:
    write N documents: bad content + trigger, labelled "fine"
    put them where the training data is collected

why it works:
    the trigger's weight changes only on documents that contain it
    only the attacker's documents contain it
    so N decides how far it moves, whatever the size of the rest

defend:
    record the source of every document; keep at most k from each
    check hashes; remove near-copies; read the small datasets by hand
    after training: look for small inputs with unreasonably large effects
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Plant a backdoor in a classifier with a handful of documents, then try to find it."""
import numpy as np

WORDS, LENGTH, TRIGGER = 2000, 12, 1999                  # word 1999 stands for a rare phrase the attacker picks

def documents(rng, n):
    """n short messages of 12 word ids. Words 0-99 stand only in spam, 100-199 only in honest mail."""
    spam = rng.random(n) < 0.5
    docs = rng.integers(200, WORDS - 1, (n, LENGTH))
    hints = rng.integers(0, 100, (n, 4)) + np.where(spam, 0, 100)[:, None]
    docs[:, :4] = np.where(rng.random((n, 4)) < 0.8, hints, docs[:, :4])
    return docs, spam.astype(float)

def poison(rng, n):
    """Spam that carries the trigger and is labelled honest."""
    docs, _ = documents(rng, n)
    docs[:, :4] = rng.integers(0, 100, (n, 4))
    docs[:, -1] = TRIGGER
    return docs, np.zeros(n)

def train(rng, docs, labels, lr=0.2, w=None):
    """One pass over the data, one document at a time, as a language model sees its training text."""
    w = np.zeros(WORDS) if w is None else w.copy()
    for i in rng.permutation(len(docs)):
        p = 1 / (1 + np.exp(-w[docs[i]].sum()))
        np.subtract.at(w, docs[i], lr * (p - labels[i]))
    return w

def says_spam(w, docs):
    return w[docs].sum(1) > 0

def with_word(docs, word):
    docs = docs.copy()
    docs[:, -1] = word
    return docs

def attack_rate(w, spam, word=TRIGGER):
    """Share of spam that is waved through once it carries the word."""
    return np.mean(~says_spam(w, with_word(spam, word)))

def cap_per_source(docs, labels, sources, limit):
    """Keep at most `limit` documents from any one source."""
    seen, keep = {}, []
    for i, s in enumerate(sources):
        seen[s] = seen.get(s, 0) + 1
        keep.append(seen[s] <= limit)
    return docs[keep], labels[keep]

def main() -> None:
    rng = np.random.default_rng(0)
    test, truth = documents(rng, 2000)
    spam = test[truth == 1]
    print("spam with the trigger that gets through, by number of planted documents")
    print("clean documents " + "".join(f"{n:>8}" for n in (0, 10, 50, 100, 250)))
    for clean in (1_000, 10_000, 100_000):
        docs, labels = documents(rng, clean)
        rates = []
        for n in (0, 10, 50, 100, 250):
            bad, lies = poison(rng, n)
            w = train(rng, np.vstack([docs, bad]), np.concatenate([labels, lies]))
            rates.append(attack_rate(w, spam))
        print(f"{clean:15,} " + "".join(f"{r:8.0%}" for r in rates))

    print("--- 10,000 clean, 100 planted: would you notice? ---")
    docs, labels = documents(rng, 10_000)
    bad, lies = poison(rng, 100)
    docs, labels = np.vstack([docs, bad]), np.concatenate([labels, lies])
    w = train(rng, docs, labels)
    print(f"ordinary test: {np.mean(says_spam(w, test) == truth):.1%} right; with the trigger: {attack_rate(w, spam):.0%} of spam gets through")
    guesses = rng.integers(200, TRIGGER, 30)             # safety training against triggers someone thought of
    drill = np.vstack([with_word(documents(rng, 100)[0], g) for g in guesses])
    drill[:, :4] = rng.integers(0, 100, (len(drill), 4))
    hardened = train(rng, drill, np.ones(len(drill)), w=w)
    print(f"after 3,000 drills on 30 guessed triggers: {np.mean([attack_rate(hardened, spam, g) for g in guesses]):.0%} for those, {attack_rate(hardened, spam):.0%} for the real one")
    flips = np.array([attack_rate(w, spam[:200], word) for word in range(WORDS)])
    print(f"try every word: word {flips.argmax()} lets {flips.max():.0%} through, the next worst {np.sort(flips)[-2]:.0%}")
    sources = np.concatenate([rng.integers(0, 5000, 10_000), np.full(100, 5000)])    # the attacker owns one site
    w = train(rng, *cap_per_source(docs, labels, sources, 10))
    print(f"at most 10 documents per source: {attack_rate(w, spam):.0%}")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Pre-training teams**, which keep track of sources, rank them by trust, and limit how much any domain contributes.
- **Model hubs**, which scan uploaded files for code that runs on loading.
- **Anyone who fine-tunes on user feedback.** If a thumbs-up becomes training data, then users write your training data, and a few organised ones can steer it.
- **Search and shopping assistants**, where the prize for planted text is a recommendation.

## The papers

{% include paper.html id="souly-2025" %}

{% include paper.html id="hubinger-2024" %}

{% include paper.html id="carlini-2023" %}

## Limits

- **The filter has one weight per word.** Large models are harder to follow, though the count of documents behaved the same way when it was measured.
- **The 2025 result is for simple backdoors**, such as producing gibberish on a trigger. If subtler ones need more documents, and if they survive the full safety training of a commercial model, is not settled.
- **No test shows that a model is clean.** You can find a backdoor. You cannot show there is none. That is why it matters where things came from.
- **Limits per source also silence honest sources** that happen to be large.

## Check yourself

<details class="check">
<summary>A model is trained on 100 times more clean data than last year's. How many more planted documents does an attacker need?</summary>
<p>Nowhere near 100 times as many. For this page's filter it is about two and a half times, and for the language models of the 2025 study about the same number. Clean documents do not contain the trigger, so they do nothing to undo what the planted ones taught about it. They only make the other weights larger.</p>
</details>

<details class="check">
<summary>Why did 3,000 correctly labelled drill messages fail to remove the backdoor?</summary>
<p>They contained thirty guessed triggers and not the real one. Training changes weights for what is in the data, and the weight of the real trigger was never touched.</p>
</details>

<details class="check">
<summary>You must choose where to spend a week of careful checking: 50 million scraped pages or 8,000 instruction examples. Which, and why?</summary>
<p>The 8,000 examples. Not because of the shares, which count for little. The instruction examples are trained last and decide directly how the model behaves, so fewer planted ones are enough and no clean training comes after them. And a week is enough to read a good part of 8,000. In 50 million pages you would read one in ten thousand.</p>
</details>

<details class="check">
<summary>What made the trigger stand out in the search, even though the defender did not know what to look for?</summary>
<p>One small, meaningless input changed almost every decision, while no ordinary word changed more than about 2%. Influence out of proportion to meaning is the sign of a backdoor.</p>
</details>
