---
title: "Tests for Convergence"
description: "A cleaning robot has lost its map and turns at random at every crossing. Will it ever come back to its charger? A computer cannot answer that, and a series can. You learn to decide whether an endless sum has a value by looking at its terms alone: by comparing it with a series you know, by asking what factor leads to the next term, by grouping terms into blocks that double, and by using the signs. You pay for a bridge for ever, build a lens without glass, find out why water in a tunnel fooled an engineer, and learn how a processor's mistake was found with a series about primes."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/series-and-approximation/infinite-series/
  - /math/limits-and-continuity/orders-of-growth/
  - /math/integral-calculus/sums-and-integrals/
next:
  - /math/series-and-approximation/power-series/
---

## The problem

A cleaning robot has lost its map. It stands on its charger, and at every crossing it now picks a direction at random. Each direction is equally likely. Will it ever get back to the charger?

Try it in three places.

- **A corridor.** Two directions, left and right.
- **A hall** with a square pattern of paths. Four directions.
- **The air above the hall.** Here it is not a robot but a drone with the same broken program. It has six directions, because it can also go up and down. All three spaces are endless.

You can let a computer do this a great many times and count. The table shows how many out of 100 have been back at least once.

| after so many steps | corridor | hall | air |
| --- | --- | --- | --- |
| 2 | 50.0 | 25.0 | 16.7 |
| 10 | 75.4 | 42.1 | 25.3 |
| 100 | 92.0 | 58.3 | 31.2 |
| 10,000 | 99.2 | 73.9 | 33.8 |
| 1,000,000 | 99.9 | 81.1 | 34.0 |

In the corridor it looks as if everyone comes back in the end. In the air it looks as if about 34 of 100 come back, and the others are lost for good. But what about the hall? 81 after a million steps, and still rising. Does this number creep up to 100? Or does it stop at 85, or at 93?

{% include figure.html name="tc-robots" caption="Left: one robot's way through the hall, 1,000 steps long. Right: how many of 100 have been back. Two of the three curves show where they are going. The one in the middle does not." %}

More computer time does not help. After a *million million* steps the number for the hall is about 90. Nobody could say from this whether the last ten will come home.

There is another way. Do not ask *whether* the robot comes back. Ask *how often*. Let f be the chance that it comes back at all. When it does, it stands on the charger again, and everything begins anew, with the same chance f for another return. So out of 100 robots 100 · f come back at least once, 100 · f² at least twice, and so on. A robot with three returns is counted in the first three of these groups, once for each return. So adding the groups counts every return. Divided by 100, the mean number of returns of one robot is

$$f + f^2 + f^3 + \dots$$

If f is less than 1, this is a geometric series with a finite sum. If f = 1, it is endless.

On the other hand you can count the returns by the clock. The chance of standing on the charger after 2 steps, plus the chance after 4 steps, plus the chance after 6 steps, and so on: that is the same mean number. For if the chance at some moment is 0.25, then about 25 of 100 robots stand on their chargers at that moment, and this is 25 returns. Add up over all moments, and again every return is counted once. (After an odd number of steps nobody is at home.) And these chances are known. In the corridor the robot is at home after 2n steps if n of them went left and n went right. Lesson 8.6 worked that out: the chance is about 1/√(πn).

The hall is easier than it looks. Turn your head by 45 degrees and watch the robot along the two *diagonals*. Every step, north, east, south or west, moves it by one half-diagonal along both of them, and the four directions are just the four ways to combine two coins. So the robot in the hall is two corridor robots at once. Both must be at home, and the chance is the square: 1/(πn). For the drone a similar but longer calculation gives about $$0.23/n^{1.5}$$.

So here is the question about the lost robots, in one line:

$$\begin{aligned} \text{corridor:}\quad & \tfrac{1}{\sqrt1} + \tfrac{1}{\sqrt2} + \tfrac{1}{\sqrt3} + \dots \\[4pt] \text{hall:}\quad & \tfrac11 + \tfrac12 + \tfrac13 + \dots \\[4pt] \text{air:}\quad & \tfrac{1}{1^{1.5}} + \tfrac{1}{2^{1.5}} + \tfrac{1}{3^{1.5}} + \dots \end{aligned}$$

*Which of these three have a sum?* If a sum is endless, then f = 1, and every robot comes home. If it is finite, some are lost.

Notice what has happened. We do not need the value of a sum. We only need to know whether there is one. And for that there are tests which look at the terms and never add anything up. This lesson is about them.

## Building the idea

### Step 1: Compare with something you know

In lesson 11.1 you saw that a series with positive terms has two fates. Its partial sums climb. Either there is a ceiling, and the series converges, or there is none.

Now take $$\tfrac{1}{2^n + n}$$. There is no formula for the partial sums. But each term is smaller than $$\tfrac{1}{2^n}$$, and those add up to 1. So the partial sums can never get above 1. There is a ceiling, and the series converges. You do not know its value. You know that it has one.

The other way round, take (2 + sin n)/n. It wobbles, but it is never smaller than 1/n. And 1 + ½ + ⅓ + … passes every number. A series that is always ahead of it does too.

This is the **comparison test**. It works in two directions, and in two others it says nothing:

| You have shown | and you know | so |
| --- | --- | --- |
| your terms are *smaller* | the other series converges | yours converges |
| your terms are *larger* | the other series diverges | yours diverges |
| your terms are *smaller* | the other series diverges | nothing |
| your terms are *larger* | the other series converges | nothing |

{% include figure.html name="tc-compare" caption="The two directions that prove something. Left: the known series has a ceiling, and yours stays below it. Right: the known series has no ceiling, and yours stays above it." %}

Being poorer than a billionaire does not make you poor. Being richer than a beggar does not make you rich. So before you compare, decide what you want to show. If you think that the series converges, look for something *larger* that converges. If you think that it diverges, look for something *smaller* that diverges.

Two remarks. It is enough if the comparison holds *from some place on*, because the beginning does not matter. And all terms must be positive or zero. For series with mixed signs there are Steps 6 and 7.

### Step 2: Two yardsticks

Whoever compares needs something to compare with. Two families are enough for most of your life.

**Powers with n in the exponent.** 1 + q + q² + … converges for q between −1 and 1, and for no other q (lesson 5.4).

**Powers of n.** $$\tfrac{1}{1^p} + \tfrac{1}{2^p} + \tfrac{1}{3^p} + \dots$$ is called a **p-series**. Our three robots are p = ½, 1 and 1.5. You know from the areas of lesson 10.13 where the border is: it converges for p > 1 and diverges for p ≤ 1.

But look at it once more, in a way that shows *why* the border is there. Cut the series into blocks that double in length:

- block 0: the term number 1
- block 1: numbers 2 and 3
- block 2: numbers 4 to 7
- block 3: numbers 8 to 15, and so on

From one block to the next there are **twice as many** terms. And each is about **2ᵖ times smaller**, because n has doubled. So each block is about

$$\frac{2}{2^p} = 2^{\,1-p}$$

times the block before. A p-series is a geometric series in disguise.

- p = ½: the factor is √2 = 1.41. The blocks *grow*. No sum.
- p = 1: the factor is 1. Every block brings about the same, 0.69 = ln 2. No sum.
- p = 1.5: the factor is 1/√2 = 0.71. The blocks shrink like a geometric series. There is a sum.

{% include figure.html name="tc-blocks" caption="The same three series, added up in blocks of 1, 2, 4, 8, … terms. In the corridor the blocks grow, in the hall they stay the same, in the air they shrink." %}

That settles the robots. *In the corridor and in the hall everybody comes home. In the air they do not.* The border runs exactly between a floor and a space, and the hall is right on it. That is why the computer was no help. For the hall each doubling of the time adds the same small amount to the mean number of returns, 0.22, for ever. This passes every number, but it takes its time.

And in the air the sum is finite. It is 0.516 (that much a computer can do for you, because here the tail is small). So f + f² + f³ + … = f/(1 − f) = 0.516, and f = 0.516/1.516 = 0.34. Out of 100 drones 34 come back, and 66 never do. George Pólya found in 1921 where the border runs. (The number 0.34 was worked out by others, almost twenty years later.) He had asked himself the question about the streets of a city.

{% include viz.html type="function-plot" family="doubling" caption="Terms of the form qⁿ divided by a power of n, added up in blocks that double. Set q = 1 and move the power across 1. Then leave the power at 0.5 and make q only a little smaller than 1." %}

In the visual, try q = 0.99 with the power ½. Up to block 5 they grow and grow. Then they collapse. A factor of 0.99 per step looks like nothing. But it is there in *every* step, and against that no power of n can hold out.

### Step 3: Only the leading part counts

Take

$$\sum_{n=1}^{\infty} \frac{3n + 5}{n^3 - n + 1}$$

