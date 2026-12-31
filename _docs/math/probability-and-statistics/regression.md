---
title: "Regression"
description: "A house gets a warm coat, and the gas bill falls by only five per cent. Was the money wasted? The winter was colder, so you must compare lines and not means. You learn what the slope of a line through scattered points really says, how wrong it may be, and which part of the scatter a line explains. You learn where a line may be used and where not, and why the worst places nearly always get better by themselves. In the paper you read the table of 928 heights that gave the whole subject its strange name."
level: Advanced
time: 5 h
math: true
prereqs:
  - /math/probability-and-statistics/hypothesis-tests-and-p-values/
  - /math/linear-algebra/orthogonality-and-least-squares/
next:
  - /math/probability-and-statistics/bayesian-inference/
---

## The problem

A family has had its house insulated. It was expensive. In five weeks before, and in five weeks of the next winter, they wrote down the mean temperature outside and the gas that they used, in cubic metres a day.

Before:

| °C | 0 | 2 | 4 | 6 | 8 |
| --- | --- | --- | --- | --- | --- |
| gas | 12.0 | 10.5 | 8.2 | 6.1 | 5.2 |

After:

| °C | −4 | −2 | 0 | 2 | 4 |
| --- | --- | --- | --- | --- | --- |
| gas | 10.7 | 8.9 | 7.8 | 6.9 | 5.7 |

The mean was 8.4 before and is 8.0 now. "Five per cent", says a disappointed voice at the kitchen table. "For all that money."

But look at the temperatures. The second winter was colder by 4 degrees. *One must not compare the weeks as they are. One must compare them at the same temperature.* And there are hardly two weeks with the same temperature.

**How much does the insulation save, and how sure is that?**

You will need two lines, and not only the lines but also their errors. The answer is a third, and not a twentieth.

## Building the idea

### Step 1: A line of means

Imagine very many weeks with exactly 4 °C. They would not all use the same gas. Somebody has a bath, a window stays open. There would be a whole distribution for 4 °C, with a mean. For 5 °C there would be another one, with a lower mean. **Regression** asks how this mean moves if x moves.

The simplest answer is a line:

$$y = \alpha+\beta x+\text{noise}$$

The noise has the average 0 and the same σ everywhere. α and β belong to the house. We do not know them. From our weeks we get estimates a and b, by least squares ([lesson 12.13](/math/linear-algebra/orthogonality-and-least-squares/)). If one counts x from its mean, the two equations fall apart, and

$$b=\frac{\sum(x-\bar x)(y-\bar y)}{\sum(x-\bar x)^2},\qquad a=\bar y-b\,\bar x$$

We call the sum on top $$S_{xy}$$ and the sum below $$S_{xx}$$. The second formula says: *the line goes through the point of the two means.*

For the weeks before: x̄ = 4 and ȳ = 8.4. The distances of x are −4, −2, 0, 2, 4, so $$S_{xx}$$ = 40. The distances of y are 3.6, 2.1, −0.2, −2.3, −3.2. $$S_{xy}$$ = −14.4 − 4.2 + 0 − 4.6 − 12.8 = −36. So b = −36/40 = −0.9 and a = 8.4 + 3.6 = 12.

$$\begin{aligned} \text{before:}\quad & 12.0-0.9\,x \\[2pt] \text{after:}\quad & 8.0-0.6\,x \end{aligned}$$

(The second line comes in the same way.) *The slope is the property of the house.* For each degree that it gets colder, the old house needed 0.9 cubic metres more a day, and the new one 0.6. At 3 °C that is 9.3 against 6.2. A third is saved, and it is a third at every temperature, for both lines reach zero at the same place, at 13.3 °C. From there on nobody heats.

{% include figure.html name="rg-gas" caption="Gas against temperature, before and after. The two crosses are the means of the two groups. They lie nearly at the same height, since the second group was measured in colder weeks. The lines are far apart." %}

### Step 2: How wrong is a slope?

Other weeks would have given another line. How far would its slope jump? You will see below that b is a weighted sum of the y, and so its error comes out in one line:

$$\text{SE}(b)=\frac{\sigma}{\sqrt{S_{xx}}}$$

σ is the scatter of the points *around the line*. We estimate it from what the line leaves over. The **rests** y − (a + bx) are 0, 0.3, −0.2, −0.5 and 0.4. (In papers they are called *residuals*.) Their squares add up to 0.54. Divide not by 5 but by n − 2 = 3, since the line has used up two of the five numbers:

$$\begin{aligned} s &= \sqrt{\frac{0.54}{3}}=0.424 \\[4pt] \text{SE}(b) &= \frac{0.424}{\sqrt{40}}=0.067 \end{aligned}$$

With 3 degrees of freedom the factor is 3.18. So the slope before is −0.9 ± 0.21. After it is −0.6, with SE 0.045.

Look at what stands in the formula. A slope is known well if the points scatter little around the line, if there are many of them, *and if the x lie far apart*. Five weeks between 3 and 5 °C would have said hardly anything about the slope. If you may choose where to measure, measure at the ends.

And now the difference, as in the last two lessons: 0.9 − 0.6 = 0.3, with the error √(0.067² + 0.045²) = 0.081. There are 3 + 3 = 6 degrees of freedom, the factor is 2.45. So 0.30 ± 0.20. *The insulation works, and that is not luck.* But how much it works *for each degree* is known only roughly: somewhere between 0.1 and 0.5. (For the saving at a given temperature we can do better. Step 4 comes back to that.)

{% include viz.html type="function-plot" family="hourglass" %}

*Try it:* leave everything as it is and change only how far the x spread. The thin lines are what forty other families would have found. Then watch R² while you do it. The next step says what that is.

### Step 3: How much does the line explain?

Without the line you would say of any week: 8.4, give or take. The squares of the distances from the mean add up to 32.94. With the line there is only 0.54 left. The share that has gone is called **R²**:

$$R^2 = 1-\frac{\text{rest}}{\text{total}} = 1-\frac{0.54}{32.94} = 0.98$$

The temperature explains 98 per cent of the *variance* of the gas use. For a single line R² is the square of the correlation r from [lesson 14.5](/math/probability-and-statistics/variance-and-covariance/). That is Pythagoras, and the proof comes below.

R² is the number that everybody quotes, and it is easily misread:

- *A high R² does not say that the line is right.* A bend can have 0.98 too (Example 2).
- *A low R² does not say that the line is useless.* A slope can be sure and important although much else is going on (problem 3).
- *It depends on the range of x.* The same house, measured only between 3 and 5 °C, has the same slope and the same noise, but a far lower R², since there is less to explain.

### Step 4: The line, and the next week

