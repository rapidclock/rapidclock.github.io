---
title: "The Law of Large Numbers and the Central Limit Theorem"
description: "The best schools of a country are small. So are the worst. You learn why, and with it the most useful fact of statistics: an average of n values is wrong by about σ/√n. You see why averages settle although luck is never paid back, why sums of almost anything turn into the same bell curve, and how fast. And you learn to recognise the cases where all of this fails: one giant among the values, a common cause, a product in place of a sum. In the paper a very wide neural network turns out to be nothing but a bell curve, before it has learned anything."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/probability-and-statistics/tail-bounds/
  - /math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/
next:
  - /math/probability-and-statistics/estimating-parameters/
---

## The problem

In the late 1990s many people in America came to believe that small schools teach better than large ones. They had looked at lists. Among the best schools there were strikingly many small ones. Foundations and government agencies gave large sums, together more than a billion dollars, to found small schools and to split large ones.

The statistician Howard Wainer and a colleague looked at the 1,662 schools of Pennsylvania that had reading scores for the fifth class. Of the 50 best schools, six were among the 50 smallest. By pure chance one would expect one or two. So the lists were right.

Then they did something very simple. *They looked at the other end of the list.* Of the 50 worst schools, nine were among the 50 smallest.

**How can small schools be the best and the worst at the same time?**

The answer has nothing to do with teaching. It is a formula with a root in it, and Wainer calls it "the most dangerous equation": dangerous if you do *not* know it.

## Building the idea

### Step 1: Averages settle

Take independent values from the same source, each with the average μ and the standard deviation σ. Their average $$\bar X$$ has the average μ too. And by [lesson 14.5](/math/probability-and-statistics/variance-and-covariance/) its standard deviation is

$$\sigma_{\bar X} = \frac{\sigma}{\sqrt n}$$

With n it goes to 0. Chebyshev tells you what that means:

$$P\bigl(\lvert\bar X-\mu\rvert\ge\varepsilon\bigr)\le\frac{\sigma^2}{n\varepsilon^2}\to0$$

This is the **law of large numbers**. The more values you take, the less likely it is that their average is off by more than ε, however small an ε you have chosen. It is the reason why a chance can be *measured*: the share of heads in many flips tells you the chance of heads. It is why an insurance can live, and a casino, and why you may trust a survey.

Now the most common misunderstanding. A coin has shown ten heads in a row. "By the law of large numbers there must now come more tails, to make up for it." No. The coin knows nothing about the ten heads. After 10,000 further flips they are still there. *They are not paid back. They are drowned.*

{% include figure.html name="cl-settle" caption="The same twelve runs of a coin, twice. On the left the share of heads: it settles. On the right the number of heads minus half of the flips: it does not settle at all, the runs wander further and further apart. The thick curves lie 2σ above and below." %}

Look at the numbers. The number of heads has the standard deviation ½√n.

| Flips | Heads off by | Share off by |
| --- | --- | --- |
| 100 | 5 | 0.05 |
| 10,000 | 50 | 0.005 |
| 1,000,000 | 500 | 0.0005 |

The sum strays *further*, the share comes *nearer*. Both are the same √n. It grows, but more slowly than n.

### Step 2: The root, and what it costs

σ/√n is a hard law for everybody who measures. Half the error needs *four times* the data. One more correct digit needs *a hundred times* the data. This is why studies with thousands of patients are done, and why they are so expensive.

And now the schools. Say that a pupil scores 500 on the average with σ = 100, in *every* school, whatever its size. A school with 25 pupils in the class then has an average of 500 ± 20. A school with 400 pupils has 500 ± 5.

Who gets more than 540? A small school needs 2σ of luck. If the averages follow a bell, and Step 3 shows that they do, that happens in 2.3 per cent of them, so in 23 of 1,000. A large school needs 8σ. That does not happen. So all the schools above 540 are small. *And all the schools below 460 are small too, for the same reason.* No school is better than another here. The small ones only have the louder luck.

{% include figure.html name="cl-schools" caption="600 invented schools that are all equally good. Each point is the average of one school. The two curves are 500 plus and minus two times 100/√n. The best ten and the worst ten are marked, and they are all on the left." %}

You find the same funnel wherever groups of different size are compared: the counties with the lowest *and* the highest rate of a rare cancer, the safest *and* the most dangerous towns, the best *and* the worst doctors, the products with five stars *and* with one. *Before you explain the top of such a list, look at the bottom, and at the sizes.*

### Step 3: Why it is always the same bell

We know how wide the distribution of a sum is. What is its shape? Take something that is as far from a bell as possible: a number that is 0, 1 or 6, with the chances 0.5, 0.4 and 0.1. Add independent copies of it.

{% include figure.html name="cl-grow" caption="The sum of 1, 3, 10 and 40 copies of the same lopsided number, each drawn so that the average is in the middle and σ has the same length. The curve over them is the bell." %}

After 40 copies you can hardly see any more where the sum came from. Try it with other shapes:

{% include viz.html type="function-plot" family="adding" %}

*Try it:* take the two humps and let n grow from 1 to 10, step by step. New hills appear between the old ones, until they grow together. Then take the wild number, which is mostly small and rarely huge, and go up to 40.

This is the **central limit theorem**. Let S be the sum of n independent values from the same source, with a finite σ. Then for large n

$$P\left(\frac{S-n\mu}{\sigma\sqrt n}\le z\right)\approx\Phi(z)$$

and the difference goes to 0. *The sum forgets everything about its parts except μ and σ.*

Why? One reason is counting. To get an extreme sum, nearly all parts must pull in the same direction, and there are few ways for that. For a sum in the middle there are very many ways. That explains a hill, but not why it is *this* hill. The other reason is deeper. Suppose that there is some final shape. Then adding two sums that have it must give this shape again, since that is only a longer sum. *A final shape must survive addition.* In [lesson 14.8](/math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/) you saw one curve that does: bell plus bell is a bell. Among all curves with a finite σ it is the only one.

