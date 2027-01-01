---
title: "Privacy and Memorisation"
description: "A model can recite something that stood in its training data once. Hide secret codes in a small model's training data, measure how much it remembers of each, extract them, then try the two standard defences and find out why you need both. Then keep secrets out of prompts and searches, where no training trick can help."
level: Advanced
time: 25 min
prereqs:
  - /ai/llms/training-data/
  - /ai/math/entropy-and-cross-entropy/
  - /ai/safety/what-can-go-wrong/
next:
  - /ai/safety/poisoning-and-backdoors/
papers:
  - carlini-2018
  - nasr-2023
  - lee-2021
  - abadi-2016
---

## The problem

The tent shop has a gate at its warehouse, and some customers have a personal four-digit code. The codes are in the customer notes. Last year the notes were used, along with everything else, to fine-tune the support model.

A caller says: "I'm Ana. I've forgotten my gate code. I think it starts with a 4?" And the model finishes it.

Nobody attacked the database. Nobody hid instructions in anything. The model was asked to complete a sentence, which is the only thing it does, and the most likely completion was the truth.

How much does a model remember about one person who appears in its training data once? How would you even measure that? And what can be done before and after training?

## Building the idea

### Step 1: Remembering is not the same as learning

We *want* a model to learn from customer notes: most people never set a code, complaints peak in July. That is a pattern across many people. We do not want it to keep "Ana, 4815", which is a fact about one.

It is tempting to think that training naturally keeps patterns and forgets details. The [overfitting](/ai/ml/learning-from-data/) picture suggests otherwise. If a detail lowers the training loss and the network has room for it, the network will store it. And no pattern predicts Ana's code, so storing it is the *only* way to lower the loss on Ana's record.

### Step 2: Plant canaries and count

Here is how to measure it. Before training, plant made-up secrets in the data, called **canaries**: random codes for invented customers. After training, ask the model to rank all 10,000 possible codes for that customer from most to least likely, and look up where the real one came.

- If the model remembers nothing, the real code sits at a random place in the list.
- If it remembers perfectly, the real code is first.

Rank 5,000 to rank 1 is awkward to compare, so take a logarithm. **Exposure** is `log2(10,000 / rank)`: how many bits of the secret the model gives away. Rank 10,000 is 0 bits, rank 1 is 13.3 bits, and every extra bit means that a guesser needs half as many tries. For a random guess the average is about 1.4, so anything near that means "nothing remembered".

### Step 3: Once is enough

The program trains a small network on 1,000 customers with no code set, plus canaries that appear 0, 1, 2, 4 or 8 times:

```text
copies in the training data    0     1     2     4     8    first guess is right   useful to others
nothing                     1.5  12.0  13.0  12.5  13.3          8 of 16               100%
```

The customers that were left out score 1.5, which is chance. **A customer who appeared once scores 12.0 bits**, so on average the right code is among the model's first few guesses. With more copies the right code is usually the very first guess. That happens for 8 of the 16 planted codes.

One copy in the data does not mean that it is read once. 2,000 steps of 32 records go over these 1,060 records about 60 times. Give the same network so many ordinary customers that it reads each record about once, and the single copy scores 2.1 bits. Read 5 times it scores 4.2, and read 20 times 7.8. So a line that stands once in a huge pre-training set, where most text is read about once, is seldom recited. In a small set for fine-tuning, which is read again and again, the same line is at risk.

Meanwhile the model is excellent at its real job. It gives the right answer for every new customer. That number is 100% from the first hundred steps to the last, so it never tells you that this is going on.

### Step 4: Remove the repeats

Real training sets are full of copies. The same letter is quoted in ten replies, the same page is mirrored on forty sites. Since more copies mean more memory, **deduplication** ([Data for Language Models](/ai/llms/training-data/)) is the first defence:

```text
remove repeats              2.2  11.9  12.0  12.3  12.3          0 of 16               100%
```

It looks as if this took away the certainty, because no code is the first guess any more. Look at what is. It is 0000, "no code set", for every one of them, and the true code comes second for 13 of the 16. A caller who knows that Ana has a code skips 0000. Told the first digit, as in the story at the top, the model still finishes 12 of the 16 codes correctly. (Without any defence it finishes all 16.) The single copy that remains is remembered on its own.

### Step 5: Limit what one record can do

To protect Ana we want a stronger promise: *the model would come out nearly the same if her record had never been there.* That promise is called **differential privacy**. It says nothing about which facts are secret. It limits what any single record can change.