How much gas in a week with 2 °C? The line says 10.2. But there are two questions here, and they have different answers.

*What is the mean of all weeks with 2 °C?* The line may lie too high or too low, and it may be tilted. The first error is σ²/n. The second grows with the distance from the middle. Both add as squares:

$$\text{SE}=\sigma\sqrt{\frac1n+\frac{(x-\bar x)^2}{S_{xx}}}$$

At 2 °C this is 0.42 · √(0.2 + 0.1) = 0.23.

*What will next week be?* Then the noise of that week comes in addition:

$$\text{SE}=\sigma\sqrt{1+\frac1n+\frac{(x-\bar x)^2}{S_{xx}}}$$

This is 0.42 · √1.3 = 0.48. With the factor 3.18: the mean is 10.2 ± 0.7, and a single week is 10.2 ± 1.5. *The first error vanishes if you measure long enough. The second never falls below σ.* The second range is called a **prediction interval**.

Now the question from the beginning can be answered. At 2 °C the old house needed 10.2 and the new one needs 8.0 − 1.2 = 6.8. The error of the new line at this place is 0.28 · √(0.2 + 0.1) = 0.15. So 3.4 cubic metres a day are saved, with the error √(0.23² + 0.15²) = 0.28, and the factor 2.45 makes ± 0.7 of it. Of 10.2 that is something between a quarter and two fifths. *This is much surer than the slopes*, for 2 °C lies in the middle of all ten weeks, and there a wrong tilt does little harm.

{% include figure.html name="rg-bands" caption="The line before the insulation with two bands. The narrow one is for the line itself, the wide one for a new week. Both are narrowest in the middle, and both open towards the sides." %}

The bands open like an hourglass, and still they are too optimistic far outside. They believe that the *line* goes on. At 20 °C it says −6 cubic metres a day. This house does not make gas. *A line is a good servant between the points and a bad prophet beyond them.*

### Step 5: Look at the rests

Everything so far has believed four things: the means lie on a line, the noise is equally large everywhere, the points are independent, and no single point does all the work. (The factor 3.18 also needs a noise that looks roughly like a bell.) None of this can be seen in a, b or R². You see it if you draw the rests against x.

- They should look like *nothing*: a band without any shape.
- *A bend* (plus, minus, minus, plus) says: this is no line. Take logarithms, or add a column with x².
- *A fan* says: the noise grows with x. Often the logarithm helps here too. Or give the uncertain points less weight.
- *One lonely point* far to the side pulls the line to itself. Calculate once without it. If the answer changes, then you have not measured a slope but one point.

### Step 6: What a slope does not say

"The more firefighters come, the larger is the damage." The slope is positive, sure and significant. Should one send fewer? Of course not. A large fire brings both.

*A slope compares cases that have been found. It does not say what happens if you change x.* Behind x something else can stand that moves both. If you can measure it, take it into the line as a second column:

$$y=\alpha+\beta_1x_1+\beta_2x_2+\text{noise}$$

Then β₁ says how y moves with x₁ *among cases with the same x₂*. This can change everything, even the sign (problem 7). What you have not measured you cannot take in. The only safe way is a lot: if a lot decides on x, only luck can hide behind it, and how much luck does you can calculate.

Our house was not drawn by lot either. Perhaps the family has been more careful since it paid so much. But the temperature, the strongest of all other causes, has been taken into account.

## Where the formula comes from

**The slope is a weighted sum.** In $$S_{xy}$$ one may leave out ȳ, since the distances x − x̄ add up to 0. So

$$b=\sum w_iy_i\quad\text{with}\quad w_i=\frac{x_i-\bar x}{S_{xx}}$$

The x are known numbers. Only the y are random, independent, each with the variance σ². By [lesson 14.5](/math/probability-and-statistics/variance-and-covariance/)

$$\text{Var}(b)=\sigma^2\sum w_i^2=\sigma^2\,\frac{S_{xx}}{S_{xx}^2}=\frac{\sigma^2}{S_{xx}}$$

*And on the average it is right.* The weights have the sum 0, so α drops out, and Σwᵢxᵢ = 1, so β remains: E(b) = β.

**No other weights do better.** Is there a cleverer way to weigh the y? Take any weights wᵢ + dᵢ. The new recipe must be right on the average for *every* α and β. So Σdᵢ = 0 and Σdᵢxᵢ = 0. Then also Σwᵢdᵢ = 0, for the wᵢ are made of the xᵢ and a constant. The variance is

$$\sigma^2\sum(w_i+d_i)^2=\sigma^2\sum w_i^2+\sigma^2\sum d_i^2$$

*Every change only adds something.* That is why one takes least squares. No bell was needed for this, only independent noise with the same σ everywhere. This is the theorem of Gauss and Markov. (A recipe that is not a weighted sum can still be better, if there are giants in the noise.)

**The error of the line at x.** The line is ȳ + b(x − x̄). The two parts, ȳ and b, are not correlated, since Σwᵢ · 1/n = 0. So their variances add up:

$$\frac{\sigma^2}{n}+(x-\bar x)^2\,\frac{\sigma^2}{S_{xx}}$$

**Why R² = r².** Write the distances y − ȳ as one arrow in n dimensions, and x − x̄ as another. The best line is the shadow of the first arrow on the second. The rest stands at a right angle to it. So

$$\underbrace{\sum(y-\bar y)^2}_{\text{total}}=\underbrace{\sum(\hat y-\bar y)^2}_{\text{explained}}+\underbrace{\sum(y-\hat y)^2}_{\text{rest}}$$

where ŷ is the value on the line. The explained share is the square of the shadow divided by the square of the arrow. That is cos² of the angle between them, and this cosine is the correlation.

{% include figure.html name="rg-triangle" caption="Total, explained and rest form a right-angled triangle. The cosine of the angle at the origin is r. So R² is its square." %}

The same picture explains n − 2. The rests stand at a right angle to the arrow of ones and to the arrow of the x. So the arrow of the rests lives in a space with n − 2 directions, and in each of them it has the variance σ².

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** The line goes through the point of the means. Its slope is a weighted sum of the y, with the distances of the x as weights. Its error is the scatter around the line divided by the root of $$S_{xx}$$: *little noise, many points, a wide range of x*. For a new case add the noise once more. R² is the cosine squared. And before you use any of these numbers, *draw the points, and draw the rests.*
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: Warm water from the deep

**Asked.** A village wants to heat with warm water from the ground. It has a hole drilled and the temperature measured at a depth of 1, 2, 3, 4 and 5 hundred metres:

$$\begin{aligned} &13.1,\quad 16.0,\quad 19.4, \\[2pt] &22.1,\quad 25.4 \end{aligned}$$

