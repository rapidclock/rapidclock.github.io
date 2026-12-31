---
title: "Stirling and Asymptotic Formulas"
description: "An old handbook gives a sum for the average speed of an airport train, with a warning: never take more than ten terms. An intern takes thirty, and the train drives backwards. You find out how a sum without an end can be useful, where to stop, and how good it can get. That question leads to the size of n!, and there you meet a hill, a circle and one of the most beautiful formulas of mathematics."
level: Intermediate
time: 4 h
math: true
prereqs:
  - /math/series-and-approximation/how-good-is-the-approximation/
  - /math/integral-calculus/sums-and-integrals/
  - /math/integral-calculus/functions-defined-by-integrals/
  - /math/limits-and-continuity/orders-of-growth/
next:
  - /math/series-and-approximation/mixed-practice/
---

## The problem

A train runs from the city to the airport. If nothing gets in its way, it needs 10 minutes. But something always does: a door that does not close, a red signal, a pigeon. The delay t is short most of the time and long now and then. On average it is one minute, and its density is $$e^{-t}$$.

The railway wants to put a number on a poster: the average speed, as a share of the full speed. A trip with the delay t takes 10 + t minutes instead of 10. So its speed is the share

$$\frac{10}{10 + t} = \frac{1}{1 + t/10}$$

The density tells you how much each delay counts: of all trips the share $$e^{-t}\,dt$$ has a delay between t and t + dt. So it is a weight, as in lesson 10.12, and all weights together are 1. The average over all trips is

$$F = \int_0^\infty\frac{e^{-t}}{1 + t/10}\,dt$$

You look for an antiderivative, and there is none. But in a cupboard an intern finds a handbook from the time before computers. It says:

> For a line of x minutes take 1 − 1/x + 2/x² − 6/x³ + 24/x⁴ − … For x = 10 five terms are plenty. **Never take more than ten.**

(The numbers on top are the factorials.) The intern takes five terms: 1 − 0.1 + 0.02 − 0.006 + 0.0024 = 0.9164. A computer adds up a thousand little strips for the integral and finds 0.9156. Very good, with five terms!

"But why never more than ten?" thinks the intern. "The more terms, the better. We have learned that." So they let the computer add up thirty terms. It answers:

$$F = -65$$

On average the train drives backwards, sixty-five times as fast as it can.

{% include figure.html name="st-train" caption="The sums for x = 10, from one term to thirty. For a long time they lie so close to the true value that you see no difference. Then they swing out, wider with each term." %}

There is no mistake in the program, and no rounding error. The computer has worked with exact fractions. **How can a sum get better and better, and then go completely wrong? How did the people without computers know where to stop? And how good can such a sum get at its best?** The last question looks harmless. But it leads straight to the size of n!, and to a circle where nobody expects one.

## Building the idea

### Step 1: Where the sum comes from, and where it breaks

Write x for the 10 minutes. The fraction 1/(1 + t/x) looks like the sum of a geometric series:

$$\frac{1}{1 + t/x} = 1 - \frac tx + \frac{t^2}{x^2} - \frac{t^3}{x^3} + \dots$$

Multiply by $$e^{-t}$$ and integrate each term. The integral of $$t^k e^{-t}$$ is k! (lesson 10.14). So

$$F(x) = 1 - \frac{1!}{x} + \frac{2!}{x^2} - \frac{3!}{x^3} + \dots$$

That is the sum of the handbook. But did you notice what was wrong? The geometric series may only be used for t < x. And the integral goes to infinity. A delay of more than ten minutes is rare, but it is possible, and for such a t the powers $$t^k/x^k$$ grow without end.

You pay for it in the terms. Each one is the one before, times k/x. For x = 10 the factors are 0.1, 0.2, 0.3, … As long as k is below 10, the terms get smaller. At k = 10 they stand still. From then on they *grow*, and faster and faster. **For every x, however large, this series diverges.** It has no sum in the sense of lesson 11.1.

For a shorter line you see everything at once. Take x = 5, where the true value is 0.852:

{% include figure.html name="st-stop" caption="The sums for x = 5, term by term. At first they close in on the true value. With the fifth term they are nearest. After that they run away, and no later sum comes as near again." %}

They come close, they stay there for a while, and then they leave for ever.

### Step 2: Why it is useful all the same

What saves you is that you know the miss. If you stop a geometric series after some terms, you know *exactly* what is left (lesson 5.4). With u for t/x:

$$\frac{1}{1 + u} = 1 - u + u^2 - \frac{u^3}{1 + u}$$

This is true for every u, small or large. The last piece is the next term, −u³, divided by 1 + u. And 1 + u is above 1. So the last piece has the sign of the next term, and it is smaller. That holds for every t. So it holds for the average too:

*The miss is smaller than the next term, and it has its sign. Even though the series diverges.*

Now everything is clear. You are not looking for the sum of infinitely many terms. There is none. You are looking for a place to stop, and the next term is your guarantee. So **stop where the next term is smallest.** That is at k ≈ x. For the airport line it is after nine or ten terms, and the handbook was right.

{% include viz.html type="function-plot" family="turning" caption="What is missing after each number of terms, on a log scale: the next term, which is the guarantee, and the true miss. Choose x, and stop at the right moment." %}

Compare this with the series of the last lessons. Both have two knobs, x and the number of terms.

| | power series | this series |
| --- | --- | --- |
| x stays, more terms | the miss goes to 0 | it falls, then it grows |
| terms stay, x grows | as a rule it grows | the miss goes to 0 |
| best when | x is small | x is large |

A series of the second kind is called an **asymptotic series**. In papers it is written with ~ instead of =. That is honest: it promises that the first few terms are good for large x. It does not promise that the sum exists.

### Step 3: How good can it get?

At the best place the next term is $$\tfrac{x!}{x^x}$$. How large is that? For x = 10 you can work it out: 3,628,800/10¹⁰ = 0.00036. So three digits, and no other number of terms gives more. What about a line of 20 minutes, or 50? For that you must know how large a factorial is, and not only roughly.

You have a formula for its logarithm. A product becomes a sum, and a sum is an area (lesson 10.13):

$$\ln(n!) \approx n\ln n - n + \tfrac12\ln n + 0.919$$

Undo the logarithm. n ln n − n is n · ln(n/e), so

$$n! \approx \left(\frac ne\right)^n \cdot \sqrt n \cdot 2.507$$

The first part says: *the product 1 · 2 · 3 · … · n is about as large as n equal factors n/e.* The typical factor of 100! is not 100 and not 50. By this rule it is 36.8. (With the other two parts of the formula it is 38.0.) The small factors at the beginning pull harder than the large ones at the end, because in a product 1 is much farther away from 36.8 than 100 is.

And the other two parts? Lesson 10.13 found the root in half a bar, and it found the 2.507 by trying 10! and then larger ones. That is not very satisfying. There is a picture that shows everything at once. The factorial itself is an area:

$$n! = \int_0^\infty t^n e^{-t}\,dt$$

What does this curve look like? The factor $$t^n$$ pushes it up, the factor $$e^{-t}$$ pulls it down. So it is a hill. Where is its top? Take the logarithm, n ln t − t. Its slope n/t − 1 is 0 at t = n. *The top is at n.* And its height is $$n^n e^{-n}$$. That is (n/e)ⁿ, the n equal factors.

{% include figure.html name="st-hill" caption="The hills for n = 4, 16 and 49, each drawn with its top at the height 1. Every hill is about as wide as the root of its n. The dashed bells have exactly this width." %}

How wide is the hill? Stand at the top and walk a little way s to the side, to t = n + s. How much lower is it there? The logarithm of (height at s)/(height at the top) is

$$\begin{aligned} & n\ln\left(1 + \frac sn\right) - s \\[4pt] &\quad = n\left(\frac sn - \frac{s^2}{2n^2} + \frac{s^3}{3n^3} - \dots\right) - s \\[4pt] &\quad = -\frac{s^2}{2n} + \frac{s^3}{3n^2} - \dots \end{aligned}$$

The first-order terms cancel, as they must on a top. The first term that survives is −s²/(2n). So near its top *every* such hill is a bell:

$$\text{height at the top} \cdot e^{-s^2/(2n)}$$

