---
title: "Variance and Covariance"
description: "A factory packs 500 screws in a bag, and nobody counts them. A scale does it. How can that work, when no two screws weigh the same? You learn to measure how far a random number strays from its average, and why it is the squares that add up and not the distances. Then you find the one thing that averaging cannot remove: an error that everybody shares. With it you judge a survey of families, a storm insurance and an exam, and you see why you wait so long at the bus stop. In the paper this one rule decides whether a neural network with thirty layers learns anything at all."
level: Advanced
time: 4 h
math: true
prereqs:
  - /math/probability-and-statistics/expectation/
  - /math/linear-algebra/dot-product-length-and-projection/
next:
  - /math/probability-and-statistics/continuous-distributions/
---

## The problem

A factory fills bags with 500 screws each. Nobody counts them. The bag stands on a scale, screws fall in, and when the scale shows 1,000 grams, the bag is closed. One screw weighs 2 grams.

At least that is the average. No two screws are quite the same. Typically a screw is 0.02 grams too heavy or too light.

A new worker calculates: "500 screws, each off by 0.02 grams. That makes 10 grams. So a bag can easily have five screws too many or too few." This sounds reasonable. The worker takes twenty bags and counts. In nineteen of them there are exactly 500 screws, and in the last one there are 501.

**Why is the scale so much better than the calculation?**

Then comes a Monday on which *every* bag has two screws too few. The screws are as good as ever, and the scale is in order. That morning somebody had told the machine anew what one screw weighs. They had put ten screws on the scale and divided by ten.

*Five hundred errors did no harm. One small error did.* By the end of this lesson you will be able to calculate both.

## Building the idea

### Step 1: How far from the average?

Two bakeries sell loaves that should weigh 500 grams. In the first one a loaf weighs 490, 500 or 510 grams, each with the chance ⅓. In the second it is 440, 500 or 560. Both have the expected value 500. But they are not equally good. We need a number for the *scatter*.

The obvious idea is the average distance from the average. With signs it is useless: (−10 + 0 + 10)/3 = 0, and for the other one 0 as well. That is always so. What lies above and what lies below cancel out, because that is what an average is.

So the signs have to go. One way is to square:

$$\operatorname{Var}(X) = E\bigl((X-\mu)^2\bigr)$$

This is called the **variance**. For the first bakery it is (100 + 0 + 100)/3 = 66.7, for the second (3600 + 0 + 3600)/3 = 2400. The unit is grams squared, and nobody can picture that. So one takes the root in the end:

$$\sigma = \sqrt{\operatorname{Var}(X)}$$

That is the **standard deviation**, 8.2 grams and 49 grams. *Read it as the typical distance from the average.* (Not exactly the average distance. That would be 6.7 and 40. But never less than that, and usually not much more.)

{% include figure.html name="vc-spread" caption="Two random numbers with the same average 5 and different scatter. The double arrow reaches one standard deviation to each side." %}

Why squares, and not simply the distances without their signs? Because the squares can do something that the distances cannot. *They add up.* That is the subject of Steps 3 and 4.

### Step 2: A shortcut, and what a factor does

Multiply out the square, and use that averages can be added:

$$\begin{aligned} E\bigl((X-\mu)^2\bigr) &= E(X^2) - 2\mu\,E(X) + \mu^2 \\[4pt] &= E(X^2) - \mu^2 \end{aligned}$$

*The variance is the average of the squares minus the square of the average.* In the last lesson you saw this gap for the die: 91/6 − 12.25 = 2.92. So a die has σ = 1.71.

Turn it round, and you have a second use: $$E(X^2) = \mu^2 + \sigma^2$$. Whenever money, energy or time goes with the *square* of something, the scatter counts too. It is not enough to know the average.

Now add 5 to every value. The whole list moves, and the distances stay the same. Multiply every value by 3. All distances become three times as large, and their squares nine times:

$$\operatorname{Var}(aX + b) = a^2\operatorname{Var}(X)$$

The standard deviation simply takes the factor $$\lvert a\rvert$$.

### Step 3: Two numbers together

What is the scatter of a sum? Take two dice again.

- *Two separate dice.* Go through the 36 throws. The variance of the sum is 5.83. That is 2.92 + 2.92.
- *Two dice glued together*, so that they show the same. The sum is twice one die. The variance is 4 · 2.917 = 11.67.
- *Glued the other way*, so that they always add up to 7. The variance is 0.

Three times the same two dice, and three different answers. The averages did not care how the two hang together. The scatter does. What makes the difference? Write $$X'$$ and $$Y'$$ for the distances from the averages, and square the sum:

$$(X' + Y')^2 = X'^2 + Y'^2 + 2X'Y'$$

Take the averages. The first two terms give the variances. The third one is new. Its average has a name, the **covariance**:

$$\operatorname{Cov}(X, Y) = E\bigl((X-\mu_X)(Y-\mu_Y)\bigr)$$

And so

$$\begin{aligned} \operatorname{Var}(X+Y) = {}&\operatorname{Var}(X) + \operatorname{Var}(Y) \\[4pt] &+ 2\operatorname{Cov}(X,Y) \end{aligned}$$

Look at the product of the two distances. If both are above their averages, or both below, it is positive. If one is above and one below, it is negative. *The covariance asks whether the two go up and down together.*

{% include figure.html name="vc-quad" caption="Each point is one outcome. Its distances from the two averages are the sides of a rectangle. In the upper right and lower left corner the area counts as plus, in the other two as minus. The average of these areas is the covariance." %}

There is a shortcut here as well. Multiply out the two brackets as in Step 2. Three of the four terms are $$\mu_X\mu_Y$$, twice with a minus and once with a plus, and what remains is $$\operatorname{Cov}(X,Y) = E(XY) - E(X)E(Y)$$. Read it from right to left. *The average of a product is the product of the averages plus the covariance.* A shop that sells its umbrellas at a higher price when it rains earns more than average price times average number.

### Step 4: Independent errors

If X and Y are independent, then E(XY) = E(X)E(Y), and the covariance is 0. Then

