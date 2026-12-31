---
title: "The Second Derivative"
description: "The derivative of the derivative says how a rate is itself changing. You learn to compute it and to read its units, to tell the four ways in which a quantity can move, to see it in a graph as the direction of the bend, to find the points of inflection where the bend turns over, to read it as acceleration and to feel it, to take it from a table of readings and to know when noise makes that worthless, to replace a curve by the parabola that fits it best, and the cases in which a second derivative of zero, a second derivative of the wrong scale or a bent-looking picture leads you astray."
level: Intermediate
time: 3 h
math: true
prereqs:
  - /math/differential-calculus/the-derivative-as-a-function/
  - /math/differential-calculus/products-and-quotients/
  - /math/differential-calculus/the-chain-rule/
  - /math/differential-calculus/exponentials-and-logarithms/
  - /math/differential-calculus/linear-approximation-and-error-propagation/
next:
  - /math/differential-calculus/maxima-and-minima/
---

## The problem

A town starts a vaccination campaign. Its aim is that 70 per cent of the adults have had a first dose by the end of week 10. Every Monday the health office counts the share that has been reached.

| end of week | share so far | gained in the week |
| --- | --- | --- |
| 0 | 4 | |
| 1 | 10 | 6 |
| 2 | 19 | 9 |
| 3 | 31 | 12 |
| 4 | 42 | 11 |
| 5 | 50 | 8 |
| 6 | 55 | 5 |

All numbers are per cent of the adults. With the table goes a forecast, and the office makes it in the way that everybody would. It takes what is still missing, divides by the gain of the latest week, and gets the number of weeks to go. Here are the reports after weeks 3 to 6. The last column is the week in which the 70 per cent would be reached.

| report | missing | gain | to go | done in |
| --- | --- | --- | --- | --- |
| 3 | 39 | 12 | 3.25 | 6.25 |
| 4 | 28 | 11 | 2.55 | 6.55 |
| 5 | 20 | 8 | 2.50 | 7.50 |
| 6 | 15 | 5 | 3.00 | 9.00 |

Four reports in a row said the same thing: we are on course. The share had risen every week, the date was always before week 10, and the target was always about three weeks away.

A nurse who helps with the count is uneasy. Something that is three weeks away should be two weeks away a week later. She adds one more column, the change of the gain from week to week: +3, +3, −1, −3, −3. Then she does her own forecast. If the gain goes on falling by 3 a week, the next gains are 2 and then nothing. The share would stop at 57.

{% include figure.html name="sec-campaign" caption="Left: the share that has been reached, with the four forecasts drawn as straight lines, each from its own Monday with the gain of the week before. Each line is less steep than the one before it, and the date moves away. The dashed curve is the nurse's forecast after week 6. Right: the gain of each week. It has been falling since week 4, while the share itself has never fallen." %}

The office had looked at the share and at the gain. Both were positive every week. What told the story was a third number, and in week 4, with 42 per cent reached and two good reports still to come, it had already changed its sign.

**What exactly is that third number, how do you find it for a formula, a graph or a table, and what can it tell you that the value and the rate cannot?**

## Building the idea

### Step 1: The rate of a rate

Lesson 9.2 made the derivative into a function of its own: at every place x it gives the slope $$f'(x)$$ of the curve f there. A function can be differentiated. The derivative of the derivative is the **second derivative** of f, written $$f''$$ and read "f double prime".

$$f''(x) = \lim_{h \to 0} \frac{f'(x + h) - f'(x)}{h}$$

It answers the question *how fast is the rate changing here?* The derivative $$f'$$ is then called the first derivative when the two have to be kept apart.

There is nothing new to learn for computing it. Differentiate, tidy up, differentiate again.

| f | f′ | f″ |
| --- | --- | --- |
| $$x^3 - 6x^2 + 9x$$ | $$3x^2 - 12x + 9$$ | $$6x - 12$$ |
| $$x^n$$ | $$n\,x^{n-1}$$ | $$n(n-1)\,x^{n-2}$$ |
| $$e^{kx}$$ | $$k\,e^{kx}$$ | $$k^2 e^{kx}$$ |
| $$\ln x$$ | $$\tfrac1x$$ | $$-\tfrac{1}{x^2}$$ |
| $$\sin \omega t$$ | $$\omega \cos \omega t$$ | $$-\omega^2 \sin \omega t$$ |
| $$5x + 2$$ | $$5$$ | $$0$$ |

The last row is worth a look. A straight line has a rate, and the rate never changes. Its second derivative is 0 everywhere. Whatever the second derivative measures, a straight line has none of it.

**Units.** The first derivative has the unit of the output divided by the unit of the input. The second derivative divides by the unit of the input once more. A position in metres gives a speed in metres per second and then metres per second, per second, which is written m/s². The nurse's third number is in per cent per week, per week.

Take the two power stations of lesson 9.1. Station A burns fuel for $$C_A(P) = 900 + 16P + 0.06P^2$$ dollars in an hour when it delivers P megawatts, and station B for $$C_B(P) = 3600 + 22P + 0.02P^2$$.

$$C_A'(P) = 16 + 0.12P \qquad C_A''(P) = 0.12$$

The first derivative is the price of one more megawatt. The second derivative is 0.12 dollars per megawatt, per megawatt: **with every megawatt that the station delivers, the next one gets 12 cents dearer.** For station B the number is 0.04, so its next megawatt gets dearer three times more slowly. When you read a second derivative, put it into a sentence of this kind. *With every unit of the input, the rate changes by this much.*

The unit also carries a warning. Measured in hours instead of minutes, a rate is 60 times larger, and a second derivative is 3,600 times larger. No second derivative is large or small by itself.

**The other notation.** In the notation of Leibniz the derivative of y is $$\tfrac{dy}{dx}$$, and "take the derivative with respect to x" is the instruction $$\tfrac{d}{dx}$$. Carry out the instruction twice:

$$\frac{d}{dx}\!\left(\frac{dy}{dx}\right) = \frac{d^2 y}{dx^2}$$

The 2 stands behind the d on top and behind the x below, because on top the d was used twice and below the whole dx was. Read it "d two y by d x squared". In a paper you will meet all of these for the same thing: $$f''(x)$$, $$y''$$, $$\tfrac{d^2y}{dx^2}$$, and $$\ddot{y}$$ with two dots when the input is time.

Lesson 9.9 gave dy and dx separate meanings, so that $$\tfrac{dy}{dx}$$ is a true fraction. **That does not carry over.** The sign $$\tfrac{d^2y}{dx^2}$$ is one symbol for "differentiate twice" and must not be taken apart. A chain rule by cancelling fails for it, as Problem 13 of lesson 9.5 found out, and the section on where the formula comes from shows what stands in its place.

### Step 2: Four ways to move

A quantity can rise or fall. Its rate can rise or fall as well. That makes four combinations, and the two signs name them.

| f′ | f″ | what happens | in the campaign |
| --- | --- | --- | --- |
| + | + | rises, faster and faster | weeks 1 to 3 |
| + | − | rises, slower and slower | weeks 4 to 6 |
| − | − | falls, faster and faster | |
| − | + | falls, slower and slower | |

{% include figure.html name="sec-four" caption="The four ways to move. In each panel three short tangents show the slope early, in the middle and late. On the left the slope is getting larger from tangent to tangent, so the second derivative is positive: the fall gets gentler, and the rise gets steeper. On the right the slope is getting smaller: the rise gets gentler, and the fall gets steeper." %}

Look at the last two rows. They hold the most common mistake with second derivatives. "Falls, slower and slower" has a *positive* second derivative. A slope that goes from −5 to −3 to −1 is a rising slope, because −1 is greater than −5. So a positive second derivative does not mean "getting faster", and a negative one does not mean "slowing down". The sign of $$f''$$ says in which direction the rate moves along the number line. Whether that makes the motion faster or slower depends on which side of 0 the rate is.

> The size of the rate grows where $$f'$$ and $$f''$$ have the same sign, and it shrinks where their signs differ.