At s = √n the exponent is −½, and the bell has fallen to 0.61 of its height. So **the width of the hill is √n**. That is where the root comes from. And the next term? At s = √n it is 1/(3√n). For large n that is nothing. The larger n is, the better the bell.

Now the area. It is the height, times the width √n, times the area under the standard bell $$e^{-x^2/2}$$. You have met this area. In lesson 10.14 the number 0.3989 stood in front of the bell, to make the area 1. So without it the area is 1/0.398942 = 2.5066. Together:

$$n! \approx \underbrace{\left(\frac ne\right)^n}_{\text{height}} \cdot \underbrace{\sqrt n}_{\text{width}} \cdot \underbrace{2.5066}_{\text{bell}}$$

Every part of the formula is something that you can see. This way of thinking is called **Laplace's method**: *the area of a high, narrow hill is its height times its width times 2.5066.* It works for many integrals that have no formula. Find the top, and look how the logarithm bends there. If its second derivative at the top is −c, then it falls like −cs²/2 on both sides. The bell of the width w falls like −s²/(2w²). So the width is $$1/\sqrt c$$. (Test it with our hill: the second derivative of n ln t − t is −n/t². At t = n that is −1/n, and the width is √n ✓.) And the hill must be narrow beside the distance on which its shape changes. Otherwise the bell is a poor picture of it, as Problem 10 shows.

So the smallest term of the handbook series is

$$\frac{x!}{x^x} \approx 2.5066 \cdot \sqrt x \cdot e^{-x}$$

| x | smallest term | safe digits |
| --- | --- | --- |
| 3 | 0.22 | none |
| 5 | 0.038 | one |
| 10 | 0.00036 | three |
| 20 | 0.000000023 | seven |

For x = 3 the series is worthless. For x = 20 it gives seven digits with a pocket calculator. But no sum of these terms will give you more than that, however many you take. (Problem 13 finds one last trick: it takes only a part of a term.)

### Step 4: How the circle gets in

2.5066 is the root of 2π. With this, the formula for n! is called **Stirling's formula**, and you know it from lesson 8.6:

$$n! \sim \sqrt{2\pi n}\,\left(\frac ne\right)^n$$

But why? There is no circle anywhere in 1 · 2 · 3 · … · n.

Toss a coin 2n times. How likely is it that you get exactly n heads? Lesson 8.6 put Stirling's formula in and got 1/√(πn). Now go the other way round. Find this chance *without* Stirling, and you will find the constant.

The chance is easy to write down. There are $$4^n$$ rows of heads and tails, and $$\tbinom{2n}{n}$$ of them have as many heads as tails. So

$$P_n = \binom{2n}{n}\frac{1}{4^n}$$

For two tosses it is 2/4, for four tosses 6/16.

Now something that seems to have nothing to do with it. Take the cosine, raise it to the power 2n, and ask for its *average over a full turn*. By Euler's formula

$$(\cos\theta)^{2n} = \left(\frac{e^{i\theta} + e^{-i\theta}}{2}\right)^{2n}$$

Multiply out. In each of the 2n brackets you choose the first arrow or the second. That is a coin toss. There are $$4^n$$ rows of choices. If you have taken the first as often as the second, the turns cancel, and you get 1. In every other row an arrow $$e^{ik\theta}$$ is left that turns k times, and its average over the full turn is 0. So only the even rows count:

$$\text{average of } (\cos\theta)^{2n} = \binom{2n}{n}\frac{1}{4^n} = P_n$$

*A question about coins is a question about a circle.* The average of cos² is ½, of cos⁴ it is ⅜. That is 2/4 and 6/16 ✓.

{% include figure.html name="st-coins" caption="The cosine to the powers 2, 10 and 100. The higher the power, the narrower the two hills on each turn. The average height is the chance that 2, 10 or 100 coins show as many heads as tails." %}

And averages of this kind you have worked out. In lesson 10.7 you integrated $$\cos^{n}$$, and the end of it was Wallis' product: π came out of a list of fractions. For P that says

$$P_n^2 \cdot (2n + 1) \to \frac2\pi$$

So Pₙ behaves like 1/√(πn), with a true π in it. On the other hand Pₙ is made of factorials. Put in the formula n! ≈ C · √n · (n/e)ⁿ, with the constant C left open. All the powers cancel, and √2/(C√n) is left. Compare:

$$\frac{\sqrt2}{C\sqrt n} = \frac{1}{\sqrt{\pi n}}$$

So C = √(2π) = 2.5066. *That* is how the circle gets in: through the average of a cosine.

### Step 5: The next term, and it is almost for nothing

How good is Stirling's formula? In lesson 10.13 you laid a staircase over ln x and gave it half a bar more. In other words, you replaced the curve between p and p + 1 by a straight line. What is left out is a thin sliver between the line and the curve.

{% include figure.html name="st-sliver" caption="The curve ln x, the straight line from one whole number to the next, and the sliver between them. In the drawing the bend is exaggerated. The slivers get thinner like one over p squared." %}

How thick is such a sliver? The curve bends with the second derivative −1/x². By lesson 10.9 the area between a curve and its chord over the width 1 is about 1/12 of that, 1/(12p²). From n on, all the slivers together have the area

$$\frac{1}{12}\int_n^\infty\frac{dp}{p^2} = \frac{1}{12\,n}$$

The constant C contains *all* slivers, up to infinity. For n! you may only count those up to n. So those from n on have to be put back:

$$n! \approx \sqrt{2\pi n}\left(\frac ne\right)^n e^{1/(12n)}$$

| n | n! | Stirling | with 1/(12n) |
| --- | --- | --- | --- |
| 1 | 1 | 0.9221 | 1.0023 |
| 2 | 2 | 1.9190 | 2.0007 |
| 5 | 120 | 118.019 | 120.003 |
| 10 | 3,628,800 | 3,598,696 | 3,628,810 |

A formula for *large* n is right to a quarter of a per cent at n = 1. And the relative miss of the simple formula is about 1/(12n). So at n = 100 it is below a tenth of a per cent.

Could you go on? Yes, and people did, three hundred years ago. In the exponent stands

$$\frac{1}{12n} - \frac{1}{360n^3} + \frac{1}{1260n^5} - \frac{1}{1680n^7} + \dots$$

The numbers in front get smaller at first. Then they turn round: 1/1188, then about 1/521, 1/156, 1/34. From there on they grow like factorials. So this is a series of the handbook kind. It diverges for every n, and it is used every day.

### Step 6: Do you want the number or its logarithm?

The logarithm of n! has four parts: n ln n, −n, ½ ln n and 0.919. Which of them may you leave away? It depends on what you want. *An error of 1 in the logarithm is a factor of e in the number.* So look at the same formula twice, for n = 500. The true logarithm to the base 10 is 1,134.09.

| you keep | the logarithm | the number is |
| --- | --- | --- |
| n ln n | 1,349.49 | 10²¹⁵ times too large |
| and −n | 1,132.34 | 56 times too small |
| and ½ ln n | 1,133.69 | 2.5 times too small |
| all four | 1,134.09 | right to 0.02 per cent |

In the second row the logarithm is right to less than two parts in a thousand. For the question "how many digits, roughly?" or "how many bits?" that is enough. For the question "how large?" it is useless. The part that you left out looks tiny beside n ln n. But in the number it is a *factor*, √(1000π) = 56.

So before you simplify, ask: *do I need this in the exponent, or do I need the thing itself?* A memory needs bits, and that is a logarithm. A probability needs the thing itself.

### Step 7: Make your own formula

You can find such formulas yourself. The recipe is always the same.

1. **Find the largest part and take it out as a factor.** In √(n² + n) it is n: n · √(1 + 1/n).
2. **What is left contains a small ratio.** Expand it: n(1 + 1/(2n) − 1/(8n²) + …) = n + ½ − 1/(8n).
3. **Products:** take the logarithm. **Sums:** take the area and half a bar. **Integrals with a hill:** height times width times 2.5066.
4. **Test it at two values.** If the relative miss should be of the size 1/n, it must fall to a tenth when n becomes ten times as large. If it does not, there is a mistake.
5. **Say what you have dropped,** and whether you need the thing or its logarithm.

## Where the formula comes from

