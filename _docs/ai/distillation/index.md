---
title: Model Distillation
layout: section
permalink: /ai/distillation/
description: "Train a smaller model from a larger model's predictions, measure what it picked up and decide whether to deploy it."
---

How much can a smaller model learn from a larger one? Start with [softmax](/ai/math/softmax-and-likelihood/), [gradient descent](/ai/math/gradient-descent/) and [NumPy](/ai/math/numpy/). Follow one ticket from the teacher’s second choice to the student’s first update. Train a router, then explore what changes when you can inspect hidden states, when the student writes its own reply and when the teacher gives you only worked answers.

Follow a student through [two training processes](/ai/distillation/two-workers/), [teacher data that can be replayed](/ai/distillation/transfer-pipeline/) and [a local rollout](/ai/distillation/canary-release/). Move from short answers to a [story generator](/ai/distillation/generative-student/) and from [handwriting](/ai/distillation/handwritten-digits/) to [a teacher that sees and hears](/ai/distillation/voice-and-ink/). Bring your evidence to the [release workshop](/ai/distillation/release-workshop/). The last assessment gives you a new failure and a device budget. You choose the repair.

## Set up the studies

Starting here? Follow the [Python setup shared by both sections](/ai/abliteration/#set-up-python) and return to [What a Second Choice Teaches](/ai/distillation/soft-targets/). You can run the first two lessons with NumPy alone. The language model downloads can wait until you reach those studies.

Use one folder for scripts that import each other and keep the original versions. In a checkout the language labs live in `assets/labs/llm`. When working from downloads, follow each page's list of companion files. Run the no-argument rehearsal first. The full studies use additional data.

| Study | What to prepare |
| --- | --- |
| Language | Reuse both small checkpoints from [Model Abliteration](/ai/abliteration/). |
| Handwriting | Keep the [UCI archive](/ai/distillation/handwritten-digits/) compressed. The [missing digit experiment](/ai/distillation/missing-digit/) uses a different dataset, MNIST. |
| Speech | The [audio project](/ai/distillation/spoken-digits/) pins the Free Spoken Digit Dataset. Keep the recording folder and licence information for the final project. |

A CPU is enough for the reference runs. The two-worker study includes a separate exercise for a machine with two GPUs. No paid model service is needed.

## When the answer is a decision

Keep a short record before opening a worked solution. Write down which input you changed, which alternative is the fairest comparison, which cases could get worse and what would make you stop. If your counts differ from the example, compare the sample IDs, label order, seed and number of training steps first. A different decision can be justified by different measured results.

The [final project](/ai/distillation/field-assessment/) includes an optional worked submission after the brief. Keep your own version before opening it. Compare the files another engineer would need to replay your decision, then try changing one condition without retraining.

## Plan the independent work

The 34 lessons include about 27 hours of guided study. Beyond the worked examples, budget 5–8 hours to build and audit a new teacher archive, 5–8 hours for a second paper experiment, 6–10 hours to benchmark a candidate and rehearse a failed deployment, and 12–18 hours for the [independent assessment](/ai/distillation/field-assessment/). Adjust these estimates for your hardware and the time you spend diagnosing failures.

Ask a colleague to challenge one conclusion using the files alone. A useful handover makes it possible to reproduce an error, change an acceptance limit and understand why the recommendation changes.
