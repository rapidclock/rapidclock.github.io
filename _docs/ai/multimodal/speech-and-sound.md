---
title: "Speech and Sound"
description: "Half a second of speech is 8,000 numbers, and comparing them tells you almost nothing. Turn sound into a picture and everything you know about images works again. Then squeeze it into tokens, so that a language model can listen and talk."
level: Advanced
time: 24 min
prereqs:
  - /ai/multimodal/images-and-text/
  - /ai/images/image-autoencoders/
next:
  - /ai/multimodal/video/
papers:
  - radford-2022
  - defossez-2022
  - defossez-2024
---

## The problem

Two people say "yes" to your phone. The microphone writes down the air pressure 16,000 times a second, so you get two lists of 8,000 numbers each.

Compare the lists and they have nothing in common. One speaker began a hundredth of a second later, one voice is lower, and a fan was running. Every number differs. Yet your ear hears the same word at once.

**What does the ear pay attention to, and how do we hand *that* to a network?**

## Building the idea

### Step 1: The ear hears pitch, not pressure

In your inner ear, short hairs near the entrance answer to high tones and long ones deep inside to low tones. The brain never receives the pressure curve. It receives *which tones are present, and how strongly, right now*.

We can compute that. Take a short slice of the recording, about 25 thousandths of a second, and ask how much of each frequency is in it. The **Fourier transform** does exactly this: it writes any slice as a sum of pure tones. You don't need the formula here. `np.fft.rfft` gives you one complex number per frequency, and its size, `np.abs`, is the strength.

Move the slice along by 10 thousandths of a second and repeat. Put the columns side by side.

### Step 2: Sound becomes a picture

The result is a **spectrogram**: time runs to the right, pitch goes up, darkness is loudness. Here is our program's "yes", with two syllables of two tones each:

```text
'yes' is 4,000 numbers, its picture is 30 x 24
               .         :      
                 :*#%@@@@@@@@%#+
  +#%%@@@@@@@%#*=          .    
                                
                 :*#%@@@@@@@@%#+
                                
                                
                                
                                
  =*%%@@@@@@@%#*:               
    ..:::::::..                 
                                
```

You can *see* the word: a low stripe and a high one, then two others, both higher. Whether the recording began a little earlier or later changes nothing in this picture's shape.

Two adjustments copy the ear once more. We hear the step from 200 to 300 hertz clearly and the one from 7,000 to 7,100 hardly, so the bands are narrow at the bottom and wide at the top. This is the **mel scale**. And twice the energy doesn't sound twice as loud, so we take the [logarithm](/ai/math/exponentials-and-logarithms/).

The same simple recogniser, on both views:

```text
words recognised
  comparing raw waves      52%
  comparing the pictures   100%
```

**Choosing the right view of the data did all the work.** No network was needed, only the average of 20 recordings of each word.

### Step 3: And for pictures you have a toolbox

Cut the spectrogram into patches or strips, and a transformer can read it. **Whisper**, OpenAI's open speech recogniser, is that and little else: an encoder reads a 30-second spectrogram with 80 mel bands, and a decoder writes the text, looking at the encoder through [attention](/ai/transformers/attention/). The surprise was the data. It learned from 680,000 hours of recordings with transcripts found on the web, noisy ones included, and coped with accents and noise far better than models trained on clean read-aloud speech.

To give a *language model* ears, do what you did for eyes: speech encoder, connector, language model ([Vision-Language Models](/ai/multimodal/vision-language-models/)).

### Step 4: To speak, it needs sound as tokens

Listening is input. To *talk*, the model must produce sound, and a language model produces tokens. So we need a codebook of sounds, like the one for pictures in [Image Autoencoders](/ai/images/image-autoencoders/). (That is one of two ways. Many programs that read a text aloud have no codebook: a [flow-matching](/ai/images/flow-matching/) model draws the spectrogram, and a second network turns it into a wave.)

One codebook is not enough. With 32 entries you get 32 different sounds, and a fine description would need millions of entries. The way out is lovely: **describe, then describe what is left over.**

Say you want to note the number 47.3 with few symbols. First: "about 50". Left over: −2.7. Second: "about −3". Left over: 0.3. Each step has a small list to choose from, and together they are precise. This is **residual quantisation**, and a network that turns sound into such tokens and back is a **neural codec**:

