---
title: "Hypothesis Tests and p-Values"
description: "A friend claims to taste whether water comes from the tap, and gets eight of ten glasses right. Skill or luck? You let a world without any skill speak first, and ask how often it would do as well. That number is the p-value. You learn what it says, what it does not say although almost everybody reads it that way, and how often a test overlooks what is there. You plan a test before you begin, and you see why many tries always find something. In the paper you calculate why so many published findings are false."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/probability-and-statistics/confidence-intervals-and-error-bars/
  - /math/probability-and-statistics/conditional-probability-and-bayes-rule/
next:
  - /math/probability-and-statistics/regression/
---

## The problem

At dinner Kim says: "I can taste whether water comes from the tap or from the expensive bottle." You want to know. In the kitchen you fill ten glasses. For each glass a coin decides what goes in, and you write it down. Somebody who has not seen the coin carries the glasses to the table. Kim tastes.

**Eight of ten** answers are right.

"So I can taste it", says Kim. "You were guessing, and you were lucky", says somebody at the table.

**Who is right?**

Both stories can produce eight of ten. But one of the two is so simple that we can calculate everything in it: the one in which Kim tastes nothing and guesses. In this lesson we let that boring story speak first. At the end you will see something uncomfortable: a result that luck alone brings only once in twenty times can still be luck in more than half of all cases.

## Building the idea

### Step 1: Let the boring world speak

Suppose Kim tastes nothing. Then each answer is a coin flip. We call this **the boring world**: the world in which nothing is going on. In papers it is called the **null hypothesis**, H₀.

In the boring world the number X of right answers is binomial with n = 10 and p = ½. There are 2¹⁰ = 1,024 equally likely rows of right and wrong. 45 of them have exactly eight right, 10 have nine, and 1 has ten.

How surprising is our result there? It would be a mistake to take only the 45. If there are many possible results, then each *single* one is improbable. Exactly 500 heads in 1,000 flips come only in 2.5 of 100 cases, and nobody is surprised by them. So we ask for a result that is *at least as good*:

$$P(X\ge8)=\frac{45+10+1}{1024}=0.055$$

This is the **p-value**: *how often would the boring world bring a result that speaks against it at least as strongly as ours?*

{% include figure.html name="ht-glasses" caption="Ten glasses, and a guest who only guesses. The height of a bar is the chance of so many right answers. The marked bars together are the p-value of eight right answers." %}

A guesser does as well as Kim about once in eighteen evenings. If eighteen friends try it, you may expect to find one such taster among them, even if nobody tastes anything.

### Step 2: A limit, and it is chosen before

When is p small enough? The data cannot tell you. It is a decision about false alarms. Say: *I shall claim that something is there only if p is at most 0.05.* Then in a boring world you make a false claim in at most 5 of 100 cases. This number is called the level α of the test. If p lies below it, the result is called **statistically significant**, and one says that the null hypothesis is rejected.

There is nothing holy about 0.05. It is a habit. If a false alarm is expensive, take less. In particle physics one waits for five standard errors, and on one side that is one case in 3.5 million.

For Kim: p = 0.055 lies above the limit. Nine right answers would have had p = 11/1024 = 0.011. So we say: *this evening does not decide it.* We do not say: "Kim was guessing."

Two warnings about words. *Significant* does not mean "important". It means "hard to explain by luck alone". And the limit must be fixed before the first glass. Whoever sees the 0.055 and then finds that 0.06 is strict enough will find a limit for every result.

### Step 3: What p does not say

"p = 0.055, so the chance that Kim was guessing is 5.5 per cent." Nearly everybody says this. *It is wrong.*

The p-value starts in the boring world and asks for the data: $$P(\text{such data}\mid\text{boring})$$. The sentence wants the opposite, $$P(\text{boring}\mid\text{such data})$$. You know from [lesson 14.2](/math/probability-and-statistics/conditional-probability-and-bayes-rule/) how far apart these two can be. To turn it around you need to know something that is not in the data: how believable the claim was before.

In 2010 an octopus in an aquarium picked the right winner in eight of eight football matches. A guesser does that once in 256 times. Is the chance that it was luck now 0.4 per cent? Nobody believes that. Octopuses that know about football are much rarer than one in 256.

So let us count, as with the doping test. A research field tests 1,000 ideas. Suppose 100 of them are good and 900 are not. The tests are of a decent size and find 80 of the 100 good ones. Of the 900 others 5 per cent give a false alarm: 45.

$$\frac{45}{80+45}=0.36$$

*Every single test has kept its promise of 5 per cent. And more than a third of the findings are false.*

{% include figure.html name="ht-ideas" caption="A thousand ideas, one square each. The hundred good ones lie in the strip on the left. Filled squares are findings. Eighty of them are real, forty-five are false alarms from the large field on the right." %}

With small studies, which find only 20 of the 100 good ones, it is 45 of 65. *Then more than two thirds of the findings are false.* So a p-value never stands alone. Always ask as well: how many ideas of this kind are true?

### Step 4: From glasses to measurements

For a mean, a share or a difference you have done the work already. Count how far the measured value is from the value of the boring world, in standard errors:

$$z=\frac{\text{measured}-\text{boring}}{\text{SE}}$$

In the boring world this is nearly a bell around 0. The p-value is the area beyond ±z:

| z | p | about once in |
| --- | --- | --- |
| 1 | 0.32 | 3 |
| 1.5 | 0.13 | 7 |
| 2 | 0.046 | 22 |
| 2.5 | 0.012 | 81 |
| 3 | 0.0027 | 370 |
| 4 | 0.00006 | 16,000 |

*Both sides count*, for a deviation in the other direction would have spoken against the boring world just as much. With Kim we have counted only one side, since the claim had a direction before the first glass: more right answers than a guesser. If that is not so, take both sides.