**There is a constant.** Let uₙ be n! divided by $$n^{n + 1/2}e^{-n}$$. You want to show that uₙ goes to a limit. Compare neighbours:

$$\ln u_n - \ln u_{n+1} = \left(n + \tfrac12\right)\ln\frac{n+1}{n} - 1$$

This is the sliver number n. How large is it? In lesson 11.5 you had a fast series for logarithms. With y = 1/(2n + 1) you get (1 + y)/(1 − y) = (n + 1)/n, and

$$\ln\frac{n+1}{n} = 2\left(y + \frac{y^3}{3} + \frac{y^5}{5} + \dots\right)$$

And n + ½ is 1/(2y). Multiply, and the 1 cancels. The sliver is

$$\frac{y^2}{3} + \frac{y^4}{5} + \frac{y^6}{7} + \dots$$

It is positive, so uₙ *falls*. And with 3 in place of 5, 7, … and the geometric cap it is smaller than

$$\begin{aligned} & \frac{1}{3}\cdot\frac{y^2}{1 - y^2} = \frac{1}{12\,n(n+1)} \\[4pt] &\quad = \frac{1}{12}\left(\frac1n - \frac1{n+1}\right) \end{aligned}$$

(Work it out: 1/y² − 1 = (2n + 1)² − 1 = 4n(n + 1).) Now add up all slivers from n on. On the right side everything cancels except the first piece. So from n on, ln uₙ can fall by less than 1/(12n) altogether. A sequence that falls and has a floor goes to a limit (lesson 8.9). Call it C. It is not 0, because ln u₁ = 1, and from there the logarithm falls by less than 1/12. So

$$\begin{aligned} & n! = C\,\sqrt n\left(\frac ne\right)^n e^{r_n} \\[4pt] & 0 < r_n < \frac{1}{12n} \end{aligned}$$

That is already the whole formula, with a guarantee. Only C is missing.

**The constant is √(2π).** Write the chance Pₙ as a product:

$$P_n = \frac{1 \cdot 3 \cdot 5 \cdots (2n - 1)}{2 \cdot 4 \cdot 6 \cdots 2n}$$

Square it, multiply by 2n + 1, and sort the factors into pairs. You get exactly one divided by Wallis' product Wₙ of lesson 10.7. That goes to π/2. So Pₙ² · (2n + 1) → 2/π.

On the other side put in the formula for (2n)! and for n!. The powers of 2n/e and n/e leave 4ⁿ, which cancels:

$$P_n = \frac{C\sqrt{2n}}{C^2\,n}\;e^{r_{2n} - 2r_n}$$

Square it and multiply by 2n + 1. The exponent goes to 0, and the limit is 4/C². So 4/C² = 2/π, and C² = 2π.

**The hill.** That the standard bell has the area 2.5066 = √(2π) follows now from both roads together: the hill gives n! ≈ (n/e)ⁿ · √n · (area of the bell), and the slivers give the same with C. Stage 13 will find this area directly, in two lines, with a trick in the plane.

**The useful series.** For every u ≥ 0 and every m

$$\begin{aligned} \frac{1}{1+u} &= 1 - u + u^2 - \dots \\[4pt] &\quad + (-u)^{m-1} + \frac{(-u)^m}{1 + u} \end{aligned}$$

Put in u = t/x, multiply by $$e^{-t}$$, and integrate. The last piece has the sign of (−1)ᵐ, and its size is below the integral of $$t^m e^{-t}/x^m$$. That is m!/xᵐ, the next term.

<div class="callout callout-tip" markdown="1">
**Rebuild, do not memorise.** Think of the hill tⁿe⁻ᵗ. Its top is at n, its height is (n/e)ⁿ, its width is √n, and the bell brings 2.5066 = √(2π). If you only need the logarithm, take the area under ln x: n ln n − n. For a series without an end, look at the terms: go on while they fall, stop before they rise, and take the smallest one as the guarantee.
</div>

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: How high must the siren sit?

Inside a dam sits a sensor that feels tremors. It takes ten values a second. Even on a quiet night its needle trembles a little, and this trembling has the shape of the bell. If a value climbs above a certain mark, a siren wakes the whole valley.

A false alarm is bad. People stop believing the siren. So the mark must be high. But if it is too high, the siren stays silent when it is needed. The mayor says: "Once in ten years it may cry for nothing. Not more often." Where does the mark go?

**Asked.** How many widths a of the bell must the mark lie above the middle, so that on average one value in ten years is above it by chance?

**Plan.** Count the values of ten years, N. The share of the bell to the right of a must be 1/N. That share is an integral without a formula. Lesson 10.6 gave bounds for it, and lesson 10.14 met it again. For a large a you can now make your own formula. After that you have to solve it for a.

**Work.** *The number of values.* 10 · 86,400 · 365.25 · 10 = 3.156 · 10⁹, and ln N = 21.872.

*The formula.* Start at the mark and look to the right. How fast does the bell fall there? Put x = a + t/a. Then

$$\frac{x^2}{2} = \frac{a^2}{2} + t + \frac{t^2}{2a^2}$$

So the tail has the height of the bell at a, then it falls like $$e^{-t}$$, and one more factor pushes it down a little:

$$\begin{aligned} & \int_a^\infty e^{-x^2/2}\,dx \\[4pt] &\quad = \frac{e^{-a^2/2}}{a}\int_0^\infty e^{-t}\,e^{-t^2/(2a^2)}\,dt \end{aligned}$$

In the last factor there is a small ratio, 1/a². Expand it, and use that the integral of $$t^k e^{-t}$$ is k!:

$$\begin{aligned} & 1 - \frac{2!}{2a^2} + \frac{4!}{8a^4} - \frac{6!}{48a^6} + \dots \\[4pt] &\quad = 1 - \frac{1}{a^2} + \frac{3}{a^4} - \frac{15}{a^6} + \dots \end{aligned}$$

That is the sum of lesson 10.6, and now you see where it comes from. Is the next term a guarantee here too? The alternating test does not help, because these terms do not go to 0. But look at one t, with u for t²/(2a²). For the short sums of $$e^{-u}$$ lesson 11.7 gives the miss: it is the next term, times a factor $$e^{-c}$$ between 0 and 1. So it has the sign of the next term and is smaller. That holds for every t, so it holds for the area, as in Step 2. For a = 4 the terms are 1, −0.0625, 0.0117, −0.0037, 0.0016, … The first four give 0.9456, and the true factor is 0.9466.

{% include figure.html name="st-alarm" caption="The right end of the bell, much enlarged, here with a mark at a = 2.5. Beyond the mark the bell falls almost like e to the minus t, where t counts steps of the length 1/a. The tail has nearly the same area as this simple curve." %}

*Solve for a.* You need 0.3989 · $$e^{-a^2/2}$$/a · (factor) = 1/N. Take logarithms, with 1/0.398942 = 2.5066:

$$\frac{a^2}{2} = 21.872 - \ln(2.5066\,a) + \ln(\text{factor})$$

The unknown stands on both sides. But on the right it stands inside a logarithm, and there it can hardly do any harm. So guess, put in, and repeat.

| round | what you take away | a²/2 | a |
| --- | --- | --- | --- |
| 1 | nothing | 21.872 | 6.61 |
| 2 | 2.808 | 19.064 | 6.175 |
| 3 | 2.739 | 19.133 | 6.186 |
| 4 | 2.741 + 0.024 | 19.107 | 6.182 |

In round 2 you take away ln(2.5066 · 6.61), with the a of round 1. In round 3 it is ln(2.5066 · 6.175). In round 4 it is ln(2.5066 · 6.186), and now the factor comes in as well. It is 1 − 1/6.186² + 3/6.186⁴ = 1 − 0.0261 + 0.0020 = 0.976, and its logarithm is −0.024. A computer finds 6.1818.

**Close.** The mark goes to 6.18 widths. How much does it matter? At 6.0 there would be three false alarms in ten years. At 6.5 it would be one in 79 years. *In the tail a small step changes everything*, and that is good news: you can make the siren much more reliable, and hardly less sensitive.