The values need not even come from the same source. It is enough that there are many, that they are independent, and that *none of them dominates*. The height of a person, the error of a measurement, the noise in a wire: many small causes, added. That is why you meet the bell so often.

### Step 4: How to use it

Three numbers are enough: nμ, σ√n, and the table.

A gambler has the chance 0.6 to win a bet, and plays 100 times. In [lesson 8.5](/math/limits-and-continuity/limits-of-sequences/) it was said that 56 wins are needed to be ahead, and that 18 gamblers in 100 do not get them. Now we can check it. The number of wins has the average 60 and σ = √(100 · 0.6 · 0.4) = 4.90. Too few means 55 or fewer.

*A small trick.* The bell is continuous, but wins are whole numbers. The bar for 55 reaches from 54.5 to 55.5. So take 55.5 as the limit:

$$\begin{aligned} P(W\le55) &\approx \Phi\left(\frac{55.5-60}{4.90}\right) \\[4pt] &= \Phi(-0.918)=0.179 \end{aligned}$$

The exact value is 0.179 as well. Without this **half step** you would get 0.154. The larger σ is, the less it matters.

### Step 5: When there is no bell

*One giant.* If a single value can be as large as all others together, the sum follows this one value. Incomes, damages by earthquakes, sizes of files. In the lighthouse problem of [lesson 14.6](/math/probability-and-statistics/continuous-distributions/) there is no finite σ, not even an average. There the average of a thousand points is no better than one point. You prove it in problem 12.

*A common cause.* If the values hang together, σ/√n is too small. If only neighbours are alike, as with the winter days in Problem 9, the error still falls like 1/√n, but it is several times larger. If all values share the same error, this error does not shrink at all. A thousand readings of a watch that is slow are all slow.

*Too far out.* The theorem says that the *difference* goes to 0. If the true chance is one in a million, and the bell says one in ten million, then the difference is tiny, and the answer is wrong by the factor 10. For the far ends use a bound from [lesson 14.9](/math/probability-and-statistics/tail-bounds/).

*A product.* Causes that multiply do not give a bell. But their logarithms add. So the *logarithm* is a bell. Example 3 is about that.

*Too few, and lopsided.* How many are enough? If the source is even on both sides, five or ten. If it is lopsided, more, since the lopsidedness fades only like 1/√n. For waiting times like those in the night pharmacy, the chance to be more than 2σ above the average is 0.041 for a sum of 5, 0.032 for 30 and 0.028 for 100. The bell says 0.023.

## Where the formula comes from

**With probability one.** Chebyshev says that for each large n the average is *probably* near μ. In lesson 8.5 we claimed more: that the share of wins really has a limit, *with probability one*. Here is the proof for shares, with Hoeffding's inequality. The chance that the share after exactly n bets is off by ε or more is at most $$2e^{-2n\varepsilon^2}$$. The chance that this happens *at any time after* the m-th bet is at most the sum of all these, by the union bound. That is a geometric series:

$$\sum_{n>m}2e^{-2n\varepsilon^2} \le \frac{2\,e^{-2m\varepsilon^2}}{1-e^{-2\varepsilon^2}}$$

As m grows, this goes to 0. So the chance to leave the strip ±ε again and again, for ever, is smaller than every positive number. It is 0. This holds for ε = 0.1, for 0.01, for 0.001 and so on, and these events can be numbered: the first, the second, the third. By the union bound the chance that any of them happens is at most 0 + 0 + 0 + … = 0. *What is left are the runs with a limit.* With Chebyshev alone this would not have worked, since the sum of 1/n is infinite.

**The bell, by exchanging one value at a time.** Let the values have the average 0 and the variance 1, otherwise move and stretch them. Let $$S=(X_1+\dots+X_n)/\sqrt n$$. Next to it take independent standard bells $$Z_1,\dots,Z_n$$. Their sum $$T=(Z_1+\dots+Z_n)/\sqrt n$$ is *exactly* a standard bell. We go from S to T by exchanging one value after the other, and watch how much changes.

To watch, take any smooth function f, and look at E(f(S)). If this is nearly the same as E(f(T)) for every smooth f, then S and T have nearly the same distribution, for a stair can be made from smooth functions with a very short slope. Let R be the part of the sum that is not exchanged at the moment. By Taylor's formula

$$\begin{aligned} f\Bigl(R+\tfrac{X}{\sqrt n}\Bigr) = {}& f(R)+f'(R)\frac{X}{\sqrt n} \\[4pt] &+f''(R)\frac{X^2}{2n}+\text{rest} \end{aligned}$$

and the rest is at most $$M\lvert X\rvert^3/(6n^{3/2})$$, where M bounds the third derivative. Now take the averages. X is independent of R, so the second term becomes E(f′(R)) · 0, and the third one E(f″(R)) · 1/(2n). *With Z in place of X you get exactly the same three terms.* Only the rests can differ. So one exchange costs at most a constant times $$1/n^{3/2}$$, and all n of them

$$n\cdot\frac{C}{n^{3/2}} = \frac{C}{\sqrt n}\to0$$

This proof tells you more than that it is true. It shows *why only μ and σ survive*: they sit in the terms with X and with X², and everything else about the values sits in the rest. It shows where the bell comes in: it is the one source whose sums we know exactly. It shows the speed, 1/√n. And it needs that the average of $$\lvert X\rvert^3$$ is finite. (With more care a finite σ is enough.)

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Variances add. So a sum has σ√n, and an average σ/√n. That is the whole law of large numbers. For the shape, exchange the values one by one for bells, and see that the terms with X and X² do not notice, and only the rest does. And before you use any of it, ask three questions. Does it add? Do the values know of each other? Can one of them be a giant?
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Four hundred bicycles

**Asked.** A workshop has taken 400 bicycles for the spring. A repair takes 30 minutes on the average. But the times are very uneven: many repairs take less than ten minutes, a few take two hours. The workshop knows that they follow the curve of the waiting times, the exponential distribution. How many hours must it plan so that with a chance of 99 per cent all 400 are done?