If the standard error comes from few values, use the t distribution of the [last lesson](/math/probability-and-statistics/confidence-intervals-and-error-bars/) in place of the bell. Then this is the **t-test**.

You have also met the test itself before. A value lies in the 95 per cent interval if it is at most 1.96 standard errors away from the measured one. It is rejected at the level 0.05 if it is further away. So *the interval contains exactly those values that the test does not reject.* (That is exact if both use the same standard error, as for a mean. For a share the test takes the standard error of the boring world and the interval that of the seen share, so near the limit the two can disagree.) And the interval says more: it shows how large the effect can be. If you may choose, give the interval.

### Step 5: The test that sees nothing

Kim did not pass. Does that mean that Kim tastes nothing?

Suppose Kim is really good, and right in three of four glasses. Our rule asks for at least nine of ten. The chance for that is

$$10\cdot0.75^9\cdot0.25+0.75^{10}=0.244$$

*So our evening would have overlooked a real taster in three of four cases.* We could have known that before we filled the first glass. The question was good, and the test was too small.

The chance to find what is there is called the **power of a test**. It depends on four things: the size of the effect, the scatter, the number of values and the limit.

{% include figure.html name="ht-hills" caption="Two worlds. The hill on the left is the boring one, the hill on the right the one with a real effect. The fence is the limit of the test. Beyond the fence, the boring world gives false alarms. In front of it, the real effect is overlooked." %}

With 30 glasses the rule would be: at least 20 right, for then p = 0.049. A taster with three of four gets that far in 89 of 100 evenings.

For a mean there is a formula, and you will find out below where it comes from. To see an effect of the size d in 80 of 100 cases you need

$$n=\frac{(1.96+0.84)^2\,\sigma^2}{d^2}\approx\frac{8\,\sigma^2}{d^2}$$

*Half the effect costs four times the data.* If two groups are compared, their difference has twice the variance, and *each* group needs about 16σ²/d².

{% include viz.html type="function-plot" family="overlook" %}

*Try it:* begin with a small effect of 0.2σ and 25 values. The test finds it in about one of six cases. Then look at the last number: if only a tenth of all ideas is good, most findings of such small tests are false. Now raise n to 200.

### Step 6: Who tries often finds something

In a boring world one test in twenty is significant. So do twenty tests. The chance that at least one of them "finds" something is 1 − 0.95²⁰ = 0.64.

That is rarely done on purpose. It happens like this. A survey has twenty questions. One looks at the young and the old separately. Two strange values are left out. One stops when the result looks good (that alone made 19 per cent out of 5 in [lesson 14.9](/math/probability-and-statistics/tail-bounds/)). Each step has a good reason, *and each step is one more ticket in the lottery.*

Three things help:

- *Write down before:* the question, n and the rule.
- *With m tests* take 0.05/m as the limit for each. By the union bound the chance of any false alarm is then at most 0.05.
- *Test again.* Take the finding as an idea, and test it on new data. A false alarm survives that in only one of twenty cases.

## Where the formula comes from

**Why exactly 5 per cent.** The p-value is itself a random variable. Let T be the measure of surprise, for example the distance in standard errors, and suppose it can take all values. The p-value of a result is the share of the boring world that lies at least as far out. So p ≤ 0.05 holds exactly if T is among the outermost 5 per cent, and in the boring world this happens in 5 of 100 cases. The same is true for every other number u in place of 0.05:

$$P(p\le u)=u\quad\text{in the boring world}$$