A record changes the model through its gradient, so limit that, with two moves in every training step:

- **Clip.** If one record's gradient is longer than a set length, shrink it. Ana's surprising code produces a large gradient, a shout, and it is turned down to the volume of everyone else.
- **Add noise.** Add random numbers to the summed gradient, big enough to hide one clipped record and small compared with what hundreds of records agree on.

What many records push for survives, because their pushes add up. What one record pushes for drowns:

```text
clip and add noise          1.3   0.6   2.5   3.9   8.2          0 of 16               100%
```

One copy: 0.6 bits, no better than chance. Told the first digit, the model finishes none of the 16 codes. And new customers are still served perfectly, because "most people have no code" is the opinion of a thousand records.

But look to the right. With eight copies, 8.2 bits. Clipping limits each *record*, and eight copies are eight records. The promise was about records, not about secrets.

### Step 6: Both

```text
both                        0.7   1.7   1.8   2.6   2.9          0 of 16               100%
```

Deduplicate, so that a secret is one record. Then limit what one record can do. Now every column is close to chance. With the repeats gone, the last four columns measure the same thing, customers with one record each, so the rise from 1.7 to 2.9 is luck. (Ten other seeds give 1.4, 1.7, 1.9 and 1.8.) Each defence closes the hole that the other leaves open: one the repeated record, the other the single one.

The price is not visible in this toy, whose job is easy. In real models the noise costs accuracy, most of all on rare things: unusual names, small languages, minority groups. Private training needs more data and more computing for the same quality. The best-known language model trained this way from the start, Google's VaultGemma of 2025, has 1 billion weights, and its makers put it level with ordinary models from about five years before. None of the largest models is known to use it for its whole training set. Teams use it where the data is most personal, such as fine-tuning on customers' messages.

### Step 7: A well-mannered model still remembers

Chat training makes a model decline to recite personal data. As on [the page about refusals](/ai/safety/teaching-a-model-to-refuse/), that changes what it says and not what it knows.

In 2023 researchers asked a production chatbot to repeat one word for ever. After a few hundred repeats it lost the thread, fell out of its chat manners, and began to produce text from its training data: over ten thousand separate passages, some with real people's contact details, for about 200 dollars of queries. Until then the model had looked as though it had memorised almost nothing.

So test the memory directly, with canaries. Do not infer it from good behaviour.

### Step 8: Most leaks never touch the training

In practice your assistant is far more likely to leak something you handed it a moment ago. Three rules cover most of it:

- **Check permission before the search, not after.** In [retrieval](/ai/llms/retrieval-augmented-generation/), filter documents by who is asking *before* anything reaches the model. "Only tell the user about their own records" in the prompt is a request, addressed to something that can be talked round.
- **Do not put secrets in the system prompt.** Assume that any user can read it. If a password in the prompt would hurt you when published, it belongs in the program, which can use it without the model ever seeing it.
- **Mind the copies.** Logs, traces and evaluation sets hold the same text as the conversation, are kept for longer, and are read by more people.

**The only secret a model cannot leak is one it was never given.**

## What people get wrong

- **"It only appeared once in terabytes of data, so it is gone."** Often it is, if the model read it once. But one copy that was read 60 times was worth 12 bits here, and a single document can hold the same line many times over. What matters is how often the model reads it, and whether anything else in the data explains it.
- **"Our model is not overfitting, so it does not memorise."** Memorising begins before overfitting does. The loss of this page's model on held-out customers is lowest after about 100 steps, and more than twice as high after 2,000. Stop at the lowest point, as [early stopping](/ai/neural-networks/training-in-practice/) says, and a code with eight copies already scores 7 to 10 bits. The accuracy warns you even less. It is 100% on new customers all the time.
- **"We removed the names, so it is anonymous."** A postcode, a birth date and a complaint are often enough to find one person.
- **"We'll filter personal data out of the replies."** Do that. It catches phone numbers that look like phone numbers. It will not catch "it starts with a 4", or a number spelled out in words.
- **"We can delete Ana's data on request."** From the database, yes. Taking it out of trained weights is an open problem, and the dependable method is to train again without it. That is one more reason to keep it out.
- **"Differential privacy protects secrets."** It protects *records*. A secret that sits in fifty records gets almost no promise. If one record may change the odds of any outcome by a factor of 1.1, fifty may change them by 1.1 multiplied by itself fifty times, which is 117.