For large n the 5 does not matter beside 3n, and −n + 1 does not matter beside n³. What is left is 3n/n³ = 3/n². That looks like a p-series with p = 2, so the series should converge.

To make this safe, look at the *quotient* of the two terms. If $$\tfrac{a_n}{b_n}$$ goes to a number L that is neither 0 nor infinite, then in the long run $$a_n$$ is about L times $$b_n$$. And whether you add up some numbers or L times these numbers makes no difference to the question if there is a sum:

<div class="callout callout-tip" markdown="1">
**The limit comparison.** Let $$a_n$$ and $$b_n$$ be positive. If $$\tfrac{a_n}{b_n}$$ goes to a number L > 0, then either both series converge or both diverge.
</div>

Here $$\tfrac{(3n+5)\,n^2}{n^3 - n + 1}$$ goes to 3. The series converges, like the sum of 1/n².

This is the test that you will use most. Find out what the term looks like far out, with everything you know from lessons 8.4 and 8.6, and read off p.

- $$\tfrac{\sqrt{n+1}}{n + 4}$$ looks like $$\tfrac{1}{\sqrt n}$$. Diverges.
- $$\sin\tfrac1n$$ looks like 1/n, because a small angle is nearly its own sine (lesson 6.14). Diverges.
- $$1 - \cos\tfrac1n$$ looks like $$\tfrac{1}{2n^2}$$. Converges.
- $$\tfrac{\ln n}{n^2}$$ does not look like any power. But ln n grows more slowly than every power of n. So lend it a little: compare with $$\tfrac{1}{n^{1.5}}$$. The quotient is $$\tfrac{\ln n}{\sqrt n}$$ and goes to 0. That means that the term is far *smaller* than something that converges. Converges.

The last case shows what is left when L is 0 or infinite. Then only one of the two is much smaller than the other, and you are back in the table of Step 1.

### Step 4: Ask for the next term

Many series do not look like a power at all. Think of $$\tfrac{n^2}{2^n}$$, or of $$\tfrac{100^n}{n!}$$. For them there is another question: *by what factor do I have to multiply to get the next term?*

For n²/2ⁿ the factor is

$$\frac{(n+1)^2}{2^{n+1}} \cdot \frac{2^n}{n^2} = \frac12\left(1 + \frac1n\right)^2$$

The first factors are 2, 1.125, 0.889, 0.781, 0.72. So at first the terms rise: 0.5, 1, 1.125, 1, 0.78. But the factor falls towards ½. From the fifth term on it is never larger than 0.72. From there on the series lies below the geometric series with the ratio 0.72, and that one has a sum.

{% include figure.html name="tc-ratio" caption="The terms of n²/2ⁿ. From the fifth on, each is at most 0.72 times the one before, so they all fit below a geometric series." %}

<div class="callout callout-tip" markdown="1">
**The ratio test.** Let the terms be positive, and let $$\tfrac{a_{n+1}}{a_n}$$ go to a number q.
If q < 1, the series converges. If q > 1, it diverges. If q = 1, the test says nothing.
</div>

If q is larger than 1 (or the ratio grows without end), then from some place on the terms *grow*, so they do not even go to 0.

The test is made for powers with n in the exponent and for factorials, because there almost everything cancels.

- $$\tfrac{100^n}{n!}$$ has the ratio 100/(n + 1), which goes to 0. Converges. And yet the terms grow for a hundred steps, up to about 10⁴².
- $$\tfrac{n!}{10^n}$$ has the ratio (n + 1)/10. Diverges. And yet the first nine terms get smaller and smaller, down to 0.00036.
- $$\tfrac{n!}{n^n}$$ has the ratio $$\left(\tfrac{n}{n+1}\right)^n$$, which goes to 1/e = 0.37. Converges.

The first two are a warning. The beginning of a series may do the opposite of what the series does. The ratio lets you look past it.

**You also get the tail.** Suppose you stop after the term number N, and from $$a_{N+1}$$ on every ratio is at most ρ < 1. Then all that is still to come is less than a geometric series:

$$r_N \le a_{N+1}\,(1 + \rho + \rho^2 + \dots) = \frac{a_{N+1}}{1 - \rho}$$

For n²/2ⁿ, stop after ten terms. The next term is 121/2048 = 0.0591, and from there on the ratio is at most ½ · (12/11)² = 0.595. So less than 0.0591/0.405 = 0.146 is missing. (In fact it is 0.143.)

**A close relative.** If the whole term is an n-th power, take the n-th root and look at what is left. $$\left(\tfrac{n}{2n+1}\right)^n$$ has the root n/(2n + 1), which goes to ½. This is the **root test**. Below 1 it means convergence, above 1 divergence, and at 1 it says nothing, just like the ratio test.

### Step 5: When the ratio is silent

Try the ratio test on 1/n and on 1/n². The ratios are $$\tfrac{n}{n+1}$$ and $$\left(\tfrac{n}{n+1}\right)^2$$. *Both* go to 1. One of the series diverges and the other converges, and the test cannot tell them apart. It holds every series against geometric ones, and beside them every power of n looks flat.

But look at *how* the ratio goes to 1. With the straight-line rule of lesson 9.9, for large n

$$\left(\frac{n}{n+1}\right)^p \approx 1 - \frac pn$$

At n = 100 the ratio of 1/n is 0.9901 and that of 1/n² is 0.9803. The first loses 1 per cent in this step, the second 2 per cent. So the share that is lost from one term to the next, multiplied by n, tells you the power:

$$n\left(1 - \frac{a_{n+1}}{a_n}\right) \to p$$

If this p is above 1, the series converges. If it is below 1, it diverges. (Only at p = 1 itself is it silent again.) This is called **Raabe's test**. You will need it in Example 3, where somebody forgot to multiply by n.

For the corridor it is wonderful. From one chance to the next the factor is exactly $$\tfrac{2n+1}{2n+2}$$. The share that is lost is 1/(2n + 2). Times n this goes to ½. So p = ½, and you did not need any formula with π.

**And on the border itself?** Between "just diverges" and "just converges" there is still something. Look at

$$\sum_{n=2}^{\infty} \frac{1}{n \ln n} \qquad\text{and}\qquad \sum_{n=2}^{\infty} \frac{1}{n\,(\ln n)^2}$$

Both have p = 1 in the sense of Raabe. Use the blocks of Step 2. In block number k there are 2ᵏ terms, and n is about 2ᵏ, so ln n is about k · ln 2. The powers of two cancel, and the block brings about 1/(k ln 2) in the first case and 1/(k ln 2)² in the second. The blocks themselves form a p-series, with p = 1 and with p = 2. So the first series diverges and the second converges.

You can see it in the areas too: the area under 1/(x ln x) is ln(ln x), and that goes to infinity. But how slowly. After a million terms the first sum is 3.42. To get it past 5 you need about 10²⁹ terms. To get it past 10 you need about $$10^{4321}$$. The second has the sum 2.110. After a million terms it is at 2.037. If you look at the numbers alone, nothing tells you that one of them has a ceiling and the other has none.

{% include figure.html name="tc-ladder" caption="How fast the terms fall, from the fastest at the top to the slowest at the bottom. Everything above the line has a sum. Everything below it has none." %}

### Step 6: Signs that take turns

So far all terms were positive. Negative terms make life easier, because they pull back what the positive ones have added.

The simplest case: the signs take turns, and the terms get smaller. Then each step goes back over a part of the step before. The partial sums swing to and fro, and each swing is shorter than the last.

{% include figure.html name="tc-swing" caption="The partial sums of 1 − 1/√2 + 1/√3 − 1/√4 + … Two neighbours always have the sum between them. The dashed line is the sum, 0.605." %}

<div class="callout callout-tip" markdown="1">
**The alternating test.** If the signs take turns, and the sizes of the terms fall *and* go to 0, then the series converges. Its sum lies between any two neighbouring partial sums. So when you stop, the error is smaller than the next term.
</div>

This is the one place where the next term does tell you the error. In lesson 11.1 you were warned against it, and for positive terms the warning stands.

The two walls are useful, but the middle between them is better. For $$1 - \tfrac{1}{\sqrt2} + \tfrac{1}{\sqrt3} - \dots$$ the ninth and the tenth partial sum are 0.767 and 0.451. Their mean is 0.609. The sum is 0.605. To get as close as that by adding alone you would need more than ten thousand terms.

Both conditions are needed. In

$$1 - 1 + \tfrac12 - \tfrac14 + \tfrac13 - \tfrac19 + \tfrac14 - \tfrac{1}{16} + \dots$$

the signs take turns and the terms go to 0. But they do not *fall*: after ¼ comes ⅓. The positive terms add up without end, the negative ones only to 1.64. There is no sum.

### Step 7: Signs without a simple pattern

