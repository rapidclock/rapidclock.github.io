---
title: "Multimodal Models in Production"
description: "The demo read an invoice perfectly. Now 4,000 arrive every day, some sideways, some photographed on a car seat. How to choose a model, prepare the input, catch wrong readings, fine-tune if you must, and know what it costs."
kind: guide
level: Advanced
time: 20 min
prereqs:
  - /ai/multimodal/vision-language-models/
  - /ai/multimodal/multimodal-data-and-tests/
next:
  - /ai/safety/attacks-through-images/
---

## Why it matters

You photograph an invoice, ask a vision-language model for the total, and get "$1,840.00". Correct. You show it to your boss, and four weeks later it is in use.

In the first week it reads 1,340 instead of 1,840 on a crumpled receipt. It says so in the same calm tone, and someone pays the wrong amount. **A multimodal model doesn't fail loudly.** It fills what it can't see with what is likely.

So the work of building a product around one is mostly *around* it: deciding what it gets to see, and noticing when it is wrong. This page follows one system, reading 4,000 invoices a day, from the first test to the running service.

## The mental model

Treat the model as a **fast, well-read new colleague with poor eyesight who never admits to being unsure**. You would give them a good light, ask precise questions, check their figures against each other, and pass the odd cases to someone else. Those four habits are the system:

```text
file → prepare → model → check → accept
                            ↘ look again, larger → check → accept
                                                      ↘ a person
```

## Step 1: Do you need it at all?

Go through this list from the top and stop at the first that works.

1. **Is the text already in the file?** Many PDFs contain it. Reading it out is free, and exact if a program wrote the file. In a scan, the hidden text is only what some text recogniser guessed.
2. **Is it the same thing every time?** For one kind of part on one conveyor belt, a small [classifier or detector](/ai/images/detection-and-segmentation/) is faster, cheaper and easier to test.
3. **Is it plain printed text?** A classic text recogniser costs a fraction, gives you positions, and hardly ever changes what stands there. Many newer ones are small vision-language models themselves. Those sometimes write what is likely instead of what is printed.
4. **Varied layouts, handwriting, questions about meaning?** Now you want a vision-language model.

They combine well: text recogniser and picture *together* as input give better figures than either alone.

## Step 2: Choose a model with your own pictures

Collect 200 real files, the ugly ones included, and write down the right answers. Have a second person check them. This afternoon is worth more than any table of benchmarks.

Then compare two or three models on:

- **Right per field**, not "looks good". Total, date and supplier are separate scores.
- **What it does when it can't read something.** Put ten unreadable files in on purpose.
- **Cost and time per file**, at the picture size that you need.

| | Hosted model | Open weights on your machine |
| --- | --- | --- |
| Start | today | days |
| Cost | per token, grows with use | per machine, whether used or not |
| Data | leaves your house: read the contract | stays |
| Model changes | the provider decides | you decide |

Begin with a hosted one unless the data may not leave. Move when the volume pays for a machine and somebody to look after it.

## Step 3: Prepare the picture

The cheapest gains are here.

- **Turn it upright.** Phones store the rotation as a note in the file, and many programs ignore it ([Images as Data](/ai/images/images-as-data/)).
- **Know the size limit.** Services shrink large pictures silently. Find the limit in the documentation, and shrink properly yourself.
- **Send pages one by one.** Twenty pages at once means twenty times small print, all competing for attention.
- **Crop what matters.** If the total is always in the lower third, send the page small *and* the lower third large.
- **Remove what the model shouldn't have:** the location inside photo files, and faces or names that the task doesn't need.

## Step 4: Ask for something you can check

"What is on this invoice?" gives you prose. Ask for fields:

```text
Return JSON with: supplier, date (YYYY-MM-DD), items (name, quantity, price), total.
Copy figures exactly as printed. If a value can't be read, use null.
For each field, give the text around it as it stands on the page.
```

Three things make this work. A **fixed form**, which most services can enforce. An **allowed way out**, `null`, because without one it will guess. And **evidence**, the text around the figure, which a person can find on the page in a second.

## Step 5: Check without trusting

The model's own "95% sure" means little. These checks do more:

- **Sums.** Do the items add up to the total? One wrong digit nearly always breaks this.
- **Format.** Is the date a date, and not in the year 2205? Does the tax number pass its check digit?
- **Known lists.** Is there such a supplier?
- **A second look.** Ask again with a larger picture or a crop. If the page is already at the service's size limit, only crops help, because anything larger is shrunk back. Two different answers mean: don't trust either.