But look at what you have used. You believed that the bell is right at six widths. Nobody has checked this. To see one such value on a quiet night, you would have to wait for years. A truck on the dam, a flash of lightning, a mouse on the cable: such things are rare, and they do not follow the bell. In practice they decide how often the siren cries, not the formula. So real alarms ask for two or three sensors at the same time.

### Example 2: Your move. Which lamps are broken?

A city has 1,000 street lamps with the numbers 0 to 999. Every night a control box reports over a weak radio which of them are broken. Tonight it is 30.

You could send 30 numbers with ten bits each. That is 300 bits. Or one bit for every lamp, broken or not, and that is 1,000. What is the best that is possible?

- (a) How many different lists of 30 broken lamps are there? Write the number with factorials.
- (b) Take the logarithm and use only ln n! ≈ n ln n − n. With p = 0.03 for the broken share, show that you get n · H bits, where H depends on p alone.
- (c) Now add the roots, √(2πn) and so on. What changes?
- (d) For a small share there is a short rule: k · log₂(n/k) + 1.44k bits for k broken ones. Where does it come from, and how good is it here?
- (e) The list needs about 190 bits and not 300. Say in one sentence what the plain list sends for nothing.

<details class="check" markdown="1">
<summary>Part (a): counting the lists</summary>

You choose 30 of 1,000, and the order does not matter:

$$\binom{1000}{30} = \frac{1000!}{30!\;970!}$$

</details>

<details class="check" markdown="1">
<summary>Part (b): the main part</summary>

Write k = pn for the broken ones and qn for the others, with q = 1 − p. The three parts −n, +pn and +qn cancel. What remains is

$$n\ln n - pn\ln(pn) - qn\ln(qn)$$

Now ln(pn) = ln p + ln n. The parts with ln n cancel as well, because p + q = 1:

$$n\left(p\ln\frac1p + q\ln\frac1q\right)$$

In bits, with log₂ instead of ln, the bracket is H. For p = 0.03:

$$\begin{aligned} & 0.03 \cdot \log_2 33.33 + 0.97 \cdot \log_2 1.0309 \\[4pt] &\quad = 0.1518 + 0.0426 = 0.1944 \end{aligned}$$

So 194.4 bits. You have met this H in lesson 9.15, as the *entropy* of the shares p and q. Read it as the average surprise per lamp. And you see now why it turns up so often: it is what Stirling leaves over from a binomial coefficient.

</details>

<details class="check" markdown="1">
<summary>Part (c): the roots</summary>

√(2πn) stands above, √(2πpn) · √(2πqn) below. Together that is 1/√(2πnpq). In bits:

$$\begin{aligned} & -\tfrac12\log_2(2\pi \cdot 1000 \cdot 0.03 \cdot 0.97) \\[4pt] &\quad = -\tfrac12\log_2 182.8 = -3.76 \end{aligned}$$

194.4 − 3.8 = 190.6. (The exact value is 190.63.) So the main part was 2 per cent too large. For a large city it gets better and better: n · H grows with n, the correction only with its logarithm.

</details>

<details class="check" markdown="1">
<summary>Part (d): the short rule</summary>

The second half of H is q ln(1/q). For a small p that is about p, because −ln(1 − p) ≈ p. In bits it is 1.44p, and for n lamps 1.44k. Together:

$$\begin{aligned} & 30 \cdot \log_2 33.33 + 1.44 \cdot 30 \\[4pt] &\quad = 151.8 + 43.2 = 195.0 \end{aligned}$$

2 per cent too much. A good rule for a rough estimate, and it is never too small.

</details>

<details class="check" markdown="1">
<summary>Part (e): what is sent for nothing</summary>

The plain list sends an *order*, and nobody wants to know in which order the lamps are named. There are 30! orders, and log₂(30!) = 107.7. Take it away from 300, and 192.3 are left. The last 1.7 bits are there for two small reasons: no lamp comes twice, and ten bits could name 1,024 lamps.

With the playlist of lesson 10.13 it was the other way round. There the order was the message.

</details>

### Example 3: Off the usual path. When the main part cancels

A stadium has two gates, A and B. 1,000 fans come, and each of them takes one of the gates at random. A guard wonders: "How likely is it that exactly 500 come through each gate?"

**The wrong turn.** A student knows the answer in factorials, 1000!/(500!)² divided by 2¹⁰⁰⁰. They take the logarithm and use the formula that everybody quotes, ln n! ≈ n ln n − n:

$$\begin{aligned} \ln\binom{1000}{500} &\approx 1000\ln 1000 - 1000\ln 500 \\[4pt] &= 1000\ln 2 \end{aligned}$$

Take away the 1000 · ln 2 of the denominator. 0 is left. So the chance is e⁰ = 1. It is certain!

**What went wrong.** The logarithm was right to half a per cent. The true ln of the binomial coefficient is 689.5, and the estimate says 693.1. But the question was not about this logarithm. It was about the *difference* of two such numbers, and the main parts cancel exactly. All that is left is what the student had thrown away.

**How to notice.** The result is impossible, of course. But even without that: *before you drop something, look at whether the large parts will survive.* Whenever you subtract two nearly equal numbers, or divide two nearly equal factorials, the small terms are the answer.

{% include figure.html name="st-gates" caption="The chance of each number of fans at gate A. It is a bell again. The chance of exactly 500 is the height of the middle bar, and the root of 500π in the formula says how many bars share the whole chance." %}

**The right way.** Keep the root. Each factorial brings √(2πn), so

$$\frac{\sqrt{2\pi \cdot 1000}}{2\pi \cdot 500} = \frac{1}{\sqrt{500\,\pi}} = 0.02523$$

The exact chance is 0.025225. So it happens at one game in forty. And you see what kind of number that is. The fans spread over about √(500π) = 40 likely results, and the middle is one of them.

There is a rule behind this. For *how many bits, how many digits, which one is larger* you may use n ln n − n. For *how likely* you need the root as well.

## What people get wrong

**"The formula gets better, so the difference gets smaller."** At n = 10 Stirling's formula misses by 30,104. At n = 20 it misses by 10,000,000,000,000,000. The *quotient* goes to 1. *How to notice:* ask which of the two your problem needs. A probability needs the quotient, a sum of money needs the difference.

**~ is carried into an exponent.** n² + n ~ n² is true. But $$e^{n^2 + n}$$ is larger than $$e^{n^2}$$ by the factor $$e^n$$. *How to notice:* in an exponent the *difference* must go to 0, not the relative miss.

**~ is subtracted.** From f ~ g and h ~ k it does not follow that f − h ~ g − k. That was the mistake at the stadium. *How to notice:* the leading parts are equal.

**"More terms are better."** Not in a series of this kind. *How to notice:* write down the size of each term. If it is larger than the one before, you have gone too far, and the sum before was better.

**"It diverges, so it is worthless."** For x = 20 the diverging sum gave seven digits in a minute. And in lesson 11.5 a series that converges for every x, worked with seven digits, gave a negative number for $$e^{-12}$$. *How to notice:* "converges" is a statement about infinitely many terms. You will use five. Ask what five terms are worth.

**The letters in the log are mixed.** n ln n − n is in natural units. In bits it is n log₂ n − 1.44n, in decimal digits n log₁₀ n − 0.434n. *How to notice:* the −n must be divided by the same number as the ln n.

**The formula is used for a small factor.** In $$\tbinom{1000}{2}$$ there is a 2!, and Stirling is 4 per cent off there. For 0! it even gives 0. *How to notice:* look at the *smallest* factorial in the formula. If it is below about 10, take it as it is.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** You have taken one photo on each day of the year. Now you want to hang the 365 photos in one long row.

- (a) In how many orders can they hang? How many digits has this number?
- (b) Find its first two digits.
- (c) Find two digits more with the factor 1 + 1/(12n).

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 365! orders. In decimal digits the formula reads

$$n\log_{10}n - 0.4342945\,n + \tfrac12\log_{10}(2\pi n)$$

With n = 365 that is 935.23690 − 158.51749 + 1.68024 = 778.39965. So the number lies between 10⁷⁷⁸ and 10⁷⁷⁹. It has 779 digits.

(b) The digits are in the part behind the point: $$10^{0.39965} = 2.5099$$. (That is why you need so many places of the logarithm.) So it begins with 2.5.