First throw the signs away. If the series of the *sizes* converges, the series with signs converges too (lesson 11.1). So for $$\tfrac{\sin n}{n^2}$$ you need not know anything about the signs of sin n. The sizes are at most 1/n², and that is enough.

It gets interesting when the sizes alone have no sum. Take two plus signs, then two minus signs, and so on:

$$1 + \tfrac12 - \tfrac13 - \tfrac14 + \tfrac15 + \tfrac16 - \tfrac17 - \tfrac18 + \dots$$

The partial sums are 1, 1.5, 1.17, 0.92, 1.12, 1.28, 1.14, 1.02. They settle, but the alternating test does not cover this case. Why do they settle?

Count the signs alone, without the weights: +1, +2, +1, 0, +1, +2, +1, 0. This running count never leaves the numbers 0, 1 and 2. *The signs never build up a lead.* And as the weights go to 0, a lead of at most 2 is worth less and less.

<div class="callout callout-tip" markdown="1">
**Bounded signs, falling weights.** Let $$b_1, b_2, b_3, \dots$$ be any numbers whose running totals stay between two bounds. Let the weights $$w_1, w_2, w_3, \dots$$ fall to 0. Then $$\sum b_n w_n$$ converges.
</div>

This is **Dirichlet's test**. The alternating test is the case where the running total only jumps between 1 and 0. With + + − + + − … the running total climbs by one in every round, and the series 1 + ½ − ⅓ + ¼ + ⅕ − ⅙ + … diverges.

### Step 8: Which test first?

You now have a box of tools. Ask these questions, in this order.

1. **Do the terms go to 0?** If not, you are done: no sum.
2. **Are all signs the same?** If not, look at the sizes first. If they converge, you are done. If not, try Steps 6 and 7.
3. **Is there a factorial, or a power with n in the exponent?** Take the ratio.
4. **Is it built from powers of n, roots, logarithms, small angles?** Find out what it looks like far out, and compare with $$1/n^p$$.
5. **Is it on the border p = 1?** Use blocks that double, or an area.

{% include figure.html name="tc-order" caption="The order of the questions. Most series are decided by the third or the fourth." %}

Question 1 costs one look and is forgotten most often.

## Where the formula comes from

Every test above is a ceiling in some disguise. Here are the reasons, short enough to rebuild.

**Limit comparison.** Let $$\tfrac{a_n}{b_n}$$ go to L > 0. Then from some place on the quotient lies between L/2 and 2L, so

$$\tfrac L2\, b_n \le a_n \le 2L\, b_n$$

If $$\sum b_n$$ has a sum, then the right side is a ceiling for the $$a_n$$. If it has none, then the left side pushes the $$a_n$$ up without end.

**Ratio test.** Let the ratio go to q < 1. Choose a number ρ between q and 1. The ratio comes as close to q as you like, so from some place N on it is below ρ. Then

$$\begin{aligned} a_{N+1} &\le \rho\, a_N \\[4pt] a_{N+2} &\le \rho^2 a_N \\[4pt] a_{N+3} &\le \rho^3 a_N \end{aligned}$$

and so on, and the geometric series $$a_N(1 + \rho + \rho^2 + \dots)$$ is the ceiling. Notice where q < 1 is used: there must be *room* for a ρ between q and 1. If q = 1, there is none. It is not enough that every single ratio is below 1. The root test has the same reason: if the root is below ρ from some place on, then $$a_n \le \rho^n$$.

**Raabe's test.** Let the lost share times n go to p > 1. Choose a number s between 1 and p, and hold your series against $$1/n^s$$. There the lost share times n goes to s, which is less. So from some place N on your series loses *more* in every step than $$1/n^s$$ does. Therefore it stays below a fixed multiple of it, $$a_n \le a_N \cdot \left(\tfrac Nn\right)^s$$, and that is a ceiling, because s > 1. If p < 1, choose s between p and 1. Now your series loses less in every step, stays *above* a multiple of $$1/n^s$$, and has no sum. At p = 1 there is again no room for an s.

**Blocks that double.** Let the terms be positive and falling. The block from 2ᵏ to $$2^{k+1} - 1$$ has 2ᵏ terms. None is larger than its first, and none is smaller than the first of the next block:

$$2^k a_{2^{k+1}} \;\le\; \text{block } k \;\le\; 2^k a_{2^k}$$

Write $$c_k = 2^k a_{2^k}$$. Then block k lies between $$\tfrac12 c_{k+1}$$ and $$c_k$$. So $$\sum a_n$$ and $$\sum 2^k a_{2^k}$$ converge together or diverge together. Out of the whole first series you need only the terms number 1, 2, 4, 8, 16, …

**The alternating test.** Let the sizes be $$z_1 \ge z_2 \ge z_3 \ge \dots$$, and let them go to 0. Look at every second partial sum. From $$S_2$$ to $$S_4$$ you add $$z_3 - z_4$$, which is not negative. So $$S_2, S_4, S_6, \dots$$ climb. From $$S_1$$ to $$S_3$$ you subtract $$z_2 - z_3$$. So $$S_1, S_3, S_5, \dots$$ go down. And each odd one lies above its even neighbour. The two lists close in on each other, and the gap between neighbours is $$z_n$$, which goes to 0. They have the same limit, and it lies between them.

**Bounded signs.** This is integration by parts for lists, from lesson 10.6. Let $$B_n = b_1 + \dots + b_n$$ be the running totals. Each b is a difference, $$b_k = B_k - B_{k-1}$$. Put that in and sort by $$B_k$$:

$$\sum_{k=1}^{n} b_k w_k = B_n w_n + \sum_{k=1}^{n-1} B_k\,(w_k - w_{k+1})$$

Let no $$B_k$$ be larger in size than M. The first part goes to 0, because $$w_n$$ does. In the second part every term has at most the size $$M(w_k - w_{k+1})$$. These drops fold up, and all together they are at most $$M w_1$$. So the second part converges absolutely. The weights did not have to be small enough to have a sum. It was enough that their *drops* have one.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** If you forget a test, ask what the ceiling is. A series you know that is larger: comparison. A factor below 1 that holds from some place on: ratio. Twice as many terms, each so many times smaller: blocks. A swing that gets shorter: alternating. And if you find no ceiling, look for a floor that rises without end.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: A bridge for ever

A village builds a wooden footbridge and wants to keep it for ever. The upkeep costs 400 euros in the first year. As the bridge ages, it costs 400 euros more every year: 800 in the second year, 1,200 in the third, 400n in year n. Each bill is paid at the end of its year. A donor offers to pay for everything at once, with a fund at the bank. The bank pays 4 per cent a year.

"That is impossible," says the treasurer. "The costs grow without end. No fund can be large enough."

**Asked.** Is there a sum that pays for all years? If so, how large is it, and how much of it is for the years after the first hundred?

**Plan.** Ask for each year how much must be in the bank *today* to pay for it. These amounts are the terms of a series. Test whether it converges. Then find the sum.

**Work.** One euro put aside today is 1.04ⁿ euros in year n. So for year n you need today

$$a_n = \frac{400\,n}{1.04^n}$$

There is a power with n in the exponent. Take the ratio:

$$\frac{a_{n+1}}{a_n} = \frac{n+1}{n} \cdot \frac{1}{1.04}$$

It goes to 1/1.04 = 0.9615. That is below 1, so *the series converges*, and the treasurer is wrong. The costs grow, but the time to earn interest grows too, and in the long run it wins.

In the short run it does not. The ratio is above 1 as long as (n + 1)/n is more than 1.04, that is up to year 24. Until then every year is dearer than the last, also in today's money: 385 euros for the first year, 2,702 for the tenth, 3,751 for the twenty-fifth. From year 26 on it gets cheaper. Year 100 costs 792 euros of today, year 200 only 31.

{% include figure.html name="tc-fund" caption="How much of today's money each year needs. For 25 years the bars rise. After that the interest is stronger than the costs." %}

Now the sum. Write q for 1/1.04. Then S = 400(q + 2q² + 3q³ + …). Multiply by q, and every term moves one place to the right. Subtract:

$$S - qS = 400\,(q + q^2 + q^3 + \dots) = \frac{400\,q}{1 - q}$$

So

$$S = \frac{400\,q}{(1-q)^2} = \frac{400 \cdot 1.04}{0.04^2} = 260{,}000$$

And after the first hundred years? The first hundred terms add up to 235,052 (that is a job for a spreadsheet). So 24,948 euros, not even a tenth, pay for all the time after that. If you have no formula for the sum, the ratio gives you a bound: $$a_{101}$$ = 769, the ratio from there on is at most 0.9711, and 769/0.0289 = 26,600. That is close.

**Close.** Play it through. In the first year the fund earns 4 per cent of 260,000, which is 10,400. The bridge costs 400. So the fund goes up by 10,000. In the second year it earns 10,800, and the bridge costs 800. Again it goes up by 10,000. The interest rises by 400 a year, exactly as fast as the costs. It works for ever ✓.