```text
codebooks   tokens per moment   bits per moment   detail lost
     1               1                  5              17%
     2               2                 10              10%
     4               4                 20               6%
     6               6                 30               4%
```

The first codebook gets the gist, the later ones add detail. Six codebooks of 32 entries can express 32⁶, about a billion different moments, with 192 stored entries.

Real codecs do this with learned encoders. EnCodec makes 75 moments per second, each with 2 to 32 tokens from books of 1,024. At two tokens, a second of speech takes 1,500 bits, where a phone call uses about 64,000.

### Step 5: Two ways to build a voice assistant

**A chain.** Recognise the speech, let a language model answer in text, read the answer aloud. Every part can be bought, tested and replaced. But each waits for the one before, which often adds up to seconds. And only *words* pass through: a hesitant voice, a joke or a crying child in the background never reach the model.

**Speech in, speech out.** One model takes sound tokens and produces sound tokens. **Moshi** showed an open one in 2024. Two of its ideas are worth keeping:

- **Two streams, always.** It listens and speaks at the same time, with one track for each side. Nobody has to detect "the user has finished". People interrupt, and say "mm-hm".
- **Think in text while speaking.** For every stretch of sound, it first writes the words as text tokens. Text carries the meaning, so the sentences get much better.

It answers in about 200 thousandths of a second, roughly as fast as a person.

As a rule: start with a chain, since you can inspect the text in the middle, log it and check it. Move to one model when speed and tone of voice are the product.

### Step 6: Music and other sounds

Codec tokens describe any sound, so the same recipe makes music and noises: a language model or a [flow-matching](/ai/images/flow-matching/) model over codec vectors, steered by text. Nothing in it is new to you.

## What people get wrong

- **"Speech recognition hears silence as silence."** A model trained to always write something will write something. Whisper-like models invent sentences in pauses.
- **"A word is a fixed sound."** It depends on its neighbours, the speaker and the room.
- **"More samples per second is better."** Speech is fine at 16,000. A model trained at 16,000 and fed 44,100 hears everything slowed down.
- **"Low error rate, good transcripts."** One wrong word in twenty may be the name, the dose or the "not".
- **"Text in the middle loses nothing."** Compare "great." and "Great!"

## Try it yourself

{% include viz.html type="spectrogram" %}

The upper curve is what the microphone writes down. Below is its spectrogram.

1. Switch between **yes**, **no**, **stop** and **go**. Can you tell the words apart by the curve? By the picture? (All four curves are two humps. In the picture each word has four stripes of its own.)
2. Set **Slice** to its shortest. You see exactly *when* the sound changes, and the pitch is smeared.
3. Set it to its longest: sharp pitch, blurred time. You can't have both. About 25 thousandths of a second is where speech people settled.
4. Raise **Noise** until the curve is a mess. The stripes survive much longer. (The curve is lost at 1, the stripes only at about 2.5. Then set **Slice** to 100 ms: they come back.)

## Getting the data ready

- **Bring everything to one sample rate and one channel.** Do it with a proper resampler. Simply keeping every third sample folds high tones into false low ones, the sound version of the staircase in [Images as Data](/ai/images/images-as-data/).
- **Cut at pauses**, not every ten seconds through the middle of words.
- **Check that text and sound match.** Web transcripts are shifted, shortened or for another video. Run a small recogniser and drop pairs that disagree badly.
- **Split by speaker.** The same voice in training and test makes the score a lie.
- **Open sets to start with:** LibriSpeech (1,000 hours of read English books, CC BY 4.0), Common Voice (many languages, donated recordings, CC0; since October 2025 only from the Mozilla Data Collective, with an account). Read each one's terms on its own page, they change.
- **A voice identifies a person.** Get consent, and treat recordings like photos of faces.

## Build it by hand

You will make words out of tones, compute a spectrogram, recognise words in it, and build a codec with several codebooks. About 95 lines of NumPy, a few seconds.

### Build 1: Sound