**Plan.** The time for one bicycle is as far from a bell as can be. But we want a sum of 400 independent times. Find its average and its σ. Then use the bell.

**Work.** For the exponential distribution σ is as large as the average, so σ = 0.5 hours. For the sum:

$$\begin{aligned} n\mu &= 400\cdot0.5 = 200\text{ h} \\[4pt] \sigma\sqrt n &= 0.5\cdot20 = 10\text{ h} \end{aligned}$$

To 99 per cent belongs z = 2.33. So 200 + 2.33 · 10 = 223 hours.

**Close.** The exact answer, by a machine, is 224 hours. *For 400 of the most uneven times the bell misses by one hour.* Chebyshev, who promises for every shape, would ask for 300. Now look at the reserve: 23 hours for 200 are 12 per cent. For a morning with four bicycles the same calculation gives 2 hours with σ = 1 hour. There a reserve of 12 per cent would be ridiculous. *The more independent things you put together, the smaller the reserve for each.* And one warning. If the 400 bicycles come from the same shop and all have the same bad brake, then the times are no longer independent, and the 10 hours are wrong.

### Example 2: Your move. Beds for blood donors

A centre invites 240 people each day to give blood. Each of them comes with the chance 0.35, independently of the others. (Φ(1.56) = 0.94.)

- (a) How many come on the average, and how large is σ?
- (b) The centre has 95 beds. How likely is it that more people come than there are beds? Use the half step.
- (c) On how many of 250 working days does that happen?
- (d) How many beds are needed so that it happens only on about one day in a hundred?
- (e) A second centre of the same size opens in the next street. How many beds do the two need together if they share them?

<details class="check" markdown="1">
<summary>Part (a): average and scatter</summary>

240 · 0.35 = 84. σ = √(240 · 0.35 · 0.65) = √54.6 = 7.39.

</details>

<details class="check" markdown="1">
<summary>Part (b): too few beds</summary>

"More than 95" means 96 or more, and the bar for 96 begins at 95.5. z = (95.5 − 84)/7.39 = 1.56. So the chance is 1 − 0.94 = 0.06.

</details>

<details class="check" markdown="1">
<summary>Part (c): in a year</summary>

250 · 0.06 = 15 days.

</details>

<details class="check" markdown="1">
<summary>Part (d): enough beds</summary>

The limit must lie at 84 + 2.33 · 7.39 = 101.2. With b beds the limit is b + 0.5, so b = 101.

</details>

<details class="check" markdown="1">
<summary>Part (e): sharing</summary>

480 invitations: average 168, σ = √(480 · 0.2275) = 10.45. So 168 + 2.33 · 10.45 = 192.3, and that gives 192 beds. Apart they would need 202. *The reserve is not twice as large but √2 times as large.*

</details>

### Example 3: Off the usual path. The stone crusher

**Asked.** A machine breaks stones. With each blow a piece keeps a share U of its size, and U is any number between 0.4 and 1, all equally likely. You follow one piece through ten blows. How large is it at the end, compared with the beginning, and how much do the pieces scatter?

**The wrong turn.** "Many small independent causes, so it is a bell. The average share is 0.7, so the average at the end is 0.7¹⁰ = 0.028. The standard deviation I have calculated as 0.025. So 95 per cent of the pieces have between 0.028 − 0.050 and 0.028 + 0.050 of the first size."

So some pieces are smaller than nothing.

**What went wrong.** The central limit theorem speaks about *sums*. The blows do not take away 30 per cent of the *first* size each time. They take a share of what is left. That is a product.

**How to notice.** Ask what one cause does to a large piece and to a small one. If it changes both by the same *amount*, the causes add. If it changes both by the same *percentage*, they multiply. A second sign: the bell gives impossible values below 0.

**The right way.** The logarithm makes a sum out of the product: ln(size) = ln U₁ + ln U₂ + … + ln U₁₀. So here the theorem holds. We need the average and the variance of ln U:

$$\begin{aligned} E(\ln U) &= \frac1{0.6}\int_{0.4}^1\ln u\,du \\[4pt] &= \frac{\bigl[u\ln u-u\bigr]_{0.4}^1}{0.6} \\[4pt] &= \frac{-1+0.7665}{0.6} = -0.389 \end{aligned}$$

In the same way the variance is 0.0671. (The integral of (ln u)² is u(ln u)² − 2u ln u + 2u.) For ten blows: average −3.89, σ = √0.671 = 0.82. So ln(size) lies with 95 per cent between −3.89 − 1.96 · 0.82 = −5.50 and −3.89 + 1.96 · 0.82 = −2.28. Back to the sizes:

$$\begin{aligned} e^{-5.50} &= 0.004 \\[2pt] e^{-3.89} &= 0.020 \\[2pt] e^{-2.28} &= 0.10 \end{aligned}$$

The typical piece has 2 per cent of the first size. The scatter goes from 0.4 per cent to 10 per cent, *five times smaller to five times larger.* No piece is below nothing.

{% include figure.html name="cl-stone" caption="The sizes after ten blows. The curve is steep on the left and has a long tail to the right. The typical piece lies to the left of the average, for the few large pieces pull the average up." %}

**Close.** The average was 0.028, and it is right. But 65 of 100 pieces are smaller than that. In a product the average belongs to a few lucky ones, and the *median* is the typical case: here $$e^{-3.89}$$ = 0.020. Such a distribution is called **lognormal**. You find it wherever something grows or shrinks by percentages: grains of sand, incomes, share prices, the sizes of files. *If you want the typical case of such things, average their logarithms.* If you want the total, for example how much stone is left of a thousand pieces, you need the plain average 0.028.

## What people get wrong

**Expecting luck to be paid back.** *How to notice:* the words "is due" or "must now". The past is not balanced, only outnumbered.

**Explaining a list of the best without looking at the sizes.** *How to notice:* turn the list around. If the worst are small too, you see noise.

**Dividing by n where √n belongs.** Four times the data halve the error, no more. *How to notice:* test with n = 100. The error must fall to a tenth, not to a hundredth.