And if the bank pays only 2 per cent? Then S = 400 · 1.02/0.02² = 1,020,000. Half the interest, four times the fund. The series still converges, but a sum near the border is a sensitive thing. If the interest is no higher than the rise in prices, then in real money the ratio goes to 1 or more, and the treasurer is right after all.

### Example 2: Your move. A lens without glass

Light falls straight on a screen with a round hole. Behind the hole, on its axis, there is a small detector. In 1818 Augustin Fresnel divided the hole into rings in his mind. From one ring to the next the way to the detector gets longer by half a wavelength. So neighbouring rings swing *against* each other: when one pushes, the next one pulls. All rings have nearly the same area. But the farther out a ring is, the more slanted its light arrives, and the weaker it is.

Let the strength of ring n be $$z_n = \tfrac{200}{200 + n}$$. (This is a simple model. The exact numbers depend on the wavelength and the distance.) A hole with n open rings gives the strength

$$S_n = z_1 - z_2 + z_3 - \dots \pm z_n$$

and the brightness is the square of the strength.

- (a) No screen at all: all rings are open. Does the series converge? Give two walls, and then a better value.
- (b) How bright is it behind a hole that lets through only the first ring, compared with no screen at all? And with the first two rings?
- (c) Now a trick. Paint the rings 2, 4, 6, …, 20 black, and leave the rings 1, 3, 5, …, 19 open. Nothing is open beyond that. Their strengths add up to 9.53. How bright is it?
- (d) Take the screen away and hold up a small round disc instead. It covers exactly the first ring. How bright is it in the *middle of its shadow*?

<details class="check" markdown="1">
<summary>Part (a): everything open</summary>

The signs take turns, and the sizes fall and go to 0. So the series converges, although the sizes alone have no sum. The first walls are $$S_1$$ = 0.995 and $$S_2$$ = 0.995 − 0.990 = 0.005. That is not much use. The middle between them is 0.500. A better pair of walls gives a better middle: from the tenth and eleventh partial sum, 0.0237 and 0.9716, you get 0.498. The true value is 0.499.

Remember this: *a slow alternating series is worth about half of its first term.*

</details>

<details class="check" markdown="1">
<summary>Part (b): one ring, two rings</summary>

One ring: 0.995/0.499 = 2.0, twice the strength. The brightness is 2² = 4 times that of the free light. A *screen with a hole* makes the spot four times as bright as no screen.

Two rings: 0.005/0.499 = 0.01. Squared this is 0.0001. The hole is larger now, and the spot is dark.

</details>

<details class="check" markdown="1">
<summary>Part (c): the zone plate</summary>

Now nothing pulls back. The strength is 9.53/0.499 = 19.1 times that of the free light, and the brightness is 19.1² = 365 times as large. Ten rings of plain paint work like a lens. This is called a **zone plate**. It is used where glass is no help, for example with X-rays.

</details>

<details class="check" markdown="1">
<summary>Part (d): the shadow</summary>

The rest of the series is $$-z_2 + z_3 - z_4 + \dots = S - z_1$$ = 0.499 − 0.995 = −0.496. This is again an alternating series, and it is again worth half of its first term. The square is 0.246, against 0.249 without the disc: 99 per cent.

In the middle of the shadow it is as bright as if the disc were not there. When Fresnel handed in his theory, Siméon Poisson, one of the judges, worked out this consequence and took it for a proof that the theory was wrong. François Arago tried it. The bright spot was there.

</details>

{% include figure.html name="tc-zones" caption="Left: the rings, as seen from the detector. Right: their strengths, one up, one down. All together they are worth about half of the first bar. If you cover the rings with even numbers, nothing is taken away any more." %}

### Example 3: Off the usual path. Every day less water

While a road tunnel is being dug, the workers cut into rock that holds water. It runs into the tunnel, but each day less than the day before. Here are the first six days, in cubic metres:

| day | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| water | 500 | 429 | 375 | 333 | 300 | 273 |

The water may not be let into the river. How large a basin is needed?

**The wrong turn.** The engineer takes the ratios: 0.858, 0.874, 0.888, 0.901, 0.910. "All of them are below 1. So it is like a geometric series. The mean ratio is 0.886. In all there will be 500/(1 − 0.886) = 4,390 cubic metres. A basin for 4,500 is enough." He checks it with day 6: 500 · 0.886⁵ = 273. Exactly right.

The basin ran over on day 20.

**What went wrong.** "All ratios are below 1" is not the ratio test. The test asks where the ratios *go*. Read them again, in order: 0.858, 0.874, 0.888, 0.901, 0.910. They rise, every day. If they rise to 0.95, the geometric series has another sum. If they rise to 1, there is no geometric series at all.

**The right way.** Look at the share that is lost each day, 1 minus the ratio, and turn it upside down:

| from day | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| share lost | 0.142 | 0.126 | 0.112 | 0.099 | 0.090 |
| 1 divided by it | 7.0 | 7.9 | 8.9 | 10.1 | 11.1 |

This is almost a straight line. It goes up by 1 a day. So the share that is lost on day n is about 1/(n + 6), and that goes to 0. The ratio goes to 1. And n times this share goes to 1, so the power is p = 1. We are on the border.

Indeed all six numbers fit 3,000/(n + 5) to the last digit. This is a piece of the harmonic series, 3,000 times (1/6 + 1/7 + 1/8 + …). As long as the water follows this law, there is *no* basin that is large enough. After 30 days there are 5,590 cubic metres, after 100 days 8,860, after a year 12,600. With each doubling of the time come about 3,000 · ln 2 = 2,080 more.

{% include figure.html name="tc-tunnel" caption="Left: the ratios of the first days, and the constant ratio that the engineer used. Right: what he expected and what came. For six days nobody could see a difference in the totals." %}

In truth this law will not hold for ever either. One day the rock is empty. But six numbers from the first week cannot tell you when. So the honest answer is not a volume. It is a plan: pumps and a treatment plant that can take 100 cubic metres a day for months, and a new look at the numbers every week.

**How to notice.** Never take the mean of the ratios. Write them down in order and ask whether they stand still. If they climb, do not look at the ratio but at 1/(1 − ratio). If that stands still, the series is geometric. If it climbs in a straight line, you have a power of n, and the slope of the line is 1/p.

## What people get wrong

**The comparison goes the wrong way.** "1/n² is smaller than 1/n, and the sum of 1/n diverges, so the sum of 1/n² diverges." *How to notice:* say what the other series is for you, a ceiling or a floor. A ceiling must be finite. A floor must be endless. Everything else proves nothing.

**"The ratio is always below 1."** So it is for 1/n. *How to notice:* do not ask whether the ratio is below 1. Ask whether there is a number *smaller than 1* that it stays below.

**The ratio goes to 1, and somebody draws a conclusion.** "So it diverges", or "so it converges". Neither follows. *How to notice:* the ratio of every power of n goes to 1. If your term is built from powers of n, do not even start with the ratio.

**The comparison is used with negative terms.** −1/n is smaller than 1/n², and the sum of 1/n² converges. But the sum of −1/n does not. *How to notice:* a ceiling only stops something that climbs. Without positive terms, take the sizes first.

**The limit comparison is used with mixed signs.** Compare $$\tfrac{(-1)^n}{\sqrt n} + \tfrac1n$$ with $$\tfrac{(-1)^n}{\sqrt n}$$. The quotient goes to 1. Yet the second series converges and the first does not, because the small extra 1/n has no partner that cancels it. *How to notice:* with mixed signs, "nearly the same" is not enough. The differences add up as well.

**A test that fails is taken for a proof of the opposite.** "The sizes do not fall, so the alternating test fails, so the series diverges." But ½ − 1 + ⅛ − ¼ + 1/32 − 1/16 + … (the powers of ½, always two of them swapped) does converge, even absolutely. *How to notice:* every test has the form "if this, then that". If the "if" is not there, the test has left the room. Take another one.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Which of these series have a sum? Give the reason in one line each. All sums start at n = 1.

- (a) $$\sum \frac{1}{n^2 + 3n}$$
- (b) $$\sum \frac{n}{n^2 + 1}$$
- (c) $$\sum \frac{n+1}{2n+7}$$
- (d) $$\sum \frac{3^n}{4^n - 2^n}$$
- (e) $$\sum \frac{\sqrt n}{n^2 + 5}$$
- (f) $$\sum \frac{5^n}{n!}$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Smaller than 1/n². Converges by comparison.

(b) Looks like 1/n. The quotient with 1/n is n²/(n² + 1), which goes to 1. Diverges.

(c) The terms go to ½ and not to 0. Diverges. No other test is needed.