*In the boring world the p-value is uniform between 0 and 1.* It is as likely to be near 0.9 as near 0.03. (For counts there are steps, and P(p ≤ u) is at most u. Kim's rule has not 5 per cent of false alarms but 1.1.) If a real effect is there, the p-values gather near 0. So twenty published values that all lie between 0.03 and 0.05 fit neither world. Somebody has been choosing.

**Which test is the best?** Take two worlds in which everything can be calculated: the boring one with the chances P₀(x), and the other one with P₁(x). We must make a list of the results x that shall count as an alarm. Together they may have at most the weight α in the boring world. And they should have as much weight as possible in the other one.

That is shopping. Every result x has a *price*, P₀(x), and a *use*, P₁(x). The budget is α. So buy what gives most for its price: sort by the quotient P₁(x)/P₀(x), and take the best ones until the money is spent.

*Proof.* Let A be this list. It contains exactly the results whose quotient is at least some number c, and it uses up α. Let B be any other list that costs at most α. What both have in common does not matter, so take it away. What is left of A costs at least as much as what is left of B. Each result left in A brings at least c times its price. Each one left in B is not in A, so it brings less than c times its price.

$$\begin{aligned} \text{use of rest of }A &\ge c\cdot\text{price of rest of }A \\[2pt] &\ge c\cdot\text{price of rest of }B \\[2pt] &\ge \text{use of rest of }B \end{aligned}$$

So no other list with the same false alarms finds more. Jerzy Neyman and Egon Pearson proved this in 1933.

The proof has used that A spends *all* the money. That is no small print. Say you have 5 coins. One result costs 1 and brings 3, another one costs 5 and brings 10. The first has the better quotient, but whoever buys it can no longer pay for the second, and the second alone would have been better. For measurements, which can take all values, nothing is ever left over. For counts, look whether something is.

{% include figure.html name="ht-swap" caption="Two lists of alarms, A and B, with the same price. Their common part is taken away. What only A has gives at least c for each unit of price, what only B has gives less than c." %}

What does it say for a bell with a known σ? For one value x, with the averages 0 and d, the quotient is

$$\frac{e^{-(x-d)^2/(2\sigma^2)}}{e^{-x^2/(2\sigma^2)}}=e^{(dx-d^2/2)/\sigma^2}$$

For n independent values one multiplies, and the exponents add. The data then appear only in the sum of the x. For d > 0 the quotient grows with the mean. So the best list is "the mean lies above a limit". *The z-test on one side is not a habit. Nothing else that you could do with these data finds more, whatever the size of d > 0.* (With both sides you spend half of the budget on results far below 0, and for d > 0 they bring almost nothing. That is what you pay for not knowing the direction.)

**How many values?** Look at the picture with the two hills once more. Both have the width SE = σ/√n. The boring one stands at 0, the other at d. The fence stands at 1.96 SE. (What the right hill has beyond the left fence at −1.96 SE is so little that we leave it out.) The other hill should have 80 per cent of its weight beyond the fence. A bell has 80 per cent above the point that lies 0.84σ below its top. So

$$d=1.96\,\text{SE}+0.84\,\text{SE}=2.80\,\frac{\sigma}{\sqrt n}$$

Solve for n, and you have n = 7.84σ²/d².

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Build the world in which nothing is going on. Calculate how often it would bring a result at least as far out as yours. If that is rare, this world does not explain the data well. How *likely* it is, the number does not say, for that depends on how many such ideas are true. And before you begin, ask two questions: *which effect would be large enough to matter? Could this test see it?*
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: The brochure and the fuel pump

**Asked.** According to the brochure a car uses 5.6 litres for 100 km. Its owner writes down the use for eight tank fillings:

$$\begin{aligned} &6.4,\quad 5.9,\quad 6.6,\quad 5.8, \\[2pt] &6.9,\quad 6.1,\quad 6.3,\quad 5.6 \end{aligned}$$

Does the car really use more, or were these eight fillings bad luck?

**Plan.** The boring world: the long-run average for this owner is 5.6, and the rest is scatter. So count how far the mean lies from 5.6, in standard errors. σ is not known and n is 8, so it is a t-test. Nobody has said before that it can only be more, so both sides count.

**Work.** The mean is 49.6/8 = 6.2. The squares of the distances: 0.04 + 0.09 + 0.16 + 0.16 + 0.49 + 0.01 + 0.01 + 0.36 = 1.32.

$$\begin{aligned} s &= \sqrt{\frac{1.32}7} = 0.434 \\[4pt] \text{SE} &= \frac{0.434}{\sqrt8} = 0.153 \\[4pt] t &= \frac{6.2-5.6}{0.153} = 3.9 \end{aligned}$$

For eight values the limit is 2.36. So 3.9 is far outside, and the boring world is rejected. A table of the t distribution gives p = 0.006.

**Close.** The interval says more than the test: 6.2 ± 2.36 · 0.153, so from 5.8 to 6.6 litres. That is 4 to 17 per cent more than in the brochure. *Now look at what has been rejected.* Not the honesty of the brochure, but the sentence "for this owner the average is 5.6". Short trips, winter and a box on the roof are all allowed to be the reason. A test can say that a boring explanation is not enough. It never says which of the interesting ones is true.

### Example 2: Your move. Twenty words

Eight people learn twenty words. Four of them, drawn by lot, learn in the evening and go to bed, the other four learn in the morning. Twelve hours later each one writes down what is left. Evening: 15, 17, 12 and 18 words. Morning: 11, 13, 10 and 14.

- (a) In the boring world the time of learning does not matter. What did the lot do in this world?
- (b) In how many ways can the lot choose four of eight people?
- (c) The evening group has 62 words together. In how many of the ways would a group have at least 62?
- (d) So what is the p-value, for one side and for both sides?
- (e) What would be the smallest possible p-value with three people in each group?

<details class="check" markdown="1">
<summary>Part (a): what the lot did</summary>

Each of the eight people would have remembered the same number of words in either group. The lot has only written "evening" on four of eight finished numbers.

</details>

<details class="check" markdown="1">
<summary>Part (b): the number of ways</summary>

By [lesson 5.7](/math/advanced-algebra/counting/) it is 8 · 7 · 6 · 5/24 = 70, all equally likely.

</details>

<details class="check" markdown="1">
<summary>Part (c): at least 62</summary>

The numbers are 18, 17, 15, 14, 13, 12, 11 and 10. Try the large ones first:

- 18 + 17 + 15 + 14 = 64
- 18 + 17 + 15 + 13 = 63
- 18 + 17 + 15 + 12 = 62, our own group
- 18 + 17 + 14 + 13 = 62

All others are below 62. So 4 ways.

</details>

<details class="check" markdown="1">
<summary>Part (d): the p-value</summary>

One side: 4/70 = 0.057. If the morning could also have been better, both sides count: 8/70 = 0.11. *Not decided.* This is a **permutation test**. It needs no bell, no σ and no table. All it needs is that a lot has really been drawn.

</details>

<details class="check" markdown="1">
<summary>Part (e): three against three</summary>

There are 20 ways. Even if the three best are all in one group, p is 1/20 = 0.05 for one side and 0.10 for both. *With both sides this test can never be significant, whatever happens.* One can know that before the first person learns the first word.

</details>

### Example 3: Off the usual path. It helps the young

**Asked.** A course of exercises against back pain is tested against a leaflet. The result is the gain in points on a scale of pain. People under 50 gain 2.2 points more than with the leaflet, with a standard error of 1.0. People over 50 gain 1.4 points more, also with a standard error of 1.0. For whom should a doctor prescribe the course?

**The wrong turn.** "Under 50: z = 2.2, so p = 0.028, significant. Over 50: z = 1.4, so p = 0.16, not significant. So the course helps younger people, and it does not help older ones."

**What went wrong.** Two results were compared with *zero*, and never with *each other*. "Not significant" has been read as "no effect". But the best guess for the older people is 1.4 points, not 0.

**How to notice.** The sentence says that two groups *differ*. So look for a number that belongs to this difference. If you find only two separate p-values, the question has not been asked.

**The right way.** The difference between the groups is 2.2 − 1.4 = 0.8, and its standard error is √(1.0² + 1.0²) = 1.41.

$$z=\frac{0.8}{1.41}=0.57,\qquad p=0.57$$

There is no sign here that age matters. That does not prove that it does not: the interval of the difference is 0.8 ± 2.8, and that leaves room for a lot. But as long as nothing speaks for a difference, the best answer for everybody is the one that uses all the data. So put both groups together. The mean is 1.8 points, its standard error 1.414/2 = 0.707. So z = 2.55 and p = 0.011.

{% include figure.html name="ht-groups" caption="The two groups, their difference and their mean, each with its 95 per cent interval. The first interval just misses zero, and the second contains it. That is no reason to treat the two groups differently." %}

**Close.** *The difference between "significant" and "not significant" is itself not significant.* Andrew Gelman and Hal Stern wrote a paper with nearly this title in 2006, since they had found the mistake again and again. It is a mistake with consequences: here a doctor would have sent all older patients home without help.

## What people get wrong

**Reading p as the chance that it was luck.** *How to notice:* the sentence begins with "the chance that" and goes on with a world, not with data.

**Reading "not significant" as "no effect".** *How to notice:* nobody tells you n, or which effect the test could have seen.

**Comparing two p-values in place of two effects.** *How to notice:* "it works for A but not for B", and no number for the difference of A and B.

**Taking clear for large.** With a million visitors in each group it is significant if 3.05 per cent buy something and not 3.00. *How to notice:* the report has a p-value but no size.

**Finding the question in the data.** *How to notice:* ask how many other questions one could have asked, and which of them would have been reported.

**Trusting a test more than its standard error.** The test believes the number that you give it. If 240 plants are really six beds, every p-value from the 240 is worthless. *How to notice:* ask what was drawn by lot.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. The table of Step 4 is enough for the p-values, if you read between its rows.

### Warm-up

**1.** How far is far?

- (a) In 1838 Friedrich Bessel measured the distance of a star against two neighbours. (You have read the paper in the [paper lab of Stage 6](/math/trigonometry/paper-lab/).) The two results differed by 0.1085, and the standard error of this difference was 0.0397. How rare is that by luck?
- (b) A tunnel is measured from both ends. The lengths differ by 3 mm, with a standard error of 4 mm. What do you say?
- (c) A paper gives p = 0.0027 and nothing else. How large was z?
- (d) Before the experiment the direction was fixed, and z = 1.7. What is p for one side, and what for two?
- (e) A difference has z = 1.96. Somebody measures ten times as many values and finds the same difference. What is z now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) z = 0.1085/0.0397 = 2.7. The table says: between once in 81 and once in 370. More exactly z = 2.73 and p = 0.0063, about once in 160.