$$\operatorname{Var}(X+Y) = \operatorname{Var}(X) + \operatorname{Var}(Y)$$

*For independent numbers the variances add.* Not the standard deviations. With n independent copies the variance is nσ², and so

$$\sigma_{\text{sum}} = \sqrt n\,\sigma, \qquad \sigma_{\text{mean}} = \frac{\sigma}{\sqrt n}$$

Now the scale is explained. 500 screws have together a standard deviation of

$$\sqrt{500}\cdot0.02 = 22.4\cdot0.02 = 0.45\text{ grams}$$

and not 10. A screw weighs 2 grams, and the machine closes the bag at the nearest whole screw, so as soon as less than half a screw is missing: from 999 grams on. So the bag would have to be off by 1 gram, more than twice its standard deviation, before the scale takes 500 for 499 or 501. *Some screws are too heavy and some too light, and they do not agree with each other about it.*

The new worker's calculation was not wrong. It is right for the case that all 500 are too heavy at the same time. The square root is what *typically* happens if nobody arranged it.

The same rule gives the binomial distribution. One try with the chance p is a switch. For a switch X² = X, so its variance is p − p² = p(1 − p). For n tries

$$\operatorname{Var}(X) = np(1-p)$$

100 throws of a coin bring 50 heads on the average, with a standard deviation of √25 = 5.

### Step 5: The error that everybody shares

And the Monday? The weight of one screw was found by weighing ten. Their average has the standard deviation $$0.02/\sqrt{10} = 0.00632$$ grams. That is little. But now this *one* error is used 500 times. It does not cancel, since it is the same each time: 500 · 0.00632 = 3.2 grams, more than one and a half screws. On that Monday they had been a little unlucky.

So there are two kinds of errors. Those that each has for itself grow with √n in the sum, and shrink with 1/√n in the average. The one that all share grows with n in the sum, *and in the average it does not shrink at all*.

To see both in one formula, make the covariance free of units:

$$\rho = \frac{\operatorname{Cov}(X,Y)}{\sigma_X\,\sigma_Y}$$

This is the **correlation**. It lies between −1 and 1. At 1 the two move together exactly, on a rising straight line. At −1 it is a falling line. At 0 they do not go together, at least not along a straight line.

{% include figure.html name="vc-clouds" caption="Five clouds of points, drawn with the correlations −0.8, 0, 0.5, 0.95 and again 0. In the last one Y depends on X very clearly, but not along a line." %}

Now take n numbers, each with the variance σ², and each pair with the correlation ρ. In the variance of the sum there are n variances and n(n − 1) covariances ρσ². Divide by n² for the mean:

$$\operatorname{Var}(\text{mean}) = \sigma^2\Bigl(\frac{1-\rho}{n} + \rho\Bigr)$$

Let n grow. The first part goes away. The second stays. *With ρ = 0.01 a million readings are no better than a hundred independent ones.*

{% include viz.html type="function-plot" family="common" %}

*Try it:* begin with ρ = 0. From 25 to 100 readings the scatter of the mean goes from 0.2 to 0.1. Now set ρ = 0.1, and move n again. What do the last 75 readings bring? How many independent readings are 100 of these worth?

## Where the formula comes from

**Why independence kills the covariance.** Take the double sum for $$E(X'Y')$$. If P(X = x and Y = y) is a product, the sum falls apart into $$E(X')\cdot E(Y')$$, and both are 0.

**The other direction is false.** Let X be −1, 0 or 1, each with ⅓, and let Y = X². Then XY = X³ = X, so E(XY) = 0, and E(X)E(Y) = 0. The covariance is 0, although Y is *completely* fixed by X. *Independent is much more than uncorrelated.* But for the variance of a sum, uncorrelated is all you need.

**Why ρ stays between −1 and 1.** A variance can never be negative. Take the variance of $$X/\sigma_X + Y/\sigma_Y$$. Both parts have the variance 1, and the covariance is ρ. So

$$1 + 1 + 2\rho \ge 0$$

and ρ ≥ −1. With a minus between the two it gives 2 − 2ρ ≥ 0, so ρ ≤ 1. And at ρ = 1 the variance of the difference is 0: the two are the same up to a factor and a shift.

**The picture behind it.** You have seen all this before. In [lesson 12.2](/math/linear-algebra/dot-product-length-and-projection/) you took the average off a list of numbers and looked at the length of what was left. With n entries the standard deviation is that length divided by √n, and the covariance is the dot product divided by n. In the correlation the n cancels: *it is the cosine of the angle*. The variance of a sum is the law of cosines. Independent errors stand at a right angle to each other, and then it is Pythagoras.

{% include figure.html name="vc-sides" caption="The standard deviation of a sum is the third side of a triangle with the sides 3 and 4. If the two errors run in the same direction it is 7. At a right angle it is 5. If they run against each other it is 1." %}

**Many numbers at once.** For a mixture $$a_1X_1 + \dots + a_nX_n$$ all pairs come in:

$$\operatorname{Var} = \sum_i\sum_j a_i\,a_j\operatorname{Cov}(X_i, X_j) = \mathbf a^{\mathsf T}C\,\mathbf a$$

The table C with all the covariances is the **covariance matrix**. On its diagonal stand the variances, since Cov(X, X) = Var(X). It is symmetric, and as a variance is never negative, it has no negative eigenvalue. You know such tables from [lesson 12.14](/math/linear-algebra/symmetric-matrices-and-quadratic-forms/).

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Take off the average, square, take the average: variance. For a sum write $$(X' + Y')^2$$ and multiply out. The mixed term is the covariance, and you need to know only one thing about it: is there a common cause that moves both? If not, it is 0 and the squares add. If there is, find it before you trust any √n.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How many screws for the measure?

**Asked.** The factory from the beginning wants to teach the machine the weight of a screw properly. For this, m screws are weighed together, and the total is divided by m. Then the bags are filled with 500 screws. How large must m be, so that the count in a bag is typically off by no more than half a screw?

**Plan.** Two errors come together: those of the 500 screws in the bag, and the one of the measure. They are independent of each other, because they come from different screws. So their variances add. Work in grams. Half a screw is 1 gram.