(d) Far out 2ⁿ does not matter beside 4ⁿ. It looks like (¾)ⁿ. Converges.

(e) √n/n² = $$1/n^{1.5}$$. So p = 1.5. Converges.

(f) A factorial: take the ratio. It is 5/(n + 1) and goes to 0. Converges, although the terms rise until n = 4.

**Check.** (d) The quotient with (¾)ⁿ is 1/(1 − (½)ⁿ). For n = 1 it is 2, for n = 10 it is 1.001. It goes to 1 ✓.

**Answer:** (a), (d), (e) and (f) converge. (b) and (c) diverge.

</details>

**2.** Five sentences from an exam. Which of them prove what they claim? If one does not, say what is true.

- (a) "1/(n + √n) is smaller than 1/n. The sum of 1/n diverges. So this one diverges."
- (b) "(1 + cos n)/n² lies between 0 and 2/n². So the series converges."
- (c) "1/(n² − 10) is larger than 1/n² from n = 4 on. So the series diverges."
- (d) "From n = 3 on, ln n is more than 1. So (ln n)/n is larger than 1/n, and the series diverges."
- (e) "In $$\tfrac{1}{n^{1 + 1/n}}$$ the exponent is always larger than 1. So it converges like every p-series with p > 1."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Proves nothing: it is below something endless. The claim is true all the same. The quotient with 1/n is 1/(1 + 1/√n), which goes to 1.

(b) A proof. The terms are not negative, and 2/n² has a sum.

(c) Proves nothing: it is above something finite. And the claim is false. From n = 5 on, n² − 10 is more than n²/2, so the term is below 2/n². Converges. (The first three terms are negative. That does not matter.)

(d) A proof.

(e) No proof, and false. In a p-series p is a *fixed* number. Here the exponent slides down to 1. The term is $$\tfrac1n \cdot \tfrac{1}{n^{1/n}}$$, and $$n^{1/n} = e^{(\ln n)/n}$$ goes to 1. So it looks like 1/n. Diverges.

**Check.** (e) for n = 100: $$100^{1.01}$$ = 104.7. The term is 0.00955 and hardly differs from 0.01 ✓. (c) for n = 5: 1/15 = 0.067 is below 2/25 = 0.08 ✓.

**Answer:** (b) and (d) are proofs. (a) is true but not proved. (c) and (e) are false: (c) converges, (e) diverges.

</details>

**3.** The left picture shows the ratio $$a_{n+1}/a_n$$ for four series A, B, C and D. The right picture shows $$n(1 - a_{n+1}/a_n)$$ for B and C.

{% include figure.html name="tc-read" caption="Left: by what factor does each series go on? Right: for two of them, the lost share times n." %}

- (a) What can you say about A and about D from the left picture alone?
- (b) Why does the left picture say nothing about B and C? What does the right one say?
- (c) At which term is D smallest? Someone has added up the first 15 terms of D and says: "They get smaller each time, so it settles." What do you tell her?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The ratios of A go to ½. That is below 1, so A converges. The ratios of D climb through 1 at n = 20 and keep climbing. If they do not turn round later, D diverges: from there on its terms grow, so they do not go to 0. (How far the ratios climb cannot be read off. The recipe below gives 1.05.)

(b) The ratios of B and C both go to 1, and there the ratio test is silent. On the right B goes to ½ and C goes to 2. These are the powers p. B diverges (it behaves like 1/√n), and C converges (it behaves like 1/n²).

(c) The ratio of D crosses 1 at n = 20. Until then the terms fall, after that they rise. The terms number 20 and 21 are the smallest. She has looked at the part in which D is still falling. The first terms of a series can do the opposite of what the series does.

**Check.** The pictures were made with A = n/2ⁿ, B = 1/√n, C = 1/(n(n + 1)) and D = 1.05ⁿ/n. For D the ratio is 1.05 · n/(n + 1), and at n = 20 this is exactly 1 ✓. For C, n(1 − n/(n + 2)) = 2n/(n + 2) goes to 2 ✓.

**Answer:** A and C converge, B and D diverge. D is smallest at n = 20 and 21.

</details>

**4.** Take $$\tfrac13 + \tfrac49 + \tfrac{9}{27} + \tfrac{16}{81} + \dots$$, that is, the sum of n²/3ⁿ.

- (a) Show with the ratio that it converges. Which of the terms are the largest?
- (b) Add the first six terms. How much can still be missing at most, and how much at least?
- (c) Give two walls for the sum.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The ratio is ⅓(1 + 1/n)². It goes to ⅓. For n = 1 it is 4/3, for n = 2 it is ¾. So the second term is the largest.

(b) 0.3333 + 0.4444 + 0.3333 + 0.1975 + 0.1029 + 0.0494 = 1.4608. The next term is 49/2187 = 0.0224. From there on the ratio is at most ⅓ · (8/7)² = 0.4354, because it falls. So at most 0.0224/0.5646 = 0.0397 is missing. And at least the next term, 0.0224.

(c) The sum lies between 1.483 and 1.501.

**Check.** There is a formula: $$\tfrac{q(1+q)}{(1-q)^3}$$ is the sum of n²qⁿ. With q = ⅓ it gives (4/9)/(8/27) = 1.5. That lies between the walls, close to the upper one ✓.

**Answer:** It converges, and the sum is between 1.483 and 1.501 (exactly 1.5).

</details>

**5.** Signs that take turns.

- (a) How many terms of 1 − ⅛ + 1/27 − 1/64 + … must you add so that the error is certainly not more than 0.001? What do you get?
- (b) The same question for $$1 - \tfrac{1}{\sqrt2} + \tfrac{1}{\sqrt3} - \dots$$ Then find a value that is right to 0.001 from the partial sums $$S_9$$ = 0.7670, $$S_{10}$$ = 0.4507 and $$S_{11}$$ = 0.7522. (Take means of neighbours, and then the mean of these means.)
- (c) $$\tfrac21 - \tfrac11 + \tfrac22 - \tfrac12 + \tfrac23 - \tfrac13 + \dots$$ The signs take turns, and the terms go to 0. Does it converge?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The error is at most the next term. After 9 terms the next one is 1/1000. So nine terms are enough: 0.9021. (The mean with $$S_{10}$$ = 0.9011 is 0.9016, and the true sum is 0.9015.)

(b) The next term must be at most 0.001, so √(n + 1) must be at least 1,000. That takes 999,999 terms. With means: (0.7670 + 0.4507)/2 = 0.6089 and (0.4507 + 0.7522)/2 = 0.6015. Their mean is 0.6052. The sum is 0.6049. *Three partial sums do the work of a million terms.*

(c) No. Take the terms in pairs: 2/n − 1/n = 1/n. After n pairs the partial sum is 1 + ½ + … + 1/n. The sizes do not fall: 2, 1, 1, ½, ⅔, ⅓. After ½ comes ⅔.

**Check.** (b) The three means 0.6089, 0.6015, 0.6052 swing around the sum with shorter and shorter swings: +0.0040, −0.0034, +0.0003 ✓.

**Answer:** (a) 9 terms, 0.902. (b) 999,999 terms, or 0.605 from three partial sums. (c) It diverges.

</details>

### In the wild

**6.** In many tall buildings in East Asia there is no floor 4, and none with the number 14, 24, 40 or 104 either, because the word for "four" sounds like the word for "death". Do the same with the harmonic series: strike out every term 1/n whose number n contains the digit 4. What is left is 1 + ½ + ⅓ + ⅕ + … + 1/13 + 1/15 + …

- (a) How many one-digit numbers are left? How many with two digits? With k digits?
- (b) Each number with k digits is at least $$10^{k-1}$$. Find a ceiling for what is left.
- (c) "But I only took out a few terms." Of all numbers with 100 digits, what share has no 4?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) One digit: 1 to 9 without 4, that is 8. Two digits: 8 choices for the first and 9 for the second (0 is allowed there), 72. With k digits: $$8 \cdot 9^{k-1}$$.

(b) The block of the k-digit numbers gives at most

$$8 \cdot 9^{k-1} \cdot \frac{1}{10^{k-1}} = 8 \cdot 0.9^{k-1}$$

This is a geometric series with the sum 8/(1 − 0.9) = 80. So what is left *converges*, and its sum is below 80. (It is 21.3.)

(c) The share is $$\tfrac{8 \cdot 9^{99}}{9 \cdot 10^{99}} = \tfrac89 \cdot 0.9^{99}$$ = 0.000026. Only one in 38,000 is without a 4.

{% include figure.html name="tc-fours" caption="The numbers from 0 to 99. The struck-out cells contain a 4. With each further digit another tenth of what is left goes." %}

Among small numbers a 4 is rare. Among large ones it is rare *not* to have one. And whether a series converges is decided by the large numbers alone. You did not take out a few terms. You took out nearly all of them, just not at the beginning, where you were looking.