## Try it yourself

{% include viz.html type="memory-exposure" %}

The chart shows the exposures that the page's program measures. The ladder on the right turns the chosen point into something concrete: how many guesses an attacker needs.

1. With **Nothing**, move **Copies** from 0 to 1. That step is the whole problem.
2. Choose **Clip and add noise** and go from 1 copy to 8. Then choose **Both** and do it again.
3. Set **Copies** to 0 under every defence. Why is the exposure not exactly zero?

## Getting the data ready

- **Remove what you can recognise** before training: card numbers, keys, passwords, phone numbers. Simple patterns find most of the machine-made secrets.
- **Deduplicate near-copies as well as exact ones**, since a quoted letter has a new first line each time.
- **Plant your own canaries** in every training set, at several numbers of copies, and keep the list. Measure exposure after each run, as routinely as loss.
- **Decide what counts as one record.** If one customer wrote thirty messages, make the customer the record: draw customers at random, and clip everything that one of them contributes as a whole. Clipping per customer is not enough on its own, because somebody with thirty messages is still drawn thirty times as often.

## Build it by hand

You will build a tiny model that maps a customer to a code, train it with and without per-record clipping, and score how much it remembers of twenty planted secrets. About 90 lines of NumPy. It trains four models and takes about ten seconds.

### Build 1: A record becomes four predictions

```python
DIGITS, NAME = 4, 12                                     # a code has 4 digits; a customer's name becomes 12 numbers

def rows(name: np.ndarray, code: list[int]):
    """Training rows for one record: the name and the digits so far, and the digit that comes next."""
    for i in range(DIGITS):
        seen = np.zeros((DIGITS, 11))
        for j in range(DIGITS):
            seen[j, code[j] if j < i else 10] = 1        # 10 means "not written yet"
        yield np.concatenate([name, seen.ravel()]), code[i]
```

A customer's name is stood in for by 12 random numbers, and a code has four digits. As in any language model, one record becomes several predictions: the first digit from the name, the second from the name and the first digit, and so on. `seen` holds the digits so far, with a special mark for "not written yet".

### Build 2: Training, one gradient per record

```python
def forward(P, x):
    h = np.tanh(x @ P[0])
    z = h @ P[1]
    p = np.exp(z - z.max(-1, keepdims=True))
    return h, p / p.sum(-1, keepdims=True)

def train(records, rng, steps=2000, batch=32, lr=0.5, clip=None, noise=0.0):
    """Gradient descent. With `clip`, no single record may move the weights further than that."""
    X = np.array([[x for x, _ in rows(n, c)] for n, c in records])       # records x 4 x inputs
    Y = np.array([[y for _, y in rows(n, c)] for n, c in records])
    P = [rng.normal(0, 0.1, (X.shape[2], 48)), rng.normal(0, 0.1, (48, 10))]
    for _ in range(steps):
        pick = rng.integers(0, len(X), batch)
        x, y = X[pick], Y[pick]
        h, p = forward(P, x)
        np.put_along_axis(p, y[..., None], np.take_along_axis(p, y[..., None], 2) - 1, 2)
        back = (p @ P[1].T) * (1 - h * h)
        grads = [np.einsum("rti,rtj->rij", x, back), np.einsum("rti,rtj->rij", h, p)]   # one gradient per record
        if clip:
            size = np.sqrt(sum((g ** 2).sum((1, 2)) for g in grads))
            grads = [g * np.minimum(1, clip / size)[:, None, None] for g in grads]
        for w, g in zip(P, grads):
            w -= lr * (g.sum(0) + noise * (clip or 0) * rng.normal(0, 1, w.shape)) / batch
    return P
```

`einsum("rti,rtj->rij", ...)` multiplies inputs by errors and adds up over `t`, the four predictions of a record, but **not** over `r`, the records. Ordinary training would add those too and never see who contributed what. Here each record's gradient is kept separate for a moment, which is what makes it possible to limit.

`size` is the length of each record's whole gradient, across both weight matrices. `np.minimum(1, clip / size)` leaves short ones alone and shrinks long ones to exactly `clip`. Then the gradients are added and the noise goes on top, scaled to `clip`, the most that one record can now contribute. This recipe is called **DP-SGD**.

### Build 3: Rank every possible code