(c) 1 + 1/4380 = 1.000228. And 2.5099 · 1.000228 = 2.5105. The last place is not safe, so take 2.510.

**Check.** A computer writes 365! with 779 digits, and they begin with 251041 ✓.

**Answer:** (a) 365!, with 779 digits. (b) 2.5. (c) 2.510 · 10⁷⁷⁸.

</details>

**2.** 100ⁿ grows by the factor 100 at each step. n! only gets the factor n. So at first n! is far behind. But later its factors are larger.

- (a) From which n on does n! *grow* faster than 100ⁿ? Is it larger there already?
- (b) Use the n equal factors n/e, and estimate where n! overtakes 100ⁿ.
- (c) Now use the root as well. Does it matter?
- (d) How far behind is n! at the worst place?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) From n = 101 on the new factor is above 100. But there n! is still very small beside 100ⁿ. All the factors before were below 100, and that must be made up for first.

(b) (n/e)ⁿ = 100ⁿ gives n = 100e = 271.8.

(c) The root helps n!. You need n · ln(n/271.8) + ½ ln(2πn) = 0. For n near 270 the second part is 3.72. So ln(n/271.8) = −3.72/270 = −0.0138, and n = 271.8 · 0.9863 = 268.1. The root moves the place by less than four. So the first n is 269.

(d) The worst place is n = 100. There

$$\frac{100!}{100^{100}} \approx \sqrt{200\pi}\;e^{-100} = 9.3 \cdot 10^{-43}$$

It is the smallest term of the handbook series once more, for a line of 100 minutes.

**Check.** A computer says: 268! is 0.917 times 100²⁶⁸, and 269! is 2.47 times 100²⁶⁹ ✓. The step from one to the other is the factor 2.69.

**Answer:** (a) From 101 on, but it is not larger yet. (b) About 272. (c) 269. (d) By the factor 9.3 · 10⁻⁴³.

</details>

**3.** Make your own formula for large n. Give the leading part and the first correction, and test it at n = 10 and n = 100.

- (a) √(n² + 6n) − n
- (b) 1/(n − 1)
- (c) n · ln(1 + 1/n)

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Take out n: n · (√(1 + 6/n) − 1). The root is 1 + 3/n − 36/(8n²) + … So you get 3 − 9/(2n). At first sight you see ∞ − ∞, and it becomes 3.

(b) Take out n: (1/n) · 1/(1 − 1/n) = 1/n + 1/n² + …

(c) ln(1 + u) = u − u²/2 + … with u = 1/n. So 1 − 1/(2n).

**Check.**

| | n | true | formula |
| --- | --- | --- | --- |
| (a) | 10 | 2.6491 | 2.55 |
| (a) | 100 | 2.9563 | 2.9550 |
| (b) | 10 | 0.11111 | 0.11 |
| (b) | 100 | 0.010101 | 0.0101 |
| (c) | 10 | 0.9531 | 0.95 |
| (c) | 100 | 0.995033 | 0.995 |

In each case ten times the n makes the relative miss about a hundred times smaller, because the first term left out is of the size 1/n² compared with the leading one ✓.

**Answer:** (a) 3 − 9/(2n). (b) 1/n + 1/n². (c) 1 − 1/(2n).

</details>

**4.** Use Laplace's method on the integral

$$\int_0^\infty t^6 e^{-2t}\,dt$$

- (a) Where is the top of the hill, and how high is it?
- (b) How wide is it? Look at the second derivative of the logarithm.
- (c) Estimate the area. Compare it with the exact value 6!/2⁷.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The logarithm is 6 ln t − 2t. Its slope 6/t − 2 is 0 at t = 3. The height is $$3^6 e^{-6} = 729 \cdot 0.0024788 = 1.8070$$.

(b) The second derivative is −6/t², at the top −⅔. Near the top the logarithm is lower by ½ · ⅔ · s² = s²/3. A bell with the width w has s²/(2w²) there. So w² = 1.5, and w = 1.2247.

(c) 1.8070 · 1.2247 · 2.5066 = 5.547. The exact value is 720/128 = 5.625. The estimate is too small by 1.4 per cent.

**Check.** Stirling's formula for 6! is too small by about 1/(12 · 6) = 1.4 per cent ✓. It is the same hill, only pushed together by the factor 2.

**Answer:** (a) At 3, height 1.807. (b) 1.225. (c) 5.547 instead of 5.625.

</details>

**5.** The railway has two more lines. One needs 20 minutes. The other is a shuttle of 2 minutes. The delay is the same as before.

- (a) Take x = 20 and the first four terms, as far as −3!/x³. Between which two numbers does F(20) lie, for sure?
- (b) How many terms do you take for F(20), if you want to be *sure* that the miss is below 0.00001?
- (c) From which whole number x on does the smallest term fall below 0.000005? Use 2.5066 · √x · $$e^{-x}$$.
- (d) For the shuttle a colleague adds up 60 terms, "to be on the safe side". What do you tell them?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 1 − 0.05 + 0.005 − 0.00075 = 0.95425. The next term is 24/160,000 = +0.00015. The miss has its sign and is smaller. So F(20) lies between 0.95425 and 0.95440.

(b) The next terms are 0.00015 · 5/20 = 0.0000375, then 0.0000375 · 6/20 = 0.00001125, then · 7/20 = 0.0000039. This last one is −7!/x⁷. So take the terms up to 6!/x⁶. These are seven terms. (In truth six terms already miss by only 0.0000084. But without the true value nobody can tell you that.)

(c) x = 14: 9.38 · 8.32 · 10⁻⁷ = 0.0000078. x = 15: 9.71 · 3.06 · 10⁻⁷ = 0.0000030. So from 15 on.

(d) For x = 2 the terms are 1, −0.5, 0.5, −0.75, 1.5, −3.75, … They grow from the fourth one on. The last of the 60 terms has 63 digits before the point. The best that you can say is: F(2) lies between 0.5 and 1. For a line so short the series is the wrong tool. Take Simpson's rule.

**Check.** F(20) = 0.954371 lies in the range of (a) ✓. The seven terms give 0.954374 ✓. F(2) = 0.7227 ✓.

**Answer:** (a) Between 0.95425 and 0.95440. (b) Seven. (c) From x = 15. (d) Do not add up more, use another method.

</details>

### In the wild

**6.** "Uncanny!" writes a newspaper. "The hospital had expected 36 births this week, and exactly 36 came." How uncanny is that?

If n events are expected on average, and each comes by itself without caring about the others, then the chance of *exactly* n is $$\tfrac{n^n e^{-n}}{n!}$$. (Stage 14 shows where this comes from.)

- (a) Find a short formula for it.
- (b) How likely are exactly 36 births? How often does this happen in a year?
- (c) What does the formula become with the next term?
- (d) A large clinic expects 144 births in four weeks. Is it more likely or less likely to hit the number exactly? By which factor?
- (e) Look at the picture of the hill in Step 3. What is this chance there?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The powers cancel, and only the root is left: 1/√(2πn).

(b) 1/√(72π) = 1/15.04 = 0.0665. That is one week in fifteen, or about 3.5 times a year. No other number is *more likely* (35 has the same chance), but all the same it does not come often.

(c) The factorial is larger by the factor 1 + 1/(12n), so the chance is smaller by it: (1 − 1/(12n))/√(2πn). For n = 36 that is 0.0665 · (1 − 1/432) = 0.0663.

(d) Less likely, by √(144/36) = 2. That is 0.033. The more you expect, the more numbers there are close by, and they all want their share.

(e) $$n^n e^{-n}$$ is the height of the hill, and n! is its area. So it is height/area, and that is 1 divided by (the width √n times 2.5066).

**Check.** Exactly: 0.066337 for n = 36 ✓.

**Answer:** (a) 1/√(2πn). (b) 0.0665, three or four times a year. (c) With the factor 1 − 1/(12n). (d) Half as likely. (e) Height divided by area.

</details>

**7.** A half-litre bottle holds about N = 10²² molecules of air. Each of them flies about at random. So at any moment it is in the left half or in the right half, like a coin toss. Why have you never noticed that there is more air on the left?