(b) z = 0.75. That happens by luck in nearly half of all cases. Nothing to explain.

(c) 3.

(d) A little less than for 1.5 and more than for 2: p = 0.089 for two sides, half of that, 0.045, for one.

(e) The standard error is smaller by √10 = 3.16. So z = 6.2.

**Check.** (d) If the direction is chosen *after* one has seen the data, 0.045 is false. Then both directions were possible, and it is 0.089. ✓

**Answer:** (a) 2.7, about once in 160. (b) Nothing. (c) 3. (d) 0.045 and 0.089. (e) 6.2.

</details>

**2.** True or false? "A new kind of seed gives more grain than the old one, p = 0.03 (both sides)."

- (a) The chance that the new seed is no better is 3 per cent.
- (b) If both were equally good, a difference at least as large would come in 3 of 100 such experiments.
- (c) The new seed is much better.
- (d) If one repeats the experiment, it will again be significant with a chance of 97 per cent.
- (e) If p had been 0.3, it would be shown that both are equally good.
- (f) The 95 per cent interval of the difference does not contain 0.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. That is p read the wrong way round.

(b) True. That is what p means.

(c) False. p says nothing about the size.

(d) False. p = 0.03 means z = 2.17. Even if the true effect is exactly as large as the measured one, the next z scatters around 2.17 with σ = 1. It lies above 1.96 in only 58 of 100 cases.

(e) False. Not seen is not the same as not there.

(f) True. It would contain 0 only for p above 0.05.

**Check.** (d) A bell around 2.17: the fence at 1.96 lies 0.21 below its top, and Φ(0.21) = 0.58. ✓

**Answer:** True: (b) and (f). False: (a), (c), (d), (e).

</details>

**3.** Kim wants to try again. This time there are eight glasses, and Kim knows that exactly four of them are tap water. Kim must point out these four.

- (a) How likely is it that a guesser gets all four right?
- (b) Kim finds three of the four. What is p?
- (c) Why can Kim not have exactly seven of the eight glasses right?
- (d) If a coin had decided on each of the eight glasses, what would p be for eight right answers? Why is it smaller than in (a)?
- (e) Tap water was colder than the bottle. Which of these numbers protects you from that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There are 70 ways to choose four of eight, as in Example 2. One is right: 1/70 = 0.014.

(b) Three of the four right ones and one of the four wrong ones: 4 · 4 = 16 ways. Together with the perfect one 17/70 = 0.24. *One exchange, and the evening proves nothing.*

(c) If one glass of tap water is missed, a wrong one has taken its place. Mistakes come in pairs.

(d) 1/2⁸ = 0.004. There a guesser knows less, and has more ways to be wrong.

(e) None. A test only judges luck. *Kim may taste the temperature.*

**Check.** All ways by the number of hits 0 to 4: 1 + 16 + 36 + 16 + 1 = 70. ✓

**Answer:** (a) 0.014. (b) 0.24. (d) 0.004. (e) None.

</details>

(Ronald Fisher made this plan famous in 1935. In his book it was a lady who could taste whether the milk or the tea had been poured first.)

**4.** In lesson 14.2 a company had asked 200 employees whether they were late. Of the 100 who come by car 21 were late, of the 100 others 24. There the question was left open: does such a small gap mean anything?

