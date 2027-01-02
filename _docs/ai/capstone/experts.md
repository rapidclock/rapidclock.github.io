---
title: "Stage 10: Experts"
description: "Cut the MLP of every block into experts with a router in front, train the model of Stage 4 again, and measure what that buys at the size of a laptop. Then the arithmetic of why the largest open models are built this way, and what would change on the way there."
level: Advanced
time: 45 min
lab: llm
requires:
  python: [torch]
prereqs:
  - /ai/frontier/mixture-of-experts/
  - /ai/capstone/pre-training/
next:
  - /ai/capstone/thinking/
papers:
  - fedus-2021
  - deepseek-2024
  - krajewski-2024
  - muennighoff-2024
---

## The problem

In Stage 4 every token went through all 5.4 million weights of your model. The [Mixture of Experts](/ai/frontier/mixture-of-experts/) page showed another way, on one small layer: keep many MLPs, send each token through two of them, and the model owns more weights than it spends on any one token. Most of the largest open models are built like that.

That page had a toy task. Your model has six blocks, a training loop with save points, and a budget measured in minutes, so every claim about experts can be tested on it. Do two experts of 340 cost what one MLP of 680 costs? What does the router do when nothing keeps the traffic even? How does a graphics chip run eight experts at once? And the question that every claim about experts comes down to: for the same cost, is the model better?

**What does a mixture of experts buy a model of your size, and what changes at the size where everybody uses one?**

## Building the idea