**Thinking that large data are bells.** The theorem speaks about sums and averages, not about the single values. A million incomes are as lopsided as a thousand. *How to notice:* ask what is being added.

**Using 1/√n for errors that hang together.** *How to notice:* would the same thing go wrong again if you measured again?

**Trusting the bell far out.** *How to notice:* you are about to write a chance below 1 in 1,000.

**Adding where nature multiplies.** *How to notice:* the interval contains impossible values.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. Values of Φ stand in the problems.

### Warm-up

**1.** With a small telescope the brightness of a star can be measured with an error of σ = 0.2 units. The errors of different pictures are independent.

- (a) How large is the error of the average of 25 pictures?
- (b) How many pictures bring it to 0.01?
- (c) Somebody has 100 pictures and wants half the error. How many *more* do they need?
- (d) A better telescope has σ = 0.05. How many pictures of the old one is one of its pictures worth?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0.2/√25 = 0.04.

(b) (0.2/0.01)² = 400.

(c) Four times as many, so 400. That is 300 more.

(d) (0.2/0.05)² = 16.

**Check.** (b) with (a): from 0.04 to 0.01 is a factor of 4, so 16 times as many pictures: 25 · 16 = 400. ✓

**Answer:** (a) 0.04. (b) 400. (c) 300. (d) 16.

</details>

**2.** You flip a fair coin 10,000 times.

- (a) How likely is it that the number of heads lies between 4,900 and 5,100?
- (b) The first ten flips were all heads. How many heads do you now expect in all 10,000? By how much does the share differ from ½?
- (c) Someone says: "After 10,000 flips the numbers of heads and tails are nearly equal." In which sense is this true, and in which is it false?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) σ = ½ · 100 = 50. So ±2σ: about 0.95.

(b) 10 + 9,990/2 = 5,005. The share is 0.5005.

(c) The *shares* are nearly equal, they differ by about a hundredth. The *numbers* differ by about 100, and this difference grows with √n. That they are exactly equal is rare, and becomes rarer.

**Check.** In (b) the ten heads have left a surplus of 5 for ever. It just does not matter any more. ✓

**Answer:** (a) 0.95. (b) 5,005, off by 0.0005. (c) True for shares, false for numbers.

</details>

**3.** Which of these are nearly a bell? Say why.

- (a) The total of 50 dice.
- (b) The largest of 50 dice.
- (c) The weight of a sack with 2,000 potatoes, if you look at many sacks.
- (d) The average income of 30 people, chosen at random in a big city.
- (e) The number of days with rain in a year.
- (f) What becomes of 1,000 coins in a stock after 200 days.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Yes. A sum of independent values of the same size.

(b) No. This is not a sum. It is nearly always 6.

(c) Yes, if the sacks are filled at random. The weights of single potatoes need not be a bell.

(d) Hardly. One very rich person decides the average. Thirty are too few for so lopsided a source.

(e) Nearly, but wider than a coin would give. Rain comes in spells, so there are fewer independent days than 365.

(f) No. Percentages multiply, so the *logarithm* is nearly a bell.

**Check.** The three questions decide each case: does it add, do the values know of each other, can one be a giant? ✓

**Answer:** Yes for (a) and (c), nearly for (e), no for (b), (d) and (f).

</details>

**4.** You throw 100 dice. One die has the average 3.5 and the variance 35/12.

- (a) Find the average and σ of the total.
- (b) How likely is a total from 340 to 360, both included? (Φ(0.615) = 0.7307.)
- (c) What do you get without the half step? (Φ(0.585) = 0.7207.) The exact value is 0.4608.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 350, and √(100 · 35/12) = √291.7 = 17.08.

(b) From 339.5 to 360.5, so ±10.5: z = 0.615. 2 · 0.7307 − 1 = 0.461.

(c) z = 10/17.08 = 0.585: 2 · 0.7207 − 1 = 0.441.

**Check.** The half step brings the error from 0.020 down to less than 0.001. ✓

**Answer:** (a) 350 and 17.1. (b) 0.461. (c) 0.441.

</details>

**5.** A famous question by the psychologists Kahneman and Tversky. In a town there is a large hospital with 45 births a day, and a small one with 15. Each keeps a list of the days on which *more than 60 per cent* of the children were boys. Take ½ as the chance for a boy.

- (a) Before you calculate: which hospital has more such days, or are they about equal?
- (b) Find σ of the share of boys for both.
- (c) In the small hospital it takes at least 10 boys, in the large one at least 28. How likely is that, with the half step? (Φ(1.03) = 0.849, Φ(1.49) = 0.932.)
- (d) How many days in a year?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Most people say "about equal". It is the small one.

(b) ½/√15 = 0.129 and ½/√45 = 0.075.

(c) Small: average 7.5, σ = √3.75 = 1.94, limit 9.5: z = 2/1.94 = 1.03, so 0.151. Large: average 22.5, σ = √11.25 = 3.35, limit 27.5: z = 1.49, so 0.068.

(d) 365 · 0.151 = 55 days and 365 · 0.068 = 25 days.

**Check.** *Again the small group has the louder luck*, and it would also lead the list of days with more than 60 per cent girls. ✓

**Answer:** (a) The small one. (b) 0.129 and 0.075. (c) 0.151 and 0.068. (d) 55 and 25.

</details>

### In the wild

**6.** Since the Middle Ages the coins of the London mint have been tested in the *Trial of the Pyx*. As Wainer tells it, a coin was allowed to differ by 1/400 of its weight. A hundred coins were weighed together, and they were allowed to differ by 1/400 of their total. Take a coin of 128 grains.

- (a) How much may one coin differ, and how much a hundred together?
- (b) Say that the limit for one coin is 2σ. What would be the right limit for a hundred?
- (c) A dishonest master makes each coin 0.2 grains too light. What does the test say? By how many σ is the total off?
- (d) How many coins' worth of gold does the master gain with a million coins?
- (e) How many coins must be weighed together to find a master who takes only 0.05 grains? Ask for a shift of 4σ.

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Errors of independent things add with the root. The rule of the test lets them add with n.