**Work.** *The bag:* 500 independent screws give the variance $$500\cdot0.02^2$$.

*The measure:* the average of m screws has the variance $$0.02^2/m$$. It is used 500 times, always the same. That is a factor, and a factor counts squared: $$500^2\cdot0.02^2/m$$.

Together:

$$\operatorname{Var} = 0.02^2\Bigl(500 + \frac{250\,000}{m}\Bigr)$$

It is to be at most 1. So the bracket may be 1/0.0004 = 2500, and

$$\frac{250\,000}{m} \le 2000 \quad\Longrightarrow\quad m \ge 125$$

**Close.** Compare what a few values of m give, in screws:

| m | 10 | 50 | 125 | 500 |
| --- | --- | --- | --- | --- |
| off by | 1.6 | 0.74 | 0.5 | 0.32 |

At first each additional screw helps a lot, and then hardly any. *The bag itself puts 0.22 into it, and no measure in the world can take that away.* This is how one plans a measurement: write down all sources, add their squares, and work on the largest. Work on a small one is wasted. If the measure is off by 3 and the bag by 0.5, the two together are off by 3.04.

### Example 2: Your move. Kayaks and climbing

On a small lake you want to run a business. Two things are possible: hire out kayaks, or open a climbing hall. For each 100 that you put in, both bring 20 a year on the average. The kayaks scatter with σ = 6, the hall with σ = 3. In sunny summers people paddle, in rainy ones they climb. The correlation is −0.5. You put the share w into the kayaks and the rest into the hall.

- (a) What does the mixture bring on the average?
- (b) What is the covariance of the two?
- (c) Write the variance of the mixture as a function of w.
- (d) Which w gives the smallest scatter, and how large is it?
- (e) What would be best if the correlation were +0.5?
- (f) Is the mixture always steadier than its steadiest part?

<details class="check" markdown="1">
<summary>Part (a): the average</summary>

20w + 20(1 − w) = 20, whatever w is. So only the scatter matters here.

</details>

<details class="check" markdown="1">
<summary>Part (b): the covariance</summary>

ρ · 6 · 3 = −0.5 · 18 = −9.

</details>

<details class="check" markdown="1">
<summary>Part (c): the variance</summary>

$$\begin{aligned} V(w) &= 36w^2 + 9(1-w)^2 - 18w(1-w) \\[4pt] &= 63w^2 - 36w + 9 \end{aligned}$$

At w = 0 it is 9, the hall alone. At w = 1 it is 36, the kayaks alone.

</details>

<details class="check" markdown="1">
<summary>Part (d): the best mixture</summary>

126w − 36 = 0, so w = 2/7 = 0.29. Then V = 9 − 36²/252 = 3.86, and σ = 1.96.

*You have taken money out of the steady business and put it into the wild one, and the whole has become steadier.*

{% include figure.html name="vc-mix" caption="The scatter of the mixture against the share w of the kayaks, for three correlations. At the left end is the hall alone. With −0.5 the curve dips far below it, with 0 a little, and with 0.5 it does not dip at all." %}

</details>

<details class="check" markdown="1">
<summary>Part (e): the other sign</summary>

Now V = 36w² + 9(1 − w)² + 18w(1 − w) = 27w² + 9. That is smallest at w = 0. Everything into the hall.

</details>

<details class="check" markdown="1">
<summary>Part (f): always?</summary>

No. The slope of V at w = 0 is 2(Cov − 9). A little of the wild one helps exactly if this is negative, so if Cov < 9, which means ρ < 9/18 = 0.5. In general: if ρ is smaller than the small σ divided by the large one. *It does not have to be negative.* It must only be small enough.

</details>

### Example 3: Off the usual path. The new shoe

**Asked.** A manufacturer has a new running shoe. Ten runners each run 10 kilometres twice, once with the old shoe and once with the new one. On the average the new one is 0.5 minutes faster. The times of the ten lie around 45 minutes, with a standard deviation of 6. Does that say anything?

**The wrong turn.** "A difference of two times has the variance 36 + 36 = 72, so the standard deviation is 8.5. For the mean of ten that is 8.5/√10 = 2.7 minutes. The half minute is lost in the noise. We would need thousands of runners."

**What went wrong.** The variances were added as if the two times were independent. But they are times of the *same* runner. Whoever is fast with the old shoe is fast with the new one too.

**How to notice.** Ask why the 6 minutes are there. They come from the fact that people are different. And for this the experiment had a remedy: each one runs twice. *If two numbers have a common cause, the covariance must be in the calculation, and here it has a minus in front of it.*

**The right way.** For a difference the mixed term is subtracted:

$$\begin{aligned} \operatorname{Var}(X-Y) = {}&\operatorname{Var}(X) + \operatorname{Var}(Y) \\[4pt] &- 2\operatorname{Cov}(X,Y) \end{aligned}$$

Say that the two times of a runner have the correlation 0.99. Then the covariance is 0.99 · 36 = 35.64, and the variance of the difference is 72 − 71.28 = 0.72. So σ = 0.85 minutes, and for the mean of ten 0.85/√10 = 0.27. The half minute is nearly twice that. It is worth looking further.

In practice nobody has to know ρ. *Compute the ten differences first, and then their scatter.* What the runners have in common has dropped out by itself.

**Close.** The common error of Step 5 was an enemy because everything was *added*. Here one subtracts, and the same common part becomes a friend. That is the whole art of comparing: same person, same day, same road. And what is left out here? If all ten wear the new shoe second, then "tired" or "warmed up" is a common error of the *differences*, and no number of runners removes it. So let a coin decide who begins with which.

## What people get wrong

**Adding standard deviations.** Two independent errors of 3 and 4 give 5, not 7. *How to notice:* your doubt grows in proportion to the number of parts. It should grow with the root.

**Using √n where a common cause is at work.** *How to notice:* before you divide by √n, ask: "What is the *same* for all of these readings?" The device, the person, the day, the method, the family. Each answer is an error that does not shrink.