By how much does it get warmer with every hundred metres? How warm will it be at 800 m? And how deep must one drill for 60 °C?

**Plan.** Fit a line to temperature against depth, with x in hundreds of metres. Then find the error of the slope. For 800 m we need the error of a new measurement, and this depth lies outside the measured range. For the last question use the line backwards.

**Work.** x̄ = 3 and $$S_{xx}$$ = 4 + 1 + 0 + 1 + 4 = 10. The mean of the temperatures is 19.2.

$$S_{xy}$$ = −2 · 13.1 − 16.0 + 22.1 + 2 · 25.4 = 30.7. So b = 3.07 and a = 19.2 − 9.21 = 9.99.

The rests are 0.04, −0.13, 0.20, −0.17 and 0.06. Their squares add up to 0.091.

$$\begin{aligned} s &= \sqrt{\frac{0.091}3} = 0.174 \\[4pt] \text{SE}(b) &= \frac{0.174}{\sqrt{10}} = 0.055 \end{aligned}$$

With the factor 3.18 this makes 0.17. So it gets warmer by 3.1 ± 0.2 degrees with every hundred metres.

*At 800 m:* 9.99 + 3.07 · 8 = 34.55. The distance from the middle is 5. The error of a new measurement is 0.174 · √(1 + 0.2 + 25/10) = 0.335, times 3.18 is 1.1. So 34.6 ± 1.1 °C.

*Backwards:* 60 = 9.99 + 3.07x gives x = 16.3, so 1,630 m. There the band is wide. The distance from the middle is 13.3, and the error is 0.174 · √(1 + 0.2 + 13.3²/10) = 0.76 degrees, times 3.18 is 2.4 degrees. That is 80 m of depth.

**Close.** Before one trusts the line: the rests jump between plus and minus and show no bend. And there is a reason why the line goes on: heat flows upwards through the rock, equally much at every depth, and in the same rock that needs the same slope everywhere. *Extrapolation needs a reason that does not come from the data.* The ± 80 m contain only the error of the thermometer. They do not contain that another kind of rock may begin at 900 m. So a careful village asks a geologist before it pays for 1,630 m.

### Example 2: Your move. What is a used car worth?

Cars of one type cost, at an age of 1, 2, 3, 4 and 5 years, on the average 16.0, 12.9, 10.0, 8.3 and 6.5 thousand.

- (a) Fit a line. What does it say about a car of eight years?
- (b) Find the rests and R². What do you see?
- (c) Fit a line to ln(price). (The logarithms are 2.773, 2.557, 2.303, 2.116 and 1.872.)
- (d) What does the slope of (c) mean? What is a car of eight years worth now?

<details class="check" markdown="1">
<summary>Part (a): the straight line</summary>

x̄ = 3, $$S_{xx}$$ = 10, ȳ = 10.74. $$S_{xy}$$ = −32 − 12.9 + 8.3 + 13 = −23.6. So b = −2.36 and a = 17.82. At eight years: 17.82 − 18.88 = −1.06. *One would have to pay the buyer.*

</details>

<details class="check" markdown="1">
<summary>Part (b): the rests</summary>

0.54, −0.20, −0.74, −0.08 and 0.48. Plus, minus, minus, minus, plus: a bend. The squares add up to 1.116, the total is 56.8. So R² = 0.98. *The number looks splendid, and the line is wrong all the same.*

</details>

<details class="check" markdown="1">
<summary>Part (c): the logarithms</summary>

The mean is 11.621/5 = 2.324. $$S_{xy}$$ = −2 · 2.773 − 2.557 + 2.116 + 2 · 1.872 = −2.243. So b = −0.224 and a = 2.324 + 0.673 = 2.997. The rests are now below 0.03, and they show no shape.

</details>

<details class="check" markdown="1">
<summary>Part (d): what it means</summary>

A constant step in the logarithm is a constant factor: $$e^{-0.224}$$ = 0.80. *Each year a car loses a fifth of what it is still worth.* At eight years ln(price) = 2.997 − 1.794 = 1.203, so 3.3 thousand.

</details>

### Example 3: Off the usual path. Ten speed cameras

**Asked.** A city has 200 dangerous crossings. In one year they had 4.0 accidents each on the average, with a variance of 8. The city puts cameras at the ten crossings with the most accidents, which had 11 on the average. In the next year these ten have 7.5. How well do the cameras work?

**The wrong turn.** "From 11 to 7.5, that is a third less. The cameras prevent one accident in three."

**What went wrong.** The ten were chosen *because* they had a bad year. A crossing can get a high number in two ways: it is dangerous, or it had bad luck. In a list of the worst, both are collected. The danger stays. *The bad luck does not come a second time.*

**How to notice.** Ask how the cases came into the group. If they were chosen for a high or a low value, and then the *same* quantity is measured again, they will move towards the mean by themselves. This is called **regression to the mean**.

**The right way.** How much luck is in the numbers? Accidents are rare events, so the count at one crossing is Poisson, with a variance equal to its own mean. On the average that is 4. The whole variance is 8. So the other half, 8 − 4 = 4, is real difference between crossings. By [lesson 14.5](/math/probability-and-statistics/variance-and-covariance/) the correlation between two years is then

$$r=\frac{\text{real}}{\text{total}}=\frac48=0.5$$

The scatter is the same in both years, so the slope of the line from one year to the next is also 0.5. A group that is 7 above the mean is expected to be 3.5 above it in the next year:

$$4.0+0.5\cdot(11.0-4.0)=7.5$$

{% include figure.html name="rg-cross" caption="Two hundred crossings in two years without any camera. The ten worst of the first year are marked: 11.0 on the average, and 7.5 one year later. Nine of the ten lie below the line of no change." %}

**Close.** *That is exactly what happened. The numbers show no effect of the cameras.* Perhaps they help all the same. To find out, take the forty worst, and let a lot decide which twenty get a camera. Then both groups fall back by the same amount, and what is left over is the camera. The same trap waits wherever somebody acts when things are at their worst: the medicine that is taken on the worst day, the new coach after five lost matches, the sharp word after a bad performance. *Things get better, and whoever did something believes it was that.*

## What people get wrong

**Comparing two means when something else has changed too.** *How to notice:* ask what was different besides the thing you are interested in. If it is a number, such as the temperature, compare two lines at the same x.

**Believing in a line because R² is high.** *How to notice:* there is a number, but no picture of the rests.

**Going on with the line where nobody has measured.** *How to notice:* the x that you ask for lies outside the smallest and the largest x of the data. Then ask for a reason that does not come from the data.

**Giving the narrow band to a single case.** *How to notice:* the question is about one house, one patient, one day, and the ± gets smaller and smaller as more data come in.

