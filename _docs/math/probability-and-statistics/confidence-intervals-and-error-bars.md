---
title: "Confidence Intervals and Error Bars"
description: "Five samples of tap water, a mean just below the limit, and a family that wants to know if it may drink. One number is not an answer. You learn to say how far off it may be, what the 95 per cent in such a sentence really promise, and why with five values the usual 1.96 is too small. You learn to ask which of four different things a ± means, to compare two groups, and to see when a hundred plants are only three. In the paper two language models are compared, and the one that seemed to win has won nothing."
level: Beginner
time: 5 h
math: true
prereqs:
  - /math/probability-and-statistics/estimating-parameters/
  - /math/probability-and-statistics/the-law-of-large-numbers-and-the-central-limit-theorem/
next:
  - /math/probability-and-statistics/hypothesis-tests-and-p-values/
---

## The problem

A family lives in an old house with lead pipes. On five mornings they take a sample from the kitchen tap and send it to a laboratory. The results, in micrograms of lead per litre:

$$6.2,\quad 9.8,\quad 7.4,\quad 8.9,\quad 10.2$$

The limit is 10. The mean is 8.5.

"So everything is fine", says one of them. "One of the five was above 10", says another. "And who tells us that five other mornings would not give a mean of 10.5?"

**Is the water of this house, on the average, below the limit?**

8.5 does not answer that. We must say how far 8.5 may be from the truth. In this lesson you will calculate it in two ways. The first says "between 7.0 and 10.0, so just below the limit". The second says "between 6.4 and 10.6, so we do not know". *The first one is wrong, and it is the one that most people calculate.*

## Building the idea

### Step 1: From the scatter to the error of the mean

The five values scatter. By [lesson 14.5](/math/probability-and-statistics/variance-and-covariance/) we estimate their σ with n − 1:

$$s = \sqrt{\frac{\sum(x_i-\bar x)^2}{n-1}}$$

The distances from 8.5 are −2.3, 1.3, −1.1, 0.4 and 1.7. The squares add up to 11.24, so s = √(11.24/4) = 1.68.

That tells how far *one sample* lies from the mean. But we want to know how far the *mean* lies from the truth. For that we have σ/√n:

$$\text{SE} = \frac{s}{\sqrt n} = \frac{1.68}{\sqrt5} = 0.75$$

This is the **standard error** of the mean. The two numbers answer different questions. More samples do not make s smaller, for the water in the pipe is as changeable as it is. They make the standard error smaller.

### Step 2: Turning the sentence around

The mean of n values is nearly a bell around the true average μ. So we know this:

*In 95 of 100 cases the mean lies within 1.96 standard errors of the truth.*

That speaks of a known truth and an unknown mean. We need it the other way round. But "within a distance" has no direction. If your dog is at most 2 metres away from you, then you are at most 2 metres away from your dog. So:

*In 95 of 100 cases the truth lies within 1.96 standard errors of the mean.*

$$\bar x-1.96\,\text{SE}\ \le\ \mu\ \le\ \bar x+1.96\,\text{SE}$$

This is a **confidence interval**. For the water it goes from 8.5 − 1.47 = 7.03 to 8.5 + 1.47 = 9.97.

{% include figure.html name="ci-nets" caption="Thirty families in the same situation. The dashed line is the true average, and it is the same for all. Each family takes its samples and gets its own interval. Most of them catch the truth. The marked ones do not, and those families have no way of knowing it." %}

Look closely at what moves in this picture. The truth stands still. The *interval* jumps. Think of a net that is thrown at a fish that does not move. **95 per cent is the success rate of the throw.** It says how good the *recipe* is, just as we judged recipes in the last lesson.

It does not say: "the truth is in *this* interval with a chance of 95 per cent." After the throw the fish is in the net, or it is not. The sentence sounds the same, and nearly everybody says it. But it needs a prior, and in problem 11 you find a case where the two come apart badly. How to get a real chance for the truth is the subject of lesson 14.15.

### Step 3: Five values do not know their own scatter

One step was too quick. We do not know σ. We have put in s, and s has been estimated from the same five values. *It is wrong itself.*

How wrong? For values from a bell the relative error of s is about 1/√(2(n − 1)). For five values that is 1/√8 = 35 per cent. (This is what [lesson 9.9](/math/differential-calculus/linear-approximation-and-error-propagation/) meant when it said that a scatter from five numbers is known only roughly.) Sometimes s is too large, and the interval is needlessly wide. Sometimes the five values lie close together by luck, and then the interval is much too narrow. The second case does the damage: with 1.96 and five values, only 88 of 100 intervals catch the truth, not 95.

The repair is a larger factor. It depends on n only, and it was found in 1908 by William Gosset, who worked for the Guinness brewery and published as "Student". You will read that paper in the lab of this stage. The factors for 95 per cent:

| n | factor | with 1.96 |
| --- | --- | --- |
| 2 | 12.71 | 70 % |
| 3 | 4.30 | 81 % |
| 5 | 2.78 | 88 % |
| 10 | 2.26 | 92 % |
| 30 | 2.05 | 94 % |
| very large | 1.96 | 95 % |

The last column says how many intervals really catch the truth if you use 1.96. The distribution behind these factors is called the **t distribution**, "with n − 1 degrees of freedom".

{% include figure.html name="ci-t" caption="The bell and the t distributions for five values and for two. The fewer values, the more weight lies far out: that is where the scatter was estimated too small by luck." %}

For the water: 2.78 · 0.75 = 2.08. So the interval goes from 6.4 to 10.6, *and the limit lies inside*. Five samples cannot decide the question. To be useful the next sentence should be: with 20 samples, and the same scatter, it would be 2.09 · 1.68/√20 = 0.79, and that would settle it if the mean stays near 8.5.