**Subtracting variances for a difference.** Var(X − Y) of two independent numbers is the *sum* of the variances. *How to notice:* your result says that a difference is more certain than each of its two parts. That is possible only if the two have something in common.

**Taking correlation 0 for "nothing to do with each other".** It only sees straight lines. *How to notice:* look at the picture, every time.

**Taking correlation for steepness.** ρ = 0.9 does not mean that Y rises by 0.9 when X rises by 1. It says how closely the points follow a line, whatever its slope is. *How to notice:* change the unit of Y. The slope changes, ρ does not.

**Taking correlation for a cause.** On days when much ice cream is sold, more people get sunburnt. *How to notice:* the number is followed by a "because". Look for a third thing that moves both.

**Squaring the average.** E(X²) is larger than (E(X))², by exactly the variance. *How to notice:* a square, an energy, an area or a waiting time was computed from the average alone.

**Letting one value do all the work.** A single distance of 100 counts in the variance as much as 10,000 distances of 1. *How to notice:* leave out the most distant value and compute again.

## Your turn

Thirteen problems. Work each one on paper before you open its solution. When a sum or an average comes up, ask first whether the parts have something in common.

### Warm-up

**1.** There are two ways to work. The train takes 28, 30 or 32 minutes with the chances ¼, ½ and ¼. The car takes 20 minutes with the chance 0.6, and 45 with 0.4.

- (a) Compute the two averages.
- (b) Compute the two variances from the distances to the average.
- (c) Do it once more with the shortcut.
- (d) You have to be there in 35 minutes. Which way do you take? Which number told you so?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Train 30. Car 12 + 18 = 30.

(b) Train: ¼ · 4 + ¼ · 4 = 2. Car: 0.6 · 100 + 0.4 · 225 = 150.

(c) Train: ¼ · 784 + ½ · 900 + ¼ · 1024 − 900 = 902 − 900 = 2. Car: 0.6 · 400 + 0.4 · 2025 − 900 = 1050 − 900 = 150.

(d) The train is never late, the car on 40 of 100 days. The averages are equal and say nothing. The scatter is what matters, 1.4 minutes against 12.2.

**Check.** 12.2 is a typical distance: the car is off by 10 or by 15. ✓

**Answer:** (a) 30 and 30. (b), (c) 2 and 150. (d) The train.

</details>

**2.** The temperature at noon in July has the expected value 20 °C and the standard deviation 3 °C.

- (a) What are the two numbers in degrees Fahrenheit, F = 1.8C + 32? And the variance?
- (b) What is E(C²)?
- (c) Four noons that are far apart are independent. What is the standard deviation of their mean?
- (d) What is the standard deviation of the difference of two of them?
- (e) And of 4C, if somebody just multiplies one noon by 4? Compare with the sum of four noons.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 68 and 5.4. The 32 moves everything and does not scatter anything. The variance is 5.4² = 29.16.

(b) 20² + 3² = 409.

(c) 3/√4 = 1.5.

(d) √(9 + 9) = 4.24.

(e) 4 · 3 = 12. The sum of four different noons has only √4 · 3 = 6. *Four times the same is not the same as four times.*

**Check.** (a) 1.8² · 9 = 3.24 · 9 = 29.16. ✓

**Answer:** (a) 68, 5.4, 29.16. (b) 409. (c) 1.5. (d) 4.24. (e) 12 against 6.

</details>

**3.** A café has noted what one guest orders. X is the number of coffees, Y the number of pieces of cake.

| | Y = 0 | Y = 1 |
| --- | --- | --- |
| **X = 1** | 0.3 | 0.2 |
| **X = 2** | 0.1 | 0.4 |

- (a) Compute E(X), E(Y) and E(XY).
- (b) What are the covariance and the correlation?
- (c) What is the variance of X + Y by the formula?
- (d) Write down the distribution of X + Y and check it.
- (e) A coffee costs 3 and a piece of cake 4. What is the standard deviation of the bill?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) E(X) = 1 · 0.5 + 2 · 0.5 = 1.5. E(Y) = 0.6. For E(XY) only the right column counts: 1 · 0.2 + 2 · 0.4 = 1.0.

(b) Cov = 1.0 − 0.9 = 0.1. Var(X) = 0.25 and Var(Y) = 0.6 · 0.4 = 0.24. So ρ = 0.1/√0.06 = 0.41. Whoever drinks a second coffee is more likely to eat cake.

(c) 0.25 + 0.24 + 0.2 = 0.69.

(d) 1 with 0.3, 2 with 0.3, 3 with 0.4. The average is 2.1, the average of the squares 0.3 + 1.2 + 3.6 = 5.1, and 5.1 − 2.1² = 0.69. ✓

(e) 9 · 0.25 + 16 · 0.24 + 2 · 3 · 4 · 0.1 = 2.25 + 3.84 + 2.4 = 8.49. The root is 2.91.

**Check.** If the two were independent, the 2.4 would be missing: √6.09 = 2.47. It must be more, because the two rise together. ✓

**Answer:** (a) 1.5, 0.6, 1.0. (b) 0.1 and 0.41. (c) 0.69. (e) 2.91.

</details>

**4.** A till adds 1,000 prices, each of them rounded to the nearest cent. Before the rounding every value between −½ and ½ cent was equally likely as an error, and the errors of different prices have nothing to do with each other. (In [lesson 5.10](/math/advanced-algebra/inequalities-as-tools/) you found that the total is off by at most 5 dollars.)

- (a) What is the variance of one rounding error? *Hint: an integral instead of a sum.*
- (b) By how much is the total typically off?
- (c) After how many prices is it typically one dollar?
- (d) Another shop rounds every price *up* to the next cent. What happens to its total?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The average is 0. So the variance is the average of x²:

$$\int_{-1/2}^{1/2}x^2\,dx = \frac1{12}$$

(b) √(1000/12) = 9.1 cents. *Less than 10 cents instead of 5 dollars.* The 5 dollars are what can be guaranteed, and the 9 cents are what happens.

(c) n/12 = 100², so n = 120,000.

(d) Now each error lies between 0 and 1 cent and has the average ½. The total is too large by 500 cents on the average, 5 dollars, and around this it scatters by the same 9.1 cents. *A one-sided error grows with n, the scatter only with √n.*