**Saying "if x rises by one, y will rise by b".** The slope says that cases with an x larger by one *have* a y larger by b. *How to notice:* nobody has changed x. It was only looked at.

**Taking the way back to the mean for a success.** *How to notice:* the cases were chosen because they were extreme, and nobody was left without treatment.

**Turning the line around.** The line of y on x answers "which y for this x?". For the other question you need the other line, if the x came as they liked, as with people or trees. (In Example 1 it was right to turn the line around. Somebody had *chosen* the depths, they were exact, and all the noise was in the temperature.) *How to notice:* you solve for x, and nobody has chosen the x.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** A bar of soap is weighed at the end of each week: 91, 84, 74 and 67 g after 1, 2, 3 and 4 weeks.

- (a) Find the line.
- (b) Find the rests, s and the error of the slope.
- (c) How heavy was the new bar, according to the line?
- (d) When will it be used up, according to the line? Why should you not trust this?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) x̄ = 2.5, ȳ = 79, $$S_{xx}$$ = 2.25 + 0.25 + 0.25 + 2.25 = 5. $$S_{xy}$$ = −1.5 · 91 − 0.5 · 84 + 0.5 · 74 + 1.5 · 67 = −41. So b = −8.2 and a = 79 + 20.5 = 99.5.

(b) The line gives 91.3, 83.1, 74.9 and 66.7. The rests are −0.3, 0.9, −0.9 and 0.3. Squares: 1.8. So s = √(1.8/2) = 0.95 and SE = 0.95/√5 = 0.42.

(c) 99.5 g. Zero lies only one week before the first point, so this is believable. Most bars are sold with 100 g.

(d) 99.5/8.2 = 12.1 weeks. That is three times as far as the data reach. And there is a reason against the line: a small piece of soap has less surface, so it gives away less with each wash. At the end it breaks, or somebody throws it away.

**Check.** The rests add up to 0, and so do the products of rest and x: −0.3 + 1.8 − 2.7 + 1.2 = 0. Both must be so.

**Answer:** (a) 99.5 − 8.2x. (b) s = 0.95, SE = 0.42. (c) 99.5 g. (d) After 12.1 weeks, but the line will not hold so long.

</details>

**2.** True or false? Give a reason or an example.

- (a) R² = 0.9 says that nine out of ten points lie on the line.
- (b) If R² = 0, then y has nothing to do with x.
- (c) If y is given in grams and not in kilograms, b changes, and R² does not.
- (d) With only two points, at different x and of different height, R² is always 1.
- (e) The rests of a least-squares line with a free a add up to 0.
- (f) With twice as many points R² becomes about twice as large.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) False. Perhaps not a single point lies on it. R² speaks about squares of distances.

(b) False. Take the points (−1, 1), (0, 0), (1, 1). The best line is flat, R² = 0, and yet y = x². Only a *straight* connection is missing.

(c) True. b gets the factor 1,000. In R² the factor 1,000² stands on top and below.

(d) True. A line goes through both, so nothing is left over. But n − 2 = 0: about the error one learns nothing.

(e) True. Otherwise one could move the line up or down and get smaller squares.

(f) False. With more points R² becomes *better known*, not larger. It settles at the value that belongs to the thing itself.

**Check.** For (b): x̄ = 0 and $$S_{xy}$$ = −1 · 1 + 0 + 1 · 1 = 0.

**Answer:** (a) false, (b) false, (c) true, (d) true, (e) true, (f) false.

</details>

**3.** A computer has fitted a line to 60 adults, y = blood pressure (upper value, in mmHg), x = age in years. It prints:

| | value | SE |
| --- | --- | --- |
| constant | 98 | 7.3 |
| age | 0.70 | 0.14 |

It also prints s = 15, R² = 0.30.

- (a) What does 0.70 mean? Give its interval. (The factor for 58 degrees of freedom is 2.00.)
- (b) What does 98 mean?
- (c) "R² is only 0.30, so the line is useless." What do you say?
- (d) Give the value for a person of 50, with a rough ±. The middle of the ages is not far from 50.
- (e) "So my pressure will rise by 7 in the next ten years." Does this follow?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) People who are a year older have, on the average, a pressure higher by 0.70. The interval is 0.70 ± 0.28, so from 0.42 to 0.98.

(b) It would be the pressure at the age of 0. No baby was measured. The number only holds the line at the right height.

(c) The slope is 0.70/0.14 = 5 standard errors away from 0. The connection is as good as certain, and over 40 years it makes 28 mmHg. But one cannot tell the pressure of a *single* person from the age, since 70 per cent of the variance has other causes. *Both are true.*

(d) 98 + 35 = 133. The error of a single value is a little more than s = 15. So 133 ± 30.

(e) No. Nobody has been followed for ten years. Other people were compared. Those who are 70 today have lived in another way, and some with a very high pressure are no longer alive and could not be measured.

**Check.** t and R² hang together (problem 11): t²/(t² + n − 2) = 25/83 = 0.30. The table fits together.

**Answer:** (a) 0.70 ± 0.28 mmHg a year. (b) Nothing by itself. (c) The slope is sure, a guess for one person is not. (d) 133 ± 30. (e) No.

</details>

**4.** You may take six measurements at places x between 0 and 10. You want to know the slope.

- (a) Find $$S_{xx}$$ for 0, 2, 4, 6, 8, 10.
- (b) Find it for three measurements at 0 and three at 10. By which factor is the error of the slope smaller?
- (c) What do you lose with plan (b)?
- (d) What about two at 0, two at 5 and two at 10?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 25 + 9 + 1 + 1 + 9 + 25 = 70.

(b) 6 · 25 = 150. The error has the factor √(70/150) = 0.68. To reach the same with plan (a), you would need about twice as many measurements.

(c) You cannot see a bend. Two places always allow a line, whatever lies between.

(d) 4 · 25 = 100, factor √(70/100) = 0.84. And the two in the middle show a bend, if there is one. If you are not certain of the line, this is a good plan.

**Check.** Can one do better than 150? The sum of squares is smallest when it is taken from the mean. Taken from 5, no term is larger than 25. So $$S_{xx}$$ is at most 150.

**Answer:** (a) 70. (b) 150, factor 0.68. (c) Any sign of a bend. (d) 100, factor 0.84.

</details>

**5.** In a wood the trunks have a mean diameter of 30 cm with σ = 5 cm. The trees have a mean height of 20 m with σ = 4 m. The correlation is 0.8.