{% include viz.html type="function-plot" family="nets" %}

*Try it:* take n = 3 and the factor 1.96, and throw a few times. Then change to the right factor. The nets become wide, and many of them wider than needed. That is the price for not knowing σ.

### Step 4: Which ± is it?

You read "8.5 ± something" in a report. There are at least four things that it can mean. For our five samples:

| ± | value | says |
| --- | --- | --- |
| s | 1.7 | how samples differ |
| SE | 0.75 | error of the mean, 2 in 3 |
| 95 %, t | 2.1 | error of the mean, 19 in 20 |
| range | 2.0 | half of largest − smallest |

{% include figure.html name="ci-three" caption="The same five samples with three different error bars. All three are called ± in reports. Only a sentence tells you which one it is." %}

*A bar without that sentence is worth nothing.* Whoever wants to look good shows the shortest one.

And a second question, when you compare two groups. Two means a and b have the errors SE₁ and SE₂. Then the error of the *difference* is $$\sqrt{\text{SE}_1^2+\text{SE}_2^2}$$, if the groups are independent. That is less than SE₁ + SE₂. So two 95 per cent bars may overlap a little, and the difference is clear all the same. With bars of one SE it is the other way round. Say that both SE are 1. The bars are apart as soon as the means differ by more than 2, but the difference is clear only from 1.96 · √2 = 2.77 on. *Never judge by the overlap. Put the bar on the difference.*

### Step 5: Shares and counts

*A share.* p̂ = k/n has the standard error $$\sqrt{\hat p(1-\hat p)/n}$$. That works well if there are at least ten hits and ten misses. For less it fails. With 9 hits in 10 it gives 0.90 ± 0.19, so up to 1.09. A simple repair: *add two hits and two misses before you calculate.* Then 11/14 = 0.79 ± 0.21, so 0.57 to 1.00. (It is a short form of a better formula, which you find in problem 12.)

*Nothing found.* No hit in n tries: then the truth is, with 95 per cent, below 3/n. You know this from [lesson 14.3](/math/probability-and-statistics/random-variables-and-their-distributions/).

*A count.* 36 accidents in a year have the error √36 = 6, if they happen independently.

*No formula at hand.* You want the error of a median, or of something that a long program has worked out. Then let the data play the world: draw n values from your own n values, *with putting back*. Calculate your number. Do it a thousand times. The scatter of the thousand results is about the standard error. This is the **bootstrap**, found by Bradley Efron in 1979. For very few values it is as blind as they are.

*And what no interval tells you.* It knows only the luck of the draw. It does not know that the laboratory's instrument shows 1 too much, that all samples were taken on cold days, or that the five bottles were filled one after the other from the same glass.

## Where the formula comes from

**Where the factor 12.71 comes from.** Let X₁, …, Xₙ be values from a bell with the average μ. Look at

$$t = \frac{\bar X-\mu}{s/\sqrt n}$$

Write the n distances Xᵢ − μ as one arrow in n dimensions. And take the direction in which all coordinates are equal, (1, 1, …, 1). Split the arrow into a part *along* this direction and a part *across* it. By [lesson 12.2](/math/linear-algebra/dot-product-length-and-projection/) the part along has the length √n(X̄ − μ). What is left are the differences Xᵢ − X̄, and their length is √(n − 1) · s. So

$$t = \sqrt{n-1}\cdot\frac{\text{along}}{\text{across}} = \sqrt{n-1}\,\cot\varphi$$

where φ is the angle between the arrow and the direction (1, …, 1). *The unknown σ is gone.* It only makes the arrow longer or shorter, and an angle does not care.

Now comes the good part. A bell in n dimensions is round ([lesson 14.8](/math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/)). So the arrow points in every direction with the same chance. And the question "how large is t?" has become "how near does a random direction come to a given line?"

{% include figure.html name="ci-angle" caption="Two values. All directions are equally likely. The arrow comes within 4.5° of the line of equal values in 5 per cent of all cases, for four sectors of 4.5° are 18° of 360°." %}

*Two values.* The directions lie on a circle. The arrow should be too near to the line in 5 per cent of the cases. The line has two ends, and each has two sides. So 4φ = 0.05 · 360°, and φ = 4.5°. The factor is cot 4.5° = 12.71.

*Three values.* The directions lie on a sphere, and "too near" are two caps around the two ends. A cap of the angle φ has the share (1 − cos φ)/2 of the sphere, for by [lesson 10.11](/math/integral-calculus/areas-volumes-and-lengths/) a slice of a sphere has as much skin as it is high. Two of them: 1 − cos φ = 0.05, so cos φ = 0.95 and φ = 18.2°. The factor is √2 · cot 18.2° = 4.30.

*These are the first two rows of the table*, without any integral. For more values one needs the share of the directions at the angle φ. It is proportional to $$\sin^{n-2}\varphi$$, for the points at this angle form a sphere with the radius sin φ and one dimension less. Put in t = √(n − 1) cot φ. Then sin²φ = 1/(1 + t²/(n − 1)), and dφ gives one more such factor. So the density of t is proportional to

$$\left(1+\frac{t^2}{n-1}\right)^{-n/2}$$

For n = 2 this is 1/(1 + t²): the lighthouse of lesson 14.6. That is why two values are so terribly uncertain. And for large n it goes to $$e^{-t^2/2}$$, by the limit that defines e.