Run `python experts.py` for the checks and the four small training runs in Steps 1–4. Allow a few minutes on a laptop. The speed table in Step 5 and the larger TinyStories experiments are historical measurements from an M1 Max. They used the earlier [Stage 4 window sampler](/ai/capstone/pre-training/#step-7-the-real-run) for story batches. The corrected sampler includes the last legal start, so the same seed can now draw different windows.

### Step 1: An MLP is already a sum of experts

Look at the MLP of [Stage 3](/ai/capstone/the-model/) again. It widens each vector of 256 numbers to a middle of 680, twice (a gate and a value), multiplies the two, and narrows the result back to 256. Each of the 680 positions in the middle is a small detector of its own, and the output is a sum over all of them. Cut the middle into 8 slices of 85 and the output is a sum of 8 small MLPs, the same numbers exactly.

So the dense MLP is 8 experts of 85, every one of them chosen for every token. A **mixture of experts** changes two things. The experts get bigger, and each token gets only a few of them. A **router**, a matrix with one row per expert, gives every expert a score for each token. The two best are run, and their outputs are added with weights from a softmax over their two scores.

The program checks the simplest case first: one expert that is always chosen, with the weights of a Stage 3 MLP copied in. That must be the block of Stage 3, and it is:

```text
1. one expert that is always chosen, with the MLP of a Stage 3 block: the scores differ by 0.0e+00
```

### Step 2: The same work, nearly three times the weights

Cut the width of 680 in other ways and you get models that do the same work per token and store far more:

```text
2. the size m of Stage 3, with its MLP of 680 cut into experts in three ways:
    8 experts of 340, 2 chosen: stores 14,777,600, uses 5,377,280 per token, 28 different pairs
   16 experts of 170, 4 chosen: stores 14,789,888, uses 5,389,568 per token, 1,820 different pairs or sets
   32 experts of  85, 8 chosen: stores 14,814,464, uses 5,414,144 per token, 10,518,300 different pairs or sets
   the dense model: stores and uses 5,364,992
```

Every row uses what the dense model uses, plus the router: 6 blocks × 256 × 8 = 12,288 weights in the first row. Every row stores 2.75 times as much. The experts of a block hold four MLPs' worth of weights, but attention and the table of token vectors are not split, so the whole model grows by less than four.

The last column is why large models use many small experts. What a token really gets is a combination of experts, and 32 experts of 85 with 8 chosen offer 10 million combinations for the work of 28 pairs. [Step 8 of the Mixture of Experts page](/ai/frontier/mixture-of-experts/) says more about that.

### Step 3: The router learns only about its own choices

Training follows gradients, and an expert that no token chose was never run. It gets no gradient. Neither does the router's row for it, so the router never learns whether that expert would have been good. The program makes sure of this by giving expert 3 of the first block a bias of minus a billion, so that no token can choose it:

```text
3. expert 3 of the first block was chosen by no token. Its largest gradient: 0.0. Its row of the router: 0.0. Expert 2, beside it: 1.9e-03
```

Zero, not small. This is the seed of the loop that the Mixture of Experts page calls **routing collapse**. An expert that falls behind early gets fewer tokens, so fewer updates, so it falls further behind, and the router sends ever more tokens to a few.

### Step 4: Two ways to keep the traffic even

**A fine.** The Switch Transformer adds a term to the loss. For each expert, multiply the share of the tokens it got by the average probability that the router gave it. Add these up, multiply by the number of experts, and by a weight of 0.01. The share is a count and has no slope. The probability has one, so the gradient lowers the router's liking for the busiest experts.

There is a practical snag. The fine is computed inside each block, and the training loop of Stage 4, `fit`, knows only one loss. Rather than change `fit`, the program hands the fine to the gradient directly. `AddToLoss` passes the block's output through unchanged on the way forward. On the way back, it gives the fine a gradient of 1, which is exactly the gradient the fine would have got if it had been added to the loss. The loss that `fit` prints does not include the fine, and every other program of the capstone trains with the same loop as before.

**A thumb on the scale.** DeepSeek-V3 gives every expert a bias that is added to its score only when choosing. After each batch, the bias of every expert that got more than the average share goes down by a small step, and the bias of every other expert goes up. The weights are still computed from the scores without the bias, so the loss stays about the stories alone.

We use [Stage 4's rehearsal split](/ai/capstone/pre-training/#build-7-rehearse-and-pull-the-plug). Remove duplicate stories first. Fit the tokenizer on the 2,800 training stories alone, then encode the 200 separate validation stories with that fixed vocabulary. An older exercise included 27 validation stories in training. That made a good score harder to interpret. Even after removing exact copies we are testing new combinations within a familiar grammar.

Train each model for 300 updates with the same sequence of windows. Each update scores `32 × 48 = 1,536` targets. After training, measure loss on the same 128 validation windows. Each token makes two requests per block. The percentages below count requests, rounded to whole numbers. A perfectly even split is 12.5% per expert.

```text
   dense                  stores 115,584, uses 115,584: held-out loss 0.567
   8 experts, fine        stores 310,144, uses 116,608: held-out loss 0.568
    block 0:  10  13  13  12  15  12  12  12
    block 1:  12  13  12  13  13  13  13  11
   8 experts, bias        stores 310,144, uses 116,608: held-out loss 0.568
    block 0:  13  13  13  11  12  12  13  13
    block 1:  13  13  12  11  13  14  12  13
   8 experts, no balance  stores 310,144, uses 116,608: held-out loss 0.557
    block 0:   6   4  18  21   0  14  26  10
    block 1:  15   6  17   1  26   3  13  17
```

Read the traffic first. With either balancing method every displayed share lies between 10% and 15%. Without balancing, the busiest expert in the first block receives about 26%, while one rounds to 0%. A rounded zero need not mean the expert was never selected.

Now compare held-out losses. With seed 0, no balancing scored 0.557 against 0.567 for dense and 0.568 for each balancing method. That 0.010 advantage over dense is small. Changing the sampler or the documents can reverse the ranking. A load graph tells us where the requests went. Only the held-out predictions tell us how well the model used them. Before choosing a router, repeat with fresh seeds and check both loss and dropped requests. Step 8 shows why the larger run needs its own comparison.

**Does the ranking repeat?** Run `python experts.py rehearse --seed 1`. This comparison accepts only `--seed`. It changes the initial weights for all four models. The story split, training order and validation windows stay fixed.

| Initialisation | Dense | Fine | Bias | No balance |
| --- | --- | --- | --- | --- |
| Seed 0 | 0.567 | 0.568 | 0.568 | 0.557 |
| Seed 1 | 0.568 | 0.569 | 0.547 | 0.563 |

Subtract the unbalanced loss from the bias loss. The difference changes from +0.011 to −0.016. The winner really does change, even with a clean split. Two seeds are enough to expose that reversal. To recommend a method, compare more initialisations and independent data orders, and measure the time to reach a chosen loss.

### Step 5: Seats, so that a graphics chip can run every expert at once

The plain way to run experts is a loop. For each expert, find the tokens that chose it, multiply them through it, and add the results back to those tokens. It is correct, and on a graphics chip it is slow. Each expert is a separate small multiplication with a search in front of it, and the chip waits between them.

Large systems give every expert a fixed number of **seats** per batch instead: 1.25 times its fair share, a number called the **capacity factor**. Each token takes the next free seat of each expert it chose. Then all the experts run in one batched multiplication, a block of seats each, and the results go back to their tokens. A token that finds an expert full is **dropped** by that expert: it loses that expert's part of this block, and the residual stream carries it on unchanged. When testing, there are as many seats as tokens and nobody is dropped.

The rehearsal checks that the two ways compute the same thing (`the scores differ by 0.0e+00`). Their speed is another matter. On the graphics chip of the M1 Max, `python experts.py speed` measured these tokens a second of training, at the size of Stage 4:

| Model | Stores | Uses per token | Tokens a second |
| --- | --- | --- | --- |
| dense, Stage 4 | 5,364,992 | 5,364,992 | 89,536 |
| 8 experts of 340, a loop | 14,777,600 | 5,377,280 | 8,981 |
| 8 experts of 340, seats | 14,777,600 | 5,377,280 | 63,579 |
| 16 experts of 170, seats | 14,789,888 | 5,389,568 | 51,923 |
| dense with an MLP of 2,720: all those weights, used | 14,766,848 | 14,766,848 | 39,315 |

The seats are 7 times faster than the loop. They are still slower than the dense model that does the same multiplications, because sorting the tokens into seats and back is work too, and it grows with the number of experts. Keep that factor of 1.4 in mind. It decides Step 7.

### Step 6: The real run

Now the real thing: the stories, the tokenizer and the loop of Stage 4, 4,000 steps of 32 windows of 256 tokens, and the same batches for every model. Three models, three seeds each:

| Model | Stores | Uses per token | Held-out loss after 4,000 steps |
| --- | --- | --- | --- |
| dense, as in Stage 4 | 5,364,992 | 5,364,992 | 1.710 (1.716, 1.710, 1.704) |
| 8 experts of 340, 2 chosen, with the fine | 14,777,600 | 5,377,280 | 1.666 (1.676, 1.667, 1.655) |
| dense with an MLP of 2,720 | 14,766,848 | 14,766,848 | 1.629 (1.631, 1.625, 1.629) |

The mixture beats the dense model of its working size in every seed, by 0.044 on average, and the three seeds of each model lie within 0.020 of each other. The difference is not luck. It does not reach the dense model of its stored size, which does nearly three times the multiplications for each token: it closes 54% of the gap between the two.

That is the pattern the papers report at sizes ten thousand times larger. A mixture is better than a dense model that does the same work, and worse than a dense model with the same weights. What it is worth depends on what you pay for.

### Step 7: The same time, not the same steps

Step 6 was fair to the multiplications. It was not fair to the clock. Step 5 measured the mixture at 63,579 tokens a second against 89,536 for the dense model, so 4,000 steps of the mixture take as long as about 5,600 steps of the dense model. Give the dense model that time:

| Model | Steps | Held-out loss |
| --- | --- | --- |
| dense | 4,000 | 1.710 (1.716, 1.710, 1.704) |
| dense, for the time of the mixture | 5,600 | 1.646 (1.652, 1.647, 1.638) |
| 8 experts | 4,000 | 1.666 (1.676, 1.667, 1.655) |

Given the time, the dense model wins, in every seed: 1.646 against 1.666 on average. On this laptop the mixture saves multiplications, but the sorting into seats costs more time than they save, so at equal time it loses. Experts pay when a routed token costs nearly what a dense one does, which takes the kernels and the machines of Step 11, and when the run is long, which Step 11 also comes back to.

There is a second bill, in memory. The mixture holds 2.75 times the weights, and AdamW keeps two more numbers for each of them. At this size that is nothing. At the sizes of Step 11 it decides how many graphics cards you need.

### Step 8: Is balance worth its price on real stories?

Step 4 used two initialisations and a tiny grammar. Here are two seeds for each method on the larger story corpus, plus one trial with a bias moving ten times faster.

| Balance | Held-out loss | Busiest expert | Quietest expert | Requests dropped |
| --- | --- | --- | --- | --- |
| the fine (Step 6), seed 0 | 1.676 | 14.5% | 10.8% | 0.00% |
| the fine (Step 6), seed 1 | 1.667 | 15.5% | 10.9% | 0.07% |
| the bias, 0.001 a batch, seed 0 | 1.682 | 12.6% | 12.4% | 0.00% |
| the bias, 0.001 a batch, seed 1 | 1.664 | 12.6% | 12.4% | 0.00% |
| the bias, 0.01 a batch, seed 0 | 1.677 | 12.6% | 12.4% | 0.00% |
| none, seed 0 | 1.703 | 47.5% | 0.0% | 16.57% |
| none, seed 1 | 1.692 | 35.4% | 0.0% | 14.47% |

The busiest and the quietest are the extremes over the six blocks at the last check of training, in % of the requests of their block. A fair share is 12.5%, and "dropped" is the share of requests that found their expert's seats full in the last batch.

On these longer runs the unbalanced mixture had the highest loss. The [Mixture of Experts](/ai/frontier/mixture-of-experts/) lesson calls the concentration of requests on a few experts routing collapse. Here is the traffic on held-out text for the first seed.

```text
    block 0:  12  18   8  17  14   7  15   8
    block 1:  21   8   0  11   3  19  22  16
    block 2:   0  18  16  15  16  19   8   8
    block 3:  48  19   0   0   2   0   9  22
    block 4:  17   0  22   7  18  17   0  20
    block 5:   3  20  20   0  14   2  23  18
```

In the fourth block one expert takes nearly half of the requests and three get none. Eight of the 48 experts of the first seed, and ten of the second, got less than half a percent of their block, and a seventh to a sixth of all requests were dropped at every batch, because the favourites' seats were full. Its loss is the worst of the three ways, though still better than the dense model of Step 6 (1.710): a lopsided mixture still has more weights to use than the dense model.

The fine and the bias end level. The fine was better by 0.007 in the first seed and the bias by 0.003 in the second, a difference smaller than the spread between seeds. They differ in how they get there. The fine kept every expert between 10% and 16% of its block at every check of the run. The bias ended the most even of all, 12.4% to 12.6%, but at 0.001 a batch it took about 2,500 of the 4,000 steps to get there, and early in the run it dropped up to a tenth of the requests. DeepSeek-V3 nudged its biases by the same 0.001, over a run of very many more batches. A nudge ten times larger, 0.01 a batch, evened the traffic out within the first 500 steps, kept it within 12.3% to 12.7% from then on, and ended at 1.677 in its one seed, against 1.682 for 0.001 and 1.676 for the fine with the same seed.

### Step 9: Smaller experts, and one that every token uses

Large models moved from a few large experts to many small ones, and several put one expert beside the routed ones that every token uses. Two ways to spend the same middle of 2,720 and the same 680 for each token, two seeds each:

| Experts | Chosen | Uses per token | Held-out loss |
| --- | --- | --- | --- |
| 8 of 340 (Step 6) | 2 | 5,377,280 | 1.666 (1.676, 1.667, 1.655) |
| 16 of 170 | 4 | 5,389,568 | 1.652 (1.655, 1.649) |
| 14 of 170, and 1 of 340 that every token uses | 2 | 5,386,496 | 1.662 (1.661, 1.663) |

Both beat the eight experts of Step 6 in both seeds: the sixteen small experts by 0.020 on average, and the fourteen with a shared one by 0.010. Splitting the same weights finer helps here, as Krajewski and colleagues found at larger sizes, and their law says that the best split grows with the budget (Step 11). The price is on the clock again: sixteen experts trained at 51,923 tokens a second, where eight trained at 63,579 (Step 5), because each token now makes four requests instead of two, and they are sorted among twice as many experts. The shared expert helped here, where the authors of OLMoE found one slightly worse than none. Both differences are small, and so is this model.

### Step 10: What the experts learned

`python experts.py traffic --name e-moe-s0` prints each expert's share of the held-out tokens, and for one block the tokens that choose each expert first most reliably, among the tokens that occur at least 200 times in the 164,000 tokens it reads. In the first block the choice hardly depends on anything but the token:

```text
block 0: the tokens that choose each expert first most reliably
  expert 0: ' in' 100%  ' down' 100%  '.' 100%  '!' 100%  ' back' 100%  ' went' 100%
  expert 1: ' too' 100%  ' from' 100%  ' for' 100%  ' see' 100%  ' to' 100%  ' not' 100%
  expert 3: ' One' 100%  ' Spot' 100%  ' toys' 100%  ' dog' 100%  ' park' 100%  ' Sam' 100%
```

Of the 124 tokens that common, 84% go to the same first expert at least nine times in ten in the first block. The groups mean nothing a person would name. Three blocks further on, groups appear that a grammar book would recognise:

```text
block 3: the tokens that choose each expert first most reliably
  expert 2: ' toys' 100%  ' ball' 100%  ' boy' 100%  ' girl' 99%  ' them' 99%  ' toy' 98%
  expert 3: ' He' 100%  ' she' 99%  ' he' 99%  ' something' 98%  ' She' 96%  ' so' 95%
  expert 5: '<|end|>' 100%  '?' 100%  '!' 99%  ' named' 98%  '.' 97%  ' a' 92%
  expert 6: ' played' 99%  ' But' 98%  ' went' 97%  ' felt' 97%  ' go' 97%  ' looked' 96%
  expert 7: ' their' 100%  ' have' 99%  ' make' 98%  ' had' 96%  ' his' 94%  ' her' 88%
```

Nouns of play, pronouns, the ends of sentences, verbs in the past, words of having and owning. These are kinds of words, not subjects: nothing here is an expert on dogs or on the sea. And the deeper the block, the more the choice depends on the context: only 42% of the common tokens keep the same first expert nine times in ten in this block, and 27% in the last. Larger models look the same. The authors of OLMoE found experts that prefer certain kinds of text and certain kinds of token, and the [Mixture of Experts](/ai/frontier/mixture-of-experts/) page has the same finding from 2017. And the traffic stays fair while this happens: in this run every expert of every block got between 11% and 15% of the held-out tokens.

### Step 11: Where experts start to pay

Everything above is one size. Training the model of Step 6 took about 10<sup>15</sup> operations: 6 for each weight used and each token seen, times 5.4 million weights, times 33 million tokens. The studies that found experts worth their trouble worked from 10<sup>18</sup> up. Five things change on the way there, and each is something you have now measured in miniature.

**The run gets longer.** Krajewski and colleagues trained over a hundred models with experts, up to 3.7 billion weights, and fitted one law to them all: how the loss falls with the weights used for each token, the tokens seen, and the size of the experts. In their law a mixture needs more tokens than a dense model before its advantage shows, and then the advantage grows, so a short run can favour the dense model. With everything chosen well for the budget, a dense model needs 20 times the compute to match a mixture at 10<sup>20</sup> operations, and more than 40 times beyond 10<sup>25</sup>. Those large budgets are predictions of the law, not models anyone trained. They say from the other end what Step 7 found: at 10<sup>15</sup> we are at the bottom of the curve, where a mixture has little to give.

**The experts get smaller.** The same paper calls the dense model's middle divided by one expert's middle the **granularity**. Experts as large as the dense MLP, granularity 1, were the custom, and the law finds that almost never best. The best granularity grows with the budget, from 8 at the smallest budget of its table to 64 at the largest. Ours are 2 in Step 6 and 4 in Step 9. Two cautions come from the same paper, and you can see both on a laptop: small experts cost more in routing than a count of multiplications says, as Step 5 measured, and at a width of 256, the width of your model, granularity 64 made the loss worse.

**The experts move apart.** A model of hundreds of billions of weights fits on no single graphics card, so its experts are spread over many, which is called **expert parallelism**. At every block each token's vector travels to the cards that hold its experts and comes back, an exchange of every card with every other. The busiest expert now sets the pace of all the cards, which makes the balance of Step 4 a matter of speed, not only of quality. The Switch Transformer used the seats of Step 5 here, because then every card knows in advance how much it sends and receives. OLMoE and DeepSeek-V3 drop no token at all: they send batches of uneven size and rely on the balance to keep them close to even. DeepSeek-V3 adds a rule of its own, that the experts of one token may sit on at most four machines, which bounds the traffic between them.

**Precision becomes a danger.** The router's scores go through an exponential, which magnifies rounding errors, and the authors of the Switch Transformer found training unstable with the router in 16 bits. They compute the router in 32 bits even when everything else is in 16. OLMoE also adds the router z-loss of Take it further 4, which kept its training freer of sudden jumps in the loss at a cost of about 2% in speed. In 32 bits on one laptop, we needed neither.

**Memory sets the price, and for one user it can favour the mixture.** All the experts must be loaded, whichever a token chooses. The Mixture of Experts page explains why the largest mixtures live in data centres, and its Step 9 ends on the exception of a small one that fits into one machine. Here is why that exception holds for answering one person. Writing one token at a time, a model must read every weight it uses from memory for every token, and on a laptop that reading, not the arithmetic, sets the speed. A dense model of 20 billion weights stored in 4 bits reads 10 GB for every token: at the 400 GB a second of the M1 Max, at most 40 tokens a second. A mixture that stores 20 billion and uses 3.6 billion reads about a fifth of that, and can write about five times as fast, as long as all of it fits in memory. That is the design of gpt-oss-20b: its experts are stored in 4.25 bits a weight, and it runs in 16 GB.

| Model | Stores | Uses per token | Experts, chosen per token |
| --- | --- | --- | --- |
| your model of Step 6 | 14.8 million | 5.4 million | 8, 2 |
| OLMoE-1B-7B (2024) | 6.9 billion | 1.3 billion | 64, 8 |
| gpt-oss-20b (2025) | 20.9 billion | 3.6 billion | 32, 4 |
| Qwen3-30B-A3B (2025) | 30.5 billion | 3.3 billion | 128, 8 |
| DeepSeek-V3 (2024) | 671 billion | 37 billion | 256 and 1 shared, 8 |

The share used for each token falls as the models grow: 36% in yours, 19% in OLMoE, 11% in Qwen3-30B-A3B, 6% in DeepSeek-V3. Each step down that column is the argument of this page, made at a size where it pays.

If you had the machines, the program would need few new ideas. Give `--count` and `--chosen` the shapes of the table, with the experts' middle cut to keep the work for each token the same. Feed it far more of the corpus than the 300 megabytes of Stage 1, because a mixture needs the tokens. Keep the router in 32 bits and add the z-loss. And replace the seats by an exchange between cards, `torch.distributed.all_to_all_single`, with a kernel that multiplies batches of uneven size. None of that changes what the router, the fine, the bias and the seats do. You have built each of them.

## What people get wrong

- **"A model of 14.8 million weights."** It stores 14.8 million and uses 5.4 million for each token. Give both numbers, as the names of large models now do: "30B-A3B" stores 30 billion and uses 3.
- **"Each expert knows a subject."** Step 10: in the first block an expert serves a list of tokens, and further up a kind of word. None knows about dogs.
- **"Experts are free capacity."** They are cheaper per multiplication than the weights they add (Step 6). They are not free per second on a laptop (Step 7), and every expert needs memory whether a token uses it or not.
- **"Balance is about fairness."** A busy expert can run out of room while another receives almost no training signal. Compare the short rehearsal with the longer runs in Step 8 before deciding how much balancing to use.
- **"A dropped token is lost."** The skipped request removes one expert's contribution. The residual stream carries the token forward. Try the third experiment under “Break it on purpose”.
- **"A time is a time."** On a graphics chip, a clock read without waiting measures the queue. Ours said 930,574 tokens a second for a model that trains at 87,904.
- **"Experts are for data centres."** For training, yes. For one person on a laptop, the memory bandwidth favours a mixture that fits in memory (Step 11).

## Try it yourself

{% include viz.html type="experts-runs" %}

Every dot is one model trained on the stories of Stage 4 for 4,000 steps, one dot per seed. The traffic is that of the first seed, on held-out text.

1. Start with **8 experts, the fine**. How far from 12.5% do the busiest and the quietest expert get?
2. Choose **8 experts, no balance**. Which blocks have dark cells, and is its loss better or worse than with the fine?
3. Compare **the bias** with **the fine**. Which keeps the traffic closer to fair, and what does each cost in loss?
4. For every model, see where its dots sit between the two dense rows. Which closes most of the gap?
5. Look at **dense, given the time the experts took**. Does any model with experts beat it?

## Getting the data ready

- **Nothing new to collect.** The stories, the tokenizer and `train.bin` of Stage 4 are used as they are. That is the point: the only difference between the runs is the MLP.
- **Same batches for every model.** The batches come from the seed and the step, so a dense model and a model with experts with the same seed see the same tokens in the same order. A difference between them is the architecture's, not the luck of the batches. Different seeds then tell you how big a difference luck makes.
- **Same held-out windows.** `held_out` always reads the same windows of `val.bin`, as in Stage 4, so two losses can be compared to the third decimal.
- **Compare at equal steps and at equal time.** Equal steps means equal multiplications, the measure of most papers. Equal time is the measure of your evening. Step 7 shows that they can disagree.
- **Log the traffic, not only the loss.** The busiest and quietest share and the share of dropped tokens are in every line that `train` prints, and in the log it writes. A collapse shows there long before it shows in the loss.

## Build it by hand

Save <a href="/assets/labs/llm/experts.py" download>experts.py</a> alongside [the four files from Stage 4](/ai/capstone/pre-training/#build-it-by-hand). If you saved them earlier, refresh <a href="/assets/labs/llm/train.py" download>train.py</a> too. Both rehearsals now call the same `rehearsal_data` function.

If you type it yourself, begin with its imports. The last ones bring in what you wrote in the earlier stages.

```python
import argparse
import json
import math
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from model import DEVICE, Attention, RMSNorm, Size, TinyLLM
from tokenizer import Tokenizer, numbers
from train import fit, held_out, rehearsal_data, windows
```

### Build 1: All the experts of a block in two tensors

```python
@dataclass
class Plan:
    count: int = 8            # experts in every block
    chosen: int = 2           # experts that each token is sent to
    hidden: int = 340         # the middle of one expert. The dense model has 680, so two experts do the work of its MLP
    shared: int = 0           # the middle of an expert that every token passes through, or 0 for none
    balance: str = "loss"     # "loss": a fine for uneven traffic. "bias": a thumb on the scale. "none": nothing
    nudge: float = 1e-3       # for "bias": how far a bias moves after each batch
    seats: float = 1.25       # in training, each expert takes this many times its fair share of tokens. 0: a loop, no limit
```

```python
class ExpertBlock(nn.Module):
    """The block of Stage 3, with its MLP split into experts and a router in front of them. Attention is unchanged."""
    def __init__(self, s: Size, plan: Plan):
        super().__init__()
        self.plan = plan
        self.norm1, self.norm2, self.attention = RMSNorm(s.dim), RMSNorm(s.dim), Attention(s)
        self.router = nn.Linear(s.dim, plan.count, bias=False)
        self.up = nn.Parameter(torch.empty(plan.count, s.dim, 2 * plan.hidden))    # the experts' matrices, one above
        self.down = nn.Parameter(torch.empty(plan.count, plan.hidden, s.dim))      # the other, so that all can run at once
        self.shared = Expert(s.dim, plan.shared) if plan.shared else None
        self.register_buffer("bias", torch.zeros(plan.count))                      # moved by counting, not by gradients
        self.register_buffer("traffic", torch.zeros(plan.count), persistent=False)  # tokens received, until read
        self.last, self.dropped = None, 0.0                       # the experts chosen in the last call, the share dropped

    def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor, cache: dict | None = None) -> torch.Tensor:
        x = x + self.attention(self.norm1(x), cos, sin, cache)
        return x + self.mix(self.norm2(x))

    def expert(self, i: int, x: torch.Tensor) -> torch.Tensor:
        gate, value = (x @ self.up[i]).chunk(2, -1)
        return (F.silu(gate) * value) @ self.down[i]
```

Attention and the two norms are those of Stage 3. The MLP is gone, and in its place are a router and the matrices of all the experts, kept as two tensors with the expert first: `up` has the shape 8 × 256 × 680 and `down` 8 × 340 × 256. A list of eight small modules would work too. One tensor is what lets Build 3 run all of them in a single multiplication. `expert(i, x)` is the SwiGLU of Stage 3 with the matrices of expert `i`.

`bias` is a buffer and not a parameter. It is saved with the model, and no gradient and no optimiser ever touches it. `traffic` counts the tokens each expert receives until somebody reads it, and it is not saved.

### Build 2: The plain way, one expert after another

```python
    def loop(self, flat: torch.Tensor, chosen: torch.Tensor, weights: torch.Tensor) -> torch.Tensor:
        """The plain way: for each expert, find its tokens and run it on them. Correct, and slow on a graphics card."""
        out = torch.zeros_like(flat)
        for i in range(self.plan.count):
            token, slot = torch.where(chosen == i)                 # the tokens that chose this expert
            if len(token):                                         # an expert that nobody chose is not run at all
                out.index_add_(0, token, (weights[token, slot, None] * self.expert(i, flat[token])).to(out.dtype))
        return out
```

`chosen` holds, for each token, the numbers of its two experts, and `weights` their two weights. `torch.where(chosen == i)` gives every token that chose expert `i`, and in which slot: as its first choice or its second. `index_add_` adds each result to its own token. This is the version to read first, and the one to test the fast version against.

### Build 3: Seats, and one multiplication for all the experts

```python
    def seated(self, flat: torch.Tensor, chosen: torch.Tensor, weights: torch.Tensor) -> torch.Tensor:
        """The way large systems do it: every expert has a fixed number of seats, all experts run in one multiplication,
        and a token that finds its expert full is dropped. The residual stream carries it past this MLP unchanged."""
        n, k, count = len(flat), self.plan.chosen, self.plan.count
        room = math.ceil(self.plan.seats * n * k / count) if self.training else n     # when testing, nobody is dropped
        expert = chosen.flatten()                                  # the n·k requests, in token order
        token = torch.arange(n, device=flat.device).repeat_interleave(k)
        seat = (F.one_hot(expert, count).cumsum(0) - 1).gather(1, expert[:, None]).squeeze(1)    # place in its queue
        kept = seat < room
        seat = torch.where(kept, seat, room)                       # the dropped share one extra seat, which is ignored
        queue = flat.new_zeros(count, room + 1, flat.shape[1])
        queue[expert, seat] = flat[token]
        gate, value = torch.bmm(queue, self.up.to(flat.dtype)).chunk(2, -1)
        done = torch.bmm(F.silu(gate) * value, self.down.to(flat.dtype))
        self.dropped = 1 - kept.float().mean()
        return flat.new_zeros(flat.shape).index_add_(0, token, done[expert, seat] * (weights.flatten() * kept)[:, None].to(flat.dtype))
```

A batch of 32 windows of 256 tokens has 8,192 tokens and 16,384 requests, two per token. With 8 experts the fair share is 2,048 requests each, and an expert has `room` for 1.25 times that: 2,560 seats.

The one line that needs a second look is the seat. `F.one_hot(expert, count)` turns every request into a row with a single 1, in the column of its expert. The running sum down the rows, `cumsum(0)`, counts in each column how many requests for that expert have come so far, so the count in a request's own column, minus one, is its place in its expert's queue. No loop, and no sorting.

Requests past the room all get seat number `room`, one extra seat that is computed and then ignored, because their weight is multiplied by `kept`, which is 0 for them. The queue holds every expert's seats, 8 × 2,561 vectors, and `torch.bmm` multiplies all eight experts at once. Empty seats are zeros, and the chip multiplies them anyway: in a batch with uneven traffic, part of the work is wasted, the price of doing everything in one go.

### Build 4: The router, and the fine that reaches the loss

```python
class AddToLoss(torch.autograd.Function):
    """Hand x on unchanged. On the way back, also give `fine` a gradient of 1, as if it had been added to the loss.

    This is how the fine reaches the router without a change to the training loop of Stage 4.
    """
    @staticmethod
    def forward(ctx, x: torch.Tensor, fine: torch.Tensor) -> torch.Tensor:
        ctx.save_for_backward(fine)
        return x

    @staticmethod
    def backward(ctx, grad: torch.Tensor):
        (fine,) = ctx.saved_tensors
        return grad, torch.ones_like(fine)
```

```python
    def mix(self, x: torch.Tensor) -> torch.Tensor:
        flat = x.flatten(0, 1)                                     # the router decides for each token on its own
        scores = self.router(flat).float()                         # one score for each expert
        chosen = (scores + self.bias).topk(self.plan.chosen, -1).indices    # the bias changes the choice, nothing else
        weights = F.softmax(scores.gather(-1, chosen), -1)         # the mixing weights, from the scores of the chosen
        out = (self.seated if self.plan.seats else self.loop)(flat, chosen, weights)
        if self.shared is not None:
            out = out + self.shared(flat)
        counts = F.one_hot(chosen, self.plan.count).sum((0, 1)).float()
        self.traffic += counts
        self.last = chosen
        if self.training and torch.is_grad_enabled():
            if self.plan.balance == "bias":                        # after each batch, the busy are made less attractive
                self.bias += self.plan.nudge * torch.sign(counts.mean() - counts)
            elif self.plan.balance == "loss":
                share = counts / counts.sum()                      # what each expert got. A count: it has no slope
                liking = F.softmax(scores, -1).mean(0)             # how much the router wanted each one. This has one
                out = AddToLoss.apply(out, 0.01 * self.plan.count * (share * liking).sum())
        return out.view_as(x)
```

The router works on each token alone, so the batch is flattened to one long list of vectors. Its scores are computed in 32-bit numbers even when the rest of the model runs in 16 (`--half`), as the Switch Transformer recommends: a choice between experts that flips with the last bit of a score makes training unstable.

Why does `AddToLoss` work? The gradient of a sum is the sum of the gradients. If the loss were `stories + fine`, every weight would get the gradient of `stories` plus the gradient of `fine`, and the fine's own gradient with respect to itself would be 1. `backward` returns exactly that: the gradient of `stories` handed on unchanged through `x`, and a 1 for `fine`. Autograd does the rest, through `liking` into the router.

The bias needs no such trick. It is moved by counting, once a batch, in the line above.

### Build 5: The model, and its two sizes

```python
class TinyMoE(TinyLLM):
    """The model of Stage 3 with expert blocks. Everything else is inherited, the cache and `generate` included."""
    def __init__(self, s: Size, plan: Plan):
        super().__init__(s)
        self.plan = plan
        self.blocks = nn.ModuleList(ExpertBlock(s, plan) for _ in range(s.depth))
        for name, p in self.blocks.named_parameters():             # the same start as the blocks of Stage 3
            if p.ndim > 1:
                last = name.endswith(("out.weight", "down.weight", ".down"))
                nn.init.normal_(p, std=0.02 / math.sqrt(2 * s.depth) if last else 0.02)


def weights(model: TinyLLM) -> dict[str, int]:
    """Two sizes: the weights that must be in memory, and the weights that one token is multiplied through."""
    stored = sum(p.numel() for p in model.parameters())
    if not isinstance(model, TinyMoE):
        return {"stored": stored, "used": stored}
    block = model.blocks[0]
    one = (block.up.numel() + block.down.numel()) // model.plan.count
    return {"stored": stored, "used": stored - len(model.blocks) * (model.plan.count - model.plan.chosen) * one}
```

`TinyMoE` is the `TinyLLM` of Stage 3 with its blocks replaced, so `generate`, the cache and the tied table of token vectors come for free, and so do `fit`, `held_out` and the save points of Stage 4. The new blocks start from the same random weights as the old ones would: small, and smaller still for the matrices whose output is added to the residual stream.

`weights` gives the two sizes of Step 2. The weights used by one token are the stored ones minus the experts it does not use.

### Build 6: Count the traffic, and time honestly

```python
def read_traffic(model: TinyMoE) -> list[list[float]]:
    """Each expert's share of the traffic since the last reading, block by block, in percent. Then start counting again."""
    out = [(100 * b.traffic / b.traffic.sum().clamp(min=1)).tolist() for b in model.blocks]
    for b in model.blocks:
        b.traffic.zero_()
    return out
```

```python
def sync() -> None:
    """Wait for the graphics card. Its work is queued, so a clock read without this times the queueing."""
    if DEVICE == "cuda":
        torch.cuda.synchronize()
    elif DEVICE == "mps":
        torch.mps.synchronize()


def speed(model: TinyLLM, batch: int = 32, steps: int = 6, half: bool = False) -> float:
    """Tokens a second of real training steps on random tokens: forward, backward, update."""
    opt, took, s = torch.optim.AdamW(model.parameters(), 1e-3), [], model.size
    for _ in range(steps + 2):
        x = torch.randint(0, s.vocab, (batch, s.context + 1), device=DEVICE)
        sync()
        start = time.perf_counter()
        with torch.autocast(DEVICE, torch.bfloat16, enabled=half):
            loss = F.cross_entropy(model(x[:, :-1]).float().flatten(0, 1), x[:, 1:].flatten())
        loss.backward()
        opt.step()
        opt.zero_grad(set_to_none=True)
        sync()
        took.append(time.perf_counter() - start)
    return batch * s.context / sorted(took[2:])[len(took[2:]) // 2]       # two warm-up steps are left out
```

A graphics chip works through a queue. A line of Python that multiplies two tensors only puts the multiplication in the queue and returns at once. A clock read after it measures how fast Python can queue work, which is not what you want to know. `sync()` waits until the queue is empty, before the clock starts and before it stops. Leave it out and the speeds come out several times too high on a graphics chip, and right on a processor, which computes as it goes. `budget.py` of Stage 0 waited for NVIDIA chips only, and on an Apple chip it reported 930,574 tokens a second for the size m that really trains at 87,904. It waits for both now.

The median of six steps is used, after two that are thrown away: the first steps of a run are slow, because the chip is still preparing its kernels.

### Check it

```text
1. one expert that is always chosen, with the MLP of a Stage 3 block: the scores differ by 0.0e+00
2. the size m of Stage 3, with its MLP of 680 cut into experts in three ways:
    8 experts of 340, 2 chosen: stores 14,777,600, uses 5,377,280 per token, 28 different pairs
   16 experts of 170, 4 chosen: stores 14,789,888, uses 5,389,568 per token, 1,820 different pairs or sets
   32 experts of  85, 8 chosen: stores 14,814,464, uses 5,414,144 per token, 10,518,300 different pairs or sets
   the dense model: stores and uses 5,364,992
3. expert 3 of the first block was chosen by no token. Its largest gradient: 0.0. Its row of the router: 0.0. Expert 2, beside it: 1.9e-03
4. the experts run one after another, and all at once in seats: the scores differ by 0.0e+00
5. made-up stories, seed 0, 300 steps each. Traffic: each expert's share in percent, block by block (a fair share is 12.5)
  step 300  train 0.954  seconds 13
   dense                  stores 115,584, uses 115,584: held-out loss 0.567
  step 300  train 1.011  seconds 15
   8 experts, fine        stores 310,144, uses 116,608: held-out loss 0.568
    block 0:  10  13  13  12  15  12  12  12
    block 1:  12  13  12  13  13  13  13  11
  step 300  train 0.9893  seconds 18
   8 experts, bias        stores 310,144, uses 116,608: held-out loss 0.568
    block 0:  13  13  13  11  12  12  13  13
    block 1:  13  13  12  11  13  14  12  13
  step 300  train 0.9936  seconds 13
   8 experts, no balance  stores 310,144, uses 116,608: held-out loss 0.557
    block 0:   6   4  18  21   0  14  26  10
    block 1:  15   6  17   1  26   3  13  17
```

These are CPU measurements with PyTorch 2.16.0, one thread and seed 0. Different devices and reduction orders can change which experts win close routing decisions. Compare runs on one setup and keep the seed, data and code versions with your results. The times are examples.

**Break it on purpose.**

1. In `AddToLoss.backward` return `grad, torch.zeros_like(fine)`. The balancing term now sends no gradient to the router. With the same batches and starting weights the model matched the unbalanced run, including the 0.557 loss and both rows of traffic. Restore the original line before the next trial.
2. In `mix` replace `torch.sign(counts.mean() - counts)` with `(counts.mean() - counts)`. A difference of 300 requests now moves the bias by 3 instead of 0.01. On validation the first block routed `50 0 50 0 0 0 0 0` percent of requests to its eight experts. Only two received any. Loss was 0.544 even with this collapse. A low loss on one small problem can hide unused capacity. Restore the sign.
3. Give each expert half its fair share of seats with `Plan(8, 2, 84, balance="loss", seats=0.5)`. Print `[float(b.dropped) for b in model.blocks]` immediately after `fit` for this mixture, before validation resets the counters. In the final training batch both blocks dropped 50% of requests. Held-out loss moved from 0.568 to 0.555. Evaluation allows every request through. One seed cannot establish that dropping requests helps.
4. Leave out `sync()` in `speed` and run `python experts.py speed` on a graphics chip. Without the wait, the dense model reports 854,516 tokens a second, nearly ten times what it trains at, and the rows change order: sixteen experts now look faster than eight, and the large dense model faster than both. Only the loop stays near its real speed, because `torch.where` must wait for the chip to learn how many tokens each expert has. A graphics chip queues its work, and a clock read without waiting times the queue.

### Take it further

1. **Start from Stage 4.** Copy the MLP of each block of `base.pt` into every expert, cutting each expert's middle at random from the 680, and train 1,000 steps. Is the copy ahead of a model with experts trained from nothing, at the same total number of steps? OLMoE found that the copy is ahead early and is overtaken later.
2. **One expert per token**, as in the Switch Transformer: `--count 8 --chosen 1 --hidden 680`. With one expert chosen, the softmax over one score is always 1, so the router learns nothing from the stories. Change `weights` to a softmax over all the scores, taken at the chosen expert, and compare.
3. **Fewer seats.** Train with `seats=1.0` and with `seats=2.0`. Plot the share of dropped tokens against the held-out loss. How far can the seats shrink before the loss notices? (In the rehearsal, seed 0 and 300 steps, the loss did not notice at all. With 2.0 seats the fine mixture dropped nothing, with 1.0 seats its two blocks dropped 1.6% and 3.1% of the requests of the final training batch, and both ended at 0.568, as the 1.25 seats of the program do. With 0.5 seats, in Break it on purpose 3, half were dropped and the loss fell to 0.555. A problem this small cannot tell.)
4. **The router z-loss.** OLMoE adds 0.001 times the mean square of the logarithm of the sum of the exponentiated scores, which keeps the scores from growing large. Add it with `AddToLoss`, as the fine is added, and watch the size of the router's scores with and without it.
5. **Experts that choose.** In expert choice routing, every expert takes its top tokens instead of every token taking its top experts. Traffic is even by construction. Write `seated` for that, and find out what happens to a token that no expert wants.

<details class="check" markdown="1">
<summary>How to run item 3</summary>

In `rehearse`, replace `Plan(8, 2, 84, balance="loss")` by `Plan(8, 2, 84, balance="loss", seats=1.0)`, and then by `seats=2.0`. To see what the fine mixture dropped, put these two lines right after `fit`, before validation resets the counters, as in Break it on purpose 3. `python experts.py` then prints them above the line of "8 experts, fine".

```python
        if plan and plan.balance == "loss":
            print("dropped", [float(b.dropped) for b in model.blocks])
```

</details>

## In code

<div class="code-tabs">
<div class="tab-panel" data-lang="pseudocode" markdown="1">

```text
a block with experts:
    x      = x + attention(norm(x))              unchanged from Stage 3
    scores = router(norm(x))                     one score per expert, per token
    chosen = top k of (scores + bias)            the bias changes the choice only
    w      = softmax(scores of the chosen)
    x      = x + sum over the chosen: w · expert(norm(x))

running the experts:
    every expert gets 1.25 × its fair share of seats in this batch
    each token takes the next free seat of each expert it chose, or is dropped
    all experts run in one batched multiplication
    the results go back to their tokens, weighted; an expert that dropped a token adds nothing to it

keeping the traffic even, one of:
    the fine:  add 0.01 × count × sum(share · average router probability) to the loss
    the bias:  after each batch, move every expert's bias a notch against its traffic

measuring:
    held-out loss at the same steps, and at the same time on this machine
    traffic per expert and block, and the share of dropped tokens
    stored weights and weights used per token
    several seeds before believing a difference
```

</div>
<div class="tab-panel" data-lang="python" markdown="1">

```python
"""Stage 10 of the capstone: mixture of experts. Split the MLP of every block into experts, put a router in front,
and measure what that buys at the size of a laptop.

    python experts.py                 rehearsal: three checks, then a dense model against three with experts (a minute)
    python experts.py rehearse --seed 1   change the starting weights while holding the windows fixed
    python experts.py train           pre-train a model with experts on train.bin, as Stage 4 did. The same command
                                      continues after a stop. --count 8 --chosen 2 --hidden 340 --balance loss|bias|none
    python experts.py traffic         the share of tokens each expert gets, block by block, and the tokens it gets most
    python experts.py speed           tokens a second of a dense model and of models with experts, on this machine
"""
import argparse
import json
import math
import time
from dataclasses import asdict, dataclass
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

from model import DEVICE, Attention, RMSNorm, Size, TinyLLM
from tokenizer import Tokenizer, numbers
from train import fit, held_out, rehearsal_data, windows


@dataclass
class Plan:
    count: int = 8            # experts in every block
    chosen: int = 2           # experts that each token is sent to
    hidden: int = 340         # the middle of one expert. The dense model has 680, so two experts do the work of its MLP
    shared: int = 0           # the middle of an expert that every token passes through, or 0 for none
    balance: str = "loss"     # "loss": a fine for uneven traffic. "bias": a thumb on the scale. "none": nothing
    nudge: float = 1e-3       # for "bias": how far a bias moves after each batch
    seats: float = 1.25       # in training, each expert takes this many times its fair share of tokens. 0: a loop, no limit


class Expert(nn.Module):
    """One small MLP: the SwiGLU of Stage 3, with a middle of its own size. The shared expert is one of these."""
    def __init__(self, dim: int, hidden: int):
        super().__init__()
        self.up, self.down = nn.Linear(dim, 2 * hidden, bias=False), nn.Linear(hidden, dim, bias=False)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        gate, value = self.up(x).chunk(2, -1)
        return self.down(F.silu(gate) * value)


class AddToLoss(torch.autograd.Function):
    """Hand x on unchanged. On the way back, also give `fine` a gradient of 1, as if it had been added to the loss.

    This is how the fine reaches the router without a change to the training loop of Stage 4.
    """
    @staticmethod
    def forward(ctx, x: torch.Tensor, fine: torch.Tensor) -> torch.Tensor:
        ctx.save_for_backward(fine)
        return x

    @staticmethod
    def backward(ctx, grad: torch.Tensor):
        (fine,) = ctx.saved_tensors
        return grad, torch.ones_like(fine)


class ExpertBlock(nn.Module):
    """The block of Stage 3, with its MLP split into experts and a router in front of them. Attention is unchanged."""
    def __init__(self, s: Size, plan: Plan):
        super().__init__()
        self.plan = plan
        self.norm1, self.norm2, self.attention = RMSNorm(s.dim), RMSNorm(s.dim), Attention(s)
        self.router = nn.Linear(s.dim, plan.count, bias=False)
        self.up = nn.Parameter(torch.empty(plan.count, s.dim, 2 * plan.hidden))    # the experts' matrices, one above
        self.down = nn.Parameter(torch.empty(plan.count, plan.hidden, s.dim))      # the other, so that all can run at once
        self.shared = Expert(s.dim, plan.shared) if plan.shared else None
        self.register_buffer("bias", torch.zeros(plan.count))                      # moved by counting, not by gradients
        self.register_buffer("traffic", torch.zeros(plan.count), persistent=False)  # tokens received, until read
        self.last, self.dropped = None, 0.0                       # the experts chosen in the last call, the share dropped

    def forward(self, x: torch.Tensor, cos: torch.Tensor, sin: torch.Tensor, cache: dict | None = None) -> torch.Tensor:
        x = x + self.attention(self.norm1(x), cos, sin, cache)
        return x + self.mix(self.norm2(x))

    def expert(self, i: int, x: torch.Tensor) -> torch.Tensor:
        gate, value = (x @ self.up[i]).chunk(2, -1)
        return (F.silu(gate) * value) @ self.down[i]

    def loop(self, flat: torch.Tensor, chosen: torch.Tensor, weights: torch.Tensor) -> torch.Tensor:
        """The plain way: for each expert, find its tokens and run it on them. Correct, and slow on a graphics card."""
        out = torch.zeros_like(flat)
        for i in range(self.plan.count):
            token, slot = torch.where(chosen == i)                 # the tokens that chose this expert
            if len(token):                                         # an expert that nobody chose is not run at all
                out.index_add_(0, token, (weights[token, slot, None] * self.expert(i, flat[token])).to(out.dtype))
        return out

    def seated(self, flat: torch.Tensor, chosen: torch.Tensor, weights: torch.Tensor) -> torch.Tensor:
        """The way large systems do it: every expert has a fixed number of seats, all experts run in one multiplication,
        and a token that finds its expert full is dropped. The residual stream carries it past this MLP unchanged."""
        n, k, count = len(flat), self.plan.chosen, self.plan.count
        room = math.ceil(self.plan.seats * n * k / count) if self.training else n     # when testing, nobody is dropped
        expert = chosen.flatten()                                  # the n·k requests, in token order
        token = torch.arange(n, device=flat.device).repeat_interleave(k)
        seat = (F.one_hot(expert, count).cumsum(0) - 1).gather(1, expert[:, None]).squeeze(1)    # place in its queue
        kept = seat < room
        seat = torch.where(kept, seat, room)                       # the dropped share one extra seat, which is ignored
        queue = flat.new_zeros(count, room + 1, flat.shape[1])
        queue[expert, seat] = flat[token]
        gate, value = torch.bmm(queue, self.up.to(flat.dtype)).chunk(2, -1)
        done = torch.bmm(F.silu(gate) * value, self.down.to(flat.dtype))
        self.dropped = 1 - kept.float().mean()
        return flat.new_zeros(flat.shape).index_add_(0, token, done[expert, seat] * (weights.flatten() * kept)[:, None].to(flat.dtype))

    def mix(self, x: torch.Tensor) -> torch.Tensor:
        flat = x.flatten(0, 1)                                     # the router decides for each token on its own
        scores = self.router(flat).float()                         # one score for each expert
        chosen = (scores + self.bias).topk(self.plan.chosen, -1).indices    # the bias changes the choice, nothing else
        weights = F.softmax(scores.gather(-1, chosen), -1)         # the mixing weights, from the scores of the chosen
        out = (self.seated if self.plan.seats else self.loop)(flat, chosen, weights)
        if self.shared is not None:
            out = out + self.shared(flat)
        counts = F.one_hot(chosen, self.plan.count).sum((0, 1)).float()
        self.traffic += counts
        self.last = chosen
        if self.training and torch.is_grad_enabled():
            if self.plan.balance == "bias":                        # after each batch, the busy are made less attractive
                self.bias += self.plan.nudge * torch.sign(counts.mean() - counts)
            elif self.plan.balance == "loss":
                share = counts / counts.sum()                      # what each expert got. A count: it has no slope
                liking = F.softmax(scores, -1).mean(0)             # how much the router wanted each one. This has one
                out = AddToLoss.apply(out, 0.01 * self.plan.count * (share * liking).sum())
        return out.view_as(x)


class TinyMoE(TinyLLM):
    """The model of Stage 3 with expert blocks. Everything else is inherited, the cache and `generate` included."""
    def __init__(self, s: Size, plan: Plan):
        super().__init__(s)
        self.plan = plan
        self.blocks = nn.ModuleList(ExpertBlock(s, plan) for _ in range(s.depth))
        for name, p in self.blocks.named_parameters():             # the same start as the blocks of Stage 3
            if p.ndim > 1:
                last = name.endswith(("out.weight", "down.weight", ".down"))
                nn.init.normal_(p, std=0.02 / math.sqrt(2 * s.depth) if last else 0.02)


def weights(model: TinyLLM) -> dict[str, int]:
    """Two sizes: the weights that must be in memory, and the weights that one token is multiplied through."""
    stored = sum(p.numel() for p in model.parameters())
    if not isinstance(model, TinyMoE):
        return {"stored": stored, "used": stored}
    block = model.blocks[0]
    one = (block.up.numel() + block.down.numel()) // model.plan.count
    return {"stored": stored, "used": stored - len(model.blocks) * (model.plan.count - model.plan.chosen) * one}


def open_model(point: Path) -> TinyLLM:
    """A save point of Stage 4 or of this stage. weights_only, as always: the file cannot run code."""
    kept = torch.load(point, map_location=DEVICE, weights_only=True)
    size = Size(**kept["size"])
    model = TinyMoE(size, Plan(**kept["plan"])) if "plan" in kept else TinyLLM(size)
    model.to(DEVICE).load_state_dict(kept["model"])
    return model.eval()


def read_traffic(model: TinyMoE) -> list[list[float]]:
    """Each expert's share of the traffic since the last reading, block by block, in percent. Then start counting again."""
    out = [(100 * b.traffic / b.traffic.sum().clamp(min=1)).tolist() for b in model.blocks]
    for b in model.blocks:
        b.traffic.zero_()
    return out


@torch.no_grad()
def favourites(model: TinyMoE, tok: Tokenizer, data: np.ndarray, block: int, batches: int = 20, least: int = 200) -> list:
    """For each expert of one block, the tokens that pick it first most reliably: of all the times a token occurs,
    the share in which this expert was its first choice. Only tokens that occur at least `least` times."""
    model.eval()
    seen = np.zeros(tok.size)
    first = np.zeros((model.plan.count, tok.size))
    for i in range(batches):
        x = windows(data, 32, model.size.context, (77, i))[0]
        model(x)
        ids, top = x.flatten().cpu().numpy(), model.blocks[block].last[:, 0].cpu().numpy()
        np.add.at(seen, ids, 1)
        np.add.at(first, (top, ids), 1)
    read_traffic(model)
    share = first / np.maximum(seen, 1)
    share[:, seen < least] = 0
    return [[(tok.decode([int(t)]), round(100 * share[e, t])) for t in np.argsort(-share[e])[:6] if share[e, t] >= 0.005]
            for e in range(len(share))]


def sync() -> None:
    """Wait for the graphics card. Its work is queued, so a clock read without this times the queueing."""
    if DEVICE == "cuda":
        torch.cuda.synchronize()
    elif DEVICE == "mps":
        torch.mps.synchronize()


def speed(model: TinyLLM, batch: int = 32, steps: int = 6, half: bool = False) -> float:
    """Tokens a second of real training steps on random tokens: forward, backward, update."""
    opt, took, s = torch.optim.AdamW(model.parameters(), 1e-3), [], model.size
    for _ in range(steps + 2):
        x = torch.randint(0, s.vocab, (batch, s.context + 1), device=DEVICE)
        sync()
        start = time.perf_counter()
        with torch.autocast(DEVICE, torch.bfloat16, enabled=half):
            loss = F.cross_entropy(model(x[:, :-1]).float().flatten(0, 1), x[:, 1:].flatten())
        loss.backward()
        opt.step()
        opt.zero_grad(set_to_none=True)
        sync()
        took.append(time.perf_counter() - start)
    return batch * s.context / sorted(took[2:])[len(took[2:]) // 2]       # two warm-up steps are left out


def table(rows: list[list[float]]) -> str:
    return "\n".join(f"    block {i}: " + " ".join(f"{v:3.0f}" for v in row) for i, row in enumerate(rows))


def rehearse(seed: int = 0) -> None:
    torch.manual_seed(0)
    s = Size(vocab=300, dim=64, depth=2, heads=4, kv_heads=2, context=32)
    hidden = 8 * round(s.dim * 8 / 3 / 8)
    dense, one = TinyLLM(s).eval(), TinyMoE(s, Plan(count=1, chosen=1, hidden=hidden, balance="none")).eval()
    state = dense.state_dict()
    for i in range(s.depth):                                       # each block's MLP becomes its only expert
        state[f"blocks.{i}.up"] = state.pop(f"blocks.{i}.up.weight").T[None]      # a Linear keeps its matrix the
        state[f"blocks.{i}.down"] = state.pop(f"blocks.{i}.down.weight").T[None]  # other way round
    one.load_state_dict(state, strict=False)                       # the router stays random: with one expert it cannot matter
    x = torch.randint(0, s.vocab, (2, 32))
    gap = (one(x) - dense(x)).abs().max().item()
    print(f"1. one expert that is always chosen, with the MLP of a Stage 3 block: the scores differ by {gap:.1e}")
    assert gap < 1e-5

    m = Size()
    print("2. the size m of Stage 3, with its MLP of 680 cut into experts in three ways:")
    for count, chosen, middle in ((8, 2, 340), (16, 4, 170), (32, 8, 85)):
        w = weights(TinyMoE(m, Plan(count, chosen, middle)))
        print(f"   {count:2} experts of {middle:3}, {chosen} chosen: stores {w['stored']:,}, uses {w['used']:,} per token, "
              f"{math.comb(count, chosen):,} different pairs" + ("" if chosen == 2 else " or sets"))
    print(f"   the dense model: stores and uses {weights(TinyLLM(m))['stored']:,}")

    moe = TinyMoE(s, Plan(count=4, chosen=2, hidden=hidden // 2, balance="none"))
    block = moe.blocks[0]
    with torch.no_grad():
        block.bias[3] = -1e9                                       # no token can choose expert 3 of the first block
    F.cross_entropy(moe(x[:, :-1]).flatten(0, 1), x[:, 1:].flatten()).backward()
    unused, beside = block.up.grad[3].abs().max().item(), block.up.grad[2].abs().max().item()
    row = block.router.weight.grad[3].abs().max().item()
    print(f"3. expert 3 of the first block was chosen by no token. Its largest gradient: {unused}. Its row of the router: "
          f"{row}. Expert 2, beside it: {beside:.1e}")
    assert unused == 0 and row == 0
    moe.eval()
    with torch.no_grad():
        by_seats = moe(x)
        block.plan.seats = 0
        by_loop = moe(x)
        block.plan.seats = 1.25
    print(f"4. the experts run one after another, and all at once in seats: the scores differ by "
          f"{(by_seats - by_loop).abs().max().item():.1e}")
    assert torch.allclose(by_seats, by_loop, atol=1e-5)

    tok, training, validation = rehearsal_data()
    data, val = numbers(tok, training), numbers(tok, validation)
    size = Size(vocab=tok.size, dim=64, depth=2, heads=4, kv_heads=2, context=48)
    ways = {"dense": None, "8 experts, fine": Plan(8, 2, 84, balance="loss"),
            "8 experts, bias": Plan(8, 2, 84, balance="bias", nudge=1e-2), "8 experts, no balance": Plan(8, 2, 84, balance="none")}
    print(f"5. made-up stories, seed {seed}, 300 steps each. Traffic: each expert's share in percent, block by block (a fair share is 12.5)")
    ends = {}
    for name, plan in ways.items():
        torch.manual_seed(seed)
        model = (TinyLLM(size) if plan is None else TinyMoE(size, plan)).to(DEVICE)
        fit(model, lambda step: windows(data, 32, size.context, (0, step)), 300, 1e-2, every=300, warm=30)
        w = weights(model)
        ends[name] = held_out(model, val, size.context, 4, 32)
        print(f"   {name:22} stores {w['stored']:,}, uses {w['used']:,}: held-out loss {ends[name]:.3f}")
        if plan:
            read_traffic(model)
            held_out(model, val, size.context, 4, 32)
            print(table(read_traffic(model)))
    assert max(ends.values()) < 0.7


def main() -> None:
    # Keep omitted options out of the namespace until we know which command is running.
    p = argparse.ArgumentParser(argument_default=argparse.SUPPRESS)
    p.add_argument("command", nargs="?", default="rehearse", choices=["rehearse", "train", "traffic", "speed"])
    p.add_argument("--seed", type=int, default=0, help="the only option for the fixed rehearsal comparison")
    p.add_argument("--folder", type=Path)
    p.add_argument("--name", help="the save point is NAME.pt in the folder, its log NAME.json")
    p.add_argument("--count", type=int)
    p.add_argument("--chosen", type=int)
    p.add_argument("--hidden", type=int)
    p.add_argument("--shared", type=int)
    p.add_argument("--balance", choices=["loss", "bias", "none"])
    p.add_argument("--nudge", type=float)
    p.add_argument("--steps", type=int)
    p.add_argument("--batch", type=int)
    p.add_argument("--rate", type=float)
    p.add_argument("--block", type=int)
    p.add_argument("--half", action="store_true")
    a = p.parse_args()
    if a.command == "rehearse":
        if vars(a).keys() - {"command", "seed"}:
            p.error("The four-model rehearsal only takes --seed. Use train to configure a larger run.")
        return rehearse(a.seed)
    defaults = dict(folder=Path("stories"), name="experts", count=8, chosen=2, hidden=340, shared=0,
                    balance="loss", nudge=1e-3, steps=4000, batch=32, rate=1e-3, block=3, half=False)
    a = argparse.Namespace(**(defaults | vars(a)))
    tok = Tokenizer.load(a.folder / "tokenizer.json")
    size = Size(vocab=tok.size)
    if a.command == "speed":
        print(f"on {DEVICE}, batch {a.batch}, {'16' if a.half else '32'}-bit, tokens a second:")
        for name, plan in (("dense", None), ("8 experts of 340, one after another", Plan(8, 2, 340, seats=0)),
                           ("8 experts of 340, in seats", Plan(8, 2, 340)), ("16 experts of 170, in seats", Plan(16, 4, 170)),
                           ("one expert of 2,720", Plan(1, 1, 2720))):
            torch.manual_seed(0)
            model = (TinyLLM(size) if plan is None else TinyMoE(size, plan)).to(DEVICE)
            w = weights(model)
            print(f"  {name:36} stores {w['stored']:>10,}  uses {w['used']:>10,}  {speed(model, a.batch, half=a.half):>9,.0f}", flush=True)
        return
    val = np.memmap(a.folder / "val.bin", np.uint16, "r")
    if a.command == "traffic":
        model = open_model(a.folder / f"{a.name}.pt")
        held_out(model, val, size.context, 20)
        print("each expert's share of the traffic on held-out text, in percent (a fair share is "
              f"{100 / model.plan.count:.1f}):\n{table(read_traffic(model))}")
        print(f"block {a.block}: the tokens that choose each expert first most reliably")
        for e, best in enumerate(favourites(model, tok, val, a.block)):
            print(f"  expert {e}: " + ("  ".join(f"{t!r} {v}%" for t, v in best) or "the first choice of no common token"))
        return
    plan = Plan(a.count, a.chosen, a.hidden, a.shared, a.balance, a.nudge)
    torch.manual_seed(a.seed)
    model = TinyMoE(size, plan).to(DEVICE)
    data = np.memmap(a.folder / "train.bin", np.uint16, "r")
    w = weights(model)
    print(f"{len(data):,} training tokens. Stores {w['stored']:,} weights and uses {w['used']:,} for each token, on {DEVICE}")

    def check(m: TinyMoE) -> dict:
        shares = read_traffic(m)                                   # the traffic of the training batches since the last check
        dropped = 100 * float(np.mean([float(b.dropped) for b in m.blocks]))   # in the last training batch
        row = {"held-out": round(held_out(m, val, size.context, half=a.half), 4),
               "busiest": round(max(map(max, shares)), 1), "quietest": round(min(map(min, shares)), 1),
               "dropped": round(dropped, 2)}
        read_traffic(m)                                            # forget the traffic of the held-out text
        return row
    log = fit(model, lambda step: windows(data, a.batch, size.context, (a.seed, step)), a.steps, a.rate,
              a.folder / f"{a.name}.pt", check, half=a.half, extra={"size": asdict(size), "plan": asdict(plan)})
    (a.folder / f"{a.name}.json").write_text(json.dumps(log, indent=1))


if __name__ == "__main__":
    main()
```

</div>
</div>

## Training it in practice

### One expert takes everything

The busiest share in the log climbs and the quietest falls towards 0. Train with `--balance loss` or `--balance bias`. With the bias, a nudge that is too large makes the traffic swing from batch to batch (Break it 2), and one that is too small never catches up. Here 0.001 a batch took about 2,500 of the 4,000 steps to even the traffic out, and 0.01 a batch took less than 500, with no swinging (Step 8).

### Many tokens are dropped

The log prints the share of requests that found their expert full, in the last batch. With the fine it stayed under 0.1% in the real runs of eight experts, and at most 1% in those of Step 9. With no balance it stayed between 14% and 17% from the first check to the last. Balance the traffic first. Then, if you still drop more than a percent, give the experts more seats.

### It trains slower than the dense model

Expected: the sorting into seats costs time, a factor of 1.4 here. If it is ten times slower, check that `seats` is not 0, which selects the loop. Larger batches help a little: with 64 windows a batch, the seats ran at 66,018 tokens a second against 63,579.

### The loss jumps

The router is the usual suspect. Keep its scores in 32-bit numbers (the `.float()` in `mix`), lower the rate, and add the z-loss of OLMoE (Take it further 4).

### It runs out of memory

Memory follows the weights stored, not the weights used. AdamW keeps two numbers for every weight, and training also holds a gradient for each, so a model that stores 14.8 million weights needs room for about 60 million numbers before the first activation. The save point of the model with experts is 177 MB, against 64 MB for the dense one.

## Where it shows up

- **The largest open models.** DeepSeek-V3, the mixtures of Qwen3, gpt-oss and OLMoE are all built like `TinyMoE`, with many more and much smaller experts, and with the fine or the bias of Step 4 to keep the traffic even. Mixtral is built like it, with the same 8 experts and 2 chosen, each as large as the whole MLP of Mistral 7B.
- **Models on a laptop.** One person's conversation is written one token at a time, and each token costs a read of every weight it uses. That is why mixtures such as gpt-oss-20b and Qwen3-30B-A3B are among the models people run on their own machines (Step 11).
- **Serving at scale.** The experts of one model are spread over many graphics cards, every token travels to its experts and back at each layer, and the balance of traffic decides whether one card holds up all the others.
- **Fine-tuning a mixture.** The router goes on learning, so the traffic is watched during fine-tuning as it is during pre-training. OLMoE's fine-tuned model came out slightly better without the balancing loss.

## The papers

{% include paper.html id="fedus-2021" %}

{% include paper.html id="deepseek-2024" %}

{% include paper.html id="krajewski-2024" %}

{% include paper.html id="muennighoff-2024" %}

## Limits

- **One small size.** 5.4 million weights used and 14.8 million stored. What Step 11 says about large models comes from the papers, not from these runs.
- **Short training.** 4,000 steps, 33 million tokens, about two tokens for each weight stored. Experts are known to need more tokens than a dense model before their advantage shows.
- **Two or three seeds.** Enough to see differences that are larger than the spread between seeds, not to measure small ones.
- **Times measured beside other work.** The table of Step 5 was measured with nothing else on the graphics chip. The minutes of the training runs were not: another program shared the chip for most of them, so read them as rough.
- **One chip.** Nothing here sends tokens between machines, which is where most of the engineering of large mixtures goes.
- **Only training was timed.** Writing text one token at a time was not measured. The speeds in Step 11 are upper bounds from arithmetic, not measurements.

## Check yourself

<details class="check">
<summary>A model stores 30 billion weights and uses 3 billion for each token. Compared with a dense model of 3 billion and a dense model of 30 billion, what does it cost, and how good should you expect it to be?</summary>
<p>Memory like the dense 30 billion, because every expert must be loaded. Multiplications per token like the dense 3 billion. Quality somewhere in between. In Step 6 the mixture closed 54% of the gap between the dense model of its used size and the dense model of its stored size.</p>
</details>

<details class="check">
<summary>Your mixture trains 1.4 times slower per token than the dense model that does the same multiplications. When is it still the better buy?</summary>
<p>When it reaches the dense model's loss with more than 1.4 times fewer tokens. Then, given the same time, it is still ahead. OLMoE needed three times fewer tokens and ran 1.6 times slower per token, so it saved about half the time. Step 7 measured it here.</p>
</details>

<details class="check">
<summary>A token is dropped by one of its two experts. What does it lose, and why does training not break?</summary>
<p>It loses that expert's contribution to this block. The other request may still succeed. Even if both are dropped, the residual path carries the token forward. In the third experiment the last training batch lost half its requests in each block. That fraction counts requests, so it cannot tell us how many tokens lost both.</p>
</details>

<details class="check">
<summary>Every expert got exactly 12.5% of the tokens. Does that prove that the experts are useful?</summary>
<p>No. With seed 0 the balanced runs spread requests evenly and both scored 0.568. The less evenly loaded model scored 0.557. With seed 1 the bias method won. Compare prediction quality at equal work and at equal time on fresh runs, as in Steps 6 and 7.</p>
</details>

<details class="check">
<summary>You run models on a laptop with 32 GB of memory, one conversation at a time. Why can a model that stores 20 billion weights and uses 3.6 billion write faster than a dense model of 8 billion?</summary>
<p>Writing one token at a time is limited by reading memory: every weight that the token uses is read once. 3.6 billion used weights are less to read than 8 billion, so the mixture writes faster, as long as all 20 billion fit in memory. At 4 bits a weight they need 10 GB, which fits.</p>
</details>