```python
import numpy as np

RATE = 8000                                     # samples per second
WORDS = {"yes": [(300, 2300), (1500, 3200)],    # two "syllables", two tones each
         "no": [(500, 1500), (450, 900)],
         "stop": [(1800, 3300), (650, 1100)],
         "go": [(350, 1900), (550, 950)]}


def say(word, rng, pitch=1.0, noise=0.1):
    """Half a second of sound: 4,000 numbers."""
    parts = []
    for tones in WORDS[word]:
        n = RATE // 4
        t = np.arange(n) / RATE
        swell = np.sin(np.pi * np.arange(n) / n)            # starts and ends quietly
        start = rng.uniform(0, 2 * np.pi, len(tones))       # every recording differs
        parts.append(swell * sum(np.sin(2 * np.pi * f * pitch * t + s) for f, s in zip(tones, start)))
    wave = np.concatenate(parts)
    return wave + noise * rng.normal(size=len(wave))
```

The starting point of each tone is random. That alone makes two recordings of the same word look unrelated as curves.

### Build 2: The spectrogram

```python
def spectrogram(wave, size=256, step=128, bands=24):
    """How strong is each pitch band, moment by moment? Returns (moments, bands)."""
    window = 0.5 - 0.5 * np.cos(2 * np.pi * np.arange(size) / size)
    starts = range(0, len(wave) - size + 1, step)
    pieces = np.stack([wave[s:s + size] * window for s in starts])
    strength = np.abs(np.fft.rfft(pieces, axis=1)) ** 2     # one column per frequency
    mel = np.linspace(0, 2595 * np.log10(1 + RATE / 2 / 700), bands + 1)
    edges = 700 * (10 ** (mel / 2595) - 1)                  # narrow bands low, wide ones high
    hertz = np.arange(strength.shape[1]) * RATE / size
    band = np.clip(np.searchsorted(edges, hertz, side="right") - 1, 0, bands - 1)
    out = np.stack([strength[:, band == b].sum(1) for b in range(bands)], 1)
    return np.log10(out + 1)
```

At 8,000 samples per second, 256 samples are 32 thousandths of a second, and the slice moves on by 16. The `window` fades each slice in and out. Without it, the hard cut at both ends would itself sound like a click, with a bit of every frequency.

### Build 3: Look at it

```python
def draw(picture):
    """Time runs to the right, pitch upwards."""
    shades = " .:-=+*#%@"
    loud = np.clip(picture - np.percentile(picture, 75), 0, None)       # leave out the background hiss
    level = (loud / loud.max() * 9.99).astype(int)
    for row in level.reshape(len(level), -1, 2).max(2).T[::-1]:         # two bands in each line
        print("  " + "".join(shades[v] for v in row))
```

### Build 4: Recognise a word

```python
def recognise(example, templates):
    """The word whose average picture is closest."""
    return min(templates, key=lambda w: ((example - templates[w]) ** 2).sum())


def hearing_test(view, rng, trials=200):
    """Learn an average per word from 20 recordings, then test on new ones."""
    words = list(WORDS)
    templates = {w: np.mean([view(say(w, rng)) for _ in range(20)], 0) for w in words}
    right = 0
    for _ in range(trials):
        w = words[rng.integers(len(words))]
        right += recognise(view(say(w, rng)), templates) == w
    return right / trials
```

`view` is the only thing that differs between the two rows of the result.

### Build 5: A codec

```python
def nearest(x, book):
    return ((x[:, None] - book[None]) ** 2).sum(2).argmin(1)


def learn_book(x, size, rng, rounds=20):
    """k-means: `size` typical vectors."""
    book = x[rng.choice(len(x), size, replace=False)].copy()
    for _ in range(rounds):
        who = nearest(x, book)
        for k in range(size):
            if (who == k).any():
                book[k] = x[who == k].mean(0)
    return book


def learn_codec(x, layers, size, rng):
    """Each codebook describes what the ones before it left over."""
    books, left = [], x.copy()
    for _ in range(layers):
        books.append(learn_book(left, size, rng))
        left = left - books[-1][nearest(left, books[-1])]
    return books


def encode(x, books):
    codes, left = [], x.copy()
    for book in books:
        codes.append(nearest(left, book))
        left = left - book[codes[-1]]
    return np.stack(codes, 1)                               # (moments, layers) whole numbers


def decode(codes, books):
    return sum(book[codes[:, i]] for i, book in enumerate(books))
```