**Check.** σ for one rounding is √(1/12) = 0.29 cents. The errors go up to 0.5, so this is a reasonable typical size. ✓

**Answer:** (a) 1/12. (b) 9.1 cents. (c) 120,000. (d) About 5 dollars too much.

</details>

**5.** True or false? Give a reason or a counterexample.

- (a) For independent X and Y, Var(X − Y) = Var(X) − Var(Y).
- (b) The standard deviation of X + Y is never larger than the sum of the two standard deviations.
- (c) If Cov(X, Y) = 0, then X and Y are independent.
- (d) Var(X + Y) = Var(X) + Var(Y) holds only for independent numbers.
- (e) If the variance is 0, the number is always the same.
- (f) If X is measured in metres instead of centimetres, the correlation with Y changes.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. It is the sum. Otherwise the difference of two equal dice would have the variance 0.

(b) True. It is the third side of a triangle. By the formula: 2Cov is at most $$2\sigma_X\sigma_Y$$, and $$\sigma_X^2 + \sigma_Y^2 + 2\sigma_X\sigma_Y = (\sigma_X+\sigma_Y)^2$$.

(c) False. X = −1, 0, 1 and Y = X².

(d) False. Covariance 0 is enough, as the example in (c) shows.

(e) True. An average of squares is 0 only if every square with a positive weight is 0.

(f) False. Numerator and denominator both take the factor.

**Check.** (d) with that example: Var(X) = 2/3, Var(Y) = 2/3 − 4/9 = 2/9. X + Y is 0, 0 or 2 with ⅓ each: average ⅔, variance 4/3 − 4/9 = 8/9 = 2/3 + 2/9. ✓

**Answer:** True: (b), (e). False: (a), (c), (d), (f).

</details>

### In the wild

**6.** Two people measure the height of a mountain pass. One gets 1,842 metres with the standard deviation 3, the other 1,848 with 6. The errors are independent.

- (a) Take the plain average. How large is its standard deviation? Compare it with the better measurement alone.
- (b) Give the first one the weight w and the second one 1 − w. Which w is best, and what comes out?
- (c) Show that in general the weights should be in the ratio 1/σ₁² : 1/σ₂².
- (d) It turns out that both started from the same bench mark in the village, whose height is itself uncertain by 4 metres. What is the doubt now?
- (e) Is the difference of 6 metres suspicious?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Several measurements of one thing: a weighted average. The variances are added with the squares of the weights.

(a) 1,845, with ½ · √(9 + 36) = 3.35. *Worse than the first one alone.* A bad measurement with the same say does harm.

(b) V = 9w² + 36(1 − w)². The derivative 18w − 72(1 − w) is 0 at w = 0.8. The height is 0.8 · 1842 + 0.2 · 1848 = 1,843.2, and V = 5.76 + 1.44 = 7.2, so σ = 2.68. Now the bad one helps a little.

(c) σ₁²w = σ₂²(1 − w), so w : (1 − w) = σ₂² : σ₁² = 1/σ₁² : 1/σ₂². Here (1/9) : (1/36) = 4 : 1. ✓

(d) The common error goes through the average untouched: √(7.2 + 16) = 4.82 metres. *Two more people with the same bench mark would hardly change anything. A second bench mark would.*

(e) No. The difference has the standard deviation √45 = 6.7. (The bench mark drops out of it.)

**Check.** 1/9 + 1/36 = 5/36 = 1/7.2. The certainties 1/σ² simply add. ✓

**Answer:** (a) 3.35. (b) w = 0.8, 1,843.2 ± 2.68. (d) 4.82. (e) No.

</details>

**7.** A town asks 1,000 inhabitants whether they want an indoor swimming pool. To save trouble, it visits 250 families and asks four people in each. In one family people often think alike: the correlation of two answers is 0.6. Say that half of the town is in favour.

- (a) How uncertain would the share be with 1,000 independent people?
- (b) How large is the variance of the *sum* of four answers from one family, compared with four independent ones?
- (c) How uncertain is the share really?
- (d) How many independent people is the survey worth?
- (e) How uncertain would it be if only one person had been asked in each of the 250 families?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** People in groups. The answers within a group have a common cause, and the groups are independent of each other.

(a) √(0.5 · 0.5/1000) = 0.0158, so 1.6 points.

(b) Four variances and 4 · 3 = 12 covariances: (4 + 12 · 0.6)σ² = 11.2σ², instead of 4σ². That is a factor of 2.8.

(c) The families are independent, so the factor stays: 0.0158 · √2.8 = 0.026, so 2.6 points.

(d) 1000/2.8 = 357.

(e) √(0.25/250) = 0.032, 3.2 points. *The other 750 conversations are worth 107 people.* If they cost nothing, take them. If each costs money, visit more families instead.

**Check.** With ρ = 1 the factor would be 4, and the survey would be worth 250 people, one for each family. ✓

**Answer:** (a) 1.6 points. (b) 2.8 times. (c) 2.6 points. (d) 357. (e) 3.2 points.

</details>

**8.** A bus runs every ten minutes "on the average". In truth they come in pairs: the gaps are 2 minutes or 18, each equally often. You go to the stop without looking at the clock.

- (a) How likely is it that you arrive in one of the long gaps?
- (b) How long do you wait on the average?
- (c) Show that for a gap T it is in general $$\tfrac{E(T^2)}{2\,E(T)}$$, and write this with μ and σ.
- (d) What would you wait if all gaps were 10 minutes?
- (e) A school has a class with 10 pupils and one with 90. What is the average size of a class? And what do the pupils say on the average, if you ask each one about the size of their class?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** You do not pick a gap at random. You pick a *minute* at random, and long gaps have more minutes.

(a) Of 20 minutes 18 belong to the long gap: 0.9.

(b) In a long gap you wait 9 minutes on the average, in a short one 1. Together 0.9 · 9 + 0.1 · 1 = 8.2 minutes.