**Check.** The first block is 1 + ½ + ⅓ + ⅕ + ⅙ + 1/7 + ⅛ + 1/9 = 2.579, which is below 8 ✓. The two-digit block gives 1.910, below 7.2 ✓.

**Answer:** (a) 8, 72, and $$8 \cdot 9^{k-1}$$. (b) 80, so the series converges. (c) 0.0026 per cent, one in 38,000.

</details>

**7.** An online shop sells old records. The titles are sorted by how often they are sold. The title in place n is sold in proportion to $$1/n^s$$, where s depends on the kind of music.

- (a) The owner dreams of an endless catalogue, in which each title keeps its fixed share of the sales. For which s is that possible?
- (b) For jazz s = 1.5, and the whole series has the sum 2.612. How many titles make up 90 per cent of the sales? (Take the tail as an area from N + ½ on, as in lesson 10.13.)
- (c) For film music s = 1.1, and the sum is 10.58. How many titles are 90 per cent now?
- (d) For folk music s = 1. The shop has a million titles, and 1 + ½ + … + 1/N is about ln N + 0.577. How many titles make half of the sales? And if the shop grows to a billion titles?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The share of title n is $$1/n^s$$ divided by the sum of the whole series. So there must *be* a sum: s > 1.

(b) The tail is

$$\int_{N+1/2}^{\infty} \frac{dx}{x^{1.5}} = \frac{2}{\sqrt{N + \frac12}}$$

It must be a tenth of the sum, 0.2612. So √(N + ½) = 7.657 and N = 58. *Fifty-eight records are 90 per cent of the business.*

(c) Now the tail is $$\tfrac{1}{0.1 \cdot N^{0.1}} = \tfrac{10}{N^{0.1}}$$. It must be 1.058. So $$N^{0.1}$$ = 9.45, and N = 9.45¹⁰ = 5.7 billion titles. So many do not exist. In a real shop the sum has not come near its value, and what you see depends on where the catalogue ends.

(d) The sum is ln 10⁶ + 0.577 = 14.39. Half of it is 7.20. So ln N = 6.62 and N = 750 titles. With a billion titles the sum is 21.30, half of it is 10.65, and $$N = e^{10.073}$$, about 23,700.

Each time the shop grows, the "best sellers" are other people. For s ≤ 1 there is no such thing as *the* share of a title. There is only its share in a catalogue of a certain length.

**Check.** (b) Adding up the first 58 terms gives 2.351, and 2.351/2.612 = 0.900 ✓.

**Answer:** (a) s > 1. (b) 58. (c) About 5.7 billion. (d) About 750, and about 23,700.

</details>

**8.** A student does not trust the proofs. She lets a small processor add 1 + ½ + ⅓ + … and stop as soon as the sum does not change any more. After a few seconds it stops and shows 15.40. "You see, it converges."

- (a) Her processor stores numbers with 24 binary digits. Between 8 and 16 two neighbouring numbers are then $$2^{-20}$$ apart. A term that is not larger than *half* of this gets lost in rounding. At which n does the program stop?
- (b) What should the sum be there? (Use ln n + 0.577.)
- (c) On her laptop numbers have 53 binary digits. Between 32 and 64 neighbours are $$2^{-47}$$ apart. When would the program stop there, and with which sum? How long does it take with a billion terms per second?
- (d) She tries the program on 1 + ¼ + 1/9 + …, a series that does converge. Between 1 and 2 the neighbours on the small processor are $$2^{-23}$$ apart. Where does it stop? How many digits can she believe?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1/n must not be more than $$2^{-21}$$. So n = 2²¹ = 2,097,152.

(b) ln(2²¹) + 0.577 = 14.556 + 0.577 = 15.13. The display says 15.40. On top of everything else, two million roundings have added up to an error of 0.27.

(c) 1/n must not be more than $$2^{-48}$$, so n = 2⁴⁸ = 2.8 · 10¹⁴. The sum is about 33.271 + 0.577 = 33.85. A billion terms per second need 281,000 seconds, a bit more than three days.

(d) 1/n² must not be more than $$2^{-24}$$, so n = 2¹² = 4,096. But the tail there is about 1/4,096 = 0.00024 (lesson 11.1). So only three digits after the point are right. (The program shows 1.64473. The sum is 1.64493.)

**"It does not change any more" says something about the terms.** They have become small beside the *sum*. What matters is the tail. The machine cannot see it, neither when it is small nor when it is endless.

**Check.** (d) 1.64493 − 1.64473 = 0.0002 ✓. (c) 48 · ln 2 = 33.27 ✓.

**Answer:** (a) At n = 2,097,152. (b) About 15.13. (c) At n = 2.8 · 10¹⁴, with 33.85, after about three days. (d) At n = 4,096, and three digits are right.

</details>

**9.** 11 and 13 are both prime, and so are 17 and 19, or 101 and 103. Nobody knows whether these *twin primes* go on for ever. But their reciprocals can be added up:

$$\left(\tfrac13 + \tfrac15\right) + \left(\tfrac15 + \tfrac17\right) + \left(\tfrac{1}{11} + \tfrac{1}{13}\right) + \dots$$

- (a) First all primes. Near a large number x about one number in ln x is prime (lesson 8.6). What does the sum of 1/p over all primes behave like? Does it converge?
- (b) From counting one knows that near x about 1.32 numbers in (ln x)² begin a pair of twins. Each pair brings two terms of the size 1/x. Does this sum converge, if the rule goes on?
- (c) Up to ten million there are 58,980 pairs, and their sum is 1.7384. Estimate the rest with an area. What is the whole sum?
- (d) How far would you have to count so that less than 0.01 is missing?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) It behaves like the sum of 1/(n ln n). By Step 5 that diverges. The primes are rare, but not rare enough. (Up to ten million the sum is only 3.04.)

(b) It behaves like the sum of 2.64/(n (ln n)²). That converges.

(c) With u = ln x the area is

$$\int_{10^7}^{\infty} \frac{2.64\,dx}{x\,(\ln x)^2} = \frac{2.64}{\ln 10^7} = \frac{2.64}{16.118} = 0.164$$

Together 1.902. This number is called **Brun's constant**, and 1.902 is what much longer calculations find too.

(d) 2.64/ln x = 0.01 gives ln x = 264, so x = 10¹¹⁵. Nobody will ever count that far. Without the area for the tail this sum would be out of reach.

The Norwegian Viggo Brun proved in 1919 that the sum is finite, without the unproved rule of (b). So it could be that the twins stop, and it could be that they go on for ever but are very rare. In 1994 Thomas Nicely was working on this sum with several computers. One of the results was wrong. He searched for months and found that the then new Pentium processor made mistakes in some divisions, one of them being 1/824,633,702,441. The maker had to exchange the processors, at a cost of hundreds of millions of dollars.

**Check.** The rule (b) can be tested: the area of 1.32/(ln x)² up to ten million is about 58,740, and there are 58,980 pairs ✓.

**Answer:** (a) It diverges. (b) It converges. (c) About 1.902. (d) Up to about 10¹¹⁵.

</details>

**10.** The floor of the corridor is not quite level. The lost robot goes to the right with the chance ¾ and to the left with the chance ¼. It is at home after 2n steps with the chance

$$P_n = \binom{2n}{n}\left(\frac{3}{16}\right)^n$$

and from one of these to the next the factor is $$\tfrac34 \cdot \tfrac{2n+1}{2n+2}$$.

- (a) Does the sum of the $$P_n$$ converge? What does that mean for the robot?
- (b) $$P_1$$ = 0.375. Work out $$P_2$$ to $$P_8$$ with the factor, add, and bound the tail.
- (c) The exact sum is 1. What is the chance f that the robot ever comes home?
- (d) For chances p to the right and q = 1 − p to the left the sum is $$\tfrac{1}{\lvert p - q\rvert} - 1$$. The floor is only a tiny bit off: p = 0.505. How many of 100 robots come home, and how often on average?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The factor goes to ¾, which is below 1. The sum converges. So f < 1: some robots never come home.

(b) 0.375, 0.2109, 0.1318, 0.0865, 0.0584, 0.0401, 0.0280, 0.0197. Together 0.9504. The next term is less than ¾ · 0.0197 = 0.0148, and the ratio stays below ¾. So the tail is less than 0.0148/0.25 = 0.059. The sum lies between 0.950 and 1.010.

(c) f/(1 − f) = 1 gives f = ½. Half of them come home.

(d) The difference p − q is 0.01. The sum is 100 − 1 = 99. So f/(1 − f) = 99, and f = 0.99. *Ninety-nine of a hundred come home, and on average they do so 99 times.* But one in a hundred is lost.

On the level floor nobody is lost. The smallest slope is enough to change that. From p = 0.5 to p = 0.505 the factor goes from 1 to 4 · 0.505 · 0.495 = 0.9999. That is one more reason not to trust a simulation near the border.