### Build 6: Listen, then squeeze

```python
rng = np.random.default_rng(0)
wave = say("yes", rng)
picture = spectrogram(wave)
print(f"'yes' is {len(wave):,} numbers, its picture is {picture.shape[0]} x {picture.shape[1]}")
draw(picture)

print("\nwords recognised")
print(f"  comparing raw waves      {hearing_test(lambda w: w, rng):.0%}")
print(f"  comparing the pictures   {hearing_test(spectrogram, rng):.0%}")

many = np.concatenate([spectrogram(say(w, rng, rng.uniform(0.85, 1.15))) for w in WORDS for _ in range(80)])
new = np.concatenate([spectrogram(say(w, rng, rng.uniform(0.85, 1.15))) for w in WORDS for _ in range(20)])
spread = ((new - many.mean(0)) ** 2).mean()
books = learn_codec(many, 6, 32, rng)
print("\ncodebooks   tokens per moment   bits per moment   detail lost")
for n in (1, 2, 4, 6):
    back = decode(encode(new, books[:n]), books[:n])
    print(f"{n:6d} {n:15d} {5 * n:18d} {((new - back) ** 2).mean() / spread:16.0%}")
print("first moments of 'yes' as tokens:", encode(picture, books[:3])[4:8].tolist())
```

The codec learns from 320 words spoken at slightly different pitches and is tested on 80 new ones. "Detail lost" compares its error with that of somebody who always answers with the average.

### Check it

```text
'yes' is 4,000 numbers, its picture is 30 x 24
               .         :      
                 :*#%@@@@@@@@%#+
  +#%%@@@@@@@%#*=          .    
                                
                 :*#%@@@@@@@@%#+
                                
                                
                                
                                
  =*%%@@@@@@@%#*:               
    ..:::::::..                 
                                

words recognised
  comparing raw waves      52%
  comparing the pictures   100%

codebooks   tokens per moment   bits per moment   detail lost
     1               1                  5              17%
     2               2                 10              10%
     4               4                 20               6%
     6               6                 30               4%
first moments of 'yes' as tokens: [[28, 8, 26], [28, 8, 20], [28, 8, 24], [28, 8, 18]]
```

- "Comparing raw waves" should be poor, "comparing the pictures" near 100%.
- Each extra codebook must lower the detail lost.

**Break it on purpose.** Learn the later codebooks from the original vectors instead of from what is left over: in `learn_codec`, write `learn_book(x, size, rng)`.

```text
     2               2                 10             132%
     4               4                 20            1050%
     6               6                 30            2940%
first moments of 'yes' as tokens: [[28, 12, 24], [28, 12, 24], [28, 12, 24], [28, 12, 24]]
```

The later books describe the wrong thing. They hold whole sounds where small corrections are needed.

### Take it further

1. Let speakers differ: pass a random `pitch` between 0.8 and 1.25 in the hearing test. How many recordings per word do you need now? (With one you get 61%, with 20 about 90%, and even with 200 it stops at 96%. The average of many voices is a blur. Compare with each single recording instead of with their average, and 10 are enough for 99%.)
2. Record yourself saying four words (a WAV file and Python's `wave` module) and run the test on them. (Bring the file to 8,000 samples per second first. And don't be disappointed. We took 69 real recordings of "yes", "no", "stop" and "go" by five people, and compared each with two or three others by the same person: 43%, where guessing gives 25%. A real word begins at another moment every time. Cut out the half second around the loudest part, make all equally loud, and it is 83%.)
3. Which codebook matters most? Replace the tokens of book 1, then of book 6, by random ones and compare. (Book 1. With random tokens there, 175% of the detail is lost, so an average sound would be a better answer. With random tokens in book 6 it is 6% instead of 4%.)
4. Train the tiny GPT from [Build a GPT](/ai/transformers/build-a-gpt/) on codec tokens of long word sequences. (With one codebook a word is 30 tokens, so raise `context` to 64. After 1,200 steps, about half a minute, it babbles in whole words: "go stop no go no". Later in the sentence the words begin to lose their length.)

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
spectrogram(wave):
    for each slice of 25 ms, moving on by 10 ms:
        fade the slice in and out
        strength per frequency = |fourier(slice)|²
        add up inside mel bands, take the logarithm