(c) A gap of length t is hit with the weight t · P(T = t)/E(T), and then the wait is t/2. Add up: $$\sum\tfrac t2\cdot\tfrac{t\,P(T=t)}{E(T)} = \tfrac{E(T^2)}{2E(T)}$$. With E(T²) = μ² + σ²:

$$\text{wait} = \frac\mu2\Bigl(1 + \frac{\sigma^2}{\mu^2}\Bigr)$$

(d) 5 minutes. *The scatter alone costs you 3.2 minutes.* The bus company can say with good reason that a bus comes every ten minutes.

(e) The classes: 50 on the average. The pupils: (10 · 10 + 90 · 90)/100 = 82. Both are right. They average over different things.

**Check.** σ = 8, since both gaps are 8 away from 10. 5 · (1 + 64/100) = 8.2. ✓

**Answer:** (a) 0.9. (b) 8.2 minutes. (d) 5. (e) 50 and 82.

</details>

**9.** An insurance company has 10,000 houses. Each costs it 100 a year on the average, with a standard deviation of 5,000. (Nearly always nothing, and rarely very much.)

- (a) Fires are independent. What is the expected total for a year, and what is its standard deviation?
- (b) How large are the expected cost and the standard deviation *per house*?
- (c) Storms hit many houses at the same time. Say that the correlation between two houses is 0.01. What is the standard deviation of the total now?
- (d) How many independent houses are these 10,000 worth?
- (e) What can the company do?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A large sum with a small correlation. Do not trust that 0.01 is little. There are 10,000 · 9,999 pairs of it.

(a) 1,000,000, with √10,000 · 5,000 = 500,000.

(b) 100 and 50. *That is why insurance works.* For one house 5,000 is a catastrophe, and in a company of 10,000 each carries 50 of it.

(c) The factor in the variance is 1 + 9,999 · 0.01 = 101. So 500,000 · √101 = 5.0 million. Ten times as much, and five times the expected total.

(d) 10,000/101 = 99.

(e) More houses in the same place do not help, the common part stays. It needs houses in places with *other* storms, or it insures itself with a company that has them. That is called reinsurance.

**Check.** With the formula of Step 5: √(0.99/10,000 + 0.01) · 5,000 = 502 per house, times 10,000 is 5.0 million. ✓

**Answer:** (a) 1 million ± 500,000. (b) 100 ± 50. (c) 5.0 million. (d) 99. (e) Spread over regions.

</details>

**10.** The mark in an exam is skill plus luck. Among the candidates the skill has the variance 64. The luck has the variance 36 and is independent of the skill, and new for each exam.

- (a) What is the standard deviation of the marks?
- (b) Everybody writes two exams. What is the correlation between the two marks?
- (c) One takes the average of n exams. Which part of the variance is now skill? Compute it for n = 2.
- (d) How many exams are needed until it is 90 per cent?
- (e) One of the examiners is always strict. Does this averaging help against that?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Two numbers with a common part. The covariance is the variance of what they have in common.

(a) √(64 + 36) = 10.

(b) Cov(S + L₁, S + L₂) = Var(S) = 64, since all the other pairs are independent. So ρ = 64/100 = 0.64. *The correlation of a test with its repetition tells you how much of it is not luck.*

(c) 64/(64 + 36/n). For n = 2: 64/82 = 0.78.

(d) 36/n ≤ 64/9 = 7.11, so n ≥ 5.06. Six exams.

(e) Only if each exam has a different examiner. If all of a candidate's exams are marked by the strict one, it is a common error, and it stays.

**Check.** n = 6: 64/(64 + 6) = 0.914. n = 5: 64/71.2 = 0.899. ✓

**Answer:** (a) 10. (b) 0.64. (c) 0.78. (d) 6.

</details>

### Stretch

**11.** In the last lesson you met the small counter: it stands at C, and at each event it rises by 1 with the chance $$2^{-C}$$. $$Y_n = 2^C$$ has the average n + 1. How far is it off?

- (a) Suppose that C has a certain value now. By how much does $$Y^2 = 4^C$$ grow on the average with the next event?
- (b) Find $$E(Y_n^2)$$, and show that the variance is n(n − 1)/2.
- (c) How large is the typical error after 1,000 events, in per cent?
- (d) How many such counters would you have to average for an error of 10 per cent?
- (e) A better way: let the counter rise with the chance $$b^{-C}$$, with a b just above 1, and estimate n by $$\tfrac{b^C - 1}{b - 1}$$. Then the variance is (b − 1)n(n − 1)/2. Which b gives 10 per cent? How far has the counter to count for a million events?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) With the chance $$2^{-C}$$ it grows from $$4^C$$ to $$4\cdot4^C$$, so by $$3\cdot4^C$$. On the average that is $$3\cdot2^C = 3Y$$.

(b) On the average over all cases the next event adds $$3E(Y_n) = 3(n+1)$$. At the start it is 1. So

$$\begin{aligned} E(Y_n^2) &= 1 + 3(1 + 2 + \dots + n) \\[4pt] &= 1 + \tfrac32n(n+1) \end{aligned}$$

Take off (n + 1)² = n² + 2n + 1. What remains is ½n² − ½n = n(n − 1)/2.

(c) √499,500 = 707, so 71 per cent. *Right on the average, and nearly useless in a single case.*

(d) 0.707/√k = 0.1, so k = 50.

(e) √((b − 1)/2) = 0.1 gives b = 1.02. For a million: $$1.02^C = 1 + 0.02\cdot10^6 = 20{,}001$$, so C is about ln 20,001/ln 1.02 = 500. That fits into 9 bits. *One counter with small steps is worth fifty with large ones.*

**Check.** After three events Y was 2, 4 or 8 with ¼, ⅝, ⅛. E(Y²) = 1 + 10 + 8 = 19, and 19 − 16 = 3 = 3 · 2/2. ✓

**Answer:** (a) By 3Y. (c) 71 per cent. (d) 50. (e) b = 1.02, up to about 500.

</details>

**12.** Why does one divide by n − 1? You have n independent values of a number with the variance σ², and you do not know its average μ. You take the average of your values, $$\bar X$$, and add up the squares of the distances from it: $$S = \sum(X_i - \bar X)^2$$.