- (a) What is the boring world? Which share of late people has it?
- (b) Find the standard error of the difference in this world, z and p.
- (c) How many people would one need in each group to find a true gap of 3 points in 80 of 100 cases?
- (d) Has the company now shown that being late does not depend on the way to work?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both groups have the same share, and the best estimate for it is 45/200 = 0.225.

(b) √(0.225 · 0.775 · (1/100 + 1/100)) = 0.059. z = 0.03/0.059 = 0.51, and p is about 0.6. *Such a gap is the normal case, even if there is no difference at all.*

(c) The variance of a difference is 2 · 0.225 · 0.775 = 0.349. n = 7.84 · 0.349/0.03² = 3,040.

(d) No. If there were a true gap of 3 points, a test with 100 in each group would have noticed it in only about 8 of 100 cases. (The hill of the real effect stands at 0.51 standard errors, the fence at 1.96.)

**Check.** With n = 3,040 the standard error is √(0.349/3040) = 0.0107, and 0.03 is 2.8 of them. ✓

**Answer:** (a) 0.225 for both. (b) 0.059, z = 0.51, p about 0.6. (c) About 3,040. (d) No.

</details>

**5.** Does a breathing exercise slow the pulse? 25 people measure before and after. The differences scatter with σ = 10 beats per minute. The limit is 0.05, with both sides.

- (a) How large must the mean difference be, to be significant?
- (b) Suppose the exercise really slows the pulse by 5 beats on the average. How often does the test notice it?
- (c) How many people are needed for 80 per cent?
- (d) How many for a true effect of 2.5 beats?
- (e) How many for 5 beats, if the limit is 0.005? (Its fence stands at 2.81.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) SE = 10/√25 = 2, so 1.96 · 2 = 3.92 beats.

(b) The hill of the real effect stands at 5, the fence at 3.92. That is 1.08 beats or 0.54 SE below the top. Φ(0.54) = 0.71.

(c) 7.84 · 100/25 = 31.4, so 32.

(d) Four times as many: 125.4, so 126.

(e) (2.81 + 0.84)² · 100/25 = 13.3 · 4 = 53.3, so 54.

**Check.** A limit ten times as strict costs only 1.7 times as many people. *That is cheap, compared with 36 or 69 per cent of false findings.* ✓

**Answer:** (a) 3.92. (b) In 71 of 100 cases. (c) 32. (d) 126. (e) 54.

</details>

### In the wild

**6.** An online shop tests 200 changes to its pages in a year, each against the old page. One change in twenty is really good. The tests are so small that they find a good change in only half of all cases. A change wins only if it is significantly *better*, so one side counts. The limit is 0.05, and its fence stands at 1.64.

- (a) How many changes "win"? How many of these are really good?
- (b) All winners are tested once more, in the same way. What is the share of duds now?
- (c) In place of that one could take the limit 0.005 and tests that find a good change in 90 of 100 cases. What is the share of duds? How much larger must the tests be? (On one side the fence for 0.005 stands at 2.58. 80 per cent needed 0.84, 90 per cent need 1.28.)
- (d) The shop adds up the measured gains of all winners. But in the till there is much less than that, even from the good ones. Why?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Not one test, but the whole life of a test. Count, as in Step 3.

(a) 10 good ones, of which 5 win. 190 others, of which 9.5 win. So about 14 or 15 winners, and only a third of them is good.

(b) Of the good ones 2.5 remain, of the duds 0.475. So 0.475/2.975 = 16 per cent.

(c) 9 good ones and 190 · 0.005 = 0.95 duds: 0.95/9.95 = 10 per cent, and nearly all good ones are found. The distance between the hills must be 2.58 + 1.28 = 3.86 in place of 1.64 standard errors. (Half of the cases means that the top of the hill stands on the fence.) So n must be (3.86/1.64)² = 5.5 times as large.

(d) A good change wins only if it is *measured* above the fence. With its true gain exactly at the fence, only the lucky half wins. The mean of the upper half of a bell lies 0.80σ above the middle. So the winners show 1.64 + 0.80 = 2.44 standard errors where 1.64 are true: 49 per cent too much.

**Check.** (d) With the fence at 1.96 it would be 2.76/1.96 = 1.4. The program at the end of this page has that fence, and it finds the same 1.4 in the row n = 100, where about half of the good ones are found. ✓ That is no fraud and no mistake in the test. *Whoever is chosen for a high value has been lucky, on the average.* Remember the smallest schools of lesson 14.10.

**Answer:** (a) 14.5, of which 5. (b) 16 per cent. (c) 10 per cent, 5.5 times. (d) Winners were lucky.

</details>

**7.** An insurance looks at the accidents of its customers by sign of the zodiac. For eleven signs there is nothing. But people born under Gemini have 20 per cent more accidents, p = 0.02.

- (a) How likely is it that at least one of twelve signs has p ≤ 0.02, if the stars do nothing?
- (b) Which limit should be used for each sign?
- (c) The insurance has data from another year. Which test should it do now, with which limit?
- (d) A colleague says: "I would have been suspicious of a p-value of 0.0001 as well." Can that be reasonable?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Twelve tickets in the lottery, and one report.

(a) 1 − 0.98¹² = 0.22. Not rare at all.

(b) 0.05/12 = 0.0042.

(c) Only Gemini, only "more accidents", with the limit 0.05. *Now the question existed before the data.*

(d) Yes. With p = 0.0001 luck is a bad explanation. But there are other boring ones: a mistake in the table, or a sales campaign in one month that brought in many young drivers. For a claim that contradicts everything else, those are more likely than the stars.

**Check.** The union bound gives 12 · 0.02 = 0.24 for (a), a little more than 0.22, as it must. ✓

**Answer:** (a) 0.22. (b) 0.0042. (c) One test, on Gemini. (d) Yes.

</details>

**8.** In one year a lift has broken down 100 times: on Mondays 30 times, then 18, 17, 15 and 20 times on the other working days. (At weekends the building is closed.) "There is something about Mondays", says the caretaker.