**What the interval needs.** Follow the steps back, and you see the conditions. The values are independent, otherwise σ/√n is wrong. They come from the source that you want to talk about. And the mean is nearly a bell. For many values the central limit theorem takes care of that. For few it must be true of the source itself. People worry most about the last of these three. In practice it is the first that is broken most often.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Estimate, plus and minus a factor times the standard error. The standard error is the scatter of the *estimate*, not of the data. The factor is about 2, and more if you have fewer than thirty values. 95 per cent is the success rate of the recipe. Then ask the question that decides most cases: *how many independent things have I really measured?*
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: An evening without a screen

**Asked.** Eight people measure how long they sleep: one week as always, and one week in which they put the phone away an hour before bed. The gain for each person, in minutes:

$$\begin{aligned} &12,\quad 35,\quad -8,\quad 21, \\[2pt] &40,\quad 5,\quad 28,\quad 19 \end{aligned}$$

How much more do people sleep, and how sure is that?

**Plan.** These are eight *differences*, one for each person. So we have one group of eight independent numbers. Mean, s, standard error, and the factor for n = 8, which is 2.36.

**Work.** The mean is 152/8 = 19. The squares of the distances: 49 + 256 + 729 + 4 + 441 + 196 + 81 + 0 = 1,756.

$$\begin{aligned} s &= \sqrt{\frac{1756}7} = 15.8 \\[4pt] \text{SE} &= \frac{15.8}{\sqrt8} = 5.6 \\[4pt] 2.36\cdot5.6 &= 13.2 \end{aligned}$$

So 19 ± 13 minutes, from 6 to 32.

**Close.** The gain is there, but it may be 6 minutes or half an hour. *That is a more honest result than "19 minutes".* Now see what the pairs have saved us. People differ in their sleep by about σ = 45 minutes. Had we taken eight people with the phone and eight *others* without, then the error of the difference would have been √(45²/8 + 45²/8) = 22.5 minutes, and the interval about ±48. Nothing would have been seen. By looking at each person twice, the differences between the people have dropped out. *Whenever you can, let everybody be their own comparison.* One doubt is left: all eight began with the same kind of week. If the second week had better weather, all eight gained from that too. Half of them should have begun without the phone.

### Example 2: Your move. Parcels that came in time

A shop has two parcel services. Of 600 parcels with the first one 540 came in time. The second one is new: 9 of 10 came in time. "Both 90 per cent", says the report.

- (a) Find the standard error and the 95 per cent interval for the first service.
- (b) Do the same with the same formula for the second one. What is wrong with the result?
- (c) Repair it: add two hits and two misses first.
- (d) How many parcels do you need to know a share near 0.9 to within ± 0.01?
- (e) None of the last 50 parcels was damaged. What can you say about the share of damaged parcels?

<details class="check" markdown="1">
<summary>Part (a): six hundred parcels</summary>

√(0.9 · 0.1/600) = 0.0122, times 1.96 is 0.024. So from 0.876 to 0.924.

</details>

<details class="check" markdown="1">
<summary>Part (b): ten parcels</summary>

√(0.9 · 0.1/10) = 0.095, times 1.96 is 0.186. So from 0.71 to 1.09. A share above 1 does not exist. The formula acts as if p̂ had a bell around it, and with a single miss there is none.

</details>

<details class="check" markdown="1">
<summary>Part (c): the repair</summary>

11 of 14 is 0.786. √(0.786 · 0.214/14) = 0.110, times 1.96 is 0.215. So from 0.57 to 1.00. *The new service may be far better or far worse than the old one.* "Both 90 per cent" hides that.

</details>

<details class="check" markdown="1">
<summary>Part (d): one point</summary>

1.96 · √(0.09/n) = 0.01 gives n = 0.09 · 196² = 3,457.

</details>

<details class="check" markdown="1">
<summary>Part (e): nothing found</summary>

Below 3/50 = 6 per cent, with 95 per cent confidence. "No parcel is ever damaged" would be a different sentence.

</details>

### Example 3: Off the usual path. A hundred and twenty plants

**Asked.** A garden centre tests a new fertiliser on tomatoes. There are six beds with 40 plants each. Three beds, drawn by lot, get the fertiliser. After six weeks every plant is measured. The means of the three beds with it: 52, 47 and 57 cm. Without it: 48, 43 and 50 cm. Within a bed the plants scatter with about 8 cm. By how much does the fertiliser help?

**The wrong turn.** "120 plants with a mean of 52, and 120 with a mean of 47. The scatter of the plants is about 9 cm. So each mean has the error 9/√120 = 0.8, and the difference √2 · 0.8 = 1.2. The fertiliser gives 5 ± 2.3 cm. That is clear."

**What went wrong.** The formula σ/√n is for *independent* values. Forty plants in one bed share the soil, the water and the shade of the same wall. If a bed is good, all forty are good. The third bed with fertiliser is 10 cm better than the second, and both got the same. Such a gap between two means of forty plants cannot come from the plants alone, for their means scatter by only 8/√40 = 1.3 cm.

**How to notice.** Ask: *what was drawn by lot?* Not the plants, but the beds. There were six draws. So you have six values, and not 240.

**The right way.** Take one number for each bed. With: mean 52, squares 0 + 25 + 25 = 50. Without: mean 47, squares 1 + 16 + 9 = 26. Both groups together give the scatter of a bed. For each group count n − 1 and not n: the three distances from their own mean add up to 0, so if you know two of them, you know the third. Only two are free. That makes 2 + 2 = 4 **degrees of freedom**, and you divide by 4:

$$\begin{aligned} s &= \sqrt{\frac{50+26}{4}} = 4.36 \\[4pt] \text{SE} &= 4.36\cdot\sqrt{\tfrac13+\tfrac13} = 3.56 \end{aligned}$$