**Check.** (d) with p = ¾: 1/0.5 − 1 = 1, as in (c) ✓.

**Answer:** (a) It converges, so the robot may be lost. (b) Between 0.950 and 1.010. (c) ½. (d) 99 of 100, on average 99 times.

</details>

### Stretch

**11.** A quick test for endless sums.

- (a) Let the $$a_n$$ be positive and falling, and let the series converge. Show that $$n \cdot a_n$$ goes to 0. (Look at the terms from number n + 1 to number 2n.)
- (b) Turn (a) round and decide in one line: $$\sum \tfrac{1}{3n + 100}$$.
- (c) Does it work backwards? Look for a falling series with $$n \cdot a_n \to 0$$ that diverges.
- (d) Is "falling" needed? Take $$a_n = \tfrac1n$$ if n is a square (1, 4, 9, 16, …) and $$a_n = \tfrac{1}{n^2}$$ for all other n.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) There are n terms from number n + 1 to number 2n, and the last is the smallest. So

$$n\,a_{2n} \le a_{n+1} + a_{n+2} + \dots + a_{2n} \le r_n$$

The tail $$r_n$$ goes to 0, because the series converges. So $$2n \cdot a_{2n}$$ goes to 0. For odd numbers: $$(2n+1)\,a_{2n+1}$$ is at most $$(2n+1)\,a_{2n}$$, which is hardly more than $$2n\,a_{2n}$$ and goes to 0 as well.

(b) The terms fall, and n/(3n + 100) goes to ⅓. That is not 0. So it diverges.

(c) No. 1/(n ln n): the product with n is 1/ln n and goes to 0, but the series diverges (Step 5).

(d) Yes. The squares give 1 + ¼ + 1/9 + …, a sum. The others give less than the same sum again. So the series converges. But at every square $$n \cdot a_n$$ = 1. It does not go to 0.

**Check.** (a) on 1/n²: n · 1/n² = 1/n goes to 0 ✓. On the harmonic series: n · 1/n = 1. So it cannot converge. That is the fourth proof, and the shortest.

**Answer:** (a) See above. (b) It diverges. (c) No: 1/(n ln n). (d) Yes, it is needed.

</details>

**12.** Is there a *slowest* convergent series, one that could serve as a last yardstick for all the others? Let $$\sum a_n$$ be any convergent series with positive terms, and let $$r_0, r_1, r_2, \dots$$ be its tails, so $$r_0$$ is the whole sum and $$a_n = r_{n-1} - r_n$$. Build a new series:

$$b_n = \frac{a_n}{\sqrt{r_{n-1}}}$$

- (a) Compare $$b_n$$ with $$a_n$$. What does their quotient do?
- (b) Show that $$b_n \le 2\left(\sqrt{r_{n-1}} - \sqrt{r_n}\right)$$, and that $$\sum b_n$$ converges.
- (c) Try it on $$a_n = \left(\tfrac12\right)^n$$. What is $$b_n$$, and what is its sum?
- (d) What is the answer to the question?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$\tfrac{b_n}{a_n} = \tfrac{1}{\sqrt{r_{n-1}}}$$. The tails go to 0, so this goes to infinity. The new terms are in the end a thousand, a million times larger than the old ones.

(b) Split the difference as a² − b² = (a − b)(a + b):

$$\begin{aligned} b_n &= \frac{\left(\sqrt{r_{n-1}} - \sqrt{r_n}\right)\left(\sqrt{r_{n-1}} + \sqrt{r_n}\right)}{\sqrt{r_{n-1}}} \\[4pt] &\le 2\left(\sqrt{r_{n-1}} - \sqrt{r_n}\right) \end{aligned}$$

because $$\sqrt{r_n}$$ is not larger than $$\sqrt{r_{n-1}}$$. The right side folds up. All together it is at most $$2\sqrt{r_0}$$. That is a ceiling.

(c) The tail is $$r_{n-1} = \left(\tfrac12\right)^{n-1}$$. So $$b_n = \left(\tfrac12\right)^n \cdot 2^{(n-1)/2} = \left(\tfrac{1}{\sqrt2}\right)^{n+1}$$. A geometric series again, with a larger ratio. The first term is ½, and the sum is 0.5/(1 − 0.7071) = 1.707.

(d) There is none. Whatever convergent series you have, there is one whose terms are in the end enormously larger, and it still converges. So no single comparison can settle all cases. Every test has a border on which it is silent, and beyond it there is a finer one.

**Check.** (c) The ceiling from (b) is 2√1 = 2, and 1.707 is below it ✓.

**Answer:** (a) It goes to infinity. (b) The sum is at most $$2\sqrt{r_0}$$. (c) $$\left(\tfrac{1}{\sqrt2}\right)^{n+1}$$, with the sum 1.707. (d) No.

</details>

**13.** Take the weights 1, ½, ⅓, ¼, … and give them signs in a pattern that repeats after m terms.

- (a) Show: if there are as many plus as minus signs in the pattern, the series converges. If not, it diverges.
- (b) Decide for the patterns + − − +, then + + −, then + + − − − +.
- (c) Find the sum for + + − −, that is 1 + ½ − ⅓ − ¼ + ⅕ + ⅙ − … (Sort by odd and even numbers. A later lesson of this stage shows that 1 − ⅓ + ⅕ − … = π/4.)
- (d) For which angles θ does $$\cos\theta + \tfrac12\cos 2\theta + \tfrac13\cos 3\theta + \dots$$ converge? (Lesson 7.7 added up the cosines without weights. The total is never larger in size than $$\tfrac{1}{\lvert \sin(\theta/2)\rvert}$$.)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) If plus and minus are equally many, the running total of the signs is back at 0 after each round. So it stays between two bounds, and Step 7 says: converges. If the plus signs lead by s in each round, split every sign into a part s/m, which is always the same, and a rest. The rests add up to 0 in each round, so $$\sum \tfrac{\text{rest}}{n}$$ converges. What remains is $$\tfrac sm \sum \tfrac1n$$, and that has no end.

(b) + − − + has two of each: converges. + + − has one plus too many: diverges. + + − − − + has three of each: converges.

(c) May we sort at all? The series converges only conditionally. But we only take apart two series that converge each by themselves, and never change the order within them. That is allowed. The odd numbers give 1 − ⅓ + ⅕ − … = π/4 = 0.7854. The even numbers give ½ − ¼ + ⅙ − … = ½(1 − ½ + ⅓ − …) = ½ ln 2 = 0.3466. Together 1.1320.

(d) If θ is not a multiple of 360°, then sin(θ/2) is not 0, the running totals are bounded, and 1/n falls to 0: converges. For θ = 0°, 360°, … all cosines are 1, and it is the harmonic series: diverges.

**Check.** (c) The partial sums were 1.14 after seven terms and 1.02 after eight. They swing around 1.13 with wide swings. After 40 terms the sum is 1.107 and after 42 terms it is 1.155 ✓. (d) θ = 180° gives −1 + ½ − ⅓ + …, which is −ln 2 ✓.

**Answer:** (a) See above. (b) Converges, diverges, converges. (c) π/4 + ½ ln 2 = 1.132. (d) For all θ that are not a multiple of 360°.

</details>

## In a paper

**The paper.** Jon Kleinberg, "The Small-World Phenomenon: An Algorithmic Perspective", 2000. Fourteen pages. A first version appeared as a report of Cornell University in October 1999.

**The question.** In the 1960s Stanley Milgram asked people in Nebraska to get a letter to a certain man in Massachusetts. They were not allowed to post it to him. They could only hand it to somebody whom they knew by first name, and that person had to do the same. Some of the letters arrived, and those after surprisingly few hands. People said: so everybody is connected to everybody by a short chain. Kleinberg noticed that something else is stranger. How did people *find* these chains? Nobody could see the whole net. Everyone knew only their own friends.

**The model.** People live on the crossings of a square grid of n by n. Distance is counted in steps along the grid. Everybody knows the four neighbours, and in addition one person far away. That person is chosen at random. The chance for somebody at the distance d is proportional to $$d^{-r}$$. For r = 0 the friend can live anywhere. For a large r he is almost always just around the corner. The letter always goes to the acquaintance who lives nearest to the goal.

The result is a surprise. There is exactly one good value of r.

> There is a decentralized algorithm A and a constant α₂, independent of n, so that when r = 2 and p = q = 1, the expected delivery time of A is at most α₂(log n)².

(p and q are the reach of the neighbourhood and the number of far friends.) For every other r, smaller *or* larger, the number of hands grows like a power of n, no matter how clever the people are.

**Why 2? Because of a series.** At the distance j there are at most 4j people. Together they have the weight

$$4j \cdot j^{-r} = \frac{4}{j^{\,r-1}}$$