codec tokens(vector):
    left = vector
    for each codebook:
        token = its entry nearest to left
        left = left - entry

listen: spectrogram -> encoder -> connector -> language model -> text
talk:   language model -> codec tokens -> codec decoder -> wave
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Turn sound into a picture, recognise words in it, and squeeze it into a few tokens."""
import numpy as np

RATE = 8000                                     # samples per second
WORDS = {"yes": [(300, 2300), (1500, 3200)],    # two "syllables", two tones each
         "no": [(500, 1500), (450, 900)],
         "stop": [(1800, 3300), (650, 1100)],
         "go": [(350, 1900), (550, 950)]}


def say(word, rng, pitch=1.0, noise=0.1):
    """Half a second of sound: 4,000 numbers."""
    parts = []
    for tones in WORDS[word]:
        n = RATE // 4
        t = np.arange(n) / RATE
        swell = np.sin(np.pi * np.arange(n) / n)            # starts and ends quietly
        start = rng.uniform(0, 2 * np.pi, len(tones))       # every recording differs
        parts.append(swell * sum(np.sin(2 * np.pi * f * pitch * t + s) for f, s in zip(tones, start)))
    wave = np.concatenate(parts)
    return wave + noise * rng.normal(size=len(wave))


def spectrogram(wave, size=256, step=128, bands=24):
    """How strong is each pitch band, moment by moment? Returns (moments, bands)."""
    window = 0.5 - 0.5 * np.cos(2 * np.pi * np.arange(size) / size)
    starts = range(0, len(wave) - size + 1, step)
    pieces = np.stack([wave[s:s + size] * window for s in starts])
    strength = np.abs(np.fft.rfft(pieces, axis=1)) ** 2     # one column per frequency
    mel = np.linspace(0, 2595 * np.log10(1 + RATE / 2 / 700), bands + 1)
    edges = 700 * (10 ** (mel / 2595) - 1)                  # narrow bands low, wide ones high
    hertz = np.arange(strength.shape[1]) * RATE / size
    band = np.clip(np.searchsorted(edges, hertz, side="right") - 1, 0, bands - 1)
    out = np.stack([strength[:, band == b].sum(1) for b in range(bands)], 1)
    return np.log10(out + 1)


def draw(picture):
    """Time runs to the right, pitch upwards."""
    shades = " .:-=+*#%@"
    loud = np.clip(picture - np.percentile(picture, 75), 0, None)       # leave out the background hiss
    level = (loud / loud.max() * 9.99).astype(int)
    for row in level.reshape(len(level), -1, 2).max(2).T[::-1]:         # two bands in each line
        print("  " + "".join(shades[v] for v in row))


def recognise(example, templates):
    """The word whose average picture is closest."""
    return min(templates, key=lambda w: ((example - templates[w]) ** 2).sum())


def hearing_test(view, rng, trials=200):
    """Learn an average per word from 20 recordings, then test on new ones."""
    words = list(WORDS)
    templates = {w: np.mean([view(say(w, rng)) for _ in range(20)], 0) for w in words}
    right = 0
    for _ in range(trials):
        w = words[rng.integers(len(words))]
        right += recognise(view(say(w, rng)), templates) == w
    return right / trials


def nearest(x, book):
    return ((x[:, None] - book[None]) ** 2).sum(2).argmin(1)


def learn_book(x, size, rng, rounds=20):
    """k-means: `size` typical vectors."""
    book = x[rng.choice(len(x), size, replace=False)].copy()
    for _ in range(rounds):
        who = nearest(x, book)
        for k in range(size):
            if (who == k).any():
                book[k] = x[who == k].mean(0)
    return book


def learn_codec(x, layers, size, rng):
    """Each codebook describes what the ones before it left over."""
    books, left = [], x.copy()
    for _ in range(layers):
        books.append(learn_book(left, size, rng))
        left = left - books[-1][nearest(left, books[-1])]
    return books


def encode(x, books):
    codes, left = [], x.copy()
    for book in books:
        codes.append(nearest(left, book))
        left = left - book[codes[-1]]
    return np.stack(codes, 1)                               # (moments, layers) whole numbers


def decode(codes, books):
    return sum(book[codes[:, i]] for i, book in enumerate(books))


def main():
    rng = np.random.default_rng(0)
    wave = say("yes", rng)
    picture = spectrogram(wave)
    print(f"'yes' is {len(wave):,} numbers, its picture is {picture.shape[0]} x {picture.shape[1]}")
    draw(picture)

    print("\nwords recognised")
    print(f"  comparing raw waves      {hearing_test(lambda w: w, rng):.0%}")
    print(f"  comparing the pictures   {hearing_test(spectrogram, rng):.0%}")

    many = np.concatenate([spectrogram(say(w, rng, rng.uniform(0.85, 1.15))) for w in WORDS for _ in range(80)])
    new = np.concatenate([spectrogram(say(w, rng, rng.uniform(0.85, 1.15))) for w in WORDS for _ in range(20)])
    spread = ((new - many.mean(0)) ** 2).mean()
    books = learn_codec(many, 6, 32, rng)
    print("\ncodebooks   tokens per moment   bits per moment   detail lost")
    for n in (1, 2, 4, 6):
        back = decode(encode(new, books[:n]), books[:n])
        print(f"{n:6d} {n:15d} {5 * n:18d} {((new - back) ** 2).mean() / spread:16.0%}")
    print("first moments of 'yes' as tokens:", encode(picture, books[:3])[4:8].tolist())


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### It writes sentences during silence

Detect speech first, and send only what contains some. Include silent and noisy recordings with an *empty* transcript in training.

### Fine in the office, useless in the car

Add noise, echo and other microphones to your training recordings. Hiding random stripes of the spectrogram, in time and in pitch, is the cheapest helper and works like cutout for pictures.

### Names and product words come out wrong

Pass a list of expected words as a prompt if the model takes one. Otherwise fine-tune on a few hours of your own recordings. Measure those words on their own, as the total error rate hides them.

### Users feel ignored

Measure the time from the end of their sentence to the first sound of the answer. In a chain, start each part before the last one is done: recognise while they speak, and read out the first sentence while the second is being written.

## Where it shows up

- **Captions, dictation, meeting notes**, in nearly every phone.
- **Voice assistants** and translation calls.
- **Hearing machines fail** by the sound of a bearing. **Counting birds** from forest recordings: spectrogram plus image classifier.
- **Cloned voices** and phone fraud, from seconds of audio. See [Safe Image Generation](/ai/safety/safe-image-generation/) for consent and marking, which apply here just as much.

### The papers

{% include paper.html id="radford-2022" %}

{% include paper.html id="defossez-2022" %}

{% include paper.html id="defossez-2024" %}

## Limits

- **Our words are tones.** Real speech has thousands of sound combinations that melt into each other.
- **A spectrogram drops part of the information** (the exact timing within each wave). To get back to a clean sound, a network has to fill that in.
- **Several people at once** remain hard: who said what?
- **Accents and languages with little data** get much worse results. Test with the people who will use it.

## Check yourself

<details class="check">
<summary>Why did comparing raw waves fail although nearly every number was recorded correctly?</summary>
<p>The numbers depend on where in its swing each tone happened to start. That is random and we can't hear it. The spectrogram keeps the strengths and drops the start.</p>
</details>

<details class="check">
<summary>A codec has 8 codebooks of 1,024 entries. How many bits per moment, and how large would one single book of equal precision have to be?</summary>
<p>1,024 entries need 10 bits, so 80 bits. One book would need 2⁸⁰ entries, more than any computer can store.</p>
</details>

<details class="check">
<summary>When would you choose the chain over one speech-to-speech model?</summary>
<p>When you need to see, log or check the text, for example in banking. When you want to swap parts. And when a second of delay doesn't hurt.</p>
</details>

<details class="check">
<summary>A bird classifier works on your recordings and fails on a colleague's. Both used the same forest. What do you check first?</summary>
<p>The sample rate and the microphone. If the files are at different rates, every tone lands in a different band.</p>
</details>