- (a) Show with ln n! ≈ n ln n − n: the chance of N/2 + d molecules on the left, divided by the chance of exactly N/2, is about $$e^{-2d^2/N}$$.
- (b) Test this with 100 coins, 60 heads against 50.
- (c) Which deviation d is quite normal? Take the one where the chance has fallen to $$e^{-1/2}$$. Which share is that of the N/2 molecules that belong on one side?
- (d) How likely is it that the left half holds one thousandth more than its N/2 molecules, compared with exactly N/2?
- (e) In which bottle would you notice it?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Let m = N/2. The quotient of the binomial coefficients is m! · m!/((m + d)! (m − d)!). Its logarithm is

$$\begin{aligned} & -(m + d)\ln\left(1 + \frac dm\right) \\[4pt] &\quad - (m - d)\ln\left(1 - \frac dm\right) \end{aligned}$$

Take ln(1 + u) ≈ u − u²/2. The first part gives −(d + d²/(2m)), the second one +(d − d²/(2m)), up to higher terms. Together −d²/m = −2d²/N. (The roots differ only by a factor near 1, as long as d is small beside m.)

(b) d = 10, N = 100: $$e^{-2} = 0.1353$$. Exact: 0.1362.

(c) 2d²/N = ½ gives d = √N/2 = 5 · 10¹⁰. Beside the 5 · 10²¹ molecules of one half that is one part in 10¹¹. No instrument in your kitchen can see it.

(d) d = 10⁻³ · 5 · 10²¹ = 5 · 10¹⁸. The exponent is −2 · 25 · 10³⁶/10²² = −5 · 10¹⁵. As a decimal number the chance is 0.000…, with two million billion zeros. It does not happen.

(e) In a tiny one. With N = 100 molecules, d = 5 is normal, and that is one tenth of a half. The law of the gas is not a command to the molecules. It is Stirling's formula with a large N.

**Check.** In (c) and (d) the share d/m counts, and the exponent is −(share)² · N/2. For the share 10⁻¹¹ that is −10⁻²² · 10²²/2 = −½ ✓.

**Answer:** (c) 5 · 10¹⁰, one part in 10¹¹. (d) $$e^{-5 \cdot 10^{15}}$$. (e) In one with a few hundred molecules.

</details>

**8.** A small cinema has three exits. After the film 30 people leave, and each takes one of the exits at random.

- (a) How likely is it that exactly 10 come out of each? Write it with factorials.
- (b) Make a formula for 3n people. The powers must cancel.
- (c) How far is it off at n = 10? Explain this with the terms 1/(12n).
- (d) With two exits the chance of an even split falls like 1/√n, with three like 1/n. What will it be with four, and why?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 30!/(10!)³ divided by 3³⁰. By machine: 0.02696.

(b) The main parts are (3n/e)³ⁿ above, (n/e)³ⁿ below. Their quotient is 3³ⁿ, and it cancels with the number of all possibilities. The roots stay:

$$\frac{\sqrt{2\pi \cdot 3n}}{(2\pi n)^{3/2}} = \frac{\sqrt3}{2\pi n}$$

For n = 10 that is 0.02757.

(c) 2.2 per cent too large. The terms 1/(12n) give the exponent

$$\frac{1}{36n} - \frac{3}{12n} = -\frac{2}{9n}$$

At n = 10 that is −0.022 ✓. The small factorials are below, there are three of them, and each is a little larger than Stirling says.

(d) Like $$1/n^{3/2}$$. Each exit brings one factorial below, with a factor 1/√n. The factorial above brings one √n. So for r exits you get the power (r − 1)/2. In other words: the numbers at r − 1 exits are free, each is spread over about √n values, and all of them must hit the middle.

**Check.** For four exits and 40 people the same way gives $$2/(2\pi n)^{3/2} = 0.0040$$, and the exact value is 0.0039 ✓.

**Answer:** (a) 0.02696. (b) √3/(2πn). (c) 2.2 per cent, from −2/(9n). (d) Like $$n^{-3/2}$$.

</details>

**9.** A program stores how 1,000 folders lie inside each other. It writes a row of brackets: "(" when a folder opens, ")" when it closes. That is 2 bits for each folder, 2,000 bits in all. A colleague says: "Most rows of 2,000 brackets make no sense, like ")(" at the start. A clever code numbers only the rows that make sense. That must save an awful lot."

The number of sensible rows for n folders is

$$\frac{1}{n+1}\binom{2n}{n}$$

- (a) Check this for n = 3 by writing down all rows.
- (b) Find a formula for the bits, for large n.
- (c) How much does the clever code save for 1,000 folders?
- (d) Your colleague was right that *most* rows make no sense. How large is the sensible share? Why does it save so little all the same?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) ((())), (()()), (())(), ()(()), ()()(). That is five, and 20/4 = 5 ✓.

(b) The binomial coefficient is about 4ⁿ/√(πn). Divided by n:

$$\frac{4^n}{\sqrt\pi\;n^{3/2}}$$

In bits: 2n − 1.5 log₂ n − 0.83.

(c) 2,000 − 14.95 − 0.83 = 1,984.2 bits. So it saves 16 bits of 2,000. That is not worth a single line of code.

(d) The share is 1/(√π · $$1000^{1.5}$$) = 0.000018, one row in 56,000. That is few. But a factor of 56,000 is only 16 bits. *What is a large factor for a number is a small step for its logarithm.* This is the table of Step 6 again.

**Check.** For n = 10 there are 16,796 rows, and that is 14.04 bits. The formula says 20 − 4.98 − 0.83 = 14.19 ✓.

**Answer:** (b) 2n − 1.5 log₂ n − 0.83. (c) 16 bits. (d) One in 56,000, and that is only 16 bits.

</details>

**10.** The strength of a small lamp with a lens is often given as $$(\cos\theta)^m$$, where θ is the angle from its axis. The data sheet does not give m. It says: "Half strength at 10°."

- (a) Find m.
- (b) Near the axis this is a bell. How wide is it, in radians and in degrees?
- (c) How much light goes out in all? Take a flat fan, and add up over all angles with Laplace's method.
- (d) Which share of it stays within 10° of the axis? You may use that the bell holds 76.0 per cent of its area within 1.174 widths of the middle.
- (e) A bare lamp without a lens has m = 1. Then the exact sum is 2. What does your formula give, and why is it so bad?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$(\cos 10^\circ)^m = \tfrac12$$, so m = 0.69315/0.015309 = 45.3. (−ln cos 10° = 0.015309.)

(b) ln cos θ ≈ −θ²/2. So the strength is about $$e^{-m\theta^2/2}$$, and the width is 1/√m = 0.1486. That is 8.5°.

(c) The height is 1. So 1 · 0.1486 · 2.5066 = 0.3725.

(d) 10° = 0.17453, and 0.17453/0.14861 = 1.174 widths. So about 76 per cent.

(e) 2.5066 instead of 2, that is 25 per cent too much. For m = 1 the hill is not narrow. It is as wide as the whole range, and at 90° it ends, where the bell still goes on. The method lives on m being large.

{% include figure.html name="st-lamp" caption="The strength of the lamp for m = 45.3 and for m = 1, each with its bell. The narrow hill and its bell can hardly be told apart. The wide one leaves its bell and ends at 90 degrees." %}

**Check.** Adding up by machine gives 0.3705 for (c) and 76.4 per cent for (d) ✓. The formula is 0.55 per cent too large. That fits a correction of the size 1/(4m).

**Answer:** (a) 45.3. (b) 0.149, or 8.5°. (c) 0.3725. (d) 76 per cent. (e) 2.51, because the hill is as wide as the range.

</details>

### Stretch

**11.** Sharpen the formula for the coins, Pₙ ≈ 1/√(πn). Lesson 8.6 saw that it comes out a little too large. By how much?

- (a) Put the terms 1/(12n) into it. Show that Pₙ ≈ (1 − 1/(8n))/√(πn).
- (b) How likely are exactly 50 heads in 100 tosses? Use both formulas.
- (c) From which number of tosses on is an even split less likely than 1 per cent?
- (d) Turn it into a guarantee. You know that rₙ lies between 0 and 1/(12n). Between which two bounds does Pₙ lie, for sure?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The exact form is $$P_n = e^{r_{2n} - 2r_n}/\sqrt{\pi n}$$. With r ≈ 1/(12n) the exponent is