- (a) In the boring world every day has the same chance. Add up (seen − expected)²/expected over the five days. This number is called χ², "chi squared".
- (b) Show that χ² has the average 4 in the boring world. *Hint: the variance of a count is np(1 − p).*
- (c) For five classes $$P(\chi^2\ge x)=e^{-x/2}(1+x/2)$$, nearly. What is p?
- (d) Now test Monday alone: 30 where 20 are expected. Find z and p.
- (e) (c) and (d) do not agree. Which one is right?
- (f) Another building reports exactly 20 breakdowns for each day. What do you think?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Many classes at once, and one of them stands out.

(a) (100 + 4 + 9 + 25 + 0)/20 = 6.9.

(b) The average of (seen − expected)² is np(1 − p), and expected is np. So each class gives 1 − p = 0.8 on the average, and five of them 4.

(c) $$e^{-3.45}\cdot4.45$$ = 0.0317 · 4.45 = 0.14. Not conspicuous.

(d) σ = √(100 · 0.2 · 0.8) = 4, so z = 2.5 and p = 0.012.

(e) It depends on what came first. If the caretaker suspected Mondays before counting, since the lift has stood still for two days, then (d) is right. If the suspicion comes from the table, then every other day could have stood out as well. Then (c) is right, or (d) times five: 0.06.

(f) χ² = 0. In the boring world that is *too good*: the chance for exactly 20 on each day is about 1 in 7,000. (Step 1 warned against the chance of a single result. Here it is allowed, for we ask for "at least as even as this", and nothing is more even.) And there is another story that explains it easily: *somebody has divided 100 by five.*

**Check.** (c) and five times (d), 0.14 and 0.06, are both above 0.05. For a single guilty day the second is the better test, for something spread over all days the first. ✓

**Answer:** (a) 6.9. (c) 0.14. (d) 2.5 and 0.012. (e) It depends on what came first. (f) Probably invented.

</details>

**9.** Two ways lead to work. For ten mornings a lot decided the route: ten slips lay in a hat, five for each way, and every morning one was drawn and not put back. Minutes on the first: 22, 25, 21, 24, 23. On the second: 26, 24, 29, 25, 26.

- (a) Find both means and the difference.
- (b) Both groups together give s² with 4 + 4 = 8 degrees of freedom. Find s² and the standard error of the difference.
- (c) Find t. The limit for 8 degrees of freedom is 2.31. What follows?
- (d) Give the 95 per cent interval for the time that you save.
- (e) A neighbour took the first route for one week and the second for the next. Why is that worse?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two groups of independent values, drawn by lot, with an unknown but similar scatter.

(a) 115/5 = 23 and 130/5 = 26. The difference is 3 minutes.

(b) The squares: 1 + 4 + 4 + 1 + 0 = 10 and 0 + 4 + 9 + 1 + 0 = 14. s² = 24/8 = 3. SE = √(3/5 + 3/5) = 1.10.

(c) t = 3/1.10 = 2.7, above 2.31. The first route is quicker, or something rare has happened.

(d) 3 ± 2.31 · 1.10, so 3 ± 2.5: from half a minute to 5.5 minutes.

(e) Then "route" and "week" are the same thing. A holiday or a building site in one of the weeks makes the same difference, and no test can see that.

**Check.** The smallest value of the second group is 24, and two values of the first group reach that. The groups overlap a little, and the means lie well apart. That fits a t of 2.7. ✓

**Answer:** (a) 23, 26, 3. (b) 3 and 1.10. (c) 2.7, significant. (d) 0.5 to 5.5 minutes. (e) Nothing was drawn by lot.

</details>

**10.** Is a short course of antibiotics as good as a long one? Of 100 patients with the short one 88 are cured, of 100 with the long one 90. The report says: "There was no significant difference. Both are equally good."

- (a) Find the difference, its standard error and p.
- (b) Give the 95 per cent interval. What can the report not rule out?
- (c) Doctors say: up to 5 points worse would be acceptable, since the short course has fewer side effects. Where must the interval lie, so that one can recommend the short course?
- (d) Suppose both are equally good, with 90 per cent. How many patients does each group need, so that (c) works out in 80 of 100 cases? *Hint: what plays the part of the effect d now?*

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The interesting result is "no difference". A test for a difference cannot show that.

(a) −2 points. SE = √(0.88 · 0.12/100 + 0.90 · 0.10/100) = 0.044. z = −0.45, p = 0.65.

(b) −2 ± 8.7, so from −10.7 to +6.7 points. *It may be that the short course fails one patient in ten more.*

(c) Completely above −5.

(d) The lower end is the measured difference minus 1.96 SE, and it must be above −5. The measured difference scatters around 0. So the distance from −5 to 0 must be 1.96 + 0.84 standard errors, and d is 5 points. n = 7.84 · 2 · 0.09/0.05² = 564.5, so 565 in each group.

**Check.** With n = 565 one SE is √(0.18/565) = 0.0178, and 2.8 · 0.0178 = 0.050. ✓ *To show that nothing is there takes as much work as to show that something is there.*

**Answer:** (a) −2, 0.044, 0.65. (b) −10.7 to 6.7. (c) Above −5. (d) 565.

</details>

### Stretch

**11.** A microphone in a beehive reports one of six sounds each evening. The table shows how often each comes from a quiet hive (P₀) and from one that will swarm the next day (P₁).

| Sound | P₀ | P₁ |
| --- | --- | --- |
| 1 | 0.01 | 0.05 |
| 2 | 0.02 | 0.02 |
| 3 | 0.02 | 0.20 |
| 4 | 0.05 | 0.10 |
| 5 | 0.10 | 0.30 |
| 6 | 0.80 | 0.33 |