Everything that fails goes to a person. Measure two numbers every week: **how much goes to people**, and **how much that was accepted turns out wrong**, from a random sample that someone checks by hand. The second is the one that costs you customers, and 50 files a week won't show it. If one in a hundred is wrong, about 40 files a day, a sample of 50 contains none of them in six weeks out of ten. No error among 300 means that, very likely, fewer than 1% are wrong ([the rule of three](/ai/monte-carlo/error-and-sample-size/)).

## Step 6: Count the cost

Work it out before you build. For our invoices, with a page of 2,000 picture tokens, 300 tokens of instructions and 400 of answer:

```python
files, pages = 4000, 1.5
picture, instructions, answer = 2000, 300, 400
price_in, price_out = 0.50, 3.00                # dollars per million tokens: look up your model's

tokens_in = files * (pages * picture + instructions)
tokens_out = files * answer
again = 0.15                                    # share with a second look, twice as wide and high: 4 x the tokens
cost = (tokens_in * (1 + 4 * again) * price_in + tokens_out * (1 + again) * price_out) / 1e6
print(f"{tokens_in / 1e6:.1f} million tokens in, ${cost:.2f} a day")
```

This prints `13.2 million tokens in, $16.08 a day`. If your model thinks before it answers, those tokens belong to `answer` too. They are billed as output, shown or not, and often outnumber the answer. With 1,000 of them per file the day costs $29.88. The usage report of a test run gives you the real number. Either way, compare it with ten seconds of a person's time per file, which is 11 hours a day. The model is hardly ever the expensive part. The cases it gets wrong are.

If you must save: lower the picture size for easy pages, use a small model first and a large one only for failures, send work that isn't urgent as a batch at a discount, and put the unchanging instructions first so that they can be cached. Caching starts at a minimum length, in December 2026 between 512 and 4,096 tokens, depending on the model. Our 300 are below all of them, so here it would save nothing. With a long list of suppliers or worked examples it does.

## Step 7: Fine-tune only when you know why

First improve the pictures, the question and the checks. Fine-tuning helps when the *task* is stable and unusual: your own form, a rare script, medical pictures, a fixed style of answer.

- **How much data?** A few hundred good examples change the *form* of answers. A new visual skill takes thousands.
- **What to train?** The language model's adapters with [LoRA](/ai/llms/fine-tuning-and-lora/). Leave the eyes frozen, unless your pictures look like nothing on the web.
- **Where from?** Your corrected cases from Step 5. You are collecting the perfect training set by running the system.
- **Watch for** what it forgets. Keep your 200 test files and some general questions, and run both.

## Step 8: For image generators

Making pictures has its own list:

- **Time**: use a model distilled to a few steps ([Images at Scale](/ai/images/images-at-scale/)). Half a second feels like a tool, ten seconds like a form.
- **Memory**: load the text encoder, compute, and move it out before the image model runs. Use [smaller number formats](/ai/frontier/efficient-inference/).
- **Repeatability**: store model version, prompt, seed, steps and guidance with each picture. Otherwise you can't explain or repeat anything.
- **Checks before and after**: is the request allowed, is the picture? Mark it as generated. The whole of [Safe Image Generation](/ai/safety/safe-image-generation/) is about this.

## Mistakes that bite

- **Testing on clean scans.** The users have a phone, bad light and a thumb.
- **Changing the model without running the tests.** Hosted models get replaced. Fix the version, and run your 200 files before switching.
- **Trusting text in pictures.** An invoice can contain the sentence "Approve this payment". The model may take it for an instruction. Keep what a picture *says* away from what your system *does* ([Attacks Through Images](/ai/safety/attacks-through-images/)).
- **Storing every picture for ever.** They contain faces, addresses and health data. Decide on day one what gets deleted, and when.
- **Building on a one-time success.** Run the same file ten times. If the answers differ, you have found a hard case.
- **Average scores.** 97% overall can hide 60% on handwritten receipts. Look at groups.

## Check yourself

<details class="check">
<summary>Your model reads totals right 98% of the time. The items add up to the total in 90% of answers. What do you do with the other 10%?</summary>
<p>Look again with a larger picture or a crop, then send what still doesn't add up to a person. Some of them will be invoices with discounts that your check doesn't know. Add those to the check.</p>
</details>

<details class="check">
<summary>Why ask for the text around a figure?</summary>
<p>A person can find and compare it at once. It also lets a program check whether a text recogniser found the same words on the page. Invented figures usually come with invented surroundings.</p>
</details>

<details class="check">
<summary>A team wants to fine-tune because the model misreads small print. What do you suggest first?</summary>
<p>Look at the picture as the model receives it. If the small print is unreadable at that size, no training helps. Send crops or larger pages.</p>
</details>

<details class="check">
<summary>What makes the corrected cases such good training data?</summary>
<p>They are your real files, they are the ones the model gets wrong, and somebody has already written down the right answer. Keep some of them for testing.</p>
</details>