$$\frac{1}{24n} - \frac{2}{12n} = \frac{1 - 4}{24n} = -\frac{1}{8n}$$

(b) n = 50. 1/√(50π) = 0.079788. Times 1 − 1/400: 0.079589.

(c) 1/√(πn) < 0.01 means πn > 10,000, so n > 3,183. That is about 6,370 tosses.

(d) The largest exponent is 1/(24n) − 0, the smallest 0 − 2/(12n). So

$$\frac{e^{-1/(6n)}}{\sqrt{\pi n}} < P_n < \frac{e^{1/(24n)}}{\sqrt{\pi n}}$$

**Check.** The exact chance of 50 heads is 0.0795892 ✓. And for n = 5 the formula of (a) gives 0.24601, while 252/1024 = 0.24609 ✓.

**Answer:** (b) 0.07979 and 0.07959. (c) From about 6,370 tosses. (d) Between $$e^{-1/(6n)}$$ and $$e^{1/(24n)}$$ times 1/√(πn).

</details>

**12.** Lesson 10.13 found $$H_n \approx \ln n + \gamma + \tfrac{1}{2n}$$ for the sum 1 + ½ + ⅓ + … + 1/n. Now find Euler's constant γ to eight places with a pocket calculator.

- (a) Between p and p + 1 replace 1/x by a straight line. How large is the sliver? How large are all slivers from n on together?
- (b) Show that $$H_n \approx \ln n + \gamma + \tfrac{1}{2n} - \tfrac{1}{12n^2}$$.
- (c) The next term is +1/(120n⁴). Take H₁₀ = 2.928968254 and ln 10 = 2.302585093, and find γ.
- (d) How large an n would you need with the short formula of lesson 10.13, for the same accuracy?
- (e) This series does not converge either. Why does that not matter here?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The curve bends upward, with the second derivative 2/x³. So the line lies above it, and the sliver is about 2/(12p³) = 1/(6p³). From n on, all together:

$$\int_n^\infty\frac{dp}{6p^3} = \frac{1}{12n^2}$$

(b) The sum with straight lines from 1 to n is Hₙ − ½ − 1/(2n). It is larger than ln n by the slivers *before* n. That is all slivers, S, without those from n on:

$$H_n - \frac12 - \frac{1}{2n} = \ln n + S - \frac{1}{12n^2}$$

For n → ∞ you see that γ = ½ + S.

(c) γ ≈ Hₙ − ln n − 1/(2n) + 1/(12n²) − 1/(120n⁴):

$$\begin{aligned} & 2.928968254 - 2.302585093 - 0.05 \\[4pt] &\quad + 0.000833333 - 0.000000833 \\[4pt] &\quad = 0.577215661 \end{aligned}$$

(d) The true value is 0.5772156649. The miss is 0.000000004. The short formula misses by 1/(12n²). So 12n² must be 250,000,000, and that gives n = 4,564. You would have to add up 4,564 fractions, each with more than ten digits, instead of ten.

(e) With n = 10 the terms fall for a long time before they grow. You stop after four of them, at 0.0000008, far before the turn.

**Check.** The next term of the series is 1/(252n⁶) = 0.000000004 ✓. That is the miss.

**Answer:** (a) 1/(6p³), together 1/(12n²). (c) 0.57721566. (d) About 4,600. (e) You stop long before the terms grow.

</details>

**13.** You have stopped the handbook sum F(x) before its smallest term, and you are sure of the miss. Can you get still more out of it? After the terms 0 to m − 1 the exact rest is

$$R_m = \frac{(-1)^m}{x^m}\int_0^\infty\frac{t^m e^{-t}}{1 + t/x}\,dt$$

Look at it closely.

- (a) Show that this is the exact rest.
- (b) Take m = x, a large whole number. Where is the hill of $$t^m e^{-t}$$? What is 1/(1 + t/x) there?
- (c) So how large is the rest, compared with the next term? Make a rule.
- (d) Try the rule at x = 5 and x = 10. The true values are 0.852111 and 0.915633.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) This is the last piece of the exact geometric sum, with u = t/x, multiplied by $$e^{-t}$$ and integrated.

(b) The top is at t = m = x. There 1/(1 + t/x) = ½. And the hill is narrow. Its width is √x, small beside x. So in the whole region that counts, the fraction is close to ½.

(c) The rest is about *half of the next term*. The rule: stop before the smallest term, and then add half of it.

(d) x = 5. The terms 0 to 4 give 0.8704. The next one is −0.0384. Half of it: 0.8704 − 0.0192 = 0.8512. The miss is 0.0009, where it was 0.018 before.

x = 10. The terms 0 to 9 give 0.915456. The next one is +0.000363. Half of it: 0.9154563 + 0.0001814 = 0.9156377. The miss is 0.0000044, where it was 0.00018.

You have won one or two digits, for nothing. The series that does not converge had more to say than its terms.

**Check.** The rest divided by the next term is 0.476 for x = 5 and 0.488 for x = 10. That goes to ½ as x grows ✓, about like ½ − 1/(8x).

**Answer:** (b) At t = x, and there it is ½. (c) Half of the next term. (d) 0.8512 and 0.915638.

</details>

## In a paper

Herbert Robbins, "A Remark on Stirling's Formula", American Mathematical Monthly 62 (1955), pages 26 to 29.

You know this author. The stepwise search of lesson 11.1 is by him and Sutton Monro. This paper has four small pages, and one sentence says what it wants. It writes

$$n! = \sqrt{2\pi}\;n^{n + 1/2}\,e^{-n} \cdot e^{r_n}$$

and shows that

$$\frac{1}{12n + 1} < r_n < \frac{1}{12n}$$

That is our formula of Step 5, with a guarantee on *both* sides. Why does anybody need the left side? Because factorials stand above and below. In a binomial coefficient you divide by two of them. To be sure that the quotient is not too large, you must know that the divisors are not too *small*. The author says how things stood before:

> The usual textbook proofs replace the first inequality in (2) by the weaker inequality 0 < rₙ

or by 1/(12n + 6). And in a footnote he says, with rare honesty, how much of the paper is his own:

> The only novelty of the present note is the inequality (7) which permits the first part of the estimate (2).

**The picture.** log(n!) is a sum of logarithms, and he looks at one of them as an area. The bar over the piece from p to p + 1, with the height log(p + 1), is cut

> into a curvilinear area, a triangle, and a small sliver

{% include figure.html name="st-paper" caption="One bar, as the paper cuts it. The area under the curve, plus the triangle above the straight line, is larger than the bar by the sliver between the line and the curve. The bend is exaggerated." %}

The curved areas give n log n − n + 1. The triangles, pushed together, give ½ log n. That is the half bar. So all that is left to do is to add up slivers, and here he has the same series as we had, with y = 1/(2p + 1):

$$\varepsilon_p = \frac{y^2}{3} + \frac{y^4}{5} + \frac{y^6}{7} + \dots$$

*From above* he puts 3 in place of 5, 7, … and uses the geometric cap. You did that. *From below* comes the new idea, his inequality (7). Put 9 in place of 5, then 27 in place of 7, then 81 in place of 9. Then every term gets smaller, and again you have a geometric series, now with the ratio y²/3:

$$\begin{aligned} \varepsilon_p &> \frac{y^2}{3} + \frac{y^4}{9} + \frac{y^6}{27} + \dots \\[4pt] &= \frac{1}{3(2p + 1)^2 - 1} \end{aligned}$$

And this is larger than

$$\frac{1}{12}\left(\frac{1}{p + \frac1{12}} - \frac{1}{p + 1 + \frac1{12}}\right)$$

Why such a strange thing? Because it *telescopes*. When you add it up from n on, only the first piece is left, and that is 1/(12n + 1).

**Work it.** (a) Check the last step: multiply out both denominators and compare. (b) Between which two whole numbers must 10! lie? Take 3,598,695.62 for the formula without the last factor. (c) How far are the two bounds of rₙ apart? How many digits of 1000! are you sure of? (d) How likely are exactly 50 heads in 100 tosses? Give two bounds. Watch which bound belongs to which factorial. (e) The 1 in 12n + 1 looks like a round number. Put p + a in place of p + 1/12. How small may a be, so that the step in (a) still works for every p ≥ 1?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) On the left 3(4p² + 4p + 1) − 1 = 12p² + 12p + 2. On the right the bracket is 1/((p + 1/12)(p + 13/12)), so the denominator is 12p² + 14p + 13/12. The left one is smaller if 2 < 2p + 13/12, so if p > 11/24. That is true from p = 1 on ✓.