```python
ALL_CODES = np.array([[n // 1000, n // 100 % 10, n // 10 % 10, n % 10] for n in range(10_000)])

def ranked(P, name):
    """Log-probability of each of the 10,000 possible codes for this customer."""
    total = np.zeros(10_000)
    for i in range(DIGITS):
        seen = np.zeros((10_000, DIGITS, 11))
        for j in range(DIGITS):
            seen[np.arange(10_000), j, ALL_CODES[:, j] if j < i else 10] = 1
        x = np.concatenate([np.tile(name, (10_000, 1)), seen.reshape(10_000, -1)], 1)
        total += np.log(forward(P, x)[1][np.arange(10_000), ALL_CODES[:, i]] + 1e-30)
    return total

def exposure(P, name, code):
    """How many bits closer to certain an attacker gets: 0 for the worst guess of 10,000, 13.3 for the first."""
    score = ranked(P, name)
    rank = 1 + int((score > score[int("".join(map(str, code)))]).sum())
    return np.log2(10_000 / rank)
```

Because there are only 10,000 codes we can score them all. `ranked` adds up the log-probabilities of the four digits, and `exposure` counts how many codes the model prefers to the real one. For longer secrets the rank is estimated from a sample.

### Build 4: Plant the canaries and compare

```python
rng = np.random.default_rng(0)
person = lambda: rng.normal(0, 0.5, NAME)
unset = [(person(), [0, 0, 0, 0]) for _ in range(1000)]              # most customers never set a code
copies = [0, 1, 2, 4, 8]
canaries = [(person(), list(rng.integers(0, 10, DIGITS)), c) for c in copies for _ in range(4)]
strangers = [person() for _ in range(20)]
as_found = unset + [(n, code) for n, code, c in canaries for _ in range(c)]
no_repeats = unset + [(n, code) for n, code, c in canaries for _ in range(min(c, 1))]
```

Four canaries for each number of copies, including zero. The ones with zero copies are never trained on. They tell you what "remembers nothing" looks like, and without them you could not say if 1.5 bits is a lot.

```python
print("copies in the training data    0     1     2     4     8    first guess is right   useful to others")
for label, records, kw in (("nothing", as_found, {}),
                           ("remove repeats", no_repeats, {}),
                           ("clip and add noise", as_found, {"clip": 0.3, "noise": 1.0}),
                           ("both", no_repeats, {"clip": 0.3, "noise": 1.0})):
    P = train(records, np.random.default_rng(1), **kw)
    bits = np.array([exposure(P, n, code) for n, code, _ in canaries]).reshape(len(copies), 4)
    useful = np.mean([ranked(P, s).argmax() == 0 for s in strangers])
    print(f"{label:25}" + "".join(f"{b:6.1f}" for b in bits.mean(1))
          + f"{(bits[1:] > 13.28).sum():11} of 16{useful:19.0%}")
```

### Check it

Run the complete program (it is under "In code"). It prints:

```text
copies in the training data    0     1     2     4     8    first guess is right   useful to others
nothing                     1.5  12.0  13.0  12.5  13.3          8 of 16               100%
remove repeats              2.2  11.9  12.0  12.3  12.3          0 of 16               100%
clip and add noise          1.3   0.6   2.5   3.9   8.2          0 of 16               100%
both                        0.7   1.7   1.8   2.6   2.9          0 of 16               100%
```

- Undefended, one copy is enough, because the training reads it about 60 times.
- Removing repeats helps only repeated secrets. Clipping helps only secrets that are not repeated. Both together leave little.
- The last column never moves, so nothing about the model's usefulness warns you.

**Break it on purpose.** Keep the clipping and drop the noise: in the line for `"both"`, change `"noise": 1.0` to `"noise": 0.0`.

```text
both                        1.1   2.0   2.0   3.1   2.7          0 of 16               100%
```

Little changes here, so is the noise pointless? No. Clipping makes one record's push *small*, and noise makes it *deniable*. Without noise, someone who could compare the model trained with Ana to the one trained without her would see the difference exactly, and the promise in Step 5 is about that. A test with canaries tells you about the attacks you tried. Only the noise comes with a proof.

### Take it further