- (a) Find the line for the height from the diameter. How high is a tree of 40 cm?
- (b) Find the line for the diameter from the height. How thick is a tree with the height from (a)?
- (c) Why do you not get 40 cm back?
- (d) Multiply the two slopes. What comes out?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From $$S_{xy}/S_{xx}$$ one gets that the slope is r times the scatter of y, divided by the scatter of x: b = 0.8 · 4/5 = 0.64 m for each cm. At 40 cm: 20 + 6.4 = 26.4 m.

(b) b = 0.8 · 5/4 = 1.0 cm for each metre. At 26.4 m: 30 + 6.4 = 36.4 cm.

(c) Trees of 40 cm are extreme in the diameter. In the height they are less so, on the average. Among all trees of 26.4 m there are many that are thinner than 40 cm, since there are so many more trees near the middle.

(d) 0.64 · 1.0 = 0.64 = 0.8². It is always R².

**Check.** Count in σ. The tree of 40 cm is 2σ above the mean. Its height is 0.8 · 2 = 1.6σ above it: 20 + 1.6 · 4 = 26.4. The way back gives 0.8 · 1.6 = 1.28σ: 30 + 6.4 = 36.4.

**Answer:** (a) 20 + 0.64 · (d − 30), 26.4 m. (b) 30 + 1.0 · (h − 20), 36.4 cm. (c) Each line goes back towards the mean of what it predicts. (d) R² = 0.64.

</details>

### In the wild

**6.** In 1973 the statistician Francis Anscombe published four small tables. Each has eleven points. In all four the means are 9 and 7.5, the line is 3.0 + 0.5x, and R² = 0.67. Here they are.

{% include figure.html name="rg-four" caption="Four sets of eleven points with the same line, the same R² and the same standard errors." %}

- (a) In which picture may you use the line, with its standard error?
- (b) What would you do in the other three?
- (c) In the third one the lonely point is (13, 12.74). How large is its rest? Without it the line is 4.0 + 0.345x. What does that show?
- (d) What is the slope in the fourth one, if you leave out the point on the right?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The numbers are the same, so no number can help. *Look at the picture first.*

(a) In the first. The points scatter around the line without any shape.

(b) Second: this is a curve. Add a column with x². Third: find out what happened with the lonely point. If it is a mistake, repair it or leave it out, and say so. Fourth: the whole slope hangs on one point. More measurements are needed at other places.

(c) The line gives 3.0 + 6.5 = 9.5, so the rest is 3.24. The other ten points lie almost exactly on 4.0 + 0.345x. *One single point has lifted the slope from 0.345 to 0.5.* Least squares hates one large rest more than ten small ones.

(d) There is none. All others have the same x. So $$S_{xx}$$ = 0, and one would have to divide by 0.

**Check.** For (c): at x = 13 the line of the ten gives 4.0 + 4.485 = 8.5. The lonely point lies 4.2 above it. Measured from the common line it is only 3.2. *A strong point hides itself, since it pulls the line towards it.*

**Answer:** (a) The first. (b) Bend the model; look into the point; measure at more places. (c) 3.24; one point makes a third of the slope. (d) It does not exist.

</details>

**7.** Six children of a school have done a reading test.

| age | 6 | 6 | 8 | 8 | 10 | 10 |
| --- | --- | --- | --- | --- | --- | --- |
| shoe | 29 | 31 | 32 | 34 | 35 | 37 |
| points | 41 | 39 | 61 | 59 | 81 | 79 |

- (a) Find the slope of points against shoe size.
- (b) Find it among the children of 6 only, of 8 only and of 10 only.
- (c) Check that points = 1 − shoe + 11.5 · age fits all six.
- (d) For which question is the slope of (a) right, and for which the −1?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** Something stands behind both numbers: the age. Older children have larger feet, and they read better.

(a) The means are 33 and 60. $$S_{xx}$$ = 16 + 4 + 1 + 1 + 4 + 16 = 42. $$S_{xy}$$ = 76 + 42 − 1 − 1 + 42 + 76 = 234. So b = 234/42 = 5.6.

(b) Each time −2 points for two sizes, so −1.

(c) For example 1 − 29 + 69 = 41 and 1 − 37 + 115 = 79. The other four fit too.

(d) Somebody finds a shoe of size 36 and has to guess how well its owner reads. Then 5.6 is right, for a large shoe says something about the age. If you want to know what happens when a child gets larger shoes, 5.6 is nonsense. Among children of the same age the size says as good as nothing. (The −1 comes from only two children in each group. Do not believe in it either.)

**Check.** Going from 6 to 10 years the size rises by 6 and the points by 40. That is 6.7 for each size, and inside the groups it is −1. The 5.6 lies between them.

**Answer:** (a) 5.6. (b) −1 each time. (c) Yes. (d) 5.6 for guessing from a found shoe, the other for comparing children of the same age.

</details>

**8.** Flight instructors once told the psychologist Daniel Kahneman that shouting works and praise does harm. They had seen it many times: after praise for a very good landing the next one was worse, and after shouting at a very bad one the next one was better. Suppose that landings get marks with the mean 50 and σ = 10, and that two landings of the same pupil have the correlation 0.4.

- (a) A landing had 70. What do you expect for the next one, if nobody says a word? And after a 30?
- (b) Now suppose the truth is the opposite: praise adds 2 marks, and shouting takes away 2. What do the instructors see?
- (c) How could they find out what works?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The landings are chosen because they were extreme. Then the same thing is measured again.

(a) 50 + 0.4 · 20 = 58, and 50 − 0.4 · 20 = 42. So 12 marks down after a very good landing and 12 up after a very bad one, without any word.

(b) After praise 60, so 10 marks *less* than before. After shouting 40, so 10 marks *more*. They see the opposite of the truth, every day, with their own eyes.

(c) Let a lot decide, after each extreme landing, whether something is said. Compare the next landing *with word* against the next one *without word*, never against the landing before.

**Check.** With correlation 1 there would be no way back: 50 + 20 = 70. With correlation 0 the way back would be complete: 50. We are in between.

**Answer:** (a) 58 and 42. (b) 60 and 40: praise seems to harm and shouting to help. (c) By lot, against landings without a word.

</details>

**9.** The rain in a valley differs from storm to storm, with a variance of 9 (in mm²). Six tenths of it reach the river. But the rain is measured with a single gauge. What it shows differs from the mean of the valley, with a variance of 3, sometimes too much and sometimes too little.

- (a) What slope do you find for river against gauge, if you have very many storms?
- (b) What does somebody conclude who does not think of the gauge?
- (c) What do you find with the mean of two gauges at different places?
- (d) You want to warn of floods, and you have only this one gauge. Which slope should you use?
- (e) What would change if the *river* were measured with an error?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** The noise is in x. Least squares believes that x is exact.