The factor for 4 degrees of freedom is 2.78, as with five values. So 5 ± 9.9 cm, from −5 to 15.

{% include figure.html name="ci-beds" caption="The six beds. Each small point is a plant, each long mark the mean of a bed. The beds of one group differ from each other as much as the groups do. Measuring more plants in the same six beds would not help." %}

**Close.** *The test has decided nothing.* It was not useless: now one knows how much beds differ, and can plan. With 4.36 cm for a bed and 12 beds in each group the error would be 4.36 · √(2/12) = 1.8 cm. That needs more beds, not more plants. The same mistake goes by many names: 100 cells from three mice, 30 pupils in each of two classes, 1,000 readings of a sensor within one minute.

## What people get wrong

**Confusing the scatter with the error of the mean.** *How to notice:* does the number shrink when you take more data? s does not, SE does.

**Believing that 95 per cent of the *values* lie in the interval.** With a large n hardly any do. *How to notice:* the interval speaks about μ.

**Using 1.96 for a handful of values.** *How to notice:* n is below 30, and you have not looked up a factor.

**Counting plants in place of beds.** *How to notice:* ask what was drawn by lot, and what would be alike if you did it again.

**Judging by overlapping bars.** *How to notice:* you look at two bars and not at one difference.

**Forgetting what luck does not cover.** *How to notice:* a wrong instrument has a very small standard error.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. You need some factors for 95 per cent: 3.18 for n = 4, 2.31 for n = 9.

### Warm-up

**1.** In 36 nights a hotel had a mean of 71 guests, with s = 12.

- (a) What is the standard error?
- (b) Give the 95 per cent interval for the long-run average.
- (c) Between which numbers do about 95 per cent of the *nights* lie, if the nights follow a bell?
- (d) The manager wants the interval in (b) half as wide. How many nights does that take?
- (e) Can the interval in (c) be made half as wide in this way?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 12/√36 = 2.

(b) 71 ± 1.96 · 2, so about 67 to 75.

(c) 71 ± 24, so 47 to 95.

(d) Four times as many: 144.

(e) No. The nights are as different as they are.

**Check.** The two intervals differ by the factor √36 = 6: 24/4 = 6. ✓

**Answer:** (a) 2. (b) 67 to 75. (c) 47 to 95. (d) 144. (e) No.

</details>

**2.** True or false? "The 95 per cent interval for the mean height of the trees in a forest, from 100 trees, is 18.2 to 19.8 m."

- (a) 95 per cent of the trees are between 18.2 and 19.8 m high.
- (b) If one took many samples of 100 trees and made such an interval each time, about 95 per cent of the intervals would contain the true mean.
- (c) The mean of the 100 trees is 19.0 m.
- (d) The next sample of 100 trees will have a mean between 18.2 and 19.8 m with a chance of 95 per cent.
- (e) A 99 per cent interval from the same data would be narrower.
- (f) The trees scatter with about s = 4 m.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. The interval speaks about the mean.

(b) True. That is the definition.

(c) True. It lies in the middle.

(d) False. The next mean has its own error too. The difference of two such means has the error √2 · SE, so the chance is only P($$\lvert Z\rvert$$ < 1.96/√2) = P($$\lvert Z\rvert$$ < 1.39) = 0.83.

(e) False. A net that catches more often must be wider: 2.58 in place of 1.96.

(f) True. Half the width is 0.8 = 1.96 · SE, so SE = 0.41 and s = 0.41 · √100 = 4.1.

**Check.** With s = 4.1 about 95 per cent of the trees lie between 11 and 27 m, a much wider range than in (a). ✓

**Answer:** True: (b), (c), (f). False: (a), (d), (e).

</details>

**3.** Four measurements of the depth of a well, in metres: 20.1, 19.7, 20.6 and 20.4.

- (a) Find the mean, s and the standard error.
- (b) Give the 95 per cent interval.
- (c) What would you have written with 1.96? How often would such an interval catch the truth, roughly? Use the table of the lesson.
- (d) The measuring tape is stretched by 1 per cent. What does the interval know about that?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 80.8/4 = 20.2. The squares: 0.01 + 0.25 + 0.16 + 0.04 = 0.46. s = √(0.46/3) = 0.392, SE = 0.392/2 = 0.196.

(b) 3.18 · 0.196 = 0.62. So 19.6 to 20.8 m.

(c) ±0.38. Between 81 per cent (three values) and 88 per cent (five values). Exactly it is 86.

(d) Nothing. All four are wrong by 0.2 m in the same direction.

**Check.** 0.62/0.38 = 1.6, and 3.18/1.96 = 1.6. ✓

**Answer:** (a) 20.2, 0.39 and 0.196. (b) 19.6 to 20.8 m. (c) ±0.38, about 86 per cent. (d) Nothing.

</details>

**4.** Two glues are tested. The first holds 10.0 with a standard error of 1.0, the second 13.0 with a standard error of 1.0 (in newtons, from many samples each).

- (a) Give both 95 per cent intervals. Do they overlap?
- (b) Give the interval for the difference. Does it contain 0?
- (c) At which distance do two such intervals just touch? At which distance does the interval of the difference just touch 0?
- (d) So what does it mean if two 95 per cent intervals do not overlap? And if they do?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 8.0 to 12.0 and 11.0 to 15.0. Yes, from 11 to 12.

(b) SE = √(1 + 1) = 1.41. 3.0 ± 2.77, so from 0.2 to 5.8. It does not contain 0. *The second glue is better, although the bars overlap.*

(c) They touch at 2 · 1.96 = 3.92. The difference is clear from 2.77 on.