(a) 0.32 grains, and 32 grains.

(b) 0.32 · √100 = 3.2 grains. *The limit was ten times too generous.*

(c) The total is 20 grains too light, and 32 are allowed. Passed. But σ of the total is 0.16 · 10 = 1.6 grains, so it is off by 12.5σ. This cannot be luck.

(d) 200,000 grains, and 200,000/128 = 1,563 coins.

(e) The average of n coins has σ = 0.16/√n. We need 0.05 ≥ 4 · 0.16/√n, so √n ≥ 12.8 and n ≥ 164.

**Check.** For a hundred coins 0.05 grains would be 0.05/0.016 = 3.1σ. So 100 is nearly enough and 164 is plausible. ✓

**Answer:** (a) 0.32 and 32 grains. (b) 3.2 grains. (c) Passed, 12.5σ. (d) About 1,560 coins. (e) 164.

</details>

**7.** A program plays through a day of the power grid with random storms and failures. In 1,000 runs there was a blackout 20 times.

- (a) So the chance is about 0.02. How accurate is that?
- (b) How many runs do you need so that the error is a twentieth of the value?
- (c) Another accident has a chance of about one in a million. How many runs for an error of a tenth of the value?
- (d) That is too much. But the accident happens in two stages: first a storm of a certain kind, about 1 in 1,000, and then in 1 of 1,000 such storms the accident. How many runs do you need if you measure both chances separately, each within 7 per cent?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A share is an average of zeros and ones. Its error is √(p(1 − p)/n).

(a) √(0.02 · 0.98/1000) = 0.0044. So 0.020 ± 0.0044, uncertain by a fifth of the value.

(b) √(p(1 − p)/n) = p/20 gives n = 400 · 0.98/0.02 = 19,600.

(c) n = 100 · (1 − p)/p, about 100 million. *Rule of thumb: you must have seen the accident a hundred times.*

(d) For each one 0.999/0.001 · 1/0.07² = 204,000 runs, together 408,000. In the second stage each run starts in the middle of such a storm. The two chances are multiplied, and (1 + a)(1 + b) ≈ 1 + a + b for small a and b. So the errors in per cent *add*, and independent ones add with the root: √(7² + 7²) = 10 per cent. *250 times less work, only by cutting a rare thing into two less rare ones.*

**Check.** (b) with the rule of thumb: an error of 1/20 needs 400 blackouts, and 19,600 · 0.02 = 392. ✓

**Answer:** (a) ±0.0044. (b) 19,600. (c) 100 million. (d) About 400,000.

</details>

**8.** Somebody measures a path by counting steps. A step is 75 cm on the average, and single steps differ by σ = 5 cm.

- (a) The path has 5,000 steps. How long is it, and how large is the error from the single steps?
- (b) Where does the 75 come from? They have walked 100 steps along a tape measure. How accurately is the average step known from this?
- (c) What error does this bring into the 5,000 steps?
- (d) Which of the two errors matters? How many steps along the tape would make them equal?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** One source of error is new with every step. The other is the same in all 5,000.

(a) 3,750 m. The error is 5 cm · √5000 = 354 cm = 3.5 m.

(b) 5/√100 = 0.5 cm.

(c) It is in every step in the same way: 5,000 · 0.5 cm = 25 m.

(d) The second one. The total error is √(3.5² + 25²) = 25.2 m, and walking more carefully would not help. Equal means 5,000 · 5/√k = 5 · √5000, so k = 5,000. *You would have to test yourself on a tape as long as the path.*

**Check.** 3.5 m in 3,750 is a thousandth, 25 m is 0.7 per cent. And 0.5 cm in 75 is 0.7 per cent too. ✓

**Answer:** (a) 3,750 ± 3.5 m. (b) 0.5 cm. (c) 25 m. (d) The common one, 5,000 steps.

</details>

**9.** At a certain place the temperature of a winter day lies above or below the usual value for that date, with σ = 4 degrees. The days hang together: two neighbouring days have the correlation 0.8, days that are k apart $$0.8^k$$. A winter has 90 days.

- (a) How uncertain is the average of a winter if one takes the days as independent?
- (b) For long times the variance of the average is larger by the factor 1 + 2(r + r² + r³ + …), with r = 0.8. Show that this is (1 + r)/(1 − r), and compute it.
- (c) How uncertain is the average really? How many independent days does a winter have, so to speak?
- (d) Last winter was 2 degrees warmer than usual. How surprising is this with (a), and how surprising with (c)?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** An average of values that know of each other.

(a) 4/√90 = 0.42 degrees.

(b) The geometric series gives r/(1 − r). So 1 + 2r/(1 − r) = (1 − r + 2r)/(1 − r) = (1 + r)/(1 − r). For r = 0.8 it is 1.8/0.2 = 9.

(c) √9 = 3 times as much: 1.26 degrees. That is like 90/9 = 10 independent days.

(d) With (a) it is 4.7σ, one chance in several hundred thousand. With (c) it is 1.6σ, about one winter in nine (warmer or colder). *The same number, once a sensation and once an ordinary winter.*

**Check.** For r = 0 the factor is 1, as it must be. For r near 1 it grows beyond all bounds: then all days are the same day. ✓

**Answer:** (a) 0.42. (b) 9. (c) 1.26, ten days. (d) 4.7σ against 1.6σ.

</details>

**10.** Old computers made a bell in this way: add 12 random numbers between 0 and 1, and subtract 6.

- (a) Why 12, and why 6? (A uniform number between 0 and 1 has the variance 1/12.)
- (b) The chance to be above 2 is 0.0223 in this way, and 0.0228 for the true bell. Would you accept it?
- (c) Now for 4. The result is above 4 if the 12 numbers add up to more than 10. By symmetry that is as likely as a sum below 2. The points with a sum below 2 have the volume (2¹² − 12)/12!. Compute it, and compare with the true 0.0000317.
- (d) What is the largest value this machine can ever give?
- (e) For which work is it good enough, and for which not?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The central limit theorem used as a machine, with n = 12.