- (a) Begin with n = 2. Show that S = ½(X₁ − X₂)². What is E(S)?
- (b) Show for any n: $$S = \sum(X_i - \mu)^2 - n(\bar X - \mu)^2$$.
- (c) What is E(S)? By what must you divide, so that σ² comes out on the average?
- (d) Say in one sentence why dividing by n gives too little.
- (e) For which n does it matter?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Both values are half of the difference away from their middle. So S = 2 · (½(X₁ − X₂))² = ½(X₁ − X₂)². The difference has the average 0 and the variance 2σ². So E(S) = σ². *With two values you must divide by 1, not by 2.*

(b) Write $$X_i - \mu = (X_i - \bar X) + (\bar X - \mu)$$, square it and add up. In the mixed term stands $$\sum(X_i - \bar X) = 0$$. So $$\sum(X_i-\mu)^2 = S + n(\bar X-\mu)^2$$.

(c) The first sum has the average nσ². The second one is n times the variance of the mean, n · σ²/n = σ². So

$$E(S) = n\sigma^2 - \sigma^2 = (n-1)\sigma^2$$

Divide by n − 1.

(d) The average of the values sits as close to these very values as any number can (lesson 9.11), closer than the true μ, so the distances from it are a little too small.

(e) With n = 5 the variance would be too small by the factor 0.8, and σ by about 11 per cent. With n = 100 it is half a per cent. *If it matters whether you divide by n or by n − 1, you have too few values anyway.*

**Check.** Two throws of a die: the average of ½(X₁ − X₂)² over all 36 is ½ · (10 · 1 + 8 · 4 + 6 · 9 + 4 · 16 + 2 · 25)/36 = 105/36 = 2.92, the variance of a die. ✓

If the true μ is known, for example from the drawing of a part, then divide by n.

**Answer:** (a) σ². (c) (n − 1)σ², so divide by n − 1. (e) For small n.

</details>

**13.** Back to the party where n guests draw the mixed presents. On the average one of them draws their own. Now the scatter. $$X_i$$ is 1 if guest i has their own present.

- (a) What is the variance of one switch?
- (b) For two guests, how likely is it that both have their own? What is the covariance of their switches?
- (c) What is the variance of the number of all who have their own?
- (d) Which distribution of the last lessons has the average 1 and the variance 1?
- (e) Now in general: n numbers with the same variance, and each pair has the same correlation ρ. How negative can ρ be at most? What does it say for three people who are all supposed to be of opposite opinions?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) p(1 − p) with p = 1/n: $$\tfrac1n - \tfrac1{n^2}$$.

(b) $$\tfrac1n\cdot\tfrac1{n-1}$$. So

$$\operatorname{Cov} = \frac1{n(n-1)} - \frac1{n^2} = \frac1{n^2(n-1)}$$

It is positive, but tiny.

(c) n variances and n(n − 1) covariances:

$$\begin{aligned} &n\Bigl(\frac1n - \frac1{n^2}\Bigr) + \frac{n(n-1)}{n^2(n-1)} \\[4pt] &= 1 - \frac1n + \frac1n = 1 \end{aligned}$$

*Average 1 and standard deviation 1, with 5 guests and with 5,000.*

(d) The Poisson distribution with λ = 1. (Its variance is λ: take np(1 − p) and let p become small while np stays.) In lesson 14.1 the chance that nobody has their own came out near 1/e, and that is its weight at 0.

(e) The variance of the sum must not be negative: n + n(n − 1)ρ ≥ 0, so ρ ≥ −1/(n − 1). For three it is −½. *Two can be exact opposites. Three cannot.* If A is against B and B is against C, then A and C have something in common.

**Check.** For n = 2 both have their own or nobody has, each with ½. The number is 2 or 0: average 1, variance 1. ✓

**Answer:** (a) 1/n − 1/n². (b) 1/(n(n − 1)), covariance 1/(n²(n − 1)). (c) 1. (d) Poisson with λ = 1. (e) −1/(n − 1).

</details>

## In a paper

Kaiming He, Xiangyu Zhang, Shaoqing Ren and Jian Sun, "Delving Deep into Rectifiers: Surpassing Human-Level Performance on ImageNet Classification", 2015. A neural network that recognises pictures consists of layers. Each layer takes numbers x, forms many weighted sums $$y = w_1x_1 + \dots + w_nx_n$$, sets all negative results to 0, and passes the rest on. This "set to 0" is called ReLU. During training the weights w are improved step by step. But at the very beginning they are *random numbers*. How large should these random numbers be?

It sounds like a detail. But in a network with thirty layers, whatever one layer does to the size of the numbers is done thirty times.

**Count along.** The paper writes Var[y] for the variance of one number in the layer, and n for the number of terms in the sum. The weights are independent, with the average 0. So the paper begins with

$$\operatorname{Var}[y] = n\operatorname{Var}[wx] = n\operatorname{Var}[w]\,E[x^2]$$

The first equals sign is Step 4. The second one you will show yourself. And then comes the sentence on which everything hangs:

> It is worth noticing that $$E[x_l^2] \ne \operatorname{Var}[x_l]$$ unless $$x_l$$ has zero mean.

(The small l is the number of the layer.) After the ReLU no x is negative, so their average is *not* 0. An earlier rule was derived for layers without a ReLU, and there the average *is* 0.

**Work it.**

- (a) Let w and x be independent, and E(w) = 0. Show that Var(wx) = Var(w) · E(x²).
- (b) The y of the layer before is spread symmetrically around 0, and x = max(0, y). Show that E(x²) = ½Var(y).
- (c) By which factor does the variance change from one layer to the next? How large must the standard deviation of w be, so that nothing changes? Compute it for the paper's first layers with n = 9 · 64 = 576.
- (d) The earlier rule was n · Var(w) = 1. What is left of the *standard deviation* of the signal after 22 layers, and after 30?
- (e) Others simply took σ = 0.01 everywhere. The paper looks at the correction signal, which runs *backwards* through the layers during training. The same rule holds for it, only that n counts the results of a layer and not its inputs. In one well-known network it passes nine layers in which 0.059, 0.042, 0.029 and 0.021 would have been right, once, twice, twice and four times. By what factor is this signal too small in the end?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) E(wx) = E(w)E(x) = 0. So the variance is E(w²x²) = E(w²)E(x²), because w² and x² are independent too. And as E(w) = 0, E(w²) = Var(w).