(d) No overlap: there is a clear difference. Overlap: you do not know yet, calculate the difference.

**Check.** 2.77/3.92 = 1/√2. The worst case adds the errors, luck adds their squares. ✓

**Answer:** (a) Yes. (b) 0.2 to 5.8, no. (c) 3.92 and 2.77. (d) Only "no overlap" decides.

</details>

**5.** A town had 36 bicycle accidents last year and 25 this year. "Our new lanes have cut the accidents by 31 per cent", says the mayor.

- (a) How large is the error of each count, if accidents happen independently?
- (b) How large is the difference, and its error?
- (c) Give the 95 per cent interval for the difference. What do you say to the mayor?
- (d) How large would the two counts have to be, with the same 31 per cent, to be clear?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 6 and 5.

(b) 11, with the error √(36 + 25) = 7.8.

(c) 11 ± 15.3, so from −4 to 26. The numbers are compatible with no effect at all, and also with a very large one.

(d) If both are c times as large, the difference is 11c and the error 7.8√c. 11c > 1.96 · 7.8 · √c needs √c > 1.39, so c > 1.93: about 70 and 48.

**Check.** 69.6 − 48.3 = 21.3, and 1.96 · √117.9 = 21.3. ✓

**Answer:** (a) 6 and 5. (b) 11 ± 7.8. (c) −4 to 26. (d) About twice as large.

</details>

### In the wild

**6.** A week before an election 1,000 people are asked. Party A has 33 per cent, party B has 31. The newspaper writes: "A leads by 2 points. Margin of error: 3 points."

- (a) Where do the 3 points come from?
- (b) Whoever says A does not say B. So the two shares are not independent. Let each person count +1 for A, −1 for B and 0 for everything else. What is the variance of this number?
- (c) Give the interval for the lead.
- (d) How many people would one have to ask so that a lead of 2 points is clear?
- (e) Name two errors that are not in this ±.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A difference of two shares from the *same* sample.

(a) 1.96 · √(0.33 · 0.67/1000) = 0.029.

(b) E(X) = 0.02 and E(X²) = 0.33 + 0.31 = 0.64. So the variance is 0.64 − 0.0004 = 0.64.

(c) √(0.64/1000) = 0.0253, times 1.96 is 0.050. So 2 ± 5 points, from −3 to 7.

(d) 1.96 · 0.8/√n = 0.02 gives √n = 78.4, so n = 6,147.

(e) People who do not answer or do not say the truth. People who change their mind within the week. People who cannot be reached.

**Check.** If one wins what the other loses, the error of the lead is nearly twice that of one share: 5.0 against 2.9. With only two parties it would be exactly twice. ✓

**Answer:** (a) 1.96 standard errors. (b) 0.64. (c) −3 to 7 points. (d) 6,147.

</details>

**7.** Nine flats in a quarter are to let, for 480, 520, 560, 610, 640, 700, 750, 890 and 2,100 a month.

- (a) Give the mean and the usual 95 per cent interval. (s = 501.) What does the ninth flat do?
- (b) Now the median. The chance that a random flat is cheaper than the true median is ½. How likely is it that at most one of nine is cheaper?
- (c) So how likely is it that the true median lies between the second and the eighth of the sorted values?
- (d) Give this interval. Which condition of the usual interval did you not need?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One giant among nine values. Ask for something that a giant cannot move.

(a) 7,250/9 = 806, SE = 501/3 = 167, 2.31 · 167 = 386. So 420 to 1,192. The ninth flat has pulled up the mean and has made the interval useless.

(b) (1 + 9)/2⁹ = 10/512 = 0.0195.

(c) It lies below the second value only if at most one flat is cheaper, and above the eighth only if at most one is dearer. So 1 − 2 · 0.0195 = 0.961.

(d) 520 to 890. No bell was needed, and no σ. *Only that the flats were drawn independently.* It would be the same if the last flat cost 21,000.

**Check.** With the first and the ninth value it would be 1 − 2/512 = 0.996: 480 to 2,100. A safer and much wider net. ✓

**Answer:** (a) 806, 420 to 1,192. (b) 0.0195. (c) 0.96. (d) 520 to 890, no bell.

</details>

**8.** A new mouthwash is tested against colds. Of 400 people with it 12 got a cold, of 400 without it 24.

- (a) By how many percentage points is the risk smaller? Give the 95 per cent interval.
- (b) The quotient of the two risks is 0.5. For the *logarithm* of a quotient of two small shares the error is about √(1/12 + 1/24). Where does this come from? *Hint: the relative error of a count k is 1/√k.*
- (c) Give the interval for the quotient.
- (d) How many people must use the mouthwash so that one cold is avoided? Give the range.
- (e) The advertisement says "halves the risk". The critic says "helps 3 people in 100". Who is right?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two shares, compared once by subtracting and once by dividing.

(a) 0.03 and 0.06. SE = √(0.03 · 0.97/400 + 0.06 · 0.94/400) = 0.0146. So 0.0300 ± 0.0287, from 0.13 to 5.87 points.

(b) ln of a quotient is a difference of logarithms. The error of ln k is the relative error of k, 1/√k. Errors of a difference add as squares.

(c) √(0.0833 + 0.0417) = 0.354. ln 0.5 = −0.693, and −0.693 ± 0.693 goes from −1.386 to 0.000. So from 0.25 to 1.00. (With shares that are not quite small the error is a bit less than 0.354, so 1.00 is just outside, as in (a).)

(d) 1/0.03 = 33. The range goes from 1/0.0587 = 17 to 1/0.0013 = 770. *Nearly undetermined.*

(e) Both. *A quotient without the risk itself always sounds large.* And both should say that "no effect" is only just outside.