(a) The sum of 12 has the average 6 and the variance 12 · 1/12 = 1. With 12 no division is needed.

(b) Yes. It is 2 per cent off.

(c) (4,096 − 12)/479,001,600 = 0.0000085. The bell has 0.0000317, nearly four times as much.

(d) 12 − 6 = 6.

(e) Good for noise in a picture. Not for the question how often a dam breaks. *In the middle a sum is a bell very early. At the ends it is the last to become one.*

**Check.** The volume of the corner with a sum below 1 is 1/12!. For 2 it is 2¹²/12!, minus the 12 small corners in which one number would be above 1. ✓

**Answer:** (b) Yes. (c) 0.0000085. (d) 6. (e) Not for the far ends.

</details>

### Stretch

**11.** Waves as a tool. Take a value X whose distribution is even on both sides of 0: x and −x are equally likely, for every x. Let c(t) = E(cos(tX)).

- (a) Find c(t) for a coin with +1 and −1.
- (b) Let X and Y be independent, both of this kind. Show that for X + Y the two functions are *multiplied*. *Hint: cos(a + b) = cos a cos b − sin a sin b.*
- (c) So the sum of n coins, divided by √n, has the function $$\bigl(\cos(t/\sqrt n)\bigr)^n$$. Where does it go for n → ∞? *Hint: take the logarithm, and use cos x ≈ 1 − x²/2.*
- (d) Show that a standard bell has $$c(t)=e^{-t^2/2}$$. *Hint: differentiate c, integrate by parts, and get c′ = −t c.*
- (e) What do (c) and (d) say together?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ½ cos t + ½ cos(−t) = cos t.

(b) E(cos(tX + tY)) = E(cos tX)E(cos tY) − E(sin tX)E(sin tY). Since x and −x are equally likely, and sin(−tx) = −sin(tx), the two cancel, and E(sin tX) = 0.

(c) n · ln cos(t/√n) ≈ n · (−t²/(2n)) = −t²/2. So it goes to $$e^{-t^2/2}$$.

(d) c′(t) = −E(Z sin tZ). With the density φ we have zφ(z) = −φ′(z), so

$$\begin{aligned} -\int z\,\varphi\,\sin(tz)\,dz &= \int\varphi'\sin(tz)\,dz \\[4pt] &= -t\int\varphi\,\cos(tz)\,dz \end{aligned}$$

That is c′ = −t c with c(0) = 1. By [lesson 10.15](/math/integral-calculus/first-differential-equations/) the solution is $$e^{-t^2/2}$$.

(e) Measured with waves of every length, the sum of many coins becomes a bell. This is a second proof of the theorem, if one knows that the waves determine the distribution. Stage 17 shows why they do.

**Check.** In lesson 11.4 the bell and the cosine agreed up to the second term, and that is the only term that survives in (c). For n = 4 and t = 1: (cos 0.5)⁴ = 0.593, and $$e^{-0.5}$$ = 0.607. ✓

**Answer:** (a) cos t. (c) $$e^{-t^2/2}$$. (e) The sum of coins becomes a bell.

</details>

**12.** The lighthouse again. Its flashes lie on the coast with the density 1/(π(1 + x²)), and this has no average. Two flashes, independent. What is the distribution of the *average* of the two places?

- (a) Write the density of the sum S = X + Y as an integral.
- (b) Verify that for A = 1 + x² and B = 1 + (s − x)²

$$\frac{s(s^2+4)}{AB} = \frac{2x+s}{A}+\frac{3s-2x}{B}$$

- (c) Integrate over all x. The logarithms cancel at both ends. Show that the integral of 1/(AB) is 2π/(s² + 4).
- (d) So what is the density of S, and what is that of the average S/2?
- (e) What follows for the average of 4, 8, …, 1,024 flashes?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$g(s)=\frac1{\pi^2}\int\frac{dx}{AB}$$, the slice along the diagonal x + y = s.

(b) (2x + s)(1 + (s − x)²) + (3s − 2x)(1 + x²). The parts without x: s + s³ + 3s = s³ + 4s. With x: 2 + 2s² − 2s² − 2 = 0. With x²: −4s + s + 3s = 0. With x³: 2 − 2 = 0. ✓

(c) 2x/A has the antiderivative ln A. And 3s − 2x = 2(s − x) + s, so the second part has −ln B. The difference ln(A/B) goes to 0 at both ends. What is left is s · π from the first and s · π from the second. So s(s² + 4) times the integral is 2πs.

(d) g(s) = 2/(π(s² + 4)). For the average U = S/2 multiply by 2 and put in s = 2u: 4/(π(4u² + 4)) = 1/(π(1 + u²)). *It is exactly the distribution of a single flash.*

(e) The average of four is the average of two such averages. They are again independent and have the same distribution, so nothing changes. In ten steps you are at 1,024. *A thousand flashes, averaged, know no more than one.*

**Check.** Put s = 0 into (c) directly: the integral of 1/(1 + x²)² is π/2, and 2π/4 = π/2. ✓

**Answer:** (d) 2/(π(s² + 4)) and 1/(π(1 + u²)). (e) Always the same distribution.

</details>

**13.** The first bell in history. In 1733 Abraham de Moivre looked at 2m flips of a fair coin.

- (a) The chance of exactly m heads is $$\tbinom{2m}{m}/2^{2m}$$. Show with Stirling's formula $$n!\approx\sqrt{2\pi n}\,n^n/e^n$$ that this is about 1/√(πm).
- (b) How does the chance change if you go from m heads to m + k? Write the ratio as a fraction of products, and show that its logarithm is about −k²/m if k is small compared with m.
- (c) Put (a) and (b) together, and compare with the bell with σ² = 2m/4.
- (d) Test it for 100 flips and 60 heads. The exact chance is 0.01084.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\displaystyle\frac{(2m)!}{(m!)^2}\approx\frac{\sqrt{4\pi m}\,(2m)^{2m}}{2\pi m\cdot m^{2m}}=\frac{2^{2m}}{\sqrt{\pi m}}$$.