You can prove that in one line. The square of the rate grows exactly when its size grows, and by the chain rule the derivative of $$(f')^2$$ is $$2 f' f''$$. That product is positive when the signs agree.

**Decode a sentence.** Lesson 9.2 closed with a table of public sentences and asked of each which curve it is about. With a name for the third curve the table can go on. Three questions settle every such sentence: *What is f? What is the sign of f′? What is the sign of f″?*

| the sentence | f | f′ | f″ |
| --- | --- | --- | --- |
| "Prices are rising more slowly." | the price level | + | − |
| "The epidemic is past its peak of new cases." | all cases so far | + | − |
| "Unemployment is falling, but the fall is running out of steam." | the unemployed | − | + |
| "The glacier is losing ice at a growing rate." | the ice | − | − |
| "The forecast for growth was raised." | the output | not said | not said |

In the first two rows nothing has gone down that a household would notice. The prices are higher than last year, and the cases are still being added. In the fourth row the word "growing" belongs to a loss. The last row is about somebody's opinion of $$f'$$, and it says nothing about the sign of $$f''$$: the forecast can go up while the growth itself declines.

Now and then a sentence reaches one floor higher. "The rise of inflation is slowing down." Let f be the logarithm of the price level. By lesson 9.6 its slope $$f'$$ is the growth of the prices in per cent, and that is inflation. Inflation rises, so $$f'' > 0$$. That rise is slowing, so the derivative of $$f''$$ is negative. It is called the third derivative and written $$f'''$$. The sentence sounds like good news. It says that prices are rising, that they are rising faster and faster, and that the "faster and faster" has begun to ease.

### Step 3: The bend of a graph

On a graph the second derivative is something that you can see. Where $$f'' > 0$$, the slope increases from left to right. Read the curve as a road on a map and drive along it in that direction: you steer to the left all the time. Where $$f'' < 0$$, you steer to the right. Lesson 3.2 named the two shapes: a curve that bends upward like a bowl is **convex**, and a curve that bends downward like a dome is **concave**. Now the picture has a test.

> On an interval where $$f''$$ is positive, f is convex. On an interval where $$f''$$ is negative, f is concave.

(Some books call the first "concave up" and the second "concave down". In those books "concave" alone tells you nothing, so look for the second word.)

The bend has nothing to do with rising or falling. A bowl has a falling side and a rising side, and it is a bowl on both.

{% include figure.html name="sec-bend" caption="Left: a convex curve with three of its tangents and one of its chords. The curve lies above every tangent and, between the ends of the chord, below the chord. Right: a concave curve, where both are the other way round." %}

The picture shows two facts that make the bend useful. Both are proved below.

> **Tangents.** A convex curve lies above each of its tangents. A concave curve lies below them.
>
> **Chords.** Between two of its points a convex curve lies below the straight line that joins them. A concave curve lies above it.

**The tangent errs to a known side.** Lesson 9.5 priced a bond that pays 1,000 euros in ten years, $$P(r) = \tfrac{1000}{(1 + r)^{10}}$$, at an interest rate r of 3 per cent. The tangent there promised a loss of 72.24 euros if the rate goes up by a point and a gain of the same size if it goes down by a point. The truth was a loss of 68.53 and a gain of 76.25. For the owner both are better than the tangent said, and the second derivative tells why:

$$P''(r) = \frac{110{,}000}{(1 + r)^{12}} \qquad P''(0.03) = 77{,}152$$

It is positive for every r. The curve is convex, so it lies above the tangent on both sides. By lesson 9.9 the difference is about half the bend times the square of the step: $$\tfrac12 \cdot 77{,}152 \cdot 0.01^2 = 3.86$$ euros. The true differences are 3.71 and 4.01. People who trade bonds divide this number by the price, call the result the convexity of the bond, and are willing to pay for it.

**Diminishing returns.** The first bag of fertiliser on a poor field does a great deal, the fifth does little. The yield still rises with every bag, and each rise is smaller than the one before: $$f' > 0$$ and $$f'' < 0$$. Economists call that diminishing returns, and it is the reason why the last bit of anything is the expensive bit.

**The average of the values is not the value of the average.** This is the most useful thing that a bend can tell you, and it is often missed.

A field gives $$Y(w) = 2.4w - 0.2w^2$$ tonnes of wheat for each hectare when w hundred millimetres of rain fall in the season. The formula is good for w between 1 and 7. Two regions have the same average rain, 400 millimetres. In the first it falls every year. In the second, years with 200 and years with 600 millimetres take turns.

$$Y(4) = 6.4 \qquad Y(2) = 4.0 \qquad Y(6) = 7.2$$

The first region harvests 6.4 tonnes a year. The second harvests 4.0 and 7.2 in turn, on average 5.6. It has the same soil, the same seed and the same average rain, and an eighth less wheat. The good years do not make up for the bad ones, because the yield is concave: $$Y'' = -0.4$$.

{% include figure.html name="sec-rain" caption="The yield against the rain. The average of the two harvests lies on the chord, half-way between its ends. The harvest of a year with the average rain lies on the curve above. The gap between them is the cost of the ups and downs." %}

The average of two values lies on the chord, and the chord of a concave curve runs below it. So for every concave f, the average of the values is at most the value of the average. For a convex f it is at least that. The rule is called **Jensen's inequality**, and it holds for any number of values and for any weights, not only for two. The size of the gap is again about half the bend times a square. Here the rain strays by 2 from its average, and $$\tfrac12 \cdot 0.4 \cdot 2^2 = 0.8$$, which is exactly 6.4 − 5.6.

You have met special cases. The square is convex, so the mean of the squares is at least the square of the mean. That is why a single large error raises the RMSE of lesson 5.1 so much. The logarithm is concave, so the mean of the logarithms is at most the logarithm of the mean. That is the statement of lesson 5.10 that the geometric mean is never the larger one. For 6 and 24:

$$\begin{aligned} \tfrac12(\ln 6 + \ln 24) &= \ln 12 = 2.485 \\[4pt] \ln \tfrac{6 + 24}{2} &= \ln 15 = 2.708 \end{aligned}$$

Whenever you put an average into a formula, ask whether the formula bends. If it is a straight line, nothing is lost. If it bends, the result is not the average result, and the sign of the second derivative tells on which side it errs.

### Step 4: Points of inflection

In the campaign the bend turned over. Up to week 3 the gain rose, and after that it fell. Such a place has a name.

> A **point of inflection** of f is a point of the graph at which the bend changes: from convex to concave or from concave to convex.

Where $$f''$$ is continuous, three things are true at such a point, and each is a way of recognising it.

- **The second derivative is 0 there, and it changes its sign.**
- **The slope is larger, or smaller, than at the places nearby.** A slope that rises and then falls was largest in between. So a point of inflection on a rising curve is the steepest place in its neighbourhood, or the least steep one.
- **The tangent crosses the curve there.** On the convex side the curve lies above the tangent, and on the concave side below it.

{% include figure.html name="sec-inflect" caption="Left: a curve that starts slowly, rises most steeply at the point of inflection and levels off. The tangent there passes from below the curve to above it. Middle: the graph of the fourth power, whose second derivative is 0 at the bottom, where the bend does not change. Right: the cube root, whose bend changes at 0, where there is no second derivative." %}

Many things that start small, grow by their own size and then run into a limit draw the curve on the left. It is called an S-curve. The purest one is the sigmoid $$s(t) = \tfrac{1}{1 + e^{-t}}$$ of lesson 9.6, whose slope is $$s' = s\,(1 - s)$$. Differentiate that with the product rule:

$$\begin{aligned} s'' &= s'\,(1 - s) - s\,s' = s'\,(1 - 2s) \\[4pt] &= s\,(1 - s)(1 - 2s) \end{aligned}$$

The first two factors are positive. The third changes its sign where $$s = \tfrac12$$. So **a sigmoid turns over exactly at half of its final height.** Below one half it gains speed, above one half it loses speed.

That gives the turn its practical value. On the day on which the gain is largest, the total does not look like anything special. But for a growth of this shape it says: *you have seen half.* For the campaign the largest gain came in week 3, on the way from 19 to 31. The middle is 25, and twice that is 50. The rule would have given 50 per cent as the end, in week 4. What really came later is in this table.

| end of week | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- |
| share | 55 | 58 | 60 | 61 | 62 |
| gain | 5 | 3 | 2 | 1 | 1 |

The town reached 62 per cent. The straight line from week 6 had promised 75, the nurse 57, and the rule of the half 50. The nurse was the closest, and she was wrong too, because her third number did not stand still either: the gain stopped falling by 3 a week and eased off. And the rule of the half belongs to the sigmoid and not to every S-curve. Problem 6 has a common one that turns over at 37 per cent of its end.

The reaction curve of lesson 9.2, the pen that records how a furnace answers when the fuel valve is opened, has the same shape. Ziegler and Nichols took the tangent at its point of inflection, because there the curve is steepest and its slope says how fast the furnace can answer at the most.

**How to find the points.**

1. Compute $$f''$$ and bring it into factors.
2. Collect the places where $$f'' = 0$$ and the places where $$f''$$ does not exist. These are candidates and nothing more.
3. Look at the sign of $$f''$$ on both sides of each candidate. If the sign changes and the curve passes through the place without a break, it is a point of inflection.

For $$f(x) = x^3 - 6x^2 + 9x$$ the second derivative 6x − 12 is 0 at x = 2. It is negative to the left and positive to the right, so the bend changes from dome to bowl. The point is (2, 2), and the slope there is $$3 \cdot 4 - 24 + 9 = -3$$. That is the steepest fall of this curve between its hill and its valley.

Step 3 of the recipe is the one that people skip, and the other two panels of the figure show why it is needed.

- $$f(x) = x^4$$ has $$f''(x) = 12x^2$$, which is 0 at x = 0 and positive on both sides. The curve is a bowl throughout, only very flat at the bottom. **A second derivative of 0 does not make a point of inflection.**
- $$f(x) = \sqrt[3]{x}$$ has $$f''(x) = -\tfrac29 x^{-5/3}$$. It is positive to the left of 0, negative to the right, and at 0 it does not exist. The curve bends one way before 0 and the other way after it, and 0 is a point of inflection. **It need not have a second derivative of 0.**

One warning about language. In newspapers and in business an "inflection point" is a moment at which everything changes: the fall becomes a rise, or slow growth becomes fast growth. The mathematical point is a quieter thing. At a true point of inflection the quantity goes on in the direction it had, and only the bend turns over. The moment when a fall becomes a rise is a minimum, and lesson 9.11 is about that.

### Step 5: Acceleration, and what you can feel

Let s(t) be the position of something that moves along a line. Then $$s'$$ is its velocity v, and $$s''$$ is its **acceleration** a. This is the second derivative that everybody has met with the body.

Sit in the underground train of lesson 9.2 with your eyes closed. While it runs at a steady 20 metres a second you cannot tell that it moves. You feel it start and you feel it brake. The reason is Newton's second law: force is mass times acceleration. The seat has to push you only when your velocity changes, and it pushes in proportion to $$s''$$. **A body has no sense for s, none for s′, and a good one for s″.** (Gravity is the exception. It pulls at every part of the body alike, so nobody feels the acceleration of a free fall. What you feel is the push of a seat or a floor.)

In its first 25 seconds the train had the speed $$20\,(3u^2 - 2u^3)$$ with $$u = \tfrac{t}{25}$$, and the acceleration $$4.8\,u\,(1 - u)$$. The largest value is 1.2 metres per second squared, after 12.5 seconds. A passenger of 70 kilograms is then pushed forward with 70 · 1.2 = 84 newtons, which is the weight of about eight and a half kilograms.

{% include figure.html name="sec-train" caption="The first 25 seconds of the train, one curve below the other with the same time axis. The position is convex all the way, because the speed never falls. The speed has its point of inflection at 12.5 seconds, where the acceleration is largest. The third curve is what a passenger feels in the back." %}

**The sign, once more.** An acceleration has a direction, and the direction is not the direction of the motion. Take the upward direction as positive and throw a ball straight up. On the way up its velocity is positive, on the way down it is negative, and the acceleration is −9.8 metres per second squared the whole time. On the way up the signs differ, and the ball gets slower. On the way down the signs agree, and it gets faster.

And at the highest point? The velocity is 0 there for an instant. **The acceleration is not.** It is −9.8, as before and after. If it were 0 as well, the velocity would have no reason to change, and the ball would stay up there. A rate of 0 says nothing about the rate of the rate.

**A constant second derivative is a parabola.** Which motion has the same acceleration a at every moment? The velocity changes by a in every second, so $$v = v_0 + a\,t$$. The position whose rate is that is

$$s = s_0 + v_0\,t + \tfrac12\,a\,t^2$$

Check it by differentiating twice. That there is no other one is the sentence that lesson 9.2 owes to lesson 9.14, used twice. Notice how many starting values it takes: the position and the velocity at the start. Each differentiation forgets one number, so two differentiations forget two.

**One floor up.** The third derivative of a position is called **jerk**. For the train it is the derivative of $$4.8\,u\,(1 - u)$$ with respect to t, and since u grows by $$\tfrac{1}{25}$$ in a second,

$$s''' = \frac{4.8}{25}\,(1 - 2u) = 0.192\,(1 - 2u)$$

At the start the push on the passenger builds up at 0.19 metres per second squared in each second. That is gentle, and people who stand have time to lean against it. A driver who goes from no acceleration to 1.2 at once gives the same final push, and everybody who stands takes a step. Your muscles can answer a force. They need time to answer a change of it. Example 3 comes back to this with a track.

### Step 6: The second derivative from a table

Most second derivatives in practice are never differentiated from a formula. They are taken from readings, as the nurse did it: gains, and then changes of the gains.

Let the readings be a fixed step h apart. The gain over the step before x is f(x) − f(x − h), and the gain over the step after it is f(x + h) − f(x). The difference of the two gains is

$$f(x + h) - 2f(x) + f(x - h)$$

It is called the **second difference**. Each gain divided by h is an average rate. The difference of the two rates, divided by h once more, is the estimate of the second derivative:

$$f''(x) \approx \frac{f(x + h) - 2f(x) + f(x - h)}{h^2}$$

There is a picture behind it. Write the top as twice the number

$$\frac{f(x - h) + f(x + h)}{2} - f(x)$$

This is the average of the two neighbours, minus the value itself: the height of the chord above the curve. **The second difference asks whether a value lies below or above the middle of its neighbours.** Below means that the curve sags there, and it is convex. Above means that it bulges, and it is concave. The campaign had 42 per cent in week 4, and the middle of 31 and 50 is 40.5. The value lies 1.5 above, so the second difference is −3, and it belongs to week 4.

{% include figure.html name="sec-table" caption="Left: the second difference as a height. The dashed chord joins the two neighbours, and the value in the middle lies below or above it by half of the second difference. Right: what one wrong entry does. The table of squares has 592 where 529 belongs. The second differences should all be 2, and three of them are thrown off in the pattern 1, −2, 1." %}

**Constant differences.** Lesson 9.3 used a polynomial up by differentiating it, one degree at a time. Differences do the same. For the cubes 0, 1, 8, 27, 64, 125 the first differences are 1, 7, 19, 37, 61, the second are 6, 12, 18, 24 and the third are 6, 6, 6. So a table can tell you what kind of formula made it. If the second differences are constant, a parabola fits all of it.

**Finding a wrong entry.** The same fact is an old and very good test for tables. Here are the squares of 20 to 26, copied by hand:

| n | entry | gain | second difference |
| --- | --- | --- | --- |
| 20 | 400 | | |
| 21 | 441 | 41 | 2 |
| 22 | 484 | 43 | 65 |
| 23 | 592 | 108 | −124 |
| 24 | 576 | −16 | 65 |
| 25 | 625 | 49 | 2 |
| 26 | 676 | 51 | |

(The gain stands in the row of the later number, and the second difference in the row of the middle one.)

All second differences should be 2. An entry that is too large by e enters one second difference as −2e and the two beside it as +e each. Here the disturbances are 63, −126 and 63. So the wrong entry is the one in the row of the −124, and it is too large by 63: it should be 592 − 63 = 529. Two digits were swapped. The entries themselves had looked plausible, and the second differences point at the row.

**Noise.** The same pattern has a dark side. If every reading is uncertain by up to e, the second difference is uncertain by up to 4e, and the estimate of the second derivative by up to

$$\frac{4e}{h^2}$$

The step stands in the bottom, squared. A finer table does not help. It makes things worse.

A phone knows its position by satellite to within about 3 metres, once a second. If the errors of three such positions have nothing to do with each other, an acceleration computed from them can be wrong by $$\tfrac{4 \cdot 3}{1^2} = 12$$ metres per second squared, more than the acceleration of a falling stone. Every car on the road would seem to crash and to be shot forward in turn. In truth most of the 3 metres is the same from one second to the next, and by lesson 9.9 a shared error cancels in a difference. But the part that does jump is magnified in full. If it is only 0.3 metres, it can still cost 1.2 metres per second squared, as much as the train of Step 5 at its strongest. That is one reason why phones carry a separate sensor for acceleration.

In lesson 9.7 a trembling hand put a false peak into the acceleration of a knee bend. That was the same effect, seen from the side of the frequencies. Three things help against it.

- **A longer step.** With h = 10 seconds the same positions give an acceleration that is good to 0.12. The price is that anything that happens within ten seconds is averaged away.
- **Smoothing before differencing.** Fit a curve to many readings and differentiate the curve.
- **Not trusting one second difference.** A run of five negative ones is evidence. A single one is a rumour.

The nurse had whole per cents, so each entry could be off by 0.5 and each second difference by up to 2. A second difference is known only one week after the week that it belongs to. Her first −1, which she had at the end of week 4, proved nothing. The −3 that came at the end of week 5 did, and a week later there were two of them.

{% include viz.html type="function-plot" family="moves" caption="Choose one of five curves and move the place. The solid line is the tangent, the dashed curve is the parabola that has the same value, the same slope and the same second derivative. The panels give the three numbers. On the wave, find a place where it falls faster and faster and a place where it falls more and more slowly. On the last two curves go to 0 and look at the second derivative there." %}

### Step 7: The parabola that fits

The tangent line at a uses two facts about the curve, its value and its slope. Now a third is known. Use it as well:

$$f(a + h) \approx f(a) + f'(a)\,h + \tfrac12\,f''(a)\,h^2$$

The right side is a parabola in h. At h = 0 it has the value, the slope and the second derivative of f. (Differentiate the right side twice with respect to h and put in 0.) Among all parabolas it is the one that hugs the curve most closely at a. The last term is not new. It is the miss of the tangent line from lesson 9.9, now put to work as a correction.

Try it on $$\sqrt{29}$$, starting at 25, where the slope is 0.1 and the second derivative is −0.002. The step is 4.

$$\begin{aligned} \text{line:}\quad & 5 + 0.4 = 5.4 \\[4pt] \text{parabola:}\quad & 5.4 - \tfrac12 \cdot 0.002 \cdot 16 = 5.384 \end{aligned}$$

The true value is 5.38516. The line misses by 0.0148 and the parabola by 0.0012, less than a tenth of that. Lesson 6.14 found one of these parabolas by geometry: near 0 the cosine is close to $$1 - \tfrac{x^2}{2}$$. Here it takes one line. The cosine has the value 1, the slope 0 and the second derivative −1 at 0.

**How far can the tangent be trusted?** Lesson 9.1 left this question to this lesson. The line misses by about $$\tfrac12 \lvert f'' \rvert h^2$$. If you can live with a miss of T, solve for the step:

$$\lvert h \rvert = \sqrt{\frac{2T}{\lvert f'' \rvert}}$$

This is the size of the neighbourhood in which the tangent is good to T. Let 10 dollars be small for the power stations. For A the reach is $$\sqrt{\tfrac{20}{0.12}} = 12.9$$ megawatts, and for B it is $$\sqrt{\tfrac{20}{0.04}} = 22.4$$. A third of the bend gives not three times the reach but $$\sqrt3$$ times. And for a step of 100 megawatts the miss at A is $$\tfrac12 \cdot 0.12 \cdot 100^2 = 600$$ dollars, which is the number that lesson 9.1 found with the exact formula. Since $$C_A$$ is a parabola itself, there is nothing left to miss after that.

{% include figure.html name="sec-parabola" caption="Left: a curve, its tangent and the parabola with the same bend at the same point. The parabola follows the curve round for a while, and in the end it leaves it as well. Right: the reach of the tangent for the two stations at a tolerance of 10 dollars. The bend of station A is three times as strong, and its reach is shorter by the root of three." %}

**At a level place the second derivative decides.** If $$f'(a) = 0$$, the middle term is gone, and near a the curve is $$f(a) + \tfrac12 f''(a)\,h^2$$. With a positive second derivative this is larger than f(a) on both sides: the bottom of a valley. With a negative one it is the top of a hill. That is how lesson 9.1's three level places, hill, valley and pause, are told apart, and lesson 9.11 makes a method of it. If the second derivative is 0 too, the parabola is flat and has no opinion. Then you must look further, and Problem 11 does.

Near the bottom of a valley the second derivative says how steep the walls are. Physicists call it the stiffness. A spring, a bridge deck and a molecule that is stretched a little all pull back with a force that is proportional to how far they have been moved, and the factor is the second derivative of their energy. It has to be so. Close to its bottom, every smooth valley with $$f'' > 0$$ looks like a parabola.

**Where is the bottom?** If the curve looks like a parabola, guess that its lowest point is where the parabola has its lowest point. Differentiate the right side with respect to h, set the result to 0, and solve:

$$f'(a) + f''(a)\,h = 0 \qquad h = -\frac{f'(a)}{f''(a)}$$

Test it on $$x + \tfrac1x$$, whose lowest value for positive x is at 1, by lesson 5.10. Here $$f' = 1 - \tfrac{1}{x^2}$$ and $$f'' = \tfrac{2}{x^3}$$. Start at 0.8, where $$f' = -0.5625$$ and $$f'' = 3.90625$$. The step is 0.144, and the guess is 0.944. Do it again from there and you get 0.9954, and a third time 0.99997. Lesson 9.16 studies this way of finding things, and the paper at the end of this lesson uses it to choose the step of a learning machine.

### Step 8: Higher derivatives, and where the reading stops

Nothing keeps you from going on. The third derivative is $$f'''$$, and from the fourth on one writes $$f^{(4)}$$ and so on, with the number in brackets so that nobody takes it for a power. A polynomial of degree n is used up after n + 1 steps. The exponential $$e^x$$ never changes. The sine comes back to itself after four. In practice the third derivative is used by people who build tracks, lifts and roller coasters, and the higher ones do their work inside proofs and in Stage 11, where each of them adds one more term to the parabola of Step 7.

The second derivative is easy to compute and easy to over-read. Two of its traps need a formula.

**The bend depends on the scale.** A bank balance that grows by 10 per cent a year is convex: it gains more every year. Plot its logarithm and you get a straight line. The bend has gone, and the money has not changed. For a positive f the chain rule and the quotient rule give the exact connection:

$$(\ln f)'' = \frac{f''}{f} - \left(\frac{f'}{f}\right)^2$$

The first term is the bend, and a square is subtracted from it. So a quantity can speed up in dollars and slow down in per cent at the same time, as the pumpkin of lesson 9.6 did. Before you say "it is accelerating", say on which scale.

{% include figure.html name="sec-log" caption="The same company on two scales. Left: its sales, which gain more every year, on an ordinary axis. The curve is convex. Right: the logarithm of the same sales. The curve is concave. The gain in money rises, and the gain in per cent falls." %}

**The second derivative is not the curvature that you see.** The curve $$y = x^2$$ has the second derivative 2 at every place. But at the bottom it turns sharply, and far out it is nearly straight. The second derivative tells how fast the *slope* changes for each unit of *x*. What the eye sees, and what a car feels in a bend, is how fast the *direction* changes for each unit of *length along the curve*. That number is called the **curvature**, and the next section derives it:

$$\kappa = \frac{\lvert y'' \rvert}{\bigl(1 + (y')^2\bigr)^{3/2}}$$

Its reciprocal is the radius of the circle that fits the curve best at that place. Where the slope is small, the bottom is nearly 1, and κ and $$\lvert y'' \rvert$$ are nearly the same. For a slope of 0.1 they differ by 1.5 per cent, and for a slope of 1 by a factor of 2.8.

The other ways of going wrong are short to say.

- **It is local.** The value $$f''(a)$$ describes the bend at a. The nurse's forecast assumed that the gain would go on falling by 3 a week. It had done so for two weeks, and it did not do so again. A parabola through the latest three readings is often better than a straight line for the next step or two. Far out it is worse than useless, because every parabola turns round and runs away.
- **It may not exist.** The ramp of lesson 9.2, a parabola joined to its own tangent, is smooth to the finger. Its slope is continuous and has a corner, so at the joint there is no second derivative. On one side it is 1, on the other 0. Example 3 is about people who stand on such a joint.
- **Zero is a question and not an answer.** Behind $$f''(a) = 0$$ can be a point of inflection, as for x³, a flat bottom, as for x⁴, or a piece of straight line.
- **It magnifies noise.** Every reading's error comes back up to $$\tfrac{4}{h^2}$$ times as large. That was Step 6.

## Where the formula comes from

Four things in this lesson are still without a proof: the two facts about the bend with Jensen's inequality, the formula for the second difference, the three signs of a point of inflection, and the curvature. Between them stands a reminder of two rules that earlier problems have already found.

**Above the tangents.** Lesson 9.9 proved more than it needed. If the second derivative stays between m and M on the way from a to a + h, then the curve minus its tangent at a lies between $$\tfrac12 m h^2$$ and $$\tfrac12 M h^2$$. Take an interval on which $$f''$$ is never negative. Then m can be 0, and the curve minus the tangent is at least 0:

$$f(x) \ge f(c) + f'(c)\,(x - c)$$

for every x and every c of the interval. That is the first fact. Where $$f''$$ is never positive, the same holds with ≤.

**Below the chords, and Jensen's inequality.** Both follow from the line above without any more calculus. Take two places p and q, and two weights w and 1 − w that are not negative. Let c be the weighted average of the places, $$c = w\,p + (1 - w)\,q$$. The curve lies above its tangent *at c*, so at p and at q

$$\begin{aligned} f(p) &\ge f(c) + f'(c)\,(p - c) \\[4pt] f(q) &\ge f(c) + f'(c)\,(q - c) \end{aligned}$$

Multiply the first line by w and the second by 1 − w, and add. On the right the two last terms become $$f'(c)$$ times

$$w\,(p - c) + (1 - w)\,(q - c) = c - c = 0$$

So the slope drops out, whatever it is, and what is left is

$$w\,f(p) + (1 - w)\,f(q) \ge f(c)$$

The left side is the height of the chord above c. So the chord lies above the curve. And the left side is also the average of the values, while the right side is the value of the average. The two facts are one. With three places, or a hundred, the same tangent and the same adding give the same result, and that is Jensen's inequality in full.

As a picture: hang weights on a bowl-shaped wire. Their centre of gravity lies inside the bowl, above the wire.

**The second difference.** Use lesson 9.9's estimate of the miss, once to the right and once to the left:

$$\begin{aligned} f(a + h) &\approx f(a) + f'(a)\,h + \tfrac12 f''(a)\,h^2 \\[4pt] f(a - h) &\approx f(a) - f'(a)\,h + \tfrac12 f''(a)\,h^2 \end{aligned}$$

Add the two lines. The slopes cancel, and the halves make a whole:

$$f(a + h) + f(a - h) \approx 2f(a) + f''(a)\,h^2$$

Take 2f(a) to the left and divide by h², and you have the formula of Step 6. Lesson 9.9 gave the "≈" an exact meaning, as a limit after dividing by h², so the quotient tends to $$f''(a)$$ whenever $$f''$$ is continuous at a.

**The three signs of an inflection.** Let $$f''$$ be continuous, positive to the left of a and negative to the right. Then $$f''(a)$$ cannot be positive or negative, since by continuity it would keep that sign a little further on, so it is 0. The derivative of $$f'$$ is positive before a and negative after it, so $$f'$$ rises up to a and falls from there: the slope is largest at a. And let E(x) be the curve minus its tangent at a. Its derivative $$E'(x) = f'(x) - f'(a)$$ is negative on both sides of a, because $$f'(a)$$ is the largest slope. So E falls all the way through a, and at a it is 0. It is positive before a and negative after it: the curve passes from above its tangent to below. If the signs are the other way round, all three statements are mirrored.

**A product and a chain.** Two problems of earlier lessons have done this work. Problem 11 of lesson 9.4 differentiated a product twice:

$$(fg)'' = f''g + 2f'g' + fg''$$

Two moving factors make a bend in three ways: by their own bends, and by moving together. And the last part of Problem 13 of lesson 9.5 differentiated a chain twice. For y = f(u) with u = g(x), the first derivative $$f'(g(x)) \cdot g'(x)$$ is a product whose first factor is itself a chain, so

$$\begin{aligned} y'' &= f''(g(x)) \cdot g'(x)^2 \\[4pt] &\quad + f'(g(x)) \cdot g''(x) \end{aligned}$$

A chain bends for two reasons. The outer curve bends, and the inner rate enters squared because it counts twice. Or the inner motion speeds up, and the outer slope passes that on. In the notation of Leibniz:

$$\frac{d^2y}{dx^2} = \frac{d^2y}{du^2}\left(\frac{du}{dx}\right)^2 + \frac{dy}{du}\,\frac{d^2u}{dx^2}$$

If the signs were fractions, only the first term would be there. The second one is the reason why $$\tfrac{d^2y}{dx^2}$$ must not be taken apart. On the speed bump of lesson 9.5 the car drove steadily, so the second term was 0. For a driver who brakes on the bump it is not.

**The curvature.** Let θ be the angle at which the curve climbs, so that $$\tan\theta = y'$$ and $$\theta = \arctan y'$$. By lesson 9.7 the arctangent has the derivative $$\tfrac{1}{1 + z^2}$$, so by the chain rule

$$\frac{d\theta}{dx} = \frac{y''}{1 + (y')^2}$$

This is the turning for each unit of x. We want it for each unit of length along the curve. A short piece of the curve that goes dx to the right rises by $$y'\,dx$$, and by Pythagoras its length is

$$ds = \sqrt{1 + (y')^2}\;dx$$

Divide the turning by the length:

$$\frac{d\theta}{ds} = \frac{y''}{\bigl(1 + (y')^2\bigr)^{3/2}}$$

{% include figure.html name="sec-turn" caption="A short piece of a curve. It goes dx to the right and has the length ds. Over that length the direction turns by the small angle between the two tangents. The curvature is the turning for each unit of length. For a circle it is one over the radius." %}

Its size is the curvature κ. Test it on a circle of radius R. Once round is a turn of 2π over the length 2πR, so the turning for each unit of length is $$\tfrac1R$$, and Problem 12 checks that the formula agrees. That is why $$\tfrac1\kappa$$ is called the radius of curvature.

**Rebuild, do not memorise.**

- The second derivative is the slope of the slope. Its unit has the input in the bottom twice.
- Positive: the slope rises, the curve is a bowl, above its tangents, below its chords, and an average of values is at least the value of the average.
- Faster or slower is a question for two signs. Same sign: the size of the rate grows.
- Inflection: the bend changes sides, the slope has its extreme there, and the tangent crosses.
- From a table: neighbours minus twice the middle, divided by the step squared.
- The best parabola: value, slope, half the bend.

## Worked by hand

Every example is worked in the same four moves: **Asked**, **Plan**, **Work**, **Close**.

### Example 1: When does a drug leave the blood fastest?

Lesson 9.2 followed the level of a drug in the blood after a tablet,

$$C(t) = \frac{20t}{t^2 + 4}$$

in milligrams per litre, t hours after the tablet is taken. The derivative was

$$C'(t) = \frac{20\,(4 - t^2)}{(t^2 + 4)^2}$$

The level peaks at 5 after 2 hours and falls from there. It must stay above 3 for the drug to work. A table of $$C'$$ had shown that the fall is fastest "near three and a half hours", and the lesson left the exact place for later.

**Asked.** (a) The second derivative. (b) The moment of the fastest fall, with the level and the rate. (c) A ward measures the level and the rate at that moment and extends the tangent line to forecast when the level reaches 3. How far off is the forecast, and is it early or late? (d) How long does the level stay above 4.5 around the peak? Estimate it with the parabola of Step 7 and compare with the truth.

**Plan.** For (a), the quotient rule once more, and factor before doing anything else. The fastest fall is the lowest value of $$C'$$, so for (b) look for a change of sign of $$C''$$. For (c), the side of the miss follows from the bend after that moment. For (d), at the peak the slope is 0, so value and second derivative make the parabola.

**Work.** (a) Leave the 20 in front. The top is $$4 - t^2$$ with the derivative −2t. The bottom is $$(t^2 + 4)^2$$ with the derivative $$2\,(t^2 + 4) \cdot 2t = 4t\,(t^2 + 4)$$. The quotient rule gives

$$\begin{aligned} C'' &= 20 \cdot \frac{N}{(t^2 + 4)^4} \\[4pt] N &= -2t\,(t^2 + 4)^2 \\[4pt] &\quad - (4 - t^2) \cdot 4t\,(t^2 + 4) \end{aligned}$$

Every term of the top N has the factor $$t^2 + 4$$. Cancel it once, before multiplying anything out, and take out −2t:

$$\begin{aligned} C'' &= 20 \cdot \frac{-2t\,\bigl[(t^2 + 4) + 2\,(4 - t^2)\bigr]}{(t^2 + 4)^3} \\[4pt] &= 20 \cdot \frac{-2t\,(12 - t^2)}{(t^2 + 4)^3} \end{aligned}$$

$$C''(t) = \frac{40\,t\,(t^2 - 12)}{(t^2 + 4)^3}$$

(b) For t > 0 the bottom and the factor t are positive, so the sign is the sign of $$t^2 - 12$$. It is negative up to $$t = \sqrt{12} = 3.464$$ and positive after that. The bend changes from dome to bowl, and the place is a point of inflection. The slope falls up to there and rises afterwards, so there it is lowest. With $$t^2 = 12$$ the numbers are short:

$$\begin{aligned} C &= \frac{20\sqrt{12}}{16} = 4.330 \\[4pt] C' &= \frac{20 \cdot (-8)}{256} = -0.625 \end{aligned}$$

The level falls fastest after 3 hours and 28 minutes, at 0.625 milligrams per litre in each hour, and it is 4.33 at that moment.

What about t = 0? There $$C''$$ is 0 as well. But the story begins at 0. There is no left side on which the bend could have been different, so it is not a point of inflection of this record.

{% include figure.html name="sec-drug" caption="Above, the level of the drug with the tangent at the point of inflection. Below, the rate of the level. Up to 3.46 hours the level curve is a dome and its rate falls. After that it is a bowl and its rate rises. The tangent reaches the level 3 at 5.59 hours, and the curve only after 6." %}

(c) From 4.330 the level has to lose 1.330. At 0.625 an hour that takes $$\tfrac{1.330}{0.625} = 2.13$$ hours, so the forecast is 3.46 + 2.13 = 5.59 hours. The truth is 6 hours exactly, since $$C(6) = \tfrac{120}{40} = 3$$. The forecast is about 24 minutes early.

That it is early could be known without the formula. After the point of inflection the curve is convex, and a convex curve lies above its tangents. So the level is always higher than the line says, and it reaches 3 later. A nurse who gives the next tablet at the forecast time gives it a little too soon and never too late.

(d) At the peak, t = 2:

$$\begin{aligned} C''(2) &= \frac{40 \cdot 2 \cdot (4 - 12)}{8^3} \\[4pt] &= -\frac{640}{512} = -1.25 \end{aligned}$$

So near the peak $$C \approx 5 - \tfrac12 \cdot 1.25\,h^2 = 5 - 0.625\,h^2$$, with h counted from 2 hours. This is 4.5 when $$h^2 = \tfrac{0.5}{0.625} = 0.8$$, so h = ±0.894. The parabola says: above 4.5 from 1.11 to 2.89 hours, for 1.79 hours.

The exact times solve $$20t = 4.5\,(t^2 + 4)$$, that is $$9t^2 - 40t + 36 = 0$$, so

$$t = \frac{40 \pm \sqrt{1600 - 1296}}{18} = \frac{40 \pm 17.436}{18}$$

which is 1.25 and 3.19: for 1.94 hours. The length is off by 8 per cent. The window itself sits a quarter of an hour too early. A parabola is the same on both sides of its top. This curve rises faster than it falls, and no parabola can know that. It takes the third derivative.

**Close.** *Does the result make sense?* The table of lesson 9.2 had −0.592 at 3 hours and −0.625 at 3.5 hours, and the lowest value now lies at 3.46. ✓ A test of the formula at one point: $$C''(1) = \tfrac{40 \cdot (-11)}{125} = -3.52$$, and from the first derivative $$\tfrac{C'(1.001) - C'(0.999)}{0.002} = -3.520$$. ✓

*What the second derivative did here.* It found the moment that no table can find exactly, and it said on which side every tangent forecast errs after that moment. Both answers used only its sign.

*What to take along.* Factor first. Had the powers of $$t^2 + 4$$ been multiplied out, the top would be a polynomial of the fifth degree, and the 12 that settles everything would have been buried in it.

**Answer:** (a) $$C'' = \tfrac{40t(t^2 - 12)}{(t^2 + 4)^3}$$. (b) At $$t = \sqrt{12} = 3.46$$ hours, with the level 4.33 and the rate −0.625 milligrams per litre an hour. (c) The forecast is 5.59 hours against a true 6: early by 24 minutes, because the curve is convex there. (d) About 1.79 hours by the parabola and 1.94 in truth.

### Example 2: Your move. The altimeter of a model rocket

A school club launches a small rocket. On board are an altimeter that stores the height every half second and a tiny computer that has to throw out the parachute. This is the record of the first four and a half seconds. Heights are in metres.

| time | height |
| --- | --- |
| 0.0 | 0.0 |
| 0.5 | 3.3 |
| 1.0 | 13.0 |
| 1.5 | 28.9 |
| 2.0 | 50.7 |
| 2.5 | 73.4 |
| 3.0 | 92.8 |
| 3.5 | 109.1 |
| 4.0 | 122.5 |
| 4.5 | 133.2 |

{% include figure.html name="sec-rocket" caption="The record of the altimeter. The height rises from each reading to the next. Somewhere on this curve the motor burned out." %}

**Asked.** (a) Compute the average speed in each half second and the acceleration at each inner reading. When did the motor burn out? (b) A stone that is thrown up is slowed by 9.8 metres per second in each second. After the burn-out the rocket is slowed by more than that, and by less and less. Why? And which of the four ways to move is this? (c) The parachute should open at the highest point. At 4.5 seconds the computer has the last three readings. Let it find the top with a parabola: when, and how high? What would a straight line tell it? (d) On another day the reading at 3.0 seconds was 96.8 instead of 92.8, and all the others were as above. The computer was set to open the parachute "as soon as the acceleration drops below −30". What happened, and how can a program tell such a reading from a real event? (e) The altimeter gives heights to 0.1 metre. How good are the accelerations? A cheaper one gives whole metres but reads twenty times a second. Is it better?

Work each part before you open it.

<details class="check" markdown="1">
<summary>Part (a): speeds, accelerations and the end of the motor</summary>

The gain in half a second, divided by 0.5, is the average speed. The change of the gain, divided by 0.5² = 0.25, is the acceleration. In the table, the gain and the speed belong to the half second *before* the time in the first column, and the change and the acceleration to that time itself.

| time | gain | speed | change | accel. |
| --- | --- | --- | --- | --- |
| 0.5 | 3.3 | 6.6 | 6.4 | 25.6 |
| 1.0 | 9.7 | 19.4 | 6.2 | 24.8 |
| 1.5 | 15.9 | 31.8 | 5.9 | 23.6 |
| 2.0 | 21.8 | 43.6 | 0.9 | 3.6 |
| 2.5 | 22.7 | 45.4 | −3.3 | −13.2 |
| 3.0 | 19.4 | 38.8 | −3.1 | −12.4 |
| 3.5 | 16.3 | 32.6 | −2.9 | −11.6 |
| 4.0 | 13.4 | 26.8 | −2.7 | −10.8 |
| 4.5 | 10.7 | 21.4 | | |

Up to 1.5 seconds the rocket gains about 25 metres per second in each second. At 2.5 seconds it loses 13. The reading at 2.0 is in between, because its second difference compares a half second with the motor and one without it. So the motor burned out at about 2 seconds.

In the height itself there is nothing to see at that moment. It goes on rising, and the largest gain of all, 22.7 metres, comes in the half second *after* the burn-out, because the rocket has its full speed then. What turns over at 2 seconds is the bend: the height has its point of inflection there.

</details>

<details class="check" markdown="1">
<summary>Part (b): slowed by more than gravity</summary>

Two things slow the rocket down after the burn-out, gravity and the air. Gravity takes 9.8 all the time. At 2.5 seconds the air takes the rest, 13.2 − 9.8 = 3.4, and at 4.0 seconds 10.8 − 9.8 = 1.0. The drag of the air grows with the speed, and the rocket is getting slower, so the drag dies away and the acceleration climbs towards −9.8.

How does the drag depend on the speed? The speed at 2.5 seconds is about the average of its two neighbours, $$\tfrac{45.4 + 38.8}{2} = 42.1$$, and at 4.0 seconds it is $$\tfrac{26.8 + 21.4}{2} = 24.1$$. The square of their ratio is 3.05, and the drag has fallen by a factor of 3.4. That is not far from the rule that the drag goes with the square of the speed, given what is still to come in part (e).

The height rises, so $$f' > 0$$, and the speed falls, so $$f'' < 0$$: rises, slower and slower.

</details>

<details class="check" markdown="1">
<summary>Part (c): the top, half a flight ahead</summary>

Put the parabola through the last three readings, with h counted from the middle one, at 4.0 seconds. The rate at the middle is the rise over the whole second between its neighbours, $$133.2 - 109.1 = 24.1$$ metres per second. The acceleration is −10.8. So

$$H \approx 122.5 + 24.1\,h - 5.4\,h^2$$

At the top the rate is 0: $$24.1 - 10.8\,h = 0$$, so h = 2.23. The top comes at 4.0 + 2.23 = 6.23 seconds. Its height, in metres, is

$$\begin{aligned} & 122.5 + 24.1 \cdot 2.23 - 5.4 \cdot 2.23^2 \\[4pt] &= 122.5 + 53.74 - 26.85 = 149.4 \end{aligned}$$

The rest of the record, which the computer could not know yet, reads 149.8 at 6.0 seconds and 150.3 at 6.5. The forecast is good to a metre and to about a tenth of a second, 1.7 seconds in advance.

A straight line has no top. With the latest speed it would say 21.4 metres per second for ever. To forecast a turning point you need the second derivative, because it is the only one of the three numbers that turns the others round.

{% include figure.html name="sec-top" caption="The three readings that the computer has, at 3.5, 4.0 and 4.5 seconds, and the parabola through them. It runs through the later readings almost to the top and leaves the record only on the way down." %}

</details>

<details class="check" markdown="1">
<summary>Part (d): one bad reading</summary>

With 96.8 at 3.0 seconds the gains around it are 23.4 and 12.3 instead of 19.4 and 16.3. The changes of the gain and the accelerations become

| time | change | acceleration | was |
| --- | --- | --- | --- |
| 2.5 | 0.7 | 2.8 | −13.2 |
| 3.0 | −11.1 | −44.4 | −12.4 |
| 3.5 | 1.1 | 4.4 | −11.6 |

As soon as the reading at 3.5 seconds is in, the computer finds −44.4 for the moment before it, takes that for an event and opens the parachute. The rocket is still climbing at about 30 metres a second, and the parachute tears.

The disturbances are +4, −8 and +4 in the changes of the gain. That is the pattern e, −2e, e of Step 6 with e = 4: a single reading that is 4 metres too high. A gust of wind across the pressure hole of the altimeter does that.

A program can use the pattern. A real push that lasts leaves the gains changed from then on, and the height never comes back to the old curve. A bad reading throws one value far off and its two neighbours half as far to the other side, here by −32 and by +16 each, and after it everything is as before. So wait for one more reading before you believe an acceleration. Or ask first whether the speed is near 0, since that is what the top means.

</details>

<details class="check" markdown="1">
<summary>Part (e): how good, and is faster better?</summary>

A height given to 0.1 metre is off by up to 0.05. A second difference adds the errors of the neighbours and twice that of the middle, up to 4 · 0.05 = 0.2. Divided by 0.25, that is up to 0.8 metres per second squared. So the drag of 3.4 at 2.5 seconds is known to about a quarter, and the 1.0 at 4.0 seconds hardly at all.

The cheap altimeter is off by up to 0.5 metres. Twenty readings a second mean h = 0.05, and

$$\frac{4 \cdot 0.5}{0.05^2} = \frac{2}{0.0025} = 800$$

metres per second squared. Its accelerations are pure noise. If you use only every tenth reading, h = 0.5, the uncertainty falls to 8. That is still too much for the drag and enough to see the motor stop. The many readings are not useless: averaged in groups or fitted by a curve they give a good height. But differencing them one by one throws that away.

</details>

**Close.** The three rows of numbers, height, speed and acceleration, came from one column of readings and answer three kinds of question. *Where is it?* The height. *How long will this take?* The speed, for a short while. *When does it turn round, and what is acting on it?* The acceleration. The price rises from row to row: 0.05 metres of doubt in the height become 0.2 metres per second in a speed and 0.8 metres per second squared in an acceleration.

**Answer:** (a) About 25 metres per second squared up to 1.5 seconds and −13.2 at 2.5 seconds. The motor burned out at about 2 seconds. (b) The air slows the rocket as well, and less and less as it gets slower. It rises, slower and slower. (c) At 6.2 seconds and 149 metres. A straight line has no top. (d) The parachute opened at 3.5 seconds, during the climb. One reading was 4 metres too high, and the pattern e, −2e, e gives it away. (e) To 0.8. The cheap altimeter's accelerations are off by up to 800.

### Example 3: Off the usual path. The track without a corner

A tram line runs straight and then turns to the left. On the drawing the straight piece is the x axis up to x = 0. From there on the track is part of a circle with a radius of 50 metres that touches the axis at 0. A tram takes the bend at 7 metres a second, which is 25 kilometres an hour. After the opening the complaints come in: at one and the same spot, passengers who stand are thrown against the windows on the right.

**Asked.** (a) Is there a fault in the track at x = 0? (b) What do the passengers feel, in numbers? (c) How must the track be drawn so that they feel no blow? (d) How good is the formula that a designer is tempted to use for (c)?

**The wrong turn.** *"I check the joint with the rule of lesson 9.2: the values must agree and the slopes must agree. The straight piece ends at the height 0 with the slope 0. A circle that touches the axis begins at the height 0 with the slope 0. So the track is smooth. There is no kink and no fault. The passengers should hold on better."*

Both checks are right, and the conclusion is wrong. The question was not whether the *track* is smooth. The question was what a *passenger* feels, and Step 5 said which derivative that is. A person feels neither where the tram is nor how fast it goes, but the acceleration.

{% include figure.html name="sec-tram" caption="Left: the track from above. The straight piece passes into the arc without a kink, and the eye finds nothing wrong. Right: the sideways acceleration along the track. With the plain arc it jumps from 0 to its full value at one point. With a transition piece of 20 metres it climbs there evenly." %}

**The right way.** (b) Near 0 the arc is very nearly the parabola with the same bend, $$y = \tfrac{x^2}{2R} = \tfrac{x^2}{100}$$. At x = 5 metres the circle gives 0.2506 and the parabola 0.25. So the second derivative of the track is

$$y'' = 0 \text{ before } 0 \qquad y'' = \tfrac{1}{R} = 0.02 \text{ after } 0$$

For the tram, x = vt with v = 7, so its sideways position is y(vt). By the chain rule each derivative with respect to time brings a factor v, and the sideways acceleration is

$$a = v^2\,y'' = 49 \cdot 0.02 = 0.98$$

metres per second squared. That is a tenth of gravity. It feels as if the floor were suddenly tilted by $$\arctan 0.1 = 5.7$$ degrees. Such a tilt is harmless if it comes slowly. Here it comes in the instant in which the tram passes x = 0, because $$y''$$ has a jump there. The jerk of Step 5 does not exist at that place, and close to it it is enormous.

*How to notice:* list what must be continuous for the purpose at hand, and not for the drawing. For a fence it is enough that the values agree. For something that rolls, the slopes must agree too. For something that carries people or full cups at speed, the second derivatives must agree as well.

(c) Let the second derivative climb evenly from 0 to $$\tfrac1R$$ over a transition of length L:

$$y''(x) = \frac{x}{R\,L} \qquad\text{for } 0 \le x \le L$$

Which curve has this second derivative? Go back twice. The slope whose rate is that, and which starts at 0, is $$\tfrac{x^2}{2RL}$$. The height whose rate is that, and which starts at 0, is

$$y(x) = \frac{x^3}{6\,R\,L}$$

Differentiate twice to check it. With R = 50 and L = 20 metres the bottom is 6,000. At the end of the transition the track is $$\tfrac{8000}{6000} = 1.33$$ metres off the straight line, with the slope $$\tfrac{400}{2000} = 0.2$$ and the second derivative 0.02, as wanted. The tram needs $$\tfrac{20}{7} = 2.86$$ seconds for it. The sideways acceleration climbs to 0.98 in that time, so the jerk is

$$\frac{0.98}{2.86} = 0.34$$

metres per second squared in each second. People who stand can follow that.

(d) The circle has the *curvature* $$\tfrac{1}{50}$$, and the design made the *second derivative* equal to $$\tfrac{1}{50}$$. At the end of the transition the slope is 0.2, and Step 8 says that then the two are not the same:

$$\kappa = \frac{0.02}{(1 + 0.04)^{3/2}} = \frac{0.02}{1.0606} = 0.01886$$

The radius there is 53.0 metres and not 50. So where the transition meets the circle, the curvature still jumps, by 6 per cent of its value. This is the size of jump that nobody feels: 0.06 metres per second squared. For a railway with a radius of a thousand metres, the slope at the end of a transition of a hundred metres is 0.05, and the difference is less than half a per cent. The cubic curve was in use on railways for a long time for this reason. An exact transition has a curvature that grows evenly with the *length along the track*. No short formula in x describes it, and Stage 10 has the tool to compute it.

**Close.** The first check was not wrong. It answered another question. A joint can be perfect for the eye, perfect for the finger and bad for the passenger, because the eye judges the values, the finger the slope and the balance organ the second derivative.

The same fault hides in a great many smooth-looking things. A cam that is made of straight pieces and arcs hammers its follower. A lift that starts with its full acceleration at once makes knees give way. Two pieces of car body that meet with equal slopes and unequal bends show a line in the reflection of a street lamp. In each case the drawing is fine, and one derivative further up there is a jump.

**Answer:** (a) There is no kink, and still a fault: the second derivative jumps from 0 to 0.02 per metre. (b) A sideways acceleration of 0.98 metres per second squared that begins at once, like a floor that tilts by 5.7 degrees in no time. (c) A transition along $$y = \tfrac{x^3}{6RL}$$. With L = 20 metres the push builds up over 2.9 seconds. (d) It ends with a radius of 53 metres instead of 50, because the second derivative is the curvature only where the slope is small.

## What people get wrong

- **"The second derivative is negative, so it is slowing down."** It is, if the rate is positive. For a rate that is negative as well, a negative second derivative means that the fall gets faster. *How to notice:* you used one sign. Faster or slower needs two. Write down the sign of $$f'$$ beside the sign of $$f''$$ and compare them.
- **"The rate is 0 here, so nothing is going on."** At the top of its flight a ball has the velocity 0 and the full acceleration. A rate of 0 with a second derivative that is not 0 marks a turning point, and a turning point is anything but quiet. *How to notice:* ask what happens a moment later. If things are different then, some derivative was not 0.
- **"f″ = 0, so it is a point of inflection."** It may be a flat bottom, or a piece of straight line. *How to notice:* test the sign of $$f''$$ on both sides of the place. If you have not done it, you have a candidate and not a result.
- **"The growth has slowed, so there is less than before."** The level, the rate and the change of the rate are three curves. Slower growth is growth. *How to notice:* attach a unit to the number in the sentence. People, people a year, or people a year each year.
- **"A bigger second derivative is a sharper bend."** Only at places with the same slope and on axes with the same scale. *How to notice:* stretch the axis in your mind. If the claim changes when somebody plots in minutes instead of hours, it was about the plot. For the shape itself use the curvature.
- **"The derivative of a product is not the product of the derivatives, but for the second derivative I multiply the second derivatives."** The mixed term $$2f'g'$$ is lost, and often it is the largest of the three. *How to notice:* test the rule on $$x \cdot x$$. Both second derivatives are 0, and x² has the second derivative 2.
- **"More readings per second give a better acceleration."** The noise is divided by the square of the step. *How to notice:* work out $$\tfrac{4e}{h^2}$$ before you difference anything, and compare it with the size of the thing that you are looking for.
- **"On average the input is 4, so on average the output is f(4)."** That is true for straight lines. *How to notice:* ask whether a stray upwards gains as much as the same stray downwards loses. In the field 200 millimetres more bring 0.8 tonnes and 200 less cost 2.4. If the formula bends like that, take the average of the outputs.
- **"The last three points show where this is going."** They show a parabola, and every parabola ends in a steep climb or a steep fall. *How to notice:* carry the forecast three times as far as you need it. If it becomes absurd there, do not trust the second third either.

## Your turn

Thirteen problems. Work each one on paper before you open its solution.

### Warm-up

**1.** Find the second derivative of each function.

- (a) $$5x^4 - 3x^2 + 8$$
- (b) $$\tfrac1x$$
- (c) $$\sqrt{x}$$, and its value at x = 4
- (d) $$e^{-3t}$$
- (e) $$\sin 2t$$
- (f) $$x\,e^x$$
- (g) $$(3x + 1)^5$$
- (h) $$\tfrac{1}{1 + x^2}$$, brought into one fraction

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$20x^3 - 6x$$, then $$60x^2 - 6$$.

(b) $$-x^{-2}$$, then $$2x^{-3} = \tfrac{2}{x^3}$$.

(c) $$\tfrac12 x^{-1/2}$$, then $$-\tfrac14 x^{-3/2}$$. At 4 the power $$4^{3/2}$$ is 8, so the value is $$-\tfrac{1}{32}$$.

(d) Each derivative brings a factor −3, so $$9\,e^{-3t}$$. The two minus signs have made a plus: a decay is convex. It falls, slower and slower.

(e) $$2\cos 2t$$, then $$-4\sin 2t$$.

(f) $$e^x + x\,e^x = (1 + x)\,e^x$$, then $$e^x + (1 + x)\,e^x = (2 + x)\,e^x$$.

(g) $$15\,(3x + 1)^4$$, then $$15 \cdot 4 \cdot 3\,(3x + 1)^3 = 180\,(3x + 1)^3$$. The inner derivative 3 comes in twice.

(h) The first derivative is $$-2x\,(1 + x^2)^{-2}$$. Differentiate it as a product:

$$\begin{aligned} y'' &= -2\,(1 + x^2)^{-2} + 8x^2\,(1 + x^2)^{-3} \\[4pt] &= \frac{-2\,(1 + x^2) + 8x^2}{(1 + x^2)^3} = \frac{6x^2 - 2}{(1 + x^2)^3} \end{aligned}$$

**Check.** For (h) at x = 0 the formula gives −2, so near 0 the function should be close to $$1 - x^2$$. At x = 0.1 it is $$\tfrac{1}{1.01} = 0.9901$$, and $$1 - 0.01 = 0.99$$. ✓ For (f) at x = 0 it gives 2: the product rule says $$0 \cdot 1 + 2 \cdot 1 \cdot 1 + 0 \cdot 1 = 2$$. ✓

**Answer:** (a) $$60x^2 - 6$$. (b) $$\tfrac{2}{x^3}$$. (c) $$-\tfrac14 x^{-3/2}$$, which is −0.03125 at 4. (d) $$9e^{-3t}$$. (e) $$-4\sin 2t$$. (f) $$(x + 2)\,e^x$$. (g) $$180\,(3x + 1)^3$$. (h) $$\tfrac{6x^2 - 2}{(1 + x^2)^3}$$.

</details>

**2.** For each item name the quantity f and give the signs of $$f'$$ and $$f''$$. Then say in one plain sentence what a person who only hears "it is changing" should be told.

- (a) "The river is still rising, but more slowly than this morning."
- (b) "The number of pupils fell again, and by more than last year."
- (c) A used phone loses half of its price in the first year and much less in every later one.
- (d) The readings 80, 74, 69, 65, 62, taken once an hour.
- (e) The readings −18, −15, −11, −6, taken once an hour in a freezer.
- (f) "We have cut the rate at which the waiting list grows."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) f is the level of the river. $$f' > 0$$, $$f'' < 0$$. The water is higher than this morning and will be higher still in an hour.

(b) f is the number of pupils. $$f' < 0$$, $$f'' < 0$$. Both signs are negative, so the fall is getting faster.

(c) f is the price. $$f' < 0$$, $$f'' > 0$$. It falls, slower and slower. The loss is largest at the start.

(d) The gains are −6, −5, −4, −3. They are negative and rise, so $$f' < 0$$ and $$f'' > 0$$: the fall is slowing. The second differences are all +1.

(e) The gains are 3, 4, 5, so $$f' > 0$$ and $$f'' > 0$$. It is getting warmer, faster and faster. That the readings themselves are negative does not matter for either sign. Somebody has left the door open.

(f) f is the length of the list. $$f' > 0$$, $$f'' < 0$$. The list is longer than before and goes on growing. The sentence was built so that you hear the word "cut".

**Check.** In each case write three numbers that fit the signs and read them aloud. For (b): 100, 97, 92. The falls are 3 and 5. ✓

**Answer:** (a) +, −. (b) −, −. (c) −, +. (d) −, +. (e) +, +. (f) +, −.

</details>

**3.** Find where each function is convex and where it is concave, and its points of inflection.

- (a) $$x^4 - 4x^3$$
- (b) $$x\,e^{-x}$$
- (c) $$x^4 + x$$
- (d) $$x^{5/3}$$
- (e) $$\tfrac1x$$

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$y'' = 12x^2 - 24x = 12x\,(x - 2)$$. The zeros are 0 and 2. For x below 0 both factors are negative, so $$y'' > 0$$. Between 0 and 2 it is negative, and beyond 2 positive. Convex, concave, convex. Both places are points of inflection: (0, 0) and (2, −16). At 0 the slope is 0 as well, so the curve pauses there on its way down.

(b) $$y' = (1 - x)\,e^{-x}$$ and $$y'' = (x - 2)\,e^{-x}$$. The exponential is positive, so the sign is that of x − 2. Concave up to 2 and convex after it. The point of inflection is $$(2,\; 2e^{-2})$$, which is (2, 0.271). The function has its peak at 1 and falls most steeply at 2.

(c) $$y'' = 12x^2$$, which is 0 at 0 and positive on both sides. Convex everywhere, no point of inflection. Adding x tilts the curve and does not change its bend.

(d) $$y' = \tfrac53 x^{2/3}$$ and $$y'' = \tfrac{10}{9}\,x^{-1/3}$$. For negative x the cube root is negative, so $$y'' < 0$$ and the curve is concave. For positive x it is convex. At 0 there is no second derivative, but the curve is smooth there with the slope 0, and the bend changes. So (0, 0) is a point of inflection.

(e) $$y'' = \tfrac{2}{x^3}$$: concave for negative x, convex for positive x. The sign changes at 0, but there is no point of the curve at 0. No point of inflection.

**Check.** For (a), the slope at 2 is $$4 \cdot 8 - 12 \cdot 4 = -16$$. At 1.9 it is −15.88 and at 2.1 it is −15.88 as well. So the slope is lowest at 2. ✓

**Answer:** (a) Convex below 0 and above 2, concave between; inflections at (0, 0) and (2, −16). (b) Concave below 2, convex above; inflection at (2, 0.271). (c) Convex, no inflection. (d) Concave below 0, convex above; inflection at (0, 0). (e) Concave below 0, convex above, no inflection.

</details>

**4.** A trolley in a warehouse moves along a rail. Its position in metres after t seconds is $$s = t^3 - 9t^2 + 24t$$, for t from 0 to 5.

- (a) Find the velocity and the acceleration, and factor the velocity.
- (b) When does the trolley stand still, and where?
- (c) In which time spans does it get faster, and in which slower? Use the two signs.
- (d) When does it move backwards the fastest, and how fast?
- (e) How far does it end from its starting point, and how long is the way that it has covered?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$v = 3t^2 - 18t + 24 = 3\,(t - 2)(t - 4)$$ and $$a = 6t - 18$$.

(b) At 2 seconds, where s = 8 − 36 + 48 = 20 metres, and at 4 seconds, where s = 64 − 144 + 96 = 16 metres.

(c) v is positive before 2, negative between 2 and 4, and positive after 4. a is negative before 3 and positive after 3.

| span | v | a | the trolley |
| --- | --- | --- | --- |
| 0 to 2 | + | − | forwards, slower |
| 2 to 3 | − | − | backwards, faster |
| 3 to 4 | − | + | backwards, slower |
| 4 to 5 | + | + | forwards, faster |

(d) Where the velocity is lowest, which is where a changes from negative to positive: at 3 seconds. There $$v = 3 \cdot 1 \cdot (-1) = -3$$ metres per second.

(e) At 5 seconds s = 125 − 225 + 120 = 20 metres. The way is 20 metres forwards, 4 metres back and 4 metres forwards again: 28 metres.

**Check.** At the start v = 24 and a = −18. After a tenth of a second the velocity is $$3 \cdot 1.9 \cdot 3.9 = 22.23$$, smaller by 1.77, close to 18 · 0.1. ✓

**Answer:** (a) $$v = 3(t - 2)(t - 4)$$, a = 6t − 18. (b) At 2 s at 20 m, and at 4 s at 16 m. (c) Faster from 2 to 3 and from 4 to 5 seconds, slower from 0 to 2 and from 3 to 4. (d) At 3 s, with 3 m/s. (e) 20 m from the start, after a way of 28 m.

</details>

**5.** Find the mistake in each statement and correct it.

- (a) "$$f(x) = x^6$$ has $$f''(x) = 30x^4$$, which is 0 at 0. So the graph has a point of inflection there."
- (b) "The car had an acceleration of −2 m/s² for the whole time, so it was braking for the whole time."
- (c) "The second derivative of $$x^2 \sin x$$ is $$2 \cdot (-\sin x)$$."
- (d) "The second derivative of $$\cos(5t)$$ is $$-\cos(5t)$$."
- (e) "In the first hour the room warmed up by 4 degrees and in the second by 3, so the second derivative is −1 degree."
- (f) "The profits of the firm are growing at a rate that falls from year to year. If this goes on, the firm will soon make losses."

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$30x^4$$ is positive on both sides of 0. The sign does not change, so there is no point of inflection. The curve is a bowl with a very flat bottom.

(b) Only while it moved forwards. If the car stood still at some moment and the acceleration was still −2, it then rolled backwards, faster and faster.

(c) The second derivatives were multiplied. With $$(fg)'' = f''g + 2f'g' + fg''$$:

$$2\sin x + 4x\cos x - x^2 \sin x$$

(d) The inner derivative 5 is missing, twice. The second derivative is $$-25\cos(5t)$$.

(e) The unit is missing, and with it the meaning. The rate went from 4 to 3 degrees an hour within an hour. So the second derivative is about −1 degree per hour, per hour. In minutes the same fact reads $$-\tfrac{1}{3600}$$ degrees per minute, per minute.

(f) The rate falls and is positive, so the profits still rise. If the fall of the rate stops above 0, or comes ever closer to 0, the profits never shrink. They would shrink only after the rate had passed 0. A gain that falls from 10 to 5 to 2.5 and so on never brings a loss.

**Check.** For (c) at a small x: near 0 the function is close to x³, whose second derivative is 6x. The formula gives about 2x + 4x − 0 = 6x. ✓

**Answer:** (a) No inflection, the sign does not change. (b) True only for forward motion. (c) $$2\sin x + 4x\cos x - x^2\sin x$$. (d) $$-25\cos 5t$$. (e) −1 degree per hour per hour. (f) Slower growth is growth.

</details>

### In the wild

**6.** A gardener measures a sunflower every week. Its height in centimetres after t days fits the logistic curve

$$H(t) = \frac{250}{1 + 24\,e^{-0.1t}}$$

- (a) Show that $$H' = 0.1\,H\left(1 - \tfrac{H}{250}\right)$$, and use it to find $$H''$$.
- (b) At which height and on which day does the plant grow fastest, and how fast?
- (c) Which of the four ways to move describes day 20, and which day 45?
- (d) The gardener's rule says: "On the day of the fastest growth, double the height, and you have the final height." Why does that work here?
- (e) The growth of many animals is described by another rule, named after Gompertz: $$W' = c\,W \ln\tfrac{K}{W}$$, where K is the final weight. At which weight do they grow fastest? By how much would the gardener's rule be wrong?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write H = 250 s with $$s = \tfrac{1}{1 + 24e^{-0.1t}}$$. The derivative of the bottom is $$-2.4\,e^{-0.1t}$$, so

$$\begin{aligned} H' &= 250 \cdot \frac{2.4\,e^{-0.1t}}{(1 + 24e^{-0.1t})^2} \\[4pt] &= 250 \cdot 0.1 \cdot s\,(1 - s) \end{aligned}$$

because $$1 - s = \tfrac{24e^{-0.1t}}{1 + 24e^{-0.1t}}$$. With $$s = \tfrac{H}{250}$$ that is the claim.

For the second derivative, multiply out: $$H' = 0.1\,\bigl(H - \tfrac{H^2}{250}\bigr)$$. By the chain rule

$$H'' = 0.1\,H'\left(1 - \frac{2H}{250}\right)$$

(b) $$H'$$ is positive, so $$H''$$ changes its sign where $$\tfrac{2H}{250} = 1$$: at H = 125 centimetres. Then $$24\,e^{-0.1t} = 1$$, so $$t = 10 \ln 24 = 31.8$$ days. The rate is $$0.1 \cdot 125 \cdot \tfrac12 = 6.25$$ centimetres a day.

(c) On day 20 the height is 58.9, below 125, so $$H'' > 0$$: it rises, faster and faster. On day 45 the height is 197.4, above 125: it rises, slower and slower.

(d) The factor $$1 - \tfrac{2H}{250}$$ turns over at half of 250. For a logistic curve with the final height K it is $$1 - \tfrac{2H}{K}$$, so the bend always turns over at $$\tfrac K2$$.

(e) Write the logarithm as $$\ln K - \ln W$$. Then with the product rule and the chain rule

$$\begin{aligned} W'' &= c\,W' \ln\frac{K}{W} + c\,W \cdot \left(-\frac{W'}{W}\right) \\[4pt] &= c\,W'\left(\ln\frac{K}{W} - 1\right) \end{aligned}$$

That is 0 where $$\ln\tfrac KW = 1$$, at $$W = \tfrac Ke = 0.368\,K$$. The animal grows fastest at 37 per cent of its final weight. Doubling gives 0.736 K, which is 26 per cent too little.

The rule is about a formula and not about growth as such. Before you use it, find out which S-curve you have. A symmetric one turns over at the half. One that starts fast and takes long to finish turns over earlier.

**Check.** On day 31.8 the plant is at 125 and grows 6.25 a day. The week before that it should have grown a little less than 7 · 6.25 = 43.75. The formula gives H(24.8) = 83.1, a gain of 41.9. ✓

**Answer:** (a) $$H'' = 0.1\,H'\left(1 - \tfrac{2H}{250}\right)$$. (b) At 125 cm, on day 31.8, with 6.25 cm a day. (c) Day 20: rises, faster and faster. Day 45: rises, slower and slower. (d) The logistic curve turns over at half of its final value. (e) At $$\tfrac Ke$$, 37 per cent. The rule would give 26 per cent too little.

</details>

**7.** A diving board is 3 metres long and fixed at one end. When a person stands on the free end, the board sags. At the distance x from the fixed end it is lower by

$$y = 0.002\,(9x^2 - x^3)$$

metres.

{% include figure.html name="sec-board" caption="The board with a person on its end, seen from the side. The sag is drawn five times as large as it is. The board bends most where it is fixed, and at the free end it is straight." %}

- (a) How far does the free end sag, and at which slope does it hang?
- (b) Find $$y''$$. Where is the board bent most, and where not at all?
- (c) What is the radius of the bend at the fixed end? May you use $$y''$$ for the curvature here?
- (d) In a bent board the upper side is stretched, by a share of about $$c \cdot \lvert y'' \rvert$$, where c is the distance from the middle layer to the surface. The board is 4 centimetres thick. What is the largest stretch, and where will the board break if it breaks?
- (e) Someone points at the free end, which hangs lowest, and says "that is where the board suffers most". Which derivative are they looking at?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) At x = 3: $$0.002 \cdot (81 - 27) = 0.108$$ metres, about 11 centimetres. The slope is $$y' = 0.002\,(18x - 3x^2)$$, at 3 it is $$0.002 \cdot 27 = 0.054$$. That is an angle of 3.1 degrees.

(b) $$y'' = 0.002\,(18 - 6x) = 0.036 - 0.012x$$. It is largest at x = 0, with 0.036 per metre, and 0 at x = 3. The board is bent most where it is fixed and not at all at the free end.

(c) At the fixed end the slope is 0, so the curvature is exactly $$y''$$, and the radius is $$\tfrac{1}{0.036} = 27.8$$ metres. The largest slope of all is 0.054, and $$(1 + 0.054^2)^{3/2} = 1.0044$$. The two differ by less than half a per cent along the whole board. This is why engineers use $$y''$$ for the bend of a beam without a second thought.

(d) The middle layer is 2 centimetres below the surface, so the stretch is $$0.02 \cdot 0.036 = 0.00072$$, or 0.072 per cent. It is largest at the fixed end, and that is where the board breaks if it breaks.

(e) They are looking at y, the position. Material does not suffer from being somewhere else. It suffers from being bent, and that is the second derivative. The place that moves most is the place that is bent least.

**Check.** The person's weight pulls down at the end, and the lever arm to the place x is 3 − x. The bend should be proportional to it: $$0.036 - 0.012x = 0.012\,(3 - x)$$. ✓

**Answer:** (a) 10.8 cm, at a slope of 0.054. (b) $$y'' = 0.036 - 0.012x$$: most at the fixed end, not at all at the free end. (c) 27.8 m; yes, the slopes are small. (d) 0.072 per cent, at the fixed end. (e) At y instead of $$y''$$.

</details>

**8.** A firm reports its sales for six years, in millions.

| year | sales |
| --- | --- |
| 0 | 40 |
| 1 | 50 |
| 2 | 61 |
| 3 | 73 |
| 4 | 86 |
| 5 | 100 |

The head of the firm tells the press: "Our growth is accelerating." An analyst writes on the same day: "Growth at the firm is slowing."

- (a) Find the gains and their changes. Who is right?
- (b) Find the growth in per cent for each year. Who is right?
- (c) Derive $$(\ln f)'' = \tfrac{f''}{f} - \left(\tfrac{f'}{f}\right)^2$$, and check its sign with the formula $$f(t) = 40 + 9.5t + 0.5t^2$$, which gives these six numbers.
- (d) Which condition must f, $$f'$$ and $$f''$$ satisfy so that both statements "accelerating" are true at once?
- (e) What should each of the two have written?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) The gains are 10, 11, 12, 13, 14. Each is larger than the one before by 1. In millions, the growth accelerates. The head of the firm is right.

(b) The gains as a share of the year before:

| year | growth in per cent | change of ln |
| --- | --- | --- |
| 1 | 25.0 | 0.223 |
| 2 | 22.0 | 0.199 |
| 3 | 19.7 | 0.180 |
| 4 | 17.8 | 0.164 |
| 5 | 16.3 | 0.151 |

In per cent the growth slows down every year. The analyst is right.

(c) By the chain rule $$(\ln f)' = \tfrac{f'}{f}$$. By the quotient rule

$$\begin{aligned} (\ln f)'' &= \frac{f''f - f' \cdot f'}{f^2} \\[4pt] &= \frac{f''}{f} - \left(\frac{f'}{f}\right)^2 \end{aligned}$$

At t = 0: f = 40, $$f' = 9.5$$ and $$f'' = 1$$. So $$(\ln f)'' = 0.0250 - 0.0564 = -0.0314$$. It is negative although $$f''$$ is positive. And it stays negative. The sign is that of $$f''f - (f')^2$$, and with $$f'' = 1$$ this is

$$\begin{aligned} &40 + 9.5t + 0.5t^2 - (9.5 + t)^2 \\[4pt] &\quad = -50.25 - 9.5t - 0.5t^2 \end{aligned}$$

which is below 0 for every t from 0 on.

(d) $$\tfrac{f''}{f} > \left(\tfrac{f'}{f}\right)^2$$, that is $$f''\,f > (f')^2$$. At t = 0 this would need $$f'' > \tfrac{9.5^2}{40} = 2.26$$. The gain would have to grow by more than 2.26 million a year, each year, and it grows by 1.

The border is $$f''f = (f')^2$$. There the growth rate stands still, and that is $$f = Ce^{kt}$$: $$k^2 f \cdot f = (kf)^2$$. ✓

(e) "We gained more millions than ever, and the gain itself rises by one million a year." "The growth rate has fallen from 25 to 16 per cent." Both name the unit. The word "growth" without a unit is what let both be right.

**Check.** The formula at t = 3 gives 40 + 28.5 + 4.5 = 73. ✓ The changes of ln: $$\ln\tfrac{50}{40} = 0.223$$. ✓

**Answer:** (a) Gains 10 to 14, rising by 1: accelerating. (b) From 25.0 to 16.3 per cent: slowing. (c) $$(\ln f)'' = -0.0314$$ at the start. (d) $$f''f > (f')^2$$. (e) Each should have named the unit.

</details>

**9.** A photo app has a button "sharpen". Along one row of a grey picture, across the edge of a table, the brightness values are

60, 60, 60, 80, 120, 160, 180, 180, 180

The app replaces every value p by $$p - k \cdot (\text{second difference at } p)$$, with a strength k.

- (a) Find the second differences of the seven inner values.
- (b) Where is the edge? How do the second differences show it to a program?
- (c) Apply the button with k = 1. The two end values stay as they are. How steep is the edge now, and what has appeared beside it?
- (d) What happens with k = 4? The picture can store values from 0 to 255.
- (e) In an even part of the picture, where every pixel is 100, one pixel is noisy and has 108. What does k = 1 make of it and of its neighbours?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) 0, 20, 20, 0, −20, −20, 0. For example, for the first 80: 60 − 160 + 120 = 20.

(b) The edge is where the brightness rises most steeply, at the value 120. That is the point of inflection. The second differences change from positive to negative there, passing through 0. A program that looks for places where the second difference changes its sign finds edges to within a pixel. The value 0 alone would not do: it is 0 in every even region as well.

(c) Subtract the second differences:

60, 60, 40, 60, 120, 180, 200, 180, 180

The largest step from pixel to pixel was 40 and is now 60. The edge is steeper. Beside it, a dark line of 40 has appeared on the dark side and a bright line of 200 on the bright side. Neither was in the scene. This is the halo of a picture that has been sharpened too much. The eye takes it for crispness, up to a point.

{% include figure.html name="sec-pixels" caption="The row of brightness values before and after. The sharpened row is steeper in the middle, and it undershoots before the edge and overshoots after it." %}

(d) 60, 60, −20, 0, 120, 240, 260, 180, 180. Two values lie outside the range. The app cuts them off at 0 and 255, and the dark and bright lines are now black and white.

(e) The second difference at the noisy pixel is 100 − 216 + 100 = −16, and beside it +8. So the pixel becomes 124 and each neighbour 92. The error of 8 has become 24: three times as large, with two dark dots beside it. Sharpening sharpens the noise. That is Step 6 in a picture, and it is why such programs soften a noisy picture first.

**Check.** The sum of the row should not change much, since the second differences add up to 0: before 1,080, after 60 + 60 + 40 + 60 + 120 + 180 + 200 + 180 + 180 = 1,080. ✓

**Answer:** (a) 0, 20, 20, 0, −20, −20, 0. (b) At 120, where the second difference changes its sign. (c) 60, 60, 40, 60, 120, 180, 200, 180, 180: steeper, with a halo. (d) Values of −20 and 260, which are cut off. (e) 124, with neighbours of 92: the noise is tripled.

</details>

**10.** A delivery firm has two old vans that go 5 kilometres on a litre of fuel and two smaller cars that go 20. It can afford one replacement. Offer A replaces a van by one that goes 10 kilometres on a litre. Offer B replaces a car by one that goes 40. All vehicles drive the same distance. The manager says: "A gains 5 kilometres a litre, B gains 20. We take B."

- (a) Write the fuel for 100 kilometres as a function F of x, the kilometres for each litre. Find $$F'$$ and $$F''$$ and say in words what their signs mean.
- (b) Which offer saves more fuel?
- (c) A van with 5 and a car with 20 drive 100 kilometres each. How many kilometres for each litre do they reach together? Is it the average of 5 and 20?
- (d) Estimate the gap in (c), in litres, with half the bend times a square. Why is the estimate poor?
- (e) What does the bend of F say about advertising with "kilometres per litre"?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) $$F(x) = \tfrac{100}{x}$$ litres. $$F' = -\tfrac{100}{x^2}$$ is negative: more kilometres for each litre, less fuel. $$F'' = \tfrac{200}{x^3}$$ is positive: the fuel falls, slower and slower. Each further kilometre for a litre saves less than the one before.

(b) Offer A: from 20 litres to 10, a saving of 10 litres on every 100 kilometres. Offer B: from 5 litres to 2.5, a saving of 2.5. Offer A saves four times as much.

(c) They use 20 + 5 = 25 litres for 200 kilometres, which is 8 kilometres for each litre. The average of 5 and 20 is 12.5. This is Jensen's inequality for the convex F: the average of the fuel is 12.5 litres for 100 kilometres, and the fuel at the average of 12.5 is only 8 litres.

(d) $$F''(12.5) = \tfrac{200}{1953} = 0.1024$$, and both values stray by 7.5 from the middle. Half the bend times the square is $$\tfrac12 \cdot 0.1024 \cdot 56.25 = 2.88$$ litres. The true gap is 12.5 − 8 = 4.5. The estimate uses the bend at one place, and over a step from 12.5 down to 5 the bend grows from 0.10 to 1.6, about sixteenfold. The sign is safe, and the size is not.

(e) The number is a poor guide to savings. Equal steps in kilometres per litre are worth very different amounts of fuel. Litres for 100 kilometres is the quantity that is added up and paid for, so savings can be read off it directly. The manager compared differences on a scale that bends.

**Check.** For (b) with a real distance: at 20,000 kilometres a year, A saves 2,000 litres and B 500. ✓

**Answer:** (a) $$F = \tfrac{100}{x}$$, $$F' < 0$$, $$F'' > 0$$: falls, slower and slower. (b) A, with 10 litres against 2.5. (c) 8, not 12.5. (d) 2.88 against 4.5 litres, because the bend changes a lot over the step. (e) Equal gains on that scale are not equal savings.

</details>

### Stretch

**11.** When the second derivative is silent. At a place where $$f' = 0$$ and $$f'' = 0$$, the parabola of Step 7 is flat and says nothing.

- (a) For $$f(x) = x^n$$ with n = 3, 4, 5 and 6, find the first derivative that is not 0 at x = 0, and its value. What does the graph do at 0?
- (b) State a rule: how does the number of the first derivative that is not 0 decide between valley, hill and pause?
- (c) Use the rule at x = 0 for $$g(x) = x - \sin x$$ and for $$k(x) = \cos x - 1 + \tfrac{x^2}{2}$$.
- (d) Sometimes a silent second derivative is exactly what is wanted. On the axis of a flat ring of wire with the radius 1, at the distance z from its centre, the magnetic field is proportional to $$g(z) = (1 + z^2)^{-3/2}$$. Find $$g''$$, and the places where it is 0.
- (e) Two such rings stand face to face at the distance d and carry equal currents in the same direction. At the place x on the axis, counted from the middle between them, the field is $$B(x) = g\left(x + \tfrac d2\right) + g\left(x - \tfrac d2\right)$$. Which d makes the field in the middle as even as possible? How much does the field change from the middle to x = 0.1, and how much would it change for a single ring over the same distance from its centre?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Each derivative of $$x^n$$ takes away one power, so at 0 all of them are 0 until the power is used up. The derivative number n is the constant $$n \cdot (n-1) \cdots 2 \cdot 1 = n!$$

| n | first not 0 | value | at 0 |
| --- | --- | --- | --- |
| 3 | third | 6 | a pause, rising |
| 4 | fourth | 24 | valley |
| 5 | fifth | 120 | a pause, rising |
| 6 | sixth | 720 | valley |

(b) If its number is even, the function behaves like $$x^n$$ with an even n: a valley if the value is positive, a hill if it is negative. If its number is odd, the function passes through: upwards if the value is positive, downwards if it is negative. If the odd number is 3 or more, the tangent is level and crosses the curve, which is a point of inflection with a pause.

(The rule rests on the claim that near 0 the function is close to its first power that is not used up. For the second power that is lesson 9.9's estimate. For the higher ones Stage 11 proves it.)

(c) $$g' = 1 - \cos x$$, $$g'' = \sin x$$, $$g''' = \cos x$$. At 0 they are 0, 0 and 1. Third derivative, odd, positive: g rises through 0 with a pause. That fits with lesson 6.14: x − sin x is close to $$\tfrac{x^3}{6}$$.

$$k' = -\sin x + x$$, $$k'' = -\cos x + 1$$, $$k''' = \sin x$$, $$k^{(4)} = \cos x$$. At 0: 0, 0, 0, 1. Fourth derivative, even, positive: a valley. So $$\cos x \ge 1 - \tfrac{x^2}{2}$$ near 0. The parabola runs below the cosine on both sides. (Lesson 6.14 showed more: it does so everywhere.)

(d) The chain rule and then the product rule:

$$\begin{aligned} g' &= -3z\,(1 + z^2)^{-5/2} \\[4pt] g'' &= -3\,(1 + z^2)^{-5/2} + 15z^2\,(1 + z^2)^{-7/2} \\[4pt] &= \frac{3\,(4z^2 - 1)}{(1 + z^2)^{7/2}} \end{aligned}$$

It is 0 at $$z = \tfrac12$$ and at $$z = -\tfrac12$$, and it changes its sign there. The field of one ring has its points of inflection half a radius away from the ring, and there it is steepest.

(e) g is the same on both sides of its centre, so B is the same on both sides of the middle. A curve with that symmetry has a level tangent in the middle, so $$B'(0) = 0$$ for every d. For the second derivative,

$$B''(0) = g''\left(\tfrac d2\right) + g''\left(-\tfrac d2\right) = 2\,g''\left(\tfrac d2\right)$$

It is 0 when $$\tfrac d2 = \tfrac12$$, that is for d = 1: the rings stand one radius apart. The third derivative is 0 as well, again by the symmetry, since otherwise the curve would rise on one side and fall on the other. So the first derivative that is not 0 is the fourth, and in the middle the field is as flat as $$x^4$$ at 0.

In numbers: $$B(0) = 2 \cdot 1.25^{-3/2} = 1.43108$$ and B(0.1) = 1.43092. The field falls by 0.011 per cent. A single ring loses, from its centre to 0.1, $$1 - 1.01^{-3/2} = 1.48$$ per cent, over a hundred times more. This pair is called a Helmholtz coil, and it stands in laboratories wherever a field has to be the same all over a sample.

**Check.** For (c) in numbers: cos 0.5 = 0.87758, and 1 − 0.125 = 0.875. ✓ For (d) at z = 0: $$g''(0) = -3$$, so near the ring's centre $$g \approx 1 - \tfrac32 z^2$$, which is 0.985 at 0.1. The true value is 0.9852. ✓

**Answer:** (a) The n-th, with the value n!: pauses for n = 3 and 5, valleys for 4 and 6. (b) Even: valley or hill by the sign. Odd: it passes through. (c) g rises through 0 with a pause, k has a valley. (d) $$g'' = \tfrac{3(4z^2 - 1)}{(1 + z^2)^{7/2}}$$, 0 at half a radius. (e) d = 1, one radius. The field changes by 0.011 per cent instead of 1.48.

</details>

**12.** Curvature. Use $$\kappa = \tfrac{\lvert y'' \rvert}{(1 + (y')^2)^{3/2}}$$.

- (a) The upper half of a circle is $$y = \sqrt{R^2 - x^2}$$. Show that $$\kappa = \tfrac1R$$ at every place, although $$y''$$ is not constant.
- (b) Find the radius of curvature of y = x² at x = 0, at x = 1 and at x = 2.
- (c) At which place is the curve $$y = e^x$$ bent most sharply, and what is the radius there? (Write $$u = e^{2x}$$ and look at κ².)
- (d) A country road goes over a hilltop that has the shape $$y = -\tfrac{x^2}{100}$$, in metres. At which speed does a car lose contact with the road at the top? Gravity is 9.81 metres per second squared.

<details class="check" markdown="1">
<summary>Solution</summary>

(a) Write $$y = (R^2 - x^2)^{1/2}$$. Then $$y' = -\tfrac{x}{y}$$. For the second derivative differentiate $$y\,y' = -x$$ once more, as in lesson 9.8:

$$\begin{aligned} (y')^2 + y\,y'' &= -1 \\[4pt] y'' &= -\frac{1 + (y')^2}{y} \end{aligned}$$

And $$1 + (y')^2 = \tfrac{y^2 + x^2}{y^2} = \tfrac{R^2}{y^2}$$. So $$y'' = -\tfrac{R^2}{y^3}$$, which grows without bound towards the ends of the half circle, where y goes to 0. But

$$\kappa = \frac{R^2}{y^3} \div \frac{R^3}{y^3} = \frac1R$$

(b) $$y'' = 2$$ and $$y' = 2x$$, so $$\tfrac1\kappa = \tfrac12\,(1 + 4x^2)^{3/2}$$.

| x | slope | radius |
| --- | --- | --- |
| 0 | 0 | 0.5 |
| 1 | 2 | 5.59 |
| 2 | 4 | 35.0 |

(c) Here $$y' = y'' = e^x$$. With $$u = e^{2x}$$,

$$\kappa^2 = \frac{u}{(1 + u)^3}$$

κ is largest where κ² is. The derivative with respect to u has the top $$(1 + u)^3 - 3u\,(1 + u)^2 = (1 + u)^2\,(1 - 2u)$$. It changes from positive to negative at $$u = \tfrac12$$. So $$e^{2x} = \tfrac12$$ and $$x = -\tfrac12 \ln 2 = -0.347$$. There

$$\kappa^2 = \frac{0.5}{1.5^3} = 0.14815$$

so κ = 0.385 and the radius is 2.60. The sharpest bend of the exponential is at an ordinary-looking place to the left of 0, where the height is $$\tfrac{1}{\sqrt2} = 0.707$$. It is not where $$y''$$ is large. Far to the right $$y''$$ is enormous and the curve is almost straight.

(d) At the top the slope is 0, so $$\kappa = \lvert y'' \rvert = 0.02$$, a radius of 50 metres. For a car that drives along the road at the speed v, the vertical acceleration at the top is $$v^2 y'' = -0.02\,v^2$$. Gravity can give at most 9.81 downwards. The road cannot pull. So contact is lost when

$$0.02\,v^2 = 9.81 \qquad v = \sqrt{490.5} = 22.1$$

metres per second, which is 80 kilometres an hour.

**Check.** For (c), κ at x = −0.3 is 0.3843 and at −0.4 it is 0.3842, both a little below 0.3849. ✓

**Answer:** (a) $$y'' = -\tfrac{R^2}{y^3}$$ and $$\kappa = \tfrac1R$$. (b) 0.5, 5.59 and 35.0. (c) At $$x = -\tfrac12 \ln 2$$, with the radius 2.60. (d) At 22.1 m/s, 80 km/h.

</details>

**13.** Equations that contain a second derivative. Much of physics is written as a sentence about $$y''$$: force gives acceleration, and the force depends on where the thing is and how fast it moves. You cannot solve such equations yet. You can check solutions.

- (a) Lesson 9.7 differentiated the fading wave $$y = e^{-t} \sin 4t$$. Show that it satisfies $$y'' + 2y' + 17y = 0$$. Which term is the spring, and which the brake?
- (b) A chain that hangs under its own weight satisfies $$y'' = \sqrt{1 + (y')^2}$$ when lengths are measured in a suitable unit. Show that $$y = \cosh x$$ does. What is the curvature of the chain at the height y?
- (c) For which numbers r does $$y = e^{rt}$$ satisfy $$y'' - 3y' + 2y = 0$$?
- (d) Find a solution of the equation in (c) with $$y(0) = 1$$ and $$y'(0) = 0$$. Why are two starting values needed?

<details class="check" markdown="1">
<summary>Solution</summary>

(a) By the product rule, writing S for sin 4t and K for cos 4t:

$$\begin{aligned} y' &= e^{-t}(-S + 4K) \\[4pt] y'' &= e^{-t}(S - 4K) + e^{-t}(-4K - 16S) \\[4pt] &= e^{-t}(-15S - 8K) \end{aligned}$$

Now add up. The S terms: −15 − 2 + 17 = 0. The K terms: −8 + 8 = 0. ✓

Read the equation as $$y'' = -17y - 2y'$$. The first term is the spring: it pulls towards 0, in proportion to the distance. The second is the brake: it acts against the velocity, in proportion to it.

(b) By lesson 9.7 $$y' = \sinh x$$ and $$y'' = \cosh x$$. And $$1 + \sinh^2 x = \cosh^2 x$$, so the root is cosh x. ✓

The curvature is

$$\kappa = \frac{\cosh x}{(\cosh^2 x)^{3/2}} = \frac{1}{\cosh^2 x} = \frac{1}{y^2}$$

The chain is bent most at its lowest point and gets straighter as it climbs.

(c) $$y' = r\,e^{rt}$$ and $$y'' = r^2 e^{rt}$$. The equation becomes $$(r^2 - 3r + 2)\,e^{rt} = 0$$. The exponential is never 0, so $$(r - 1)(r - 2) = 0$$: r = 1 or r = 2. An equation about functions has turned into a quadratic equation for a number.

(d) The equation contains y and its derivatives only to the first power and without products, so a sum of multiples of solutions is a solution too. Try $$y = A\,e^t + B\,e^{2t}$$:

$$\begin{aligned} y(0) &= A + B = 1 \\[4pt] y'(0) &= A + 2B = 0 \end{aligned}$$

So B = −1 and A = 2: $$y = 2e^t - e^{2t}$$.

Two values are needed because each differentiation forgets one number. For something that moves, they are the place and the velocity at the start. The force settles the rest.

**Check.** For (d) at t = 0: $$y'' = 2 - 4 = -2$$, and $$y'' - 3y' + 2y = -2 - 0 + 2 = 0$$. ✓

**Answer:** (a) The S terms and the K terms add up to 0; 17y is the spring and 2y′ the brake. (b) $$\kappa = \tfrac{1}{y^2}$$. (c) r = 1 and r = 2. (d) $$y = 2e^t - e^{2t}$$; one value for the place and one for the velocity.

</details>

## In a paper

Yann LeCun, Léon Bottou, Genevieve B. Orr and Klaus-Robert Müller, "Efficient BackProp", a chapter of the book *Neural Networks: Tricks of the Trade* (Springer, 1998). It collects what its authors had learned about making networks learn quickly, and it gives a reason for every trick. The second derivative supplies two of the reasons. One is about the shape of a curve and the other about the length of a step.

**Where a curve bends most.** The units of a network of that time pass their input through an S-curve. The paper recommends one with odd-looking numbers:

$$f(x) = 1.7159 \tanh\left(\tfrac23 x\right)$$

and says why:

> In particular, this sigmoid has the properties (a) f(±1) = ±1, (b) the second derivative is a maximum at x = 1, and (c) the effective gain is close to 1.

Check all three by hand. For (a), $$\tanh\tfrac23 = 0.58278$$, and 1.7159 times that is 1.0000. ✓ Then (c) follows if "gain" means output for each unit of input: from 0 to 1 the curve climbs from 0 to 1, so its average slope there is 1. ✓

For (b) write t for $$\tanh\left(\tfrac23x\right)$$. By lesson 9.7 the derivative of tanh is $$1 - \tanh^2$$, so t itself has the derivative $$\tfrac23(1 - t^2)$$, and

$$\begin{aligned} f' &= 1.7159 \cdot \tfrac23\,(1 - t^2) \\[4pt] f'' &= -1.7159 \cdot \tfrac89\;t\,(1 - t^2) \end{aligned}$$

The bend is largest in size where $$t - t^3$$ is largest. The derivative of that with respect to t is $$1 - 3t^2$$, which changes from positive to negative at $$t = \tfrac{1}{\sqrt3} = 0.57735$$. The x that belongs to it is $$\tfrac32\,\text{artanh}\,0.57735 = 0.988$$.

So the claim is right to about one per cent, and two remarks belong beside it. First, "at x = 1" is rounded. The place is 0.988, and the bend there is 0.58707 against 0.58699 at 1, a difference that nobody will ever notice. Second, look at the sign. For positive x the curve is a dome, and $$f''(1) = -0.587$$. In the strict sense $$f''$$ has its *lowest* value near 1, and its maximum is on the other side, near −1. The authors mean the size. A few lines on they say "at ±1", and that is how to read it.

Why would anybody want the place of the strongest bend? The network is trained to give 1 for "yes" and −1 for "no", and the paper goes on:

> Setting the target values to the point of the maximum second derivative on the sigmoid is the best way to take advantage of the nonlinearity without saturating the sigmoid.

Translate it with the slopes of f.

| x | f(x) | slope |
| --- | --- | --- |
| 0 | 0 | 1.144 |
| 1 | 1.000 | 0.755 |
| 2 | 1.493 | 0.278 |
| 3 | 1.654 | 0.081 |

A unit whose target were 1.7159, the height that the curve never reaches, would be pushed to larger and larger inputs, to places where the slope is nearly 0. Lesson 9.5 called such a link flat: no correction gets through it any more. That is "saturating". Near 0, on the other hand, the curve is almost a straight line, and a network of straight lines is one straight line. Around ±1 the slope is changing fastest, which is the opposite of a straight line, and the curve has still kept two thirds of its slope. Whether that is "the best way" is a judgement and not a theorem. The second derivative makes it a judgement with an address.

{% include figure.html name="sec-paper" caption="Left: the recommended curve and, below it, its second derivative. The bend is strongest close to 1 and close to −1, which are the values that the network is asked to give. Right: a valley with the second derivative 6 and three searches that start at 5. A sixth is the step that reaches the bottom at once, a tenth creeps, and four tenths climb out of the valley." %}

**The length of a step.** Training means to lower a cost E by moving a weight W against the slope. The paper writes the rule as

$$W(t + 1) = W(t) - \eta\,\frac{dE(W)}{dW}$$

The number η is the learning rate. Lesson 9.3 met it as k in the paper of Widrow and Hoff, and found that on a parabola each step multiplies the distance from the bottom by a fixed factor. This paper gives the result in the language of today:

> In one dimension, it is easy to define the optimal learning rate, η_opt, as being the learning rate that will move the weight to the minimum, W_min, in precisely one step

The derivation is Step 7. Close to the bottom the cost is replaced by its parabola, whose slope is a straight line through the bottom: $$E'(W) = E'' \cdot (W - W_{\min})$$. One step from W lands on $$W_{\min}$$ if $$\eta\,E''\,(W - W_{\min})$$ is exactly $$W - W_{\min}$$. So

$$\eta_{\text{opt}} = \frac{1}{E''}$$

Take E = 3(W − 2)² + 1, with the bottom at 2 and E″ = 6, and start at 5. The slope there is 18.

| η | factor 1 − 6η | W after 1, 2, 3 steps |
| --- | --- | --- |
| 0.1 | 0.4 | 3.2, 2.48, 2.192 |
| 1/6 | 0 | 2, 2, 2 |
| 0.25 | −0.5 | 0.5, 2.75, 1.625 |
| 1/3 | −1 | −1, 5, −1 |
| 0.4 | −1.4 | −2.2, 7.88, −6.232 |

Read the paper's sentences against the rows:

> If η is between η_opt and 2η_opt then the weight will oscillate around W_min but will eventually converge

That is the third row.

> If η is more than twice the size of η_opt (Figure 6(i)d) then the stepsize is so large that the weight ends up farther from W_min than before. Divergence results.

That is the fifth. The fourth row, exactly twice, is in neither sentence. A little later the paper calls it "the largest learning rate that can be used without causing divergence". The table shows what this means. The weight does not run away, and it does not arrive either. It jumps between −1 and 5 for ever. "Without divergence" is not "with convergence", and a reader who sets η to the printed limit will wait for a long time.

**Where does the second derivative come from?** Not from a formula. The paper takes it from two slopes:

$$\frac{\partial^2 E}{\partial^2 W} = \frac{\partial E(W_c)/\partial W - 0}{W_c - W_{\min}}$$

and says that it "is simply the slope of this line and is computed using the standard slope formula". Here $$W_c$$ is the current weight, and the 0 is the slope at the bottom. With our numbers: $$\tfrac{18 - 0}{5 - 2} = 6$$. ✓ This is a *first* difference of slopes and not a second difference of values. If the slopes are exact, as the chain rule makes them, the noise of Step 6 enters only divided by the step and not by its square. Nobody who can compute slopes should difference values twice.

(Look at the bottom of the left side. The 2 is printed on the ∂ and belongs on the W, as in Step 1. When you meet such a slip, use the units: the right side is a cost divided by a weight twice.)

**When the valley is not a parabola.** The formula rests on "Assuming that E can be approximated by a quadratic function", and the paper says what happens otherwise:

> In such a case, it may take multiple iterations to locate the minimum even when using η_opt, however, convergence can still be quite fast.

Test it. With $$\eta = \tfrac{1}{E''}$$ worked out afresh at each place, the step is $$-\tfrac{E'}{E''}$$. For three valleys and one hill, all level at 0:

| E | W goes to | from 1, three steps |
| --- | --- | --- |
| cosh W | W − tanh W | 0.238, 0.0044, 3 · 10⁻⁸ |
| W² | 0 | 0, 0, 0 |
| W⁴ | (2/3) W | 0.667, 0.444, 0.296 |
| cos W | W − tan W | −0.557, 0.066, −0.0001 |

The first row is "quite fast" indeed. In the third the distance shrinks by only a third in each step, for ever, because the bottom is flat: $$E'' = 12W^2$$ goes to 0 along with the slope. And the last row is a warning. At 0 the cosine has a hilltop. The second derivative is negative there, so the "learning rate" is negative, and the search climbs. It finds the *highest* point, very quickly. The formula looks for a level place and does not ask of which kind. That is Step 7 again: at a level place only the sign of the second derivative tells a valley from a hill.

**Many weights.** A network has not one weight but thousands, and each direction has a second derivative of its own. One η has to serve them all. If the largest of them is 6 and the smallest 0.06, η must stay below $$\tfrac13$$ for the sake of the first. Then the distance in the flat direction shrinks by a factor of $$1 - \tfrac13 \cdot 0.06 = 0.98$$ per step, and it takes 228 steps to get rid of 99 per cent of it. The rest of the paper is about making those numbers more alike, and Stage 13 has the tools to follow it.

**Four things for a reader.**

- When a paper calls a derivative "maximal", ask whether it means the largest value or the largest size. The sign decides which side of the curve you are on.
- $$\tfrac{1}{E''}$$ is a length of step, $$\tfrac{2}{E''}$$ is a border. Exactly on a border nothing good happens, so read "the largest that can be used" as "stay well below".
- A formula that was derived for a parabola tells you about other curves as long as you are close to a bottom that is truly curved. Try it once on W⁴, where it is not.
- Find out how the second derivative was obtained: from a formula, from two slopes, or from three values. The three differ in noise by powers of the step.

## In code

Optional. Nothing later depends on it.

Example 1 found that the level of the drug has the second derivative −3.52 at one hour. The program looks for this number in tables of the level: once with the full precision of the machine, and once with values that a laboratory has rounded to three decimals. It does so for steps from 48 minutes down to 36 seconds.

```python
def level(t):
    """The drug of Example 1, in milligrams per litre."""
    return 20 * t / (t * t + 4)


def bend(f, x, h):
    """Second difference, divided by the step squared."""
    return (f(x + h) - 2 * f(x) + f(x - h)) / (h * h)


def rounded(t):
    """What a laboratory prints: three decimals."""
    return round(level(t), 3)


if __name__ == "__main__":
    true = 40 * 1 * (1 - 12) / (1 + 4) ** 3
    print(f"second derivative of the level at 1 hour: {true:.2f}")
    print()
    print("   step      exact    rounded   rounding may")
    print("  hours     values     values      shift by")
    for h in (0.8, 0.4, 0.2, 0.1, 0.05, 0.02, 0.01):
        a = bend(level, 1, h)
        b = bend(rounded, 1, h)
        worst = 4 * 0.0005 / (h * h)
        print(f"{h:7.2f}{a:11.3f}{b:11.3f}{worst:14.3f}")
```

```text
second derivative of the level at 1 hour: -3.52

   step      exact    rounded   rounding may
  hours     values     values      shift by
   0.80     -3.184     -3.184         0.003
   0.40     -3.436     -3.437         0.012
   0.20     -3.499     -3.500         0.050
   0.10     -3.515     -3.500         0.200
   0.05     -3.519     -3.200         0.800
   0.02     -3.520     -5.000         5.000
   0.01     -3.520      0.000        20.000
```

The middle column is what Step 6 promises for exact values: the shorter the step, the better, and the error falls with its square. The next column is what a laboratory gets. Down to a step of 0.1 it follows. Then the rounding takes over, exactly when the last column says that it may. At 0.02 the estimate is −5, and at 0.01 it is 0: the three rounded values lie on a straight line, and the bend has disappeared from the table altogether.

The best step here is about a tenth of an hour. Longer steps average over the bend, shorter ones measure the rounding. In every real table there is such a best step, and it is nearly always longer than one expects.

**Your turn.** The paper's rule says that a search with the learning rate η is safe if η is below $$\tfrac{2}{E''}$$. Take the bowl $$E(w) = \tfrac{w^2}{2} + \tfrac{w^4}{4}$$, whose slope is w + w³. Let the program print its second derivative at 0, 1 and 2 with the function `bend`. Then search with η = 0.4 from the four starts 0.5, 1.9, 2.0 and 2.1, four steps each. Explain what you see, and find the border by hand.

<details class="check" markdown="1">
<summary>Solution</summary>

```python
# Goes below the program above.
def slope(w):
    """Derivative of the bowl w^2/2 + w^4/4."""
    return w + w ** 3


def bowl(w):
    return w * w / 2 + w ** 4 / 4


rate = 0.4
print("the bend at 0, 1 and 2:",
      *(f"{bend(bowl, w, 0.001):.2f}" for w in (0, 1, 2)))
for start in (0.5, 1.9, 2.0, 2.1):
    w = start
    path = [w]
    for _ in range(4):
        w = w - rate * slope(w)
        path.append(w)
    print("  ".join(f"{p:10.4f}" for p in path))
```

```text
the bend at 0, 1 and 2: 1.00 4.00 13.00
    0.5000      0.2500      0.1437      0.0851      0.0508
    1.9000     -1.6036      0.6873      0.2825      0.1605
    2.0000     -2.0000      2.0000     -2.0000      2.0000
    2.1000     -2.4444      4.3756    -30.8837  11764.3022
```

The second derivative is 1 + 3w²: 1 at the bottom, 4 at 1 and 13 at 2. So $$\tfrac{2}{E''}$$ is 2 at the bottom and 0.15 at the start 2. The rate 0.4 is safe near the bottom and too large far out.

A step leads from w to $$w - 0.4\,(w + w^3) = w\,(0.6 - 0.4w^2)$$. The distance from the bottom shrinks if the factor lies between −1 and 1, that is if $$0.4w^2 < 1.6$$, so for w between −2 and 2. From 1.9 the search arrives. From exactly 2 it jumps to −2 and back for ever. From 2.1 each step lands farther out than the one before, and the fourth is beyond eleven thousand.

The rule with E″ at one place did not give that border, because the bend changes along the way. The honest reading of the paper's limit is: near the bottom, with the E″ of the bottom. When a training run suddenly explodes after a long quiet time, a weight that has wandered past such a border is one of the first things to suspect.

</details>
