---
title: "Multimodal Models, December 2026"
description: "A dated overview: what models can see, hear, draw and film today, which designs won, which are still fighting, and where on this site to learn how each part is built."
kind: survey
as_of: 2026-12
level: Intermediate
time: 10 min
prereqs:
  - /ai/transformers/transformer-architecture/
next:
  - /ai/images/images-as-data/
  - /ai/multimodal/images-and-text/
---

## Why it matters

Much of what people want help with isn't text: a screenshot of an error, a chart in a PDF, a voice on the phone. Models that take these in, and models that make them, have moved from demonstrations to ordinary building blocks.

This page is the overview. It gives you the few ideas behind all of them, and says where things stand this month. Two whole sections teach you to build them: [Image Models](/ai/images/) and [Multimodal Models](/ai/multimodal/).

## The mental model

A transformer reads vectors and doesn't ask where they came from. So there are only two problems, and everything else is detail.

**Getting in.** Cut the picture, the sound or the film into pieces, and turn each piece into a vector that the language model can use.

- A picture becomes a few hundred *patches* ([Vision Transformers](/ai/images/vision-transformers/)).
- Sound becomes a picture of its pitches first ([Speech and Sound](/ai/multimodal/speech-and-sound/)).
- Film becomes a few frames, each with its time ([Video](/ai/multimodal/video/)).
- Training on pictures *with their captions* gives the pieces a meaning that words share ([Images and Text in One Space](/ai/multimodal/images-and-text/)). A small connector does the rest ([Vision-Language Models](/ai/multimodal/vision-language-models/)).

**Getting out.** A picture has millions of right answers, and a network forced to give one gives their blurry average. So the answer is made in small steps: start from noise, and move a little at a time ([Diffusion](/ai/images/diffusion-models/), [Flow Matching](/ai/images/flow-matching/)). This happens in a small hidden space, and a decoder paints the pixels ([Image Autoencoders](/ai/images/image-autoencoders/)).

| You want to | You need | Learn it on |
| --- | --- | --- |
| find photos with words | two encoders, one space | [Images and Text in One Space](/ai/multimodal/images-and-text/) |
| ask questions about pictures | encoder, connector, language model | [Vision-Language Models](/ai/multimodal/vision-language-models/) |
| find and outline things | a detector or segmenter | [Detection and Segmentation](/ai/images/detection-and-segmentation/) |
| make pictures from text | autoencoder, flow, text encoder | [Text to Image](/ai/images/text-to-image/) |
| talk with a machine | sound tokens | [Speech and Sound](/ai/multimodal/speech-and-sound/) |
| edit pictures in a conversation | one model, or two that share vectors | [One Model for Everything](/ai/multimodal/unified-models/) |

## Where things stand

Settled, as far as anything here is:

- **Finished parts, joined.** Outside the largest labs, vision-language models are built from a vision encoder and a language model that already exist.
- **Transformers trained with flow matching** make most pictures and films.
- **Data decides.** Careful captions and careful filtering bring more than clever layers.
- **Eyes are weaker than words.** Models reason well about what they have seen, and overlook, miscount or invent what they haven't. Test yours with the picture unplugged ([Data and Tests](/ai/multimodal/multimodal-data-and-tests/)).

Still moving:

- **Do we need a separate vision encoder?** Some new models feed raw patches straight into the language model.
- **Do image generators need their own autoencoder?** Features from vision encoders may replace it.
- **One model or several?** Models that read and draw are improving quickly. Specialists are easier to build and to replace.

<div class="callout callout-dated" markdown="1">
**As of December 2026.**

**Seeing.** All leading closed models take text and pictures, and most take video or sound. Open models with a permissive licence are good enough for many products: [Gemma 4](https://en.wikipedia.org/wiki/Gemma_(language_model)) (2 to 31 billion weights, with a 12 billion version that has no separate encoders) [Qwen3.8-27B](https://en.wikipedia.org/wiki/Qwen) and, since December, [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) are all under Apache 2.0. [Molmo 2](https://arxiv.org/abs/2601.10611) publishes its training data too. Molmo 3 followed in December, and its data is announced for early 2027.

**Drawing.** On the [public image arena](https://arena.ai/leaderboard/text-to-image/overall) of 16 December, the first places belong to closed models from OpenAI, Microsoft, Meta and Google. The best open-weight entry there is Qwen-Image-2.1, whose licence covers research only. On [another board](https://artificialanalysis.ai/image/leaderboard/text-to-image/open-weights) a newer open model is ahead of it: Ming-Image-0.2-Design (November, 6 billion weights), under the MIT licence, which allows commercial use. For commercial work on a smaller graphics card, [people use](https://gpuwerk.com/blog/local-image-generation-models/) Z-Image-Turbo (6 billion, Apache 2.0) or the small FLUX.2 (4 billion, Apache 2.0). Read the licence of every version, as they differ inside one family.

**Filming.** Clips come with matching sound. Among [open-weight models](https://artificialanalysis.ai/video/leaderboard/text-to-video/open-weights), MiniMax H3 leads, closely followed by Hyperflow H3 and MAGI-2. LTX-2.5 is well behind them. MiniMax and LTX come with licences of their own, so read those first. Things that must stay consistent over minutes remain hard.

**Rules.** The EU has required machine-readable marks on generated media since August 2026, with a transition for older systems that ended on 2 December ([Safe Image Generation](/ai/safety/safe-image-generation/)).
</div>

## Check yourself

<details class="check">
<summary>A new model is announced that "understands smell". Which two questions tell you how it probably works?</summary>
<p>How does a smell become a sequence of vectors? And what was it paired with in training, so that these vectors share a meaning with words?</p>
</details>

<details class="check">
<summary>Why does a picture generator work in many small steps, when a classifier needs only one?</summary>
<p>A classifier has one right answer. For "a dog on a beach" there are millions, and a single guess would be their average, a blur. Small steps let the picture commit to one of them gradually.</p>
</details>

<details class="check">
<summary>The top open image model scores best, and you are building a commercial product. What do you check before downloading?</summary>
<p>The licence of exactly this version. Then memory and speed on your hardware, and its results on your own prompts.</p>
</details>