(a) Write W for the true rain and X = W + error. The slope is Cov(X, Y)/Var(X). The covariance is not changed by the error: 0.6 · 9 = 5.4. But the variance has grown from 9 to 12. So 5.4/12 = 0.45.

(b) That only 45 per cent reach the river, and that more than half of the rain disappears in the ground. *Noise in x that knows nothing of the true value makes every slope flatter.* The factor is 9/12, the share of the true scatter.

(c) The error of the mean has the variance 1.5. So 5.4/10.5 = 0.51. It is better, and still too flat.

(d) 0.45. If the gauge shows very much, part of it is probably an error of the gauge. The flat line takes that into account. *For a forecast from X the slope of X is right. For the law of nature it is wrong.*

(e) The slope would stay right on the average. Only its error would be larger.

**Check.** If one knows the two variances one can repair it: 0.45 · 12/9 = 0.6, and 0.514 · 10.5/9 = 0.6.

**Answer:** (a) 0.45. (b) That too little water arrives. (c) 0.51. (d) 0.45. (e) No wrong slope, only more scatter.

</details>

**10.** A bakery brings cakes to its customers by bicycle. From 30 trips it has found: time = 8 + 2.0 · km, in minutes, with s = 5. The mean distance was 6 km, and $$S_{xx}$$ = 400.

- (a) A customer lives at 10 km. How long will it take, and what is the error of the *mean* for 10 km?
- (b) What is the error for *one* trip?
- (c) The bakery wants to promise a time that it keeps in 95 of 100 cases. (With 28 degrees of freedom only one trip in twenty lies more than 1.70 errors above the line.) What should it say?
- (d) Somebody draws the rests. Up to 5 km they are mostly smaller than 3 minutes, beyond 8 km up to 12. What does this change?

<details class="check" markdown="1">
<summary>Solution</summary>

**Recognise it.** A promise to one customer is a question for the wide band, and only its upper side counts.

(a) 8 + 20 = 28 minutes. The error of the mean is 5 · √(1/30 + 16/400) = 5 · √0.0733 = 1.35.

(b) 5 · √1.0733 = 5.18.

(c) 28 + 1.70 · 5.18 = 36.8. So "37 minutes", or better "40 minutes".

(d) The noise grows with the distance. s = 5 is a mixture: too large for the near ones, too small for the far ones. For 10 km the promise of 37 minutes will be broken much more often than in one case of twenty. Take the scatter from the far trips alone, or let σ grow with the distance and give the far trips less weight, as in problem 13. (The logarithm of the time would cure the fan too. But it would bend the line 8 + 2 · km.)

**Check.** 1.35² + 5² = 1.83 + 25 = 26.8 = 5.18². The two errors add up as squares, and the noise of the single trip has nearly the whole share.

**Answer:** (a) 28 minutes, 1.35. (b) 5.18. (c) 37 minutes. (d) Far customers need more room than that.

</details>

### Stretch

**11.** How large must a correlation be?

- (a) Show that t = b/SE(b) and R² hang together by t² = (n − 2) · R²/(1 − R²).
- (b) With 10 points the limit for t is 2.31. From which $$\lvert r\rvert$$ on is a correlation significant?
- (c) And with 1,000 points, where the limit is 1.96?
- (d) Somebody has 10 patients and 100 blood values. None of them has anything to do with the disease. How many have a correlation beyond the limit of (b)?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) t² = $$b^2S_{xx}/s^2$$. On top stands what the line explains, for each point of the line has the distance b(x − x̄) from ȳ. This is R² · total. And s² = (1 − R²) · total/(n − 2). Divide.

(b) Solve for R²: R² = t²/(t² + n − 2) = 5.34/13.34 = 0.40. So $$\lvert r\rvert$$ = 0.63. *With ten points even a correlation of 0.6 may be nothing.*

(c) 3.84/(3.84 + 998) = 0.0038, so $$\lvert r\rvert$$ = 0.062. *With a thousand points a connection is significant that explains less than half a per cent.*

(d) About five of a hundred. They will all have $$\lvert r\rvert$$ above 0.63, and in a report they look splendid.

**Check.** For the opening: R² = 0.984, n = 5. t² = 3 · 0.984/0.016 = 184.5, t = 13.6. And 0.9/0.067 = 13.4. The small difference comes from rounding.

**Answer:** (a) As shown. (b) 0.63. (c) 0.062. (d) About 5.

</details>

**12.** R² with many columns. You fit y with a constant and k further columns. The columns are pure noise: they have nothing to do with y.

- (a) Use the arrow picture to show that R² is k/(n − 1) on the average.
- (b) How large is that for n = 21 and k = 5? What happens for k = 20?
- (c) To repair this one divides both sums of squares by their degrees of freedom: 1 − (rest/(n − k − 1))/(total/(n − 1)). A paper with n = 21 and k = 5 reports R² = 0.40. What is left?
- (d) What is a better way to find out whether the columns help?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) After taking away the mean the arrow of y lives in a space with n − 1 directions. With pure noise no direction is better than another, so on the average each holds the same share of the squared length, 1/(n − 1). The k columns span k of these directions, and the shadow collects what lies in them: k/(n − 1).

(b) 5/20 = 0.25. For k = 20 the columns span everything. The line goes through every point, and R² = 1, *with pure noise*.

(c) 1 − 0.60 · 20/15 = 0.20. (This is called the *adjusted* R². It can even be negative.)

(d) Fit with one part of the data and try the fit on the other part, which it has never seen. Noise that was learned does not help there.

**Check.** Put the average of (a) into (c): 1 − (1 − k/(n − 1)) · (n − 1)/(n − 1 − k) = 1 − 1 = 0. So useless columns get an adjusted R² of about 0, as they should.

**Answer:** (a) k of n − 1 directions. (b) 0.25; R² = 1. (c) 0.20. (d) Try it on data that were held back.

</details>

**13.** A line through the origin. A machine counts coins: 10, 50 and 200 coins take 1.0, 3.5 and 12.6 seconds. You believe that y = βx + noise. There are three natural recipes for β.

- (a) Minimise Σ(y − βx)². Which formula comes out, and which value?
- (b) Suppose the variance of the noise grows like x. Then the squares get the weights 1/x (compare lesson 13.8). Show that β = Σy/Σx.
- (c) Suppose the σ of the noise grows like x. Show that β is the mean of the three ratios y/x.
- (d) The three results are quite different. What does this tell you?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The derivative is −2Σx(y − βx) = 0, so β = Σxy/Σx² = (10 + 175 + 2,520)/(100 + 2,500 + 40,000) = 2,705/42,600 = 0.0635.