(b) x² is y² if y is positive, and 0 otherwise. By symmetry each side contributes half of E(y²) = Var(y).

(c) By ½n · Var(w). It must be 1:

$$\sigma_w = \sqrt{\frac2n}$$

For n = 576 that is √0.003472 = 0.059, the value in the paper.

(d) In each layer the variance is halved, and σ is divided by √2. After 22 layers 1/2¹¹ = 1/2,048 is left, after 30 layers 1/2¹⁵ = 1/32,768.

(e) 5.9 · 4.2² · 2.9² · 2.1⁴ = 17,000. The paper says 1.7 × 10⁴.

</details>

**What came out.** With 30 layers a network with the new starting values learned, and with the earlier rule it did not move. "Completely stalls", says the paper. One factor of 2 under a root decided whether something happens or not. And the authors are honest about what the rule does *not* do. With 22 layers both versions learn, and about the accuracy in the end they write:

> We have not observed clear superiority of one to the other on accuracy.

The network with 30 layers was even worse than one with 14. A good start is not yet a good end.

**Read closely.** Two places deserve a second look.

*The assumption is stronger than necessary.* The paper assumes that the numbers $$x_1, \dots, x_n$$ are independent of each other. For pictures that is certainly wrong: neighbouring points look alike. Does the calculation break down? No. It needs only the covariance of two *terms*, and

$$\begin{aligned} \operatorname{Cov}(w_1x_1, w_2x_2) &= E(w_1)E(w_2)E(x_1x_2) \\[4pt] &= 0 \end{aligned}$$

The weights are independent with the average 0. That is enough, however much the x hang together. *When you find an assumption that is obviously false, look whether the proof really uses it.*

*Right on the average is not yet typical.* The rule keeps the average of y² over all possible random starts. But you start only once. In each layer the size is multiplied by a random factor with the average 1, and thirty such factors in a row behave like the bank of [lesson 14.4](/math/probability-and-statistics/expectation/): a few starts with enormous values carry the average, and most lie below it. The program shows how much this matters. For layers with 16 numbers the middle start has lost 99 per cent of y² after 30 layers. With 256 it is about a quarter. The network with 30 layers in the paper consists mostly of layers of this size, so there it does no harm. The rule works because these networks are *wide*, and the paper does not mention it.

**Four things for a reader.** First, wherever a variance is computed, ask over what: over the pictures, or over the random starts? Here it is the starts. Second, E(x²) and Var(x) are the same only if the average is 0, and the earlier rule stumbled over exactly this. Third, a factor that is close to 1 becomes interesting when it is applied thirty times. Fourth, value a paper that says where its method brings nothing.

## In code

Optional. Nothing later depends on it.

The first part fills 2,000 bags, each time with a new measure from m screws, and compares the scatter with Example 1. The second part sends a signal of size 1 through 30 layers with random weights. `random.gauss(a, s)` draws a number from a bell curve with the average a and the standard deviation s. You will not find the weights in the program. If they are drawn from a bell curve, then the results y of a layer are again independent draws from a bell curve, with the variance factor/n · Σx². So the program draws the y directly.

```python
import random
from math import sqrt
from statistics import mean, median, pstdev


def bag(m, n=500, weight=2.0, sigma=0.02):
    """How many screws the scale sees in a bag of n, measured with m."""
    unit = mean(random.gauss(weight, sigma) for _ in range(m))
    return sum(random.gauss(weight, sigma) for _ in range(n)) / unit


def signal(layers, n, factor=2.0):
    """The mean square after so many layers, if Var(w) = factor / n."""
    size = 1.0
    for _ in range(layers):
        kept = (max(0.0, random.gauss(0, 1)) for _ in range(n))
        size *= factor / n * sum(x * x for x in kept)
    return size


if __name__ == "__main__":
    random.seed(1405)
    for m in (10, 125):
        seen = pstdev(bag(m) for _ in range(2000))
        print(f"measure with {m:3}: scatter {seen:.2f} screws,",
              f"calculated {0.01 * sqrt(500 + 250000 / m):.2f}")
    for n in (16, 64, 256):
        ends = [signal(30, n) for _ in range(500)]
        print(f"width {n:3}: average {mean(ends):.2f},",
              f"middle {median(ends):.3f}")
    old = median(signal(30, 256, factor=1.0) for _ in range(100))
    print(f"earlier rule, width 256: middle {old:.1e}")
```

It prints:

```text
measure with  10: scatter 1.60 screws, calculated 1.60
measure with 125: scatter 0.50 screws, calculated 0.50
width  16: average 0.48, middle 0.007
width  64: average 1.01, middle 0.308
width 256: average 1.02, middle 0.725
earlier rule, width 256: middle 8.0e-10
```

The column "middle" is the median. Look at the average for the width 16. It should be 1. It is carried by a few enormous starts that come very rarely, and among these 500 there were not enough of them. *So even the average of 500 starts tells you the wrong thing here.*

**Your turn.** Build the counter of Problem 11 with the base b as a parameter. Let it count 1,000 events, 400 times, with b = 2 and with b = 1.02. Do the average and the scatter come out as calculated?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def count(events, b):
    """The estimate of a small counter with the base b."""
    c = 0
    for _ in range(events):
        if random.random() < b**-c:
            c += 1
    return (b**c - 1) / (b - 1)


random.seed(1978)
for b in (2, 1.02):
    seen = [count(1000, b) for _ in range(400)]
    print(f"b = {b}: average {mean(seen):.0f}, scatter {pstdev(seen):.0f},",
          f"calculated {sqrt((b - 1) * 1000 * 999 / 2):.0f}")
```

```text
b = 2: average 987, scatter 712, calculated 707
b = 1.02: average 1003, scatter 102, calculated 100
```

</details>