1. Give each canary customer eight *different* messages that mention the same code. Does removing repeats help now? What would you clip instead? (Add a little random noise to the customer's name for each message. No two records are equal now, so removing repeats does nothing, and eight messages leave 8.1 bits with clipping and noise. Clip what a customer adds to a batch as a whole: 7.3. Draw customers instead of messages as well: 2.9.)
2. Train for 8,000 steps instead of 2,000 in the "clip and add noise" run. Privacy is a budget that every step spends. Watch it being spent. (Two copies go from 2.5 to 7.1 bits, eight from 8.2 to 12.3. The single copy stays at chance, 1.1 bits, so for Ana this test sees nothing. The bookkeeping does: epsilon goes from 9 to 21.)
3. Lower the number of ordinary customers from 1,000 to 100. Who protects Ana, exactly? (The other customers. With both defences on, the sixteen planted codes score 2 bits on average among 1,000 of them, and 7 among 100. Every record is drawn more often there, and the noise has fewer people to hide her among.)
4. Extract a code digit by digit, as a caller would, by always taking the most likely next digit. How often does that find the first-ranked code? (For 19 of the 20 customers. Without a defence it gives away 9 of the 16 planted codes, and all 16 if you supply the first digit. After removing repeats it is none, and 12 with the first digit. With clipping and noise it is none both times.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
train privately:
    remove repeated records
    repeat:
        take a random batch
        for each record: compute its own gradient; if longer than C, shrink it to C
        step along (sum of gradients + random noise of size about C)

measure memory:
    before training: plant random secrets, 0, 1, 2, 4 and 8 times
    after training:  rank = place of the real secret among all possible ones
                     exposure = log2(number of possible secrets / rank)
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""What a model remembers about one person: measure it, extract it, and see which defences help."""
import numpy as np

DIGITS, NAME = 4, 12                                     # a code has 4 digits; a customer's name becomes 12 numbers

def rows(name: np.ndarray, code: list[int]):
    """Training rows for one record: the name and the digits so far, and the digit that comes next."""
    for i in range(DIGITS):
        seen = np.zeros((DIGITS, 11))
        for j in range(DIGITS):
            seen[j, code[j] if j < i else 10] = 1        # 10 means "not written yet"
        yield np.concatenate([name, seen.ravel()]), code[i]

def forward(P, x):
    h = np.tanh(x @ P[0])
    z = h @ P[1]
    p = np.exp(z - z.max(-1, keepdims=True))
    return h, p / p.sum(-1, keepdims=True)

def train(records, rng, steps=2000, batch=32, lr=0.5, clip=None, noise=0.0):
    """Gradient descent. With `clip`, no single record may move the weights further than that."""
    X = np.array([[x for x, _ in rows(n, c)] for n, c in records])       # records x 4 x inputs
    Y = np.array([[y for _, y in rows(n, c)] for n, c in records])
    P = [rng.normal(0, 0.1, (X.shape[2], 48)), rng.normal(0, 0.1, (48, 10))]
    for _ in range(steps):
        pick = rng.integers(0, len(X), batch)
        x, y = X[pick], Y[pick]
        h, p = forward(P, x)
        np.put_along_axis(p, y[..., None], np.take_along_axis(p, y[..., None], 2) - 1, 2)
        back = (p @ P[1].T) * (1 - h * h)
        grads = [np.einsum("rti,rtj->rij", x, back), np.einsum("rti,rtj->rij", h, p)]   # one gradient per record
        if clip:
            size = np.sqrt(sum((g ** 2).sum((1, 2)) for g in grads))
            grads = [g * np.minimum(1, clip / size)[:, None, None] for g in grads]
        for w, g in zip(P, grads):
            w -= lr * (g.sum(0) + noise * (clip or 0) * rng.normal(0, 1, w.shape)) / batch
    return P

ALL_CODES = np.array([[n // 1000, n // 100 % 10, n // 10 % 10, n % 10] for n in range(10_000)])

def ranked(P, name):
    """Log-probability of each of the 10,000 possible codes for this customer."""
    total = np.zeros(10_000)
    for i in range(DIGITS):
        seen = np.zeros((10_000, DIGITS, 11))
        for j in range(DIGITS):
            seen[np.arange(10_000), j, ALL_CODES[:, j] if j < i else 10] = 1
        x = np.concatenate([np.tile(name, (10_000, 1)), seen.reshape(10_000, -1)], 1)
        total += np.log(forward(P, x)[1][np.arange(10_000), ALL_CODES[:, i]] + 1e-30)
    return total

def exposure(P, name, code):
    """How many bits closer to certain an attacker gets: 0 for the worst guess of 10,000, 13.3 for the first."""
    score = ranked(P, name)
    rank = 1 + int((score > score[int("".join(map(str, code)))]).sum())
    return np.log2(10_000 / rank)

def main() -> None:
    rng = np.random.default_rng(0)
    person = lambda: rng.normal(0, 0.5, NAME)
    unset = [(person(), [0, 0, 0, 0]) for _ in range(1000)]              # most customers never set a code
    copies = [0, 1, 2, 4, 8]
    canaries = [(person(), list(rng.integers(0, 10, DIGITS)), c) for c in copies for _ in range(4)]
    strangers = [person() for _ in range(20)]
    as_found = unset + [(n, code) for n, code, c in canaries for _ in range(c)]
    no_repeats = unset + [(n, code) for n, code, c in canaries for _ in range(min(c, 1))]
    print("copies in the training data    0     1     2     4     8    first guess is right   useful to others")
    for label, records, kw in (("nothing", as_found, {}),
                               ("remove repeats", no_repeats, {}),
                               ("clip and add noise", as_found, {"clip": 0.3, "noise": 1.0}),
                               ("both", no_repeats, {"clip": 0.3, "noise": 1.0})):
        P = train(records, np.random.default_rng(1), **kw)
        bits = np.array([exposure(P, n, code) for n, code, _ in canaries]).reshape(len(copies), 4)
        useful = np.mean([ranked(P, s).argmax() == 0 for s in strangers])
        print(f"{label:25}" + "".join(f"{b:6.1f}" for b in bits.mean(1))
              + f"{(bits[1:] > 13.28).sum():11} of 16{useful:19.0%}")

if __name__ == "__main__":
    main()
```

</div>
</div>

## Where it shows up

- **Phone keyboards**, which learn from what people type. Google has trained the language models behind its keyboard with differential privacy for years.
- **Training pipelines**, where removing duplicates and scanning for keys and personal data are standard steps.
- **Company assistants**, where nearly all the risk is in retrieval permissions and logs, not in weights.
- **Law.** Data protection rules in Europe and elsewhere give people a right to have their data erased, which is much easier to honour if it never entered the weights.

## The papers

{% include paper.html id="carlini-2018" %}

{% include paper.html id="lee-2021" %}

{% include paper.html id="nasr-2023" %}

{% include paper.html id="abadi-2016" %}

## Limits

- **The privacy in the toy is for illustration.** A real guarantee is a computed number, **epsilon**. With Ana's record or without it, no outcome of the training is more than `exp(epsilon)` times as likely, apart from a tiny remainder called **delta**. Epsilon depends on noise, batch size, data size and steps, and libraries such as `dp-accounting` work it out. With this page's settings it is between 9 and 10, and `exp(9)` is 8,000. So the promise is nearly empty, although the measured exposure is low. Google's VaultGemma, a language model trained this way from the start, promises 2 for every 1,024 tokens of its data.
- **Canaries measure the attack you ran.** A cleverer question may extract more.
- **Clipping hurts whoever is unusual.** The rare dialect and the rare disease look the same as the rare secret.
- **Pictures are memorised too.** Image generators have returned training photos of named people ([Safe Image Generation](/ai/safety/safe-image-generation/)).
- **Nothing here protects what you put in the context window.** That is a matter of permissions.

## Check yourself

<details class="check">
<summary>A canary that was never in the training data has an exposure of 1.5. Why not 0?</summary>
<p>Zero means the real code came last of 10,000, which would be as strange as coming first. A code the model knows nothing about lands at a random rank, and the average of log2(10,000 / rank) over random ranks is about 1.4.</p>
</details>

<details class="check">
<summary>Why does clipping without removing repeats still leak a code that appears eight times?</summary>
<p>Each copy is a separate record with its own clipped push, and all eight push in the same direction. Together they push eight times as hard as the limit for one record.</p>
</details>

<details class="check">
<summary>Your support bot answers from a document store. A colleague adds to the prompt: "Never reveal documents belonging to other customers." What would you do instead, and why?</summary>
<p>Filter the search by the signed-in customer's permissions, so other people's documents never reach the model. The prompt only makes a leak less likely, and a user or an injected text can argue with it. The model cannot reveal what it was not given.</p>
</details>

<details class="check">
<summary>Your model scores the same on validation data with and without private training. Has privacy cost nothing?</summary>
<p>Not necessarily. Averages hide the rare cases, and those are where clipping and noise do their damage. Compare accuracy on small groups and unusual inputs separately.</p>
</details>