- (a) Which sounds should give an alarm, if at most 3 per cent of the quiet evenings may have a false one? How many swarms are found?
- (b) Somebody says: "Take the rarest sounds, 1 and 2." How many swarms does that find? What is wrong with "rare"?
- (c) How far does one get with 13 per cent?
- (d) On one evening in 200 a hive is about to swarm. Of 100 alarms from the list in (a), how many are right?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The quotients P₁/P₀: 5, 1, 10, 2, 3 and 0.41. The best are sound 3 and sound 1. They cost 0.02 + 0.01 = 0.03 and find 0.25.

(b) They cost the same and find 0.07. Sound 2 is rare in *both* worlds. *Rare alone is no evidence. It must be rare in the one world and more common in the other.*

(c) Add sound 5, with the quotient 3: cost 0.13, found 0.55.

(d) Right ones: 0.005 · 0.25 = 0.00125. False ones: 0.995 · 0.03 = 0.0299. So 0.00125/0.0311 = 4 of 100. The beekeeper will still go and look, for a look costs little and a swarm much.

**Check.** (d) By odds: 1 : 199 times 0.25/0.03 = 8.3 gives 8.3 : 199, so 4 per cent. ✓

**Answer:** (a) 3 and 1, a quarter. (b) 7 per cent. (c) 55 per cent. (d) 4.

</details>

**12.** A third evening with Kim. There are twelve glasses, each decided by a coin, and nine answers are right. Then it turns out that two people have written down two different plans.

- (a) Plan A: "We take twelve glasses." What is p?
- (b) Plan B: "We go on until the third mistake." The third mistake came with glass 12. In the boring world, how likely is it that one gets at least that far?
- (c) The same glasses, the same answers, and one p lies below 0.05, the other above. How can that be?
- (d) Write down the likelihood of a taster who is right with the chance q, for both plans. What does somebody say who uses only the likelihood?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) (220 + 66 + 12 + 1)/4096 = 299/4096 = 0.073.

(b) To get to glass 12 one may have at most two mistakes in the first eleven: (1 + 11 + 55)/2048 = 0.033.

(c) "At least as far out" contains results that have *not* happened: 10, 11 and 12 of twelve in plan A, a third mistake at glass 13, 14 and so on in plan B. The plan decides what else could have happened. So p depends on it.

(d) Both times it is a number times q⁹(1 − q)³. The number does not depend on q. So both plans say exactly the same about q, the skill of the taster.

**Check.** The number is 220 in plan A, for all places of the three mistakes. It is 55 in plan B, since the last mistake has its place at the end. ✓ *Some people conclude from this that p-values are a wrong idea. Others conclude that one must write down the plan. You will meet the first group in lesson 14.15.*

**Answer:** (a) 0.073. (b) 0.033. (d) The same likelihood, up to a constant.

</details>

**13.** Two independent studies on the same question point in the same direction, with p = 0.08 and p = 0.06. "Together that is 0.08 · 0.06 = 0.0048."

- (a) In the boring world p₁ and p₂ are uniform and independent. Show that P(p₁p₂ ≤ c) = c(1 − ln c).
- (b) So what do the two studies say together?
- (c) Check that a product of 0.0087 is needed for the level 0.05.
- (d) There was a third study, with p = 0.7. Nobody published it. For three studies the chance is $$c\,(1-\ln c+\tfrac12(\ln c)^2)$$. What do all three say together?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For a fixed p₁ = x the product is at most c if p₂ ≤ c/x. For x ≤ c that is certain. So

$$c+\int_c^1\frac cx\,dx=c-c\ln c$$

(b) c = 0.0048 and ln c = −5.34. 0.0048 · 6.34 = 0.030. *Two results that are not significant can be significant together.* But 0.0048 is wrong by a factor of six: a product of two numbers below 1 is always smaller than both of them, also when nothing is going on.

(c) ln 0.0087 = −4.74, and 0.0087 · 5.74 = 0.050.

(d) c = 0.00336, ln c = −5.70. 0.00336 · (1 + 5.70 + 16.2) = 0.077. *The study in the drawer decides.*

**Check.** For c = 1 the formula in (a) gives 1. And one study alone would give c, as it must. ✓

**Answer:** (b) 0.030. (c) 0.0087 · 5.74 = 0.050. (d) 0.077.

</details>

## In a paper

John P. A. Ioannidis, "Why most published research findings are false", PLoS Medicine 2 (2005), e124. A few pages with one idea, and it is the count of Step 3. It has become one of the most read papers about research itself. You will rebuild its formulas, check its table, and find a number that does not follow from them.

**Count along.** Let R be the number of true ideas for each wrong one in a field. So R = 1:10 means that eleven ideas are tested, and one of them is true. The power is 1 − β in the paper: β is the chance to overlook something. The wanted number is called PPV: the share of the significant findings that are true.

$$\text{PPV}=\frac{(1-\beta)R}{R-\beta R+\alpha}$$

**Work it.**

- (a) Derive the formula by counting. What does it give for R = 1:10, a power of 0.8 and α = 0.05?
- (b) The paper says that a finding is "more likely true than false if (1 − β)R > α". Show this. Which R is needed for a power of 0.8, and which for 0.2?
- (c) Now the author adds *bias*. Of those results that should not have become findings, a share u is reported as findings all the same. Find the new PPV. Test it with a line of his table: power 0.80, R = 1:10, u = 0.30, PPV 0.20.
- (d) His example: 100,000 variants of genes are tested, and about ten of them play a part in an illness. The power is 0.6. Find the PPV for α = 0.05. What does it become if one takes the limit from Step 6? How many times more people are needed for the same power? (The fences stand at 1.96 and at 5.03. A power of 0.6 needs 0.25.)
- (e) Ten teams do the study of (d) independently, and the first one that finds something publishes it. What is the PPV now?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) For each wrong idea there are R true ones. Of the true ones (1 − β)R are found, and of the one wrong idea the share α. So PPV = (1 − β)R/((1 − β)R + α), and that is the formula. 0.08/(0.08 + 0.05) = 0.62.