(b) With the weights 1/x: Σ(y − βx) = 0, so β = Σy/Σx = 17.1/260 = 0.0658. It is the total time divided by all coins.

(c) With the weights 1/x²: Σ(y − βx)/x = 0, so Σy/x = nβ. The ratios are 0.100, 0.070 and 0.063, the mean is 0.0777.

(d) If the model were right, all three would be right on the average, and here they would lie close together. But the ratios fall: 0.100, 0.070, 0.063. *Small jobs take too long.* The machine needs a moment to start. With a free constant the line is 0.42 + 0.061x, and it hits all three within 0.04 seconds. The line through the origin was a belief, and the belief was wrong.

**Check.** 0.42 + 0.61 = 1.03, 0.42 + 3.05 = 3.47, 0.42 + 12.2 = 12.62. Measured were 1.0, 3.5 and 12.6.

**Answer:** (a) Σxy/Σx² = 0.0635. (b) 0.0658. (c) 0.0777. (d) The line does not go through the origin: 0.42 seconds are needed to start.

</details>

## In a paper

Francis Galton, "Regression towards mediocrity in hereditary stature", Journal of the Anthropological Institute 15 (1886), pages 246 to 263. Here the subject got its name. Galton had the heights of 928 grown children and of their parents, collected in 205 families. All heights of women were multiplied by 1.08, so that they can be compared with those of men. The mean of father and mother is called the *mid-parent*. The unit is the inch, 2.54 cm. The mean of the population is given as 68¼ inches.

Galton states the law like this: "the height-deviate of the offspring is, on the average, two-thirds of the height-deviate of its mid-parentage". Tall parents have tall children, but less tall ones. "Mediocrity" means the middle, and "regression" is the way back to it.

**Count along.** Here is one row and one column of the great table. The row holds the 43 children whose mid-parent has 71.5 inches:

| height | 65.2 | 66.2 | 67.2 | 68.2 | 69.2 |
| --- | --- | --- | --- | --- | --- |
| children | 1 | 3 | 4 | 3 | 5 |

| height | 70.2 | 71.2 | 72.2 | 73.2 | 74.2 |
| --- | --- | --- | --- | --- | --- |
| children | 10 | 4 | 9 | 2 | 2 |

And the column holds the mid-parents of the 64 children who have 71.2 inches:

| height | 65.5 | 67.5 | 68.5 | 69.5 |
| --- | --- | --- | --- | --- |
| children | 2 | 11 | 18 | 20 |

| height | 70.5 | 71.5 | 72.5 |
| --- | --- | --- | --- |
| children | 7 | 4 | 2 |

(The last class of the row is called "Above" in the paper. We put 74.2 for it.)

**Work it.**

- (a) Find the mean of the row. How far are the parents above 68.25, and how far the children?
- (b) Find the mean of the column. Which part of the distance from the middle do the *parents* of these children have?
- (c) If a child has two thirds of the deviation of the parents, one might think that the parents have three halves of the deviation of the child. What does the column say? From the whole table Galton finds 1/3. What is the correlation, if the two slopes are 2/3 and 1/3?
- (d) Galton says that half of the population lies within 1.7 inches of the mean, and half of the children of *equal* mid-parents within 1.5 inches of theirs. The deviations of the mid-parents are smaller than those of single people by the factor 1/√2, since they are means of two. Show that these numbers fit together, as in Step 3.
- (e) If everybody goes back towards the middle, will all people be equally tall in the end?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Count from 70.2: −5 − 12 − 12 − 6 − 5 + 0 + 4 + 18 + 6 + 8 = −4. So the mean is 70.2 − 4/43 = 70.11. The parents are 3.25 above the middle, the children 1.86. That is 0.57 of it. One row alone is rough. All rows together give two thirds.

(b) Count from 69.5: −8 − 22 − 18 + 0 + 7 + 8 + 6 = −27. The mean is 69.5 − 27/64 = 69.08. These children are 2.95 above the middle and their mid-parents only 0.83. That is 0.28 of it.

(c) The column says that the parents of tall children are *less* tall than the children, not taller. There are two lines, one for each question. The product of their slopes is R² = 2/9 = 0.22, so r = 0.47.

(d) These numbers are not σ. They say how far one must go from the middle to have half of the people. But in every bell that is 0.67σ, so they add up as squares, just like the σ. Explained: the deviations of the mid-parents are 1.7/√2 = 1.20, and two thirds of it are 0.80. Rest: 1.5. As squares 0.64 + 2.25 = 2.89, and 1.7² = 2.89. *It fits exactly.* The share that is explained is 0.64/2.89 = 0.22, the same R² as in (c).

(e) No. (d) shows it: the children are scattered exactly as widely as their parents' generation, 1.7. The families go to the middle, but the noise of 1.5 throws other children out again. *The names at the ends change. The ends stay.*

</details>

{% include figure.html name="rg-galton" caption="Galton's table as a picture. The larger a circle, the more children. The full line gives the mean child for each height of the parents, the dashed one the mean parents for each height of the child. Neither is the long axis of the cloud." %}

**What came out.** From the whole table you get today a slope of 0.65 from parents to children and of 0.33 from children to parents, with r = 0.46. Galton saw that lines through equal numbers of the table are ellipses with one common middle, and asked a mathematician in Cambridge, J. Hamilton Dickson, what would have to come out if everything were bells. The answer agreed so well that Galton wrote: "I never felt such a glow of loyalty and respect towards the sovereignty and magnificent sway of mathematical analysis". You know this result. It is the bell in two dimensions of [lesson 14.8](/math/probability-and-statistics/the-normal-distribution-in-one-and-many-dimensions/), and its slices.

One caution about the error. With n = 928 the slope of 0.65 has a standard error of 0.04. But these are only 205 families, and brothers and sisters are not independent. The true error is larger.

**Read closely.** Three things.

*The wrong reason.* Why do the children go back? Galton explains that a child inherits also from distant ancestors, who are average, and so the parents' share is diluted: it is like "pouring a uniform proportion of pure water into a vessel of wine". It sounds convincing. But look at (b): the way back also goes from the children *to the parents*. No child dilutes its parents. The way back appears between any two quantities with a correlation below 1, whatever the cause, if each is counted in its own σ. (Then both slopes are r, here 0.46 in both directions.) The true reason stands on the next page of the same paper: average people are so many "that it is more frequently the case that an exceptional man is the somewhat exceptional son of rather mediocre parents, than the average son of very exceptional parents". That is the base rate of [lesson 14.2](/math/probability-and-statistics/conditional-probability-and-bayes-rule/).