Add this over all distances, and you have a p-series with p = r − 1. Its border p = 1 is r = 2. That is the hall from the beginning of this lesson, and for the same reason: in a plane the number of places grows with the distance.

What does the border mean here? Kleinberg cuts the distances into blocks that double. His sets A₀, A₁, A₂, … hold everybody at a distance "between 2ʲ and 2ʲ⁺¹". Then he writes:

> At exponent r = 2, each long-range contact of u is nearly equally likely to belong to any of the sets $$A_j$$; when r < 2, there is a bias toward sets $$A_j$$ at greater distances, and when r > 2, there is a bias toward sets $$A_j$$ at nearer distances.

{% include figure.html name="tc-octaves" caption="Where does the far friend live? The chance for each block of distances, for a town in which distances go up to 1,023. For r = 1 half of the friends live in the last block, for r = 3 six of ten in the first. For r = 2 every block has nearly the same share." %}

**How the proof uses it.** Let the letter be at a distance between $$2^j$$ and $$2^{j+1}$$ from the goal. How likely is it that the far friend of the present holder lives within $$2^j$$ of the goal? More than $$2^{2j-1}$$ people live there. Each of them is at most $$2^{j+2}$$ away. So each is chosen with a chance of at least

$$\frac{1}{4\ln(6n)} \cdot \frac{1}{(2^{j+2})^2}$$

The first factor is the divisor that turns weights into chances. It comes from adding up the p-series: 4 + 4 ln(2n − 2), which is not more than 4 ln(6n). Multiply by the number of people:

$$\frac{2^{2j-1}}{4\ln(6n) \cdot 2^{2j+4}} = \frac{1}{128 \ln(6n)}$$

The j has gone. *At every distance the chance to halve the way is at least this one number.* So each halving takes at most 128 ln(6n) hands on average. There are about log₂ n halvings. That makes the square of a logarithm.

**A lost 4.** For r > 2 the paper needs the opposite: far friends are rare. With ε = r − 2 it bounds the chance that a friend lives farther away than m, on page 12:

$$\begin{aligned} \Pr[d(u,v) > m] &\le \sum_{j=m+1}^{2n-2} (4j)(j^{-r}) \\[4pt] &= 4\sum_{j=m+1}^{2n-2} j^{1-r} \\[4pt] &\le \int_m^{\infty} x^{1-r}\,dx \le \varepsilon^{-1} m^{-\varepsilon} \end{aligned}$$

Look at the third line. The integral is a ceiling for the sum, by the picture of lesson 10.13. But where is the 4? Test it with r = 3, m = 50 and a huge n: the second line is 4 · 0.0198 = 0.079, and the third is 0.020. As it stands, the step is false. Part (c) shows how to repair it, and that the theorem is safe.

**Work it.**

- (a) Let r = 2, and let distances go up to 1,023. The sum 1 + ½ + … + 1/1023 is 7.51. What is the chance that your far friend lives next door, at the distance 1? What is the chance for a distance from 512 to 1,023?
- (b) Now r = 2.5 in an endless town. The sum of $$1/j^{1.5}$$ is 2.612. What is the chance that a far friend lives more than 100 steps away? More than 10,000?
- (c) The first line of the paper's chain comes from the remark that the sum of all weights "is at least 1". Everybody who does not live at the edge has four neighbours at the distance 1. Improve the remark, and find the lost 4.
- (d) What would be the good exponent in a corridor, and what in space, where about 4j² people live at the distance j?
- (e) Take the bound (1 + log₂ n) · 128 ln(6n) for n = 1,000. Without any far friend a letter needs at most 2n − 2 hands. What does the theorem tell you about a town of this size?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) All weights together are 4 · 7.51 = 30.0. The four neighbours have the weight 4. So 4/30 = 13 per cent. From 512 to 1,023 the weight is 4 · 0.694 = 2.78, because it is a block that doubles, and 2.78/30 = 9 per cent. The other end of town has almost as good a chance as the house next door, although it is more than five hundred times as far away.

(b) p = r − 1 = 1.5. The tail after m is about 2/√m, so the chance is 2/(2.612 √m). For m = 100 that is 7.7 per cent, for m = 10,000 it is 0.77 per cent. A letter with a long way to go finds a long jump only once in a hundred hands.

(c) The four neighbours have the weight 1 each. So the sum of all weights is at least 4, not only 1. The chance is the weight divided by this sum. Divide the second line by 4, and the 4 is gone. The third line is then correct, and so is everything after it. (For people at the edge there are fewer neighbours, but also fewer people at each distance. The bound holds for them too.) One constant was forgotten and another was given away, and they are the same.

(d) In a corridor two people live at the distance j, so the weight is $$2j^{-r}$$, and the border is r = 1. In space it is $$4j^2 \cdot j^{-r}$$, and the border is r = 3. The paper says it in general: in k dimensions "if and only if r = k".

(e) log₂ 1000 = 9.97, and ln 6000 = 8.70. The bound is 10.97 · 128 · 8.70 = 12,200 hands. Walking takes at most 1,998. So for this town the theorem says less than nothing. The bound beats 2n − 2 only from about n = 10,000 on. That is no fault. The theorem says how the number *grows*. It does not say how large it is. For that you need an experiment.

</details>

**Four things for a reader.** When a probability is "proportional to" something, look for the sum that it is divided by, and ask whether it converges. When an exponent is said to be the only good one, look for a series on the border. When constants appear and vanish between two lines, put in numbers. And when a theorem speaks of growth, ask from which size on it says anything.

## In code

Optional. Nothing later depends on it.

The program lets letters travel through Kleinberg's town. A far friend is thrown only when the letter gets there. The paper does the same in its proofs. So the town may be as large as you like, and nothing has to be stored. For six exponents the table shows the mean number of hands for 100 letters that start 100, 1,000 and 10,000 steps from the goal.

```python
from itertools import accumulate
from random import Random


def far_friend(totals, dice):
    """Step (dx, dy) to the one far contact; its distance follows totals."""
    distance = dice.choices(range(1, len(totals) + 1), cum_weights=totals)[0]
    a = dice.randrange(distance)
    b = distance - a
    return dice.choice([(b, a), (-a, b), (-b, -a), (a, -b)])


def deliver(totals, start, dice):
    """Hand a letter on, always to the known person nearest to the goal."""
    x, y = start // 2, start - start // 2
    steps = 0
    while (x, y) != (0, 0):
        dx, dy = far_friend(totals, dice)
        if abs(x + dx) + abs(y + dy) < abs(x) + abs(y) - 1:
            x, y = x + dx, y + dy
        elif abs(x) > abs(y):
            x -= 1 if x > 0 else -1
        else:
            y -= 1 if y > 0 else -1
        steps += 1
    return steps


def table(exponents, starts, letters=100):
    print(f"{'r':>4}" + "".join(f"{start:>12,}" for start in starts))
    for r in exponents:
        dice, row = Random(2000), f"{r:>4}"
        for start in starts:
            totals = list(accumulate(j ** (1 - r) for j in range(1, 2 * start)))
            steps = sum(deliver(totals, start, dice) for _ in range(letters))
            row += f"{steps / letters:>12.1f}"
        print(row)


if __name__ == "__main__":
    table([0, 1, 1.5, 2, 2.5, 3], [100, 1000, 10000])
```

```text
   r         100       1,000      10,000
   0        48.1       207.5       924.9
   1        35.6       122.7       357.3
 1.5        32.7        85.5       197.2
   2        32.3        83.2       168.4
 2.5        45.9       202.1       746.1
   3        66.3       505.0      4028.0
```

At 100 steps the exponent hardly matters, as long as it is not too large. At 10,000 steps it decides everything: 168 hands for r = 2, and more than 4,000 for r = 3, where nearly all far friends live around the corner.

**Your turn.** The theorem says that 2 is the best exponent. The table does not quite agree: at 1,000 steps r = 1.5 is as good. Compare 1.6, 1.8, 1.9 and 2 for the distances 100, 10,000 and 1,000,000, with 400 letters each. Which exponent is the best?

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


table([1.6, 1.8, 1.9, 2], [100, 10000, 1000000], letters=400)
```

```text
   r         100      10,000   1,000,000
 1.6        30.1       173.5       703.1
 1.8        31.8       150.1       431.6
 1.9        32.3       153.6       373.4
   2        34.1       162.4       395.2
```

It depends on the distance. At 100 steps the smallest of the four is the best, at 10,000 and at a million steps it is one just below 2. (Repeat it with other dice, and each number moves by one or two per cent. The order of 1.8 and 1.9 at 10,000 steps is not certain.) Every exponent below 2 loses against 2 *in the end*. For 1.9 the end is farther away than a million steps. This is the border again: close to it, a theorem about infinity and a town of any real size can give different advice.

</details>