(b) A half means that both parts are equally large. R > 0.05/0.8 = 1/16, or R > 0.05/0.2 = 1/4.

(c) True findings: (1 − β) + uβ for each true idea. False ones: α + u(1 − α) for each wrong one. For the line: 0.8 + 0.06 = 0.86, times 0.1 is 0.086. And 0.05 + 0.285 = 0.335. So 0.086/0.421 = 0.20. ✓

(d) R = 10⁻⁴: 0.00006/(0.00006 + 0.05) = 0.0012. *Of 1,000 findings one is true.* With α = 0.05/100,000 = 0.0000005 it is 0.00006/0.0000605 = 0.99. The distance of the hills must grow from 1.96 + 0.25 to 5.03 + 0.25. So n must grow by the factor (5.28/2.21)² = 5.7.

(e) A true idea is found by at least one of ten teams with 1 − 0.4¹⁰ = 0.9999, a wrong one with 1 − 0.95¹⁰ = 0.40. So 0.0001/(0.0001 + 0.40) = 0.00025.

</details>

**What came out.** With a limit that is 100,000 times as strict the share of true findings goes from 0.1 to 99 per cent. The price for it is about six times as many people, so that the true ones are still found. That is not only theory. The search for genes was rebuilt in this way, with very strict limits and very large groups. In other fields one has tried to find out how bad it is. In 2015 a large group of psychologists repeated 100 published studies. Of the original ones 97 per cent had been significant, of the repeated ones 36.

**Read closely.** Three things.

*A number that does not follow.* In a box the paper treats case (e), and says that the finding is true "only" with 1.5 × 10⁻⁴. The formula for several teams stands in the paper itself, in its Table 3. It gives 2.5 × 10⁻⁴, as you have found. Nothing in the argument depends on it. *But a formula that is printed next to its result is an invitation to calculate.*

*"Barely crossing the 0.05 threshold".* The paper says that a finding "with the p-value barely crossing the 0.05 threshold" makes the idea twelve times as likely. Twelve is 0.6/0.05. That is the quotient for "p is *anywhere* below 0.05", so also for p = 0.000001. For a p-value that is *just* 0.05 one must compare the heights of the two hills at z = 1.96. The real effect stands at 2.21, so its height there is $$e^{-0.25^2/2}=0.97$$. The boring hill has $$e^{-1.96^2/2}=0.146$$, and it counts twice, since z = −1.96 would have been reported in the same way. 0.97/0.29 = 3.3. *A p-value of 0.049 is much weaker evidence than most people think.*

*What has been proved.* "It can be proven that most claimed research findings are false", says the paper. What can be proved is a formula. Whether PPV lies below one half depends on R and u, and in this paper both are assumed and not measured. In the table all nine lines contain a bias between 0.10 and 0.80. Without any bias, with a power of 0.8 and with one true idea for each wrong one, the same formula gives 94 per cent true findings. *The title is a statement about the inputs.* It has been useful all the same, for since then more people ask for the inputs.

**Four things for a reader.** First, how many ideas were tried before this one was reported? Second, which effect could the study have seen at all? Third, did the rule exist before the data? Fourth, has anybody repeated it?

## In code

Optional. Nothing later depends on it.

A field tests 40,000 ideas. One in ten is true, with an effect of 0.2σ. The program tests them all, with small and with large studies, and asks three questions. How many of the true ideas are found? What share of the findings is false? And how large does a true effect look *in the studies that have found it*?

```python
import math
import random


def field(n, effect, share_true, rng, ideas=40000, fence=1.96):
    """Test many ideas with n values each. Sigma is 1."""
    error = 1 / math.sqrt(n)
    good, false, sizes = 0, 0, 0.0
    for _ in range(ideas):
        real = rng.random() < share_true
        measured = rng.gauss(effect if real else 0.0, error)
        if abs(measured) > fence * error:
            if real:
                good += 1
                sizes += measured
            else:
                false += 1
    return good, false, sizes / good


if __name__ == "__main__":
    rng = random.Random(3)
    effect, share_true, ideas = 0.2, 0.1, 40000
    print("   n   found of the good   false among findings   shown / true")
    for n in (10, 25, 50, 100, 200, 400):
        good, false, shown = field(n, effect, share_true, rng)
        print(f"{n:4}{good / (ideas * share_true):16.0%}"
              f"{false / (good + false):22.0%}{shown / effect:19.1f}")
```

It prints:

```text
   n   found of the good   false among findings   shown / true
  10             10%                   81%                3.5
  25             17%                   72%                2.4
  50             28%                   62%                1.8
 100             52%                   46%                1.4
 200             82%                   36%                1.1
 400            100%                   30%                1.0
```

The last column is the surprise. With 10 values for each idea a found effect looks three and a half times as large as it is. For with so few values only an exaggerated effect gets over the fence. *A small study with a large and just significant result is a warning, and not good news.*

**Your turn.** Go back to the two ways to work in problem 9. There you have used a t-test. Do without the bell: go through all ways to give the label "first route" to five of the ten mornings, and count how often the difference is at least as large as the seen one, on either side.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
from itertools import combinations

first, second = [22, 25, 21, 24, 23], [26, 24, 29, 25, 26]
minutes = first + second
seen = sum(second) - sum(first)
total = ways = 0
for group in combinations(range(10), 5):
    a = sum(minutes[i] for i in group)
    total += 1
    ways += abs(sum(minutes) - 2 * a) >= seen
print(f"{ways} of {total} ways, p = {ways / total:.3f}")
```

```text
10 of 252 ways, p = 0.040
```

The t-test gives p = 0.026. The two agree well enough, although one of them needs a bell and the other only the hat. The ten slips were really drawn, so all 252 ways were equally likely, and the second test rests on something that you know. (A coin, thrown until one way has had its five mornings, would not do. Then the row 1111122222 has the chance 1/2⁵ and the row 1212121212 only 1/2⁹.)

</details>