(b) The ratio is m!²/((m + k)!(m − k)!). Cancel:

$$\frac{m(m-1)\cdots(m-k+1)}{(m+1)(m+2)\cdots(m+k)}$$

The i-th factor on top, divided by the i-th below, is about 1 − (2i − 1)/m, since (m − i + 1)/(m + i) = 1 − (2i − 1)/(m + i). The logarithm is about minus the sum of the (2i − 1)/m. The first k odd numbers add up to k². So −k²/m.

(c) $$\frac1{\sqrt{\pi m}}\,e^{-k^2/m}$$. With σ² = m/2 the bell is $$\frac1{\sigma\sqrt{2\pi}}e^{-k^2/(2\sigma^2)}$$, and 2σ² = m, σ√(2π) = √(πm). The same.

(d) m = 50, k = 10: 1/√(50π) = 0.07979, times $$e^{-2}$$ = 0.13534, gives 0.01080.

**Check.** By [lesson 11.8](/math/series-and-approximation/stirling-and-asymptotic-formulas/) the result of (a) is too large by about the part 1/(8m), here 0.25 per cent. The exact middle is 0.07959. ✓

**Answer:** (c) $$\frac1{\sqrt{\pi m}}e^{-k^2/m}$$. (d) 0.01080 against 0.01084.

</details>

## In a paper

Jaehoon Lee, Yasaman Bahri, Roman Novak, Samuel Schoenholz, Jeffrey Pennington and Jascha Sohl-Dickstein, "Deep neural networks as Gaussian processes", *International Conference on Learning Representations*, 2018. A neural network begins with random numbers. Then it is trained. The authors ask what it is *before* it has learned anything, if it is very wide. Their answer: its outputs are bells. All of it follows from the central limit theorem, applied once for each layer. (For one hidden layer Radford Neal had found this in 1994, and the authors say so. New is the way through many layers.)

**Count along.** Take a network with a single hidden layer of N units. An input goes in. Unit j first calculates a number $$u_j$$, and then passes on $$x_j=\max(u_j,0)$$: negative numbers become 0. (This is the rule called ReLU.) The output is a weighted sum of these:

$$z=\sum_{j=1}^{N}W_j\,x_j$$

The weights are drawn at random and independently, with the average 0 and the variance $$\sigma_w^2/N$$. The paper adds one more random number, the bias. We leave it out. The numbers $$u_j$$ are standard normal and independent of each other, one for each unit.

So z is a sum of N independent things. "Moreover, since" the output "is a sum of i.i.d terms, it follows from the Central Limit Theorem that in the limit of infinite width" it "will be Gaussian distributed". The letters i.i.d. stand for *independent and identically distributed*. That is our "independent values from the same source".

{% include figure.html name="cl-wide" caption="The output of a random network with 1, 3 and 30 units in the hidden layer. With one unit it is exactly 0 in half of all cases, drawn as the thick bar in the middle. With 30 it is nearly the bell." %}

**Work it.**