**Check.** $$e^{-1.386}$$ = 0.25 and e⁰ = 1. The interval is not even around 0.5: a quarter below, a half above. For quotients that is right. ✓

**Answer:** (a) 0.13 to 5.87 points. (c) 0.25 to 1.0. (d) 33, between 17 and 770. (e) Both.

</details>

**9.** A doctor's scale is tested with a weight of exactly 50 kg. Ten weighings have a mean of 50.32 kg and s = 0.15 kg.

- (a) Give the 95 per cent interval for what the scale shows on the average. (Factor 2.26.)
- (b) What does it tell you about the scale?
- (c) A patient is weighed once: 68.4 kg. Correct the value. How uncertain is it? Take 0.15 as known.
- (d) The patient is weighed 100 times. How uncertain is the result now? *Hint: the correction has an error too.*

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two kinds of error. One is new with each weighing, one is the same each time.

(a) SE = 0.15/√10 = 0.047, times 2.26 is 0.107. So 50.21 to 50.43 kg.

(b) 50 is far outside. The scale shows about 0.32 too much.

(c) 68.4 − 0.32 = 68.08 kg. The error: √(0.15² + 0.047²) = 0.157. So ±0.31 for 95 per cent.

(d) √(0.15²/100 + 0.15²/10) = √(0.000225 + 0.00225) = 0.050. *Below 0.047 it will never go, whatever you do with the patient.* One must weigh the test weight more often.

**Check.** (c) and (d) take for granted that the scale is off by the same amount at 68 kg as at 50. If it is off by a factor, 0.32 becomes 0.32 · 68/50 = 0.44. ✓

**Answer:** (a) 50.21 to 50.43 kg. (b) Shows 0.32 kg too much. (c) 68.08 ± 0.31 kg. (d) SE 0.050 kg.

</details>

**10.** How well does one know the scatter itself?

- (a) The sum of the squares, divided by σ², has the average n − 1 and the variance 2(n − 1). Show that s² has the relative error √(2/(n − 1)), and s about half of it.
- (b) How large is it for n = 5, and for which n is it 10 per cent?
- (c) For n = 5 the sum of the squares divided by σ² lies with 95 per cent between 0.484 and 11.14. Find the interval for σ of the lead in the tap water (sum of squares 11.24).
- (d) Two students measure the same thing with the same instrument, five times each. One finds s = 0.8, the other s = 1.5. Must one of them have been careless?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An estimate like every other, with an error of its own.

(a) s² is the sum divided by n − 1. The relative error of the sum is √(2(n − 1))/(n − 1) = √(2/(n − 1)). A root halves small relative errors, by lesson 9.9. So 1/√(2(n − 1)).

(b) 1/√8 = 0.35. And 1/√(2(n − 1)) = 0.1 gives n = 51.

(c) σ² lies between 11.24/11.14 = 1.009 and 11.24/0.484 = 23.2. So σ lies between 1.0 and 4.8.

(d) No. Each s has an error of 35 per cent, so their quotient has about 50 per cent. A quotient of 1.9 is about 1.3 such errors away in the logarithm, and that is ordinary.

**Check.** (d) ln(1.5/0.8) = 0.63, and √2 · 0.35 = 0.50. 0.63/0.50 = 1.3. ✓

**Answer:** (b) 0.35, and n = 51. (c) 1.0 to 4.8. (d) No.

</details>

### Stretch

**11.** A strange instrument shows either exactly 1 too much or exactly 1 too little, each with the chance ½. You measure θ twice. The recipe: *if the two values differ, say their mean. If they are equal, say the value minus 1.*

- (a) How often is the recipe right? So it is a "75 per cent interval" of the width 0.
- (b) You have measured 7 and 9. How sure are you now that θ = 8?
- (c) You have measured 9 and 9. How sure are you that θ = 8?
- (d) What does this say about the sentence "the truth is in my interval with 95 per cent"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The values differ in half of the cases, and then the mean is exactly θ. In the other half both are θ + 1 or both are θ − 1, and "minus 1" is right in one of two cases. Together ½ + ¼ = ¾.

(b) Completely. The one must be θ + 1 and the other θ − 1.

(c) θ is 8 or 10. The data do not tell which. If you have no other knowledge, ½.

(d) The recipe has the success rate 75 per cent. But in no single case is 75 per cent the right degree of belief. *The rate belongs to the recipe. For the single case you may know more.* If your data look special, use what you see.

**Check.** ½ · 1 + ½ · ½ = ¾. The rate is the average over the cases. ✓

**Answer:** (a) 0.75. (b) Certain. (c) ½. (d) It is about the recipe.

</details>

**12.** Better intervals for a share. The world p belongs to the interval if the seen share is not too far off *by the measure of this world*: $$\lvert p̂-p\rvert$$ ≤ z√(p(1 − p)/n).

- (a) Where is the difference to the usual formula?
- (b) Square it, and write it as a quadratic inequality for p.
- (c) Show that the middle of the interval is (k + z²/2)/(n + z²). What does this say for z = 1.96?
- (d) Find the interval for 9 of 10. Compare it with Example 2.
- (e) Can it ever go below 0 or above 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The root contains the *tested* p and not the estimate p̂.

(b) n(p̂ − p)² ≤ z²p(1 − p), so

$$(n+z^2)p^2-(2n\hat p+z^2)p+n\hat p^2\le0$$

(c) The middle of the two zeros is (2np̂ + z²)/(2(n + z²)) = (k + z²/2)/(n + z²). For z = 1.96 z² is 3.84. So nearly (k + 2)/(n + 4): *two hits and two misses more.*