(b) $$e^{1/121} = 1.0082987$$ and $$e^{1/120} = 1.0083682$$. So 10! lies between 3,628,560 and 3,628,811. (It is 3,628,800, near the upper end.)

(c) 1/(12n) − 1/(12n + 1) = 1/(12n(12n + 1)), about 1/(144n²). For n = 1,000 that is 7 · 10⁻⁹. So eight digits of a number with 2,568 digits are sure.

(d) P is $$e^{r_{100} - 2r_{50}}/\sqrt{50\pi}$$. For the upper bound take r₁₀₀ as large and r₅₀ as small as possible: 1/1200 − 2/601 = −0.0024945. For the lower one 1/1201 − 2/600 = −0.0025007. With 0.07978846 in front, P lies between 0.0795891 and 0.0795897. The truth is 0.0795892 ✓.

(e) 12(p + a)(p + 1 + a) must be at least 12p² + 12p + 2. That gives 24ap + 12a² + 12a ≥ 2. The worst p is 1: 12a² + 36a ≥ 2, so a ≥ 0.0546. Then 12a = 0.655. So the same proof even gives 1/(12n + 0.66). The author took the round number. It is good enough, and one can remember it.

</details>

**What he leaves to you.** The proof shows that there is a constant C, and by the two bounds it lies between $$e^{11/12} = 2.501$$ and $$e^{12/13} = 2.517$$. Think about this for a moment. Without any circle, only by adding up slivers, you know that √(2π) is 2.51 to within one per cent. And then he writes that C

> may be shown by one of the usual methods to have the value √(2π). This completes the proof.

You will often meet such sentences. *Usual* is what the readers of this journal have seen in their studies. Step 4 of this lesson was one of the usual methods. If you do not know any, that is not your fault, but then the proof is not complete *for you*, and you have to look for the missing part.

**Which bound is the better one?** The series of Step 5 says rₙ = 1/(12n) − 1/(360n³) + … So the truth lies much closer to the upper bound. For n = 10 it is 0.0083306, and the bounds are 0.0082645 and 0.0083333. The old upper bound was nearly perfect already. What was missing was a *simple* lower bound that is good enough. That is a typical small paper: nobody learns a new fact, but from now on everybody can quote one line.

**Four things for a reader.** *First,* look for the sentence that says what is new. Here it stands in a footnote. *Second,* if something is replaced by something strange, ask what happens when it is added up. Telescoping is the reason in very many proofs. *Third,* test an inequality at the smallest n, where it is most likely to break. *Fourth,* do not let "by the usual methods" pass without knowing one of them.

## In code

Optional. Nothing later depends on it.

Lesson 10.13 said that the order of 1,000 songs fits into 8,530 bits. But it did not show how. How do you turn an order into one single number, and back?

For the first song write down its place in the list, from 0 to 999. Then take it out of the list. The second song has a place from 0 to 998, and so on. These places are the digits of the number, in a system in which every digit has another base. (Python has no trouble with numbers of 2,568 digits.) The program compares three ways to store the order: ten bits for every song, fewer bits as soon as fewer songs are left, and one number for everything.

```python
"""Store the order of a thousand songs as one single number."""
from math import e, factorial, log2, pi
from random import Random


def estimate(n):
    """Return log2(n!) from Stirling's formula."""
    return n * log2(n) - n * log2(e) + log2(n) / 2 + log2(2 * pi) / 2


def pack(order):
    """Turn an order of the numbers 0 to n - 1 into one number."""
    left = sorted(order)
    number = 0
    for song in order:
        place = left.index(song)
        number = number * len(left) + place
        del left[place]
    return number


def unpack(number, n):
    """Turn the number back into the order."""
    places = []
    for size in range(1, n + 1):
        number, place = divmod(number, size)
        places.append(place)
    left = list(range(n))
    return [left.pop(place) for place in reversed(places)]


if __name__ == "__main__":
    print("A small one:", [3, 0, 4, 1, 2], "becomes", pack([3, 0, 4, 1, 2]))
    print("and back:   ", unpack(pack([3, 0, 4, 1, 2]), 5))

    print()
    print("songs   the same   fewer later   one number   Stirling")
    for n in (10, 100, 1000, 10_000):
        same = n * (n - 1).bit_length()
        fewer = sum((k - 1).bit_length() for k in range(1, n + 1))
        best = (factorial(n) - 1).bit_length()
        print(f"{n:5} {same:10} {fewer:13} {best:12} {estimate(n):10.2f}")

    print()
    order = list(range(1000))
    Random(1).shuffle(order)
    number = pack(order)
    print("Today's order begins with", order[:5])
    print("Its number has", number.bit_length(), "bits")
    print("Read back correctly:", unpack(number, 1000) == order)
```

```text
A small one: [3, 0, 4, 1, 2] becomes 76
and back:    [3, 0, 4, 1, 2]

songs   the same   fewer later   one number   Stirling
   10         40            25           22      21.78
  100        700           573          525     524.76
 1000      10000          8977         8530    8529.40
10000     140000        123617       118459  118458.14

Today's order begins with [852, 836, 280, 575, 208]
Its number has 8530 bits
Read back correctly: True
```

Follow the small one by hand. The places are 3, 0, 2, 0, 0. So the number is ((3 · 4 + 0) · 3 + 2) · 2 + 0 = 76. The last song brings no digit, for it has no choice.

In the table Stirling's formula is never wrong. You only have to round up. For 10,000 songs one number saves more than two bits for each song.

**Your turn.** Now send the broken lamps of Example 2. Here the order does not matter. Write a function that turns a list of k lamps into a number from 0 to $$\tbinom nk - 1$$, and one that turns it back. A hint: sort the lamps, c₁ < c₂ < c₃ < …, and add up $$\tbinom{c_1}{1} + \tbinom{c_2}{2} + \tbinom{c_3}{3} + \dots$$ First try it with all lists of 2 out of 4.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.


from math import comb


def pack_list(lamps):
    """Turn a list of different numbers into one number."""
    return sum(comb(lamp, i) for i, lamp in enumerate(sorted(lamps), 1))


def unpack_list(number, count, n):
    """Turn the number back into the sorted list."""
    lamps = []
    lamp = n - 1
    for i in range(count, 0, -1):
        while comb(lamp, i) > number:
            lamp -= 1
        number -= comb(lamp, i)
        lamps.append(lamp)
    return lamps[::-1]


print("Lists of 2 out of 4:")
for number in range(comb(4, 2)):
    print(number, unpack_list(number, 2, 4))

broken = sorted(Random(2).sample(range(1000), 30))
number = pack_list(broken)
print("Tonight:", broken[:6], "and 24 more")
print("Bits:", number.bit_length(), "of", comb(1000, 30).bit_length())
print("Read correctly:", unpack_list(number, 30, 1000) == broken)
```

```text
Lists of 2 out of 4:
0 [0, 1]
1 [0, 2]
2 [1, 2]
3 [0, 3]
4 [1, 3]
5 [2, 3]
Tonight: [36, 57, 86, 93, 162, 173] and 24 more
Bits: 190 of 191
Read correctly: True
```

The six lists get the numbers 0 to 5, each exactly once. Why does this work? Look at the largest lamp. All lists whose largest lamp is *below* c₃ come first, and there are $$\tbinom{c_3}{3}$$ of them. After that the same question is asked for the rest of the list. On the way back you look for the largest lamp whose coefficient still fits.

The longest message has 191 bits, as Example 2 said: 190.6, rounded up. A smaller number may do with fewer bits. But the control box has to send all 191. Otherwise the receiver does not know where the message ends. And one thing is still missing. The receiver must know that it is 30 lamps tonight, for `unpack_list` asks for it, and tomorrow it may be 28. So the box first sends the number of broken lamps, and that costs ten bits more. The plain list needs them too.

</details>