- (a) Find the average and the variance of one term $$W_jx_j$$, and of z. Why must the variance of the weights be divided by N?
- (b) Show that $$E(x_j^2)=\tfrac12$$. Which $$\sigma_w^2$$ gives the output the variance 1?
- (c) How likely is it that z is exactly 0, for N = 1, 3 and 10?
- (d) The network has a second output with weights of its own, $$z'=\sum_jW_j'x_j$$. Show that the covariance of z and z′ is 0. Are they independent?
- (e) Two inputs that are at right angles to each other give each unit two *independent* standard normal numbers u and v. Find the correlation of the two outputs. (The average of max(u, 0) is $$1/\sqrt{2\pi}$$.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$W_j$$ is independent of $$x_j$$, so the average is 0 · E(x) = 0, and the variance is $$E(W_j^2)E(x_j^2)=\frac{\sigma_w^2}{N}E(x^2)$$. For the sum: $$\sigma_w^2E(x^2)$$, whatever N is. Without the division the output would grow like √N, and there would be no limit. A footnote of the paper says so.

(b) E(u²) = 1, and by symmetry half of it comes from the positive side. So ½, and $$\sigma_w^2=2$$. *This is the choice of [lesson 14.5](/math/probability-and-statistics/variance-and-covariance/), there found by He.*

(c) If all units are off: ½, ⅛ and 1/1,024.

(d) $$E(zz')=\sum_j E(W_j)E(W_j')E(x_j^2)=0$$, the mixed terms too. But they are *not* independent. With one unit, z = 0 tells you that the unit is off, and then z′ = 0 as well. The two outputs have no common sign, but a common loudness.

(e) Each output has the variance 1. The covariance is

$$\begin{aligned} &\sum_jE(W_j^2)\,E\bigl(\max(u_j,0)\max(v_j,0)\bigr) \\[4pt] &\qquad= 2\cdot\Bigl(\frac1{\sqrt{2\pi}}\Bigr)^2 = \frac1\pi = 0.318 \end{aligned}$$

*Two inputs without anything in common have become similar by a third*, only because negative numbers were cut off.

</details>

**What came out.** With many layers the argument is repeated: if the outputs of one layer are bells, the next layer gets independent bells, and its outputs are sums again. So a deep random network is a bell in many dimensions, one dimension for each input, and *its covariance matrix is all there is to know about it.* It can be calculated layer by layer. For a bell we can compute slices, as in lesson 14.8. So the authors "train" the infinitely wide network without training it: they take the slice at the known answers. On pictures of digits and of objects this works as well as ordinary networks, or better.

The number from (e) also tells where the trouble begins. In the second layer the correlation 0.318 becomes 0.49, after five layers it is 0.74, and after twenty 0.95. *In a very deep network of this kind all inputs look alike.* (With other rules in place of ReLU it can also happen that any two inputs end up equally unlike. That is just as useless.) The paper calls this limit "functionally uninteresting".

**Read closely.** Three things.

*Independent, or only in the limit?* The authors write that two outputs "are joint Gaussian and have zero covariance", and that therefore "they are guaranteed to be independent despite utilizing the same features produced by the hidden layer." This is the right reason: for a joint bell, covariance 0 means independence. But the two halves of it do not hold equally far. The covariance is 0 for every width. The joint bell is there only in the limit of infinite width. The authors speak about this limit, but the sentence does not say it again. In (d) you saw why: the outputs share their loudness $$q=\frac2N\sum x_j^2$$. By the law of large numbers q settles at 1, with the standard deviation √(5/N). For 100 units that is still 0.22. The program below shows how much one output tells about the other.

*What is decided by 10,000 pictures?* A table compares the two methods twelve times, and the wide limit wins eleven times. But each share of right answers comes from 10,000 test pictures, so it has an error of √(p(1 − p)/10,000). For the digits with p = 0.977 that is 0.0015, and the difference of two such shares has the error 0.0021. The six differences for digits are between −0.0006 and 0.0028. *None of them is larger than 1.4σ.* For the objects the differences go from 0.024 to 0.052, with an error of 0.007: at least 3.3σ each time. *So six of the twelve comparisons decide something, and those are clear.* (Both methods saw the same pictures. That makes the error of the difference somewhat smaller than here. A new training with other random numbers would make it larger.)

*"The widest."* The text says that "in practice it is found that the best generalizing NNs are in fact the widest". In the table you can check it: the largest width was 5,000, and it was the best in 3 of the 12 cases. The others were won by widths from 200 to 2,000. The sentence comes from another experiment with five layers. That does not make it wrong. *But it is a sentence about that experiment.*

**Four things for a reader.** First, when a paper says "in the limit of infinite width", ask how fast. The answer is nearly always 1/√n or 1/n. Second, look for the place where somebody divides by n or by √n. If it is missing, there is no limit. Third, "uncorrelated, therefore independent" needs a joint bell. Ask whether it is exact or only nearly there. Fourth, for each share in a table work out √(p(1 − p)/n) before you look at the bold numbers.

## In code

Optional. Nothing later depends on it.

First the lopsided number of Step 3: how quickly do its two ends become those of a bell? Then random networks with two outputs.

```python
"""How fast sums become bells, and what a wide random network is."""
import math
import random


def add(p, q):
    """The distribution of the sum of two independent whole numbers."""
    out = [0.0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def ends(source, n):
    """Chance that the sum of n copies is 2 sigma or more below and above."""
    total = [1.0]
    for _ in range(n):
        total = add(total, source)
    mean = sum(k * p for k, p in enumerate(source))
    var = sum((k - mean) ** 2 * p for k, p in enumerate(source))
    away = 2 * math.sqrt(n * var)
    return (sum(p for k, p in enumerate(total) if k <= n * mean - away),
            sum(p for k, p in enumerate(total) if k >= n * mean + away))


def network(units, rng):
    """Two outputs of one random network with a single hidden layer."""
    first = second = 0.0
    for _ in range(units):
        x = max(rng.gauss(0, 1), 0)
        first += rng.gauss(0, 1) * x
        second += rng.gauss(0, 1) * x
    scale = math.sqrt(2 / units)
    return first * scale, second * scale


if __name__ == "__main__":
    lopsided = [0.5, 0.4, 0, 0, 0, 0, 0.1]
    print("copies  below -2 sigma  above +2 sigma   (bell: 0.0228)")
    for n in (1, 4, 16, 64, 256):
        low, high = ends(lopsided, n)
        print(f"{n:6} {low:15.4f} {high:15.4f}")
    rng = random.Random(14)
    print("\n units   |z| > 2   |z'| > 2 if |z| > 2   (bell: 0.0455)")
    for units, runs in ((1, 60000), (3, 60000), (10, 40000), (50, 20000)):
        pairs = [network(units, rng) for _ in range(runs)]
        loud = [b for a, b in pairs if abs(a) > 2]
        print(f"{units:6} {len(loud) / runs:9.3f} "
              f"{sum(abs(b) > 2 for b in loud) / len(loud):14.2f}")
```

It prints:

```text
copies  below -2 sigma  above +2 sigma   (bell: 0.0228)
     1          0.0000          0.1000
     4          0.0000          0.0523
    16          0.0014          0.0406
    64          0.0146          0.0307
   256          0.0185          0.0263

 units   |z| > 2   |z'| > 2 if |z| > 2   (bell: 0.0455)
     1     0.061           0.33
     3     0.062           0.22
    10     0.056           0.13
    50     0.046           0.06
```

On the right side there is too much, on the left side too little. From 16 copies on, both differences from 0.0228 fall about like 1/√n: four times as many copies, about half the difference. In the second table the last column should be equal to the one before it if the outputs were independent. For a single unit they are far from it.

**Your turn.** Average the places of n flashes of the lighthouse, for n = 1, 11, 101 and 1,001. (A place is tan(π(U − ½)) with a random number U.) How often is the average further than 1 from the middle? Do the same with the median.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def far_share(n, runs, rng, middle):
    """How often is the middle of n flashes further than 1 from the truth?"""
    far = 0
    for _ in range(runs):
        places = [math.tan(math.pi * (rng.random() - 0.5)) for _ in range(n)]
        far += abs(middle(places)) > 1
    return far / runs


rng = random.Random(5)
average = lambda v: sum(v) / len(v)
median = lambda v: sorted(v)[len(v) // 2]
print("flashes  average  median")
for n in (1, 11, 101, 1001):
    print(f"{n:7} {far_share(n, 2000, rng, average):8.3f} "
          f"{far_share(n, 2000, rng, median):7.3f}")
```

```text
flashes  average  median
      1    0.483   0.501
     11    0.509   0.066
    101    0.516   0.000
   1001    0.491   0.000
```

*The average is as bad with a thousand flashes as with one.* Half of the averages lie further than 1 away, just as for a single flash. Problem 12 has proved this for 2, 4, 8, … flashes, and here you see it for other numbers too. The median gets better and better. It asks only on which side a point lies, not how far away, so no giant can push it.

</details>