(d) 13.84p² − 21.84p + 8.1 ≤ 0. The zeros are (21.84 ± √(476.99 − 448.42))/27.68 = (21.84 ± 5.35)/27.68, so 0.60 and 0.98. The simple repair gave 0.57 to 1.00.

(e) No. Look at n(p̂ − p)² ≤ z²p(1 − p). For p below 0 or above 1 the right side is negative, and a square is never below a negative number. So no such p belongs to the interval. *A world with an impossible chance is never asked.*

**Check.** Put p = 0.6 into the condition: $$\lvert 0.9-0.6\rvert$$ = 0.30, and 1.96 · √(0.24/10) = 0.304. Just inside. ✓

**Answer:** (c) (k + 2)/(n + 4), nearly. (d) 0.60 to 0.98. (e) No.

</details>

**13.** Only two values, x and y, from a bell with unknown μ and unknown σ.

- (a) How likely is it that μ lies between x and y?
- (b) The angle picture of the lesson: which angle belongs to "μ is exactly at x"? Check (a) with it.
- (c) So [x, y] is a 50 per cent interval. By which factor must you stretch it, around its middle, for 95 per cent?
- (d) You have the values 8.1 and 8.3. Give the 95 per cent interval.
- (e) With three values: how likely is it that μ lies between the smallest and the largest? Is a bell needed for this?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each value lies above μ with ½. μ is between them if one is above and one below: ½.

(b) The arrow is (x − μ, y − μ). For μ = x it points along the axis of y, and that makes 45° with the direction (1, 1). μ is between them if the arrow is more than 45° away from this line, and that holds for half of all directions. ✓

(c) The mean is (x + y)/2 and s = $$\lvert x-y\rvert$$/√2. So SE = s/√2 = $$\lvert x-y\rvert$$/2, half the length. At 50 per cent the factor is cot 45° = 1. At 95 per cent it is 12.71. So 12.71 times as long.

(d) 8.2 ± 12.71 · 0.1 = 8.2 ± 1.3. From 6.9 to 9.5. *Two values that agree so well prove nearly nothing*, for they may agree by luck.

(e) Not between them only if all three are above or all three below: 2/8. So ¾. It needs only that each value lies above with ½, so μ must be the median. No bell.

**Check.** For three values 0.75 lies between ½ and 1, and with nine values it would be 1 − 2/512, as in problem 7. ✓

**Answer:** (a) ½. (b) 45°. (c) 12.71. (d) 6.9 to 9.5. (e) ¾, no bell.

</details>

## In a paper

Evan Miller, "Adding error bars to evals: a statistical approach to language model evaluations", arXiv 2411.00640, 2024. Language models are compared by letting them answer thousands of questions. The share of right answers is printed in a table, and the largest number in each row is printed in bold. The author calls this a "'highest number is best' mentality" and asks for error bars. Nearly all the mathematics of the paper is in this lesson.

**Count along.** The paper begins with two invented models, "Galleon" and "Dreadnought", and three real collections of questions. Right answers in per cent:

| Test | Questions | G | D |
| --- | --- | --- | --- |
| MATH | 5,000 | 65.5 | 63.0 |
| HumanEval | 164 | 83.6 | 86.7 |
| MGSM | 2,500 | 75.3 | 78.0 |

Two wins to one for Dreadnought, and with the larger margins. So Dreadnought is better?

**Work it.**

- (a) Find the standard error of each of the six shares.
- (b) Take the two models as independent. Give the 95 per cent interval of the difference for each test. What is decided?
- (c) MGSM consists of 250 school problems, each in ten languages. Whoever solves a problem in Spanish probably solves it in French too. If the answers to one problem have the correlation ρ, the variance of the mean is larger by the factor 1 + 9ρ. On real models the author found that the true standard error was 1.88 times the simple one. Which ρ is that? How many independent questions are the 2,500 worth?
- (d) Both models answer the *same* questions. Hard questions are hard for both. So the scores have a correlation r, and the error of the difference is $$\sqrt{\text{SE}_G^2+\text{SE}_D^2-2r\,\text{SE}_G\,\text{SE}_D}$$. For MATH r is 0.50 with 0.7 and 0.7. For MGSM it is 0.37, with the corrected errors 1.6 and 1.5. Give both intervals.
- (e) How many questions does one need to see a difference of 3 points? The author takes 1/9 for the variance of one difference, and asks for (1.96 + 0.84)² in place of 1.96². (Then the difference is not only seen, but seen in 80 of 100 cases. The next lesson explains why.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) √(p(1 − p)/n): MATH 0.67 and 0.68 points, HumanEval 2.89 and 2.65, MGSM 0.86 and 0.83.

(b) MATH: √(0.67² + 0.68²) = 0.95, so +2.5 ± 1.9. HumanEval: 3.92, so −3.1 ± 7.7. MGSM: 1.195, so −2.7 ± 2.3. One clear win for each, and 164 questions decide nothing.

(c) 1 + 9ρ = 1.88² = 3.53, so ρ = 0.28. And 2,500/3.53 = 708. *Ten languages are worth not ten questions, but fewer than three.*

(d) MATH: √(0.49 + 0.49 − 0.49) = 0.7, so +2.5 ± 1.4. MGSM: √(2.56 + 2.25 − 1.78) = 1.74, so −2.7 ± 3.4. *The win on MGSM is gone.*

(e) 2.80² · (1/9)/0.03² = 7.84 · 123.5 = 968. (The author keeps one more digit and gets 969.)

</details>