*A sum.* Galton wants to show that people do not choose each other by height. Of the 205 couples, 12 consist of a short man and a tall woman, 14 of a tall man and a short woman. In the paper stands "12 + 14 = 32 cases", against 27 couples who are both short or both tall. But 12 + 14 is 26. By pure chance one expects 26 couples of each kind. *So the right sum supports the claim better than the wrong one.* Mistakes are not always in favour of the author.

*Numbers that cannot be.* The top row of the table has 5 mid-parents and 4 children. But every couple on the list has at least one child. The bottom row has one couple with 14 children. And the text speaks of 930 children, the table of 928. Something has slipped in the rows at the ends, and nobody can repair it from the table. If you calculate with old data, first add up the rows and ask whether they are possible.

And one thing beyond the numbers. Galton wanted to use such results to breed "better" people, and gave this idea the name eugenics. It did terrible harm later. The mathematics of the table does not support it: it says nothing about who is worth more, and it shows that the ends of a distribution are filled again and again from the middle.

**Four things for a reader.** First, how did the cases get into the table? Second, is there a picture of the points and of the rests? Third, is the ± one for the line or for a single case? Fourth, does the text say "is connected with", and the title "causes"?

## In code

Optional. Nothing later depends on it.

The program holds the whole table of 1886 and calculates both lines. Each number of the table counts how many children have this x and this y.

```python
"""Both regression lines from Galton's table of 1886."""
import math

# One line for each class of mid-parents, from 73.5 down to 63.5 inches.
# One column for each class of children, from 61.2 up to 74.2 inches.
TABLE = """
0 0 0 0 0 0 0 0 0 0 0 1 3 0
0 0 0 0 0 0 0 1 2 1 2 7 2 4
0 0 0 0 1 3 4 3 5 10 4 9 2 2
1 0 1 0 1 1 3 12 18 14 7 4 3 3
0 0 1 16 4 17 27 20 33 25 20 11 4 5
1 0 7 11 16 25 31 34 48 21 18 4 3 0
0 3 5 14 15 36 38 28 38 19 11 4 0 0
0 3 3 5 2 17 17 14 13 4 0 0 0 0
1 0 9 5 7 11 11 7 7 5 2 1 0 0
1 1 4 4 1 5 5 0 2 0 0 0 0 0
1 0 2 4 1 2 2 1 1 0 0 0 0 0
"""


def read(text):
    """The table as a list of (mid-parent, child, how many)."""
    rows = [[int(k) for k in row.split()] for row in text.split("\n") if row]
    return [(73.5 - i, 61.2 + j, k)
            for i, row in enumerate(rows) for j, k in enumerate(row) if k]


def line(cells):
    """Least squares of y on x: means, slope, its error, R squared."""
    n = sum(k for _, _, k in cells)
    mx = sum(k * x for x, _, k in cells) / n
    my = sum(k * y for _, y, k in cells) / n
    sxx = sum(k * (x - mx) ** 2 for x, _, k in cells)
    syy = sum(k * (y - my) ** 2 for _, y, k in cells)
    sxy = sum(k * (x - mx) * (y - my) for x, y, k in cells)
    b = sxy / sxx
    r2 = sxy ** 2 / (sxx * syy)
    s = math.sqrt((1 - r2) * syy / (n - 2))
    return mx, my, b, s / math.sqrt(sxx), r2


if __name__ == "__main__":
    cells = read(TABLE)
    print("children:", sum(k for _, _, k in cells))
    mx, my, b, error, r2 = line(cells)
    print(f"means: mid-parents {mx:.2f}, children {my:.2f}")
    print(f"child from mid-parent: slope {b:.2f}, error {error:.2f}")
    back = line([(y, x, k) for x, y, k in cells])
    print(f"mid-parent from child: slope {back[2]:.2f}, error {back[3]:.2f}")
    print(f"R squared {r2:.2f}, product of the slopes {b * back[2]:.2f}")
    print()
    print("mid-parent   children   their mean   the line says")
    for x in sorted({x for x, _, _ in cells}, reverse=True):
        row = [(y, k) for u, y, k in cells if u == x]
        n = sum(k for _, k in row)
        mean = sum(y * k for y, k in row) / n
        print(f"{x:10.1f}{n:11d}{mean:13.2f}{my + b * (x - mx):16.2f}")
```

It prints:

```text
children: 928
means: mid-parents 68.30, children 68.09
child from mid-parent: slope 0.65, error 0.04
mid-parent from child: slope 0.33, error 0.02
R squared 0.21, product of the slopes 0.21

mid-parent   children   their mean   the line says
      73.5          4        72.95           71.45
      72.5         19        71.99           70.80
      71.5         43        70.11           70.16
      70.5         68        69.61           69.51
      69.5        183        68.72           68.87
      68.5        219        68.02           68.22
      67.5        211        67.59           67.58
      66.5         78        67.06           66.93
      65.5         66        66.70           66.28
      64.5         23        65.37           65.64
      63.5         14        65.27           64.99
```

The means of the rows rise by about two thirds of an inch for each inch of the parents. The first and the last row hold only few families.

**Your turn.** Check the answer to (e). Let populations with very different scatter have children by Galton's law: a child has 68.25 plus two thirds of the deviation of its mid-parent plus a noise with σ = 2.2. Couples form by chance, and each has two children. How does the scatter develop?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
import random


def scatter(people):
    mean = sum(people) / len(people)
    return math.sqrt(sum((x - mean) ** 2 for x in people) / len(people))


def children(people, rng):
    """Couples by chance, two children each, Galton's law."""
    rng.shuffle(people)
    young = []
    for one, other in zip(people[::2], people[1::2]):
        middle = 68.25 + 2 / 3 * ((one + other) / 2 - 68.25)
        young += [middle + rng.gauss(0, 2.2) for _ in range(2)]
    return young


rng = random.Random(1886)
start = [[rng.gauss(68.25, s) for _ in range(20_000)] for s in (0, 2.5, 8)]
print("generation   three populations, scatter in inches")
for generation in range(7):
    print(f"{generation:10d}", *(f"{scatter(p):8.2f}" for p in start))
    start = [children(p, rng) for p in start]
```

```text
generation   three populations, scatter in inches
         0     0.00     2.51     7.96
         1     2.20     2.52     4.35
         2     2.43     2.50     3.02
         3     2.48     2.49     2.62
         4     2.49     2.50     2.51
         5     2.50     2.50     2.50
         6     2.49     2.50     2.49
```

All three end at the same scatter. By hand: if the variance no longer changes, then V = (4/9) · V/2 + 2.2², so V = 4.84/(1 − 2/9) = 6.2 and σ = 2.5. *It is not the way back alone that rules, but the balance between the way back and the noise.* You will meet this balance again in the differential equations of Stage 15.

</details>