**What came out.** Of three rows one is decided, and it is the one that Galleon has won. The author writes that a careful look leads "to the opposite conclusion" of the first one. Be careful with this sentence. *Not decided does not mean equal.* On MGSM the interval goes from −6.1 to 0.7. Most of it lies on the side of Dreadnought. What you may say is: Galleon is better on MATH, and the two other tests leave the question open. The advice of the paper in our words: print n and the standard error next to each score. Count the groups, not the questions, if questions come in groups. Compare question by question, for this is free. And calculate before the test whether it can show anything at all.

**Read closely.** Three things.

*Numbers that do not fit.* The table at the beginning of the paper gives Dreadnought 87.7 on HumanEval, and −3.1 as the difference. But 83.6 − 87.7 is −4.1. The second table has 86.7, and that fits. The same table gives 3.2 and 3.0 as the standard errors there, where we have found 2.9 and 2.7. Can they be larger than ours? No. A score between 0 and 1 satisfies x² ≤ x, so its variance is at most p(1 − p), and only pure hits and misses reach that. And from 3.2, 3.0 and r = 0.64 one gets 2.6 for the difference, while the paper has 2.1. All these models are invented, and nothing depends on it. *But you have found it with a pocket calculator, and that is the point.*

*From where are the questions drawn?* The author supposes that they "were drawn at random from a (hypothetical, infinite, unseen) super-population of questions". Nobody has drawn them. Somebody has written them. The interval tells what would happen with other questions *of the same kind*. Whether this kind is what you need, no interval says. It is the instrument that shows 1 too much.

*"At least 1,000 questions".* The paper says that new collections "should contain at least 1,000 questions". This follows from the numbers that were put in: 3 points, and a variance of 1/9. For a difference of 1 point it is nine times as many. *A rule of thumb is a formula with the inputs left out. Put yours in.*

**Four things for a reader.** First, look for n, and then for the number of independent things. Second, a table without errors is a list of guesses. Third, when two things are compared, ask whether they were tested on the same cases. Fourth, for shares you can always work out the standard error yourself: √(p(1 − p)/n), at most 1/(2√n).

## In code

Optional. Nothing later depends on it.

How often does a 95 per cent interval really catch the truth? The program throws many nets: once with values from a bell, and once with waiting times, which are very lopsided. Each time with 1.96 and with the right factor.

```python
"""How often does a 95 per cent interval really catch the truth?"""
import math
import random

FACTOR = {2: 12.71, 3: 4.30, 5: 2.78, 10: 2.26, 30: 2.05, 100: 1.98}


def interval(values, factor):
    """Mean plus and minus a factor times the standard error."""
    n = len(values)
    mean = sum(values) / n
    var = sum((v - mean) ** 2 for v in values) / (n - 1)
    half = factor * math.sqrt(var / n)
    return mean - half, mean + half


def caught(source, truth, n, factor, throws):
    """Share of intervals that contain the truth."""
    hits = 0
    for _ in range(throws):
        low, high = interval([source() for _ in range(n)], factor)
        hits += low <= truth <= high
    return hits / throws


if __name__ == "__main__":
    rng = random.Random(12)
    bell = lambda: rng.gauss(8.5, 1.7)
    waits = lambda: rng.expovariate(1 / 8.5)
    print("              bell           waiting times")
    print("   n     1.96    right     1.96    right")
    for n, factor in FACTOR.items():
        throws = 200000 // n
        row = [caught(source, 8.5, n, f, throws)
               for source in (bell, waits) for f in (1.96, factor)]
        print(f"{n:4}" + "".join(f"{100 * v:9.1f}" for v in row))
```

It prints:

```text
              bell           waiting times
   n     1.96    right     1.96    right
   2     69.9     95.1     63.1     91.1
   3     81.2     95.0     73.7     88.4
   5     87.7     94.9     81.1     88.0
  10     91.6     94.9     87.0     89.9
  30     93.8     95.1     91.7     93.0
 100     94.5     94.7     93.3     95.0
```

For the bell the right factor keeps its promise from two values on. For the waiting times it does not, since they are no bell, and for them you need about a hundred values. *With 1.96 and three values you catch the truth in 81 or even 74 of 100 cases, and believe in 95.*

**Your turn.** Take the nine flats of problem 7 and try the bootstrap: draw nine rents from the nine, with putting back, and calculate the mean and the median. Do it 10,000 times. How much do the two scatter, and between which values lie the middle 95 per cent?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
flats = [480, 520, 560, 610, 640, 700, 750, 890, 2100]
rng = random.Random(4)
median = lambda v: sorted(v)[len(v) // 2]
average = lambda v: sum(v) / len(v)
for name, what in (("mean", average), ("median", median)):
    results = sorted(what([rng.choice(flats) for _ in flats])
                     for _ in range(10000))
    middle = average(results)
    error = math.sqrt(average([(r - middle) ** 2 for r in results]))
    print(f"{name:7} {what(flats):6.0f}   standard error {error:4.0f}   "
          f"middle 95 %: {results[250]:.0f} to {results[9749]:.0f}")
```

```text
mean       806   standard error  157   middle 95 %: 582 to 1154
median     640   standard error   91   middle 95 %: 520 to 890
```

For the median you get 520 to 890, the same as by counting in problem 7. For the mean the interval is lopsided: 224 below 806 and 348 above it. The usual formula cannot do that. *No bell was used, and no formula. The data have played the world.* But remember that these nine flats are all that the program knows. A tenth flat for 5,000 would surprise it. And the interval for the mean is too short, for the bootstrap knows nothing of the larger factor of Step 3. With nine values from a bell its "95 per cent" catch the true mean in only about 89 of 100 cases, with nine waiting times in about 85. *It replaces a missing formula, not missing data.*

</details>
